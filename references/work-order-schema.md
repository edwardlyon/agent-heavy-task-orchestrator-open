# Work Order Schema

Use short work orders to keep a worker inside a high-quality context window.

```yaml
task_id: short_unique_id
slot: worker-slot-1
stage: collect | inspect | extract | map | qa | synthesize | validate
goal: one sentence
allowed_inputs:
  - exact paths or public scope
forbidden_inputs:
  - paths or data categories to avoid
limits:
  max_searches: integer
  max_files: integer
  max_runtime_seconds: integer
outputs:
  - artifact path
handoff_packet: packet path
stop_conditions:
  - measurable stop condition
qa_requirements:
  - measurable acceptance rule
```

Rules:

- One work order should produce one primary artifact or one QA decision.
- Include explicit stopping conditions.
- Save structured output before narrative output.
- Always produce a handoff packet, including for failed tasks.
