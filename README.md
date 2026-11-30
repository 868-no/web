# 868.no

The landing page of <https://868.no/>, Meshtastic Users Norway: what Meshtastic is,
three steps to get started (the wiki, the configurator and the map) and the
community's Discord and Facebook group.

Plain static files with no build step; open `index.html` in a browser.

- `index.html`: the page.
- `styles.css`: the look of the [map](https://github.com/868-no/map) and the
  [configurator](https://github.com/868-no/configurator): same colour tokens
  (dark and light), type and island panels.
- `theme.js`: the theme switch (Auto, Lys, Mørk). The choice is kept in
  `localStorage` in the visitor's browser; the page sets no cookies.
- `backdrop.js`: the animated mesh behind the page, the configurator's
  `Backdrop.tsx` without React.
- `favicon.svg`, `favicon.ico`, `icons/`, `social-preview-1200x630.png`: the
  mark and its raster versions. `python3 tools/make-images.py` regenerates the
  raster ones (needs `rsvg-convert`).

## Deployment

GitHub Pages serves the `master` branch as it is, at the domain in `CNAME`.
A push is all it takes. `.nojekyll` tells Pages not to run the files through
Jekyll. DNS for `868.no` must point at `868-no.github.io`.

The Discord and Facebook icons are from Font Awesome Free (CC BY 4.0).
