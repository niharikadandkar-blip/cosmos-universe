#!/usr/bin/env python3
"""Build the site from src/ into two files:
  index.html                              source version (loads assets/ and vendor/three.min.js)
  dist/cosmos-universe-standalone.html    single file, everything embedded (works offline)
"""
import base64, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
tpl = (ROOT / 'src' / 'template.html').read_text(encoding='utf-8')
logic = (ROOT / 'src' / 'logic.js').read_text(encoding='utf-8')
exo = (ROOT / 'data' / 'exo.json').read_text(encoding='utf-8')
three = (ROOT / 'vendor' / 'three.min.js').read_text(encoding='utf-8')
assert '</script' not in three.lower(), 'three.min.js must not contain </script'

def core(s):
    s = s.replace('/*LOGIC*/', logic)
    s = s.replace('/*EXO_JSON*/', exo)
    return s

# Source version: asset paths stay relative
source = core(tpl).replace('<!--THREE-->', '<script src="vendor/three.min.js"></script>')
(ROOT / 'index.html').write_text(source, encoding='utf-8')

# Standalone: inline three.js and embed every assets/*.jpg as a data URI
def embed(m):
    path = ROOT / m.group(1)
    data = base64.b64encode(path.read_bytes()).decode()
    return f'data:image/jpeg;base64,{data}'
standalone = re.sub(r'assets/([A-Za-z0-9_]+\.jpg)', lambda m: embed(re.match(r'(assets/[A-Za-z0-9_]+\.jpg)', m.group(0))), core(tpl))
standalone = re.sub(r'<span class="sitelinks">.*?</span>', '', standalone, flags=re.S)
standalone = standalone.replace('<!--THREE-->', '<script>' + three + '</script>')
(ROOT / 'dist').mkdir(exist_ok=True)
(ROOT / 'dist' / 'cosmos-universe-standalone.html').write_text(standalone, encoding='utf-8')
print('built index.html', len(source), 'bytes; dist/cosmos-universe-standalone.html', len(standalone), 'bytes')
