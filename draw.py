# draw.py - news-image-20261203 v2 (full-day edition, authored fresh 2026-12-03 evening)
# Renders a 1024x1024 front page for Thursday 3 December 2026.
# Deterministic: fixed data, fixed layout, no clock, no randomness.
# Run on the build machine only; main.ts copies the committed PNG at grade time.
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (18, 18, 22)
NAVY = (16, 36, 84)
RED = (190, 24, 32)
GREY = (90, 92, 100)
GREEN = (22, 130, 62)
BLUE = (30, 90, 190)
ORANGE = (214, 110, 16)
PURPLE = (110, 60, 160)
TEAL = (14, 130, 130)
DARKGREY = (64, 66, 74)
SKY = (186, 220, 245)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_O = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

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

def fit_lines(draw, text, fnt, max_w, max_lines):
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(" .,") + "…"
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead ----
d.rectangle([0, 0, W, 30], fill=NAVY)
d.text((14, 7), "THE WORLD IN ONE DAY", font=font(SANS_B, 15), fill=(255, 255, 255))
right = "30 STORIES · 7 REGIONS · ALL FROM THIS ONE DAY"
rw = d.textlength(right, font=font(SANS_B, 13))
d.text((W - 14 - rw, 8), right, font=font(SANS_B, 13), fill=(255, 190, 60))

# ---- Date title + deck ----
d.text((12, 34), "Thursday 3 December 2026", font=font(SERIF_B, 58), fill=INK)
deck = "India passes delimitation 177–65 · Nikkei & Kospi rally a 6th day · Huang faces the Senate"
d.text((14, 100), deck, font=font(SANS_O, 15), fill=RED)

# ---- Region chips (counts sum to 30) ----
chips = [("ASIA 8", ORANGE), ("OCEANIA 6", TEAL), ("EUROPE 5", BLUE),
         ("AFRICA 5", GREEN), ("AMERICAS 3", PURPLE), ("MIDDLE EAST 2", RED),
         ("WORLD 1", DARKGREY)]
x = 12
for label, col in chips:
    tw = d.textlength(label, font=font(SANS_B, 13)) + 18
    d.rounded_rectangle([x, 124, x + tw, 146], radius=4, fill=col)
    d.text((x + 9, 128), label, font=font(SANS_B, 13), fill=(255, 255, 255))
    x += tw + 8

# ---- UTC timeline ----
d.rectangle([12, 152, W - 12, 196], fill=NAVY)
d.rectangle([12, 152, 62, 196], fill=RED)
d.text((20, 166), "UTC", font=font(SANS_B, 15), fill=(255, 255, 255))
tl1 = "00:02 Wegovy for MASH  ·  00:03 UK EV record  ·  06:30 Tokyo +1.6% close  ·  07:18 S.Africa PMI 48.8"
tl2 = "10:00 Mumbai −0.3% close · RS passes 177–65  ·  12:50 Ramaphosa  ·  14:00 Chess G8  ·  15:00 Huang"
d.text((72, 157), tl1, font=font(SANS, 12), fill=(255, 255, 255))
d.text((72, 176), tl2, font=font(SANS, 12), fill=(255, 255, 255))

