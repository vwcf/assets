#!/usr/bin/env python3
"""Generate monochrome SVG and PNG exports from logo.svg and logo-wide.svg."""

from __future__ import annotations

from pathlib import Path
import xml.etree.ElementTree as ET

import resvg_py

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "logo.svg"
SOURCE_WIDE = ROOT / "logo-wide.svg"
SIZE = 512
WIDE_W = 1024
WIDE_H = round(WIDE_W * 80 / 280)


def load_paths(path: Path) -> list[str]:
    root = ET.fromstring(path.read_text(encoding="utf-8"))
    ns = {"svg": "http://www.w3.org/2000/svg"}
    return [el.attrib["d"] for el in root.findall(".//svg:path", ns)]


def build_svg(paths: list[str], *, width: int, height: int, fill: str, bg: str | None = None) -> str:
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="VWCF">'
    ]
    if bg:
        lines.append(f'  <rect width="{width}" height="{height}" fill="{bg}"/>')
    lines.append(f'  <g fill="{fill}">')
    for d in paths:
        lines.append(f'    <path d="{d}"/>')
    lines.append("  </g>")
    lines.append("</svg>\n")
    return "\n".join(lines)


def main() -> None:
    paths = load_paths(SOURCE)

    black_svg = build_svg(paths, width=280, height=280, fill="#111111")
    white_svg = build_svg(paths, width=280, height=280, fill="#ffffff")
    (ROOT / "logo-black.svg").write_text(black_svg, encoding="utf-8", newline="\n")
    (ROOT / "logo-white.svg").write_text(white_svg, encoding="utf-8", newline="\n")

    # Transparent square PNGs
    (ROOT / "logo-black.png").write_bytes(resvg_py.svg_to_bytes(black_svg, width=SIZE, height=SIZE))
    (ROOT / "logo-white.png").write_bytes(resvg_py.svg_to_bytes(white_svg, width=SIZE, height=SIZE))

    # Solid-background PNGs for GitHub Org / App avatars
    light_bg_svg = build_svg(paths, width=280, height=280, fill="#111111", bg="#ffffff")
    dark_bg_svg = build_svg(paths, width=280, height=280, fill="#ffffff", bg="#111111")
    (ROOT / "avatar-light.png").write_bytes(resvg_py.svg_to_bytes(light_bg_svg, width=SIZE, height=SIZE))
    (ROOT / "avatar-dark.png").write_bytes(resvg_py.svg_to_bytes(dark_bg_svg, width=SIZE, height=SIZE))

    # Horizontal wordmark exports
    wide_paths = load_paths(SOURCE_WIDE)
    wide_black_svg = build_svg(wide_paths, width=280, height=80, fill="#111111")
    wide_white_svg = build_svg(wide_paths, width=280, height=80, fill="#ffffff")
    (ROOT / "logo-wide-black.svg").write_text(wide_black_svg, encoding="utf-8", newline="\n")
    (ROOT / "logo-wide-white.svg").write_text(wide_white_svg, encoding="utf-8", newline="\n")
    (ROOT / "logo-wide-black.png").write_bytes(resvg_py.svg_to_bytes(wide_black_svg, width=WIDE_W, height=WIDE_H))
    (ROOT / "logo-wide-white.png").write_bytes(resvg_py.svg_to_bytes(wide_white_svg, width=WIDE_W, height=WIDE_H))

    print("Generated SVG and PNG exports in", ROOT)


if __name__ == "__main__":
    main()
