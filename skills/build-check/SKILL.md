---
name: build-check
description: Run the checks a project declares, fix failures in the requested change and verify the final tree. Use before review or shipping.
---

# Build checks

Read the project's verification instructions and CI configuration. Identify
the relevant commands, working directories, prerequisites, and trust boundary.
Use the project's quick check during iteration and its complete gate after
the last change. A request for a report authorizes inspection, not edits.

- Record which checks actually ran and how many tests they exercised. An
  empty selection, unavailable service or timeout leaves a coverage gap.
- Reproduce each relevant failure narrowly. Fix its cause within scope,
  rerun that check, then rerun the full gate on the final tree. Preserve the
  test and configuration that exposed the problem.
- Stop at a missing permission, an unavailable dependency, a repeated failure
  after two fixes, or five runs. Report the failing command and the remaining
  gap. Leave release actions to the requested release workflow.

If the upstream checks runtime is available, verify its receipt against the
current tree. Otherwise report the repository commands and results directly.

[Upstream checks](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/build-check)
