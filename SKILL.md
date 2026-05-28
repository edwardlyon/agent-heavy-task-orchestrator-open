---
name: agent-heavy-task-orchestrator-open
description: Use when coordinating a small pool of resettable sub-agents for heavy multi-stage tasks, with bounded work orders, context handoff packets, context disposal, staged QA gates, evidence ledgers, and deterministic final artifact generation.
---

# Agent Heavy Task Orchestrator

Use this open-source-safe skill to run heavy tasks through a small pool of resettable sub-agent slots. It is for any agent framework that supports parallel child agents or delegated workers. The key pattern is: short work orders, durable files, compact handoff packets, and deliberate context disposal.

## Core Idea

Do not assign permanent identities to sub-agents. Treat them as reusable worker slots:

```text
worker-slot-1 -> bounded work order -> artifacts + handoff -> dispose -> next work order
worker-slot-2 -> bounded work order -> artifacts + handoff -> dispose -> next work order
worker-slot-3 -> bounded work order -> artifacts + handoff -> dispose -> next work order
```

The long-lived state is the artifact folder, not any worker conversation.

## Workflow

1. **Preflight**
   - Confirm the output directory, input permissions, available tools, expected artifacts, and task risks.
   - Create a `run_manifest.json` describing stages, slots, limits, and deliverables.

2. **Decompose Into Work Orders**
   - Split the task into bounded work orders that each produce one clear output.
   - Prefer one of these work-order types: evidence collection, input inspection, data extraction, mapping, calculation, QA, synthesis outline, final validation.
   - Give each worker only the minimum context needed to complete its current order.

3. **Run A Small Slot Pool**
   - Dispatch only independent work orders in parallel.
   - When a worker finishes, save the handoff packet, dispose/reset the worker context, and assign a new work order to the freed slot.

4. **Use Files As The Handoff Layer**
   - Store raw or detailed outputs in structured files such as JSON, CSV, XLSX, or Markdown.
   - Pass downstream workers only file paths, schemas, record counts, quality flags, and required assumptions.

5. **Gate With QA**
   - Run QA before synthesis or publication.
   - Mark a stage `BLOCKED` if required evidence is missing, source extraction failed, private data leaked, calculations are unverifiable, or output files are invalid.

6. **Synthesize From Verified Inputs**
   - Let synthesis workers read only verified ledgers and handoff packets.
   - Generate final documents, spreadsheets, websites, or reports after analytical data is locked.

7. **Validate Final Artifacts**
   - Confirm expected files exist, can be opened/read, contain required sections/sheets, and are free of known forbidden data.

## Context Inheritance Policy

Carry forward:

- Artifact paths.
- Schemas and data dictionaries.
- Record counts and coverage counts.
- Quality flags, assumptions, and blocked items.
- Short summaries of decisions that affect downstream work.

Discard:

- Raw worker conversation history.
- Tool call logs and retry logs.
- Failed attempts once summarized.
- Large source extracts if already stored in a ledger.
- Narrative drafts superseded by structured data.
- Debug traces unrelated to downstream decisions.

Hard rule:

```text
Never pass full worker history to the next worker.
Pass only verified artifact paths plus a compact handoff packet.
Completed worker contexts are disposable by default.
```

## Work Order Template

Use `references/work-order-schema.md` for details. A minimal work order should fit on one page:

```yaml
task_id: evidence_official_sources
slot: worker-slot-1
goal: Collect official public evidence for the listed topic.
allowed_inputs:
  - public web search
forbidden_inputs:
  - private project files
limits:
  max_searches: 20
  max_runtime_seconds: 600
outputs:
  - artifacts/evidence_official_sources.xlsx
  - handoffs/evidence_official_sources.json
stop_conditions:
  - required minimum records collected
  - search budget reached
  - repeated extraction failures
```

## Handoff Packet Template

Use `references/handoff-packet-schema.md` for details:

```json
{
  "task_id": "evidence_official_sources",
  "status": "completed",
  "outputs": ["artifacts/evidence_official_sources.xlsx"],
  "record_count": 25,
  "quality_flags": ["3 sources require manual review"],
  "blocked_items": [],
  "carry_forward": ["Use data_year as the freshness field"],
  "discard": ["raw search snippets", "transient retry logs"]
}
```

## Evidence Rule

Search hits are not evidence. A source becomes evidence only when the worker records an accessible source, the relevant extracted fact, the date or version, and the reason it applies. Mark inaccessible or blocked URLs as `search_hit_only` or `blocked` and exclude them from strong conclusions.

## Optional Script

Use `scripts/init_heavy_task_run.py` to initialize a run folder with `run_manifest.json`, `work_orders/`, `handoffs/`, `qa/`, and `artifacts/`.
