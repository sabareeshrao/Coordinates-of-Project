"""Field-level extraction evaluation of saved, versioned synthetic outputs.

No fuzzy matching, scoring inference, provider calls or hiring conclusions.
"""
from collections import Counter
import json
import re
from pathlib import Path

from dates import parse_date, marker, ONGOING, UNKNOWN, normalized_phrase
from schemas import PartialDate

FIELDS=("title","company","start","end","skills")
MISSING=object()
INVALID={"invalid":True}

def text(value):
    return normalized_phrase(value) if isinstance(value,str) and value.strip() else None

def date_value(value,*,end=False):
    """A comparison value with exact supplied precision; invalid is not unknown."""
    if value is MISSING: return MISSING
    if value is None: return None
    if end and isinstance(value,str) and marker(value) in ONGOING:
        return "ongoing"
    if isinstance(value,str) and marker(value) in UNKNOWN: return None
    try:
        parsed=PartialDate.model_validate(parse_date(value))
        label=f"{parsed.year:04d}"
        if parsed.month is not None: label+=f"-{parsed.month:02d}"
        if parsed.day is not None: label+=f"-{parsed.day:02d}"
        return label
    except (ValueError,TypeError,AttributeError):
        return INVALID

def split_duration(value):
    """Original baseline duration string -> two dates only with unambiguous separator."""
    if value is MISSING: return MISSING,MISSING
    if value is None or (isinstance(value,str) and marker(value) in UNKNOWN): return None,None
    if not isinstance(value,str): return INVALID,INVALID
    parts=re.split(r"\s+(?:-|to)\s+|\s*[–—]\s*",value.strip(),flags=re.I)
    if len(parts)!=2:
        # Explicit four-digit year ranges only, no ambiguous ISO hyphen splitting.
        m=re.fullmatch(r"(\d{4})\s*-\s*(\d{4}|present|current|ongoing|not stated|unknown)",value.strip(),re.I)
        if not m: return INVALID,INVALID
        parts=list(m.groups())
    return date_value(parts[0]),date_value(parts[1],end=True)

def enhanced_projection(data):
    if not isinstance(data,dict):
        return {"skills":INVALID,"roles":INVALID}
    raw=data.get("experience",MISSING)
    roles=raw
    if isinstance(raw,list):
        roles=[]
        for r in raw:
            if not isinstance(r,dict) or r==INVALID:
                roles.append(INVALID);continue
            end=r.get("end",MISSING)
            status=r.get("end_status",MISSING)
            if status=="ongoing":
                end="ongoing" if end is None else INVALID
            elif status=="ended" and end is None or status=="unknown" and end not in (None,MISSING):
                end=INVALID
            elif status not in ("ended","unknown","ongoing"):
                end=INVALID
            roles.append({"title":r.get("title",MISSING),"company":r.get("company",MISSING),
                          "start":date_value(r.get("start",MISSING)),"end":date_value(end,end=True)})
    return {"skills":data.get("skills",MISSING),"roles":roles}

def baseline_projection(data):
    """Flatten every explicit original skill category; no use of summary/current_title."""
    if not isinstance(data,dict): return {"skills":INVALID,"roles":INVALID}
    source=data.get("skills",MISSING)
    if isinstance(source,dict):
        skills=[]
        for values in source.values():
            if isinstance(values,list): skills.extend(values)
            elif values is not None: skills.append(INVALID)
    else: skills=source
    raw=data.get("experience",MISSING)
    roles=raw
    if isinstance(raw,list):
        roles=[]
        for r in raw:
            if not isinstance(r,dict) or r==INVALID:
                roles.append(INVALID);continue
            start,end=split_duration(r.get("duration",MISSING))
            roles.append({"title":r.get("title",MISSING),"company":r.get("company",MISSING),"start":start,"end":end})
    return {"skills":skills,"roles":roles}

def metric(tp,fp,fn):
    return {"tp":tp,"fp":fp,"fn":fn,"predicted":tp+fp,"gold":tp+fn,
            "precision":tp/(tp+fp) if tp+fp else None,"recall":tp/(tp+fn) if tp+fn else None,
            "f1":2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None}

