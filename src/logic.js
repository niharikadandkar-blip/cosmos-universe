/*
 * COSMOS pure logic: no DOM, no three.js. Shared by the page and the tests.
 * Works in browsers (window.COSMOS_LOGIC) and in Node (module.exports).
 */
(function (root) {
  'use strict';
  const L = {};

  L.clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  // Display distance from the Sun for a star at d parsecs (compressed scale).
  L.sysRadius = (d) => 320 + 300 * Math.log10(1 + (d || 200) / 10);

  // Star colour from effective temperature in kelvin, returned as [r, g, b] in 0..1.
  L.tempColor = function (t) {
    if (!t) return [1, 1, 1];
    if (t > 7000) return [0.75, 0.85, 1];
    if (t > 5800) return [1, 1, 0.95];
    if (t > 5000) return [1, 0.92, 0.7];
    if (t > 4000) return [1, 0.75, 0.45];
    return [1, 0.55, 0.35];
  };

  // Planet colour from mass in Jupiter masses, as a hex number.
  L.planetColor = function (m) {
    if (m == null) return 0x9aa8c8;
    if (m < 0.1) return 0x8fa6c4;
    if (m < 0.5) return 0x6fd0c0;
    if (m < 5) return 0x7fa6ff;
    return 0xf0b070;
  };

  // Display radius for a planet of mass m (Jupiter masses), clamped for legibility.
  L.planetRadiusDisplay = (m) => L.clamp(0.35 + 0.9 * Math.cbrt(m || 0.2), 0.3, 3.2);

  // Display orbit radius for a planet at a AU.
  L.planetOrbitDisplay = (a) => L.clamp(5 + 9 * Math.log10(1 + a * 10), 5, 40);

  // Parse "12 20 43.0255" (hours minutes seconds) to degrees of right ascension.
  L.parseHMS = function (s) {
    const text = String(s || '').trim();
    if (!text) return null;
    const p = text.split(/\s+/).map(Number);
    if (p.length < 1 || p.some(Number.isNaN)) return null;
    const h = p[0] + (p[1] || 0) / 60 + (p[2] || 0) / 3600;
    return h * 15;
  };

  // Parse "+17 47 34.3392" (degrees minutes seconds) to signed degrees of declination.
  L.parseDMS = function (s) {
    const text = String(s || '').trim();
    if (!text) return null;
    const p = text.split(/\s+/);
    const sign = p[0].startsWith('-') ? -1 : 1;
    const parts = p.map(Number);
    if (parts.some(Number.isNaN)) return null;
    return sign * (Math.abs(parts[0]) + (parts[1] || 0) / 60 + (parts[2] || 0) / 3600);
  };

  // Find the first item whose name matches q: exact match first, then substring.
  L.findFirst = function (index, q) {
    const needle = String(q || '').trim().toLowerCase();
    if (!needle) return undefined;
    return index.find((x) => x.name.toLowerCase() === needle) ||
           index.find((x) => x.name.toLowerCase().includes(needle));
  };

  if (typeof module !== 'undefined' && module.exports) module.exports = L;
  else root.COSMOS_LOGIC = L;
})(typeof self !== 'undefined' ? self : globalThis);
