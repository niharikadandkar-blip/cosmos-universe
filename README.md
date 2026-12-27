# COSMOS: an interactive 3D universe

COSMOS lets you fly through the solar system, visit star systems from the **NASA Exoplanet Archive**, and explore galaxies, nebulae, and a black hole. Click any star to see its planets orbit. Create your own galaxy and name it.

**Live site:** `https://<your-username>.github.io/cosmos-universe/` (available once GitHub Pages is enabled; see *Deploy*).

> COSMOS is an independent project. It is **not an official NASA product**, and NASA does not endorse it.

## Features

- **Solar system in 3D:** the Sun, the eight planets, Pluto, Ceres, the Moon, and the asteroid and Kuiper belts. Real photographs of Earth, the Moon, Mars, and more appear in the info panels, with credits.
- **Exoplanet systems:** 4,877 host stars and 6,488 planets from the NASA Exoplanet Archive Planetary Systems table. Click a star to see its planets orbit, and read each planet's mass, size, orbit, and discovery year.
- **Browse, search, and tours:** a keyboard-reachable object list, a search box, and a highlights tour.
- **Create a galaxy:** a short cinematic sequence in which gas gathers, a galaxy forms, and a star system appears. Name your galaxy (names stay on screen and are not saved).
- **Sound:** an optional ambient soundscape, off until you turn it on.
- **Accessibility:** reduced-motion support, keyboard controls, and text descriptions of objects. See [ACCESSIBILITY.md](ACCESSIBILITY.md) for known gaps.

## Run it locally

```bash
npm test            # unit tests and dataset checks (Node 18+)
npm run build       # builds index.html and dist/cosmos-universe-standalone.html (Python 3)
npm run check       # checks the built site
npm run serve       # serves the site at http://localhost:8000
```

`dist/cosmos-universe-standalone.html` is one file with everything inside. It works offline and needs no server.

## Layout

| Path | What it is |
|---|---|
| `src/template.html` | The page (HTML, CSS, and JavaScript). Edit this, then run `npm run build`. |
| `src/logic.js` | Pure functions shared by the page and the tests. |
| `data/raw/planetary_systems_nasa.json` | The NASA Exoplanet Archive table as downloaded. |
| `data/oec_coords.json` | Sky coordinates matched by name from the Open Exoplanet Catalogue (MIT). |
| `data/exo.json` | The dataset the page uses, built by `scripts/build_data_nasa.py`. |
| `data/SOURCE.json` | Provenance: checksums, counts, and units. |
| `index.html`, `about.html`, `credits.html`, `privacy.html` | The built pages. |
| `vendor/three.min.js` | three.js r128 (MIT). |
| `assets/` | Textures and photographs (credits on the Credits page and in ATTRIBUTIONS.md). |
| `scripts/` | Build, data, and site-check scripts. |
| `tests/` | Unit tests and dataset checks. |
| `bench/` | A timing benchmark for the data and logic work (Node only). |

## Data and how it was built

- **Planets and host stars:** the NASA Exoplanet Archive Planetary Systems table (default parameter set). Its checksum is in `data/SOURCE.json`.
- **Units:** masses and radii are converted to Jupiter units. Distances are in parsecs.
- **Sky positions:** 3,664 stars have positions matched by name from the Open Exoplanet Catalogue. The other **1,213 stars are placed by a fixed rule and marked `pos: "placed"`**. The page says so when you select one. Do not read those positions as measurements.
- **Rebuild:** `npm run data` rebuilds `data/exo.json` and `data/SOURCE.json` from the two input files. It reproduces the shipped data byte for byte.
- **Refresh from NASA:** download the table again from the NASA Exoplanet Archive, save it as `data/raw/planetary_systems_nasa.json`, update the checksum in the script's source record, and run `npm run data`.

## Deploy (GitHub Pages)

1. Push this repository to GitHub, on the `main` branch.
2. In the repository settings, open **Pages** and set the source to **GitHub Actions**.
3. The `Deploy to GitHub Pages` workflow builds and checks the site, then publishes it.

## Honest limits

- **Not every object NASA has discovered is included.** Only exoplanet systems, a set of solar-system objects, and a few deep-sky objects are shown.
- **Scale is compressed.** Star distances are real but not to scale, and planet sizes and orbits are exaggerated so they can be seen.
- **Galaxies, nebulae, dust, and the black hole are artistic models.** They are labelled as models. Surface maps of planets are artistic.
- **Performance is measured in Node only.** Browser frame rates have not been recorded yet. See [PERFORMANCE.md](PERFORMANCE.md).
- **The 3D rendering and the sound have not been checked on real devices** by the maintainer. The automated tests run the page with graphics and audio stubbed out.
- **Mobile layouts are not optimized.**

## Credits and licence

- Code: MIT. See [LICENSE](LICENSE).
- Data and photographs have their own licences and credits. See [ATTRIBUTIONS.md](ATTRIBUTIONS.md) and the Credits page.
- Privacy: COSMOS collects no personal data. See the Privacy page.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports and data corrections are welcome.
