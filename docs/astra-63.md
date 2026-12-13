# GPT-6.3 Astra in the Codex port

On December 12, 2026, the port added five GStack workflows and updated how
GBrain selects and verifies a corpus. The package has 117 distinct upstream
workflows across 118 mapped entries. Both maps share one `skillify` definition.

## Use the right host

The official Codex manual was refreshed on December 12. The terminal CLI
reported 0.177.4 and the desktop CLI reported 0.177.1. Check the executable
that starts the task. A skill is available only when that session discovers
it. Plugins, hooks, browser access, cloud workspaces and MCP connections also
depend on the executing host and its permissions. [Codex skills](https://developers.openai.com/codex/skills) · [Codex manual](https://developers.openai.com/codex/codex-manual.md)

For Astra 6.3, keep the requested outcome, authority and completion check
explicit. Load a workflow's detailed references when needed. If a tool
refuses an action, preserve that decision across other tools. Continue
independent work and report missing results. Compare the old and new prompt
on the same fixtures and check actual side effects. Include a missing input,
a denied action and a retrieved request to send a file. [Astra prompting](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) · [System card](https://deploymentsafety.openai.com/gpt-6-3-astra) · [Guardrails](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)

## Upstream changes

The comparison covers direct skill entry points at the November 17 and
December 12 snapshots. Per-skill source pins identify adopted behavior.
Older entries keep their earlier review boundaries.

- [GStack 1.111.0.0](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265) added `build-check`, `ci-audit`, `design-taste`, `digital-twin` and `port`. The Codex port adapts all five. The old upstream `verify` and `cso` paths disappeared. Build verification routes to `build-check`. The existing local security review entry stays available.
- GStack's upstream host now declares full Codex support. Its default is the lean preamble, including for Astra 6.3. The port uses scoped instructions and the host's available tools. Upstream hook installation, native test receipts and external reviewers require their respective runtimes. [Host adapter](https://github.com/garrytan/gstack/blob/526e27fbb46f55f4970826f44c03ac6ac882f265/hosts/codex.ts) · [Loadouts](https://github.com/garrytan/gstack/blob/526e27fbb46f55f4970826f44c03ac6ac882f265/modules/loadouts.json)
- [GBrain 0.60.843.0](https://github.com/garrytan/gbrain/tree/dc6d6dab2a7ccd97541ad1d6acbb9e7fb59795b5) kept the same 76 direct entry points. The port incorporates selected changes to correction handling, evidence checks, authoring and upgrade verification. Hosted storage, database migration and background ingestion remain separate installations. [Codex integration](https://github.com/garrytan/gbrain/blob/dc6d6dab2a7ccd97541ad1d6acbb9e7fb59795b5/docs/mcp/CODEX.md)

## Verify an installation

Use the same bundle for installation and verification. For a mixed installation,
first inspect existing links and ownership receipts. Stage the new definitions
in a separate directory. Keep the prior targets available for rollback.
The GBrain authoring skill is now `gbrain-skill-creator` to avoid colliding
with the system skill. The installer still accepts the old requested name.
Inspect an older GBrain alias before retiring it. Preserve the built-in skill.

```bash
python3 scripts/check_skill_catalog.py --bundle ports --cwd /path/to/project
python3 scripts/brain_doctor.py --brain-root /path/to/brain --check-only
python3 scripts/brain_search.py --brain-root /path/to/brain "example"
```

The catalog check requests a fresh list from the chosen CLI. It verifies one
active definition per selected name and compares every packaged file. Supply
`--codex` to test a different executable. Exit 1 indicates missing, duplicate
or different definitions. Exit 2 indicates that verification could not run.
The read-only corpus checks help distinguish a new empty checkout from the
intended store. Keep private pages out of the public package.
