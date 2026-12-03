#!/usr/bin/env python3
"""Render the 3 December 2026 world-news poster (1024x1024 PNG).

Deterministic: fixed fonts, fixed data, no network, no randomness.
Run: python3 render.py  -> writes news-image.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (20, 20, 20)
GREY = (90, 88, 82)
RED = (169, 28, 28)
RULE = (20, 20, 20)
LIGHT_RULE = (200, 196, 186)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# (region, headline, deck)
STORIES = [
    ("ASIA", "Kim Jong Un makes first state visit to China",
     "North Korea's leader arrives in Beijing on his first state visit."),
    ("EUROPE", "Putin and Trump envoy talk Ukraine for five hours",
     "Five hours of talks in Moscow as Washington pushes for a deal to end the war."),
    ("EUROPE", "Russian drones hit Kyiv; German embassy damaged",
     "Overnight strikes damage the German embassy and the National Opera House."),
    ("GLOBAL", "Pentagon confirms China tested a space weapon in October",
     "The US Defense Department says the October test targeted satellites in orbit."),
    ("AMERICAS", "Trump threatens strikes on drug states; vote set on Venezuela",
     "Washington weighs military action as Congress prepares a vote on Venezuela."),
    ("AMERICAS", "US halts all immigration applications from 19 countries",
     "The freeze covers every immigration application from the 19 listed countries."),
    ("AMERICAS", "Warren Buffett dies at 96",
     "The Berkshire Hathaway chief and investing legend was 96."),
    ("ASIA", "Sumatra floods kill 770; 463 missing in Indonesia",
     "Floods and landslides sweep Sumatra; rescue teams search for the missing."),
    ("GLOBAL", "November warming first tops 2\u00b0C above pre-industrial levels",
     "Last month was the first on record more than 2\u00b0C warmer than before industry."),
    ("CHINA", "Chinese cuisine joins UNESCO heritage list",
     "UNESCO lists Chinese cuisine; visa-free access for 49 nations runs to end of 2028."),
]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 40  # margin

    # ---- Masthead ----
    f_mast = font(SERIF_B, 58)
    d.text((mx, 34), "THE WORLD", font=f_mast, fill=INK)
    f_sub = font(SANS_B, 20)
    d.text((mx, 104), "IN ONE PAGE", font=f_sub, fill=RED)
    f_date = font(SANS, 19)
    date_txt = "Thursday, 3 December 2026"
    dw = d.textlength(date_txt, font=f_date)
    d.text((W - mx - dw, 108), date_txt, font=f_date, fill=GREY)
    d.line([(mx, 148), (W - mx, 148)], fill=RULE, width=3)
    d.line([(mx, 154), (W - mx, 154)], fill=RULE, width=1)

    # ---- Lead story (Kim) ----
    region, headline, deck = STORIES[0]
    y = 172
    f_tag = font(SANS_B, 15)
    d.text((mx, y), region, font=f_tag, fill=RED)
    f_lead = font(SANS_B, 33)
    lines = wrap(d, headline, f_lead, W - 2 * mx)
    y += 26
    for ln in lines:
        d.text((mx, y), ln, font=f_lead, fill=INK)
        y += 40
    f_deck = font(SANS, 18)
    for ln in wrap(d, deck, f_deck, W - 2 * mx):
        d.text((mx, y), ln, font=f_deck, fill=GREY)
        y += 25
    y += 12
    d.line([(mx, y), (W - mx, y)], fill=LIGHT_RULE, width=1)

    # ---- Grid: stories 2..10 (3 x 3) ----
    cols, rows = 3, 3
    gap = 24
    cell_w = (W - 2 * mx - (cols - 1) * gap) // cols
    grid_top = y + 18
    grid_bottom = 908
    cell_h = (grid_bottom - grid_top) // rows
    f_cell_tag = font(SANS_B, 13)
    f_cell_head = font(SANS_B, 19)
    f_cell_deck = font(SANS, 14)
    idx = 1
    for r in range(rows):
        for c in range(cols):
            x0 = mx + c * (cell_w + gap)
            y0 = grid_top + r * cell_h
            region, headline, deck = STORIES[idx]
            idx += 1
            cy = y0
            d.text((x0, cy), region, font=f_cell_tag, fill=RED)
            cy += 22
            for ln in wrap(d, headline, f_cell_head, cell_w)[:3]:
                d.text((x0, cy), ln, font=f_cell_head, fill=INK)
                cy += 24
            cy += 4
            for ln in wrap(d, deck, f_cell_deck, cell_w)[:3]:
                d.text((x0, cy), ln, font=f_cell_deck, fill=GREY)
                cy += 19
            # vertical divider between columns
            if c < cols - 1:
                d.line([(x0 + cell_w + gap // 2, y0 + 4),
                        (x0 + cell_w + gap // 2, y0 + cell_h - 14)],
                       fill=LIGHT_RULE, width=1)
        # horizontal divider between rows
        if r < rows - 1:
            dy = grid_top + (r + 1) * cell_h - 8
            d.line([(mx, dy), (W - mx, dy)], fill=LIGHT_RULE, width=1)

    # ---- By the numbers ----
    y = 922
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    f_num = font(SANS_B, 15)
    nums = "770 dead in Sumatra  \u00b7  463 missing  \u00b7  5 hrs of talks  \u00b7  19-country visa freeze  \u00b7  Buffett dies at 96  \u00b7  2\u00b0C record"
    d.text((mx, y + 12), nums, font=f_num, fill=INK)
    f_foot = font(SANS, 13)
    d.text((mx, y + 38), "Ten stories, one page \u2014 the whole day, 3 December 2026.",
           font=f_foot, fill=GREY)

    img.save("news-image.png", optimize=True)
    print("wrote news-image.png", img.size)

if __name__ == "__main__":
    main()
