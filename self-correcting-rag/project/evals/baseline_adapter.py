"""Run the existing Day 02 hybrid-rerank service in its isolated environment."""
import json
import sys
from pathlib import Path


def main():
    root=Path(__file__).resolve().parents[3]/"document-qa"/"project"
    sys.path.insert(0,str(root))
    import os
    os.chdir(root)
    # Avoid inheriting Day 03's chunk/model settings from dotenv.
    from dotenv import load_dotenv
    for key in ("CHUNK_SIZE","DATA_DIR","INDEX_DIR","QDRANT_URL","RERANK_THRESHOLD","EMBED_MODEL","RERANK_MODEL","ANSWER_MODEL"):
        os.environ.pop(key,None)
    load_dotenv(root/".env",override=True)
    from config import Config
    from store import Store
    from retrieve import Retriever
    from answer import QA, Generator
    cfg=Config.load()
    if cfg.threshold is None:
        raise ValueError("Day 02 requires measured chunk size and threshold")
    index,nodes,_=Store(cfg).open(cfg.size)
    engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold)
    for q in json.loads(sys.stdin.read()):
        try:
            result,_=engine.ask(q["question"])
            r=result.model_dump()
            m=r["metrics"]
            r["metrics"]={**m,"latency_ms":r["latency_ms"],"api_cost_usd":m.get("cost_usd"),"model_calls":0 if m.get("input_tokens")==0 else 1}
            print(json.dumps({"id":q["id"],**r}),flush=True)
        except Exception as exc:
            print(json.dumps({"id":q["id"],"error":type(exc).__name__}),flush=True)


if __name__=="__main__":
    main()
