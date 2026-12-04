#!/usr/bin/env python3
"""Validate a curated capability directory and produce a reproducible ZIP."""
import argparse
import hashlib
import json
import re
import stat
import zipfile
from pathlib import Path

REQUIRED = {"README.md", "SKILL.md", "VALIDATION.md", "LICENSE", "release.json"}
BLOCKED = {".git", ".venv", "node_modules", "__pycache__", ".DS_Store", "credentials.json", "secrets.json", "id_rsa", "id_ed25519"}
SECRET = re.compile(rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16}")
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
VERSION = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?\Z")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def package(source, output):
    source, output = Path(source), Path(output)
    if source.is_symlink():
        raise ValueError("Staging root must not be a symlink")
    source, output = source.resolve(), output.resolve()
    if not source.is_dir() or output == source or source in output.parents:
        raise ValueError("Use a staging directory and an output directory outside it")
    files = {}
    for p in sorted(source.rglob("*")):
        rel = p.relative_to(source)
        if p.is_symlink() or any(x in BLOCKED or x == ".env" or (x.startswith(".env.") and x != ".env.example") for x in rel.parts):
            raise ValueError(f"Review and remove blocked path: {rel}")
        if p.is_dir():
            continue
        if not p.is_file() or any(ord(c) < 32 or c == "\\" for c in rel.as_posix()):
            raise ValueError(f"Unsupported path: {rel}")
        if p.suffix.lower() in {".pem", ".key", ".p12", ".pfx"}:
            raise ValueError(f"Review potentially sensitive file: {rel}")
        if rel.as_posix() == "MANIFEST.sha256":
            continue
        data = p.read_bytes()
        if SECRET.search(data):
            raise ValueError(f"Possible secret in {rel}; review locally before release")
        files[rel.as_posix()] = data
    missing = REQUIRED - files.keys()
    if missing or any(not files[k].strip() for k in REQUIRED):
        raise ValueError(f"Missing or empty required files: {sorted(missing)}")
    for folder in ("src", "examples", "tests"):
        if not any(k.startswith(folder + "/") and v.strip() for k, v in files.items()):
            raise ValueError(f"Missing meaningful {folder}/ files")
    entry = json.loads(files["release.json"])
    for key in ("id", "title", "description", "version", "path", "status", "license"):
        if not isinstance(entry.get(key), str) or not entry[key].strip():
            raise ValueError(f"Invalid release metadata: {key}")
    slug, version = entry["id"], entry["version"]
    if not ID.fullmatch(slug) or len(slug) > 64 or source.name != slug or entry["path"] != "capabilities/" + slug:
        raise ValueError("Release ID, staging folder and catalog path must agree")
    if not VERSION.fullmatch(version) or entry["status"] not in {"experimental", "validated", "deprecated"}:
        raise ValueError("Invalid version or status")
    if not isinstance(entry.get("tags"), list) or not all(isinstance(t, str) and t.strip() for t in entry["tags"]):
        raise ValueError("Tags must be an array of nonempty strings")
    manifest = "".join(f"{digest(v)}  {k}\n" for k, v in sorted(files.items())).encode()
    output.mkdir(parents=True, exist_ok=True)
    stem = f"{slug}-v{version}"
    archive = output / (stem + ".zip")
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for k, v in sorted({**files, "MANIFEST.sha256": manifest}.items()):
            info = zipfile.ZipInfo(f"{slug}/{k}", (1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, v)
    (output / (stem + ".sha256")).write_text(f"{digest(archive.read_bytes())}  {archive.name}\n", encoding="utf-8")
    (output / (stem + ".manifest.sha256")).write_bytes(manifest)
    (output / (stem + ".catalog-entry.json")).write_text(json.dumps(entry, indent=2) + "\n", encoding="utf-8")
    return archive


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source")
    p.add_argument("output")
    a = p.parse_args()
    print(package(a.source, a.output))
