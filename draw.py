#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed content only, no clock, no network, no randomness.
Writes entry.png next to this file.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

PAPER = (247, 243, 232)
INK = (26, 32, 48)
NAVY = (20, 38, 74)
RED = (178, 34, 34)
GOLD = (184, 134, 11)
GREY = (105, 110, 120)
CARD_BG = (255, 253, 247)
BAND = (238, 231, 214)
GREEN = (28, 112, 64)
AMBER = (166, 106, 8)

FDIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FDIR + "DejaVuSerif-Bold.ttf"
SANS = FDIR + "DejaVuSans.ttf"
SANS_B = FDIR + "DejaVuSans-Bold.ttf"
SANS_O = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- story data
# (location, region, tag, source, headline, summary, icon)
CARDS = [
    ("UNITED KINGDOM", "EUROPE", "REPORTED", "Reuters",
     "UK electric car sales hit record share",
     "Battery EVs took 34.3% of November registrations: 55,104 cars, up 42.2% on a year ago. Tesla led with 5,417.",
     "car"),
    ("UNITED KINGDOM", "EUROPE", "REPORTED", "Reuters",
     "NICE backs Wegovy for liver disease",
     "Up to 2.4 mg weekly for MASH. Trial: 62.9% improved vs 34.3% on placebo at 72 weeks.",
     "pill"),
    ("HAITI", "AMERICAS", "REPORTED", "Reuters",
     "Haiti reopens its main hospital",
     "More than 100 first consultations in over two years as the hospital reopened Wednesday; PM Fils-Aime attended.",
     "cross"),
    ("UNITED STATES", "AMERICAS", "REPORTED", "Reuters",
     "OpenAI models to run in SpaceX's Grok Build",
     "The two firms agreed Wednesday to put OpenAI models inside Grok Build, in a deal first reported today.",
     "rocket"),
    ("BOUGAINVILLE", "OCEANIA", "REPORTED", "PINA",
     "Toroama vows to pursue independence",
     "Bougainville's president says his government will keep pushing for independence.",
     "flag"),
    ("VANUATU", "OCEANIA", "REPORTED", "PINA",
     "Pacific albacore limit set at 56,096 tonnes",
     "WCPFC set the annual catch limit in Port Vila, but how to share it between nations is still unresolved.",
     "fish"),
    ("VIETNAM", "ASIA", "ONGOING", "PMO / CNA",
     "Singapore PM Wong in Ho Chi Minh City today",
     "Co-chairs the 3rd Annual Leaders' Meeting with PM Le Minh Hung. VSIP parks mark 30 years.",
     "tower"),
    ("INDIA", "ASIA", "ONGOING", "Parliament",
     "Rajya Sabha votes today on seat redraw",
     "Electronic vote on the delimitation package: Lok Sabha ceiling 550 to 850, a third of seats for women.",
     "ballot"),
    ("CHINA / N. KOREA", "ASIA", "REPORTED", "Reuters / KCNA",
     "Kim heads home after Tianjin stop",
     "KCNA says Kim visited Tianjin Wednesday and left by train for Pyongyang.",
     "train"),
    ("UNITED STATES", "AMERICAS", "ONGOING", "Senate",
     "Nvidia's Huang faces Senate hearing today",
     "Sole witness at 10:00 ET on US AI export controls, after a closed House session on Tuesday.",
     "chip"),
    ("GENEVA", "EUROPE", "ONGOING", "FIDE",
     "Chess Game 8: Sindarov leads Gukesh 4.5-2.5",
     "Game 8 starts 15:00 CET. Sindarov (2 wins, 5 draws) needs 3 points to reach 7.5 and take the crown.",
     "knight"),
    ("INDIA", "ASIA", "ONGOING", "RBI",
     "RBI rate panel meets; verdict tomorrow",
     "Day 2 of the 2-4 Dec meeting. Repo rate 5.5%, inflation above 6%; markets split between +25 bp and +50 bp.",
     "bank"),
]

BRIEFS = [
    ("OCEANIA", "PINA", "Bougainville MP: 97.7% referendum vote still the basis."),
    ("OCEANIA", "PINA", "PNG PM pledges a Bougainville pathway despite the no vote."),
    ("OCEANIA", "PINA", "Pacific tuna control at risk from high-seas transhipment."),
    ("OCEANIA", "PINA", "US proposes voluntary transfers of tuna catch limits."),
    ("ASIA", "HKO", "M5.4 quake, Northern Molucca Sea, 04:07 HKT."),
    ("ASIA", "WSJ", "Tokyo opens: dollar near 160.9 yen, intervention watch."),
    ("ASIA", "BSE", "Sensex expiry day: Mumbai opens after 852-point fall."),
]

