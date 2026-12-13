---
name: gstack-upgrade
description: Compare this Codex port with upstream GStack, refresh the mapped workflows and verify the installed definitions.
---

# GStack upgrade

Resolve the installed skill and its backing checkout. Check the branch,
working tree, upstream URL and update channel. For native installations,
inspect the runtime's source pointer and confirm the repository identity.
A stable install ahead of its channel waits for the next release. Preserve
local edits and use a clean candidate for a port update.

1. Run `codex --version` and refresh the official manual with the OpenAI Docs
   skill. Review the affected host capabilities before choosing fallbacks.
2. Compare pinned sources with an immutable upstream revision. Include
   renamed and removed entries, companion files and host changes. Adopt only
   the workflows actually reviewed. Record the source and review pins per
   skill and retain unresolved differences.
3. Rebuild the inventory and reconciliation from checked Git blobs. Run the
   repository milestone with both source checkouts. Verify a temporary
   installation and review the public boundary before publishing.
4. Install into the requested scope. Compare the resolved skill paths and
   bytes in a fresh Codex catalog with the tested checkout. A successful
   source update alone leaves local activation unverified.

## Astra 6.3

Upstream selects the lean preamble for GPT-6.3 Astra and every model tier.
Keep durable constraints in the project, load workflow details on demand,
and test the actual host's permissions. The upstream Codex adapter supports
native dispatch and hooks. Check both authorization and availability before
using either. A worker launch or wait timeout leaves the result outstanding.

[Host](https://github.com/garrytan/gstack/blob/526e27fbb46f55f4970826f44c03ac6ac882f265/hosts/codex.ts) · [Loadouts](https://github.com/garrytan/gstack/blob/526e27fbb46f55f4970826f44c03ac6ac882f265/modules/loadouts.json) · [Release channels](https://github.com/garrytan/gstack/blob/526e27fbb46f55f4970826f44c03ac6ac882f265/docs/releases.md)
