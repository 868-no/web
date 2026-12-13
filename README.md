# 868.no

The site at <https://868.no/>, Meshtastic Users Norway. The landing page says
what Meshtastic is and why, gives three steps to get started (equipment, the
configurator and the map) and points to the community's Discord and Facebook
group. Two more pages go into detail: equipment and where to buy it, and
links to documentation, tools and communities.

Plain static files with no build step; open `index.html` in a browser.

- `index.html`: the landing page.
- `utstyr/index.html`: popular radios, ESP32 or nRF52, manufacturers and
  resellers. The stores' logos are in `logos/`.
- `ressurser/index.html`: links to documentation, tools and communities.
- `sammenligning/index.html`: Meshtastic and MeshCore compared. Not in the top
  bar; the landing page's join panel links to it.
- The top bar and the footer are copied by hand into each page: change one,
  change all four.
- `styles.css`: the look of the [map](https://github.com/868-no/map) and the
  [configurator](https://github.com/868-no/configurator): same colour tokens
  (dark and light), type and island panels.
- `theme.js`: the theme switch (Auto, Lys, Mørk). The choice is kept in
  `localStorage` in the visitor's browser; the page sets no cookies.
- `backdrop.js`: the animated mesh behind the top of each page, the configurator's
  `Backdrop.tsx` without React.
- `favicon.svg`, `favicon.ico`, `icons/`, `social-preview-1200x630.png`: the
  mark and its raster versions. `python3 tools/make-images.py` regenerates the
  raster ones (needs `rsvg-convert`).

## Deployment

GitHub Pages serves the `master` branch as it is, at the domain in `CNAME`.
A push is all it takes. `.nojekyll` tells Pages not to run the files through
Jekyll. DNS for `868.no` must point at `868-no.github.io`.

The Discord and Facebook icons are from Font Awesome Free (CC BY 4.0).