NUMBERS = [
    ("34.3%", "UK EV share, Nov"),
    ("55,104", "UK EVs sold in Nov"),
    ("62.9/34.3%", "Wegovy vs placebo"),
    ("56,096 t", "albacore catch limit"),
    ("97.7%", "Bougainville vote"),
    ("4.5-2.5", "Sindarov-Gukesh"),
    ("5.5%", "RBI repo rate"),
    ("163/244", "votes needed, RS"),
]

DATECHECK = [
    ("Kim-Xi Beijing talks", "1-2 Dec"),
    ("PNG: Bougainville no 81-25", "2 Dec"),
    ("Warren Buffett dies, 96", "1 Dec"),
    ("Michael Caine dies, 93", "1 Dec"),
    ("Kyiv drone attack", "2 Dec"),
    ("NJ shooting, 3 killed", "1-2 Dec"),
    ("Mauritania boat, 220+ dead", "1 Dec"),
    ("Lok Sabha seat vote 363-166", "1 Dec"),
    ("MLB lockout begins", "2 Dec"),
    ("Thaksin acquittal upheld", "2 Dec"),
]

# (hour, clock, label, label_dx, label_row)  row 0 = upper, 1 = lower
TIMELINE = [
    (0.0, "00:00", "Tokyo opens", 0, 1),
    (0.03, "00:02", "NICE: Wegovy", 35, 0),
    (0.05, "00:03", "UK EV record", 168, 1),
    (3.75, "03:45", "Mumbai opens", 70, 0),
    (14.0, "14:00", "Chess Game 8", 0, 0),
    (15.0, "15:00", "Huang hearing", 0, 1),
]

TAG_COLORS = {"REPORTED": GREEN, "ONGOING": AMBER, "CLAIM": RED}


# ------------------------------------------------------------------- icons
def icon_car(d, x, y, s):
    d.rounded_rectangle([x, y + s * 0.42, x + s, y + s * 0.72], 4, fill=NAVY)
    d.polygon([(x + s * 0.18, y + s * 0.44), (x + s * 0.34, y + s * 0.18),
               (x + s * 0.68, y + s * 0.18), (x + s * 0.84, y + s * 0.44)], fill=NAVY)
    d.rectangle([x + s * 0.38, y + s * 0.24, x + s * 0.62, y + s * 0.40], fill=(170, 205, 235))
    for cx in (x + s * 0.22, x + s * 0.78):
        d.ellipse([cx - s * 0.09, y + s * 0.62, cx + s * 0.09, y + s * 0.80], fill=INK)
        d.ellipse([cx - s * 0.04, y + s * 0.67, cx + s * 0.04, y + s * 0.75], fill=(220, 220, 220))
    d.polygon([(x + s * 0.52, y + s * 0.30), (x + s * 0.44, y + s * 0.52),
               (x + s * 0.50, y + s * 0.52), (x + s * 0.44, y + s * 0.66),
               (x + s * 0.60, y + s * 0.46), (x + s * 0.53, y + s * 0.46)], fill=GOLD)


def icon_pill(d, x, y, s):
    d.rounded_rectangle([x + s * 0.08, y + s * 0.30, x + s * 0.92, y + s * 0.66], int(s * 0.18), fill=(200, 60, 60))
    d.rounded_rectangle([x + s * 0.08, y + s * 0.30, x + s * 0.50, y + s * 0.66], int(s * 0.18), fill=(240, 240, 240))
    d.line([(x + s * 0.50, y + s * 0.32), (x + s * 0.50, y + s * 0.64)], fill=INK, width=2)


def icon_cross(d, x, y, s):
    d.rectangle([x + s * 0.12, y + s * 0.18, x + s * 0.88, y + s * 0.82], fill=(240, 240, 240), outline=NAVY, width=2)
    d.rectangle([x + s * 0.42, y + s * 0.28, x + s * 0.58, y + s * 0.72], fill=RED)
    d.rectangle([x + s * 0.28, y + s * 0.42, x + s * 0.72, y + s * 0.58], fill=RED)


