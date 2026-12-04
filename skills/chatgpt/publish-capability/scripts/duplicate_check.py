#!/usr/bin/env python3
"""Compare staged capability to a complete, pinned library checkout; no writes."""
import argparse
import hashlib
import json
import re
from pathlib import Path

SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def inventory(folder):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f'Invalid capability directory: {folder}')
    files = {}
    for p in sorted(folder.rglob('*')):
        if p.is_symlink():
            raise ValueError(f'Symlink in snapshot: {p}')
        if p.is_dir():
            continue
        if not p.is_file():
            raise ValueError(f'Invalid file: {p}')
        name = p.relative_to(folder).as_posix()
        if name == 'MANIFEST.sha256':
            continue
        data = p.read_bytes()
        if name == 'release.json':
            meta = json.loads(data)
            meta.pop('version', None)
            data = json.dumps(meta, sort_keys=True, separators=(',', ':')).encode()
        files[name] = hashlib.sha256(data).hexdigest()
    source = sorted(v for k, v in files.items() if k.startswith('src/'))
    if not source:
        raise ValueError(f'No source files in {folder}')
    return files, source


def compare(staged, library):
    staged, library = Path(staged), Path(library)
    meta = read_json(staged / 'release.json')
    slug = meta['id']
    if not SLUG.fullmatch(slug) or slug != staged.name or meta['path'] != f'capabilities/{slug}':
        raise ValueError('Invalid staged identity')
    index = read_json(library / 'catalog.json')
    if index.get('schema_version') != 1 or not isinstance(index.get('capabilities'), list):
        raise ValueError('Unsupported or incomplete catalog')
    root = library / 'capabilities'
    if not root.is_dir() or root.is_symlink():
        raise ValueError('Missing capabilities directory')
    entries = {}
    for entry in index['capabilities']:
        eid = entry['id']
        if not SLUG.fullmatch(eid) or entry['path'] != f'capabilities/{eid}' or eid in entries:
            raise ValueError('Invalid or duplicate catalog identity')
        entries[eid] = entry
    actual = {p.name for p in root.iterdir() if p.is_dir()}
    if actual != set(entries):
        raise ValueError('Catalog/directory mismatch; reconcile before publishing')
    files, source = inventory(staged)
    exact, similar = [], []
    same = None
    for eid, entry in sorted(entries.items()):
        folder = root / eid
        if read_json(folder / 'release.json') != entry:
            raise ValueError(f'Catalog/release metadata mismatch: {eid}')
        old_files, old_source = inventory(folder)
        if eid == slug:
            same = {'id': eid, 'version': entry['version'], 'identical': files == old_files, 'same_source': source == old_source}
            continue
        if source == old_source:
            exact.append(eid)
            continue
        a, b = set(source), set(old_source)
        shared = len(a & b)
        if shared and shared / min(len(a), len(b)) >= 0.5:
            similar.append({'id': eid, 'shared_source_hashes': shared, 'overlap': round(shared / min(len(a), len(b)), 3)})
    if exact:
        action = 'REUSE' if same is None and len(exact) == 1 else 'REVIEW'
    elif same and same['identical']:
        action = 'SKIP'
    elif similar:
        action = 'REVIEW'
    elif same:
        action = 'UPDATE'
    else:
        action = 'NEW'
    return {'action': action, 'candidate': slug, 'existing': same, 'exact_source_matches': exact, 'similar_source_matches': similar, 'note': 'Hash checks do not establish semantic uniqueness. Review functionality, provenance and all catalog descriptions before writing.'}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('staged')
    p.add_argument('library', help='Complete current library snapshot, pinned to the reviewed remote commit')
    args = p.parse_args()
    try:
        print(json.dumps(compare(args.staged, args.library), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        p.exit(2, f'Preflight blocked: {exc}\n')
