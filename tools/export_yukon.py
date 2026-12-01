#!/usr/bin/env python3
"""Write a Yukon create dry-run request to stdout. Performs no network operation."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROOT_FILES = ['challenge.json','README.md','verifier.json','benchmark.json','checker-tests.json',
              'rules.md','simulation.json','parent-authority.json','source/LICENSE','source/NOTICE']
PACKAGE_DIRS = ['checkers','examples','judges','submission','tests','tools']


def build_request():
    config = json.loads((ROOT / 'challenge.json').read_text())
    selected = [ROOT / name for name in ROOT_FILES]
    for name in PACKAGE_DIRS:
        selected.extend(path for path in (ROOT / name).rglob('*') if path.is_file()
                        and '__pycache__' not in path.parts and path.suffix in {'.md','.json','.py'})
    files = {path.relative_to(ROOT).as_posix():path.read_bytes().decode('utf-8') for path in sorted(selected)}
    course = json.loads(files['checkers/course.json'])
    paper = course['source']
    files['source/PAPER.md'] = (
        'The original PDF is supplied in the full downloadable ZIP. In this text-only hosted checkout, '
        'download the pinned edition to source/paper.pdf for inspection.\n\n'
        'https://github.com/anthropics/formal-math/raw/487d55985d80f85f6b749248c513ec43eae38336/lattices/papers/'
        '01-quasi-polynomial-quantum-algorithms.pdf\n\nExpected SHA-256: '+paper['sha256']+'\n')
    sizes = [len(value.encode()) for value in files.values()]
    if len(files) > 256 or max(sizes) > 2_097_152 or sum(sizes) > 16_777_216:
        raise ValueError('package exceeds Yukon text source limits')
    digest = hashlib.sha256(json.dumps([config,files],sort_keys=True).encode()).hexdigest()
    return {**config,'idempotencyKey':'dry:'+digest,'dryRun':True,'files':files}


if __name__ == '__main__':
    print(json.dumps(build_request(),ensure_ascii=False))
