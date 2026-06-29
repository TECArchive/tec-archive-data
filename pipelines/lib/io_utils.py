"""I/O helpers: JSONL writing, checksums, and dataset manifests."""
from __future__ import annotations
import json
import os
import hashlib
import datetime
from typing import Iterable, Any


def write_jsonl(path: str, records: Iterable[dict[str, Any]]) -> int:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    n = 0
    with open(path, "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")
            n += 1
    return n


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_manifest(manifest_path: str, dataset_paths: list[str]) -> dict:
    """Write a checksum + provenance manifest for a set of dataset files."""
    entries = []
    for p in dataset_paths:
        if os.path.exists(p):
            entries.append({
                "file": os.path.relpath(p),
                "bytes": os.path.getsize(p),
                "sha256": sha256_file(p),
            })
    manifest = {
        "generated_at": datetime.datetime.utcnow().isoformat() + "Z",
        "files": entries,
    }
    os.makedirs(os.path.dirname(manifest_path) or ".", exist_ok=True)
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
    return manifest
