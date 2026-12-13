---
name: gstack
description: Route broad GStack requests to Codex-native planning, review, QA, browser, debugging, shipping, diagram, spec, and GBrain setup skills in this port.
---

# GStack

Use this skill when the user asks for GStack generally, asks which GStack skill fits, or gives a broad planning/review/QA/shipping/debugging request.

This router adapts `garrytan/gstack` at commit
`526e27fbb46f55f4970826f44c03ac6ac882f265`.

## Routing

- Reassess an older PR with `modernize` and check test value with `test-audit`.
- Inspect instruction drift with `context-audit` and time a stale operation with `measure-before-you-fix`.
- For a skill regression suite choose `skill-autobench`. For a sourced research record choose `research-compendium`.
- Check ingestion with `brain-ingest-gate` and page destinations with `brain-link-discipline`.
- Trace corrected claims with `correction-pipeline`. Preview destructive work with `data-loss-gate`.

- Repository checks and fixes use `build-check`. GitHub Actions analysis uses `ci-audit`.
- Staged migration uses `port`. Offline service integration tests use `digital-twin`.
- Reference-based visual studies use `design-taste`.
- Product or project framing: `office-hours`
- Implementation plan review: `plan-eng-review`
- Founder or strategy review: `plan-ceo-review`
- Design plan review: `plan-design-review`
- Project-aware design execution and quality gates: `design-quality`
- Developer-experience plan review: `plan-devex-review`
- Code review before landing: `review`
- QA or verification: `qa` or `qa-only`
- Browser-driven exploration: `browse`
- Reproduce a bug and check its cause directly. The local `investigate` skill remains available on explicit request.
- Compare model or prompt changes: `eval-plan`
- Animate an approved frame: `design-motion`
- Shipping and release: `ship`, `document-release`, `setup-deploy`, or `land-and-deploy`
- Security review: `cso`
- Health check: `health`
- Diagramming: `diagram`
- Issue or implementation brief: `spec`
- GBrain setup or sync: `setup-gbrain`, `sync-gbrain`, or `gbrain-advisor`
- Skillpack upgrade: `gstack-upgrade`
- Impeccable capability drift: `gstack-upgrade` with the `impeccable` map

## Codex Adaptation

Route by the requested outcome. A URL alone can identify an API, document,
or visual reference. Use a browser when the task needs one. Respect the
current permission boundary and verify the requested deliverable before
reporting completion. The local security review entry remains available
for compatibility with earlier installations.

## Guardrails

- Route to the narrowest skill that fits.
- If a request is already clearly inside another skill, use that skill directly.
- Do not claim upstream runtime support unless the corresponding Codex tools or local commands are available.
