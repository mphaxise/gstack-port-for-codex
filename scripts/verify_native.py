#!/usr/bin/env python3
"""Compare a local GBrain and GStack installation with synthetic fixtures only."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gstack_port_for_codex.brain import search_brain  # noqa: E402


def require(condition, label):
    if not condition:
        raise RuntimeError(f"Failed verification: {label}")


def execute(argv, cwd, env, content="", code=0):
    result = subprocess.run(argv, cwd=cwd, env=env, input=content, text=True,
                            capture_output=True, timeout=90)
    if result.returncode != code:
        raise RuntimeError(f"{Path(argv[0]).name} {argv[1]} returned {result.returncode}, expected {code}")
    return result.stdout


def environment():
    return {"PATH": os.pathsep.join([str(Path(sys.executable).parent), "/usr/bin", "/bin"]),
            "LANG": "en_US.UTF-8", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


def verify_brain(exe, root):
    fixture = root / "files" / "concepts"
    fixture.mkdir(parents=True)
    page = fixture / "juniper.md"
    slug = "concepts/juniper"
    original = "---\ntitle: Juniper\ntype: concept\n---\n# Juniper\n14:40 Pacific. Source A17.\n"
    corrected = original.replace("14:40", "15:40").replace("A17", "B29")
    page.write_text(original)
    env = dict(environment(), GBRAIN_HOME=str(root / "store"),
               GBRAIN_SKIP_STARTUP_HOOKS="1", GBRAIN_NO_TELEMETRY="1")

    def brain(*args, content="", code=0):
        return execute([exe, *args], root, env, content, code)

    def read(slug):
        return json.loads(brain("get", slug, "--include-content", "--json"))

    brain("init", "--pglite", "--db-only", "--no-embedding", "--non-interactive")
    brain("transcripts", "archive", "off")
    require("archive: off" in brain("transcripts", "archive", "status"), "archive setting")
    brain("put", slug, content=original)
    revision = read(slug)["revision"]
    require(search_brain(fixture.parent, "Juniper")[0].path == page, "file retrieval")
    hits = json.loads(brain("search", "Juniper", "--json"))
    require(any(hit["slug"] == slug and "A17" in hit["chunk_text"] for hit in hits), "native evidence")
    brain("put", "concepts/agenda", content="---\ntitle: Agenda\ntype: concept\n---\nSee [[concepts/juniper]].\n")
    links = json.loads(brain("backlinks", slug, "--json"))
    require(any(link["from_slug"] == "concepts/agenda" for link in links), "backlink")
    brain("put", slug, "--expected-revision", revision, content=corrected)
    page.write_text(corrected)
    require("15:40" in search_brain(fixture.parent, "B29")[0].snippet, "file correction")
    current = read(slug)
    require(current["revision"] != revision and "B29" in current["compiled_truth"], "new revision")
    stale = subprocess.run([exe, "put", slug, "--expected-revision", revision],
                           text=True, input=original, capture_output=True, env=env, cwd=root, timeout=60)
    require(stale.returncode != 0 and "revision" in (stale.stderr + stale.stdout).lower(),
            "stale write rejected")
    require(read(slug)["revision"] == current["revision"], "conflict retained correction")
    archive = str(root / "backup")
    brain("backup", "create", "--output", archive, "--json")
    copy = root / "recovered"
    brain("backup", "restore", archive, "--into", str(copy), "--json")
    env["GBRAIN_HOME"] = str(copy)
    restored = read(slug)
    require(restored["content_hash"] == current["content_hash"], "restored page hash")
    links = json.loads(brain("backlinks", slug, "--json"))
    require(any(link["from_slug"] == "concepts/agenda" for link in links), "restored links")
    hits = json.loads(brain("search", "Juniper", "--json"))
    require(any(row["slug"] == slug and "B29" in row["chunk_text"] for row in hits)
            and "14:40" not in str(hits), "retrieval after restore")
    print("PASS GBrain: keyword retrieval, source, link, correction, stale-write refusal, recovery")


def verify_stack(bun, source, root):
    env = dict(environment(), GSTACK_STATE_ROOT=str(root / "state"), GSTACK_OFFLINE="1")
    interpreter = root / "tools"
    interpreter.mkdir()
    (interpreter / "python3").symlink_to(sys.executable)
    env["PATH"] = str(interpreter) + os.pathsep + env["PATH"]
    repo = root / "sample"
    repo.mkdir()

    def native(name, *args, code=0):
        return execute([bun, "--no-env-file", "--no-install", "--config=/dev/null",
                        source / "bin" / name, *args], repo, env, code=code)

    (repo / "AGENTS.md").write_text("## Health Stack\n- typecheck: python3 check.py\n")
    (repo / "check.py").write_text(
        'from pathlib import Path\nraise SystemExit(0 if Path("state.txt").read_text()=="ready" else 1)\n')
    state = repo / "state.txt"
    state.write_text("broken")
    for args in (["init", "-q", "--template="], ["add", "--", "AGENTS.md", "check.py", "state.txt"],
                 ["-c", "user.email=fixture@localhost", "-c", "user.name=Fixture", "commit", "-qm", "fixture"]):
        execute(["git", *args], repo, env)
    require("python3 check.py" in native("gstack-checks", "detect"), "check detection")
    for value, code, verdict in [("broken", 1, "FAIL"), ("ready", 0, "PASS")]:
        state.write_text(value)
        execute([sys.executable, "check.py"], repo, env, code=code)
        result = native("gstack-checks", "run", "--only", "typecheck", "--allow-repo-commands", code=code)
        require(f"CHECK typecheck {verdict}" in result, "native vs project command")

    css = repo / "control.css"
    css.write_text("button { color: #232735; background-color: #f2eee1; }\n")
    bad = json.loads(native("gstack-design-lint", css.name, "--json", code=2))
    require(any(f["rule"] == "missing-focus-visible" for f in bad["findings"]), "missing keyboard focus")
    css.write_text(css.read_text() + """button:focus-visible { outline: 2px solid #2758ab; }
button:active { background-color: #ece9d8; }
button:disabled { opacity: .65; }
button:hover { color: #113399; }
""")
    good = json.loads(native("gstack-design-lint", css.name, "--json"))
    require(good["summary"]["blocks"] == good["summary"]["ask"] == 0, "corrected design")
    print("PASS GStack: project and native checks agree on red and green, keyboard focus regression detected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gbrain", type=Path)
    parser.add_argument("--bun", type=Path)
    parser.add_argument("--gstack-root", type=Path)
    args = parser.parse_args()
    if bool(args.bun) != bool(args.gstack_root) or not (args.gbrain or args.bun):
        parser.error("Supply --gbrain, or both --bun and --gstack-root")
    with tempfile.TemporaryDirectory(prefix="port-proof-") as tmp:
        if args.gbrain:
            verify_brain(args.gbrain.resolve(), Path(tmp).resolve())
        if args.bun:
            verify_stack(args.bun.resolve(), args.gstack_root.resolve(), Path(tmp).resolve())


if __name__ == "__main__":
    main()
