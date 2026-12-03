#!/usr/bin/env python3
"""Draw the front page for 3 December 2026: one image, six world stories.

Pure Pillow + DejaVu (system fonts). Run: python3 draw_news.py entry.png
Output: 1024x1024 PNG, well under 1 MiB.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
LIGHT = (232, 226, 210)
BLUE = (31, 78, 121)
GREEN = (34, 96, 58)
ORANGE = (214, 106, 24)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 17)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 24


def headline(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def panel_box(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 4], fill=NAVY)


# ---------------------------------------------------------------- icons
def icon_train(draw, x, y, s):
    # armoured train, flat green, on tracks
    draw.rectangle([x, y, x + 3 * s, y + int(1.5 * s)], fill=(46, 90, 52))
    draw.rectangle([x, y, x + 3 * s, y + int(0.35 * s)], fill=(28, 60, 34))
    for i in range(4):
        wx = x + int(0.25 * s) + i * int(0.7 * s)
        draw.rectangle([wx, y + int(0.55 * s), wx + int(0.45 * s),
                        y + int(1.05 * s)], fill=(240, 230, 180))
    for i in range(5):
        cx = x + int(0.3 * s) + i * int(0.6 * s)
        draw.ellipse([cx, y + int(1.55 * s), cx + int(0.34 * s),
                      y + int(1.89 * s)], fill=INK)
    draw.line([(x - 10, y + int(2.05 * s)), (x + 3 * s + 10, y + int(2.05 * s))],
              fill=INK, width=4)
    draw.line([(x - 10, y + int(2.2 * s)), (x + 3 * s + 10, y + int(2.2 * s))],
              fill=INK, width=4)


def icon_hall(draw, x, y, s):
    # Great Hall: pediment + columns, red flags
    draw.polygon([(x, y), (x + 3 * s, y), (x + int(1.5 * s), y - int(0.7 * s))],
                 fill=RED)
    draw.rectangle([x, y, x + 3 * s, y + int(0.25 * s)], fill=NAVY)
    for i in range(5):
        cx = x + int(0.2 * s) + i * int(0.55 * s)
        draw.rectangle([cx, y + int(0.25 * s), cx + int(0.28 * s),
                        y + int(1.5 * s)], fill=(250, 246, 236))
    draw.rectangle([x, y + int(1.5 * s), x + 3 * s, y + int(1.7 * s)], fill=NAVY)
    for fx in (x - int(0.5 * s), x + 3 * s + int(0.2 * s)):
        draw.line([(fx, y - int(0.7 * s)), (fx, y + int(1.7 * s))],
                  fill=INK, width=3)
        draw.polygon([(fx, y - int(0.7 * s)), (fx + int(0.45 * s), y - int(0.5 * s)),
                      (fx, y - int(0.3 * s))], fill=RED)


def icon_drones(draw, x, y, s):
    # skyline + drones + burst
    base = y + int(1.6 * s)
    heights = [1.0, 1.4, 0.8, 1.6, 1.1]
    for i, hh in enumerate(heights):
        bx = x + i * int(0.62 * s)
        draw.rectangle([bx, base - int(hh * s), bx + int(0.5 * s), base],
                       fill=(52, 52, 52))
    for dx, dy in [(0.3, 0.1), (1.6, -0.3), (2.6, 0.25)]:
        cx, cy = x + dx * s, y + dy * s
        draw.line([(cx - 12, cy), (cx + 12, cy)], fill=INK, width=3)
        draw.line([(cx, cy - 12), (cx, cy + 12)], fill=INK, width=3)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    bx, by = x + int(1.5 * s), y + int(1.1 * s)
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 8, 26
        x1 = bx + r1 * math.cos(math.radians(ang))
        y1 = by + r1 * math.sin(math.radians(ang))
        x2 = bx + r2 * math.cos(math.radians(ang))
        y2 = by + r2 * math.sin(math.radians(ang))
        draw.line([(x1, y1), (x2, y2)], fill=ORANGE, width=5)
    draw.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=ORANGE)


def icon_coin_film(draw, x, y, s):
    # coin with $ + film strip
    cx, cy, r = x + int(0.7 * s), y + int(0.7 * s), int(0.65 * s)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=INK, width=3)
    draw.text((cx - 13, cy - 24), "$", font=font(SANS_B, 40), fill=INK)
    fx = x + int(1.7 * s)
    draw.rectangle([fx, y, fx + int(1.2 * s), y + int(1.4 * s)], fill=INK)
    for i in range(3):
        fy = y + int(0.15 * s) + i * int(0.45 * s)
        draw.rectangle([fx + 6, fy, fx + int(1.2 * s) - 6, fy + int(0.28 * s)],
                       fill=(240, 230, 180))
    draw.rectangle([fx + int(1.2 * s), y + int(0.5 * s), fx + int(1.5 * s),
                    y + int(0.9 * s)], fill=RED)


def icon_bulldozer(draw, x, y, s):
    draw.rectangle([x, y + int(0.5 * s), x + int(1.6 * s), y + int(1.1 * s)],
                   fill=(214, 160, 24))
    draw.rectangle([x + int(1.0 * s), y, x + int(1.6 * s), y + int(0.55 * s)],
                   fill=(214, 160, 24))
    draw.rectangle([x + int(1.1 * s), y + int(0.12 * s), x + int(1.5 * s),
                    y + int(0.45 * s)], fill=(180, 220, 235))
    draw.rectangle([x + int(1.6 * s), y + int(0.35 * s), x + int(2.2 * s),
                    y + int(1.05 * s)], fill=(120, 120, 120))
    draw.rectangle([x, y + int(1.15 * s), x + int(1.6 * s), y + int(1.55 * s)],
                   fill=INK)
    hx = x + int(2.5 * s)
    draw.polygon([(hx, y + int(1.4 * s)), (hx + int(0.6 * s), y + int(0.6 * s)),
                  (hx + int(0.6 * s), y + int(1.4 * s))], outline=INK, width=3)


def icon_car(draw, x, y, s):
    draw.rectangle([x, y + int(0.6 * s), x + int(2.6 * s), y + int(1.2 * s)],
                   fill=(31, 78, 121))
    draw.polygon([(x + int(0.4 * s), y + int(0.6 * s)),
                  (x + int(0.8 * s), y),
                  (x + int(1.8 * s), y),
                  (x + int(2.2 * s), y + int(0.6 * s))], fill=(31, 78, 121))
    draw.rectangle([x + int(0.9 * s), y + int(0.12 * s), x + int(1.7 * s),
                    y + int(0.55 * s)], fill=(180, 220, 235))
    for cx in (x + int(0.5 * s), x + int(2.1 * s)):
        draw.ellipse([cx, y + int(1.15 * s), cx + int(0.4 * s), y + int(1.55 * s)],
                     fill=INK)
    bx, by = x + int(2.9 * s), y + int(0.2 * s)
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 5, 18
        x1 = bx + r1 * math.cos(math.radians(ang))
        y1 = by + r1 * math.sin(math.radians(ang))
        x2 = bx + r2 * math.cos(math.radians(ang))
        y2 = by + r2 * math.sin(math.radians(ang))
        draw.line([(x1, y1), (x2, y2)], fill=RED, width=4)


def icon_chip_oil(draw, x, y, s):
    draw.rectangle([x, y, x + int(1.3 * s), y + int(1.3 * s)], fill=INK)
    draw.rectangle([x + int(0.3 * s), y + int(0.3 * s), x + int(1.0 * s),
                    y + int(1.0 * s)], fill=(90, 200, 120))
    for i in range(3):
        draw.line([(x + int(0.25 * s) + i * int(0.4 * s), y - 8),
                   (x + int(0.25 * s) + i * int(0.4 * s), y)], fill=INK, width=4)
        draw.line([(x + int(0.25 * s) + i * int(0.4 * s), y + int(1.3 * s)),
                   (x + int(0.25 * s) + i * int(0.4 * s), y + int(1.3 * s) + 8)],
                  fill=INK, width=4)
    bx = x + int(1.8 * s)
    draw.rectangle([bx, y + int(0.2 * s), bx + int(0.9 * s), y + int(1.3 * s)],
                   fill=INK)
    draw.ellipse([bx + int(0.15 * s), y + int(0.3 * s), bx + int(0.75 * s),
                  y + int(0.75 * s)], fill=(240, 230, 180))
    draw.ellipse([bx + int(0.3 * s), y + int(0.85 * s), bx + int(0.6 * s),
                  y + int(1.15 * s)], fill=(240, 230, 180))


# ---------------------------------------------------------------- page
def main(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin

    # masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    _ts = 58
    while d.textlength("THE WORLD IN ONE PICTURE", font=font(SERIF, _ts)) > W - 2 * m and _ts > 30:
        _ts -= 2
    d.text((m, 14), "THE WORLD IN ONE PICTURE", font=font(SERIF, _ts), fill=(250, 246, 236))
    d.text((m, 88), "THURSDAY, 3 DECEMBER 2026", font=font(SANS_B, 26), fill=GOLD)
    d.text((m, 120), "Six stories that defined the day  \u00b7  from Beijing to Kyiv, Lima to London",
           font=font(SANS, 19), fill=(220, 220, 220))
    rule(d, 0, 148, W, RED, 5)

    # ---- hero: Kim in Beijing
    hy, hh = 164, 330
    panel_box(d, m, hy, W - 2 * m, hh)
    d.rectangle([m, hy, m + 470, hy + hh], fill=(214, 226, 232))
    icon_train(d, m + 52, hy + 62, 52)
    icon_hall(d, m + 62, hy + 235, 52)
    d.text((m + 18, hy + 14), "BEIJING  \u00b7  THE ARMOURED TRAIN GOES HOME",
           font=font(SANS_B, 17), fill=NAVY)
    tx = m + 490
    y = kicker(d, tx, hy + 16, "China  \u00b7  North Korea")
    y = headline(d, tx, y, "Kim's Beijing finale",
                 font(SERIF, 40), W - 2 * m - 490 - 18, 46)
    y += 6
    y = para(d, tx, y,
             "Kim Jong Un wraps up his first state visit to China \u2014 the "
             "first by a North Korean leader since 1982 \u2014 and heads home "
             "after two days of talks and tea with Xi Jinping.",
             font(SANS, 21), W - 2 * m - 490 - 18, 28)
    y += 6
    y = para(d, tx, y,
             "Xi pledges \u201cunwavering support\u201d as the two leaders "
             "deepen ties, weeks after Xi hosted Trump and Putin.",
             font(SANS, 21), W - 2 * m - 490 - 18, 28)

    # ---- middle row: Kyiv + two giants
    my, mh = 510, 232
    mw = (W - 2 * m - 16) // 2
    # Kyiv
    panel_box(d, m, my, mw, mh)
    y = kicker(d, m + 16, my + 14, "Ukraine  \u00b7  War")
    y = headline(d, m + 16, y, "Kyiv under fire", font(SERIF, 30), mw - 32, 36)
    y = para(d, m + 16, y,
             "Russia's daytime drone assault kills 10 and wounds 107. Putin "
             "then spends five hours with Trump's envoys on a peace outline.",
             font(SANS, 18), mw - 32, 24)
    icon_drones(d, m + mw - 150, my + mh - 78, 34)
    # Giants
    gx = m + mw + 16
    panel_box(d, gx, my, mw, mh)
    y = kicker(d, gx + 16, my + 14, "Obituaries  \u00b7  died 1 December")
    y = headline(d, gx + 16, y, "Two giants gone", font(SERIF, 30), mw - 32, 36)
    y = para(d, gx + 16, y,
             "The world mourns Warren Buffett, 96, the \u201cOracle of "
             "Omaha\u201d, and Sir Michael Caine, 93, screen legend of Alfie "
             "and Batman. Tributes pour in.",
             font(SANS, 18), mw - 32, 24)
    icon_coin_film(d, gx + mw - 158, my + mh - 72, 34)

    # ---- bottom row: three panels
    by, bh = 758, 168
    bw = (W - 2 * m - 32) // 3
    panels = [
        ("West Bank", "Settler outposts razed",
         "Israeli troops demolish six settler outposts in a rare crackdown "
         "on settler attacks against Palestinians.", icon_bulldozer),
        ("Peru", "Candidate shot, survives",
         "Presidential hopeful Rafael Belaunde is shot at in Lima as a "
         "gunman on a motorbike opens fire on his car.", icon_car),
        ("Markets", "Chips and crude climb",
         "Nvidia chief Jensen Huang faces Congress over AI chips reaching "
         "China. Brent crude tops $96 a barrel.", icon_chip_oil),
    ]
    for i, (kick, head, body, icon) in enumerate(panels):
        x = m + i * (bw + 16)
        panel_box(d, x, by, bw, bh)
        y = kicker(d, x + 14, by + 12, kick)
        icon(d, x + bw - 84, by + 6, 20)
        y = headline(d, x + 14, y, head, font(SERIF, 24), bw - 28, 28)
        para(d, x + 14, y, body, font(SANS, 15), bw - 28, 20)

    # ---- ticker
    ty = 942
    d.rectangle([0, ty, W, ty + 44], fill=INK)
    tick = ("GERMANY plans \u20ac6.7bn space defence package \u00b7 INDIA passes "
            "Delimitation Bill: 850 seats \u00b7 TRUMP clears "
            "Syria for US military aid \u00b7 OXFORD word of the year: "
            "\u201cslopaganda\u201d")
    _tf = 15
    while d.textlength(tick, font=font(SANS_B, _tf)) > W - 2 * m and " \u00b7 " in tick:
        tick = tick.rsplit(" \u00b7 ", 1)[0]
    d.text((m, ty + 10), tick, font=font(SANS_B, _tf), fill=(250, 246, 236))

    # ---- footer
    d.text((m, 996), "Sources: Reuters, CNN, WSJ, Berkshire Hathaway, Deadline  \u00b7  "
                     "All events of 3 December 2026 unless dated",
           font=font(SANS, 13), fill=GREY)

    img.save(out_path, "PNG", optimize=True)
    print("wrote", out_path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
