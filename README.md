# Agent Heavy Task Orchestrator

A portable Codex skill for coordinating a small pool of resettable sub-agents on heavy multi-stage work.

The central idea is simple: do not treat sub-agents as permanent roles. Treat them as reusable worker slots. Each worker receives one bounded work order, writes durable artifacts, returns a compact handoff packet, and is then disposed/reset before the slot takes on another task.

## What This Skill Helps With

- Long research or diligence tasks
- Multi-stage document, spreadsheet, or report delivery
- Small pools of parallel sub-agents
- Context handoff and context disposal
- Evidence ledgers and source traceability
- Blocking QA gates before synthesis
- Deterministic final artifact generation

## Core Pattern

```text
worker-slot-1 -> bounded work order -> artifacts + handoff -> dispose -> next work order
worker-slot-2 -> bounded work order -> artifacts + handoff -> dispose -> next work order
worker-slot-3 -> bounded work order -> artifacts + handoff -> dispose -> next work order
```

The long-lived state is the artifact folder, not any worker conversation.

## Included Files

- `SKILL.md`: Main skill instructions.
- `references/work-order-schema.md`: Template for bounded worker prompts.
- `references/handoff-packet-schema.md`: Compact context handoff format.
- `references/context-inheritance-policy.md`: What to carry forward and what to discard.
- `references/qa-gate-patterns.md`: Blocking QA patterns.
- `scripts/init_heavy_task_run.py`: Initializes a run folder with manifest, work orders, handoffs, QA, artifacts, and logs directories.
- `agents/openai.yaml`: Optional UI metadata for Codex skill listings.

## Quick Start

Initialize a run folder:

```bash
python scripts/init_heavy_task_run.py ./runs/example --name example --slots 3
```

Then use the generated `run_manifest.json` and folder layout to coordinate bounded work orders.

## Key Rule

Never pass full worker history to the next worker. Pass only verified artifact paths plus a compact handoff packet. Completed worker contexts are disposable by default.

## License

MIT License.
