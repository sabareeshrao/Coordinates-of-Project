"""Render citation labels from actual evidence, never model-authored URLs."""
import re
from schemas import Draft, REFUSAL


def render(draft: Draft, evidence):
    known={e["id"]:e for e in evidence}
    if draft.refused or not draft.claims:
        return REFUSAL,[]
    paragraphs,citations=[],{}
    for claim in draft.claims:
        if not claim.text.strip() or re.search(r"[\[\]<>]|https?://",claim.text,re.I) or any(i not in known for i in claim.evidence_ids):
            return REFUSAL,[]
        tags=[]
        for i in dict.fromkeys(claim.evidence_ids):
            e=known[i]
            tags.append(f"[{e['file']} p.{e['page']}]" if e["source"]=="document" else f"[web {i}]")
            citations[i]=e
        paragraphs.append(claim.text.strip()+" "+" ".join(dict.fromkeys(tags)))
    return "\n\n".join(paragraphs),list(citations.values())
