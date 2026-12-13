---
name: workflow-router
description: Choose a Codex workflow for an ambiguous or multi-stage request spanning engineering, design, research or local knowledge.
---

# Workflow router

Start from the requested outcome. Use a named skill directly. When several
workflows fit, consult the [intent map](references/intent-map.md) and pick
the narrowest one that can produce and verify the result. Add another only
when the next stage requires a different capability.

## Routing

- Engineering checks use `build-check`. For a migration use `port`, for
  GitHub Actions timing use `ci-audit`, and for local service fakes use
  `digital-twin`.
- For an approved visual reference use `design-taste`. For an existing
  interface use `design-quality`. For interactions or loops use `design-motion`.
- For a knowledge lookup use `query`. For an authorized memory update use
  `brain-ops`. Check a draft with `fact-check` and resolve uncertain
  identities with `resolve-before-asking`.
- Compare prompts with `eval-plan`. For a GBrain-specific skill use
  `gbrain-skill-creator`. Use `gstack-upgrade` and `gbrain-upgrade` for
  their respective package updates.

## Execution

Use the actual host's available tools. If a step is blocked, finish the
independent work and name the missing result. Check the destination before
retrying an uncertain external action. Preserve the user's scope across
every transition. A workflow suggestion alone grants no permission to
publish, write memory, install hooks or delegate.
