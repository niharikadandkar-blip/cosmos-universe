# Accessibility status

## Done
- **Reduced motion:** follows the operating-system "reduce motion" setting. Also a visible "Motion: full / reduced" button in the top bar.
  Reduced mode skips the cinematic intro and stops the slow rotation of belts and galaxies.
- **Keyboard:** every control is a native button, input, or select, so Tab and Enter work.
  W A S D and arrow keys fly, Q and E move up and down, Shift moves faster, Escape closes the info panel and skips the intro.
- **Search** is a labelled text input with a suggestion list (datalist).
- **Sound is off by default** and only starts after a click.
- **Text labels and panels** use plain HTML, so browser zoom and screen readers can read them.
- **Skip intro:** double-click the canvas, or press Escape.

## Known gaps (not yet done)
- The 3D objects themselves are **not reachable by keyboard**. Only the search, buttons and info panels are. Labels are clickable but not focusable.
- The canvas is **not navigable by screen readers**. Screen-reader users can use the search and info panels only.
- **Colour contrast** has not been measured against WCAG.
- **Photosensitivity:** the intro uses fades and a slow fly-in, and the nebula and black hole rotate. This has not been reviewed by a specialist.
- **Touch:** basic drag works, but the controls have not been tested on a phone.
