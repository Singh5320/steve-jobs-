"""Export the supplied 1680 x 1260 scanline SVG to a PNG with CairoSVG."""

from pathlib import Path

import cairosvg

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    cairosvg.svg2png(
        url=str(HERE / "steve-jobs-scanline.svg"),
        write_to=str(HERE / "steve-jobs-scanline-preview.png"),
    )
