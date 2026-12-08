"""Local vector cache keyed by corpus, chunking, model identity and dimension."""
import json
from hashlib import sha256
from langchain_core.vectorstores import InMemoryVectorStore
from ingest import corpus_identity, load_chunks
from models import get_embeddings
from config import TOP_K


def model_digest(config):
    import httpx
    with httpx.Client(base_url=config.ollama_url,trust_env=False,timeout=10,follow_redirects=False) as client:
        response=client.get("/api/tags")
        response.raise_for_status()
    models=response.json()["models"]
    def digest(name):
        accepted={name,name+":latest"} if ":" not in name else {name}
        matches=[m["digest"] for m in models if m.get("name") in accepted and m.get("digest")]
        if len(matches)!=1:
            raise ValueError("Required local model missing or ambiguous: "+name)
        return matches[0]
    digest(config.local_model) if config.backend=="local" else None
    return digest(config.embed_model)


def open_index(config, embeddings=None, digest=None):
    embeddings=embeddings if embeddings is not None else get_embeddings(config)
    spec={**corpus_identity(config),"embedding_digest":digest if digest is not None else model_digest(config),
          "dimension":len(embeddings.embed_query("dimension probe"))}
    name=sha256(json.dumps(spec,sort_keys=True).encode()).hexdigest()
    folder=config.indexes/name
    folder.mkdir(parents=True,exist_ok=True)
    path=folder/"vectors.json"
    if path.exists() and (folder/"manifest.json").exists():
        try:
            meta=json.loads((folder/"manifest.json").read_text())
            store=InMemoryVectorStore.load(str(path),embedding=embeddings)
            if all(meta.get(k)==v for k,v in spec.items()) and len(store.store)==meta["chunks"] and store.store and all(len(v["vector"])==spec["dimension"] for v in store.store.values()):
                return store
        except (ValueError,KeyError,TypeError,OSError):
            pass
    chunks,skipped=load_chunks(config)
    store=InMemoryVectorStore(embeddings)
    for i in range(0,len(chunks),32):
        store.add_documents(chunks[i:i+32])
    temp=folder/"vectors.tmp"
    store.dump(str(temp))
    temp.replace(path)
    (folder/"manifest.json").write_text(json.dumps({**spec,"chunks":len(chunks),"skipped":skipped},indent=2))
    return store


def retrieve(store, query):
    rows=store.similarity_search_with_score(query,k=TOP_K)
    evidence=[]
    seen=set()
    for doc,score in rows:
        if doc.id in seen:
            continue
        seen.add(doc.id)
        evidence.append({"id":len(evidence)+1,"source":"document","file":doc.metadata["file"],"page":doc.metadata["page"],
                         "snippet":doc.page_content,"url":None,"score":float(score)})
    return evidence
