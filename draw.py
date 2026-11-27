#!/usr/bin/env python3
"""Build-time drawing script for the News Image 27 Nov 2026 entry.

Draws the 1024x1024 front page (entry.png) with PIL. Deterministic:
no timestamps, no randomness, no network. Run: python3 draw.py
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
GOLD = (201, 162, 39)
LIGHT = (233, 227, 214)
GREY = (90, 90, 96)
BLUE = (31, 78, 150)
ORANGE = (214, 110, 30)
GREEN = (34, 120, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width; returns list of lines."""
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


def draw_wrapped(draw, xy, text, fnt, width, fill=INK, spacing=3):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def star(draw, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top red bar + nameplate ----
    d.rectangle([0, 0, W, 10], fill=RED)
    d.text((512, 26), "THE WORLD", font=font(SERIF, 66),
           fill=NAVY, anchor="ma")
    d.text((512, 102), "FRIDAY 27 NOVEMBER 2026  ·  ONE DAY, ONE FRONT PAGE",
           font=font(SANS_B, 17), fill=RED, anchor="ma")
    d.line([24, 130, 1000, 130], fill=NAVY, width=3)

    # ---- kicker band ----
    d.rectangle([0, 138, W, 164], fill=NAVY)
    d.text((512, 144), "23 STORIES  ·  6 REGIONS  ·  EVERY STORY HAPPENED OR WAS FIRST REPORTED TODAY",
           font=font(SANS_B, 15), fill=(255, 255, 255), anchor="ma")

    # ---- lead cards: 2 cols x 3 rows ----
    leads = [
        ("NEW ZEALAND DECIDES", TEAL, "ballot",
         "Final count out today, 2pm: ~400,000 special votes decide a "
         "knife-edge parliament. The coalition holds 67 of 131 seats — 66 "
         "to govern — and four seats could still flip."),
        ("EU SUMMIT, DAY TWO", BLUE, "stars",
         "Leaders meet in Brussels for day two: money for Ukraine in 2027 "
         "and the 2028–34 budget. No deal yet — the gap on both is still wide."),
        ("CHESS: GAME 4 TODAY", (90, 60, 20), "chess",
         "Gukesh v Sindarov, Geneva, 3pm CET. The match is 1–1 after "
         "Game 3's marathon draw — neither champion has blinked yet."),
        ("BLACK FRIDAY", ORANGE, "tag",
         "The sales are on — but watch the price: one in three retailers "
         "raised prices first, and half of tracked goods were as cheap "
         "before. US markets trade a half day."),
        ("TEHRAN BLAMES KYIV", RED, "flags",
         "Iran, denying any role in Thursday's Kuwait drone strike, "
         "accuses Zelenskyy of staging a 'false flag' to win Trump's "
         "attention. Kyiv has not replied."),
        ("THE STORM ROLLS ON", (60, 80, 110), "storm",
         "Thanksgiving's nor'easter rages into Friday: 500,000+ homes and "
         "businesses without power, hundreds of flights cancelled, "
         "flood warnings on the coast."),
    ]
    card_w, card_h = 496, 128
    x0, y0, gx, gy = 16, 174, 16, 10
    f_head = font(SANS_B, 19)
    f_body = font(SANS, 13)
    for i, (head, col, art, body) in enumerate(leads):
        cx = x0 + (i % 2) * (card_w + gx)
        cy = y0 + (i // 2) * (card_h + gy)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=(255, 255, 255),
                    outline=(200, 195, 180), width=1)
        # illustration panel
        d.rectangle([cx, cy, cx + 118, cy + card_h], fill=col)
        ix, iy = cx, cy
        if art == "ballot":
            d.rectangle([ix + 28, iy + 62, ix + 90, iy + 112], fill=(255, 255, 255))
            d.rectangle([ix + 28, iy + 62, ix + 90, iy + 74], fill=RED)
            d.polygon([(ix + 48, iy + 30), (ix + 70, iy + 30), (ix + 62, iy + 58),
                       (ix + 56, iy + 58)], fill=(255, 255, 255))
            d.line([ix + 40, iy + 92, ix + 52, iy + 104, ix + 78, iy + 80],
                   fill=TEAL, width=5)
        elif art == "stars":
            import math
            for k in range(8):
                ang = -math.pi / 2 + k * math.pi / 4
                star(d, ix + 59 + 34 * math.cos(ang), iy + 64 + 34 * math.sin(ang),
                     7, GOLD)
        elif art == "chess":
            s = 15
            for r in range(4):
                for c in range(4):
                    if (r + c) % 2 == 0:
                        d.rectangle([ix + 29 + c * s, iy + 34 + r * s,
                                     ix + 29 + (c + 1) * s, iy + 34 + (r + 1) * s],
                                    fill=(255, 255, 255))
            d.ellipse([ix + 33, iy + 38, ix + 55, iy + 60], fill=(255, 255, 255))
            d.ellipse([ix + 63, iy + 68, ix + 85, iy + 90], fill=(20, 20, 24),
                      outline=(255, 255, 255))
            d.text((ix + 59, iy + 8), "1–1", font=font(SANS_B, 16),
                   fill=(255, 255, 255), anchor="ma")
        elif art == "tag":
            d.polygon([(ix + 30, iy + 40), (ix + 88, iy + 40), (ix + 88, iy + 88),
                       (ix + 59, iy + 112), (ix + 30, iy + 88)], fill=(255, 255, 255))
            d.ellipse([ix + 52, iy + 48, ix + 66, iy + 62], fill=ORANGE)
            d.text((ix + 59, iy + 66), "%", font=font(SANS_B, 26),
                   fill=ORANGE, anchor="ma")
        elif art == "flags":
            d.rectangle([ix + 24, iy + 34, ix + 94, iy + 62], fill=(0, 120, 80))
            d.rectangle([ix + 24, iy + 62, ix + 94, iy + 90], fill=(255, 255, 255))
            d.rectangle([ix + 24, iy + 90, ix + 94, iy + 112], fill=RED)
            d.rectangle([ix + 24, iy + 34, ix + 94, iy + 62], outline=(255, 255, 255))
            d.text((ix + 59, iy + 66), "?", font=font(SANS_B, 30),
                   fill=NAVY, anchor="ma")
        elif art == "storm":
            d.ellipse([ix + 28, iy + 40, ix + 62, iy + 70], fill=(230, 235, 240))
            d.ellipse([ix + 52, iy + 34, ix + 90, iy + 70], fill=(230, 235, 240))
            d.rectangle([ix + 28, iy + 58, ix + 90, iy + 72], fill=(230, 235, 240))
            d.polygon([(ix + 58, iy + 72), (ix + 46, iy + 100), (ix + 60, iy + 100),
                       (ix + 52, iy + 118)], fill=GOLD)
            for lx in (38, 58, 78):
                d.line([ix + lx, iy + 84, ix + lx - 4, iy + 100], fill=(180, 200, 220),
                       width=3)
        # headline + body
        tx = cx + 130
        d.text((tx, cy + 8), head, font=f_head, fill=col)
        draw_wrapped(d, (tx, cy + 34), body, f_body, card_w - 142)

    # ---- big numbers strip ----
    nums = [("400,000", "special votes counted in NZ"),
            ("67 / 131", "seats: coalition's slim hold"),
            ("500,000+", "without power in the storm"),
            ("80,000,000", "Thanksgiving travellers"),
            ("15:00 CET", "chess Game 4 starts")]
    ny = 584
    bw = 196
    for i, (n, lab) in enumerate(nums):
        bx = 16 + i * (bw + 6)
        d.rectangle([bx, ny, bx + bw, ny + 52], fill=LIGHT,
                    outline=(200, 195, 180))
        d.text((bx + bw // 2, ny + 5), n, font=font(SANS_B, 20), fill=RED,
               anchor="ma")
        d.text((bx + bw // 2, ny + 30), lab, font=font(SANS, 11), fill=GREY,
               anchor="ma")

    # ---- numbered briefs, two columns ----
    briefs = [
        ("7", "CRICKET — New Zealand v India, 2nd Test starts 11am in Christchurch."),
        ("8", "CRICKET — India A face Sri Lanka A in the Asia Cup Rising Stars semi in Doha."),
        ("9", "RUGBY — Geordie Barrett captains the All Blacks for the first time, Sunday v England."),
        ("10", "NEW ZEALAND — A new school English curriculum is on hold until a government forms."),
        ("11", "NEW ZEALAND — Driver-licence test waits reach 80 days in places."),
        ("12", "INDIA — Railways opens bookings for the Saryu–Kamala Express, Ayodhya to Janakpur."),
        ("13", "INDIA — JEE Main 2027 correction window opens today, to 29 Nov."),
        ("14", "USA — Trump to visit Arizona on 4 Dec for a TSMC chip-plant groundbreaking."),
        ("15", "CHINA — Border areas with India 'generally stable', Beijing says."),
        ("16", "USA — Thanksgiving return: ~80m on the move; hundreds of flights axed."),
        ("17", "USA — A second storm hits the Pacific Northwest with wind and rain."),
        ("18", "IN FRIDAY'S PAPERS — Kenya: census shows schools short of facilities; banks earn Sh267bn."),
        ("19", "IN FRIDAY'S PAPERS — Tanzania: Samia reshuffles cabinet; Uganda: big projects tax-free."),
        ("20", "IN FRIDAY'S PAPERS — Manila: PH first in ASEAN to join Tokyo Convention; Dubai: Dh56.5bn airport deals."),
    ]
    by = 644
    d.text((16, by), "THE REST OF THE DAY", font=font(SANS_B, 16), fill=NAVY)
    d.line([16, by + 24, 1008, by + 24], fill=RED, width=2)
    f_br = font(SANS, 11)
    f_num = font(SANS_B, 13)
    col_w = 496
    for i, (num, txt) in enumerate(briefs):
        col = i % 2
        row = i // 2
        bx = 16 + col * (col_w + 16)
        byy = by + 32 + row * 30
        d.text((bx, byy), num, font=f_num, fill=RED)
        lines = wrap(d, txt, f_br, col_w - 30)
        ly = byy + 1
        for ln in lines[:2]:
            d.text((bx + 26, ly), ln, font=f_br, fill=INK)
            ly += 14

    # ---- map strip + DATE CHECK box ----
    my = 890
    d.text((16, my), "WHERE IT HAPPENED", font=font(SANS_B, 14), fill=NAVY)
    d.rectangle([16, my + 22, 600, my + 74], fill=(225, 232, 238),
                outline=(200, 195, 180))
    # crude continents: blobs
    blobs = [(50, 926, 140, 30), (110, 950, 55, 16), (290, 922, 85, 30),
             (320, 946, 50, 16), (410, 920, 115, 30), (520, 946, 45, 14)]
    for (bx, byy, bw2, bh) in blobs:
        d.ellipse([bx, byy, bx + bw2, byy + bh], fill=(190, 200, 190))
    pins = [("New York", 100, 930), ("Brussels", 305, 924),
            ("Geneva", 338, 936), ("Tehran", 408, 920),
            ("Dubai", 445, 932), ("Nairobi", 330, 952),
            ("Wellington", 555, 955)]
    f_pin = font(SANS_B, 10)
    for name, px, py in pins:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=(255, 255, 255))
        if name == "Wellington":
            d.text((px - 6, py - 6), name, font=f_pin, fill=INK, anchor="ra")
        else:
            d.text((px + 6, py - 6), name, font=f_pin, fill=INK)

    # DATE CHECK box
    dx = 632
    d.rectangle([dx, my, 1008, my + 74], fill=(255, 255, 255),
                outline=RED, width=2)
    d.text((dx + 10, my + 5), "DATE CHECK — NOT TODAY, LEFT OUT:",
           font=font(SANS_B, 12), fill=RED)
    f_dc = font(SANS, 11)
    dc_lines = [
        "Kuwait strike, Gaza strikes, BOK hike, Depardieu,",
        "Ibiza tanker, Bangkok fire, Musk's SpaceX shares,",
        "Kim, Ebola 12,000, UK migration, Macy's, Tamil Nadu — 25–26 Nov.",
    ]
    ly = my + 24
    for ln in dc_lines:
        d.text((dx + 10, ly), ln, font=f_dc, fill=INK)
        ly += 14

    # ---- timeline strip ----
    ty = 970
    d.rectangle([0, ty, W, ty + 24], fill=NAVY)
    d.text((512, ty + 3),
           "TODAY'S CLOCK  ·  11:00 NZDT Christchurch Test  ·  14:00 NZDT NZ count  ·  "
           "15:00 CET Chess Game 4  ·  13:00 ET US markets close early",
           font=font(SANS_B, 12), fill=(255, 255, 255), anchor="ma")

    # ---- footer ----
    d.text((512, 1000),
           "Sources: Reuters, BBC, NZ Herald, Fox News, Newstalk ZB, ThePrint, Khaleej Times, Manila Bulletin — "
           "all stories dated Friday 27 November 2026.",
           font=font(SANS, 10), fill=GREY, anchor="ma")

    img.save(OUT, optimize=True)
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
