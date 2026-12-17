"""Execution-result comparator, never a SQL text similarity metric."""

from decimal import Decimal
import math
import re

ABS_TOLERANCE = Decimal("0.000001")


def normalized_column(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.casefold())


def column_alignment(expected: list[str], actual: list[str]) -> tuple[list[int], str] | None:
    """Exact width; reorder only if complete unique normalized names match.

    Otherwise preserve requested projection order, allowing different aliases.
    Never search permutations by matching values.
    """
    if not expected or len(expected) != len(actual):
        return None
    left, right = map(lambda xs: [normalized_column(n) for n in xs], (expected, actual))
    if all(left) and len(set(left)) == len(left) and len(set(right)) == len(right) and set(left) == set(right):
        return [right.index(n) for n in left], "unique_normalized_names"
    return list(range(len(expected))), "positional_aliases"


def same_value(a, b) -> bool:
    if a is None or b is None:
        return a is None and b is None
    if type(a) is int and type(b) is int:
        return a == b
    if type(a) in (int, float) and type(b) in (int, float):
        if type(a) is float and not math.isfinite(a) or type(b) is float and not math.isfinite(b):
            return False
        # Preserve large SQLite integer precision, no relative tolerance that
        # grows with magnitude, no monetary rounding beyond gold SQL semantics.
        return abs(Decimal(str(a)) - Decimal(str(b))) <= ABS_TOLERANCE
    return type(a) is str and type(b) is str and a == b


def same_row(a, b) -> bool:
    return len(a) == len(b) and all(same_value(x, y) for x, y in zip(a, b))


def same_multiset(expected, actual) -> bool:
    """One-to-one maximum matching, including duplicate rows and overlapping tolerance."""
    if len(expected) != len(actual):
        return False
    edges = [[j for j, row in enumerate(actual) if same_row(want, row)] for want in expected]
    matched = {}

    def augment(i, visited):
        for j in edges[i]:
            if j in visited:
                continue
            visited.add(j)
            if j not in matched or augment(matched[j], visited):
                matched[j] = i
                return True
        return False

    return all(augment(i, set()) for i in sorted(range(len(expected)), key=lambda i: len(edges[i])))


def compare_results(expected: dict, actual: dict, ordered: bool) -> dict:
    result = {"match": False, "ordered": ordered, "alignment": None, "reason": None}
    if actual.get("truncated"):
        return {**result, "reason": "possibly_truncated"}
    alignment = column_alignment(expected["columns"], actual["columns"])
    if alignment is None:
        return {**result, "reason": "column_count"}
    order, method = alignment
    result["alignment"], result["column_indices"] = method, order
    left = expected["rows"]
    if any(len(row) != len(order) for row in left + actual["rows"]):
        return {**result, "reason": "row_width"}
    right = [[row[j] for j in order] for row in actual["rows"]]
    if len(left) != len(right):
        return {**result, "reason": "row_count"}
    matched = all(same_row(a, b) for a, b in zip(left, right)) if ordered else same_multiset(left, right)
    return {**result, "match": matched, "reason": "match" if matched else "row_values_or_order"}
