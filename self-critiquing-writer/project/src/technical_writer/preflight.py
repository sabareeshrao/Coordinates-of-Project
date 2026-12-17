"""Local CLI to check the benchmark registry and demonstrate offline defaults."""

import argparse
import os

from .registry import load_pinned_registry
from .settings import RunSettings, preflight


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("offline", "live"), default="offline")
    parser.add_argument("--authorize-live", action="store_true")
    parser.add_argument("--task-id")
    parser.add_argument("--task-fingerprint")
    parser.add_argument("--approve-cost-cents", type=int)
    parser.add_argument("--list-tasks", action="store_true")
    args = parser.parse_args()
    registry = load_pinned_registry()
    if args.list_tasks:
        for task in registry.values():
            print(f"{task.id} {task.split} {task.fingerprint()} {task.task}")
        return 0
    settings = RunSettings(
        mode=args.mode, authorize_live=args.authorize_live, task_id=args.task_id,
        task_fingerprint=args.task_fingerprint, approved_cost_cents=args.approve_cost_cents,
    )
    result = preflight(settings, os.environ)
    print(result.model_dump_json(indent=2))
    return 2 if result.status == "pending" else 0


if __name__ == "__main__":
    raise SystemExit(main())
