#!/usr/bin/env python3
"""Initialize a heavy-task orchestration run folder."""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir", help="Directory to initialize")
    parser.add_argument("--name", default="heavy-task-run")
    parser.add_argument("--slots", type=int, default=3)
    args = parser.parse_args()

    run_dir = Path(args.run_dir).expanduser().resolve()
    for child in ["work_orders", "handoffs", "qa", "artifacts", "logs"]:
        (run_dir / child).mkdir(parents=True, exist_ok=True)

    manifest = {
        "name": args.name,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "orchestration": "agent-heavy-task-orchestrator-open",
        "slot_count": args.slots,
        "stages": [],
        "active_slots": [],
        "completed_work_orders": [],
        "blocked_work_orders": [],
        "notes": [
            "Pass only handoff packets and verified artifact paths downstream.",
            "Dispose/reset worker contexts after each work order.",
        ],
    }

    manifest_path = run_dir / "run_manifest.json"
    if not manifest_path.exists():
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    print(str(manifest_path))


if __name__ == "__main__":
    main()
