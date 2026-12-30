"""Convert the pixel-art SVGs in assets/ to game-sized PNGs.

Requires CairoSVG: python -m pip install cairosvg
Run with: python convert_assets.py
"""

from pathlib import Path

try:
    import cairosvg
except ImportError as error:
    raise SystemExit(
        "CairoSVG is required. Install it with: python -m pip install cairosvg"
    ) from error


ASSET_SIZES = {
    "ball": (36, 36),
    "paddle-left": (20, 100),
    "paddle-right": (20, 100),
    "wall-tile": (32, 20),
}


def main():
    assets_dir = Path(__file__).resolve().parent / "assets"
    for name, (width, height) in ASSET_SIZES.items():
        svg_path = assets_dir / f"{name}.svg"
        png_path = assets_dir / f"{name}.png"
        if not svg_path.is_file():
            raise FileNotFoundError(f"Missing source asset: {svg_path}")

        cairosvg.svg2png(
            url=str(svg_path),
            write_to=str(png_path),
            output_width=width,
            output_height=height,
        )
        print(f"Created {png_path.name} ({width}x{height})")


if __name__ == "__main__":
    main()
