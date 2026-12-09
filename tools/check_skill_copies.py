"""Verify host skill copies are exact, without writing anything."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[1]
def inventory(path):
    if not path.is_dir():
        raise SystemExit(f'Missing directory: {path.name}')
    if any(p.is_symlink() for p in path.rglob('*')):
        raise SystemExit('Unexpected symlink in skill tree')
    return {p.relative_to(path).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in path.rglob('*') if p.is_file()}
source = inventory(ROOT / 'skills')
for host in ('.claude/skills', '.agents/skills'):
    if inventory(ROOT / host) != source:
        raise SystemExit(f'Skill copy differs: {host}')
    print(f'{host}: {len(source)} files match')
print('PASS: both host skill copies match canonical skills')
