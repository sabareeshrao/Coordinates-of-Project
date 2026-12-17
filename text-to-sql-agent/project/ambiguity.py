"""Conservative deterministic checks for known ambiguous business metrics."""

import re


def focused_clarification(question: str) -> str | None:
    text = " ".join(re.findall(r"[a-z0-9]+", question.casefold()))
    metric = bool(re.search(r"\b(revenue|spend|spending|spent|invoice count|most invoices|number of invoices|units sold|units purchased|sales volume)\b", text))
    period = bool(re.search(r"\b(lifetime|all time|most recent year|latest year|previous year|prior year|most recent calendar year|20\d{2}|last \d+ (?:days?|months?|years?))\b", text))
    if re.search(r"\b(?:best|top) customers?\b", text):
        if not metric and not period:
            return "By best, do you mean highest lifetime spend, most invoices, or another metric—and over what time period?"
        if not metric:
            return "Which customer metric should be ranked: spend, invoice count, or another metric?"
        if not period:
            return "Over what time period should customers be ranked—lifetime, the latest data year, or another period?"
    if re.search(r"\bgenres?\b", text) and re.search(r"\b(?:best|performed|performance)\b", text):
        if not metric and not period:
            return "What should performance mean (revenue or units sold), and what period counts as recently?"
        if not metric:
            return "Should genre performance be measured by revenue or units sold?"
        if not period:
            return "Which date window should be used for genre performance?"
    if re.search(r"\bchurn(?:ed|ing)?\b", text):
        # A duration alone is not a churn definition. Require explicit inactivity
        # and a separate reporting window; otherwise let the user specify both.
        defined = bool(re.search(r"\b(?:no|without) (?:purchases?|invoices?|orders?) (?:for|in) (?:at least )?\d+ (?:days?|months?|years?)\b", text))
        reporting_window = bool(re.search(r"\b(?:during|as of|reporting window|reporting period|in calendar year|in 20\d{2})\b", text))
        if not (defined and reporting_window):
            return "What inactivity period defines churn, and what date window should count as recently?"
    return None
