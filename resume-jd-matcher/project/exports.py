"""In-memory neutral exports; never use uploaded file names as output paths."""
import csv
import io
import re
import unicodedata
from zipfile import ZipFile, ZIP_DEFLATED

def csv_safe(value):
    if value is None: return ""
    if not isinstance(value,str): return value
    # Defend against formulas after leading spaces/control characters.
    cleaned="".join(c for c in value if unicodedata.category(c) not in {"Cc","Cf"})
    if cleaned.lstrip().startswith(("=","+","-","@")) or value.startswith(("\t","\r","\n")):
        return "'"+cleaned
    return cleaned

def comparison_rows(batch):
    rows=[]
    for item in batch.items:
        card=item.scorecard;m=item.metrics
        must=card.must_have_coverage;nice=card.nice_to_have_coverage
        rows.append({"Review ID":item.review_id,"Synthetic source":card.candidate_document_id if card.candidate_document_id!="LOCAL-REJECTED" else None,
            "Status":card.processing.status,"Observed must-have":f"{must.supported}/{must.total}" if must else None,
            "Unknown must-have":must.unknown if must else None,
            "Observed nice-to-have":f"{nice.supported}/{nice.total}" if nice else None,
            "Evidence score":round(card.score,4) if card.score is not None else None,
            "Definitive must-have fraction":must.fraction if must else None,
            "Deterministic component":next((c.value for c in card.components if c.basis=="deterministic"),None),
            "Verified rubric component":next((c.value for c in card.components if c.basis=="verified_rubric"),None),
            "Minimum role-window comparison":card.minimum_experience.status if card.minimum_experience else None,
            "Extraction attempts":m.extraction_attempts,"Validation retries":m.validation_retries,
            "Service calls":len(m.calls),"Retry service seconds":round(sum(c.seconds for c in [v for v in m.calls if v.phase=="extraction"][1:]),4),
            "Elapsed seconds":round(m.elapsed_seconds,4),"Provider":m.provider,"Model":m.model,
            "Input tokens":m.input_tokens,"Output tokens":m.output_tokens,"Estimated USD":m.estimated_usd,
            "Warnings":"; ".join(card.processing.warnings),"Scope":"Individual evidence review; not a hiring decision"})
    return rows

