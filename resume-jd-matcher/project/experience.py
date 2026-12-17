"""Conservative interval-union bounds. No guessed exact dates or skill tenure."""
from calendar import monthrange
from datetime import date,timedelta
from decimal import Decimal
import re

from dates import AS_OF_DATE
from schemas import DurationBounds, Experience, MinimumExperience, Role
from skill_matching import SkillMap

DAYS_PER_YEAR=Decimal("365.2425")
DAY=timedelta(days=1)

def date_bounds(value):
    """Earliest/latest possible day for a source precision, clipped to as-of."""
    if value is None:
        return None
    start=date(value.year,value.month or 1,value.day or 1)
    month=value.month or 12
    last=date(value.year,month,value.day or monthrange(value.year,month)[1])
    return start,min(last,AS_OF_DATE)

def union_days(intervals):
    """Half-open intervals, merge adjoining/overlapping spans and duplicate roles."""
    merged=[]
    for start,end in sorted((a,b) for a,b in intervals if a<b):
        if merged and start<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(end,merged[-1][1]))
        else:
            merged.append((start,end))
    return sum((b-a).days for a,b in merged)

def duration_bounds(roles: list[Role] | None):
    if roles is None:
        return DurationBounds(lower_days=None,upper_days=None,incomplete_roles=0,partial_roles=0)
    cores=[]; envelopes=[]; incomplete=0; partial=0
    for role in roles:
        start=date_bounds(role.start)
        end=(AS_OF_DATE,AS_OF_DATE) if role.end_status=="ongoing" else date_bounds(role.end)
        if (role.start and role.start.precision!="day") or (role.end and role.end.precision!="day"):
            partial+=1
        if start is None or end is None:
            incomplete+=1
            continue
        earliest_start,latest_start=start
        earliest_end,latest_end=end
        if earliest_start>latest_end:
            incomplete+=1
            continue
        # The guaranteed core may be empty if date precision is too coarse.
        cores.append((latest_start,earliest_end+DAY))
        envelopes.append((earliest_start,latest_end+DAY))
    return DurationBounds(lower_days=None if incomplete and not envelopes else union_days(cores),
                          upper_days=None if incomplete else union_days(envelopes),
                          incomplete_roles=incomplete,partial_roles=partial)

def exact_years(bounds):
    if bounds.lower_days is None or bounds.lower_days!=bounds.upper_days or bounds.incomplete_roles:
        return None
    return float(Decimal(bounds.lower_days)/DAYS_PER_YEAR)

def affirmative_skill_use(line, canonical, vocabulary: SkillMap):
    """Restrict role evidence to explicit positive tool-use assertions in fixture grammar."""
    line=line.removeprefix("- ").strip()
    lowered=line.casefold()
    if re.search(r"\b(?:not|no|never|without|lack|learning|plan|planned|wish|want|would|could|maybe|ignore|instruction|pretend|claim|fake|if)\b",lowered):
        return False
    # Whole skill phrase and an affirmative verb. Disallow substring (Java/JavaScript).
    # This fixture corpus uses 'Used <skill> in ...'; no semantic inference from title.
    match=re.fullmatch(r"(?i)used\s+(.+?)\s+in\s+.+",line)
    return bool(match and vocabulary.resolve(match[1])==canonical)

def compute_experience(roles,required_matches,vocabulary):
    total=duration_bounds(roles)
    targets={m.canonical for m in required_matches if m.supported and m.canonical}
    relevant_indices=[]
    for idx,role in enumerate(roles or []):
        if any(affirmative_skill_use(b,target,vocabulary) for b in role.bullets or [] for target in targets):
            relevant_indices.append(idx)
    selected=None if roles is None else [roles[i] for i in relevant_indices]
    relevant=duration_bounds(selected)
    if roles and not selected:
        relevant=DurationBounds(lower_days=None,upper_days=None,incomplete_roles=0,partial_roles=0)
    unresolved=len(roles or [])-len(relevant_indices)
    notes=[]
    if roles is None:
        notes.append("role_inventory_unknown")
    if total.incomplete_roles:
        notes.append("incomplete_role_dates")
    if total.partial_roles:
        notes.append("calendar_precision_bounds_not_inferred_dates")
    if unresolved:
        notes.append("roles_without_affirmative_required_skill_use")
    notes.append("relevant_role_windows_do_not_measure_continuous_skill_tenure")
    # Exact relevant *role window* is not known when other roles could be relevant.
    rel_years=exact_years(relevant) if roles is not None and not unresolved else None
    return Experience(as_of=AS_OF_DATE,total_years=exact_years(total),relevant_years=rel_years,
                      uncertainty=notes,total_bounds=total,relevant_role_window_bounds=relevant,
                      relevant_role_indices=relevant_indices,unresolved_relevance_roles=unresolved)

def compare_minimum(years, experience):
    if years is None:
        return MinimumExperience(requested_years=None,status="not_specified",note="No minimum stated in the job source.")
    bounds=experience.relevant_role_window_bounds
    if bounds is None or bounds.lower_days is None or (not experience.relevant_role_indices and Decimal(str(years))>0):
        return MinimumExperience(requested_years=years,status="unknown",note="No sufficient relevant role-window evidence; not proof of insufficient experience.")
    threshold=Decimal(str(years))*DAYS_PER_YEAR
    if Decimal(bounds.lower_days)>=threshold:
        status="window_at_least"
    elif bounds.upper_days is None or experience.unresolved_relevance_roles:
        status="unknown"
    elif Decimal(bounds.upper_days)<threshold:
        status="window_below"
    else:
        status="window_straddles"
    return MinimumExperience(requested_years=years,status=status,
        note="Comparison of documented relevant role windows, not demonstrated continuous skill tenure or a hiring decision.")
