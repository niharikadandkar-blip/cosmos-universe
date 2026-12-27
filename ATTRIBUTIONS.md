# Attributions and data sources

## Exoplanet data
- **Primary:** `data/raw/planetary_systems_nasa.json`, the NASA Exoplanet Archive Planetary Systems table (default parameter set), 6,488 rows. Checksum in `data/SOURCE.json`.
- **Sky coordinates only:** `data/oec_coords.json`, taken from the Open Exoplanet Catalogue (MIT), for stars whose names match the NASA table. 3,664 of 4,877 stars matched. The rest are placed by a fixed rule and flagged `pos: "placed"`.
- Provenance (input SHA-256, byte size, parse date, counts) is in `data/SOURCE.json`.
- Re-run `python3 scripts/build_data.py path/to/systems.xml.gz` to refresh. The mirror may lag NASA.

## Images
Credits below were supplied by the project owner from each download page. Confirm them before release.
- Moon (`panel_moon.jpg`): NASA / GSFC / Arizona State University.
- Orion Nebula (`panel_orion.jpg`): ESO / H. Drass et al., CC BY 4.0.
- Carina Cosmic Cliffs, Webb vs Hubble (`panel_cliffs.jpg`): NASA, ESA, CSA, and STScI.
- Carina pillar (`panel_pillar.jpg`): NASA, ESA, N. Smith (UC Berkeley), and The Hubble Heritage Team (STScI/AURA).
- Andromeda M31 mosaic (`panel_m31.jpg`): NASA, ESA, J. Dalcanton, B.F. Williams, L.C. Johnson, the PHAT team, R. Gendler; ground-based background DSS and © 2008 R. Gendler.
- Planck CMB map (`panel_cmb.jpg`): ESA and the Planck Collaboration, CC BY-SA 3.0 IGO or ESA Standard Licence. The share-alike term applies to adapted versions.
- Mars (`panel_mars.jpg`): NASA / JPL-Caltech.
- Not used: "Secrets of the Hunter" (Andrew J. McCarthy). This is copyrighted artwork and needs permission before any public use. Andromeda image of unknown source (`images (2).jpg`) is pending source confirmation.

- Milky Way panorama (`assets/sky_equi.jpg`): ESO image eso0932a, licensed CC BY 4.0. Confirm the photographer's credit on eso.org before release.
- Earth photo (`assets/panel_earth.jpg`): NASA, Apollo 17 "Blue Marble" (public domain).
- Mars photo (`assets/panel_mars.jpg`): from a file named for nasa.gov. Confirm the exact image page and credit.
- Planck CMB map (`assets/panel_cmb.jpg`): from a file named for the Planck collaboration. Confirm the credit. Not yet shown in the page.

## Images and textures
- Planet and Moon surface maps, and the Milky Way sky (`assets/tex_*.jpg`, `assets/sky_*.jpg`): artistic maps from the **Planet Pixel Emporium** textures as distributed in the three.js examples. They are artistic representations, not photographs. Check the upstream license before publishing commercially.
- The Sun photograph (`assets/img_sun.jpg`): NASA/SDO.
- Pillars of Creation (`assets/img_pillars.jpg`): NASA, ESA, Hubble.
- Spiral galaxy (`assets/img_galaxy.jpg`): NASA, ESA, Hubble.
- Saturn (`assets/img_saturn.jpg`): NASA/JPL-Caltech/Space Science Institute (Cassini).
- Black hole in M87 (`assets/img_blackhole.jpg`): Event Horizon Telescope Collaboration.

## Code libraries
- three.js r128 (`vendor/three.min.js`), MIT license, © three.js authors.

## Not sourced from NASA directly
- This project does not pull live from NASA servers. See README, "Known limits".
