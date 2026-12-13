# Runtime review

The port records a reason for every direct skill in the two upstream trees
and every local alias or retired entry. The source pins identify the exact
revision behind an adaptation. The [decision register](../data/upstream-review.json)
records the more recent comparison, including workflows that remain upstream.

| Source on December 12, 2026 | Direct entries | New adaptations | Other choices |
| --- | ---: | ---: | --- |
| [GStack](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265) | 66 | 2 | Keep the existing review and authoring routes for two cases. Leave crew administration, process control and cloud VMs with their owners. |
| [GBrain](https://github.com/garrytan/gbrain/tree/dc6d6dab2a7ccd97541ad1d6acbb9e7fb59795b5) | 76 | 8 | Four needs use existing workflows. Ten depend on additional accounts, storage, scope or infrastructure. |

The previous 41 deferrals now have individual rationales. Their earlier
adoption dates remain in the historical reconciliation. A review does not
establish behavioral equivalence. A runtime test establishes only the
specific operation it runs.

## Check drift

Run `python3 scripts/check_upstream_review.py --live`. It compares the
default branch of each upstream with the reviewed revision and reports new,
removed and changed package trees. A companion-file edit changes its
directory hash. A change outside a skill directory still advances the source
revision. Exit 0 means both match, 1 means review is due and 2 means the
check could not finish. The command reads metadata and executes no downloaded
code. Supply local Git checkouts with `--gstack-repo` and `--gbrain-repo`
to verify the pinned inventory.

## Run the optional native comparison

The December 12 comparison used Codex CLI 0.177.4, GBrain release 0.60.839.0,
Bun 1.4.5 and the pinned GStack checkout. The GBrain source review covers a
newer revision than the binary. The [Codex manual](https://developers.openai.com/codex/codex-manual.md)
and [host notes](astra-63.md) describe discovery, permissions and tool availability.

```bash
python3 scripts/verify_native.py --gbrain /path/to/gbrain \
  --bun /path/to/bun --gstack-root /path/to/gstack
```

Use verified executables and a trusted checkout. The test creates disposable
data and a temporary Git repository. It compares keyword lookup and corrected
facts, checks backlinks and rejected stale writes, and restores a native
backup into a different directory. The engineering fixture compares the
project command with GStack on failing and passing input. Static CSS checks
must catch missing keyboard focus and accept the corrected control. Browser
rendering, semantic retrieval and managed background workers need separate
tests. See [GBrain local setup](https://github.com/garrytan/gbrain/tree/v0.60.839.0)
and [GStack checks](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/build-check).
