#!/usr/bin/env python3
"""Render the front page for Thursday 3 December 2026 as entry.png.

The page is data first: STORIES holds the day's verified reporting
(AP / AFP / Reuters, 3 Dec 2026) and a small renderer lays it out as a
newspaper front page, 1024x1024:

  * Washington - Senate passes the Epstein files bill, sending it to Trump
  * Beijing - Kim Jong Un's first state visit to China in 15 years; Xi
    pledges steadfast support as the two agree to tighten ties
  * Omaha - Warren Buffett, the legendary Berkshire Hathaway investor,
    dies at 96
  * New Delhi - Lok Sabha passes delimitation and women's reservation
    bills: 850 seats, a 33% women's quota
  * London - Michael Caine, two-time Oscar winner, dies at 93
  * California - life-threatening flash floods and mudslides in the south
  * Also: Trump authorises US military aid to Syria, Haiti's new
    hospital, Pentagon says China tested a space weapon, "slopaganda"
    is Oxford's word of the year, Brent crude above $96

Pillow primitives and system fonts only. No network, no randomness, no
clock: running this twice writes identical bytes.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

PAGE = 1024
EDGE = 36
INNER = PAGE - 2 * EDGE

BG = (247, 243, 232)
FG = (26, 26, 26)
ACCENT = (179, 32, 44)
NAVY = (31, 58, 95)
OCHRE = (176, 124, 24)
BOX = (238, 229, 208)
BOX_EDGE = (201, 188, 158)
MUTED = (110, 108, 100)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = f"{FONT_DIR}/DejaVuSerif-Bold.ttf"
SERIF = f"{FONT_DIR}/DejaVuSerif.ttf"
SANS_BOLD = f"{FONT_DIR}/DejaVuSans-Bold.ttf"
SANS = f"{FONT_DIR}/DejaVuSans.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def split_text(draw, text, face, width):
    """Break text into lines that fit width, one paragraph per newline."""
    out = []
    for chunk in text.split("\n"):
        words = chunk.split()
        if not words:
            out.append("")
            continue
        line = words[0]
        for word in words[1:]:
            longer = line + " " + word
            if draw.textlength(longer, font=face) <= width:
                line = longer
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


class Sheet:
    """A 1024x1024 newspaper page with a moving vertical cursor."""

    def __init__(self):
        self.canvas = Image.new("RGB", (PAGE, PAGE), BG)
        self.pen = ImageDraw.Draw(self.canvas)
        self.y = 0

    def centred(self, text, face, colour, top):
        wide = self.pen.textlength(text, font=face)
        self.pen.text(((PAGE - wide) / 2, top), text, font=face, fill=colour)

    def hline(self, x0, x1, y, thick=2, colour=FG):
        self.pen.line([(x0, y), (x1, y)], fill=colour, width=thick)

    def label(self, x, y, text, colour=ACCENT):
        face = load(SANS_BOLD, 19)
        self.pen.text((x, y), text, font=face, fill=colour)
        return y + 26

    def head(self, x, y, text, size, width):
        face = load(SERIF_BOLD, size)
        lines = split_text(self.pen, text, face, width)
        for line in lines:
            self.pen.text((x, y), line, font=face, fill=FG)
            y += size + 6
        return y

    def blurb(self, x, y, text, size, width, colour=FG):
        face = load(SANS, size)
        lines = split_text(self.pen, text, face, width)
        for line in lines:
            self.pen.text((x, y), line, font=face, fill=colour)
            y += size + 7
        return y

    def masthead(self):
        self.centred("THE WORLD", load(SERIF_BOLD, 76), FG, 18)
        self.centred("THURSDAY, 3 DECEMBER 2026", load(SANS_BOLD, 26),
                     ACCENT, 104)
        self.centred("One day. One page. The news that mattered.",
                     load(SERIF, 18), MUTED, 140)
        self.hline(EDGE, PAGE - EDGE, 166, 3)
        self.hline(EDGE, PAGE - EDGE, 172, 1)

    def gavel(self, x, y, size):
        """A gavel on its block, size pixels across."""
        self.pen.line([(x + size * 0.15, y + size * 0.75),
                       (x + size * 0.75, y + size * 0.35)],
                      fill=FG, width=5)
        self.pen.rectangle([x + size * 0.55, y + size * 0.05,
                            x + size * 0.95, y + size * 0.4],
                           fill=OCHRE, outline=FG, width=2)
        self.pen.rectangle([x + size * 0.05, y + size * 0.8,
                            x + size * 0.55, y + size * 0.98],
                           fill=BOX, outline=FG, width=2)

    def save(self):
        self.canvas.save(OUT, format="PNG")
        print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


LEAD = {
    "kicker": "WASHINGTON  —  EPSTEIN FILES",
    "headline": "Senate passes Epstein files bill, sends it to Trump",
    "body": ("The Senate passed a bill allowing states and victims to sue "
             "for the release of the Epstein files, sending the measure "
             "to the president's desk."),
    "body2": ("The vote caps years of pressure from survivors and "
              "lawmakers for the Justice Department's full files to be "
              "made public."),
}

BEIJING = {
    "kicker": "BEIJING",
    "headline": "Kim in Beijing as China and North Korea tighten ties",
    "body": ("Kim Jong Un arrived for his first state visit to China in "
             "15 years. Xi Jinping told him he has China's steadfast "
             "support, and the two agreed to deepen their ties."),
    "note": "Kim's first state visit to China in 15 years.",
}

MIDDLE = [
    ("OMAHA  —  OBITUARY",
     "Warren Buffett dies at 96",
     "The legendary investor and Berkshire Hathaway chairman, one "
     "of the richest men in history, has died, drawing tributes "
     "from financial leaders around the world."),
    ("NEW DELHI",
     "India votes to expand parliament to 850 seats",
     "The Lok Sabha passed delimitation and women's reservation "
     "bills with 363 votes, raising seats from 790 to 850 and "
     "reserving a third of them for women."),
]

SMALL = [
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

TICKER = ("Haiti opens a new public hospital in a triumph over violent gangs  •  "
          "Pentagon: China recently tested a space weapon  •  Oxford names "
          "\u201cslopaganda\u201d its Word of the Year 2026  •  Brent crude climbs "
          "above $96 a barrel  •  India and the US wrap up three days of trade "
          "talks  •  Schumer survives a Democratic leadership challenge  •  "
          "India to build a new generation of nuclear-powered submarines")


def render():
    page = Sheet()
    page.masthead()

    # Lead story, left; Beijing panel, right.
    left_w = 582
    top = 188
    y = page.label(EDGE, top, LEAD["kicker"])
    page.gavel(EDGE + left_w - 56, top + 34, 52)
    y = page.head(EDGE, y, LEAD["headline"], 40, left_w)
    y = page.blurb(EDGE, y + 8, LEAD["body"], 18, left_w)
    page.blurb(EDGE, y + 10, LEAD["body2"], 18, left_w)

    rx = EDGE + left_w + 24
    rw = PAGE - EDGE - rx
    page.pen.rectangle([rx, top, rx + rw, 512], fill=BOX,
                       outline=BOX_EDGE, width=2)
    py = page.label(rx + 14, top + 12, BEIJING["kicker"])
    py = page.head(rx + 14, py, BEIJING["headline"], 26, rw - 28)
    page.blurb(rx + 14, py + 6, BEIJING["body"], 16, rw - 28)
    page.pen.text((rx + 14, 476), BEIJING["note"],
                  font=load(SANS, 15), fill=MUTED)

    page.hline(EDGE, PAGE - EDGE, 528, 2)

    # Middle row: two stories side by side.
    half = (INNER - 24) // 2
    y = page.label(EDGE, 544, MIDDLE[0][0])
    y = page.head(EDGE, y, MIDDLE[0][1], 27, half)
    page.blurb(EDGE, y + 6, MIDDLE[0][2], 17, half)
    x2 = EDGE + half + 24
    y = page.label(x2, 544, MIDDLE[1][0])
    y = page.head(x2, y, MIDDLE[1][1], 27, half)
    page.blurb(x2, y + 6, MIDDLE[1][2], 17, half)

    page.hline(EDGE, PAGE - EDGE, 730, 2)

    # Lower row: three short stories.
    third = (INNER - 48) // 3
    spots = [EDGE, EDGE + third + 24, EDGE + 2 * (third + 24)]
    for (kick, head, body), x in zip(SMALL, spots):
        y = page.label(x, 746, kick)
        y = page.head(x, y, head, 21, third)
        page.blurb(x, y + 4, body, 14, third)

    page.hline(EDGE, PAGE - EDGE, 884, 2)

    # Ticker and footer.
    y = page.label(EDGE, 898, "ALSO TODAY")
    page.blurb(EDGE, y + 2, TICKER, 16, INNER)
    page.centred("Sources: AP, AFP, Reuters  —  3 December 2026",
                 load(SANS, 13), MUTED, 998)

    page.save()


if __name__ == "__main__":
    render()
