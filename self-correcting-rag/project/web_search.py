"""Optional external search; never transmit rewritten queries or document text."""
from urllib.parse import urlsplit
from tavily import TavilyClient
from privacy import approved_query


def search_web(config, question, consent, client=None):
    query=approved_query(config,question,consent)
    if client is None:
        client=TavilyClient()
    response=client.search(query=query,max_results=6,include_raw_content=True,timeout=30)
    evidence,seen=[],set()
    for item in response.get("results",[]):
        url=item.get("url","")
        p=urlsplit(url)
        content=item.get("raw_content")
        if p.scheme not in ("http","https") or not p.hostname or p.username or p.password or any(c.isspace() or c in "<>[]()\"'" for c in url) or url in seen or not isinstance(content,str) or not content.strip():
            continue
        seen.add(url)
        evidence.append({"id":len(evidence)+1,"source":"web","file":"Web source","page":None,"snippet":content[:3000],"url":url,"score":None})
    return evidence
