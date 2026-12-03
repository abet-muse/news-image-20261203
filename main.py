#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - a one-page newspaper front page for 3 Dec 2026.

Deterministic by construction: every word of news copy is a constant in
this file, the program never reads the clock, never uses randomness and
never touches the network.  Run it twice and the PNG is byte-identical.

Output: $MAKEFUN_OUTPUT_DIR/entry.png  (1024 x 1024)
"""

import os

from PIL import Image, ImageDraw, ImageFont

# --------------------------------------------------------------------------
# News copy - the world on Thursday, 3 December 2026.
# Every item was reported on 3 Dec 2026; sources are listed in the footer.
# --------------------------------------------------------------------------

DATE_LINE = "Thursday, 3 December 2026"
MASTHEAD = "THE WORLD IN ONE DAY"
TAGLINE = "The day's essential world news, on a single page"

MAIN = {
    "kicker": "RUSSIA-UKRAINE WAR",
    "headline": "Russian Barrage Kills 25 Across Ukraine, "
                "Damages German Embassy in Kyiv",
    "summary": (
        "Russian drones and missiles killed at least 25 people across "
        "Ukraine and damaged the German embassy in Kyiv. This morning a "
        "strike tore through a shopping centre in the capital's Obolon "
        "district, killing at least four. Germany summoned Moscow's "
        "ambassador."
    ),
    "source": "REPORTING: BBC NEWS / REUTERS",
}

STORIES = [
    {
        "label": "IRAN WAR - ENERGY",
        "headline": "Tanker Explodes on Sea Mine in Strait of Hormuz",
        "summary": (
            "Iran's Revolutionary Guard said a tanker exploded and "
            "caught fire after striking a sea mine while leaving the "
            "strait by a southern route Tehran calls unauthorised."
        ),
    },
    {
        "label": "U.S. POLITICS",
        "headline": "Senate Unanimously Passes Epstein Files Bill",
        "summary": (
            "The Senate unanimously passed the Epstein Files "
            "Transparency Act II, a day after the House approved it "
            "419-4. The bill now goes to President Trump."
        ),
    },
    {
        "label": "DISASTER - NEPAL",
        "headline": "Nepal Flood Toll Nearly Doubles to 5,366",
        "summary": (
            "Nepal's disaster authority confirmed nearly 4,000 people "
            "listed missing after August's floods are now dead, lifting "
            "the toll to 5,366."
        ),
    },
    {
        "label": "CLIMATE",
        "headline": "El Niño Is the Strongest on Record, U.N. Says",
        "summary": (
            "The World Meteorological Organization confirmed this year's "
            "El Niño is the strongest since records began in the 1950s. "
            "It should last until at least March 2027."
        ),
    },
]

# Compact briefs row: headline plus a two-line summary each.
BRIEFS = [
    {
        "label": "TECHNOLOGY",
        "headline": "Nvidia Chips Trained Satellite AI Aimed at U.S. Bases",
        "summary": (
            "Documents show Nvidia chips trained a Chinese satellite's "
            "AI to spot U.S. targets; Huang faces senators today."
        ),
    },
    {
        "label": "MIDDLE EAST - ISRAEL",
        "headline": "Eisenkot's Path to Unseat Netanyahu Reopens",
        "summary": (
            "PM-elect Eisenkot's government bid revived as six "
            "Bennett-faction lawmakers break ranks to talk with him."
        ),
    },
]

MARKETS = (
    "Bitcoin -10%  |  Salesforce -10%  |  Snowflake +8.5%  |  Oil lower  "
    "|  Quantum shares jump"
)

FOOTER = ("Sources: Reuters - BBC News - AP - CNBC - WMO - Newsquawk   |   "
          "Compiled 3 December 2026 - all items reported this day")

# --------------------------------------------------------------------------
# Style
# --------------------------------------------------------------------------

W = H = 1024
MARGIN = 56
CW = W - 2 * MARGIN  # content width

PAPER = (247, 243, 234)
INK = (20, 24, 29)
FAINT = (92, 96, 100)
ACCENT = (143, 29, 34)      # deep newspaper red
NAVY = (18, 32, 54)
RULE = (20, 24, 29)
HAIR = (178, 170, 156)

SERIF_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
]
SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
SERIF_ITALIC = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
]
SANS_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
SANS = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def font(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def text_w(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, s, fnt, max_w):
    """Greedy word wrap; returns list of lines that each fit max_w."""
    lines, cur = [], ""
    for word in s.split():
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, s, paths, size, max_w, max_lines, min_size=12):
    """Shrink font until the wrapped text fits max_lines. Returns (font, lines)."""
    while size > min_size:
        fnt = font(paths, size)
        lines = wrap(draw, s, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 2
    fnt = font(paths, min_size)
    return fnt, wrap(draw, s, fnt, max_w)


def draw_tracked(draw, xy, s, fnt, fill, tracking=3):
    """Draw letter-spaced text (for kickers/labels). Returns total width."""
    x, y = xy
    for ch in s:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += text_w(draw, ch, fnt) + tracking
    return x - tracking - xy[0]


def tracked_w(draw, s, fnt, tracking=3):
    return sum(text_w(draw, ch, fnt) for ch in s) + tracking * (len(s) - 1)


# --------------------------------------------------------------------------
# Page construction
# --------------------------------------------------------------------------

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- top info line -----------------------------------------------------
    y = 26
    f_info = font(SANS_BOLD, 15)
    d.text((MARGIN, y), "INTERNATIONAL EDITION", font=f_info, fill=FAINT)
    right = DATE_LINE.upper()
    d.text((W - MARGIN - text_w(d, right, f_info), y), right,
           font=f_info, fill=FAINT)
    y += 26
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=3)

    # --- masthead ----------------------------------------------------------
    y += 10
    f_mast, mast_lines = fit(d, MASTHEAD, SERIF_BOLD, 84, CW, 1, min_size=40)
    line = mast_lines[0]
    d.text(((W - text_w(d, line, f_mast)) / 2, y), line, font=f_mast, fill=INK)
    y += 94
    f_tag = font(SERIF_ITALIC, 22)
    tag = TAGLINE + "  -  " + DATE_LINE
    d.text(((W - text_w(d, tag, f_tag)) / 2, y), tag, font=f_tag, fill=FAINT)
    y += 34
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=5)
    d.line([(MARGIN, y + 8), (W - MARGIN, y + 8)], fill=RULE, width=1)

    # --- main story --------------------------------------------------------
    y += 24
    f_kick = font(SANS_BOLD, 21)
    draw_tracked(d, (MARGIN, y), MAIN["kicker"], f_kick, ACCENT, tracking=4)
    y += 32
    f_head, head_lines = fit(d, MAIN["headline"], SERIF_BOLD, 49, CW, 2,
                             min_size=30)
    for ln in head_lines:
        d.text((MARGIN, y), ln, font=f_head, fill=INK)
        y += 55
    y += 2
    f_sum = font(SERIF, 20)
    for ln in wrap(d, MAIN["summary"], f_sum, CW):
        d.text((MARGIN, y), ln, font=f_sum, fill=INK)
        y += 27
    y += 5
    f_src = font(SANS_BOLD, 13)
    draw_tracked(d, (MARGIN, y), MAIN["source"], f_src, FAINT, tracking=2)
    y += 28
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=3)

    # --- story grid: 2 columns x 2 rows ------------------------------------
    y += 18
    gap = 36
    col_w = (CW - gap) // 2
    row_h = 142
    f_lab = font(SANS_BOLD, 14)
    for i, story in enumerate(STORIES):
        cx = MARGIN + (i % 2) * (col_w + gap)
        cy = y + (i // 2) * row_h
        draw_tracked(d, (cx, cy), story["label"], f_lab, ACCENT, tracking=2)
        f_h, h_lines = fit(d, story["headline"], SERIF_BOLD, 25, col_w, 2,
                           min_size=17)
        hy = cy + 23
        for ln in h_lines:
            d.text((cx, hy), ln, font=f_h, fill=INK)
            hy += 28
        f_s = font(SANS, 15)
        sy = hy + 3
        for ln in wrap(d, story["summary"], f_s, col_w)[:3]:
            d.text((cx, sy), ln, font=f_s, fill=(52, 56, 60))
            sy += 19
        if i % 2 == 0:
            vx = MARGIN + col_w + gap // 2
            d.line([(vx, cy + 2), (vx, cy + row_h - 14)], fill=HAIR, width=1)
        if i // 2 == 0:
            d.line([(cx, cy + row_h - 3), (cx + col_w, cy + row_h - 3)],
                   fill=HAIR, width=1)

    # --- briefs row: 2 compact stories --------------------------------------
    by = y + 2 * row_h + 12
    d.line([(MARGIN, by), (W - MARGIN, by)], fill=RULE, width=2)
    by += 14
    for i, story in enumerate(BRIEFS):
        cx = MARGIN + i * (col_w + gap)
        draw_tracked(d, (cx, by), story["label"], f_lab, ACCENT, tracking=2)
        f_h, h_lines = fit(d, story["headline"], SERIF_BOLD, 21, col_w, 2,
                           min_size=16)
        hy = by + 22
        for ln in h_lines:
            d.text((cx, hy), ln, font=f_h, fill=INK)
            hy += 24
        f_s = font(SANS, 14)
        sy = hy + 2
        for ln in wrap(d, story["summary"], f_s, col_w)[:2]:
            d.text((cx, sy), ln, font=f_s, fill=(52, 56, 60))
            sy += 19
        if i == 0:
            vx = MARGIN + col_w + gap // 2
            d.line([(vx, by + 2), (vx, by + 92)], fill=HAIR, width=1)

    # --- markets band ------------------------------------------------------
    band_y = by + 114
    d.rectangle([(0, band_y), (W, band_y + 56)], fill=NAVY)
    f_ml = font(SANS_BOLD, 15)
    mw = draw_tracked(d, (MARGIN, band_y + 19), "MARKETS", f_ml,
                      (240, 200, 120), tracking=4)
    f_m = font(SANS, 16)
    d.text((MARGIN + mw + 26, band_y + 18), MARKETS, font=f_m,
           fill=(245, 245, 240))

    # --- footer -------------------------------------------------------------
    fy = band_y + 76
    d.line([(MARGIN, fy), (W - MARGIN, fy)], fill=RULE, width=1)
    fy += 10
    f_f = font(SANS, 13)
    d.text(((W - text_w(d, FOOTER, f_f)) / 2, fy), FOOTER, font=f_f,
           fill=FAINT)

    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
