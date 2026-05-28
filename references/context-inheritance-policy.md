# Context Inheritance Policy

Carry forward:

- Artifact paths.
- Schemas and data dictionaries.
- Record counts and coverage counts.
- QA status and quality flags.
- Critical assumptions.
- Next work-order ids.

Discard:

- Full worker conversation history.
- Tool logs and retry traces.
- Failed attempts once summarized.
- Long extracts already saved to artifacts.
- Narrative drafts superseded by structured data.

Rule:

```text
The next worker should receive the handoff packet, not the previous worker transcript.
```

Evidence rule:

Search hits are not evidence. Require an accessible source, extracted fact, date/version, applicability note, and evidence status.
