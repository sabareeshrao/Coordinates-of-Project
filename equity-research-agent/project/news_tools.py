"""Bounded evidence retrieval. No model, article fetch, inference or instruction execution."""
from __future__ import annotations

from datetime import date, datetime, timedelta
import re
import unicodedata
from urllib.parse import urlsplit
from typing import Literal

from pydantic import Field, model_validator

from data_contracts import (ApprovedEvidence, Contract, DataBundle, Identity, NewsEvidence, Text,
                            parse_canonical_json, raw_at, stable_id)
from historical_tools import HistoricalTools, Issue, TickerRef, _fixture_projection, _identity, _issue
from provider_contracts import (NewsExclusion, ProviderFailure, ProviderRequest, safe_news_url, suspicious_news_text)
from provider_gateway import RequestAudit


class NewsItem(Contract):
    """Exact approved fictional source citation, not verification of a publisher claim."""
    article: NewsEvidence
    approval: ApprovedEvidence
    source_id: Identity
    payload_id: Identity
    source_retrieved_at: datetime
    relevance: Literal["fixture_issuer_binding"]="fixture_issuer_binding"
    trust: Literal["untrusted_source_text"]="untrusted_source_text"

    @model_validator(mode="after")
    def shape(self):
        if (self.approval.kind!="news" or self.approval.record_id!=self.article.news_id or
            self.approval.excerpt!=self.article.excerpt or not self.article.locator.startswith("fixture://v1/") or
            self.article.published_at>self.source_retrieved_at or suspicious_news_text(self.article.title) or
            suspicious_news_text(self.article.excerpt)):
            raise ValueError("Invalid fictional news evidence reference")
        return self


class NewsCandidate(Contract):
    """Local-only search result, not a verified publisher, publication or source claim."""
    candidate_id: Identity
    security_id: Identity
    source_id: Identity
    capture_id: Identity
    url: str = Field(max_length=400)
    publisher_host: str
    reported_date: date
    reported_at: datetime | None = None
    title: str | None = Field(default=None,max_length=160)
    excerpt: str | None = Field(default=None,max_length=240)
    relevance: Literal["lexical_mention_only","unknown"]
    trust: Literal["unverified_untrusted_source_text"]="unverified_untrusted_source_text"

    @model_validator(mode="after")
    def shape(self):
        if not safe_news_url(self.url,(self.publisher_host,)) or self.publisher_host!=urlsplit(self.url).hostname:
            raise ValueError("Invalid candidate source URL/host")
        if self.reported_at and (self.reported_at.utcoffset()!=timedelta(0) or self.reported_at.date()!=self.reported_date):
            raise ValueError("Candidate timestamp/date mismatch")
        if any(not v.strip() or suspicious_news_text(v) for v in (self.title,self.excerpt) if v is not None):
            raise ValueError("Unsafe untrusted candidate text")
        expected=stable_id("newscandidate",self.security_id,self.source_id,self.url,self.reported_date.isoformat(),
            self.reported_at.isoformat() if self.reported_at else None,self.title,self.excerpt)
        if self.candidate_id!=expected:
            raise ValueError("Candidate identity mismatch")
        return self


