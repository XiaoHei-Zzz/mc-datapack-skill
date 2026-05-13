#!/usr/bin/env python3
"""Package a Minecraft datapack source directory into a zip with basic checks."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if path.is_file():
            yield path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True, help="Datapack source directory")
    parser.add_argument("--out", required=True, help="Output zip path")
    args = parser.parse_args()

    src = Path(args.src).resolve()
    out = Path(args.out).resolve()

    if not src.is_dir():
        print(f"ERROR: source is not a directory: {src}", file=sys.stderr)
        return 2

    pack = src / "pack.mcmeta"
    data = src / "data"
    if not pack.is_file():
        print("ERROR: pack.mcmeta missing at source root", file=sys.stderr)
        return 2
    if not data.is_dir():
        print("ERROR: data/ missing at source root", file=sys.stderr)
        return 2

    try:
        json.loads(pack.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print(f"ERROR: pack.mcmeta is not valid JSON: {exc}", file=sys.stderr)
        return 2

    bad_json = []
    for path in iter_files(src):
        if path.suffix == ".json":
            try:
                json.loads(path.read_text(encoding="utf-8-sig"))
            except Exception as exc:
                bad_json.append((path.relative_to(src), exc))
    if bad_json:
        for path, exc in bad_json:
            print(f"ERROR: invalid JSON {path}: {exc}", file=sys.stderr)
        return 2

    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()

    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in iter_files(src):
            zf.write(path, path.relative_to(src).as_posix())

    digest = hashlib.sha512(out.read_bytes()).hexdigest()
    print(json.dumps({"zip": str(out), "sha512": digest, "bytes": out.stat().st_size}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
