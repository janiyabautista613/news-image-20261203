#!/usr/bin/env python3
"""Draw the front page for Thursday 3 December 2026 and save it as entry.png.

A programmatic newspaper front page, 1024x1024, built from the day's
verified reporting (AP / AFP / Reuters, 3 Dec 2026):

  * Washington - Senate passes the Epstein files bill, sending it to Trump
  * Beijing - Kim Jong Un's first state visit to China in 15 years; Xi pledges
    steadfast support as the two agree to tighten ties
  * Omaha - Warren Buffett, the legendary Berkshire Hathaway investor, dies at 96
  * New Delhi - Lok Sabha passes delimitation and women's reservation bills:
    850 seats, a 33% women's quota
  * London - Michael Caine, two-time Oscar winner, dies at 93
  * California - life-threatening flash floods and mudslides in the south
  * Also: Trump authorises US military aid to Syria, Haiti's new hospital,
    Pentagon says China tested a space weapon, "slopaganda" is Oxford's
    word of the year, Brent crude above $96

Everything is drawn with Pillow primitives and system fonts. No network,
no randomness, no clock: running this twice writes identical bytes.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W = H = 1024
MARGIN = 36
CW = W - 2 * MARGIN  # content width

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 58, 95)
GOLD = (176, 124, 24)
GREEN = (46, 110, 66)
PANEL = (238, 229, 208)
PANEL_LINE = (201, 188, 158)
GREY = (110, 108, 100)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text, fill=RED):
    f = font(SANS_B, 19)
    draw.text((x, y), text, font=f, fill=fill)
    return y + 26


def headline(draw, x, y, text, size, width):
    f = font(SERIF_B, size)
    lines = wrap(draw, text, f, width)
    return draw_lines(draw, x, y, lines, f, INK, size + 6)


def deck(draw, x, y, text, size, width, fill=INK):
    f = font(SANS, size)
    lines = wrap(draw, text, f, width)
    return draw_lines(draw, x, y, lines, f, fill, size + 7)


def gavel(draw, x, y, s):
    """A small gavel resting on its sounding block, s pixels across."""
    # handle
    draw.line([(x + s * 0.15, y + s * 0.75), (x + s * 0.75, y + s * 0.35)],
              fill=INK, width=5)
    # head
    draw.rectangle([x + s * 0.55, y + s * 0.05, x + s * 0.95, y + s * 0.4],
                   fill=GOLD, outline=INK, width=2)
    # block
    draw.rectangle([x + s * 0.05, y + s * 0.8, x + s * 0.55, y + s * 0.98],
                   fill=PANEL, outline=INK, width=2)


def rain_lines(draw, x, y, w, h):
    """Diagonal rain streaks in a framed box."""
    draw.rectangle([x, y, x + w, y + h], outline=PANEL_LINE, width=2)
    for i in range(9):
        sx = x + 10 + i * (w - 20) // 8
        draw.line([(sx, y + 8), (sx - 12, y + h - 8)], fill=BLUE, width=3)
    draw.text((x + 6, y + 4), "FLASH FLOODS", font=font(SANS_B, 15), fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -------------------------------------------------
    title_f = font(SERIF_B, 76)
    title = "THE WORLD"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 18), title, font=title_f, fill=INK)
    date_f = font(SANS_B, 26)
    date = "THURSDAY, 3 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 104), date, font=date_f, fill=RED)
    tag_f = font(SERIF, 18)
    tag = "One day. One page. The news that mattered."
    gw = d.textlength(tag, font=tag_f)
    d.text(((W - gw) / 2, 140), tag, font=tag_f, fill=GREY)
    rule(d, MARGIN, W - MARGIN, 166, 3)
    rule(d, MARGIN, W - MARGIN, 172, 1)

    # ---- lead row: Epstein bill (left) + Kim in Beijing (right) ---
    lead_y = 188
    lead_left_w = 582
    y = kicker(d, MARGIN, lead_y, "WASHINGTON  —  EPSTEIN FILES")
    gavel(d, MARGIN + lead_left_w - 56, lead_y + 34, 52)
    y = headline(d, MARGIN, y, "Senate passes Epstein files bill, sends it to Trump",
                 40, lead_left_w)
    y = deck(d, MARGIN, y + 8,
             "The Senate passed a bill allowing states and victims to sue "
             "for the release of the Epstein files, sending the measure "
             "to the president's desk.",
             18, lead_left_w)
    y = deck(d, MARGIN, y + 10,
             "The vote caps years of pressure from survivors and "
             "lawmakers for the Justice Department's full files to be "
             "made public.",
             18, lead_left_w)

    # right panel: Kim in Beijing
    rx = MARGIN + lead_left_w + 24
    rw = W - MARGIN - rx
    d.rectangle([rx, lead_y, rx + rw, 512], fill=PANEL, outline=PANEL_LINE,
                width=2)
    py = kicker(d, rx + 14, lead_y + 12, "BEIJING")
    py = headline(d, rx + 14, py, "Kim in Beijing as China and North Korea tighten ties",
                  26, rw - 28)
    py = deck(d, rx + 14, py + 6,
              "Kim Jong Un arrived for his first state visit to China in "
              "15 years. Xi Jinping told him he has China's steadfast "
              "support, and the two agreed to deepen their ties.",
              16, rw - 28)
    d.text((rx + 14, 476), "Kim's first state visit in 15 years.",
           font=font(SANS, 15), fill=GREY)

    rule(d, MARGIN, W - MARGIN, 528, 2)

    # ---- middle row: Buffett + India ------------------------------
    mid_y = 544
    col_w = (CW - 24) // 2
    y = kicker(d, MARGIN, mid_y, "OMAHA  —  OBITUARY")
    y = headline(d, MARGIN, y, "Warren Buffett dies at 96",
                 27, col_w)
    deck(d, MARGIN, y + 6,
         "The legendary investor and Berkshire Hathaway chairman, one "
         "of the richest men in history, has died, drawing tributes "
         "from financial leaders around the world.",
         17, col_w)
    x2 = MARGIN + col_w + 24
    y = kicker(d, x2, mid_y, "NEW DELHI")
    y = headline(d, x2, y, "India votes to expand parliament to 850 seats",
                 27, col_w)
    deck(d, x2, y + 6,
         "The Lok Sabha passed delimitation and women's reservation "
         "bills with 363 votes, raising seats from 790 to 850 and "
         "reserving a third of them for women.",
         17, col_w)

    rule(d, MARGIN, W - MARGIN, 730, 2)

    # ---- lower row: three small stories ----------------------------
    low_y = 746
    third_w = (CW - 48) // 3
    xs = [MARGIN, MARGIN + third_w + 24, MARGIN + 2 * (third_w + 24)]
    stories = [
        ("LONDON  —  OBITUARY",
         "Michael Caine dies at 93",
         "The acclaimed British actor, a two-time Oscar winner, leaves "
         "a celebrated cinematic legacy."),
        ("CALIFORNIA",
         "Storm floods hit the south",
         "Extreme rainfall brings floods and mudslides to Southern "
         "California."),
        ("DAMASCUS",
         "Trump authorises aid to Syria",
         "The US president authorises military aid to Syria, a sharp "
         "policy turn."),
    ]
    for (kick, head, body), x in zip(stories, xs):
        y = kicker(d, x, low_y, kick)
        y = headline(d, x, y, head, 21, third_w)
        deck(d, x, y + 4, body, 14, third_w)

    rule(d, MARGIN, W - MARGIN, 884, 2)

    # ---- ticker -----------------------------------------------------
    y = kicker(d, MARGIN, 898, "ALSO TODAY")
    ticker = (
        "Haiti opens a new public hospital in a triumph over violent gangs  •  "
        "Pentagon: China recently tested a space weapon  •  Oxford names "
        "\u201cslopaganda\u201d its Word of the Year 2026  •  Brent crude climbs "
        "above $96 a barrel  •  India and the US wrap up three days of trade "
        "talks  •  Schumer survives a Democratic leadership challenge"
    )
    deck(d, MARGIN, y + 2, ticker, 16, CW)

    # ---- footer -----------------------------------------------------
    foot_f = font(SANS, 13)
    foot = "Sources: AP, AFP, Reuters  —  3 December 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 998), foot, font=foot_f, fill=GREY)

    img.save(OUT, format="PNG")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
