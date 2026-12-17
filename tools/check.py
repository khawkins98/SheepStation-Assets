"""Cross-check all LFS resources, including new files missing from either manifest."""
import hashlib
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
resources = json.loads((root / 'previews/resources.json').read_bytes())
artwork = json.loads((root / 'artwork.json').read_bytes())


def require_text(record, fields, label):
    for field in fields:
        if not isinstance(record.get(field), str) or not record[field].strip():
            raise SystemExit(f'Missing {label} {field}')


require_text(artwork, ('artist', 'source', 'license'), 'artwork')
require_text(resources, ('license',), 'preview')
files = artwork['files'].copy()
for group in ('windows', 'discover'):
    require_text(resources[group], ('source',), group)
    more = resources[group]['files']
    if files.keys() & more.keys():
        raise SystemExit('Duplicate resource record')
    files.update(more)
# A file committed without LFS and missing from both manifests is invisible
# to a manifest-vs-LFS comparison alone.
paths = subprocess.check_output(
    ['git', 'ls-files', '-z', '--', 'masters', 'previews'], cwd=root, text=True)
payloads = set(paths.split('\0')) - {'', 'previews/resources.json', 'previews/windows.json'}
if payloads != set(files):
    raise SystemExit('Inventory mismatch: ' + str(sorted(payloads ^ files.keys())))
tracked = subprocess.check_output(['git', 'lfs', 'ls-files', '-l'], cwd=root, text=True)
objects = {}
for line in tracked.splitlines():
    digest, _, path = line.split(' ', 2)
    objects[path] = digest
if files != objects:
    raise SystemExit('Manifest mismatch: ' + str(files.items() ^ objects.items()))
for path, digest in files.items():
    if hashlib.sha256((root / path).read_bytes()).hexdigest() != digest:
        raise SystemExit(f'Check {path} or run git lfs pull')
print(f'Verified {len(files)} LFS resources')
