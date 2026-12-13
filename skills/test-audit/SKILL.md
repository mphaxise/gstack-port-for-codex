---
name: test-audit
description: Find ineffective or redundant tests and verify the behavior each test protects.
---

# Test value audit

Select a bounded suite and a representative defect. Record the baseline
command, tests executed and failures. Find repeated assertions, tests with
no observable effect, and fixtures that bypass the behavior they claim.

In an isolated copy, introduce a small known failure. Confirm the intended
test catches it, restore the fixture and run again. Separate untested
suspicions from measured gaps. Report which behavior would lose coverage
if a test were removed. Preserve tests until changes are in scope.

[Upstream workflow](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/test-audit)
