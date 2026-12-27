#!/usr/bin/env python3
"""Build data/exo.json from the NASA Exoplanet Archive Planetary Systems table.

Inputs:
  data/raw/planetary_systems_nasa.json  NASA table (default parameter set), as downloaded
  data/oec_coords.json                  sky coordinates matched by name (Open Exoplanet Catalogue)

Outputs:
  data/exo.json       one entry per host star, with its planets
  data/SOURCE.json    provenance: checksums, counts, and units

Stars without a matched sky position are placed by a fixed rule (FNV-1a hash of the name)
and marked pos="placed". Those positions are NOT measurements.
Run: python3 scripts/build_data_nasa.py
"""
import hashlib, json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / 'data' / 'raw' / 'planetary_systems_nasa.json'
COORDS = ROOT / 'data' / 'oec_coords.json'
EARTH_PER_JUPITER_MASS = 317.8
EARTH_PER_JUPITER_RADIUS = 11.21

def norm(name):
    return re.sub(r'\s+', ' ', str(name or '')).strip().lower()

def fnv1a(text):
    h = 2166136261
    for byte in text.encode('utf-8'):
        h = ((h ^ byte) * 16777619) & 0xFFFFFFFF
    return h / 0xFFFFFFFF

def placed_position(name):
    ra = fnv1a(name + '|ra') * 360
    dec = math.degrees(math.asin(2 * fnv1a(name + '|dec') - 1))
    return round(ra, 4), round(dec, 4)

def num(x):
    return None if x is None else float(x)

def build():
    raw_bytes = RAW.read_bytes()
    nasa = json.loads(raw_bytes.decode('utf-8'))
    rows = nasa['data']
    coords = json.loads(COORDS.read_text(encoding='utf-8'))
    hosts = {}
    for row in rows:
        hosts.setdefault(row['hostname'], []).append(row)
    systems, measured = [], 0
    for host, planets_rows in hosts.items():
        c = coords.get(norm(host))
        first = planets_rows[0]
        if c:
            ra, de, pos = c['ra'], c['de'], 'measured'
            measured += 1
        else:
            ra, de = placed_position(host)
            pos = 'placed'
        planets = []
        for p in planets_rows:
            planets.append({
                'n': p['pl_name'],
                'm': round(p['pl_bmasse'] / EARTH_PER_JUPITER_MASS, 6) if p['pl_bmasse'] else None,
                'r': round(p['pl_rade'] / EARTH_PER_JUPITER_RADIUS, 5) if p['pl_rade'] else None,
                'a': num(p['pl_orbsmax']), 'P': num(p['pl_orbper']), 'e': None,
                'y': int(p['disc_year']) if p['disc_year'] else None,
                'd': p['discoverymethod'], 'f': p['disc_facility'],
            })
        systems.append({
            'n': host, 'ra': ra, 'de': de, 'pos': pos, 'd': num(first['sy_dist']),
            'sm': num(first['st_mass']), 'sr': num(first['st_rad']), 'st': num(first['st_teff']),
            'p': planets,
        })
    (ROOT / 'data' / 'exo.json').write_text(
        json.dumps(systems, separators=(',', ':'), ensure_ascii=False), encoding='utf-8')
    meta = {
        'sources': [
            {'name': 'NASA Exoplanet Archive, Planetary Systems (default parameter set)',
             'url': nasa['meta'].get('url'), 'file': 'data/raw/planetary_systems_nasa.json',
             'file_sha256': hashlib.sha256(raw_bytes).hexdigest(),
             'downloaded': nasa['meta'].get('downloadedAt'), 'rows': len(rows)},
            {'name': 'Open Exoplanet Catalogue (MIT), sky coordinates matched by name only',
             'file': 'data/oec_coords.json', 'matched_hosts': measured},
        ],
        'systems': len(systems), 'planets': len(rows),
        'hosts_with_measured_position': measured,
        'hosts_with_placed_position': len(systems) - measured,
        'units': {
            'mass': 'Jupiter masses (converted from Earth masses, /317.8)',
            'radius': 'Jupiter radii (converted from Earth radii, /11.21)',
            'distance': 'parsecs', 'orbit': 'AU (semi-major axis), days (period)'},
        'note': 'Stars with pos="placed" have no measured sky position. Do not read them as measurements.',
    }
    (ROOT / 'data' / 'SOURCE.json').write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f'systems={len(systems)} planets={len(rows)} measured={measured} placed={len(systems) - measured}')

if __name__ == '__main__':
    build()
