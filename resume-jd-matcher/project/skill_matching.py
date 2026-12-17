"""Conservative technical-skill equivalence, not suitability or proficiency inference."""
from pathlib import Path
import unicodedata

from rapidfuzz import fuzz
import yaml

from schemas import Coverage, MatchDetail, Requirement

ROOT = Path(__file__).resolve().parent
FUZZY_THRESHOLD = 90.0
FUZZY_MARGIN = 5.0
FUZZY_MIN_LENGTH = 5

def normalize_skill(value: str) -> str:
    """Keep semantic punctuation (+, #, . and hyphen); use explicit aliases."""
    value = unicodedata.normalize("NFKC", value).casefold()
    value = value.translate(str.maketrans({"–":"-","—":"-","−":"-","‐":"-","‑":"-"}))
    return " ".join(value.strip().rstrip(".,;:").split())

class SkillMap:
    def __init__(self, path=ROOT / "skills_map.yaml"):
        source = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        if source["version"] != 1 or not isinstance(source["skills"],dict):
            raise ValueError("unsupported skill vocabulary")
        self.canonical = {}; self.lookup = {}; self.aliases = {}
        for canonical, aliases in source["skills"].items():
            if not isinstance(canonical,str) or not isinstance(aliases,list) or not all(isinstance(a,str) for a in aliases):
                raise ValueError("invalid skill vocabulary entry")
            key=normalize_skill(canonical)
            if not key or key in self.canonical:
                raise ValueError("duplicate canonical skill")
            self.canonical[key]=canonical
            self.aliases[canonical]=tuple(dict.fromkeys(normalize_skill(a) for a in [canonical,*aliases]))
            for alias in self.aliases[canonical]:
                if not alias or (alias in self.lookup and self.lookup[alias]!=canonical):
                    raise ValueError("ambiguous skill alias in vocabulary")
                self.lookup[alias]=canonical

    def resolve(self, value: str):
        return self.lookup.get(normalize_skill(value))

    def forms(self, canonical: str):
        return self.aliases.get(canonical,())

    def suggest(self, value: str):
        key=normalize_skill(value)
        if key in self.lookup or len(key)<FUZZY_MIN_LENGTH:
            return None, None, False
        scores=[]
        for canonical,forms in self.aliases.items():
            score=max((fuzz.ratio(key,f) for f in forms if len(f)>=FUZZY_MIN_LENGTH),default=0)
            scores.append((score,canonical))
        scores.sort(key=lambda x:(-x[0],x[1]))
        best,canonical=scores[0]
        if best<FUZZY_THRESHOLD:
            return None,None,False
        ambiguous=len(scores)>1 and best-scores[1][0]<FUZZY_MARGIN
        return (None if ambiguous else canonical),best/100,ambiguous

def match_requirement(requirement: Requirement, category: str, skills: list[str] | None,
                      vocabulary: SkillMap) -> MatchDetail:
    term=requirement.text
    target=vocabulary.resolve(term)
    base={"requirement_id":requirement.requirement_id,"criterion":term,"category":category,"canonical":target}
    def result(method, candidate=None, confidence=None, supported=False):
        return MatchDetail(**base,method=method,candidate_skill=candidate,confidence=confidence,supported=supported)
    if target is None or skills is None:
        return result("unknown")
    # Prefer normalized exact lexical match over a canonical alias; known distinct
    # canonical skills never enter fuzzy matching.
    for s in skills:
        if vocabulary.resolve(s)==target and normalize_skill(s)==normalize_skill(term):
            return result("exact",s,1.0,True)
    for s in skills:
        if vocabulary.resolve(s)==target:
            return result("alias",s,1.0,True)
    candidates=[]; uncertain=False
    for s in skills:
        if vocabulary.resolve(s) is not None:
            continue
        proposed,confidence,ambiguous=vocabulary.suggest(s)
        uncertain=uncertain or ambiguous
        if proposed==target:
            candidates.append((confidence,s))
    if candidates:
        confidence,spelling=sorted(candidates,key=lambda x:(-x[0],normalize_skill(x[1])))[0]
        return result("fuzzy_suggestion",spelling,confidence)
    return result("ambiguous" if uncertain else "no_match")

def canonical_duplicate_requirements(requirements, vocabulary):
    keys=[vocabulary.resolve(r.text) or normalize_skill(r.text) for r in requirements]
    return len(keys)!=len(set(keys))

def coverage_for(requirements, matches):
    """Unknown and empty sets have no definitive scalar coverage."""
    if requirements is None:
        return None
    supported=sum(m.supported for m in matches)
    total=len(requirements)
    if len(matches)!=total:
        raise ValueError("coverage inventory mismatch")
    unknown=total-supported
    return Coverage(total=total,supported=supported,unknown=unknown,
                    fraction=1.0 if total and not unknown else None,
                    observed_fraction=supported/total if total else None)