def comparison_csv(batch):
    rows=comparison_rows(batch)
    buffer=io.StringIO(newline="")
    writer=csv.DictWriter(buffer,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    for row in rows: writer.writerow({k:csv_safe(v) for k,v in row.items()})
    return buffer.getvalue().encode("utf-8")

def shown(value):
    return "Unknown / unavailable" if value is None else str(value)

def md(value):
    # Escape markdown syntax and HTML; protect even the trusted synthetic strings.
    return re.sub(r"([\\`*_{}\[\]<>|#!+\-])",r"\\\1",shown(value).replace("\r"," ").replace("\n"," "))

def metrics_lines(m):
    lines=[f"- Provider / requested model: {md(m.provider)} / {md(m.model)}",
           f"- Document elapsed seconds: {m.elapsed_seconds:.4f}",
           f"- Extraction attempts: {m.extraction_attempts}; validation retries: {m.validation_retries}; service calls: {len(m.calls)}",
           f"- Input tokens: {shown(m.input_tokens)}; output tokens: {shown(m.output_tokens)}",
           f"- Estimated USD (live reported usage only): {md(m.estimated_usd)}"]
    if m.pricing_as_of: lines.append(f"- Pricing snapshot: {md(m.pricing_as_of)}; {md(m.pricing_source)}")
    retry_seconds=sum(c.seconds for c in [v for v in m.calls if v.phase=="extraction"][1:])
    lines.append(f"- Retry service time (subsequent extraction calls): {retry_seconds:.4f}s")
    if m.attempt_outcomes: lines.append("- Extraction attempt outcomes: "+md(", ".join(m.attempt_outcomes)))
    if m.blocked: lines.append("- Calls blocked: "+md(", ".join(m.blocked)))
    for i,c in enumerate(m.calls,1):
        lines.append(f"- Call {i}: {md(c.phase)}, {md(c.status)}, {c.seconds:.4f}s; tokens {shown(c.input_tokens)} / {shown(c.output_tokens)}")
    return lines

def scorecard_markdown(item,batch):
    c=item.scorecard
    lines=[f"# Evidence review — {item.review_id}","Individual self-assessment / synthetic review only; not hiring suitability or a recommendation.",
           f"- Status: {md(c.processing.status)}",f"- Candidate source: {md(c.candidate_document_id)}",
           f"- JD source: {md(c.job_document_id)}",f"- Canonical candidate view: {md(c.candidate_view_id)}",
           f"- Canonical JD view: {md(c.job_view_id)}",f"- Evidence score: {md(c.score)}",
           "","## Components"]
    for comp in c.components: lines.append(f"- {md(comp.name)}: {md(comp.value)} × {comp.weight}")
    if c.score is not None: lines.append(f"- 100 × (0.60 × {c.components[0].value} + 0.40 × {c.components[1].value}) = {c.score:.4f}")
    else: lines.append("- Combined score withheld; no unsupported zero substituted.")
    for name,cov in (("Must-have",c.must_have_coverage),("Nice-to-have",c.nice_to_have_coverage)):
        if cov: lines.append(f"- {name}: {cov.supported}/{cov.total} observed; {cov.unknown} unknown; definitive fraction {shown(cov.fraction)}")
    lines.extend(["","## Experience (role windows, not continuous tenure)"])
    if c.experience:
        for name,bounds in (("Total",c.experience.total_bounds),("Relevant",c.experience.relevant_role_window_bounds)):
            if bounds: lines.append(f"- {name}: {shown(bounds.lower_days)}–{shown(bounds.upper_days)} days (as of {c.experience.as_of})")
        lines.extend("- "+md(w) for w in c.experience.uncertainty)
    if c.minimum_experience: lines.append(f"- Minimum comparison: {md(c.minimum_experience.status)} — {md(c.minimum_experience.note)}")
    lines.extend(["","## Requirements and verified evidence"])
    by_id={r.requirement_id:r for r in c.rubric}
    for match in c.matches:
        item_r=by_id[match.requirement_id]
        lines.append(f"- {md(match.criterion)} ({md(match.category)}, {md(match.requirement_id)}): {md(match.method)}; {md(item_r.effective_status)}; credit {shown(item_r.verified_credit)}; {md(item_r.verification_note)}")
        for e in item_r.evidence:
            lines.append(f"  - Quote: {md(e.quote)} — {md(e.document_id)} / {md(e.view_id)} [{e.start_offset}, {e.end_offset})")
    if not c.matches: lines.append("- No verified requirement-level matches; inspect warnings.")
    lines.extend(["","## Self-assessment questions"])
    for g in item.guidance:
        lines.append(f"- {md(g.criterion)} ({md(g.requirement_id)}, {md(g.status)}): {md(g.question)}")
        for e in g.evidence: lines.append(f"  - Linked source: {md(e.quote)} — {md(e.document_id)} / {md(e.view_id)} [{e.start_offset}, {e.end_offset})")
    lines.extend(["","## Warnings and limitations"])
    lines.extend("- "+md(w) for w in c.processing.warnings+c.limitations)
    lines.extend(["","## Document metrics (JD reported separately)"]+metrics_lines(item.metrics))
    lines.extend(["","## Shared JD metrics (once per batch; not allocated to each candidate)"]+metrics_lines(batch.job_metrics))
    return "\n".join(lines)+"\n"

def scorecards_zip(batch):
    buffer=io.BytesIO()
    with ZipFile(buffer,"w",compression=ZIP_DEFLATED) as archive:
        archive.writestr("comparison.csv",comparison_csv(batch))
        for item in batch.items:
            if not re.fullmatch(r"DOC-\d{3}",item.review_id): raise ValueError("invalid_review_id")
            archive.writestr(item.review_id+".md",scorecard_markdown(item,batch))
    return buffer.getvalue()
