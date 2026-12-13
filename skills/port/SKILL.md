---
name: port
description: Plan and verify a staged migration between languages, engines or implementations against a reference revision.
---

# Incremental port

Identify the reference and destination revisions, public behavior, fixtures,
allowed paths and acceptance commands. Map dependencies and choose a small
unit with a measurable result and a rollback path.

1. Preview source and destination differences, including files and behavior
   removed by earlier work. Identify the predecessor each piece requires.
2. Run trusted checks against isolated copies when execution is authorized.
   Use the same inputs and compare observable output, errors and side effects.
   Keep unsupported cases in the coverage report.
3. Recheck the base before integration. Detect new source commits, accidental
   reversions and unexplained deletions. Resolve overlap or stop the affected
   piece and continue independent verification.
4. Report the compared revisions, evidence, untested cases and next dependency.
   Preview synchronization before changing refs. Apply only the Git actions
   the user authorized and verify the resulting remote revision.

[Upstream migration protocol](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/port)
