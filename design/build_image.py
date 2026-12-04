#!/usr/bin/env python3
"""Draw the entry image: one day of world news as a broadsheet front page.

Renders "THE WORLD IN ONE DAY" for Thursday 3 December 2026 at 1024x1024
with Pillow, using only precise typesetting (no generated imagery), and
writes the result to ../assets/entry.png relative to this file.

Layout (new for 3 December, applying the 24 November lessons): masthead
with the date at full size, one hero story, a UTC timeline of the day as
it unfolded, and a 3x4 grid of region-tagged story cards — 16 named
stories in the final (v5 dropped the bottom ticker: all five of its
items were older or unverified news, and the space went to larger type).

Run locally with:  python3 design/build_image.py
This script is a build tool only; the submitted program (main.py) ships
the rendered PNG as an asset and copies it, because the grading sandbox
has no Pillow.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)      # off-white newsprint
INK = (20, 16, 12)           # near-black ink
INK_SOFT = (43, 37, 30)      # body text
RED = (164, 18, 24)          # deep red accent
NAVY = (31, 58, 95)          # muted navy secondary
RULE_SOFT = (120, 110, 96)   # hairline grey-brown

W = H = 1024
MARGIN = 26
CW = W - 2 * MARGIN          # content width: 972

FONT_DIR = Path("/usr/share/fonts/truetype")
SERIF_BOLD = FONT_DIR / "noto/NotoSerif-Bold.ttf"
SANS_BOLD = FONT_DIR / "liberation/LiberationSans-Bold.ttf"
SANS = FONT_DIR / "liberation/LiberationSans-Regular.ttf"
COND_BOLD = FONT_DIR / "noto/NotoSans-ExtraCondensedBold.ttf"
COND = FONT_DIR / "noto/NotoSans-Condensed.ttf"


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def text_w(draw, s, f) -> float:
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in s.split():
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_size(draw, s, path, start, max_w, minimum=10):
    """Largest font size <= start whose single line fits max_w."""
    size = start
    while size > minimum:
        if text_w(draw, s, font(path, size)) <= max_w:
            return size
        size -= 1
    return minimum


def draw_centered(draw, y, s, f, fill):
    draw.text(((W - text_w(draw, s, f)) / 2, y), s, font=f, fill=fill)


def draw_pill(draw, x, y, s, f, fill, fg=(255, 255, 255), pad_x=9, pad_y=3):
    w = text_w(draw, s, f)
    bbox = draw.textbbox((0, 0), s, font=f)
    h = bbox[3] - bbox[1]
    draw.rounded_rectangle(
        [x, y, x + w + 2 * pad_x, y + h + 2 * pad_y], radius=(h + 2 * pad_y) // 2,
        fill=fill,
    )
    draw.text((x + pad_x, y + pad_y - bbox[1]), s, font=f, fill=fg)
    return w + 2 * pad_x, h + 2 * pad_y


def draw_globe(draw, cx, cy, r, colour, width=2):
    """Simple geometric globe: outline, meridians and parallels."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=width)
    for frac in (0.45, 0.8):
        rx = r * frac
        draw.ellipse([cx - rx, cy - r, cx + rx, cy + r], outline=colour, width=1)
    draw.line([cx - r, cy, cx + r, cy], fill=colour, width=1)
    for frac in (-0.5, 0.5):
        yy = cy + r * frac
        half = (r * r - (r * frac) ** 2) ** 0.5
        draw.line([cx - half, yy, cx + half, yy], fill=colour, width=1)
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)


# ---------------------------------------------------------------- content
TITLE = "THE WORLD IN ONE DAY"
DATE_LINE = "THURSDAY 3 DECEMBER 2026"
STRIP_LEFT = "GLOBAL EDITION"
STRIP_RIGHT = "ONE DAY · ONE PAGE"

HERO_TAG = "TOP STORY · ASIA"
HERO_HEADLINE = "XI AND KIM VOW CLOSER CHINA–NORTH KOREA TIES"
HERO_TAKEAWAY = (
    "Kim wraps up his first state visit to China with a Tianjin tour "
    "and a pledge of 'most special' ties."
)

