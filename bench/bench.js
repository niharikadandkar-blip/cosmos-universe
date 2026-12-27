// Measures the cost of the data and logic work the page does on load (Node only).
// Browser frame rate is NOT measured here. Run with: npm run bench
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const L = require('../src/logic.js');
const root = path.resolve(__dirname, '..');

function time(label, fn, reps = 5) {
  fn(); // warm-up
  const t = [];
  for (let i = 0; i < reps; i++) {
    const t0 = process.hrtime.bigint();
    fn();
    t.push(Number(process.hrtime.bigint() - t0) / 1e6);
  }
  t.sort((a, b) => a - b);
  return { label, medianMs: +t[Math.floor(t.length / 2)].toFixed(2), minMs: +t[0].toFixed(2) };
}

const raw = fs.readFileSync(path.join(root, 'data', 'exo.json'), 'utf8');
const systems = JSON.parse(raw);
const index = [];
systems.forEach((s) => index.push({ name: s.n }));

const results = [
  time('parse exo.json', () => JSON.parse(raw), 5),
  time('compute 3D positions for all systems', () => {
    const out = new Float32Array(systems.length * 3);
    systems.forEach((s, i) => {
      const ra = s.ra * Math.PI / 180, de = s.de * Math.PI / 180, R = L.sysRadius(s.d);
      out[i * 3] = R * Math.cos(de) * Math.cos(ra);
      out[i * 3 + 1] = R * Math.sin(de);
      out[i * 3 + 2] = -R * Math.cos(de) * Math.sin(ra);
    });
    return out;
  }),
  time('colour all systems', () => systems.map((s) => L.tempColor(s.st))),
  time('200 name searches over the full index', () => {
    for (let i = 0; i < 200; i++) L.findFirst(index, 'kepler-' + (i % 50));
  }),
];

const info = {
  node: process.version,
  platform: `${os.platform()} ${os.arch()}`,
  cpu: os.cpus()[0] && os.cpus()[0].model,
  cores: os.cpus().length,
  date: new Date().toISOString().slice(0, 10),
  systems: systems.length,
};
const lines = [
  '# Performance (Node only)',
  '',
  'These numbers measure the data and logic work done on page load, in Node.js.',
  'They do NOT measure browser rendering or frame rate. Measure that on your own device.',
  '',
  `Environment: Node ${info.node}, ${info.platform}, ${info.cpu} (${info.cores} logical CPUs), run on ${info.date}.`,
  '',
  '| Task | Median (ms) | Best (ms) |',
  '|---|---|---|',
  ...results.map((r) => `| ${r.label} | ${r.medianMs} | ${r.minMs} |`),
  '',
  'Dataset size on disk: ' + (fs.statSync(path.join(root, 'data', 'exo.json')).size / 1024).toFixed(0) + ' KB.',
];
fs.writeFileSync(path.join(root, 'PERFORMANCE.md'), lines.join('\n') + '\n');
console.log(lines.join('\n'));
