# Performance (Node only)

These numbers measure the data and logic work done on page load, in Node.js.
They do NOT measure browser rendering or frame rate. Measure that on your own device.

Environment: Node v22.24.0, linux x64, Intel(R) Xeon(R) Processor (1 logical CPUs), run on 2026-12-27.

| Task | Median (ms) | Best (ms) |
|---|---|---|
| parse exo.json | 7.67 | 6.2 |
| compute 3D positions for all systems | 0.32 | 0.3 |
| colour all systems | 0.27 | 0.2 |
| 200 name searches over the full index | 10.21 | 9.99 |

Dataset size on disk: 1308 KB.
