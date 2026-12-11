# Exploded map layers

Turn a map into an exploded axonometric diagram: the map is split into layers (buildings, streets, main roads, water, land use) and the sheets are stacked and pulled apart, like an architecture site analysis.

**Try it:** https://sisyphus22.github.io/exploded-map-layers/

## What it does

- **Map files:** open an `.osm` export from [openstreetmap.org/export](https://www.openstreetmap.org/export) (or GeoJSON) of anywhere in the world.
- **Images:** open a flat-coloured map or plan and each colour becomes its own sheet.
- **Edit:** rotate, tilt and space the sheets; square or circle sheets; recolour, rename, reorder, merge, hide or delete sheets; draw your own labelled lines on any sheet; undo.
- **Download:** the whole diagram (SVG or PNG), each layer separately (zip), or laser-cut files (SVG + DXF, red = cut, blue = score, alignment holes) sized for xTool F1, M1, S1, P2 or a custom bed.

Everything runs in the browser. Nothing is uploaded anywhere.

## Changing it

The app is one file, `index.html`, built from the files in `source/`:

- `page.html` is the app itself (HTML, CSS and JavaScript).
- `sample.json` is the built-in Barcelona sample.
- `prep.py` turns an `.osm` file into a sample JSON: `python prep.py your-area.osm sample.json`.
- `build.py` puts them together into `../index.html`: `python build.py`.

## Credits

Sample map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the Open Database License. Font: Archivo (Google Fonts). Zip files made with JSZip.
