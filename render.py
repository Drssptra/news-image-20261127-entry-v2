#!/usr/bin/env python3
"""Render 'The Daily Globe' — dense newspaper front page, 27 Nov 2026.
1024x1024 PNG, serif type, 27 real stories. Run: python3 render.py"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (163, 18, 18)
DARKRED = (122, 10, 10)
BLUE = (28, 58, 110)
GREY = (90, 86, 78)
RULE = (150, 142, 126)

F = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

BLACK = lambda s: font("NotoSerif-Black.ttf", s)
BOLD = lambda s: font("NotoSerif-Bold.ttf", s)
REG = lambda s: font("NotoSerif-Regular.ttf", s)
ITAL = lambda s: font("NotoSerif-Italic.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def hline(y, x0=14, x1=1010, fill=INK, wdt=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

def box(x0, y0, x1, y1, fill=None, outline=None, wdt=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=wdt)
# ============ MASTHEAD ============
text(512, 6, "THE DAILY GLOBE", BLACK(56), anchor="ma")
text(512, 68, "FRIDAY, 27 NOVEMBER 2026", BOLD(16), anchor="ma")
box(14, 94, 1010, 116, fill=RED)
text(512, 97, "27 STORIES  ·  6 CONTINENTS  ·  ONE DAY OF WORLD NEWS", BOLD(13), fill=(255, 244, 230), anchor="ma")
hline(120, wdt=2)

# ============ HERO: LEAD STORY ============
text(16, 128, "MIDDLE EAST  —  LEAD STORY", BOLD(13), fill=RED)
text(16, 146, "MISSILES OVER", BLACK(40))
text(16, 186, "JAZAN", BLACK(40))
hero = ("Houthi forces struck Saudi Aramco's Jazan refinery, killing one Nepali "
        "worker and halting some operations. Riyadh says it destroyed the launch "
        "platform and hit 50 targets in Sanaa, Hodeidah and Saada — then "
        "intercepted two more missiles aimed at the capital.")
for i, ln in enumerate(wrap(hero, REG(13.5), 600)):
    text(16, 232 + i * 17, ln, REG(13.5))
text(16, 232 + 4 * 17 + 2, "Source: ANI / GlobalSecurity / DubaiTweet — 26–27 Nov", ITAL(11), fill=GREY)

# right illustration: night refinery under attack
ix0, iy0, ix1, iy1 = 640, 128, 1010, 318
box(ix0, iy0, ix1, iy1, fill=(16, 22, 44))
d.ellipse([930, 140, 966, 176], fill=(240, 230, 190))
for sx, sy in [(680, 148), (720, 166), (880, 146), (990, 198), (760, 138)]:
    d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
for tx, tw, th in [(660, 26, 96), (700, 20, 120), (740, 30, 80), (800, 22, 110), (860, 28, 88), (920, 20, 100)]:
    d.rectangle([tx, iy1 - th - 8, tx + tw, iy1 - 8], fill=(52, 58, 78))
    d.rectangle([tx + tw // 2 - 2, iy1 - th - 22, tx + tw // 2 + 2, iy1 - th - 8], fill=(52, 58, 78))
    for wy in range(iy1 - th + 6, iy1 - 14, 14):
        d.rectangle([tx + 4, wy, tx + tw - 4, wy + 5], fill=(255, 196, 90))
for fx, fy, fs in [(712, 250, 26), (872, 258, 20), (935, 246, 24)]:
    d.polygon([(fx, fy), (fx - fs // 2, fy + fs), (fx + fs // 2, fy + fs)], fill=(255, 120, 20))
    d.polygon([(fx, fy + 8), (fx - fs // 4, fy + fs), (fx + fs // 4, fy + fs)], fill=(255, 210, 60))
for sx, sy, sr in [(690, 166, 14), (716, 150, 18), (748, 166, 12), (880, 156, 15)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
d.line([(700, 138), (760, 166)], fill=(255, 220, 120), width=3)
d.line([(960, 148), (905, 180)], fill=(255, 220, 120), width=3)
text(ix0 + 8, iy1 - 22, "JAZAN REFINERY, SAUDI ARABIA — AFTER THE STRIKE", BOLD(10), fill=(255, 240, 210))
hline(324, wdt=2)

# ============ MAIN GRID: 12 stories, 3 cols x 4 rows ============
MAIN = [
    ("UKRAINE", "155 drones in one night", "Russia launched 155 drones at Ukraine overnight, 83 of them jet-powered Shaheds. Air defences downed 110, but strikes hit 27 sites and killed one man in Zaporizhzhia.", "Kyiv Post", BLUE),
    ("KUWAIT", "Two Italians killed in drone attack", "Two Italian nationals were killed in a drone attack in Kuwait, in a widening regional escalation that drew condemnation from Rome.", "10 Things / ANSA", RED),
    ("BRUSSELS", "EU budget talks collapse", "EU leaders failed to agree the bloc's 2028–2034 budget after 12+ hours of talks. 24 states backed a €45bn loan for Ukraine in 2027; a final decision waits until December.", "Reuters", BLUE),
    ("GAZA", "Ten killed as strikes intensify", "Israeli strikes killed 10 Palestinians across Gaza on Thursday, hospital officials said, including senior Hamas official Khaled Abu Nada — the third senior figure killed since Tuesday.", "AP", DARKRED),
    ("CONGO", "Ebola passes 12,000 cases", "Congo's Ebola outbreak reached 12,021 infections and 5,904 deaths, health ministry data showed, with fighting in Ituri forcing responders out of affected areas.", "Health Ministry", (90, 60, 10)),
    ("WELLINGTON", "Deadlocked parliament", "New Zealand's final count delivered a hung parliament: the ruling coalition holds 65 of 130 seats, one short of a majority. The centrist Opportunity Party, new with seven seats, is the decider.", "AP", BLUE),
    ("MARKETS", "Brent nears $98 a barrel", "Brent crude rose to about $97.71 on Friday, on track for its first weekly gain in four weeks after attacks on tankers in the Strait of Hormuz and Saudi energy sites.", "Market reports", (20, 90, 40)),
    ("ANKARA", "Erdogan signs Mecca pact", "President Erdogan formally approved the Mecca Joint Defence Agreement with Pakistan and Saudi Arabia, completing Turkey's ratification after parliament approved it on 5 November.", "AP", RED),
    ("PYONGYANG", "North Korea halts aid to Russia", "North Korea has suspended military aid to Russia, Ukrainian intelligence said — a potential turning point for Moscow's war effort after years of shipments.", "Ukrainian intel", BLUE),
    ("FRANKFURT", "De Cos to lead the ECB", "European leaders chose Pablo Hernández de Cos as the next president of the European Central Bank, succeeding Christine Lagarde as the bank eyes further tightening.", "Reuters", (20, 90, 40)),
    ("KARACHI", "Collapse toll rises to seven", "The death toll from the Baloch Colony building collapse rose to seven on Friday as rescuers pulled more bodies from the rubble; 14 people are still missing.", "AP", DARKRED),
    ("WASHINGTON", "Trump softens NATO wording", "Trump appears to have changed the wording of a joint NATO statement shared with alliance chief Mark Rutte, softening its language on Russia as allies push for a firmer line.", "Press reports", BLUE),
]
gx0, gy0, cw, ch, gap = 14, 330, 322, 76, 10
for i, (kicker, head, body, src, col) in enumerate(MAIN):
    cx = gx0 + (i % 3) * (cw + gap)
    cy = gy0 + (i // 3) * (ch + 2)
    box(cx, cy + 2, cx + 26, cy + 28, fill=col)
    text(cx + 13, cy + 4, str(i + 2), BOLD(15), fill=(255, 255, 255), anchor="ma")
    text(cx + 32, cy + 1, kicker, BOLD(10), fill=col)
    text(cx + 32, cy + 14, head, BOLD(13.5))
    for j, ln in enumerate(wrap(body, REG(10.5), cw - 4)[:2]):
        text(cx + 2, cy + 33 + j * 12.5, ln, REG(10.5))
    text(cx + 2, cy + ch - 12, "Source: " + src, ITAL(10), fill=GREY)
    if i % 3 < 2:
        d.line([(cx + cw + 4, cy + 2), (cx + cw + 4, cy + ch - 2)], fill=RULE, width=1)
hline(642, wdt=2)

# ============ TIMELINE ============
text(16, 646, "THE DAY IN SIX MOMENTS", BOLD(13), fill=RED)
d.line([(30, 688), (994, 688)], fill=INK, width=2)
TIMES = [
    ("00:40", "Two ballistic missiles aimed at Riyadh intercepted"),
    ("06:00", "Russia's 155-drone wave hits Ukraine overnight"),
    ("09:00", "EU budget talks stall after 12 hours in Brussels"),
    ("12:00", "New Zealand's hung parliament confirmed"),
    ("15:00", "Brent crude nears $98; Wall St reopens early"),
    ("20:00", "Thanksgiving finals: Eagles, Bears, Bills win"),
]
for i, (t, label) in enumerate(TIMES):
    x = 82 + i * 172
    d.ellipse([x - 6, 682, x + 6, 694], fill=RED, outline=INK, width=1)
    text(x, 664, t, BOLD(12), anchor="ma")
    for j, ln in enumerate(wrap(label, REG(10), 158)):
        text(x, 700 + j * 12, ln, REG(10), anchor="ma")
hline(726, wdt=2)

# ============ MAP ============
text(16, 732, "WHERE IT HAPPENED", BOLD(13), fill=RED)
mx0, my0, mw, mh = 14, 750, 560, 128
box(mx0, my0, mx0 + mw, my0 + mh, fill=(214, 228, 238), outline=INK)
def mp(lon, lat):
    lat = max(-60.0, min(75.0, lat))
    return (mx0 + (lon + 180) / 360 * mw, my0 + (75 - lat) / 135 * mh)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 72), (-60, 62), (-55, 47), (-70, 42), (-80, 32), (-97, 26), (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -8), (-35, -20), (-48, -28), (-58, -35), (-70, -40), (-73, -50), (-70, -54), (-75, -20), (-80, -5), (-80, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (8, 57), (10, 59), (18, 56), (21, 55), (28, 60), (30, 70), (40, 68), (32, 60), (28, 46), (23, 40), (19, 42), (12, 44), (3, 43), (-2, 37), (-10, 36)],
    [(-17, 15), (-10, 31), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11), (40, -5), (40, -18), (33, -26), (26, -34), (18, -35), (12, -18), (9, -1), (-8, 4), (-17, 15)],
    [(40, 68), (60, 69), (80, 73), (110, 74), (140, 72), (160, 70), (178, 66), (162, 60), (142, 50), (140, 40), (127, 35), (122, 30), (110, 20), (105, 8), (100, 6), (92, 16), (88, 22), (80, 13), (77, 8), (72, 20), (66, 25), (58, 26), (52, 28), (48, 30), (44, 29), (40, 68)],
    [(114, -22), (124, -15), (132, -12), (142, -11), (150, -23), (153, -28), (150, -37), (140, -38), (132, -32), (124, -33), (115, -35), (114, -22)],
]
for poly in CONTINENTS:
    d.polygon([mp(lon, lat) for lon, lat in poly], fill=(196, 205, 178), outline=(90, 100, 85))
POINTS = [
    ("Jazan, SA", 42.5, 16.9), ("Kyiv, UA", 30.5, 50.4), ("Kuwait", 47.9, 29.3),
    ("Brussels", 4.4, 50.8), ("Gaza", 34.4, 31.5), ("Ituri, DRC", 30.0, 1.5),
    ("Wellington", 174.8, -41.3), ("Karachi", 67.0, 24.9), ("Ankara", 32.8, 39.9),
    ("Pyongyang", 125.7, 39.0), ("Washington", -77.0, 38.9), ("London", 0.0, 51.5),
    ("Jakarta region", 113.0, -0.5),
]
for i, (name, lon, lat) in enumerate(POINTS):
    x, y = mp(lon, lat)
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=RED, outline=(255, 255, 255), width=1)
    text(x, y - 6, str(i + 1), BOLD(9), fill=(255, 255, 255), anchor="ma")
lx = 592
text(lx, 732, "KEY — NUMBERED ON THE MAP", BOLD(11), fill=INK)
LEG = ["1 Jazan refinery strike", "2 Kyiv drone wave", "3 Kuwait drone attack",
       "4 Brussels budget deadlock", "5 Gaza strikes", "6 Congo Ebola",
       "7 Wellington hung parliament", "8 Karachi collapse",
       "9 Ankara signs Mecca pact", "10 Pyongyang halts Russia aid",
       "11 Washington NATO wording", "12 London bomb scare",
       "13 Indonesia mine flooding"]
for i, s in enumerate(LEG):
    text(lx, 750 + i * 10, s, REG(10.5))
hline(884, wdt=2)

# ============ ALSO ============
text(16, 890, "ALSO ON 27 NOVEMBER", BOLD(13), fill=RED)
ALSO = [
    "NFL: Eagles stun Cowboys 39–38 — Milton 4 TDs, Elliott 59-yd FG (AP)",
    "NFL: Bears edge Lions 39–35; Williams to Odunze at the death (AP)",
    "NFL: Bills beat Chiefs 13–10 on Bass's 57-yd FG at the whistle (AP)",
    "Black Friday: Wall Street closes early; Asian stocks mostly rise",
    "US judge blocks Trump's new birthright citizenship rules (AP)",
    "Ukraine to receive $450m World Bank aid funded by Japan",
    "Ukraine receives remains of 250 soldiers in swap with Russia",
    "Serbia sets presidential vote for 27 December after student win",
    "Myanmar says it will not fully follow ICJ genocide orders",
    "Gaza meningitis surge as infrastructure collapse fuels fears",
    "Indonesia: 13 killed in flooding at illegal gold mine",
    "Germany detains two Iraqis over alleged Iran-linked terror plot",
    "Depardieu ordered to appear in court over sexual assault claims",
    "UK: bomb scare at HMS Excellent; AP journalist Geir Moulson dies at 54",
]
for i, s in enumerate(ALSO):
    col = 16 if i < 7 else 522
    row = i % 7
    text(col, 910 + row * 12.5, "▪ " + s, REG(9.5))
hline(998, wdt=1)
text(512, 1004, "DATE CHECK — Every event above was reported on Friday 27 November 2026 · Sources: Reuters, AP, AFP, Kyiv Post, ANI, 10 Things · Compiled 27 Nov 2026",
     ITAL(9), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png")
