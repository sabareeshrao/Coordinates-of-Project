"""Explicit synthetic-only provider CLI; default inspects locally, without API access."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path

from extraction import InstructorProvider, ProviderFault, run_extraction
from privacy import FixtureRegistry, prepare_document

ROOT=Path(__file__).resolve().parent

def main():
    args=argparse.ArgumentParser()
    args.add_argument("fixture_id",help="One of the tracked synthetic R/JD IDs.")
    args.add_argument("--live",action="store_true",help="Explicitly authorize a real model call on this synthetic fixture.")
    parsed=args.parse_args()
    registry=FixtureRegistry()
    if parsed.fixture_id not in registry.entries:
        print(json.dumps({"status":"failed","flags":["not_a_registered_fixture"]}))
        return 2
    path=ROOT/"fixtures/generated"/registry.entries[parsed.fixture_id]["file"]
    if not path.is_file():
        print(json.dumps({"status":"failed","flags":["generate_fixtures_first"]}))
        return 2
    data=path.read_bytes()
    prepared=prepare_document(path.name,data)
    if not parsed.live or prepared.approved is None:
        print(json.dumps({"document_id":prepared.document_id,"status":prepared.status,
                          "flags":prepared.flags,"provider_calls":0}))
        return 0 if prepared.approved else 2
    try:
        provider=InstructorProvider.from_environment(authorized=True)
    except ProviderFault as error:
        print(json.dumps({"status":"pending","flags":[error.code.value],"provider_calls":0}))
        return 2
    result=run_extraction(path.name,data,provider)
    # Only metadata is printed; validated content is retained in the result object for local callers.
    print(json.dumps({"document_id":result.document_id,"status":result.status,"flags":result.flags,
                      "view_id":result.view_id,"attempts":[asdict(a) for a in result.attempts],
                      "retry_count":result.retry_count}))
    return 0 if result.status=="validated" else 2
if __name__=="__main__":
    raise SystemExit(main())
