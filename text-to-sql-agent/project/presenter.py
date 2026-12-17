"""Deterministic prose: no provider-generated numerical statements."""

from contracts import AgentState
from result_frame import ResultFrame


def concise_text(value: object, length: int = 120) -> str:
    text = " ".join(str(value).split())
    return text if len(text) <= length else text[:length - 1] + "…"


def present_result(result: ResultFrame) -> str:
    count = len(result.rows)
    if not count:
        return "The query returned no rows."
    if result.truncated:
        return f"The query returned {count} rows; the 200-row cap was reached and additional rows may exist."
    names = [c.casefold() for c in result.columns]
    required = ("genre", "latest_year", "latest_revenue", "previous_year", "previous_revenue")
    if all(names.count(name) == 1 for name in required):
        g, ly, lr, py, pr = (names.index(name) for name in required)
        if all(type(row[g]) is str and type(row[ly]) is int and type(row[py]) is int
               and type(row[lr]) in (int, float) and type(row[pr]) in (int, float)
               for row in result.rows) and len({(r[ly], r[py]) for r in result.rows}) == 1:
            row = max(result.rows, key=lambda item: item[lr])
            return (f"Among the {count} returned genres, {concise_text(row[g])} has the highest returned "
                    f"{row[ly]} revenue ({row[lr]}), compared with {row[pr]} in {row[py]}. "
                    "The table contains the recorded values for every returned genre.")
    if count == 1 and len(result.columns) == 1:
        value = result.rows[0][0]
        if value is None:
            return f"The returned value for {concise_text(result.columns[0])} is NULL (no value)."
        if isinstance(value, str) and len(value) > 120:
            return "The query returned one text value; see the result table for the complete value."
        return f"The returned value for {concise_text(result.columns[0])} is {concise_text(value)}."
    first = result.rows[0]
    preview = "; ".join(f"{concise_text(name, 45)} = {concise_text(value, 80) if value is not None else 'NULL'}"
                        for name, value in zip(result.columns[:3], first[:3]))
    return (f"The query returned {count} {'row' if count == 1 else 'rows'}. "
            f"First returned row ({'first three fields' if len(first) > 3 else 'values'}): {preview}.")


def context_notes(state: AgentState) -> list[str]:
    """Known glossary definitions supplied to the generator, not inferred success."""
    ids = {match["id"] for match in state.get("glossary_matches", [])}
    date = state.get("date_context") or {}
    notes = []
    if "revenue" in ids:
        notes.append("Revenue/spend definition supplied: invoice-line unit price × quantity, summed.")
    if "customer_country" in ids:
        notes.append("Customer country definition supplied: Customer.Country, not invoice billing country.")
    if "active_customer" in ids:
        notes.append("Active-customer definition supplied: at least one invoice in the preceding 12 months, anchored to the latest invoice date unless specified otherwise.")
    if "latest_year" in ids or "previous_year" in ids:
        if date.get("latest_calendar_year") and date.get("previous_calendar_year") and date.get("as_of_date"):
            notes.append(f"Data-relative calendar definition supplied: latest year {date['latest_calendar_year']}, previous year {date['previous_calendar_year']}; data ends {date['as_of_date']}. Recorded totals are not annualized.")
    return notes
