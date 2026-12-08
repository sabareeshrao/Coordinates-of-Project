"""Run all three configurations twice with fixed RAGAS judge settings."""
import argparse
import json
import os
from pathlib import Path
from config import Config
from store import Store,write_json
from retrieve import Retriever
from answer import QA,Generator
from dataset import load_questions


def ragas_scores(rows):
    from ragas import EvaluationDataset,evaluate
    from ragas.llms import LangchainLLMWrapper
    from ragas.embeddings import LangchainEmbeddingsWrapper
    from ragas.metrics import Faithfulness,ResponseRelevancy,LLMContextPrecisionWithReference,LLMContextRecall
    from langchain_openai import ChatOpenAI,OpenAIEmbeddings
    judge=LangchainLLMWrapper(ChatOpenAI(model=os.getenv("JUDGE_MODEL","gpt-4o-mini"),temperature=0))
    embedding=LangchainEmbeddingsWrapper(OpenAIEmbeddings(model=os.getenv("JUDGE_EMBEDDING","text-embedding-3-small")))
    dataset=EvaluationDataset.from_list([{"user_input":r["question"],"response":r["answer"],"reference":r["reference"],"retrieved_contexts":r["contexts"]} for r in rows])
    scored=evaluate(dataset=dataset,metrics=[Faithfulness(),ResponseRelevancy(),LLMContextPrecisionWithReference(),LLMContextRecall()],llm=judge,embeddings=embedding,raise_exceptions=False)
    return json.loads(scored.to_pandas().to_json(orient="records"))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",default="results")
    args=parser.parse_args()
    out=Path(args.out)
    out.mkdir(parents=True,exist_ok=True)
    if (out/"runs.json").exists():
        parser.error("Choose a fresh output directory")
    cfg=Config.load()
    if cfg.threshold is None:
        raise ValueError("Set the calibrated threshold")
    questions=load_questions(Path("evals/qa.jsonl"),cfg.data)
    store=Store(cfg)
    all_rows=[]
    for mode in ("vector","hybrid","hybrid_rerank"):
        # Vector baseline uses default 1024-token chunks; improved modes use selected size.
        index,nodes,meta=store.open(1024 if mode=="vector" else cfg.size)
        engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold)
        for run in (1,2):
            batch=[]
            for q in questions:
                try:
                    answer,evidence=engine.ask(q.question,mode)
                    actual={(e["file"],e["page"]) for e in evidence}
                    gold={(g.file,g.page) for g in q.gold}
                    coverage=len(actual & gold)/len(gold) if gold else None
                    batch.append({"id":q.id,"type":q.type,"question":q.question,"reference":q.answer,"mode":mode,"run":run,"collection":meta["collection"],**answer.model_dump(),"contexts":[e["snippet"] for e in evidence],"coverage_at_5":coverage,"refusal_correct":answer.refused==(q.type=="unanswerable")})
                except Exception as exc:
                    batch.append({"id":q.id,"type":q.type,"question":q.question,"reference":q.answer,"mode":mode,"run":run,"error":type(exc).__name__})
            all_rows.extend(batch)
            write_json(out/"runs.json",all_rows)
            valid=[r for r in batch if "error" not in r]
            if valid:
                scores=ragas_scores(valid)
                if len(scores)!=len(valid):
                    raise ValueError("RAGAS row count mismatch")
                for r,s in zip(valid,scores):
                    r["ragas"]={k:v for k,v in s.items() if isinstance(v,(int,float)) and not isinstance(v,bool)}
            write_json(out/"runs.json",all_rows)


if __name__=="__main__":
    main()