TIMELINE_LABEL = "THURSDAY 3 DECEMBER — AS THE DAY UNFOLDED · UTC"
TIMELINE = [
    ("01:11", "Asia stocks edge up; Salesforce sinks 11%"),
    ("15:00", "Senate grills Nvidia chief on chip smuggling"),
    ("21:00", "US stocks close mixed; Dow's 7-day win run ends"),
]

STORIES = [
    ("NORTH AMERICA", "SENATE PASSES EPSTEIN RECORDS BILL",
     "Senate passes the bill; it now heads to Trump's desk."),
    ("EUROPE", "GERMANY PLANS €6.7BN SPACE DEFENCE PACKAGE",
     "Reports cite ministry papers: anti-satellite arms, spy satellites."),
    ("NORTH AMERICA", "TRUMP SIGNS PERMITTING BILL INTO LAW",
     "Overhaul sets a two-year target for federal reviews."),
    ("MIDDLE EAST", "EISENKOT PUSHES TO FORM ISRAELI GOVERNMENT",
     "Talks continue ahead of 6 Dec deadline; more backing needed."),
    ("MIDDLE EAST", "SETTLERS RETURN TO DEMOLISHED OUTPOSTS",
     "Settlers rebuild structures hours after military demolished six outposts."),
    ("SOUTH AMERICA", "PARAGUAY EX-FIRST LADY CHARGED",
     "Former first lady charged with money laundering."),
    ("TECH", "NSA URGES SHIFT TO POST-QUANTUM ENCRYPTION",
     "Cyber stocks surge, bitcoin sinks after US warning."),
    ("ASIA", "JAPAN SERVICES GROWTH SLOWS TO SIX-MONTH LOW",
     "PMI eases to 50.9, the slowest growth in six months."),
    ("CLIMATE", "NOVEMBER MONTHLY ANOMALY TOPS 2°C",
     "Copernicus: November averaged 2.05°C above pre-industrial."),
    ("NORTH AMERICA", "TRUMP GRANTS CLEMENCY TO 63 PEOPLE",
     "Pardons and commutations for drug and Clean Air Act cases."),
    ("TECH", "HUANG SAYS NVIDIA-CHIP COMPUTERS WERE SMUGGLED",
     "Huang tells Senate the computers were smuggled to China."),
    ("NORTH AMERICA", "US SERVICES ACTIVITY RISES",
     "ISM services PMI up to 55.8 from 54.5."),
]

