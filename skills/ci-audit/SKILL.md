---
name: ci-audit
description: Audit GitHub Actions timing, job dependencies, runner use, caching and spend. Start with a read-only report.
---

# CI audit

Use workflow files for static findings. For a PR comparison, use the base
branch's policy and compare it with the proposed workflow. Identify redundant
jobs, unnecessary dependencies, repeated installs, and ineffective cache keys.

For timing claims, collect complete runs for a named window and commit range.
Group attempts by commit, workflow and runner. Trace the longest dependent
chain, separating time spent queued from time executing. Identify bottlenecks
using measured durations. Sum runner minutes separately from elapsed time.
Use billing records for cost claims.

Report the window, sample size, missing jobs or pages, and specific workflow
locations. Mark estimates and incomplete samples. If access fails, finish
the static review. Apply changes only when requested and check the next
comparable run before claiming a speedup.

[Upstream audit modes](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/ci-audit)
