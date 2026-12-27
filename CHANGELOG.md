# Changelog

## 0.5.0 (release candidate)
- Complete website: About, Credits, and Privacy pages, linked from the main page. The single-file build leaves the links out.
- Dataset built from the NASA Exoplanet Archive table by a repeatable script (`scripts/build_data_nasa.py`). The rebuild matches the shipped data exactly.
- Site checker (`scripts/check_site.py`): confirms referenced files exist, no placeholders remain, and data counts match.
- CI workflow runs tests, build, site check, and the benchmark. Pages workflow deploys to GitHub Pages on the main branch.
- README rewritten for the current data, features, and limits.

## 0.4.1
- Reverted the galaxy-sequence sounds (0.4.0 behaviour without them).

## 0.3.1
- Added credited photographs: Moon, Orion Nebula, Carina (Webb vs Hubble and pillar), Andromeda M31 mosaic, and the Planck cosmic microwave background map. Each is in the browse list or an info panel.
- Left out: the copyrighted "Secrets of the Hunter" artwork and the Andromeda image of unknown source.

## 0.3.0
- Switched the exoplanet data to the NASA Exoplanet Archive Planetary Systems table (6,488 planets, 4,877 stars).
- Sky coordinates: 3,664 stars matched by name to the Open Exoplanet Catalogue. The other 1,213 are placed by a fixed rule and flagged in the page.
- Milky Way background is now an ESO equirectangular panorama instead of the artistic cube.
- Earth and Mars info panels show photographs with credits.
- Counts on the start screen and legend come from the data.

## 0.2.2
- Added a keyboard-reachable "Browse objects" list: every solar-system object, notable systems, and deep-sky objects.
- Added a note that the site is not an official NASA product.

## 0.2.1
- Replaced the drone with a generated ambient soundscape: a slowly shifting D-minor pad, filtered wind, a reverb room, and soft bell tones.
- A chime plays when you select an object (only when sound is on).

## 0.2.0
- Shared pure logic module (`src/logic.js`) used by the page and tests.
- Unit tests (12) for parsers, colour and radius functions, orbit display, and search.
- Data build script with provenance (`scripts/build_data.py`, `data/SOURCE.json`).
- Reduced-motion support (system setting plus a toggle) and keyboard controls.
- Fixed: empty-input parsing returned 0 instead of "no value".
- Fixed: search results now update the info panel for solar-system objects.
- Benchmark (`bench/bench.js`, results in `PERFORMANCE.md`).
- CI workflow (`.github/workflows/test.yml`).

## 0.1.0
- First 3D universe: solar system, exoplanet systems, galaxies, nebula, black hole.
