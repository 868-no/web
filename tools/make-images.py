#!/usr/bin/env python3
"""Regenerates the raster images from favicon.svg: icons/, favicon.ico and the
social preview. Needs rsvg-convert (librsvg) and a sans-serif font.

    python3 tools/make-images.py
"""
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BG, LINE, TEXT, MUTED, ACCENT = '#0e1116', '#2a323c', '#e6edf3', '#8b949e', '#4cc9f0'
FONT = "system-ui, 'Noto Sans', 'Segoe UI', Roboto, sans-serif"

# The mark of favicon.svg, without its rounded tile.
MARK = (
    f'<g stroke="{ACCENT}" stroke-width="2" fill="none"><path d="M8 22 L16 9 L24 20 Z"/></g>'
    f'<g fill="{TEXT}"><circle cx="8" cy="22" r="3"/><circle cx="16" cy="9" r="3"/><circle cx="24" cy="20" r="3"/></g>'
)


def render(svg: str, out: Path, width: int, height: int) -> None:
    subprocess.run(['rsvg-convert', '-w', str(width), '-h', str(height), '-o', str(out)], input=svg.encode(), check=True)


def square(scale: float) -> str:
    """The mark on a full square of the background colour, `scale` of its usual size."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="{BG}"/>'
        f'<g transform="translate(16 16) scale({scale}) translate(-16 -16)">{MARK}</g></svg>'
    )


def mesh(width: int, height: int) -> str:
    """The page's background mesh (backdrop.js), still."""
    tile = 240
    nodes = [(30, 40, 3.5), (120, 25, 2.5), (200, 70, 3.5), (70, 120, 2.5), (160, 140, 4.5), (40, 200, 3.5), (130, 210, 2.5), (215, 190, 3.5)]
    links = [(0, 1, 0, 0), (1, 2, 0, 0), (2, 4, 0, 0), (4, 3, 0, 0), (3, 0, 0, 0), (1, 4, 0, 0), (3, 5, 0, 0), (5, 6, 0, 0),
             (6, 4, 0, 0), (4, 7, 0, 0), (7, 6, 0, 0), (2, 0, 1, 0), (7, 5, 1, 0), (6, 1, 0, 1), (5, 0, 0, 1)]
    lines, dots = [], []
    for ty in range(-1, height // tile + 1):
        for tx in range(-1, width // tile + 1):
            for a, b, ox, oy in links:
                lines.append(f'M{tx * tile + nodes[a][0]} {ty * tile + nodes[a][1]}L{(tx + ox) * tile + nodes[b][0]} {(ty + oy) * tile + nodes[b][1]}')
            dots += [f'<circle cx="{tx * tile + x}" cy="{ty * tile + y}" r="{r}"/>' for x, y, r in nodes]
    return f'<path d="{"".join(lines)}" stroke="{LINE}" stroke-opacity="0.55" fill="none"/><g fill="{LINE}">{"".join(dots)}</g>'


def preview() -> str:
    w, h = 1200, 630
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="{FONT}" text-anchor="middle">
<defs><radialGradient id="patch"><stop offset="0.45" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="light"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0.5"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
<mask id="m"><rect width="{w}" height="{h}" fill="#000"/><g filter="url(#white)">{mesh(w, h)}</g></mask>
<filter id="white"><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0"/></filter></defs>
<rect width="{w}" height="{h}" fill="{BG}"/>
<g opacity="0.75">{mesh(w, h)}
<g mask="url(#m)"><circle cx="190" cy="110" r="420" fill="url(#light)"/><circle cx="1040" cy="540" r="330" fill="url(#light)"/></g></g>
<ellipse cx="600" cy="315" rx="560" ry="300" fill="url(#patch)"/>
<text x="600" y="310" font-size="92" font-weight="700" letter-spacing="-2" fill="{TEXT}">Meshtastic Users Norway</text>
<text x="600" y="400" font-size="34" font-weight="600" xml:space="preserve"><tspan fill="{TEXT}">Tekstmeldinger over radio. </tspan><tspan fill="{ACCENT}">Uten mobilnett. Uten internett.</tspan></text>
</svg>'''


def ico(png: Path, out: Path, size: int) -> None:
    """An .ico holding one PNG image."""
    data = png.read_bytes()
    out.write_bytes(struct.pack('<HHH', 0, 1, 1) + struct.pack('<BBBBHHII', size, size, 0, 0, 1, 32, len(data), 22) + data)


favicon = (ROOT / 'favicon.svg').read_text()
icons = ROOT / 'icons'
icons.mkdir(exist_ok=True)
render(favicon, icons / 'icon-192.png', 192, 192)
render(favicon, icons / 'icon-512.png', 512, 512)
render(square(0.75), icons / 'maskable-512.png', 512, 512)  # inside the safe zone
render(square(0.9), icons / 'apple-touch-icon.png', 180, 180)  # iOS rounds the corners itself
tmp = icons / '.favicon-32.png'
render(favicon, tmp, 32, 32)
ico(tmp, ROOT / 'favicon.ico', 32)
tmp.unlink()
render(preview(), ROOT / 'social-preview-1200x630.png', 1200, 630)
