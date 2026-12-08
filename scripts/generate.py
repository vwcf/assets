#!/usr/bin/env python3
"""Generate monochrome SVG and PNG exports from logo.svg."""

from __future__ import annotations

from pathlib import Path
import xml.etree.ElementTree as ET

import resvg_py

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "logo.svg"
SIZE = 512


def load_paths() -> list[str]:
    root = ET.fromstring(SOURCE.read_text(encoding="utf-8"))
    ns = {"svg": "http://www.w3.org/2000/svg"}
    return [el.attrib["d"] for el in root.findall(".//svg:path", ns)]


def build_svg(paths: list[str], *, fill: str, bg: str | None = None) -> str:
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 280" width="280" height="280" role="img" aria-label="VWCF">']
    if bg:
        lines.append(f'  <rect width="280" height="280" fill="{bg}"/>')
    lines.append(f'  <g fill="{fill}">')
    for d in paths:
        lines.append(f'    <path d="{d}"/>')
    lines.append("  </g>")
    lines.append("</svg>\n")
    return "\n".join(lines)


def main() -> None:
    paths = load_paths()

    black_svg = build_svg(paths, fill="#111111")
    white_svg = build_svg(paths, fill="#ffffff")
    (ROOT / "logo-black.svg").write_text(black_svg, encoding="utf-8")
    (ROOT / "logo-white.svg").write_text(white_svg, encoding="utf-8")

    # Transparent PNGs
    (ROOT / "logo-black.png").write_bytes(resvg_py.svg_to_bytes(black_svg, width=SIZE, height=SIZE))
    (ROOT / "logo-white.png").write_bytes(resvg_py.svg_to_bytes(white_svg, width=SIZE, height=SIZE))

    # Solid-background PNGs for GitHub Org / App avatars
    light_bg_svg = build_svg(paths, fill="#111111", bg="#ffffff")
    dark_bg_svg = build_svg(paths, fill="#ffffff", bg="#111111")
    (ROOT / "avatar-light.png").write_bytes(resvg_py.svg_to_bytes(light_bg_svg, width=SIZE, height=SIZE))
    (ROOT / "avatar-dark.png").write_bytes(resvg_py.svg_to_bytes(dark_bg_svg, width=SIZE, height=SIZE))

    print("Generated SVG and PNG exports in", ROOT)


if __name__ == "__main__":
    main()
