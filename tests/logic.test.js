// Unit tests for the pure logic used by the page. Run with: npm test
const test = require('node:test');
const assert = require('node:assert/strict');
const L = require('../src/logic.js');

test('clamp keeps values in range', () => {
  assert.equal(L.clamp(-1, 0, 5), 0);
  assert.equal(L.clamp(9, 0, 5), 5);
  assert.equal(L.clamp(3, 0, 5), 3);
});

test('parseHMS converts hours, minutes, seconds to degrees', () => {
  assert.ok(Math.abs(L.parseHMS('12 20 43.0255') - 185.179) < 0.001); // 12h20m43s = 185.179 deg
  assert.equal(L.parseHMS('0 0 0'), 0);
  assert.equal(L.parseHMS(''), null);
  assert.equal(L.parseHMS('ab cd'), null);
});

test('parseDMS keeps the sign of the declination', () => {
  assert.ok(Math.abs(L.parseDMS('+17 47 34.3392') - 17.7928) < 0.001);
  assert.ok(L.parseDMS('-05 02 29.03') < 0);
  assert.ok(Math.abs(L.parseDMS('-05 02 29.03') + 5.0414) < 0.001);
  assert.equal(L.parseDMS(null), null);
});

test('sysRadius grows with distance and has a default', () => {
  assert.ok(L.sysRadius(10) < L.sysRadius(100));
  assert.ok(L.sysRadius(100) < L.sysRadius(1000));
  assert.ok(Math.abs(L.sysRadius(10) - (320 + 300 * Math.log10(2))) < 1e-9);
  assert.equal(L.sysRadius(null), L.sysRadius(200));
});

test('tempColor returns bluer for hotter stars and orange for cooler ones', () => {
  const hot = L.tempColor(9000), sun = L.tempColor(5800), cool = L.tempColor(3000);
  assert.ok(hot[2] > hot[0], 'hot stars are blue');
  assert.ok(cool[0] > cool[2], 'cool stars are red/orange');
  assert.deepEqual(L.tempColor(null), [1, 1, 1]);
});

test('planetColor and planetRadiusDisplay cover all masses', () => {
  assert.equal(typeof L.planetColor(0.01), 'number');
  assert.equal(L.planetColor(null), 0x9aa8c8);
  for (const m of [0.001, 0.3, 2, 50, null]) {
    const r = L.planetRadiusDisplay(m);
    assert.ok(r >= 0.3 && r <= 3.2, `radius in range for mass ${m}`);
  }
});

test('planetOrbitDisplay is monotonic and clamped', () => {
  assert.ok(L.planetOrbitDisplay(0.1) <= L.planetOrbitDisplay(1));
  assert.ok(L.planetOrbitDisplay(1) <= L.planetOrbitDisplay(10));
  assert.equal(L.planetOrbitDisplay(1e9), 40);
  assert.equal(L.planetOrbitDisplay(0), 5);
});

test('findFirst prefers exact matches, then substrings, and ignores empty queries', () => {
  const index = [{ name: 'Saturn' }, { name: 'Kepler-22' }, { name: 'Kepler-22 b' }];
  assert.equal(L.findFirst(index, 'saturn').name, 'Saturn');
  assert.equal(L.findFirst(index, 'kepler-22').name, 'Kepler-22');
  assert.equal(L.findFirst(index, '  kepler-22 b ').name, 'Kepler-22 b');
  assert.equal(L.findFirst(index, 'trappist'), undefined);
  assert.equal(L.findFirst(index, '   '), undefined);
});