class NewsResult(Contract):
    ticker: TickerRef
    audit: RequestAudit
    status: Literal["complete","partial","no_results","unverified","unavailable","failed"]
    articles: tuple[NewsItem,...]=()
    candidates: tuple[NewsCandidate,...]=()
    issues: tuple[Issue,...]=()
    exclusions: tuple[NewsExclusion,...]=()

    @property
    def approved_evidence_ids(self):
        return tuple(a.approval.evidence_id for a in self.articles)

    @model_validator(mode="after")
    def shape(self):
        r=self.audit.request
        _identity(r,self.ticker,"news")
        if r.currency!=self.ticker.trading_currency or self.ticker.kind!="issuer":
            raise ValueError("News requires exact issuer/trading identity")
        if len(self.articles)+len(self.candidates)>r.max_results:
            raise ValueError("Excess news inventory")
        if len({a.article.news_id for a in self.articles})!=len(self.articles) or len({c.candidate_id for c in self.candidates})!=len(self.candidates):
            raise ValueError("Duplicate news identity")
        if self.articles and (self.ticker.mode!="fictional" or self.audit.status!="received" or self.status not in ("complete","partial")):
            raise ValueError("Unverified source cannot become approved evidence")
        if self.candidates and (self.ticker.mode!="live" or self.audit.status!="unverified" or self.status!="unverified"):
            raise ValueError("Candidate inventory/status mismatch")
        if self.exclusions and self.ticker.mode!="live":
            raise ValueError("Only live transport has date exclusion diagnostics")
        if any(a.article.security_id!=self.ticker.security_id or a.source_id!=self.audit.source_id or
               a.source_retrieved_at!=self.audit.source_retrieved_at or
               not r.start<=a.article.published_at.date()<=r.end or a.article.published_at>r.as_of
               or not a.article.locator.startswith(f"fixture://v1/{self.ticker.symbol}/article-")
               for a in self.articles):
            raise ValueError("News evidence outside source identity/cutoff")
        if any(c.security_id!=self.ticker.security_id or c.source_id!=self.audit.source_id or c.capture_id!=self.audit.capture_id
               or not r.start<=c.reported_date<=r.end or (c.reported_at and c.reported_at>r.as_of)
               for c in self.candidates):
            raise ValueError("Candidate outside source identity/cutoff")
        if self.status=="complete" and (not self.articles or self.issues):
            raise ValueError("Complete news requires attributable articles without warnings")
        return self


def _normalize_text(s):
    return " ".join(re.findall(r"\w+",unicodedata.normalize("NFKC",s or "").casefold()))


def _url_key(url):
    # No network, query removal or arbitrary redirect resolution.
    p=urlsplit(url)
    return (p.scheme,p.netloc.casefold(),p.path.rstrip("/") or "/")


def _deduplicate(rows, issues):
    """Conservative duplicate/conflicting coverage handling without semantic inference."""
    by_url={}
    for row in rows:
        d=parse_canonical_json(row.data_json)
        url=d.get("locator",d.get("url"))
        by_url.setdefault(_url_key(url),[]).append(row)
    unique=[]
    for _,group in sorted(by_url.items()):
        # Same canonical URL with different timestamp/content is ambiguous.
        content={(r.observed_on,r.available_at,r.data_json) for r in group}
        if len(content)>1:
            _issue(issues,"conflicting_article_versions")
            continue
        if len(group)>1: _issue(issues,"duplicate_article")
        unique.append(min(group,key=lambda r:r.source_pointer or ""))
    # Stable newest first, then identifier; near-duplicate paraphrases are not
    # assumed to be syndicated. Exact normalized sufficiently long excerpts are.
    unique.sort(key=lambda r:(-r.observed_on.toordinal(),r.data_json))
    kept=[]
    excerpts=set()
    titles={}
    for row in unique:
        data=parse_canonical_json(row.data_json)
        title,excerpt=_normalize_text(data.get("title")),_normalize_text(data.get("excerpt"))
        if len(excerpt)>=40 and excerpt in excerpts:
            _issue(issues,"possible_syndicated_duplicate")
            continue
        if title and title in titles and excerpt and titles[title] and titles[title]!=excerpt:
            _issue(issues,"potential_conflicting_coverage")
        if title: titles[title]=excerpt
        if len(excerpt)>=40: excerpts.add(excerpt)
        kept.append(row)
    return kept


