"""Dense, BM25, reciprocal-rank fusion and cross-encoder retrieval."""
from time import perf_counter
from llama_index.core.retrievers import QueryFusionRetriever
from llama_index.retrievers.bm25 import BM25Retriever
from llama_index.core.postprocessor import SentenceTransformerRerank
from llama_index.core.schema import QueryBundle
from llama_index.core.llms.mock import MockLLM


class Retriever:
    def __init__(self, index, nodes, rerank_model, reranker=None):
        self.dense = index.as_retriever(similarity_top_k=20)
        self.sparse = BM25Retriever.from_defaults(nodes=nodes, similarity_top_k=min(20, len(nodes)))
        self.hybrid = QueryFusionRetriever([self.dense, self.sparse], llm=MockLLM(),
            mode="reciprocal_rerank", similarity_top_k=20, num_queries=1, use_async=True)
        self.reranker = reranker
        self.rerank_model = rerank_model

    def search(self, question, mode="hybrid_rerank"):
        if mode not in ("vector", "hybrid", "hybrid_rerank"):
            raise ValueError("Unknown retrieval mode")
        start = perf_counter()
        candidates = (self.dense if mode == "vector" else self.hybrid).retrieve(question)
        # Keep one node per stable chunk identity.
        by_id = {}
        for item in candidates:
            by_id.setdefault(item.node.node_id, item)
        unique = list(by_id.values())[:20]
        retrieved = perf_counter()
        if mode == "hybrid_rerank":
            if self.reranker is None:
                self.reranker = SentenceTransformerRerank(model=self.rerank_model, top_n=5)
            final = self.reranker.postprocess_nodes(unique, query_bundle=QueryBundle(question)) if unique else []
        else:
            final = unique[:5]
        return final[:5], {"retrieval_ms": (retrieved-start)*1000, "rerank_ms": (perf_counter()-retrieved)*1000}
