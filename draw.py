#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news image: 1024x1024 PNG, deterministic.

Fresh code for news-image-20261204. Facts from PREP.md (researched 2026-12-04).
No network, no randomness, no timestamps in the output: same bytes every run.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
NAVY = (18, 34, 64)
RED = (178, 34, 24)
BLUE = (29, 78, 180)
GREY = (90, 88, 82)
LIGHT = (255, 255, 255)
CARD = (255, 253, 248)
LINE = (205, 198, 184)
GOLD = (176, 124, 12)

FDIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FDIR + "DejaVuSerif-Bold.ttf"
SANS = FDIR + "DejaVuSans.ttf"
SANS_B = FDIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28
    cw = W - 2 * mx  # 968

    # ---------- header ----------
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.rectangle([0, 100, W, 104], fill=RED)
    d.text((mx, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 40), fill=LIGHT)
    d.text((mx, 66), "The day's world news in one picture  ·  28 stories  ·  6 regions",
           font=font(SANS, 15), fill=(205, 214, 230))
    # date-check box, top right
    bx0, by0, bx1, by1 = 764, 14, 996, 88
    d.rectangle([bx0, by0, bx1, by1], fill=LIGHT, outline=RED, width=3)
    d.text((bx0 + 12, by0 + 6), "FRIDAY", font=font(SANS_B, 17), fill=RED)
    d.text((bx0 + 12, by0 + 27), "4 DECEMBER 2026", font=font(SANS_B, 16), fill=INK)
    d.text((bx0 + 12, by0 + 51), "DATE CHECK  ✓  4 DEC 2026",
           font=font(SANS, 11), fill=GREY)

    # ---------- lead story ----------
    ly = 116
    d.rectangle([mx, ly, mx + cw, ly + 148], fill=CARD, outline=LINE, width=1)
    d.rectangle([mx, ly, mx + 8, ly + 148], fill=RED)
    tx = mx + 24
    d.text((tx, ly + 10), "LEAD  ·  KYIV  —  DAY OF MOURNING, 4 DEC",
           font=font(SANS_B, 13), fill=RED)
    d.text((tx, ly + 32), "Kyiv mall hit as strikes kill",
           font=font(SANS_B, 27), fill=INK)
    d.text((tx, ly + 64), "33 across Ukraine in 3 days",
           font=font(SANS_B, 27), fill=INK)
    body = ("A Russian drone hits a shopping centre in Kyiv, killing 4 — the third "
            "straight day of strikes. Kyiv mourns 13 killed in the capital on "
            "2–3 Dec; Germany summons Russia's envoy over its damaged embassy.")
    draw_wrapped(d, tx, ly + 100, body, font(SANS, 14), 640, INK, 19)

    # drawn globe, right of lead
    cx, cy, r = 884, ly + 74, 58
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=3)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=BLUE, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=BLUE, width=2)
    d.line([cx - r + 12, cy - 30, cx + r - 12, cy - 30], fill=BLUE, width=1)
    d.line([cx - r + 12, cy + 30, cx + r - 12, cy + 30], fill=BLUE, width=1)
    d.ellipse([cx + 8, cy - 34, cx + 18, cy - 24], fill=RED)
    d.ellipse([cx - 26, cy + 6, cx - 16, cy + 16], fill=RED)
    d.text((cx - 52, cy + r + 4), "KYIV  •  EUROPE",
           font=font(SANS_B, 10), fill=GREY)

    # ---------- medium cards ----------
    medium = [
        ("CHINA  ·  BEIJING", "Kim ends first state visit to China in 15 years",
         "North Korea's Kim Jong Un concludes talks with Xi Jinping, who "
         "offered China's \"steadfast support\" as ties tighten."),
        ("INDIA  ·  NEW DELHI", "India passes women's reservation bills",
         "Rajya Sabha votes 177-65: parliament grows to 850 seats and 33% "
         "of seats are reserved for women."),
        ("UNITED STATES  ·  WASHINGTON", "Nvidia chief: AI chips were smuggled to China",
         "Jensen Huang tells a Senate hearing that computers with his firm's "
         "chips reached China through a complex supply chain."),
        ("MIDDLE EAST  ·  RIYADH", "Houthi missile intercepted over Riyadh",
         "Four people are injured as Saudi defences stop a missile aimed at "
         "the capital; a Syrian naval chief dies in a Saudi exercise."),
        ("MARKETS  ·  NEW YORK", "Gold jumps as Bitcoin sinks to a 2-year low",
         "Gold futures climb 2.5% to $3,744 while Bitcoin falls near $52,000; "
         "oil slides about 3% on oversupply fears."),
        ("CLIMATE  ·  UNITED NATIONS", "Strongest El Niño on record to persist",
         "The UN warns the record El Niño will last well into next year, "
         "pushing global temperatures to new heights."),
    ]
    card_w, card_h, gap = 314, 148, 13
    for i, (kick, head, txt) in enumerate(medium):
        row, col = divmod(i, 3)
        x0 = mx + col * (card_w + gap)
        y0 = 278 + row * (card_h + gap)
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD,
                    outline=LINE, width=1)
        d.rectangle([x0, y0, x0 + card_w, y0 + 5], fill=NAVY)
        d.text((x0 + 12, y0 + 12), kick, font=font(SANS_B, 11), fill=RED)
        y = draw_wrapped(d, x0 + 12, y0 + 32, head, font(SANS_B, 16),
                         card_w - 24, INK, 20)
        draw_wrapped(d, x0 + 12, y + 4, txt, font(SANS, 12.5),
                     card_w - 24, (52, 52, 52), 16)

    # ---------- short grid ----------
    gy = 606
    d.text((mx, gy), "AROUND THE WORLD  —  21 MORE STORIES",
           font=font(SANS_B, 14), fill=NAVY)
    d.line([mx, gy + 24, mx + cw, gy + 24], fill=NAVY, width=2)
    shorts = [
        ("MIDDLE EAST", (194, 92, 0), "Israel: Eisenkot on cusp of forming a new government after a veto bid backfires."),
        ("AMERICAS", (0, 128, 64), "Venezuela: opposition leader González to return from exile after 2 years."),
        ("EUROPE", BLUE, "Norway: Nobel panel chief denied a second term, a first in 125 years."),
        ("AMERICAS", (0, 128, 64), "US: Trump denies planning to sack defence chief Hegseth."),
        ("EUROPE", BLUE, "EU: Brussels accuses Meta of failing to protect users from scam ads."),
        ("EUROPE", BLUE, "Vatican: panel says the Church 'gaslighted' abuse victims; nuns abused by superiors."),
        ("ASIA", RED, "Indonesia: floods and landslides kill 811, with 623 missing, officials say."),
        ("ASIA", RED, "Papua: at least 38 killed in unrest amid independence anniversary protests."),
        ("ASIA", RED, "Papua New Guinea: parliament rejects Bougainville's independence bid."),
        ("ASIA", RED, "Bangladesh: ousted PM Sheikh Hasina postpones her planned return home."),
        ("AFRICA", (128, 0, 128), "Sudan: UAE withdraws from the Quad grouping working on the conflict."),
        ("AFRICA", (128, 0, 128), "Africa: UN seeks $2.8bn to tackle hunger and famine risk in the Horn."),
        ("AFRICA", (128, 0, 128), "South Africa: police find 112 bodies in a warehouse in a cremation fraud probe."),
        ("EUROPE", BLUE, "Turkey: magnitude 5.5 earthquake strikes Çorum province."),
        ("EUROPE", BLUE, "Estonia: 39 Ukrainian drones enter Estonian airspace."),
        ("EUROPE", BLUE, "Russia: Moscow demands the release of a correspondent detained in the US."),
        ("AMERICAS", (0, 128, 64), "Canada: Carney abandons the 2030 climate target as his projects bill advances."),
        ("AMERICAS", (0, 128, 64), "Brazil: Amazon crime spreads to 423 towns; economy shrank 0.4% in Q3."),
        ("ASIA", RED, "China: Beijing seeks rules for relationships between humans and robots."),
        ("SPORT", (0, 128, 128), "Chess: Gukesh trails Sindarov 2.5-4.5 after a Game 7 draw in Geneva."),
        ("SPORT", (0, 128, 128), "Football: Haaland hits a milestone as Man City win; Arsenal's lead is cut."),
    ]
    cell_w, cell_h = 314, 40
    sy = gy + 34
    for i, (tag, color, txt) in enumerate(shorts):
        row, col = divmod(i, 3)
        x0 = mx + col * (cell_w + gap)
        y0 = sy + row * cell_h
        d.ellipse([x0, y0 + 4, x0 + 9, y0 + 13], fill=color)
        draw_wrapped(d, x0 + 15, y0, txt, font(SANS, 12), cell_w - 15,
                     INK, 15)

    # ---------- timeline strip ----------
    ty = 928
    d.rectangle([mx, ty, mx + cw, ty + 46], fill=NAVY)
    d.text((mx + 12, ty + 13), "THE WEEK SO FAR", font=font(SANS_B, 13),
           fill=(255, 214, 64))
    tl = ("1 DEC  Buffett, 96  •  2 DEC  24 killed in Ukraine  •  "
          "3 DEC  Kim in Beijing  •  4 DEC  Kyiv mourns  ★ TODAY")
    d.text((mx + 168, ty + 14), tl, font=font(SANS, 11.5), fill=LIGHT)

    # ---------- footer ----------
    fy = 984
    d.text((mx, fy), "28 stories  ·  6 regions  ·  All events reported Friday, 4 December 2026",
           font=font(SANS_B, 12), fill=INK)
    d.text((mx, fy + 18), "Sources: AP, Reuters, AFP via SCMP and Qatar Tribune; UN; national wires. "
           "Deaths in the timeline are dated 1-2 Dec, not 4 Dec.",
           font=font(SANS, 11), fill=GREY)

    img.save("/home/hatch/workspace/makefun/news-image-20261204/entry.png",
             optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
