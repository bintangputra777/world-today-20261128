#!/usr/bin/env python3
"""Render the 28 November 2026 front page of THE WORLD TODAY.

Draws a single 1024x1024 newspaper-style image with Pillow: a serif
masthead, a dateline, five numbered stories (tag, one-line headline,
two-line summary each), and a footer credit line. Output goes to
assets/entry.png next to this script's repository root.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- canvas
SIDE = 1024
MARGIN = 56
PAPER = (247, 243, 234)      # warm newsprint
INK = (18, 18, 18)           # near-black body text
RULE = (18, 18, 18)
ACCENT = (164, 31, 31)       # deep newspaper red
MUTED = (96, 90, 82)         # grey-brown for the footer

FONT_DIR = Path("/usr/share/fonts/truetype")
SERIF = FONT_DIR / "dejavu" / "DejaVuSerif.ttf"
SERIF_BOLD = FONT_DIR / "dejavu" / "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR / "dejavu" / "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR / "dejavu" / "DejaVuSans-Bold.ttf"

DATE_LINE = "SATURDAY · 28 NOVEMBER 2026"
FOOTER_LINE = "Summarised from major news outlets · 28 November 2026"

# (tag, headline, summary) — the five stories of the day, in order.
ITEMS = [
    (
        "KUNAR",
        "School blast kills 10 children in Kunar",
        "An explosion beside a school in Asadabad, Kunar province, kills 10 students and wounds about 110, most of them children.",
    ),
    (
        "MYANMAR",
        "Myanmar airstrikes kill dozens of civilians",
        "Military airstrikes kill dozens over several days, about 20 of them when a wedding venue is hit in Shan State, witnesses say.",
    ),
    (
        "RIYADH",
        "Houthis fire third missile type at Riyadh",
        "Saudi defences intercept a Houthi cruise missile aimed at Riyadh; the Houthis claim hits on an airport, a refinery and power stations.",
    ),
    (
        "DRONE WAR",
        "Russia claims record 1,246 drones downed",
        "Russia says it shot down 1,246 Ukrainian drones overnight; Kyiv proposes a Black Sea ceasefire so food exports can flow.",
    ),
    (
        "SPAIN",
        "Spain heads to snap election on Sunday",
        "Final polls put the conservative People's Party ahead of PM Pedro Sánchez's Socialists, with far-right Vox third.",
    ),
]


def load(size: int, path: Path) -> ImageFont.FreeTypeFont:
    """Load a TrueType font at the requested point size."""
    return ImageFont.truetype(str(path), size)


def fit_one_line(draw: ImageDraw.ImageDraw, text: str, path: Path,
                 start: int, limit: int, max_width: int) -> ImageFont.FreeTypeFont:
    """Largest font (from `start` down to `limit`) keeping `text` on one line."""
    size = start
    while size > limit:
        font = load(size, path)
        if draw.textlength(text, font=font) <= max_width:
            return font
        size -= 1
    return load(limit, path)


def wrap_two_lines(draw: ImageDraw.ImageDraw, text: str,
                   font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    """Greedy word wrap, capped at two lines (drops any overflow words)."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
            if len(lines) == 2:
                break
    if len(lines) < 2 and current:
        lines.append(current)
    return lines


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    out_path = root / "assets" / "entry.png"

    canvas = Image.new("RGB", (SIDE, SIDE), PAPER)
    draw = ImageDraw.Draw(canvas)

    # ---------------------------------------------------------- masthead
    title_font = load(84, SERIF_BOLD)
    title = "THE WORLD TODAY"
    title_w = draw.textlength(title, font=title_font)
    draw.text(((SIDE - title_w) / 2, 34), title, font=title_font, fill=INK)

    # Double rule under the masthead, then the dateline.
    draw.line([(MARGIN, 148), (SIDE - MARGIN, 148)], fill=RULE, width=4)
    draw.line([(MARGIN, 156), (SIDE - MARGIN, 156)], fill=RULE, width=1)
    date_font = load(25, SANS_BOLD)
    date_w = draw.textlength(DATE_LINE, font=date_font)
    draw.text(((SIDE - date_w) / 2, 168), DATE_LINE, font=date_font, fill=ACCENT)

    # ------------------------------------------------------------ stories
    text_x = MARGIN + 62                       # after the number column
    text_w = SIDE - MARGIN - text_x
    top = 224                                  # first story starts here
    row_h = 134
    row_gap = 6

    number_font = load(46, SERIF_BOLD)
    tag_font = load(20, SANS_BOLD)
    body_font = load(23, SANS)

    for index, (tag, headline, summary) in enumerate(ITEMS):
        y = top + index * (row_h + row_gap)

        # Big red index number in the left column.
        draw.text((MARGIN, y + 2), str(index + 1), font=number_font, fill=ACCENT)
        # Thin divider above every story after the first.
        if index:
            draw.line([(MARGIN, y - 8), (SIDE - MARGIN, y - 8)],
                      fill=(196, 188, 172), width=1)

        # Tag line, then the headline (shrunk if needed to stay one line).
        draw.text((text_x, y), tag, font=tag_font, fill=ACCENT)
        head_font = fit_one_line(draw, headline, SERIF_BOLD, 31, 24, text_w)
        draw.text((text_x, y + 28), headline, font=head_font, fill=INK)

        # Summary, wrapped to at most two lines.
        lines = wrap_two_lines(draw, summary, body_font, text_w)
        line_y = y + 66
        for line in lines:
            draw.text((text_x, line_y), line, font=body_font, fill=INK)
            line_y += 30

    # -------------------------------------------------------------- footer
    foot_y = top + 5 * row_h + 4 * row_gap + 6
    draw.line([(MARGIN, foot_y), (SIDE - MARGIN, foot_y)], fill=RULE, width=2)
    footer_font = load(20, SANS)
    foot_w = draw.textlength(FOOTER_LINE, font=footer_font)
    draw.text(((SIDE - foot_w) / 2, foot_y + 12), FOOTER_LINE,
              font=footer_font, fill=MUTED)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG", optimize=True)
    size = os.path.getsize(out_path)
    print(f"wrote {out_path} ({canvas.size[0]}x{canvas.size[1]}, {size} bytes)")
    if size > 1024 * 1024:
        print("warning: output exceeds 1 MiB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
