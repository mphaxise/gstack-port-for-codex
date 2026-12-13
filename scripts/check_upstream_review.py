#!/usr/bin/env python3
"""Check the recorded workflow decisions and detect upstream package drift."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gstack_port_for_codex.upstream_drift import (  # noqa: E402
    UpstreamDriftError, fetch_branch_head, fetch_json, fetch_repo_metadata, github_token_from_env,
)

MAPS = {"gstack": "skill-map.json", "gbrain": "gbrain-skill-map.json"}
DECISIONS = {"adapt", "retain", "adopt", "host", "native-pilot", "hold", "covered", "legacy", "alias"}


def packages(name, tree):
    """Hash entire workflow directories, including supporting scripts and references."""
    pattern = r"([^/]+)/SKILL.md" if name == "gstack" else r"skills/([^/]+)/SKILL.md"
    result = {}
    for path, oid in tree.items():
        match = re.fullmatch(pattern, path)
        if match:
            result[match[1]] = tree[path.rsplit("/", 1)[0]]
        elif name == "gstack" and path == "SKILL.md":
            result["gstack"] = oid
    if not result:
        raise ValueError(f"{name}: no upstream workflows found")
    return result


def read_checkout(directory, revision):
    out = subprocess.check_output(
        ["git", "-C", directory, "ls-tree", "-rt", "-z", revision], text=True
    )
    tree = {}
    for item in out.split("\0"):
        if item:
            details, path = item.split("\t", 1)
            tree[path] = details.split()[-1]
    return tree


def live_tree(name, token):
    metadata = fetch_repo_metadata("garrytan", name, token)
    head = fetch_branch_head("garrytan", name, metadata["default_branch"], token)["sha"]
    url = f"https://api.github.com/repos/garrytan/{name}/git/trees/{head}?recursive=1"
    response = fetch_json(url, token)
    if response.get("truncated", True):
        raise UpstreamDriftError(f"{name}: incomplete Git tree")
    return head, {row["path"]: row["sha"] for row in response["tree"]}


def validate(name, review, mapping):
    if review["revision"] != mapping["source"]["latest_checked_commit"]:
        raise ValueError(f"{name}: revision mismatch")
    rows = review["workflows"]
    mapped = {s["upstream_slug"] for s in mapping["skills"]}
    for slug in sorted(mapped | rows.keys()):
        row = rows.get(slug, {})
        decision = row.get("decision")
        if decision not in DECISIONS or not row.get("reason", "").strip():
            raise ValueError(f"{name}/{slug}: missing decision or reason")
        if slug not in mapped and decision not in {"hold", "covered"}:
            raise ValueError(f"{name}/{slug}: check local mapping")
        if decision in {"legacy", "alias"}:
            if "tree" in row:
                raise ValueError(f"{name}/{slug}: unexpected upstream entry")
        elif not re.fullmatch("[a-f0-9]{40}", row.get("tree", "")):
            raise ValueError(f"{name}/{slug}: invalid tree ID")


def differences(rows, current):
    expected = {slug: row["tree"] for slug, row in rows.items() if "tree" in row}
    return {
        "added": sorted(current.keys() - expected.keys()),
        "removed": sorted(expected.keys() - current.keys()),
        "changed": sorted(k for k in current.keys() & expected.keys() if current[k] != expected[k]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Compare GitHub heads without running upstream code")
    parser.add_argument("--gstack-repo", type=Path)
    parser.add_argument("--gbrain-repo", type=Path)
    args = parser.parse_args()
    if bool(args.gstack_repo) != bool(args.gbrain_repo):
        parser.error("Provide both upstream checkouts")
    review = json.loads((ROOT / "data/upstream-review.json").read_text())
    token = github_token_from_env() if args.live else None
    result = 0
    for name, filename in MAPS.items():
        record = review[name]
        mapping = json.loads((ROOT / "data" / filename).read_text())
        validate(name, record, mapping)
        revision = record["revision"]
        rows = record["workflows"]
        print(f"{name} {revision}: {len(rows)} decisions")
        if args.gstack_repo:
            tree = read_checkout(getattr(args, f"{name}_repo"), revision)
            if any(differences(rows, packages(name, tree)).values()):
                raise ValueError(f"{name}: recorded inventory differs from the pinned Git tree")
        if args.live:
            head, tree = live_tree(name, token)
            delta = differences(rows, packages(name, tree))
            print(json.dumps({"source": name, "head": head, **delta}, sort_keys=True))
            if head != revision or any(delta.values()):
                result = 1
    return result


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError, UpstreamDriftError) as error:
        print(f"Review verification unavailable: {error}", file=sys.stderr)
        sys.exit(2)
