#!/usr/bin/env python3
"""Generate docs/social-preview.svg (and .png if rsvg-convert is available).

GitHub's social preview (Settings > General > Social preview) is the card shown when the repo
link is pasted into Discord, Reddit, etc. It must be uploaded by hand as a PNG, 1280x640.

    python3 tools/make_social.py
"""

import shutil
import subprocess
from pathlib import Path

import make_banner as mb

W, H = 1280, 640


def main():
    cells, cols = mb.pixels("TinkSmith")
    px, logo_px = 17, 14
    text_w, logo_w, gap = cols * px, len(mb.LOGO[0]) * logo_px, 44
    ox = (W - (logo_w + gap + text_w)) // 2
    tx, ty = ox + logo_w + gap, 150
    ly = ty + 7 * px - len(mb.LOGO) * logo_px
    word = mb.rects(cells, tx, ty, px, mb.INK)
    red = mb.rects(cells, tx - 5, ty, px, "#ff2e4d", ' opacity="0.85"')
    cyan = mb.rects(cells, tx + 5, ty + 1, px, "#2ee6ff", ' opacity="0.85"')
    logo = "".join(
        f'<rect x="{ox + x * logo_px}" y="{ly + y * logo_px}" width="{logo_px}" height="{logo_px}" '
        f'fill="{mb.LOGO_COLORS[c]}"/>'
        for y, row in enumerate(mb.LOGO) for x, c in enumerate(row) if c != ".")
    mono = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"
    lines = [
        (360, 30, "#e6e6ea", "Edit RetroTINK 6X CE &amp; 4K profiles and remote buttons"),
        (400, 30, "#e6e6ea", "straight from the SD card. No serial cable, no extra hardware."),
        (462, 24, "#b9b9c2", "guided wizard · profile packs · fresh cards · firmware"),
    ]
    text = "".join(f'<text x="{W // 2}" y="{y}" text-anchor="middle" fill="{c}" font-family="{mono}" '
                   f'font-size="{s}">{t}</text>' for y, s, c, t in lines)
    cmd = "curl -fsSL mjevange.github.io/tinksmith/run.sh | bash"
    box_w = len(cmd) * 13.2 + 48
    command = (f'<rect x="{(W - box_w) / 2}" y="512" width="{box_w}" height="56" rx="10" fill="#15151a" '
               f'stroke="#3a3a44"/><text x="{W // 2}" y="548" text-anchor="middle" fill="#87d787" '
               f'font-family="{mono}" font-size="22">{cmd}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity="0.22"/></pattern>
<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity="0.5"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="{mb.BG}"/>
{logo}<g>{red}{cyan}{word}</g>{text}{command}
<rect width="{W}" height="{H}" fill="url(#scan)"/><rect width="{W}" height="{H}" fill="url(#vig)"/>
</svg>
'''
    out = Path(__file__).resolve().parent.parent / "docs" / "social-preview.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"wrote {out}")
    if shutil.which("rsvg-convert"):
        png = out.with_suffix(".png")
        subprocess.run(["rsvg-convert", str(out), "-o", str(png)], check=True)
        print(f"wrote {png}")


if __name__ == "__main__":
    main()
