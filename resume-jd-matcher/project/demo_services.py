"""Deterministic offline services for the explicit shipped synthetic grammar, not an LLM."""
import re

from dates import marker, ONGOING, UNKNOWN
from extraction import ProviderResponse, ProviderFault, FaultCode
from grounding import section_values
from privacy import FixtureRegistry
from schemas import Candidate

class SyntheticService:
    label="scripted_offline"
    model="synthetic-grammar-v1"

    def __init__(self,registry=None,*,exercise_retry=False):
        self.registry=registry or FixtureRegistry()
        self.exercise_retry=exercise_retry

    def extract_once(self,view,response_model,feedback):
        if not self.registry.verify(view):
            raise ProviderFault(FaultCode.PRIVACY)
        # Intentionally malformed first response for R001 in the interactive demo.
        # The actual Batch 2 validation loop, not this service, performs the retry.
        if self.exercise_retry and view.document_id=="R001" and not feedback:
            return ProviderResponse({"document_id":view.document_id})
        lines=view.text.splitlines()
        def value(label):
            return next(iter(section_values(lines,(label,))),None)
        def listed(label,separator):
            section=value(label)
            if section is None: return None
            if section.casefold().rstrip(".")=="none": return []
            return [x.strip().rstrip(".") for x in re.split(separator,section) if x.strip()]
        if response_model is Candidate:
            roles=[]
            for index,line in enumerate(lines):
                parts=[x.strip() for x in line.split("|")]
                if len(parts)!=3: continue
                start,end=parts[2].split(" - ")
                bullets=[]
                for bullet in lines[index+1:]:
                    if not bullet.startswith("- "): break
                    bullets.append(bullet[2:])
                roles.append(dict(title=parts[0],company=parts[1],start=start,end=end,
                                  end_status="ongoing" if marker(end) in ONGOING else "unknown" if marker(end) in UNKNOWN else "ended",
                                  bullets=bullets))
            return ProviderResponse(dict(document_id=view.document_id,summary=value("PROFILE"),
                skills=listed("SKILLS",r",|;"),experience=roles if roles or value("EXPERIENCE")=="none" else None,
                education=None,certifications=listed("CERTIFICATION",r";")))
        def requirements(label):
            items=listed(label,r";")
            return None if items is None else [{"requirement_id":f"REQ-DEMO-{label[0]}-{i+1}","text":s} for i,s in enumerate(items)]
        minimum=value("Minimum relevant experience")
        number=re.fullmatch(r"(\d+(?:\.\d+)?)\s+years?\.?",minimum or "",re.I)
        return ProviderResponse(dict(document_id=view.document_id,title=lines[1],
            must_have=requirements("Must have"),nice_to_have=requirements("Nice to have"),
            min_relevant_years=float(number[1]) if number else None,responsibilities=listed("Responsibilities",r";")))

    def propose(self,view,job_view,job,matches):
        if not self.registry.verify(view) or not self.registry.verify(job_view):
            raise ProviderFault(FaultCode.PRIVACY)
        items=[]
        line=next((s for s in view.text.splitlines() if s.startswith("SKILLS:")),None)
        for match in matches:
            evidence=None
            if match.supported and line:
                start=view.text.index(line)
                evidence={"document_id":view.document_id,"view_id":view.view_id,"quote":line,
                          "start_offset":start,"end_offset":start+len(line)}
            status="partial" if evidence and match.criterion=="FastAPI" else "met" if evidence else "unknown"
            items.append(dict(requirement_id=match.requirement_id,criterion=match.criterion,status=status,evidence=evidence))
        return ProviderResponse({"items":items})
