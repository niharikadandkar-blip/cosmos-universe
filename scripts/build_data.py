#!/usr/bin/env python3
"""Turn the Open Exoplanet Catalogue XML (mirror of NASA Exoplanet Archive data) into data/exo.json.

Usage:
  python3 scripts/build_data.py path/to/systems.xml.gz
  python3 scripts/build_data.py --download      # fetches from GitHub (needs internet)

Writes data/exo.json (compact array of systems) and data/SOURCE.json (provenance:
URL, SHA-256 of the input file, download/parse date, and counts).
"""
import gzip, hashlib, json, sys, datetime, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

URL = "https://github.com/OpenExoplanetCatalogue/oec_gzip/raw/master/systems.xml.gz"
ROOT = Path(__file__).resolve().parent.parent

def hms(s):
    try:
        p = [float(x) for x in s.split()]
        return (p[0] + p[1] / 60 + p[2] / 3600) * 15
    except Exception:
        return None

def dms(s):
    try:
        p = s.split()
        sign = -1 if p[0].startswith('-') else 1
        return sign * (abs(float(p[0])) + float(p[1]) / 60 + float(p[2]) / 3600)
    except Exception:
        return None

def num(el, tag):
    if el is None:
        return None
    x = el.find(tag)
    try:
        return float(x.text) if x is not None and x.text else None
    except ValueError:
        return None

def parse(raw: bytes):
    root = ET.fromstring(raw)
    systems = []
    for s in root.findall('system'):
        ra = hms(s.findtext('rightascension') or '')
        dec = dms(s.findtext('declination') or '')
        if ra is None or dec is None:
            continue
        st = s.find('star')
        planets = []
        for p in s.iter('planet'):
            y = num(p, 'discoveryyear')
            planets.append({
                'n': p.findtext('name'), 'm': num(p, 'mass'), 'r': num(p, 'radius'),
                'a': num(p, 'semimajoraxis'), 'P': num(p, 'period'), 'e': num(p, 'eccentricity'),
                'y': int(y) if y else None, 'd': p.findtext('discoverymethod'),
            })
        systems.append({
            'n': s.findtext('name'), 'ra': round(ra, 4), 'de': round(dec, 4),
            'd': num(s, 'distance'), 'sm': num(st, 'mass'), 'sr': num(st, 'radius'),
            'st': num(st, 'temperature'), 'p': planets,
        })
    return systems

def main():
    args = sys.argv[1:]
    if not args or args[0] == '--download':
        src = ROOT / 'data' / 'systems.xml.gz'
        urllib.request.urlretrieve(URL, src)
    else:
        src = Path(args[0])
    raw_gz = src.read_bytes()
    sha = hashlib.sha256(raw_gz).hexdigest()
    systems = parse(gzip.decompress(raw_gz))
    planets = sum(len(s['p']) for s in systems)
    (ROOT / 'data' / 'exo.json').write_text(json.dumps(systems, separators=(',', ':'), ensure_ascii=False), encoding='utf-8')
    meta = {
        'source': 'Open Exoplanet Catalogue (MIT), mirror of NASA Exoplanet Archive data',
        'url': URL,
        'input_file_sha256': sha,
        'input_file_bytes': len(raw_gz),
        'parsed_on_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'systems': len(systems),
        'planets': planets,
        'note': 'Mirror may lag NASA Exoplanet Archive. Re-run this script to refresh.',
    }
    (ROOT / 'data' / 'SOURCE.json').write_text(json.dumps(meta, indent=2), encoding='utf-8')
    print(f"systems={len(systems)} planets={planets} sha256={sha[:16]}...")

if __name__ == '__main__':
    main()