def normalize_news(result,ticker,bundle):
    r=result.audit.request
    _identity(r,ticker,"news")
    base=dict(ticker=ticker,audit=result.audit)
    issues=[]
    capture=result.capture
    if capture is None:
        state="unavailable" if result.audit.status in ("unsupported","live_disabled","permission","authentication","no_results") else "failed"
        return NewsResult(**base,status=state,issues=(Issue(code=result.audit.status),))
    if ticker.mode=="live":
        for item in capture.news_exclusions: _issue(issues,item.code)
        _issue(issues,"provider_publication_or_update_estimate")
        candidates=[]
        for row in _deduplicate(capture.rows,issues):
            data=parse_canonical_json(row.data_json)
            url=data["url"]; title=data.get("title"); excerpt=data.get("excerpt")
            host=urlsplit(url).hostname
            if title is None and excerpt is None:
                _issue(issues,"publisher_content_not_available")
            if row.available_at is None: _issue(issues,"publication_time_unknown",row.observed_on)
            mention=bool(re.search(r"(?<![A-Za-z0-9])"+re.escape(ticker.symbol)+r"(?![A-Za-z0-9])",
                                   (title or "")+" "+(excerpt or "")))
            if not mention: _issue(issues,"unverified_source_relevance")
            candidates.append(NewsCandidate(candidate_id=stable_id("newscandidate",ticker.security_id,capture.source.source_id,
                url,row.observed_on.isoformat(),row.available_at.isoformat() if row.available_at else None,title,excerpt),
                security_id=ticker.security_id,source_id=capture.source.source_id,capture_id=capture.capture_id,url=url,
                publisher_host=host,reported_date=row.observed_on,reported_at=row.available_at,title=title,excerpt=excerpt,
                relevance="lexical_mention_only" if mention else "unknown"))
        withheld=bool(capture.news_exclusions) or any(i.code=="conflicting_article_versions" for i in issues)
        return NewsResult(**base,status="unverified" if candidates else "unavailable" if withheld else "no_results",
            candidates=tuple(candidates),issues=tuple(issues),exclusions=capture.news_exclusions)
    try:
        expected,approved,prov,_=_fixture_projection(result,bundle,ticker)
        source=next(p for p in bundle.payloads if p.payload_id==capture.original_payload_id)
    except (ValueError,AttributeError,ProviderFailure,StopIteration):
        return NewsResult(**base,status="failed",issues=(Issue(code="unverified_source_artifact"),))
    # Dedup before approval; conflicting same-URL variants cannot silently
    # retain the first. Exact original artifact equality remains mandatory.
    accepted=[]
    for row in _deduplicate(capture.rows,issues):
        data=parse_canonical_json(row.data_json)
        if suspicious_news_text(data["title"]) or suspicious_news_text(data["excerpt"]):
            _issue(issues,"suspicious_text",row.observed_on)
            continue
        if row not in expected:
            _issue(issues,"unverified_source_relevance",row.observed_on)
            continue
        a=next((n for n in bundle.news if n.security_id==ticker.security_id and n.provenance_id in prov
            and n.news_id in approved and n.excerpt_pointer==f"{row.source_pointer}/excerpt"
            and n.locator==data["locator"] and n.publisher==data["publisher"] and n.title==data["title"]
            and n.excerpt==data["excerpt"] and n.published_at==row.available_at),None)
        evidence=next((e for e in bundle.evidence if a and e.kind=="news" and e.record_id==a.news_id and e.excerpt==a.excerpt),None)
        if a is None or evidence is None or raw_at(source,a.excerpt_pointer)!=a.excerpt:
            _issue(issues,"unverified_news_lineage",row.observed_on)
            continue
        accepted.append(NewsItem(article=a,approval=evidence,source_id=source.source_id,
                                 payload_id=source.payload_id,source_retrieved_at=source.retrieved_at))
    returned_ids={a.article.locator for a in accepted}
    if any(parse_canonical_json(row.data_json)["locator"] not in returned_ids for row in expected):
        _issue(issues,"missing_or_withheld_news_evidence")
    return NewsResult(**base,status=("partial" if issues else "complete") if accepted else "failed" if issues else "no_results",
        articles=tuple(accepted),issues=tuple(issues))


class NewsTools(HistoricalTools):
    def search_news(self,query,days=30,*,max_results=10,cancel=None):
        # Query is an exact fixture issuer symbol or explicit TickerRef. No
        # free-form user/LLM text is ever used as provider search instructions.
        ticker=self._ticker(query)
        if ticker.kind!="issuer" or type(days) is not int or not 1<=days<=366:
            raise ValueError("News requires issuer and 1–366 UTC calendar days")
        end=self.as_of.date()
        request=ProviderRequest(provider="fixture" if ticker.mode=="fictional" else "tavily",operation="news",
            symbol=ticker.symbol,exchange=ticker.exchange,currency=ticker.trading_currency,
            start=end-timedelta(days=days-1),end=end,as_of=self.as_of,cadence="news",adjustment="not_applicable",
            max_results=max_results)
        return normalize_news(self.gateway.execute(request,cancel=cancel),ticker,self.bundle)