def icon_rocket(d, x, y, s):
    d.polygon([(x + s * 0.50, y + s * 0.06), (x + s * 0.66, y + s * 0.38),
               (x + s * 0.66, y + s * 0.66), (x + s * 0.34, y + s * 0.66),
               (x + s * 0.34, y + s * 0.38)], fill=NAVY)
    d.ellipse([x + s * 0.44, y + s * 0.30, x + s * 0.56, y + s * 0.44], fill=(170, 205, 235))
    d.polygon([(x + s * 0.34, y + s * 0.55), (x + s * 0.18, y + s * 0.78), (x + s * 0.34, y + s * 0.78)], fill=RED)
    d.polygon([(x + s * 0.66, y + s * 0.55), (x + s * 0.82, y + s * 0.78), (x + s * 0.66, y + s * 0.78)], fill=RED)
    d.polygon([(x + s * 0.42, y + s * 0.68), (x + s * 0.58, y + s * 0.68), (x + s * 0.50, y + s * 0.92)], fill=GOLD)


def icon_flag(d, x, y, s):
    d.rectangle([x + s * 0.18, y + s * 0.10, x + s * 0.24, y + s * 0.90], fill=INK)
    d.polygon([(x + s * 0.24, y + s * 0.12), (x + s * 0.88, y + s * 0.24),
               (x + s * 0.24, y + s * 0.42)], fill=RED)
    d.ellipse([x + s * 0.34, y + s * 0.20, x + s * 0.46, y + s * 0.32], fill=(255, 255, 255))


def icon_fish(d, x, y, s):
    d.ellipse([x + s * 0.10, y + s * 0.28, x + s * 0.72, y + s * 0.72], fill=(40, 110, 160))
    d.polygon([(x + s * 0.68, y + s * 0.50), (x + s * 0.94, y + s * 0.26), (x + s * 0.94, y + s * 0.74)], fill=(40, 110, 160))
    d.ellipse([x + s * 0.20, y + s * 0.42, x + s * 0.30, y + s * 0.52], fill=(255, 255, 255))
    d.arc([x + s * 0.34, y + s * 0.34, x + s * 0.52, y + s * 0.66], 300, 60, fill=(255, 255, 255), width=2)


def icon_tower(d, x, y, s):
    d.rectangle([x + s * 0.28, y + s * 0.16, x + s * 0.72, y + s * 0.86], fill=NAVY)
    for r in range(4):
        for c in range(2):
            wx = x + s * (0.36 + c * 0.18)
            wy = y + s * (0.26 + r * 0.14)
            d.rectangle([wx, wy, wx + s * 0.10, wy + s * 0.08], fill=(250, 220, 120))
    d.polygon([(x + s * 0.24, y + s * 0.16), (x + s * 0.76, y + s * 0.16), (x + s * 0.50, y + s * 0.04)], fill=RED)


def icon_ballot(d, x, y, s):
    d.rectangle([x + s * 0.14, y + s * 0.42, x + s * 0.86, y + s * 0.86], fill=NAVY)
    d.rectangle([x + s * 0.34, y + s * 0.52, x + s * 0.66, y + s * 0.58], fill=(255, 255, 255))
    d.rectangle([x + s * 0.38, y + s * 0.10, x + s * 0.62, y + s * 0.46], fill=(255, 255, 255), outline=INK, width=2)
    d.line([(x + s * 0.44, y + s * 0.28), (x + s * 0.49, y + s * 0.36), (x + s * 0.58, y + s * 0.20)], fill=RED, width=3)


def icon_train(d, x, y, s):
    d.rounded_rectangle([x + s * 0.16, y + s * 0.14, x + s * 0.84, y + s * 0.68], 6, fill=(60, 60, 70))
    d.rectangle([x + s * 0.24, y + s * 0.24, x + s * 0.76, y + s * 0.42], fill=(170, 205, 235))
    d.line([(x + s * 0.50, y + s * 0.24), (x + s * 0.50, y + s * 0.42)], fill=INK, width=2)
    d.ellipse([x + s * 0.26, y + s * 0.52, x + s * 0.36, y + s * 0.62], fill=GOLD)
    d.ellipse([x + s * 0.64, y + s * 0.52, x + s * 0.74, y + s * 0.62], fill=GOLD)
    d.line([(x + s * 0.20, y + s * 0.84), (x + s * 0.80, y + s * 0.84)], fill=INK, width=3)
    d.line([(x + s * 0.30, y + s * 0.68), (x + s * 0.36, y + s * 0.84)], fill=INK, width=2)
    d.line([(x + s * 0.70, y + s * 0.68), (x + s * 0.64, y + s * 0.84)], fill=INK, width=2)


