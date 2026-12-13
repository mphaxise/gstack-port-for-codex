#!/usr/bin/env python3
"""Compare the enabled definitions in a fresh Codex session with this checkout."""
from __future__ import annotations

import argparse
import asyncio
from collections import defaultdict
import json
from pathlib import Path
import sys

from install_skills import BUNDLES, SKILLS_ROOT, resolve_skills


async def catalog(cli: str, cwd: Path) -> list[dict]:
    server = await asyncio.create_subprocess_exec(
        cli, "app-server", "--listen", "stdio://", cwd=cwd,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.DEVNULL, limit=16 * 1024 * 1024,
    )

    async def rpc(method: str, params: dict, request_id: int | None = None):
        message = {"method": method, "params": params}
        if request_id is not None:
            message["id"] = request_id
        server.stdin.write((json.dumps(message) + "\n").encode())
        await server.stdin.drain()
        if request_id is None:
            return
        while line := await server.stdout.readline():
            reply = json.loads(line)
            if reply.get("id") != request_id:
                continue
            if "error" in reply:
                raise RuntimeError(f"Codex rejected {method}")
            return reply["result"]
        raise RuntimeError(f"Codex exited before answering {method}")

    try:
        await rpc("initialize", {"clientInfo": {"name": "skill_check", "version": "1.0"}}, 1)
        await rpc("initialized", {})
        result = await rpc("skills/list", {"cwds": [str(cwd)], "forceReload": True}, 2)
        for group in result["data"]:
            if Path(group["cwd"]).resolve() == cwd:
                if group.get("errors"):
                    raise RuntimeError(f"Codex reported {len(group['errors'])} skill load errors")
                return group["skills"]
        raise RuntimeError("Missing catalog for the requested project")
    finally:
        if server.returncode is None:
            server.terminate()
        await server.wait()


def check_skills(entries: list[dict], names: list[str], source: Path = SKILLS_ROOT) -> list[str]:
    active = defaultdict(list)
    for entry in entries:
        if entry.get("enabled"):
            active[entry["name"]].append(entry.get("path"))
    errors = []
    for name in names:
        paths = active[name]
        if len(paths) != 1:
            errors.append(f"{name}: expected one active definition, found {len(paths)}")
            continue
        if not paths[0] or Path(paths[0]).name != "SKILL.md":
            errors.append(f"{name}: host did not return a local SKILL.md")
            continue
        target = Path(paths[0]).parent
        directory = source / name
        for file in directory.rglob("*"):
            if file.is_file():
                relative = file.relative_to(directory)
                installed = target / relative
                if not installed.is_file() or installed.read_bytes() != file.read_bytes():
                    errors.append(f"{name}/{relative}: missing or different")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", default="codex", help="Codex CLI executable")
    parser.add_argument("--cwd", type=Path, default=Path.cwd(), help="Project to inspect")
    parser.add_argument("--bundle", choices=BUNDLES)
    parser.add_argument("--skill", action="append", dest="skills")
    args = parser.parse_args()
    try:
        names = resolve_skills(args.bundle, args.skills)
        entries = asyncio.run(asyncio.wait_for(catalog(args.codex, args.cwd.resolve()), timeout=30))
        issues = check_skills(entries, names)
    except (OSError, RuntimeError, ValueError, KeyError, asyncio.TimeoutError) as error:
        print(f"Catalog unavailable: {type(error).__name__} {error}", file=sys.stderr)
        return 2
    if issues:
        print("\n".join(issues))
        return 1
    print(f"Verified {len(names)} unique Codex skills and their packaged files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
