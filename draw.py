#!/usr/bin/env python3
"""Draw the 27 November 2026 world news image (1024x1024).

Fresh build for make.fun news-image-20261127. Story base is the verified
research pack ~/workspace/makefun/support/news-20261127-stories.md (55
stories, 27 Nov 2026, cross-checked digests); this image uses 53 of them
(5 heroes + 48 grid). See stories-27nov.md for the reconciliation notes.
Run: python3 draw.py  ->  writes entry.png (and entry-300.png, 300px check).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 241, 227)
INK = (25, 23, 19)
MUTED = (107, 99, 85)
RED = (179, 38, 30)
WHITE = (255, 255, 255)
CARD = (255, 253, 247)
RULE = (25, 23, 19)

REGION_COLORS = {
    "EUROPE": (29, 78, 216),
    "MIDDLE EAST": (180, 83, 9),
    "ASIA": (14, 116, 144),
    "AFRICA": (21, 128, 61),
    "AMERICAS": (124, 58, 237),
    "OCEANIA": (190, 24, 93),
    "WORLD": (71, 85, 105),
}

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, sizes, max_w, max_lines=2):
    for s in sizes:
        f = font(FONT_B, s)
        ls = wrap(text, f, max_w)
        if len(ls) <= max_lines:
            return f, ls
    f = font(FONT_B, sizes[-1])
    return f, wrap(text, f, max_w)[:max_lines]


def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def bolt(d, x, y, s, fill):
    pts = [(x + 0.55 * s, y), (x + 0.15 * s, y + 0.55 * s),
           (x + 0.45 * s, y + 0.55 * s), (x + 0.35 * s, y + s),
           (x + 0.85 * s, y + 0.42 * s), (x + 0.55 * s, y + 0.42 * s)]
    d.polygon(pts, fill=fill)


def cloud(d, x, y, s, fill):
    d.ellipse([x, y + 0.25 * s, x + 0.5 * s, y + 0.65 * s], fill=fill)
    d.ellipse([x + 0.3 * s, y, x + 0.8 * s, y + 0.55 * s], fill=fill)
    d.ellipse([x + 0.6 * s, y + 0.25 * s, x + s, y + 0.65 * s], fill=fill)
    d.rectangle([x + 0.05 * s, y + 0.45 * s, x + 0.95 * s, y + 0.65 * s], fill=fill)


def icon_eu(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=(29, 78, 216))
    cx, cy, r = x + s / 2, y + s / 2, s * 0.32
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        star(d, cx + r * math.cos(a), cy + r * math.sin(a), s * 0.055, (250, 204, 21))


def icon_tanker(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=(14, 116, 144))
    d.polygon([(x + 0.08 * s, y + 0.62 * s), (x + 0.92 * s, y + 0.62 * s),
               (x + 0.82 * s, y + 0.78 * s), (x + 0.18 * s, y + 0.78 * s)],
              fill=(25, 23, 19))
    for i, c in enumerate([(179, 38, 30), (250, 204, 21), (255, 255, 255)]):
        d.rectangle([x + (0.2 + i * 0.22) * s, y + 0.42 * s,
                     x + (0.38 + i * 0.22) * s, y + 0.6 * s], fill=c)
    for i in range(3):
        d.arc([x + (0.05 + i * 0.3) * s, y + 0.78 * s,
               x + (0.35 + i * 0.3) * s, y + 0.98 * s],
              start=0, end=180, fill=(255, 255, 255), width=3)


def icon_grid(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=(25, 23, 19))
    d.line([x + 0.2 * s, y + 0.85 * s, x + 0.35 * s, y + 0.25 * s,
            x + 0.5 * s, y + 0.85 * s, x + 0.65 * s, y + 0.25 * s,
            x + 0.8 * s, y + 0.85 * s], fill=(250, 204, 21), width=3)
    d.line([x + 0.15 * s, y + 0.45 * s, x + 0.85 * s, y + 0.45 * s],
           fill=(250, 204, 21), width=3)
    bolt(d, x + 0.42 * s, y + 0.08 * s, s * 0.3, (250, 204, 21))


def icon_ballot(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=(190, 24, 93))
    d.rectangle([x + 0.2 * s, y + 0.45 * s, x + 0.8 * s, y + 0.85 * s],
                fill=(255, 255, 255))
    d.rectangle([x + 0.35 * s, y + 0.38 * s, x + 0.65 * s, y + 0.45 * s],
                fill=(255, 255, 255))
    d.line([x + 0.3 * s, y + 0.6 * s, x + 0.45 * s, y + 0.75 * s,
            x + 0.72 * s, y + 0.5 * s], fill=(21, 128, 61), width=4)


def icon_quote(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=(29, 78, 216))
    d.rounded_rectangle([x + 0.14 * s, y + 0.16 * s, x + 0.86 * s, y + 0.68 * s],
                        radius=6, fill=WHITE)
    d.polygon([(x + 0.28 * s, y + 0.68 * s), (x + 0.28 * s, y + 0.86 * s),
               (x + 0.48 * s, y + 0.68 * s)], fill=WHITE)
    for yy in (0.28, 0.44):
        d.rectangle([x + 0.26 * s, y + yy * s, x + 0.74 * s,
                     y + (yy + 0.08) * s], fill=(29, 78, 216))


def icon_drone(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=(180, 83, 9))
    cx, cy = x + s / 2, y + s / 2
    for dx, dy in [(-0.28, -0.22), (0.28, -0.22),
                   (-0.28, 0.22), (0.28, 0.22)]:
        rx, ry = cx + dx * s, cy + dy * s
        d.ellipse([rx - 0.13 * s, ry - 0.04 * s,
                   rx + 0.13 * s, ry + 0.04 * s], fill=WHITE)
        d.line([rx, ry, cx + dx * s * 0.55, cy + dy * s * 0.55],
               fill=WHITE, width=3)
    d.rounded_rectangle([cx - 0.16 * s, cy - 0.1 * s,
                         cx + 0.16 * s, cy + 0.12 * s], radius=4,
                        fill=(25, 23, 19))
    d.ellipse([cx - 0.05 * s, cy + 0.02 * s, cx + 0.05 * s, cy + 0.12 * s],
              fill=(250, 204, 21))


def icon_globe(d, x, y, s):
    d.ellipse([x, y, x + s, y + s], outline=(29, 78, 216), width=3)
    d.ellipse([x + s * 0.28, y, x + s * 0.72, y + s],
              outline=(29, 78, 216), width=2)
    d.line([x, y + s / 2, x + s, y + s / 2], fill=(29, 78, 216), width=2)
    d.arc([x + s * 0.1, y + s * 0.15, x + s * 0.9, y + s * 0.85],
          start=200, end=340, fill=(179, 38, 30), width=3)


# ---------------- data ----------------
HERO = [
    ("EUROPE", "POLITICS", "EU budget summit collapses",
     "No deal on budget; talks move to 17–18 Dec.", "eu"),
    ("MIDDLE EAST", "CONFLICT", "Hormuz: US confirms ship disabled",
     "Strike was Thu 26 Nov; Tehran vows strait shut.", "tanker"),
    ("EUROPE", "POLITICS", "Zelenskyy: ‘friend’ label strange",
     "On Trump’s Putin label; faults stalled missiles.", "quote"),
    ("MIDDLE EAST", "CONFLICT", "Drone attack kills two in Kuwait",
     "Italy, Kuwait blame Iran; Tehran denies blame.", "drone"),
    ("OCEANIA", "POLITICS", "NZ election ends in hung parliament",
     "Coalition 65/130; Opportunity holds balance.", "ballot"),
]

GRID = [
    ("EUROPE", "ECONOMY", "France slides into recession"),
    ("AMERICAS", "ECONOMY", "Wall St best week in over a year"),
    ("AMERICAS", "ECONOMY", "US trade deficit widens to $149.5bn"),
    ("AMERICAS", "POLITICS", "Trump calls GDP figures \u2018fake\u2019"),
    ("AMERICAS", "POLITICS", "Trump invites Putin to Miami G20"),
    ("AMERICAS", "TECHNOLOGY", "Hackers breach USAF Cloud One"),
    ("AMERICAS", "POLITICS", "White House replaces cyber director"),
    ("AMERICAS", "HEALTH", "NIH links Roundup weedkiller to cancer"),
    ("AMERICAS", "POLITICS", "NY Senate leader Stewart-Cousins dies"),
    ("AMERICAS", "POLITICS", "Mexico complains to US over DEA tip line"),
    ("EUROPE", "TECHNOLOGY", "SAP confirms security incident"),
    ("EUROPE", "ECONOMY", "Germany approves record 2027 budget"),
    ("EUROPE", "POLITICS", "UK publishes EU reset deal texts"),
    ("EUROPE", "POLITICS", "Spain\u2019s S\u00e1nchez skips EU summit"),
    ("EUROPE", "JUSTICE", "Depardieu ordered to stand trial"),
    ("EUROPE", "POLITICS", "Macron slams $223bn EU budget cuts"),
    ("ASIA", "CONFLICT", "Kim vows \u2018irreversible\u2019 nuclear buildup"),
    ("ASIA", "CONFLICT", "Kim visits nuclear sites"),
    ("ASIA", "CONFLICT", "N. Korea halts missile supplies to Russia"),
    ("EUROPE", "CONFLICT", "Zelenskyy warns of attack on power grid"),
    ("ASIA", "DISASTER", "Indonesia mine flooding: 13 dead, 13 trapped"),
    ("AFRICA", "HEALTH", "Cheaper HIV vaccine reaches Africa"),
    ("ASIA", "POLITICS", "Myanmar rejects parts of ICJ ruling"),
    ("ASIA", "POLITICS", "India clears Women\u2019s Reservation Bill"),
    ("ASIA", "TECHNOLOGY", "Nvidia halts AI shipments to SE Asia"),
    ("ASIA", "TRANSPORT", "Asia air chaos: 4,801 delays, 307 cancelled"),
    ("AFRICA", "ECONOMY", "DR Congo halts cobalt exports again"),
    ("AFRICA", "ECONOMY", "Ethiopia seeks 12% haircut on $1bn bond"),
    ("AMERICAS", "JUSTICE", "Colombia: 76 held hostage in supermarket"),
    ("AMERICAS", "POLITICS", "Colombia\u2013Ecuador row after border bomb"),
    ("AMERICAS", "JUSTICE", "Costa Rica bars UN rapporteur Albanese"),
    ("AMERICAS", "JUSTICE", "Mexico to try \u2018El Chapo Isidro\u2019 at home"),
    ("MIDDLE EAST", "ECONOMY", "Iraq seeks higher OPEC oil quota"),
    ("MIDDLE EAST", "ECONOMY", "Brent closes $95.44, first weekly gain"),
    ("MIDDLE EAST", "CONFLICT", "Israel says it killed Iran intel chief"),
    ("MIDDLE EAST", "CONFLICT", "Israeli strike kills two MSF staff"),
    ("WORLD", "HUMANITARIAN", "UN seeks $7.1bn for refugees in 2027"),
    ("MIDDLE EAST", "SPORT", "F1 Qatar: Antonelli tops practice"),
    ("EUROPE", "SPORT", "Ireland beat Australia, finish fifth"),
    ("OCEANIA", "SPORT", "Australia drop Lyon for NZ Test series"),
    ("EUROPE", "SPORT", "Forest beat Chelsea 3\u20132; Gibbs-White x2"),
    ("ASIA", "SPORT", "India v NZ 2nd Test: NZ 246/5, Day 1"),
    ("AMERICAS", "HEALTH", "FDA withdraws sickle cell drug Oxbryta"),
    ("EUROPE", "HEALTH", "UK approves cancer drug zanidatamab"),
    ("EUROPE", "HEALTH", "UK approves myeloma drug linvoseltamab"),
    ("EUROPE", "HEALTH", "EMA: GLP-1 use shifts to obesity care"),
    ("ASIA", "SCIENCE", "Battery-free implant glows via ultrasound"),
    ("AMERICAS", "SCIENCE", "HIF-2\u03b1 trial feasible in kidney cancer"),
]

TIMELINE = [
    ("MORNING", "Tokyo CPI 2.9%", "Kim visits nuclear sites"),
    ("MIDDAY", "EU summit collapses", "France in recession"),
    ("AFTERNOON", "Kuwait attack breaks", "Wall St rallies"),
    ("EVENING", "Trade deficit $149.5bn", "Cloud One breach"),
]

ICONS = {"eu": icon_eu, "tanker": icon_tanker, "grid": icon_grid,
         "ballot": icon_ballot, "quote": icon_quote, "drone": icon_drone}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = 20, 1004

    # ---------- masthead ----------
    d.line([x0, 22, x1, 22], fill=INK, width=2)
    f_small = font(FONT_B, 12)
    d.text((x0, 28), "THE WORLD IN ONE DAY", font=f_small, fill=INK)
    r = "MAKE.FUN · NEWS-IMAGE DAILY"
    d.text((x1 - f_small.getlength(r), 28), r, font=f_small, fill=MUTED)
    icon_globe(d, x0 + 4, 48, 40)
    f_title = font(FONT_B, 40)
    title = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - f_title.getlength(title)) / 2, 48), title,
           font=f_title, fill=INK)
    f_sub = font(FONT_R, 13)
    sub = ("53 stories · 7 regions · 11 fields — all stories date-checked "
           "to Friday 27 November 2026.")
    d.text(((W - f_sub.getlength(sub)) / 2, 92), sub, font=f_sub, fill=MUTED)
    d.line([x0, 110, x1, 110], fill=RED, width=3)

    # ---------- hero: 5 most consequential ----------
    hy, hh = 118, 188
    pw = 188
    gap = 10
    for i, (region, field, head, detail, icon) in enumerate(HERO):
        px = x0 + i * (pw + gap)
        col = REGION_COLORS[region]
        d.rounded_rectangle([px, hy, px + pw, hy + hh], radius=6,
                            fill=CARD, outline=(200, 190, 170), width=1)
        d.rounded_rectangle([px, hy, px + pw, hy + 5], radius=3, fill=col)
        ICONS[icon](d, px + (pw - 48) // 2, hy + 10, 48)
        f_kick = font(FONT_B, 10)
        kick = f"{region} · {field}"
        d.text((px + 10, hy + 64), kick, font=f_kick, fill=col)
        f_head, lines = fit_lines(head, [23, 21, 19, 17], pw - 20, 3)
        yy = hy + 80
        for ln in lines:
            d.text((px + 10, yy), ln, font=f_head, fill=INK)
            yy += f_head.size + 1
        f_det = font(FONT_R, 12)
        for ln in wrap(detail, f_det, pw - 20)[:2]:
            d.text((px + 10, yy + 2), ln, font=f_det, fill=MUTED)
            yy += 14

    # ---------- timeline strip ----------
    ty = 314
    d.rectangle([x0, ty, x1, ty + 48], fill=(25, 23, 19))
    f_tl = font(FONT_B, 11)
    d.text((x0 + 10, ty + 5), "THROUGH THE DAY · 27 NOV (UTC)",
           font=f_tl, fill=(250, 204, 21))
    d.text((x0 + 10, ty + 24), "as reported through the day",
           font=font(FONT_R, 10), fill=(203, 213, 225))
    seg_w = (x1 - x0 - 250) // 4
    for i, (seg, a, b) in enumerate(TIMELINE):
        sx = x0 + 250 + i * seg_w
        d.line([sx, ty + 8, sx, ty + 40], fill=(71, 85, 105), width=1)
        d.text((sx + 8, ty + 5), seg, font=f_tl, fill=WHITE)
        f_chip = font(FONT_R, 11)
        d.text((sx + 8, ty + 22), "· " + a, font=f_chip, fill=(226, 232, 240))
        d.text((sx + 8, ty + 36), "· " + b, font=f_chip, fill=(226, 232, 240))

    # ---------- grid: 48 stories, 4 columns ----------
    gy = 372
    cols, rows = 4, 12
    cw = 240
    cgap = 8
    cell_h = 50
    f_tag = font(FONT_B, 9)
    for idx, (region, field, head) in enumerate(GRID):
        ci, ri = divmod(idx, rows)
        cx = x0 + ci * (cw + cgap)
        cy = gy + ri * cell_h
        col = REGION_COLORS[region]
        d.rectangle([cx, cy + 2, cx + 4, cy + cell_h - 4], fill=col)
        d.text((cx + 10, cy + 2), f"{region} · {field}", font=f_tag, fill=col)
        f_head, lines = fit_lines(head, [18, 17, 16, 15], cw - 16, 2)
        yy = cy + 15
        for ln in lines:
            d.text((cx + 10, yy), ln, font=f_head, fill=INK)
            yy += f_head.size + 1

    # ---------- footer ----------
    fy = 982
    d.line([x0, fy - 6, x1, fy - 6], fill=INK, width=1)
    f_foot = font(FONT_R, 11)
    foot = ("Sources: Candid Dragon · asaspress · Russell Record · GeoQuest · "
            "Anywhere Notary · Reuters · XTB · Frontier Markets · casrai · "
            "phys.org — all dated 27 Nov 2026.")
    d.text((x0, fy + 2), foot, font=f_foot, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    small = img.resize((300, 300), Image.LANCZOS)
    small.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "entry-300.png"))
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
