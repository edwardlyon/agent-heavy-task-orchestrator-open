# Handoff Packet Schema

The handoff packet is the compact context passed downstream after a worker is disposed.

```json
{
  "task_id": "evidence_official_sources",
  "stage": "collect",
  "slot": "worker-slot-1",
  "status": "completed",
  "outputs": [
    {
      "path": "artifacts/evidence_official_sources.xlsx",
      "type": "xlsx",
      "description": "evidence ledger",
      "record_count": 25
    }
  ],
  "coverage": {
    "requested_items": 20,
    "completed_items": 18,
    "blocked_items": 2
  },
  "quality_flags": [],
  "blocked_items": [],
  "carry_forward": [],
  "discard": [
    "raw search snippets",
    "retry logs"
  ],
  "next_recommended_tasks": []
}
```

Keep packets concise. Store large data in files and point to those files.
