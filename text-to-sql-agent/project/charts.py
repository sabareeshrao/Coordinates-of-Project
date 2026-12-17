"""Conservative chart selection and real matplotlib rendering from result rows."""

from dataclasses import dataclass
from datetime import date
import base64
import io
import logging
import re
import threading

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from api_models import ChartPayload, ChartSeries
from result_frame import ResultFrame

LOG = logging.getLogger(__name__)
PLOT_LOCK = threading.Lock()
MAX_CATEGORIES = 15
MAX_TIME_POINTS = 50
MAX_PNG_BYTES = 600000


@dataclass
class Suggestion:
    kind: str
    title: str
    x_index: int
    indices: list[int]
    labels: list[str | int]
    series: list[ChartSeries]
    x_values: list | None = None


def chart_number(value) -> bool:
    # Matplotlib casts numbers to double; avoid silently rounding large integers.
    return type(value) is float or type(value) is int and abs(value) <= 2**53 - 1


def valid_label(value) -> bool:
    return type(value) is str and 0 < len(value) <= 80 and value.isprintable()


def metric_name(name: str) -> bool:
    parts = re.findall(r"[a-z0-9]+", name.casefold())
    return ("id" not in parts and name.casefold() not in ("year", "month", "day") and
            bool(set(parts) & {"revenue", "spend", "count", "counts", "total", "units", "quantity", "price", "average", "avg", "sales", "duration", "milliseconds", "amount", "customers", "invoices"}))


def make_series(result: ResultFrame, cols: list[int], indices: list[int], labels: list[str] | None = None):
    found = []
    for i, col in enumerate(cols):
        vals = [result.frame.iat[r, col] for r in indices]
        if not all(chart_number(v) for v in vals) or not valid_label(result.columns[col]):
            return None
        found.append(ChartSeries(column_index=col, label=labels[i] if labels else result.columns[col], values=vals))
    return found


def suggest_chart(result: ResultFrame) -> Suggestion | None:
    # Never select or sample an arbitrary subset of results to manufacture a chart.
    n = len(result.rows)
    if result.truncated or n < 2 or n > MAX_TIME_POINTS:
        return None
    names = [x.casefold() for x in result.columns]
    indices = list(range(n))
    wanted = ("genre", "latest_year", "latest_revenue", "previous_year", "previous_revenue")
    if n <= MAX_CATEGORIES and all(names.count(name) == 1 for name in wanted):
        g, ly, lr, py, pr = [names.index(name) for name in wanted]
        labels = [r[g] for r in result.rows]
        years = {(r[ly], r[py]) for r in result.rows}
        if all(valid_label(v) for v in labels) and len(set(labels)) == n and len(years) == 1:
            latest, prior = next(iter(years))
            if type(latest) is int and type(prior) is int and latest == prior + 1:
                series = make_series(result, [lr, pr], indices, [str(latest), str(prior)])
                if series:
                    return Suggestion("grouped_bar", "Recorded revenue by returned genre", g, indices, labels, series)
    # Generic chart: only a clear two-column dimension / measure result.
    if len(names) != 2 or len(set(names)) != 2:
        return None
    for x, y in ((0, 1), (1, 0)):
        if not metric_name(names[y]) or not valid_label(result.columns[x]):
            continue
        labels = [r[x] for r in result.rows]
        if len(set(labels)) != n:
            continue
        if names[x] in ("year", "calendar_year", "invoice_year") and all(type(v) is int and 1 <= v <= 9999 for v in labels):
            order = sorted(indices, key=lambda i: labels[i])
            vals = [labels[i] for i in order]
            series = make_series(result, [y], order)
            if series:
                return Suggestion("line", f"{result.columns[y]} by {result.columns[x]}", x, order, vals, series, vals)
        if names[x] in ("date", "invoice_date", "day", "as_of") and all(valid_label(v) for v in labels):
            try:
                dates = [date.fromisoformat(v) for v in labels if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v)]
            except ValueError:
                dates = []
            if len(dates) == n:
                order = sorted(indices, key=lambda i: dates[i])
                series = make_series(result, [y], order)
                if series:
                    return Suggestion("line", f"{result.columns[y]} by {result.columns[x]}", x, order,
                                      [labels[i] for i in order], series, [dates[i] for i in order])
        if n <= MAX_CATEGORIES and all(valid_label(v) for v in labels) and names[x] not in ("date", "day", "month", "year", "invoice_date", "as_of"):
            series = make_series(result, [y], indices)
            if series:
                return Suggestion("bar", f"{result.columns[y]} by {result.columns[x]}", x, indices, labels, series)
    return None


def render_chart(result: ResultFrame) -> ChartPayload | None:
    suggestion = suggest_chart(result)
    if suggestion is None:
        return None
    fig = None
    with PLOT_LOCK, plt.rc_context({"text.parse_math": False}):
        try:
            fig, ax = plt.subplots(figsize=(8.5, 4.8), layout="constrained")
            colors = ("#356c91", "#c77839")
            ax.set_title(suggestion.title, loc="left", fontsize=13, fontweight="normal")
            ax.set_xlabel(result.columns[suggestion.x_index])
            if suggestion.kind == "line":
                ax.plot(suggestion.x_values, suggestion.series[0].values, color=colors[0], marker="o", linewidth=1.7)
                if len(suggestion.labels) <= 12:
                    ax.set_xticks(suggestion.x_values, [str(v) for v in suggestion.labels], rotation=30, ha="right")
                ax.set_ylabel(suggestion.series[0].label)
            else:
                positions = list(range(len(suggestion.labels)))
                if suggestion.kind == "grouped_bar":
                    for i, series in enumerate(suggestion.series):
                        ax.bar([p + (i - 0.5) * 0.36 for p in positions], series.values, width=0.36, label=series.label, color=colors[i])
                    ax.legend(frameon=False)
                    ax.set_ylabel("Revenue (recorded units)")
                else:
                    ax.bar(positions, suggestion.series[0].values, color=colors[0], width=0.65)
                    ax.set_ylabel(suggestion.series[0].label)
                ax.set_xticks(positions, suggestion.labels, rotation=30, ha="right")
                ax.axhline(0, color="#626262", linewidth=0.7)
                low, high = ax.get_ylim()
                ax.set_ylim(min(0, low), max(0, high))
            ax.grid(axis="y", alpha=0.2)
            ax.set_axisbelow(True)
            ax.spines[["top", "right"]].set_visible(False)
            with io.BytesIO() as buf:
                fig.savefig(buf, format="png", dpi=125, facecolor="white")
                png = buf.getvalue()
            if len(png) > MAX_PNG_BYTES:
                return None
            return ChartPayload(kind=suggestion.kind, title=suggestion.title, x_column_index=suggestion.x_index,
                                x_labels=suggestion.labels, row_indices=suggestion.indices, series=suggestion.series,
                                image_png_base64=base64.b64encode(png).decode("ascii"))
        except Exception as exc:
            LOG.warning("Chart suppressed (%s)", type(exc).__name__)
            return None
        finally:
            if fig is not None:
                plt.close(fig)
