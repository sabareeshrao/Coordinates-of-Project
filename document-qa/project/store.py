"""Persistent, versioned dense index and matching lexical node inventory."""
from hashlib import sha256
import json
import threading
from pathlib import Path
from qdrant_client import QdrantClient
from llama_index.core import StorageContext, VectorStoreIndex
from llama_index.core.schema import TextNode
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.qdrant import QdrantVectorStore
from config import Config
from ingest import load_pages, chunk_pages


def identity(config, size):
    files = [{"file": p.name, "sha256": sha256(p.read_bytes()).hexdigest()} for p in sorted(config.data.glob("*.pdf"))]
    if not files:
        raise ValueError("No PDFs available")
    spec = {"files": files, "embedding": config.embed, "chunk_size": size, "overlap": round(size * .125), "schema": 2}
    digest = sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:24]
    return spec, "document_qa_" + digest


def write_json(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)


class Store:
    def __init__(self, config: Config, embedding=None, client=None):
        self.config = config
        self.embedding = embedding or HuggingFaceEmbedding(model_name=config.embed)
        self.client = client or QdrantClient(url=config.qdrant, timeout=60)
        self.lock = threading.RLock()

    def open(self, size, build=False):
        with self.lock:
            spec, name = identity(self.config, size)
            folder = self.config.indexes / name
            folder.mkdir(parents=True, exist_ok=True)
            meta_path, nodes_path = folder / "manifest.json", folder / "nodes.json"
            dim = len(self.embedding.get_text_embedding("dimension probe"))
            expected = {**spec, "collection": name, "dimension": dim}
            exists = self.client.collection_exists(name)
            vector = QdrantVectorStore(client=self.client, collection_name=name, batch_size=64)
            if exists and meta_path.exists() and nodes_path.exists():
                meta = json.loads(meta_path.read_text())
                nodes = [TextNode.from_dict(n) for n in json.loads(nodes_path.read_text())]
                actual = self.client.count(name, exact=True).count
                vectors = self.client.get_collection(name).config.params.vectors
                dims = [v.size for v in vectors.values()] if isinstance(vectors, dict) else [vectors.size]
                if all(meta.get(k) == v for k, v in expected.items()) and actual == meta["nodes"] == len(nodes) and dim in dims:
                    return VectorStoreIndex.from_vector_store(vector, embed_model=self.embedding), nodes, meta
            if not build:
                raise ValueError("Index missing or incompatible; run experiments.py build first")
            # The name is content/model-version specific; never delete a different collection.
            if exists:
                self.client.delete_collection(name)
                vector = QdrantVectorStore(client=self.client, collection_name=name, batch_size=64)
            pages, skipped = load_pages(self.config.data)
            nodes = chunk_pages(pages, size)
            if not nodes:
                raise ValueError("No chunks created")
            index = VectorStoreIndex(nodes, storage_context=StorageContext.from_defaults(vector_store=vector),
                                     embed_model=self.embedding, show_progress=True)
            meta = {**expected, "nodes": len(nodes), "pages": len(pages), "skipped": skipped}
            write_json(nodes_path, [n.to_dict() for n in nodes])
            write_json(meta_path, meta)
            return index, nodes, meta