# ---- Main panels data: (place, region, badge, headline, summary, source, sky, accent) ----
MAINS = [
 ("NEW DELHI", "ASIA", "REPORTED", "Rajya Sabha passes delimitation 177–65",
  "Parliament clears 850-seat Lok Sabha plan; 242 voted. States must ratify next.",
  "Hindu BusinessLine · ANI", SKY, ORANGE),
 ("HO CHI MINH CITY", "ASIA", "REPORTED", "Singapore PM Wong in Vietnam for VSIP at 30",
  "Arrived Dec 3; co-chaired 3rd Annual Leaders' Meeting with PM Le Minh Hung.",
  "PMO · MFA Singapore", (200, 232, 200), TEAL),
 ("TIANJIN → HOME", "ASIA", "REPORTED", "KCNA: Kim toured Tianjin, train heads home",
  "State visit ends; Seoul expects Pyongyang return Thu. Arrival not confirmed.",
  "Reuters via KCNA · Yonhap", (220, 210, 240), PURPLE),
 ("MUMBAI", "ASIA", "ONGOING", "RBI panel day 2; rate verdict due Friday",
  "Repo at 5.5%, inflation above 6%. Markets split 25bp vs 50bp. No decision yet.",
  "RBI schedule · wires", (250, 230, 190), ORANGE),
 ("LONDON", "EUROPE", "REPORTED", "UK EV sales hit record 34.3% share",
  "55,104 battery cars in November (+42% yr/yr); Tesla led with 5,417.",
  "Reuters · New AutoMotive", SKY, BLUE),
 ("LONDON", "EUROPE", "REPORTED", "NICE backs Wegovy for liver disease",
  "Up to 2.4mg weekly for MASH; trial 62.9% vs 34.3% placebo at 72 weeks.",
  "Reuters · NICE", (210, 240, 220), GREEN),
 ("GENEVA", "EUROPE", "ONGOING", "Chess Game 8 live: Gukesh has White",
  "Sindarov leads 4.5–2.5 after 7 games. First to 7.5 wins the crown.",
  "FIDE · Chess.com", (240, 225, 200), BLUE),
 ("PORT-AU-PRINCE", "AMERICAS", "REPORTED", "Haiti reopens main hospital after 2 years",
  "100+ first consultations; PM Fils-Aime attended the reopening.",
  "Reuters, Dec 3 report", (255, 220, 200), PURPLE),
 ("UNITED STATES", "AMERICAS", "REPORTED", "OpenAI models to run in Grok Build",
  "Deal reported Dec 3 puts OpenAI models inside SpaceX's Grok Build.",
  "Reuters, Dec 3 report", (205, 225, 250), PURPLE),
 ("WASHINGTON", "AMERICAS", "ONGOING", "Huang faces Senate on chip exports",
  "10am ET hearing; written testimony: “did not see clearly” China risks.",
  "Senate Banking · NPR/AP", (230, 215, 250), RED),
 ("BOUGAINVILLE", "OCEANIA", "REPORTED", "Toroama vows to pursue independence",
  "President reacts Dec 3 after PNG parliament vote on Dec 2 (see Date Check).",
  "PINA, Dec 3", (195, 240, 230), TEAL),
 ("PORT VILA", "OCEANIA", "REPORTED", "Pacific albacore limit set at 56,096t",
  "WCPFC agrees catch cap; how to share it is still unresolved.",
  "PINA · WCPFC", (180, 225, 245), TEAL),
 ("GENEVA (WMO)", "WORLD", "REPORTED", "“Supersized” El Niño to last into 2027",
  "Near-100% through Mar 2027; 49M more at food-insecurity risk by end-2027.",
  "WMO via Reuters", (255, 205, 170), RED),
]

BADGE_COL = {"REPORTED": GREEN, "ONGOING": BLUE, "CLAIM": ORANGE}

def scene(x0, y0, x1, y1, sky, accent, idx):
    d.rectangle([x0, y0, x1, y1], fill=sky)
    sx = x0 + 14 + (idx * 23) % max(20, (x1 - x0 - 40))
    d.ellipse([sx, y0 + 8, sx + 22, y0 + 30], fill=(255, 205, 60))
    gy = y1 - 16
    d.rectangle([x0, gy, x1, y1], fill=(110, 160, 110))
    bx = x0 + 6
    for k in range(4):
        bw = 22 + ((idx + k * 3) % 3) * 8
        bh = 10 + ((idx * 2 + k * 5) % 4) * 4
        d.rectangle([bx, gy - bh, bx + bw, gy], fill=accent)
        bx += bw + 6
        if bx > x1 - 24:
            break