def icon_chip(d, x, y, s):
    d.rectangle([x + s * 0.26, y + s * 0.26, x + s * 0.74, y + s * 0.74], fill=NAVY)
    d.rectangle([x + s * 0.40, y + s * 0.40, x + s * 0.60, y + s * 0.60], outline=GOLD, width=2)
    for i in range(3):
        t = 0.34 + i * 0.16
        d.line([(x + s * t, y + s * 0.12), (x + s * t, y + s * 0.26)], fill=INK, width=3)
        d.line([(x + s * t, y + s * 0.74), (x + s * t, y + s * 0.88)], fill=INK, width=3)
        d.line([(x + s * 0.12, y + s * t), (x + s * 0.26, y + s * t)], fill=INK, width=3)
        d.line([(x + s * 0.74, y + s * t), (x + s * 0.88, y + s * t)], fill=INK, width=3)


def icon_knight(d, x, y, s):
    d.polygon([(x + s * 0.30, y + s * 0.86), (x + s * 0.30, y + s * 0.52),
               (x + s * 0.44, y + s * 0.30), (x + s * 0.58, y + s * 0.16),
               (x + s * 0.64, y + s * 0.30), (x + s * 0.78, y + s * 0.34),
               (x + s * 0.72, y + s * 0.48), (x + s * 0.58, y + s * 0.46),
               (x + s * 0.66, y + s * 0.86)], fill=INK)
    d.rectangle([x + s * 0.24, y + s * 0.86, x + s * 0.74, y + s * 0.94], fill=INK)
    d.ellipse([x + s * 0.52, y + s * 0.28, x + s * 0.58, y + s * 0.34], fill=PAPER)


def icon_bank(d, x, y, s):
    d.polygon([(x + s * 0.08, y + s * 0.32), (x + s * 0.92, y + s * 0.32), (x + s * 0.50, y + s * 0.10)], fill=NAVY)
    for i in range(4):
        cx = x + s * (0.18 + i * 0.19)
        d.rectangle([cx, y + s * 0.40, cx + s * 0.09, y + s * 0.72], fill=NAVY)
    d.rectangle([x + s * 0.10, y + s * 0.76, x + s * 0.90, y + s * 0.84], fill=NAVY)


ICONS = {"car": icon_car, "pill": icon_pill, "cross": icon_cross, "rocket": icon_rocket,
         "flag": icon_flag, "fish": icon_fish, "tower": icon_tower, "ballot": icon_ballot,
         "train": icon_train, "chip": icon_chip, "knight": icon_knight, "bank": icon_bank}


# ------------------------------------------------------------------- header
def draw_header(d):
    d.rectangle([0, 0, W, 40], fill=NAVY)
    f = font(SANS_B, 17)
    d.text((24, 10), "THE WORLD IN ONE PAGE", font=f, fill=(255, 255, 255))
    right = "make.fun daily news-image  ·  3 December 2026"
    d.text((W - 24 - d.textlength(right, font=f), 10), right, font=f, fill=(255, 255, 255))

    tf = font(SERIF_B, 62)
    title = "Thursday 3 December 2026"
    d.text((24, 48), title, font=tf, fill=INK)
    d.rectangle([24, 122, 1000, 126], fill=RED)

    df = font(SANS_O, 19)
    deck = "19 verified stories from 4 regions - as reported so far today (UTC). Older news is listed in DATE CHECK."
    d.text((24, 134), deck, font=df, fill=INK)

    # region chips
    chips = [("EUROPE", 3), ("AMERICAS", 3), ("OCEANIA", 6), ("ASIA", 7)]
    cf = font(SANS_B, 16)
    x = 24
    for name, n in chips:
        label = f"{name}  {n}"
        wdt = d.textlength(label, font=cf) + 26
        d.rounded_rectangle([x, 164, x + wdt, 192], 8, fill=NAVY)
        d.text((x + 13, 169), label, font=cf, fill=(255, 255, 255))
        x += wdt + 10
    total = "= 19 STORIES"
    d.text((x + 4, 169), total, font=cf, fill=RED)


