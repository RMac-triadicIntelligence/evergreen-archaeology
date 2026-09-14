#!/usr/bin/env python3
"""Verify preserved bytes in the archive and expanded packet; do not run experiments."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import zipfile


ROOT = Path(__file__).resolve().parent


def relative_path(value: str) -> Path:
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts or "\\" in value or ":" in value:
        raise ValueError(f"Unsafe relative path: {value!r}")
    if path.as_posix() != value or value == ".":
        raise ValueError(f"Noncanonical relative path: {value!r}")
    return Path(*path.parts)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify(root: Path) -> dict:
    failures = []
    result = {"repository_integrity": False, "failures": failures}
    try:
        manifest = json.loads((root / "provenance/source_manifest.json").read_text(encoding="utf-8"))
        if manifest["format_version"] != 1:
            raise ValueError("Unsupported source-manifest format")
        packet = root / relative_path(manifest["packet_root"])
        archive = root / relative_path(manifest["archive"]["path"])
        if archive.is_symlink() or not archive.is_file():
            raise ValueError("Original archive is missing or is a symbolic link")
        archive_bytes = archive.read_bytes()
        archive_info = manifest["archive"]
        if len(archive_bytes) != archive_info["bytes"] or digest(archive_bytes) != archive_info["sha256"]:
            failures.append("Original archive differs from the supplied ZIP")
        expected = {}
        for item in manifest["files"]:
            name = item["path"]
            relative_path(name)
            if name in expected:
                raise ValueError(f"Duplicate source-manifest path: {name}")
            expected[name] = item

        if packet.is_symlink() or not packet.is_dir():
            raise ValueError("Expanded packet is missing or is a symbolic link")
        actual = set()
        for path in packet.rglob("*"):
            name = path.relative_to(packet).as_posix()
            if path.is_symlink():
                failures.append(f"Symbolic link in expanded packet: {name}")
            elif path.is_file():
                actual.add(name)
        for name in sorted(actual - expected.keys()):
            failures.append(f"Unexpected expanded file: {name}")
        for name, item in expected.items():
            path = packet / relative_path(name)
            if name not in actual:
                failures.append(f"Missing expanded file: {name}")
                continue
            data = path.read_bytes()
            if len(data) != item["bytes"] or digest(data) != item["sha256"]:
                failures.append(f"Expanded file differs from supplied bytes: {name}")

        with zipfile.ZipFile(archive) as zipped:
            members = [item for item in zipped.infolist() if not item.is_dir()]
            names = [item.filename for item in members]
            if len(names) != len(set(names)) or set(names) != expected.keys():
                failures.append("Archive member list differs from source manifest")
            for item in members:
                relative_path(item.filename)
                if stat.S_ISLNK(item.external_attr >> 16):
                    failures.append(f"Symbolic link in archive: {item.filename}")
                    continue
                reference = expected.get(item.filename)
                if reference is not None:
                    data = zipped.read(item)
                    if len(data) != reference["bytes"] or digest(data) != reference["sha256"]:
                        failures.append(f"Archived member differs from source manifest: {item.filename}")

        original = json.loads((packet / "PACKET_MANIFEST.json").read_text(encoding="utf-8"))
        coverage = set()
        for item in original["files"]:
            name = item["path"]
            path = packet / relative_path(name)
            if name in coverage:
                failures.append(f"Duplicate original packet-manifest path: {name}")
            coverage.add(name)
            if path.is_symlink() or not path.is_file():
                failures.append(f"Original packet manifest: missing file {name}")
            else:
                data = path.read_bytes()
                if digest(data) != item["sha256"] or len(data) != item["bytes"]:
                    failures.append(f"Original packet manifest: mismatch {name}")
        if coverage != expected.keys() - {"PACKET_MANIFEST.json"}:
            failures.append("Original packet-manifest coverage differs from the preserved packet")
        result.update({
            "expanded_files_checked": len(expected),
            "original_manifest_entries_checked": len(original["files"]),
            "archive_sha256": digest(archive_bytes),
            "scope": "Byte preservation; research verdicts remain those in the evidence packet",
        })
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as exc:
        failures.append(f"Verification could not complete: {exc}")
    result["repository_integrity"] = not failures
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root (default: this script's directory)")
    args = parser.parse_args()
    result = verify(args.root.resolve())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["repository_integrity"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