def panel(x0, y0, x1, y1, num, m):
    place, region, badge, head, summ, src, sky, accent = m
    d.rectangle([x0, y0, x1, y1], outline=INK, width=1, fill=(255, 255, 255))
    d.rectangle([x0, y0, x1, y0 + 20], fill=NAVY)
    d.text((x0 + 6, y0 + 4), f"{num}  {place}", font=font(SANS_B, 11), fill=(255, 255, 255))
    scene(x0 + 1, y0 + 21, x1 - 1, y0 + 64, sky, accent, num)
    bc = BADGE_COL[badge]
    bw = d.textlength(badge, font=font(SANS_B, 9)) + 10
    d.rounded_rectangle([x1 - bw - 5, y0 + 48, x1 - 5, y0 + 62], radius=3, fill=bc)
    d.text((x1 - bw, y0 + 50), badge, font=font(SANS_B, 9), fill=(255, 255, 255))
    d.text((x0 + 6, y0 + 67), region, font=font(SANS_B, 9), fill=accent)
    ty = y0 + 79
    for ln in fit_lines(d, head, font(SANS_B, 12), x1 - x0 - 12, 2):
        d.text((x0 + 6, ty), ln, font=font(SANS_B, 12), fill=INK)
        ty += 15
    for ln in fit_lines(d, summ, font(SANS, 9), x1 - x0 - 12, 3):
        d.text((x0 + 6, ty), ln, font=font(SANS, 9), fill=(40, 40, 48))
        ty += 12
    d.text((x0 + 6, y1 - 15), src, font=font(SANS, 8), fill=GREY)

panel(12, 202, 262, 356, 1, MAINS[0])
panel(268, 202, 518, 356, 2, MAINS[1])
panel(524, 202, 774, 356, 3, MAINS[2])
d.rectangle([780, 202, 1012, 356], fill=NAVY)
d.text((790, 208), "THE DAY IN NUMBERS", font=font(SANS_B, 12), fill=(255, 190, 60))
NUMS = [("177–65", "Rajya Sabha delimitation vote"),
        ("61,610", "Nikkei close, +1.61% (6th rise)"),
        ("5,518", "Kospi close, +3.17% (6th rise)"),
        ("83,367", "Sensex close, −0.31% (3rd fall)"),
        ("56,096t", "Pacific albacore catch limit")]
ny = 222
for big, small in NUMS:
    d.text((790, ny), big, font=font(SANS_B, 16), fill=(140, 205, 255))
    d.text((790, ny + 18), small, font=font(SANS, 8), fill=(255, 255, 255))
    ny += 28
for i in range(5):
    x0 = 12 + i * 202
    panel(x0, 362, x0 + 196, 506, 4 + i, MAINS[3 + i])
for i in range(5):
    x0 = 12 + i * 202
    panel(x0, 512, x0 + 196, 656, 9 + i, MAINS[8 + i])

# ---- Briefs 14-30 + map ----
BRIEFS = [
 ("Tokyo: Nikkei 61,610, +1.61%, 6th rise", "Xinhua · Kabutan — REPORTED"),
 ("Mumbai: Sensex 83,367, −0.31%, 3rd fall", "BusinessLine — REPORTED"),
 ("Seoul: Kospi 5,518, +3.17%, 6th rise", "Yonhap · KRX — REPORTED"),
 ("Molucca Sea quake M5.4, 04:07 HKT", "HKO, Dec 3 — REPORTED"),
 ("Bougainville: 97.7% vote “remains basis”", "MP Tsiamalili · PINA — REPORTED"),
 ("PNG PM pledges Bougainville pathway", "PINA, Dec 3 — REPORTED"),
 ("Pacific tuna control at risk: transhipment", "PINA, Dec 3 — REPORTED"),
 ("US proposes voluntary tuna-limit transfers", "PINA, Dec 3 — REPORTED"),
 ("Sudan: bread & beans out of reach", "Reuters, Dec 3 — REPORTED"),
 ("Ramaphosa: “ball in DA's court” on coalition", "Reuters 12:50 UTC — REPORTED"),
 ("Gambia: jobs top issue before Sat. vote", "Reuters, Dec 3 — REPORTED"),
 ("S. Africa PMI 48.8: fastest fall in 2026", "S&P Global via Reuters — REPORTED"),
 ("Egypt PMI 46.4: costs at 8-year high", "S&P Global via Reuters — REPORTED"),
 ("Eurozone services PMI holds at 51.4", "S&P Global via Reuters — REPORTED"),
 ("Europe shares edge up: STOXX +0.3%", "Reuters, Dec 3 — REPORTED"),
 ("Gaza force: ~500 troops in 60 days?", "US Maj. Gen. Jeffers, Dec 3 — REPORTED"),
 ("Hormuz tanker mine claim; Riyadh debris hurts 4", "IRGC claim · Saudi officials — CLAIM"),
]
d.text((12, 662), "ALSO ON THURSDAY 3 DECEMBER", font=font(SANS_B, 14), fill=NAVY)
cols_x = [12, 240, 468]
for i, (head, src) in enumerate(BRIEFS):
    col = i % 3
    row = i // 3
    bx = cols_x[col]
    by = 684 + row * 32
    d.text((bx, by), f"{14 + i}", font=font(SANS_B, 11), fill=RED)
    for j, ln in enumerate(fit_lines(d, head, font(SANS_B, 9), 198, 2)):
        d.text((bx + 26, by + j * 11), ln, font=font(SANS_B, 9), fill=INK)
    d.text((bx + 26, by + 22), src, font=font(SANS, 7), fill=GREY)

