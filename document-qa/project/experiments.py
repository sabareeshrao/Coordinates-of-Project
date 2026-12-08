"""Build indexes and measure retrieval, then calibrate the rerank refusal threshold."""
import argparse
import json
from pathlib import Path
from statistics import mean
from config import Config
from store import Store, write_json
from retrieve import Retriever
from dataset import load_questions


def hit_rate(nodes, question):
    actual = {(n.node.metadata["file_name"], int(n.node.metadata["page"])) for n in nodes[:5]}
    gold = {(g.file,g.page) for g in question.gold}
    return len(actual & gold) / len(gold) if gold else None


def calibrate(scores):
    positives = [s for s, answerable in scores if answerable and s is not None]
    negatives = [s for s, answerable in scores if not answerable and s is not None]
    if not positives or not negatives:
        raise ValueError("Need scores from answerable and unanswerable calibration questions")
    values = sorted(set(positives+negatives))
    candidates = [values[0]-1, *[(a+b)/2 for a,b in zip(values,values[1:])], values[-1]+1]
    def metric(t):
        return (mean(s >= t for s in positives) + mean(s < t for s in negatives))/2
    return max(candidates, key=lambda t:(metric(t),t))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["build","compare"])
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    config = Config.load()
    store = Store(config)
    questions = load_questions(Path("evals/qa.jsonl"), config.data)
    out = Path(args.out)
    out.mkdir(parents=True,exist_ok=True)
    if args.action == "build":
        for size in (256,512,1024):
            _,_,meta = store.open(size,build=True)
            print(json.dumps(meta,indent=2))
        return
    # Chunk choice uses the 20 direct questions as requested, so these results are development scores.
    chunk_results=[]
    for size in (256,512,1024):
        index,nodes,_ = store.open(size)
        retrieval = Retriever(index,nodes,config.rerank)
        hits=[hit_rate(retrieval.search(q.question,"vector")[0],q) for q in questions if q.type=="answerable"]
        chunk_results.append({"size":size,"hit_rate_at_5":mean(hits)})
    winner=max(chunk_results,key=lambda x:(x["hit_rate_at_5"],-x["size"]))["size"]
    index,nodes,meta=store.open(winner)
    retrieval=Retriever(index,nodes,config.rerank)
    comparisons=[]
    scores=[]
    for mode in ("vector","hybrid","hybrid_rerank"):
        for q in questions:
            nodes,timing=retrieval.search(q.question,mode)
            score=float(nodes[0].score) if nodes and nodes[0].score is not None else None
            comparisons.append({"id":q.id,"type":q.type,"mode":mode,"coverage_at_5":hit_rate(nodes,q),"score":score,**timing})
            if mode=="hybrid_rerank":
                scores.append((score,q.type!="unanswerable"))
    # These labels tune the threshold; reuse for final reporting is explicitly in-sample.
    threshold=calibrate(scores)
    write_json(out/"retrieval.json",{"chunking":chunk_results,"winner":winner,"collection":meta["collection"],"threshold":threshold,"calibration":"in-sample development; independent held-out set required","rows":comparisons})
    print(f"Set CHUNK_SIZE={winner} and RERANK_THRESHOLD={threshold} after reviewing scores")


if __name__=="__main__":
    main()
