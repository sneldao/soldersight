#!/usr/bin/env python3
"""Verify SHA-256 hashes for the frozen U1 PrintSight evidence inputs."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--manifest", default=str(ROOT / "results" / "frozen_evidence_manifest.json")
    )
    args = parser.parse_args()
    manifest_path = Path(args.manifest)
    root = manifest_path.parent.parent
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    failed = []
    for item in manifest["files"]:
        path = root / item["path"]
        if not path.exists():
            failed.append((item["path"], "missing"))
            print(f"FAIL  {item['path']}  missing")
            continue
        digest = sha256_file(path)
        ok = digest == item["sha256"] and path.stat().st_size == item["bytes"]
        print(
            f"{'PASS' if ok else 'FAIL'}  {item['path']}  sha256={digest[:12]}… bytes={path.stat().st_size}"
        )
        if not ok:
            failed.append((item["path"], "hash/size mismatch"))
    if failed:
        sys.exit(f"{len(failed)} frozen evidence file(s) failed verification")
    print(
        f"all {len(manifest['files'])} frozen evidence files verified: {manifest['name']}"
    )


if __name__ == "__main__":
    main()
