"""Cross-check all LFS resources, including new files missing from either manifest."""
import hashlib
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
resources = json.loads((root / 'previews/resources.json').read_bytes())
files = json.loads((root / 'artwork.json').read_bytes())['files']
screenshots = json.loads((root / 'screenshots/manifest.json').read_bytes())
for manifest in (resources['illustrations'], resources['discover'], screenshots):
    more = manifest['files']
    if files.keys() & more.keys():
        raise SystemExit('Duplicate resource record')
    files.update(more)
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