def compare_record(gold,row,kind):
    # Invalid whole/failed extraction contributes no accepted predictions; known
    # source items still count as missed. Invalid field values in accepted raw
    # output count as unsupported predictions, not silently dropped.
    accepted=row.get("status") in ({"validated"} if kind=="enhanced" else {"parsed"})
    projection=(enhanced_projection if kind=="enhanced" else baseline_projection)(row.get("data")) if accepted else {"skills":MISSING,"roles":MISSING}
    expected={f:set() for f in FIELDS};observed={f:set() for f in FIELDS};invalid=Counter()
    known_slots={"start":{},"end":{}}
    for skill in gold["skills"] or []: expected["skills"].add(text(skill["value"]))
    for role in gold["roles"] or []:
        anchor=(text(role["title"]["value"]),text(role["company"]["value"]))
        expected["title"].add(anchor[0]);expected["company"].add(anchor[1])
        for f in ("start","end"):
            v=role[f]["value"];known_slots[f][anchor]=v
            if v is not None: expected[f].add((anchor,v))
    def add_string(f,value):
        if value is None or value is MISSING: return
        v=text(value)
        if v is None: invalid[f]+=1
        else: observed[f].add(v)
    skills=projection["skills"]
    if isinstance(skills,list):
        for v in skills: add_string("skills",v)
    elif skills is not None and skills is not MISSING: invalid["skills"]+=1
    roles=projection["roles"];predicted_slots={"start":{},"end":{}}
    if isinstance(roles,list):
        for i,role in enumerate(roles):
            if not isinstance(role,dict) or role==INVALID:
                for f in ("title","company","start","end"): invalid[f]+=1
                continue
            title,company=role.get("title",MISSING),role.get("company",MISSING)
            add_string("title",title);add_string("company",company)
            anchor=(text(title),text(company))
            for f in ("start","end"):
                v=role.get(f,MISSING)
                if v is MISSING: continue
                if v==INVALID or (v is not None and not all(anchor)):
                    invalid[f]+=1
                    if all(anchor): predicted_slots[f].setdefault(anchor,set()).add("!invalid")
                    continue
                if all(anchor):
                    predicted_slots[f].setdefault(anchor,set()).add(v)
                if v is not None: observed[f].add((anchor,v))
    elif roles is not None and roles is not MISSING:
        for f in ("title","company","start","end"): invalid[f]+=1
    fields={}
    for f in FIELDS:
        tp=len(expected[f]&observed[f])
        fields[f]=metric(tp,len(observed[f]-expected[f])+invalid[f],len(expected[f]-observed[f]))
        fields[f]["invalid_predictions"]=invalid[f]
    dates=Counter()
    for f,slots in known_slots.items():
        for anchor,value in slots.items():
            predicted=predicted_slots[f].get(anchor,set())
            if value is None:
                dates["unknown_slots"]+=1
                if predicted=={None}: dates["unknown_preserved"]+=1
                elif predicted: dates["unknown_guessed"]+=1
                else: dates["unknown_unobserved"]+=1
            elif value=="ongoing":
                dates["ongoing_slots"]+=1
                if predicted=={"ongoing"}: dates["ongoing_exact"]+=1
            else:
                dates["known_calendar_slots"]+=1
                if predicted and predicted!={None}: dates["known_claimed"]+=1
                # Exact at original precision, no extra contradictory dates.
                if predicted=={value}: dates["exact_calendar"]+=1
                elif predicted and predicted!={None}: dates["incorrect_calendar"]+=1
                else: dates["unobserved_calendar"]+=1
    inventory={}
    for f,g in (("skills",gold["skills"]),("roles",gold["roles"])):
        if g is None:
            v=projection[f]
            inventory[f]="unobserved" if v is MISSING else "preserved" if v is None else "guessed_or_explicit_empty"
    return {"id":gold["id"],"status":row.get("status","missing_output"),"fields":fields,
            "dates":dict(dates),"unknown_inventory":inventory}

def evaluate(gold,rows,kind):
    if kind not in {"enhanced","baseline"}: raise ValueError("invalid evaluation kind")
    records=gold["records"]
    ids=[r["id"] for r in records]
    by_id={r["id"]:r for r in rows}
    if len(ids)!=len(set(ids)) or len(by_id)!=len(rows) or set(by_id)-set(ids):
        raise ValueError("duplicate or unexpected benchmark IDs")
    results=[compare_record(g,by_id.get(g["id"],{}),kind) for g in records]
    fields={}
    for f in FIELDS:
        fields[f]=metric(*(sum(r["fields"][f][k] for r in results) for k in ("tp","fp","fn")))
        fields[f]["invalid_predictions"]=sum(r["fields"][f]["invalid_predictions"] for r in results)
    agg=metric(*(sum(fields[f][k] for f in FIELDS) for k in ("tp","fp","fn")))
    dates=Counter()
    for result in results: dates.update(result["dates"])
    date_report={k:dates[k] for k in ("known_calendar_slots","known_claimed","exact_calendar","incorrect_calendar","unobserved_calendar",
        "ongoing_slots","ongoing_exact","unknown_slots","unknown_preserved","unknown_guessed","unknown_unobserved")}
    date_report["exact_calendar_accuracy"]=dates["exact_calendar"]/dates["known_calendar_slots"] if dates["known_calendar_slots"] else None
    date_report["exact_given_claimed"]=dates["exact_calendar"]/dates["known_claimed"] if dates["known_claimed"] else None
    return {"documents":len(records),"statuses":dict(Counter(r["status"] for r in results)),
            "fields":fields,"micro":agg,"dates":date_report,
            "unknown_inventory":{f:dict(Counter(r["unknown_inventory"][f] for r in results if f in r["unknown_inventory"])) for f in ("skills","roles")},
            "per_document":results,
            "failure_examples":[r["id"] for r in results if any(v["fp"] or v["fn"] for v in r["fields"].values()) or r["status"] not in {"validated","parsed"}]}

def subset(gold,ids):
    ids=set(ids)
    return {**gold,"records":[r for r in gold["records"] if r["id"] in ids]}

def load_json(path): return json.loads(Path(path).read_text())