# ---------------------------------------------------------------- drawing
def build() -> Image.Image:
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    y = 10
    f_title = font(SERIF_BOLD, 46)
    draw_centered(d, y, TITLE, f_title, INK)
    title_w = text_w(d, TITLE, f_title)
    globe_cx = (W - title_w) / 2 - 42
    draw_globe(d, globe_cx, y + 26, 20, NAVY)
    draw_globe(d, W - globe_cx, y + 26, 20, NAVY)
    y += 58

    date_size = fit_size(d, DATE_LINE, SANS_BOLD, 52, CW - 380)
    f_date = font(SANS_BOLD, date_size)
    draw_centered(d, y, DATE_LINE, f_date, RED)
    f_strip = font(SANS_BOLD, 14)
    mid = y + date_size // 2 - 7
    d.text((MARGIN, mid), STRIP_LEFT, font=f_strip, fill=INK)
    rw = text_w(d, STRIP_RIGHT, f_strip)
    d.text((W - MARGIN - rw, mid), STRIP_RIGHT, font=f_strip, fill=INK)
    y += date_size + 10
    d.rectangle([MARGIN, y, W - MARGIN, y + 6], fill=INK)
    d.line([MARGIN, y + 10, W - MARGIN, y + 10], fill=INK, width=2)
    y += 14

    # ---- hero ----------------------------------------------------------
    f_tag = font(SANS_BOLD, 17)
    draw_pill(d, MARGIN, y, HERO_TAG, f_tag, RED)
    y += 29

    hero_size = fit_size(d, "XI AND KIM VOW CLOSER", SANS_BOLD, 44, CW)
    f_hero = font(SANS_BOLD, hero_size)
    hero_lh = hero_size + 5
    for line in wrap(d, HERO_HEADLINE, f_hero, int(CW * 0.96)):
        d.text((MARGIN, y), line, font=f_hero, fill=INK)
        y += hero_lh
    y += 2

    f_take = font(SANS, 20)
    for line in wrap(d, HERO_TAKEAWAY, f_take, CW):
        d.text((MARGIN, y), line, font=f_take, fill=INK_SOFT)
        y += 25
    y += 6
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE_SOFT, width=2)
    y += 8

    # ---- timeline ------------------------------------------------------
    f_tl_label = font(SANS_BOLD, 14)
    d.text((MARGIN, y), TIMELINE_LABEL, font=f_tl_label, fill=NAVY)
    y += 20
    f_tl_time = font(SANS_BOLD, 15)
    f_tl_text = font(COND, 15)
    n_tl = len(TIMELINE)
    slot_w = CW / n_tl
    time_y = y
    axis_y = y + 19
    d.line([MARGIN, axis_y, W - MARGIN, axis_y], fill=INK, width=2)
    for i, (t, txt) in enumerate(TIMELINE):
        cx = MARGIN + slot_w * (i + 0.5)
        d.ellipse([cx - 4, axis_y - 4, cx + 4, axis_y + 4], fill=RED)
        tw = text_w(d, t, f_tl_time)
        d.text((cx - tw / 2, time_y), t, font=f_tl_time, fill=RED)
        lines = wrap(d, txt, f_tl_text, slot_w - 16)
        ly = axis_y + 10
        for line in lines[:2]:
            lw = text_w(d, line, f_tl_text)
            d.text((cx - lw / 2, ly), line, font=f_tl_text, fill=INK_SOFT)
            ly += 18
    y = axis_y + 10 + 2 * 18 + 6
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE_SOFT, width=2)
    y += 8

    # ---- story cards ---------------------------------------------------
    cards_top = y
    # v5: the bottom ticker was removed (all five items were older or
    # unverified news); its space goes to the card grid so type can grow.
    ticker_h = 0
    cards_bottom = H - MARGIN - ticker_h
    gap = 10
    col_w = (CW - 2 * gap) // 3
    inner_w = col_w - 18

    # Pick the largest type sizes whose wrapped cards fit the space.
    chosen = None
    for hs in range(28, 18, -1):
        for ts in range(18, 13, -1):
            f_h, f_t = font(COND_BOLD, hs), font(COND, ts)
            rows = []
            for r in range(4):
                need = 0
                for c in range(3):
                    _, head, take = STORIES[r * 3 + c]
                    hl = len(wrap(d, head, f_h, inner_w))
                    tl = len(wrap(d, take, f_t, inner_w))
                    need = max(need, 6 + 22 + hl * (hs + 2) + tl * (ts + 3) + 4)
                rows.append(need)
            if sum(rows) + 3 * gap <= cards_bottom - cards_top:
                chosen = (hs, ts, rows)
                break
        if chosen:
            break
    if chosen is None:
        raise SystemExit("card content does not fit at any tried size")
    hs, ts, row_h = chosen
    print(f"card type: headline {hs}px, takeaway {ts}px, rows {row_h}")
    f_head, f_take_c = font(COND_BOLD, hs), font(COND, ts)
    f_pill = font(SANS_BOLD, 12)

    leftover = (cards_bottom - cards_top) - (sum(row_h) + 3 * gap)
    row_gap = gap + max(0, leftover) // 3

    cy = cards_top
    for r in range(4):
        cx = MARGIN
        for c in range(3):
            tag, head, take = STORIES[r * 3 + c]
            d.rectangle([cx, cy, cx + col_w, cy + 3], fill=INK)
            ty = cy + 6
            draw_pill(d, cx + 9, ty, tag, f_pill, NAVY, pad_x=7, pad_y=2)
            ty += 22
            for line in wrap(d, head, f_head, inner_w):
                d.text((cx + 9, ty), line, font=f_head, fill=INK)
                ty += hs + 2
            for line in wrap(d, take, f_take_c, inner_w):
                d.text((cx + 9, ty), line, font=f_take_c, fill=INK_SOFT)
                ty += ts + 3
            cx += col_w + gap
        cy += row_h[r] + row_gap

    return img


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "assets" / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img = build()
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
