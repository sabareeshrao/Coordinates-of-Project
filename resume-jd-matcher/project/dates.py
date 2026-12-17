"""Lossless parsing of supported source date strings, without guessing ambiguous days."""
import re
from calendar import month_name, month_abbr
from datetime import date

AS_OF_DATE = date(2026, 12, 16)
UNKNOWN = {"", "unknown", "not stated", "n/a", "na", "not available", "unspecified"}
ONGOING = {"present", "current", "ongoing", "now", "to date"}
MONTHS = {n.lower(): i for i, n in enumerate(month_name) if i}
MONTHS.update({n.lower(): i for i, n in enumerate(month_abbr) if i})
MONTHS["sept"] = 9

def marker(value):
    return value.strip().casefold().rstrip(".") if isinstance(value, str) else None

def payload(year, month=None, day=None):
    return {"year": int(year), "month": None if month is None else int(month),
            "day": None if day is None else int(day),
            "precision": "day" if day is not None else "month" if month is not None else "year"}

def parse_date(value, *, allow_ongoing=False):
    """Dict/PartialDate passthrough; known textual forms -> explicit precision, or None."""
    if not isinstance(value, str):
        return value
    text = " ".join(value.strip().replace(",", " ").split())
    key = marker(text)
    if key in UNKNOWN or (allow_ongoing and key in ONGOING):
        return None
    if key in ONGOING:
        raise ValueError("ongoing marker is valid only for end dates")
    m = re.fullmatch(r"(\d{4})(?:[-/](\d{1,2})(?:[-/](\d{1,2}))?)?", text)
    if m:
        return payload(*m.groups())
    m = re.fullmatch(r"(\d{1,2})[-/](\d{4})", text)
    if m:
        return payload(m[2], m[1])
    m = re.fullmatch(r"(\d{1,2})[-/](\d{1,2})[-/](\d{4})", text)
    if m:
        first, second, year = map(int, m.groups())
        if first > 12 and second <= 12:
            return payload(year, second, first)
        if second > 12 and first <= 12:
            return payload(year, first, second)
        raise ValueError("ambiguous or invalid numeric day/month; require explicit date precision")
    month_pattern = r"([A-Za-z]+)\.?"
    m = re.fullmatch(month_pattern + r"[- ](\d{4})", text)
    if m and m[1].lower() in MONTHS:
        return payload(m[2], MONTHS[m[1].lower()])
    m = re.fullmatch(r"(\d{4})[- ]" + month_pattern, text)
    if m and m[2].lower() in MONTHS:
        return payload(m[1], MONTHS[m[2].lower()])
    m = re.fullmatch(month_pattern + r" (\d{1,2}) (\d{4})", text)
    if m and m[1].lower() in MONTHS:
        return payload(m[3], MONTHS[m[1].lower()], m[2])
    m = re.fullmatch(r"(\d{1,2}) " + month_pattern + r" (\d{4})", text)
    if m and m[2].lower() in MONTHS:
        return payload(m[3], MONTHS[m[2].lower()], m[1])
    raise ValueError("unsupported or ambiguous source date")


def normalized_phrase(value):
    return " ".join(value.split()).casefold()
