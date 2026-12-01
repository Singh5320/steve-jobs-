# Steve Jobs scanline experiment

The supplied SVG contains the exact artwork as 270 variable-width scanline paths. Open it directly in a browser to see the 4:3 composition.

To export a 1680 × 1260 PNG, install CairoSVG and its Cairo runtime, then run:

```sh
python -m pip install CairoSVG
python render.py
```

The portfolio displays the SVG directly to retain the original path geometry and aspect ratio.
