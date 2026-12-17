"""Generate or verify versioned validation JSON Schema fingerprints."""
import argparse
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import data_contracts
import research_state
from data_contracts import Contract, canonical_json, digest_text, SCHEMA_VERSION


def inventory():
    models=[]
    for module in (data_contracts,research_state):
        for name,value in sorted(vars(module).items()):
            if isinstance(value,type) and issubclass(value,Contract) and value is not Contract and value.__module__==module.__name__:
                models.append(dict(model=name,module=module.__name__,
                    json_schema_sha256=digest_text(canonical_json(value.model_json_schema(mode="validation")))))
    return dict(version=SCHEMA_VERSION,models=models,
        note="JSON Schema fingerprints describe wire shapes. Python Pydantic validators additionally enforce content IDs, temporal, referential and lineage invariants.",
        module_sha256={m.__name__:digest_text(Path(m.__file__).read_text(encoding="utf-8")) for m in (data_contracts,research_state)})


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--record",action="store_true")
    args=parser.parse_args()
    manifest=ROOT/"docs"/"schema-manifest.json"
    result=inventory()
    content=canonical_json(result)+"\n"
    if args.record:
        manifest.write_text(content,encoding="utf-8")
    elif manifest.read_text(encoding="utf-8")!=content:
        raise SystemExit("Schema manifest differs: review changes and version before recording")
    print(f"Schema manifest: {len(result['models'])} model fingerprints and two module hashes")