def draw_timeline(d):
    y = 240
    lab = "THE DAY IN UTC"
    lf = font(SANS_B, 15)
    d.text((W - 24 - d.textlength(lab, font=lf), 200), lab, font=lf, fill=NAVY)
    x0, x1 = 40, 984
    d.line([(x0, y), (x1, y)], fill=INK, width=2)
    tf = font(SANS, 11)
    for hr in range(0, 25, 3):
        tx = x0 + (x1 - x0) * hr / 24
        d.line([(tx, y - 4), (tx, y + 4)], fill=INK, width=2)
        lab = f"{hr:02d}:00"
        d.text((tx - d.textlength(lab, font=tf) / 2, y + 8), lab, font=tf, fill=GREY)
    ef = font(SANS_B, 12)
    for hr, clock, label, dx, row in TIMELINE:
        tx = x0 + (x1 - x0) * hr / 24
        d.ellipse([tx - 5, y - 5, tx + 5, y + 5], fill=RED)
        txt = f"{clock} {label}"
        tw = d.textlength(txt, font=ef)
        lx = min(max(tx + dx - tw / 2, 6), W - tw - 6)
        ly = y - 42 if row == 0 else y - 24
        if dx:
            d.line([(tx, y - 6), (lx + tw / 2, ly + 13)], fill=GREY, width=1)
        d.text((lx, ly), txt, font=ef, fill=INK)


# -------------------------------------------------------------------- cards
def draw_card(d, idx, x, y, w, h):
    loc, region, tag, src, head, summ, icon = CARDS[idx]
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=CARD_BG, outline=(200, 192, 170), width=1)
    # banner
    d.rounded_rectangle([x, y, x + w, y + 24], 8, fill=NAVY)
    d.rectangle([x, y + 14, x + w, y + 24], fill=NAVY)
    bf = font(SANS_B, 12)
    d.text((x + 8, y + 5), f"{idx + 1}. {loc}", font=bf, fill=(255, 255, 255))
    rf = font(SANS_B, 11)
    d.text((x + w - 8 - d.textlength(region, font=rf), y + 6), region, font=rf, fill=(250, 220, 120))
    # icon strip
    ICONS[icon](d, x + 10, y + 32, 52)
    # headline
    hf = font(SANS_B, 15)
    hy = text_block(d, (x + 70, y + 30), head, hf, INK, w - 78, 17, max_lines=3)
    # summary
    sf = font(SANS, 11)
    sy = max(hy + 2, y + 82)
    text_block(d, (x + 10, sy), summ, sf, (55, 60, 72), w - 20, 13, max_lines=3)
    # tag + source
    col = TAG_COLORS[tag]
    tw = d.textlength(tag, font=rf) + 14
    d.rounded_rectangle([x + 10, y + h - 23, x + 10 + tw, y + h - 6], 4, fill=col)
    d.text((x + 17, y + h - 20), tag, font=rf, fill=(255, 255, 255))
    d.text((x + 16 + tw, y + h - 20), src, font=font(SANS_O, 11), fill=GREY)


def draw_cards(d):
    top, cols, rows = 268, 4, 3
    gap = 8
    cw = (W - 48 - gap * (cols - 1)) / cols
    ch = 148
    for i in range(12):
        r, c = divmod(i, cols)
        draw_card(d, i, 24 + c * (cw + gap), top + r * (ch + gap), cw, ch)
    return top + rows * ch + (rows - 1) * gap


# ------------------------------------------------------------------- bottom
MAP_ROWS = [
    "   ######                          ###   #######  ##########       ",
    "  ##########       #               ############################  ",
    " ############                      ##########################    ",
    "  ##########          ##     ####  #########################     ",
    "   ########          ####   ###### ########################     ",
    "    ######           #####  #######  #####################      ",
    "     ####             ###   ############################        ",
    "     ###               #    ##########################          ",
    "     ##                      ########################  #        ",
    "     ##                       ######################            ",
    "    ####                       ####################             ",
    "   ######                       ##################   ###        ",
    "   #####                         ################   #####       ",
    "   ####                           ##############   #######      ",
    "   ###                             ############     #####       ",
    "  ###                               ##########       ###        ",
    "  ##                                 ########                     ",
    "  ##                                  ######                      ",
    "  #                                    ####                       ",
    "                                        ##                        ",
]