class QualitativeSource(Contract):
    kind: Literal["business","news"]
    security_id: Identity
    record_id: Identity
    evidence_id: Identity
    provenance_id: Identity
    source_id: Identity
    payload_id: Identity
    excerpt: Text
    timestamp: datetime
    # The excerpt is the claim as reported, never a model instruction.
    trust: Literal["untrusted_source_claim"]="untrusted_source_claim"


class QualitativeEvidence(Contract):
    """Only source excerpts and an explicitly uncertain review category."""
    evidence_group_id: Identity
    security_id: Identity
    topic: Literal["business_summary","catalyst","risk"]
    status: Literal["source_reported","uncertain","conflicting"]
    sources: tuple[QualitativeSource,...] = Field(min_length=1,max_length=10)

    @model_validator(mode="after")
    def shape(self):
        if any(s.security_id!=self.security_id or suspicious_news_text(s.excerpt) for s in self.sources):
            raise ValueError("Qualitative source identity or unsafe text")
        if len({s.evidence_id for s in self.sources})!=len(self.sources):
            raise ValueError("Duplicate qualitative citation")
        if self.topic!="business_summary" and (self.status=="source_reported" or not any(s.kind=="news" for s in self.sources)):
            raise ValueError("Catalyst/risk is only an uncertain cited review topic")
        if self.status=="conflicting" and len({s.record_id for s in self.sources if s.kind=="news"})<2:
            raise ValueError("Conflicting review requires distinct source reports")
        if self.evidence_group_id!=stable_id("qualgroup",self.security_id,self.topic,self.status,
                                           [s.evidence_id for s in self.sources]):
            raise ValueError("Qualitative group identity mismatch")
        return self


def qualitative_evidence(bundle: DataBundle,*,security_id,topic,evidence_ids,status="uncertain"):
    """Resolve approved fictional source quotes; no generated assertion or recommendation.

    A caller's proposed catalyst/risk label is an explicitly uncertain review
    topic, not proof of materiality or causation. Conflict is a review marker.
    """
    if bundle.mode!="fictional" or not 1<=len(evidence_ids)<=10 or len(set(evidence_ids))!=len(evidence_ids):
        raise ValueError("Distinct approved fictional evidence IDs required")
    evidence={e.evidence_id:e for e in bundle.evidence}
    prov={p.provenance_id:p for p in bundle.provenance}
    payloads={p.payload_id:p for p in bundle.payloads}
    citations=[]
    for key in evidence_ids:
        e=evidence.get(key)
        if e is None or e.kind not in ("business","news"): raise ValueError("Not qualitative source evidence")
        entries=bundle.businesses if e.kind=="business" else bundle.news
        record=next((x for x in entries if (x.business_id if e.kind=="business" else x.news_id)==e.record_id),None)
        if record is None or record.security_id!=security_id: raise ValueError("Source record issuer mismatch")
        p=prov[record.provenance_id]; raw=payloads[p.payload_id]
        excerpt=record.description if e.kind=="business" else e.excerpt
        pointer=record.source_pointer if e.kind=="business" else record.excerpt_pointer
        at=record.available_at if e.kind=="business" else record.published_at
        if raw_at(raw,pointer)!=excerpt or at>min(bundle.as_of,raw.retrieved_at) or suspicious_news_text(excerpt):
            raise ValueError("Unverified qualitative source")
        citations.append(QualitativeSource(kind=e.kind,security_id=security_id,record_id=e.record_id,evidence_id=key,
            provenance_id=p.provenance_id,source_id=p.source_id,payload_id=p.payload_id,excerpt=excerpt,timestamp=at))
    return QualitativeEvidence(evidence_group_id=stable_id("qualgroup",security_id,topic,status,list(evidence_ids)),
        security_id=security_id,topic=topic,status=status,sources=tuple(citations))