# Map (stylised dot field + numbered pins for main stories)
mx0, my0, mx1, my1 = 700, 662, 1012, 872
d.rectangle([mx0, my0, mx1, my1], fill=(225, 238, 250), outline=INK, width=1)
d.text((mx0 + 8, my0 + 6), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=NAVY)
d.text((mx0 + 8, my0 + 22), "pins = story numbers 1–13", font=font(SANS, 8), fill=GREY)
for gx in range(mx0 + 14, mx1 - 8, 14):
    for gy in range(my0 + 44, my1 - 10, 12):
        if (gx * 7 + gy * 13) % 5 != 0:
            d.ellipse([gx, gy, gx + 3, gy + 3], fill=(170, 195, 220))
PINS = [(1, 0.62, 0.38), (2, 0.70, 0.48), (3, 0.76, 0.30), (4, 0.60, 0.42),
        (5, 0.46, 0.26), (6, 0.47, 0.28), (7, 0.49, 0.30), (8, 0.20, 0.44),
        (9, 0.14, 0.34), (10, 0.18, 0.32), (11, 0.88, 0.62), (12, 0.92, 0.66),
        (13, 0.50, 0.55)]
for num, fx, fy in PINS:
    px = mx0 + int(fx * (mx1 - mx0))
    py = my0 + 40 + int(fy * (my1 - my0 - 50))
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=1)
    tw = d.textlength(str(num), font=font(SANS_B, 9))
    d.text((px - tw / 2, py - 6), str(num), font=font(SANS_B, 9), fill=(255, 255, 255))

# ---- DATE CHECK ----
dy0 = 878
d.rectangle([12, dy0, 1012, 990], outline=RED, width=3, fill=(255, 255, 255))
d.rectangle([12, dy0, 150, dy0 + 26], fill=RED)
d.text((22, dy0 + 6), "DATE CHECK", font=font(SANS_B, 13), fill=(255, 255, 255))
d.text((160, dy0 + 6), "Every story above happened or was first reported on Thu 3 Dec 2026 (UTC / local date).",
       font=font(SANS_B, 10), fill=INK)
d.text((22, dy0 + 32), "Left out — happened on an earlier day:", font=font(SANS_B, 9), fill=RED)
EXCL = ("Kim–Xi Beijing talks 1–2 Dec · PNG rejects Bougainville 81–25, Wed 2 Dec · Lok Sabha 363–166, Tue 1 Dec · "
        "Buffett dies 96, 1 Dec · Caine dies 93, 1 Dec · Kyiv embassy drone attack, 2 Dec · "
        "Mauritania boat >220 dead, 1 Dec · MLB lockout, 2 Dec · Thaksin acquittal upheld, 2 Dec")
ey = dy0 + 46
for ln in wrap(d, EXCL, font(SANS, 9), 978):
    d.text((22, ey), ln, font=font(SANS, 9), fill=(40, 40, 48))
    ey += 12
d.text((22, ey + 2), "Not yet: RBI decision Fri 4 Dec · Huang hearing outcome · Chess Game 8 result · Kim arrival in Pyongyang · Gambia vote Saturday.",
       font=font(SANS_B, 9), fill=NAVY)
d.text((12, 996), "HOW SURE: REPORTED = carried by the day's wires/officials · CLAIM = one side's account, labelled · ONGOING = still unfolding · Scenes are drawn illustrations, not photos.",
       font=font(SANS, 8), fill=GREY)

img.save("entry.png")
print("saved entry.png", img.size)
