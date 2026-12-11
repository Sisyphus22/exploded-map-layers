# Exploded map layers

Turn a map into an exploded axonometric diagram: the map is split into layers (buildings, streets, main roads, water, land use) and the sheets are stacked and pulled apart, like an architecture site analysis.

**Try it:** https://sisyphus22.github.io/exploded-map-layers/

## How to use it

1. **Pick a map.** Press **Sample: Barcelona** to try it, **Open map file** for your own place, or **Open image** for a coloured map picture.
2. **Choose your sheets.** In the list on the right, untick sheets you don't want, click a colour square to change a colour, use the arrows to move a sheet up or down, and ↧ to merge it into the one below. Click a name to rename it.
3. **Set the view.** Rotate turns the stack, Tilt makes it flatter or steeper, Spacing pulls the sheets apart. Pick square or circle sheets, and switch frames, guide lines and names on or off.
4. **Add your own lines.** Click a sheet in the list, type a label if you want one, press **Draw line**, then click points on that sheet. Double-click to finish, Esc to cancel. Undo (or Ctrl+Z) takes back any step.
5. **Download.** **Whole diagram** gives one SVG or PNG. **Each layer separately** gives a zip with every sheet as its own file, ready for Illustrator or Photoshop. **Laser files** gives one SVG and DXF per sheet for your laser bed.
6. **Cut and stack (optional).** In xTool Creative Space set red lines to Cut and blue to Score. File 01 is the bottom sheet. Put spacers between the sheets and a dowel through the alignment holes so they line up.

### Getting a map of your own place

1. Go to [openstreetmap.org/export](https://www.openstreetmap.org/export) and find the place.
2. Click **Manually select a different area** and drag a box around it, roughly a neighbourhood.
3. Click **Export**, then open the saved `.osm` file with **Open map file**.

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
