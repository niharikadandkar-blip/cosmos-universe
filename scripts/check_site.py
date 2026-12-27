#!/usr/bin/env python3
"""Checks the built site before it is deployed.

- Every local file referenced by the site exists (assets, vendor, linked pages).
- No build placeholders are left in the output.
- The exoplanet data is present and matches its recorded counts.
Exit code 0 means all checks passed.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ['index.html', 'about.html', 'credits.html', 'privacy.html']
failures = []

def fail(msg):
    failures.append(msg)
    print('FAIL', msg)

for page in PAGES:
    path = ROOT / page
    if not path.exists():
        fail(f'missing page {page}')
        continue
    text = path.read_text(encoding='utf-8')
    if '<!--THREE-->' in text or '/*LOGIC*/' in text or '/*EXO_JSON*/' in text:
        fail(f'{page} still contains a build placeholder')
    refs = set(re.findall(r'(?:src|href)="((?!https?:|mailto:|#)[^"]+)"', text))
    for ref in sorted(refs):
        target = (ROOT / ref.split('#')[0].split('?')[0])
        if ref.startswith('assets/') or ref.startswith('vendor/') or ref.endswith('.html'):
            if not target.exists():
                fail(f'{page} links to missing file {ref}')

# Data check: the bundled exoplanet data matches its provenance record
meta = json.loads((ROOT / 'data' / 'SOURCE.json').read_text(encoding='utf-8'))
systems = json.loads((ROOT / 'data' / 'exo.json').read_text(encoding='utf-8'))
planets = sum(len(s['p']) for s in systems)
if len(systems) != meta['systems'] or planets != meta['planets']:
    fail(f'data counts ({len(systems)} systems, {planets} planets) do not match SOURCE.json')

if failures:
    print(f'{len(failures)} problem(s) found')
    sys.exit(1)
print(f'site check passed: {len(PAGES)} pages, {len(systems)} systems, {planets} planets')
