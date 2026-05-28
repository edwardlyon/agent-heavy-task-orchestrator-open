# QA Gate Patterns

Use QA gates to prevent bad intermediate data from entering synthesis.

Statuses:

- `PASS`
- `PASS_WITH_FLAGS`
- `BLOCKED`

Block when:

- Evidence is not traceable.
- A URL was found but not actually read.
- Private data leaked into a public-output stage.
- Required formulas, units, or dates are missing.
- Required output files are missing, empty, or unreadable.

QA outputs should include checked files, pass/fail items, blocking issues, carry-forward flags, and suggested rerun work orders.