# pin positions (col, row) on the map grid, one per main card
PINS = [(34, 3), (35, 4), (13, 9), (7, 5), (65, 13), (66, 14),
        (56, 10), (49, 8), (59, 5), (8, 6), (36, 4), (50, 9)]


def draw_map(d, x, y, w):
    cols = max(len(r) for r in MAP_ROWS)
    cell = w / cols
    for r, row in enumerate(MAP_ROWS):
        for c, ch in enumerate(row):
            if ch == "#":
                cx, cy = x + c * cell + cell / 2, y + r * cell + cell / 2
                d.ellipse([cx - 1.7, cy - 1.7, cx + 1.7, cy + 1.7], fill=(120, 140, 170))
    pf = font(SANS_B, 9)
    for i, (c, r) in enumerate(PINS):
        cx, cy = x + c * cell + cell / 2, y + r * cell + cell / 2
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=(255, 255, 255), width=1)
        t = str(i + 1)
        d.text((cx - d.textlength(t, font=pf) / 2, cy - 5), t, font=pf, fill=(255, 255, 255))
    return y + len(MAP_ROWS) * cell


def draw_briefs(d, x, y, w):
    d.text((x, y), "ALSO TODAY  (13-19)", font=font(SANS_B, 15), fill=NAVY)
    y += 22
    nf = font(SANS_B, 11)
    tf = font(SANS, 11)
    for i, (region, src, text) in enumerate(BRIEFS):
        d.ellipse([x, y + 1, x + 18, y + 19], fill=NAVY)
        n = str(13 + i)
        d.text((x + 9 - d.textlength(n, font=nf) / 2, y + 3), n, font=nf, fill=(255, 255, 255))
        body = f"{region} · {src} — {text}"
        y2 = text_block(d, (x + 24, y + 1), body, tf, INK, w - 24, 12, max_lines=2)
        y = y2 + 5


def draw_numbers(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=NAVY)
    d.text((x + 12, y + 8), "THE DAY IN NUMBERS", font=font(SANS_B, 14), fill=(250, 220, 120))
    ny = y + 36
    nf = font(SANS_B, 14)
    lf = font(SANS, 10)
    for num, lab in NUMBERS:
        d.text((x + 12, ny), num, font=nf, fill=(255, 255, 255))
        d.text((x + 18 + d.textlength(num, font=nf), ny + 3), lab, font=lf, fill=(200, 208, 225))
        ny += 23


def draw_datecheck(d, x, y, w):
    d.text((x, y), "DATE CHECK - left out as older news", font=font(SANS_B, 13), fill=RED)
    y += 19
    d.rounded_rectangle([x, y, x + w, y + 92], 6, outline=RED, width=2)
    f = font(SANS, 10)
    colw = w / 2
    for i, (label, date) in enumerate(DATECHECK):
        cx = x + 8 + (i // 5) * colw
        cy = y + 5 + (i % 5) * 14
        d.text((cx, cy), f"{label} - {date}", font=f, fill=INK)
    d.text((x + 8, y + 5 + 5 * 14), "Not yet: RBI rate decision - due 4 Dec",
           font=font(SANS_B, 10), fill=RED)


def draw_footer(d):
    y = 992
    d.line([(24, y - 6), (1000, y - 6)], fill=GREY, width=1)
    f = font(SANS, 10.5)
    line1 = ("Sources: Reuters · PINA · PMO/CNA · HKO · BSE · KCNA via Reuters · US Senate · FIDE.  "
             "Compiled from wire reports published 3 Dec 2026 (UTC / source-local).")
    d.text((24, y), line1, font=f, fill=GREY)
    line2 = "HOW SURE:  REPORTED = wire-reported fact  ·  ONGOING = happening today, outcome not yet known  ·  DATE CHECK = older news left out on purpose."
    d.text((24, y + 15), line2, font=f, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_timeline(d)
    cards_end = draw_cards(d)

    by = cards_end + 12
    draw_briefs(d, 24, by, 368)
    draw_numbers(d, 400, by, 224, 224)

    d.text((632, by), "WHERE IT HAPPENED", font=font(SANS_B, 15), fill=NAVY)
    map_end = draw_map(d, 632, by + 24, 352)
    draw_datecheck(d, 632, map_end + 8, 368)

    draw_footer(d)
    img.save("entry.png", "PNG", optimize=False)


if __name__ == "__main__":
    main()
