#!/usr/bin/env python3
"""Amber Ledger Nine - render entry.png at build time (PIL, build-time only)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
INK = (24, 20, 16); CREAM = (250, 243, 226); AMBER = (232, 154, 28)
AMBER_D = (176, 106, 8); PAPER = (255, 251, 240); RED = (178, 34, 34)
TEAL = (18, 92, 96); GREY = (92, 82, 70); LINE = (210, 192, 158)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
def B(s): return F("DejaVuSans-Bold.ttf", s)
def R(s): return F("DejaVuSans.ttf", s)
def S(s): return F("DejaVuSerif-Bold.ttf", s)
def C(s): return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf", s)
def CB(s): return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def block(x, y, s, font, maxw, lh, fill=INK, maxlines=99):
    lines = wrap(s, font, maxw)
    assert len(lines) <= maxlines, (s, lines)
    for i, ln in enumerate(lines):
        text(x, y + i * lh, ln, font, fill)
    return y + len(lines) * lh

def rect(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)

# ---------- ALSO strip (top, ink) : 16 short stories, 4 cols x 4 rows ----------
rect(0, 0, W, 122, INK)
text(12, 4, "ALSO FRIDAY", B(15), AMBER)
rect(150, 2, 1012, 23, RED)
text(160, 4, "CLAIM UNVERIFIED \u2014 IRGC: 3 tankers hit mines in Hormuz overnight; not independently verified. AP/Arab News", C(15), PAPER)
also = [
 ("EU: China tyre duties 23.89-24.01%, 5 yrs", CREAM),
 ("Mercosur leaders meet in Montevideo", CREAM),
 ("Abby Choi ex-husband, in-laws: life terms", CREAM),
 ("Ethiopia charter effective 8 Dec", CREAM),
 ("Estonia: may close Baltic to Russia", CREAM),
 ("4 Syrian officers' bodies reach Damascus", CREAM),
 ("Trump: Putin unlikely at Florida G20", CREAM),
 ("Bolton sentencing Fri 09:30 EST", CREAM),
 ("Japan weighs \u00a570tn defence budget", CREAM),
 ("France to back Tesla assisted driving", CREAM),
 ("6 EU banks: \u20ac500m defence infra funds", CREAM),
 ("Tesla rolls assisted driving to China", CREAM),
 ("Kioxia files US listing, \u00a52.2tn buyback", CREAM),
 ("AirAsia carbon surcharge RM2-RM15", CREAM),
 ("Sensex +429.57 to 83,796.94", CREAM),
 ("Also sources: Reuters/AP + wires", AMBER),
]
assert len(also) == 16  # 15 also stories + source note; Hormuz banner above = 16th
for i, (s, col) in enumerate(also):
    cx = 12 + (i % 4) * 253; cy = 26 + (i // 4) * 24
    d.ellipse([cx, cy + 5, cx + 7, cy + 12], fill=AMBER)
    assert d.textlength(s, font=C(15)) <= 238, s
    text(cx + 12, cy, s, C(15), col if col == RED else CREAM)
    if col == RED:
        d.rectangle([cx + 10, cy - 1, cx + 250, cy + 20], outline=RED, width=2)

# ---------- Map (big, top-left) ----------
mx0, my0, mx1, my1 = 10, 130, 502, 432
rect(mx0, my0, mx1, my1, (32, 26, 20), AMBER_D, 3)
for gx in range(mx0 + 41, mx1, 41): d.line([gx, my0, gx, my1], fill=(74, 62, 48), width=1)
for gy in range(my0 + 38, my1, 38): d.line([mx0, gy, mx1, gy], fill=(74, 62, 48), width=1)
# stylised continents (lon/lat -> map px)
def P(lon, lat): return (mx0 + (lon + 170) / 340 * (mx1 - mx0), my0 + (82 - lat) / 140 * (my1 - my0))
continents = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,73),(-75,62),(-65,50),(-70,44),(-76,35),(-81,26),(-84,30),(-90,21),(-97,16),(-105,20),(-114,29),(-122,37),(-124,46),(-132,56),(-152,60),(-165,60)],
 [(-80,9),(-72,12),(-62,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-48,-26),(-57,-34),(-65,-41),(-70,-52),(-74,-50),(-73,-37),(-70,-20),(-75,-15),(-80,-5)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(32,31),(35,28),(43,12),(51,12),(48,5),(40,-6),(39,-18),(33,-27),(26,-34),(18,-33),(12,-18),(9,-1),(9,4),(-8,5),(-17,12)],
 [(-10,36),(-9,43),(-2,49),(0,51),(5,58),(10,57),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(80,73),(105,77),(130,72),(155,70),(178,66),(162,60),(156,51),(142,50),(140,40),(129,33),(122,31),(120,25),(110,20),(107,12),(103,6),(100,8),(97,16),(92,21),(88,22),(80,13),(77,8),(72,20),(66,25),(57,27),(52,29),(48,30),(44,29),(35,36),(27,37),(22,37),(19,40),(12,44),(7,44),(3,42),(-2,37)],
 [(113,-22),(114,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(147,-38),(150,-37),(153,-27),(153,-22),(146,-19),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
]
for poly in continents:
    d.polygon([P(lon, lat) for lon, lat in poly], fill=(214, 156, 62), outline=AMBER)
pins = [(1,138,-4),(2,43,55),(3,-98,39),(4,27,46),(5,34,31),(6,-8,54),(7,78,21),(8,-20,20),
       (9,-122,37),(10,129,35),(11,124,42),(12,45,24),(13,18,56),(14,0,46),(15,36,54)]
for n, lon, lat in pins:
    x, y = P(lon, lat)
    d.ellipse([x-11, y-11, x+11, y+11], fill=RED if n <= 3 else PAPER, outline=INK, width=2)
    text(x, y, str(n), B(13), PAPER if n <= 3 else INK, "mm")
text(mx0 + 10, my1 - 24, "PINS 1-3 HEROES  ·  4-15 SCENES", B(14), CREAM)

# ---------- Heroes (right, stacked) ----------
heroes = [
 ("1 · INDONESIA PAPUA · RIOTS 1-2 DEC · OFFICIAL", "64 DEAD: 62 + 2",
  "Announced Fri: 69 hurt, 11,111 displaced; Wamena 39. Reuters/AP", RED),
 ("2 · RUSSIA SAROV · THU NIGHT 3 DEC · OFFICIAL", "5 DEAD AT SAROV",
  "Disclosed Fri; gunpowder, non-nuclear, radiation normal. Reuters/AP", INK),
 ("3 · US JOBS · NOVEMBER DATA FRIDAY · OFFICIAL", "PAYROLLS -6,000",
  "Vs +90,000 forecast; jobless 4.1% to 4.0%. Oct +144,000. BLS", TEAL),
]
hy = 130
for hi, (kick, head, body, col) in enumerate(heroes):
    rect(512, hy, 1014, hy + 96, (252, 230, 184) if hi == 1 else PAPER, col, 3)
    rect(512, hy, 524, hy + 96, col)
    text(534, hy + 5, kick, B(14), col)
    assert d.textlength(head, font=B(44)) <= 468, head
    text(534, hy + 22, head, B(44), INK)
    assert d.textlength(body, font=C(17)) <= 468, body
    text(534, hy + 72, body, C(17), GREY)
    hy += 102

# ---------- Ticker (thin, middle) ----------
rect(10, 440, 1014, 468, INK)
tick = "KPI  BTC ~$51,100 Fri snapshot  ·  RBI repo 6.00%  ·  Brent ~$93  ·  Gold ~$3,735/oz  ·  STOXX 600 -0.25%"
assert d.textlength(tick, font=B(16)) <= 980
text(512, 454, tick, B(16), AMBER, "mm")

# ---------- Scenes (grid bottom) 12 ----------
scenes = [
 ("4 UKRAINE", "Explosives plant hit", "Kyiv says Sverdlov plant in Dzerzhinsk struck overnight into Friday; 2 industrial sites damaged. Reuters", TEAL),
 ("5 GAZA AID", "'Disaster zones'", "Winter committee Friday urged moving camps to higher ground; 22,500 tents flooded, said Thu. Anadolu", RED),
 ("6 RUSSIA-UK/FR", "Transcript row", "UK envoy Casey called Burnham-Macron transcript fake in Moscow Friday; Paris summoned Russian official. Reuters/AP", INK),
 ("7 INDIA RATES", "RBI hikes 50bp", "Repo rate 5.50% to 6.00% Friday, MPC 5-1; Oct inflation 6.09%, above 6% ceiling. RBI/Reuters", AMBER_D),
 ("8 BITCOIN", "Tests $50,000", "Near $51,100 Friday, lowest since Aug 2024; US spot ETFs lost $715.6m Thursday. CoinDesk/Reuters", AMBER_D),
 ("9 OPENAI", "~$50bn revenue", "WSJ: annualised revenue to Nov ~$50bn, flat 2 months, ~20% below Q4 target; Nvidia ~-4% early. WSJ", INK),
 ("10 S. KOREA", "Yoon term cut", "Seoul appeals court Friday cut Yoon Suk Yeol 30 to 23 years in N. Korea drone case. Reuters/Yonhap", TEAL),
 ("11 N. KOREA", "8,700t submarine", "S. Korean intel disclosed Friday: nuclear sub exterior nearing final build; reactor unclear. Reuters", INK),
 ("12 SAUDI", "Missile intercepted", "Air defences downed Houthi cruise missile toward Riyadh Friday, 2nd night running. Al Jazeera/SPA", RED),
 ("13 OECD", "Growth to 3.2%", "OECD Friday raised global growth forecast to 3.2% for 2026, 3.3% for 2027-28. OECD/Reuters", TEAL),
 ("14 PARIS CONF.", "Shadow fleet talks", "France and UK led ~40-nation Paris conference Friday on Russian shadow fleet sanctions. Reuters", INK),
 ("15 KYIV", "700MW of 1,600MW", "Mayor declared Friday a day of mourning; city at times has 700MW of 1,600MW needed. Reuters", RED),
]
assert len(scenes) == 12
sx0, sy0, cw, ch = 10, 476, 248, 128
for i, (kick, head, body, col) in enumerate(scenes):
    x = sx0 + (i % 4) * (cw + 4); y = sy0 + (i // 4) * (ch + 4)
    dark = False
    rect(x, y, x + cw, y + ch, PAPER, LINE, 2)
    rect(x, y, x + cw, y + 22, col)
    text(x + 8, y + 3, kick, B(14), PAPER)
    lines = wrap(head, CB(27), cw - 16)
    assert len(lines) <= 2, head
    for j, ln in enumerate(lines): text(x + 8, y + 26 + j * 29, ln, CB(27), CREAM if dark else INK)
    by = y + 26 + len(lines) * 29 + 3
    blines = wrap(body, C(17), cw - 16)
    assert by + len(blines) * 17 <= y + ch - 2, (kick, blines)
    for j, ln in enumerate(blines): text(x + 8, by + j * 17, ln, C(17), (222, 210, 188) if dark else GREY)

# ---------- Masthead (amber, bottom-middle) ----------
rect(0, 876, W, H, AMBER)
rect(0, 876, W, 882, INK)
text(512, 890, "THE AMBER LEDGER", S(40), INK, "ma")
text(512, 940, "Friday 4 December 2026", B(21), INK, "ma")
text(512, 966, "Nine  ·  31 stories: 3 + 12 + 16", B(15), INK, "ma")
# date-check quarantine box left, timeline right
rect(12, 890, 252, 1006, INK)
text(22, 894, "DATE CHECK", B(15), AMBER)
block(22, 914, "Quarantined \u22643 Dec: Kyiv mall strike, Nepal missing, WMO El Ni\u00f1o, 1-tanker Hormuz claim.", R(14), 220, 17, CREAM, maxlines=5)
rect(772, 890, 1012, 1006, PAPER, AMBER, 2)
text(782, 894, "TIMELINE (UTC)", B(15), RED)
block(782, 914, "Thu night: Sarov blast. Fri: Papua toll, RBI hike, US jobs. 12:47 quake M5.3 Solomon Is.", R(14), 220, 17, INK, maxlines=5)
text(512, 992, "CLAIM = unverified  ·  real dates shown", R(14), INK, "ma")

img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
print("saved entry.png", img.size)
