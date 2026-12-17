"""Swappable local hashed lexical vectors and explicit OpenAI embeddings adapter."""
from __future__ import annotations

import hashlib
import math
import re
from typing import Literal
from pydantic import Field, model_validator
from .contracts import Contract, Seq, Task, Units, digest
from .lesson_schema import validate_rule
from .budget import BudgetError

class EmbeddingSpec(Contract):
    model: Literal["scripted-hash-v1","text-embedding-3-small","text-embedding-3-large"] = "scripted-hash-v1"
    dimensions: int = Field(default=128, ge=64, le=3072)

    @model_validator(mode="after")
    def size(self):
        if self.model == "scripted-hash-v1" and self.dimensions != 128:
            raise ValueError("scripted version uses fixed 128 dimensions")
        if self.model == "text-embedding-3-small" and self.dimensions > 1536:
            raise ValueError("invalid small model dimensions")
        return self

    @property
    def mode(self):
        return "offline" if self.model == "scripted-hash-v1" else "live"


def task_query(task: Task) -> str:
    return " ".join((task.family.replace("-"," "),task.task,task.audience,*task.must_cover))


class EmbeddingRequest(Contract):
    task: Task
    spec: EmbeddingSpec
    purpose: Literal["task_query","lesson_rules"]
    texts: Seq[str] = Field(min_length=1,max_length=10)

    @model_validator(mode="after")
    def scope(self):
        if self.purpose == "task_query":
            if self.texts != (task_query(self.task),):
                raise ValueError("query must match exact reviewed task")
        else:
            for t in self.texts:
                validate_rule(t)
        if sum(len(t.encode()) for t in self.texts) > 12_000:
            raise ValueError("embedding request too large")
        return self


def embedding_fingerprint(request):
    return digest({"task":request.task.fingerprint(),"purpose":request.purpose,
        "texts":request.texts,"spec":request.spec.model_dump(mode="json"),
        "endpoint":"https://api.openai.com/v1/embeddings" if request.spec.mode=="live" else "local",
        "encoding_format":"float"})


def vector_checked(raw, dimensions):
    if not isinstance(raw,(list,tuple)) or len(raw)!=dimensions:
        raise ValueError("embedding dimensions mismatch")
    if any(type(x) not in (float,int) or not math.isfinite(x) for x in raw):
        raise ValueError("embedding contains invalid coordinates")
    norm=math.sqrt(sum(float(x)*float(x) for x in raw))
    if not math.isfinite(norm) or norm <= 0:
        raise ValueError("zero or nonfinite embedding")
    return tuple(float(x)/norm for x in raw)


def cosine(a,b):
    if len(a)!=len(b):
        raise ValueError("embedding dimension mismatch")
    a=vector_checked(a,len(a));b=vector_checked(b,len(b))
    return round(max(-1.0,min(1.0,sum(x*y for x,y in zip(a,b,strict=True)))), 8)


def validate_batch(raw,request):
    if not isinstance(raw,(list,tuple)) or len(raw)!=len(request.texts):
        raise ValueError("embedding count mismatch")
    return tuple(vector_checked(v,request.spec.dimensions) for v in raw)


_STOP=frozenset("a an the of in on to with for by and or is are be as at from that this which when how using use include explain describe state".split())

class OfflineEmbeddings:
    """Stable signed feature hashing of lexical tokens, not semantic AI."""
    def embed(self, request, timeout):
        from .providers import TransportResponse
        vectors=[]
        for text in request.texts:
            vector=[0.0]*request.spec.dimensions
            words=[w for w in re.findall(r"[a-z0-9]+",text.casefold()) if w not in _STOP]
            for w in words or ["empty"]:
                # Very small reproducible stemming of common plural suffixes.
                if len(w)>4 and w.endswith("s"): w=w[:-1]
                h=hashlib.sha256(w.encode()).digest()
                vector[int.from_bytes(h[:4],"big")%len(vector)]+=1.0 if h[4]%2 else -1.0
            if not any(vector): vector[0]=1.0
            vectors.append(vector)
        return TransportResponse(vectors,Units(embedding_tokens=sum(len(t.split()) for t in request.texts)))


class _OpenAIEmbeddings:
    """Real locked OpenAI SDK; only constructed by admitted live gateway."""
    def __init__(self,key,*,http_transport=None):
        if not key.strip():
            raise ValueError("empty embedding API key")
        self._key=key
        self._transport=http_transport

    def embed(self,request,timeout):
        import httpx
        from openai import OpenAI
        from .providers import TransportResponse,_translate
        try:
            with httpx.Client(transport=self._transport,trust_env=False,follow_redirects=False,timeout=timeout) as http:
                with OpenAI(api_key=self._key,base_url="https://api.openai.com/v1",max_retries=0,
                            timeout=timeout,http_client=http) as client:
                    result=client.embeddings.create(model=request.spec.model,input=list(request.texts),
                        dimensions=request.spec.dimensions,encoding_format="float")
        except Exception as exc:
            raise _translate(exc) from None
        u=result.usage
        if (result.model!=request.spec.model or type(u.prompt_tokens) is not int
                or type(u.total_tokens) is not int or u.prompt_tokens<1 or u.total_tokens!=u.prompt_tokens):
            return TransportResponse(None,None)
        usage=Units(embedding_tokens=u.prompt_tokens)
        if sorted(x.index for x in result.data)!=list(range(len(request.texts))):
            return TransportResponse(None,usage)
        return TransportResponse([x.embedding for x in sorted(result.data,key=lambda x:x.index)],usage)
