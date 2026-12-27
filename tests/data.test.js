// Checks on the bundled dataset. Run with: npm test
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const systems = JSON.parse(fs.readFileSync(path.join(root, 'data', 'exo.json'), 'utf8'));
const meta = JSON.parse(fs.readFileSync(path.join(root, 'data', 'SOURCE.json'), 'utf8'));

test('dataset counts match its provenance record', () => {
  const planets = systems.reduce((a, s) => a + s.p.length, 0);
  assert.equal(systems.length, meta.systems);
  assert.equal(planets, meta.planets);
});

test('every system has a valid sky position', () => {
  for (const s of systems) {
    assert.ok(s.ra >= 0 && s.ra < 360, `RA for ${s.n}`);
    assert.ok(s.de >= -90 && s.de <= 90, `Dec for ${s.n}`);
    assert.ok(typeof s.n === 'string' && s.n.length > 0);
  }
});

test('planets have a name and only plausible numbers', () => {
  for (const s of systems) {
    for (const p of s.p) {
      assert.ok(typeof p.n === 'string' && p.n.length > 0, `planet name in ${s.n}`);
      if (p.m != null) assert.ok(p.m > 0, `mass > 0 for ${p.n}`);
      if (p.a != null) assert.ok(p.a > 0, `semi-major axis > 0 for ${p.n}`);
      if (p.y != null) assert.ok(p.y >= 1980 && p.y <= 2100, `discovery year for ${p.n}`);
    }
  }
});

test('the NASA source file matches its recorded SHA-256', () => {
  const crypto = require('node:crypto');
  const nasa = meta.sources.find((x) => x.name.startsWith('NASA'));
  const actual = crypto.createHash('sha256').update(fs.readFileSync(path.join(root, nasa.file))).digest('hex');
  assert.equal(actual, nasa.file_sha256);
});

test('every system says whether its sky position was measured or placed', () => {
  const measured = systems.filter((s) => s.pos === 'measured').length;
  const placed = systems.filter((s) => s.pos === 'placed').length;
  assert.equal(measured + placed, systems.length);
  assert.equal(measured, meta.hosts_with_measured_position);
});

test('NASA planet rows are all present (6,488)', () => {
  assert.equal(systems.reduce((a, s) => a + s.p.length, 0), 6488);
});
