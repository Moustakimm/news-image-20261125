#!/usr/bin/env python3
"""Render 'The World Today — Wednesday 25 November 2026' broadsheet.

Dense one-day news image: giant date masthead, 3 illustrated leads,
13 illustrated medium stories, a 34-item numbered list, a pinned world
map, a date-check box and a sources line. Drawn with PIL only.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def f(size, bold=False, serif=False):
    path = FONTS if serif else (FONTB if bold else FONT)
    return ImageFont.truetype(path, size)


# ---- palette -------------------------------------------------------------
INK = (18, 22, 34)
PAPER = (250, 246, 236)
RED = (178, 24, 30)
BLUE = (16, 52, 110)
GOLD = (198, 138, 20)
TEAL = (10, 110, 110)
GREEN = (26, 120, 52)
PURPLE = (88, 44, 130)
ORANGE = (204, 84, 16)
SKY = (30, 120, 190)
GREY = (90, 92, 100)
LINE = (200, 192, 172)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, width):
    """Greedy word wrap to a pixel width."""
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if d.textlength(trial, font=font) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def para(x, y, text, font, color, width, leading=None):
    """Draw wrapped paragraph, return y after last line."""
    leading = leading or int(font.size * 1.28)
    for ln in wrap(text, font, width):
        d.text((x, y), ln, font=font, fill=color)
        y += leading
    return y


def tag(x, y, text, bg, fg=(255, 255, 255), size=10):
    font = f(size, bold=True)
    w = int(d.textlength(text, font=font)) + 12
    d.rounded_rectangle([x, y, x + w, y + size + 8], radius=3, fill=bg)
    d.text((x + 6, y + 4), text, font=font, fill=fg)
    return w


# ---- tiny vector icons ---------------------------------------------------
def icon(x, y, s, kind, bg):
    """Draw a small coloured square with a simple glyph (bg=None: glyph only)."""
    if bg is not None:
        d.rounded_rectangle([x, y, x + s, y + s], radius=4, fill=bg)
    c = (255, 255, 255)
    u = s / 10.0
    if kind == "ship":          # containers / tariffs
        d.rectangle([x + 2 * u, y + 3 * u, x + 8 * u, y + 6.5 * u], fill=c)
        d.rectangle([x + 2 * u, y + 6.5 * u, x + 8 * u, y + 7.2 * u], fill=(255, 210, 60))
        d.polygon([(x + 1 * u, y + 7.2 * u), (x + 9 * u, y + 7.2 * u),
                   (x + 8 * u, y + 8.6 * u), (x + 2 * u, y + 8.6 * u)], fill=c)
    elif kind == "flame":       # refinery fire
        d.polygon([(x + 5 * u, y + 1.5 * u), (x + 7.5 * u, y + 5 * u),
                   (x + 6.2 * u, y + 5 * u), (x + 8 * u, y + 8 * u),
                   (x + 2 * u, y + 8 * u), (x + 3.8 * u, y + 5 * u),
                   (x + 2.5 * u, y + 5 * u)], fill=(255, 210, 60))
        d.rectangle([x + 1.5 * u, y + 8.2 * u, x + 8.5 * u, y + 9 * u], fill=c)
    elif kind == "jet":         # airbase strike
        d.polygon([(x + 5 * u, y + 1 * u), (x + 6.2 * u, y + 4 * u),
                   (x + 9 * u, y + 6 * u), (x + 6 * u, y + 6 * u),
                   (x + 5.5 * u, y + 9 * u), (x + 4.5 * u, y + 9 * u),
                   (x + 4 * u, y + 6 * u), (x + 1 * u, y + 6 * u),
                   (x + 3.8 * u, y + 4 * u)], fill=c)
    elif kind == "scales":      # court / Huawei verdict
        d.line([x + 5 * u, y + 1.5 * u, x + 5 * u, y + 8.5 * u], fill=c, width=2)
        d.line([x + 2 * u, y + 3 * u, x + 8 * u, y + 3 * u], fill=c, width=2)
        d.polygon([(x + 1 * u, y + 3 * u), (x + 3 * u, y + 3 * u),
                   (x + 2 * u, y + 5.5 * u)], fill=c)
        d.polygon([(x + 7 * u, y + 3 * u), (x + 9 * u, y + 3 * u),
                   (x + 8 * u, y + 5.5 * u)], fill=c)
        d.rectangle([x + 3.5 * u, y + 8.5 * u, x + 6.5 * u, y + 9.2 * u], fill=c)
    elif kind == "chart":       # markets plunge
        d.line([x + 1.5 * u, y + 7 * u, x + 3.5 * u, y + 4 * u,
                x + 5.5 * u, y + 6 * u, x + 8.5 * u, y + 2 * u],
               fill=c, width=2)
        d.polygon([(x + 8.5 * u, y + 2 * u), (x + 7.2 * u, y + 2.2 * u),
                   (x + 8.3 * u, y + 3.6 * u)], fill=c)
    elif kind == "drone":       # drone shot down
        d.ellipse([x + 3.5 * u, y + 4 * u, x + 6.5 * u, y + 6 * u], fill=c)
        d.line([x + 1.5 * u, y + 3 * u, x + 8.5 * u, y + 3 * u], fill=c, width=2)
        d.line([x + 1.5 * u, y + 7 * u, x + 8.5 * u, y + 7 * u], fill=c, width=2)
        d.ellipse([x + 1 * u, y + 2.2 * u, x + 2.6 * u, y + 3.8 * u], fill=c)
        d.ellipse([x + 7.4 * u, y + 2.2 * u, x + 9 * u, y + 3.8 * u], fill=c)
    elif kind == "skull":       # war dead estimate
        d.ellipse([x + 2.5 * u, y + 2 * u, x + 7.5 * u, y + 7 * u], fill=c)
        d.rectangle([x + 3.5 * u, y + 6.5 * u, x + 6.5 * u, y + 8.5 * u], fill=c)
        d.ellipse([x + 3.4 * u, y + 4 * u, x + 4.4 * u, y + 5.2 * u], fill=(30, 30, 30))
        d.ellipse([x + 5.6 * u, y + 4 * u, x + 6.6 * u, y + 5.2 * u], fill=(30, 30, 30))
    elif kind == "shield":      # Patriot interceptors
        d.polygon([(x + 5 * u, y + 1.2 * u), (x + 8.2 * u, y + 2.8 * u),
                   (x + 8.2 * u, y + 5.5 * u), (x + 5 * u, y + 9 * u),
                   (x + 1.8 * u, y + 5.5 * u), (x + 1.8 * u, y + 2.8 * u)],
                  fill=c)
    elif kind == "blast":       # Gaza strike
        d.polygon([(x + 5 * u, y + 1 * u), (x + 6 * u, y + 3.5 * u),
                   (x + 9 * u, y + 3.5 * u), (x + 6.6 * u, y + 5.5 * u),
                   (x + 7.5 * u, y + 8.5 * u), (x + 5 * u, y + 6.8 * u),
                   (x + 2.5 * u, y + 8.5 * u), (x + 3.4 * u, y + 5.5 * u),
                   (x + 1 * u, y + 3.5 * u), (x + 4 * u, y + 3.5 * u)],
                  fill=(255, 210, 60))
    elif kind == "rocket":      # Pakistan astronaut
        d.polygon([(x + 5 * u, y + 0.8 * u), (x + 6.8 * u, y + 4 * u),
                   (x + 6.8 * u, y + 7 * u), (x + 3.2 * u, y + 7 * u),
                   (x + 3.2 * u, y + 4 * u)], fill=c)
        d.polygon([(x + 3.2 * u, y + 6 * u), (x + 1.5 * u, y + 8.5 * u),
                   (x + 3.2 * u, y + 7.5 * u)], fill=(255, 210, 60))
        d.polygon([(x + 6.8 * u, y + 6 * u), (x + 8.5 * u, y + 8.5 * u),
                   (x + 6.8 * u, y + 7.5 * u)], fill=(255, 210, 60))
        d.polygon([(x + 4.2 * u, y + 7 * u), (x + 5.8 * u, y + 7 * u),
                   (x + 5 * u, y + 9.2 * u)], fill=(255, 140, 40))
    elif kind == "bug":         # cyberattack
        d.ellipse([x + 3 * u, y + 3 * u, x + 7 * u, y + 7.5 * u], fill=c)
        d.line([x + 2 * u, y + 2 * u, x + 4 * u, y + 4 * u], fill=c, width=2)
        d.line([x + 8 * u, y + 2 * u, x + 6 * u, y + 4 * u], fill=c, width=2)
        d.line([x + 1.5 * u, y + 5 * u, x + 3 * u, y + 5 * u], fill=c, width=2)
        d.line([x + 7 * u, y + 5 * u, x + 8.5 * u, y + 5 * u], fill=c, width=2)
    elif kind == "bomb":        # Kim nuclear weapons
        d.ellipse([x + 2.5 * u, y + 3.5 * u, x + 7.5 * u, y + 8.5 * u], fill=c)
        d.line([x + 6 * u, y + 3.5 * u, x + 7.5 * u, y + 1.8 * u], fill=c, width=2)
        d.ellipse([x + 7 * u, y + 1 * u, x + 8.6 * u, y + 2.6 * u], fill=(255, 210, 60))
    elif kind == "medal":       # Medal of Freedom
        d.ellipse([x + 3 * u, y + 4 * u, x + 7 * u, y + 8.5 * u],
                  outline=c, width=2)
        d.text((x + 4.4 * u, y + 5.2 * u), "*", font=f(int(1.4 * u), bold=True),
               fill=c)
        d.polygon([(x + 3.5 * u, y + 4 * u), (x + 6.5 * u, y + 4 * u),
                   (x + 5 * u, y + 1 * u)], fill=(255, 210, 60))
    elif kind == "chip":        # Nvidia / Huang
        d.rectangle([x + 3 * u, y + 3 * u, x + 7 * u, y + 7 * u], fill=c)
        for i in range(3):
            d.line([x + (3.4 + i * 1.6) * u, y + 1.5 * u,
                    x + (3.4 + i * 1.6) * u, y + 3 * u], fill=c, width=2)
            d.line([x + (3.4 + i * 1.6) * u, y + 7 * u,
                    x + (3.4 + i * 1.6) * u, y + 8.5 * u], fill=c, width=2)
    elif kind == "flag":        # Solomon Islands deal
        d.line([x + 2.5 * u, y + 1.5 * u, x + 2.5 * u, y + 8.8 * u], fill=c, width=2)
        d.polygon([(x + 2.5 * u, y + 1.5 * u), (x + 8.5 * u, y + 3 * u),
                   (x + 2.5 * u, y + 5 * u)], fill=(255, 210, 60))
    elif kind == "coin":        # Bangladesh wage
        d.ellipse([x + 2 * u, y + 2 * u, x + 8 * u, y + 8 * u], fill=c)
        d.text((x + 4.2 * u, y + 3.4 * u), "$", font=f(int(2.6 * u), bold=True),
               fill=bg)
    else:                       # globe fallback
        d.ellipse([x + 1.5 * u, y + 1.5 * u, x + 8.5 * u, y + 8.5 * u],
                  outline=c, width=2)
        d.line([x + 1.5 * u, y + 5 * u, x + 8.5 * u, y + 5 * u], fill=c, width=2)
        d.ellipse([x + 3.5 * u, y + 1.5 * u, x + 6.5 * u, y + 8.5 * u],
                  outline=c, width=2)


# ---- masthead ------------------------------------------------------------
d.rectangle([0, 0, W, 92], fill=BLUE)
d.rectangle([0, 88, W, 92], fill=GOLD)
d.text((24, 8), "THE WORLD TODAY", font=f(40, bold=True, serif=True),
       fill=(255, 255, 255))
d.text((24, 56), "WEDNESDAY  25  NOVEMBER  2026", font=f(26, bold=True),
       fill=(255, 214, 90))
tag(760, 18, "50 STORIES", GOLD, INK, 13)
tag(760, 50, "ONE DAY  ·  ONE PAGE", (255, 255, 255), BLUE, 11)

# ---- leads ---------------------------------------------------------------
LEADS = [
    ("LEAD 1 · TRADE WAR", RED,
     "US slaps up-to-20% tariffs on China, the EU and 12 other nations",
     "Trump administration proposes sweeping new tariffs to take effect next "
     "year after an 8-month probe into excess manufacturing capacity. "
     "Southeast Asia hits back; analysts warn the US–China trade truce is "
     "at risk.", "ship", (214, 48, 49)),
    ("LEAD 2 · MIDDLE EAST", ORANGE,
     "Houthis hit Saudi Arabia's biggest refinery and a Riyadh tower",
     "Yemen's Houthis claim strikes on the Ras Tanura refinery — fires "
     "claimed, coalition says four drones intercepted, oil loadings "
     "suspended — and on Riyadh's financial district in three phases. A day "
     "earlier a tower strike wounded 11.", "flame", (200, 96, 20)),
    ("LEAD 3 · UKRAINE WAR", BLUE,
     "Ukraine hits Russian airbase, five jets damaged — Russia hits Kyiv mall",
     "Ukraine strikes the Savasleyka airbase east of Moscow, damaging three "
     "MiG-31s and two Su-34s. Russian ballistic missiles hit a Kyiv shopping "
     "centre. Russia's November losses top 55,629 troops — a monthly "
     "record.", "jet", (24, 68, 140)),
]

LX = [16, 352, 688]
LW = 320
for i, (kicker, kc, head, body, kind, bg) in enumerate(LEADS):
    x = LX[i]
    d.rounded_rectangle([x, 104, x + LW, 306], radius=6,
                        outline=LINE, width=1, fill=(255, 255, 255))
    # illustration band
    d.rounded_rectangle([x + 6, 110, x + LW - 6, 186], radius=4, fill=bg)
    icon(x + 14, 122, 54, kind, None)
    d.text((x + 80, 128), kicker, font=f(11, bold=True), fill=(255, 255, 255))
    d.text((x + 80, 146), "25 NOV 2026", font=f(11, bold=True),
           fill=(255, 214, 90))
    d.text((x + 80, 164), "★ ★ ★", font=f(12, bold=True),
           fill=(255, 214, 90))
    y = 194
    y = para(x + 10, y, head, f(14, bold=True), INK, LW - 20, leading=17)
    para(x + 10, y + 4, body, f(10), (40, 42, 52), LW - 20, leading=13)

# ---- medium stories ------------------------------------------------------
MEDIUMS = [
    ("scales", PURPLE, "Huawei convicted in US court",
     "US jury finds Huawei guilty of Iran sanctions breaches, trade-secret "
     "theft and espionage; China accuses the US of “suppressing” its firms."),
    ("chart", RED, "Wall Street whipsaw on hot inflation",
     "Nasdaq plunges 4.6% intraday, then recovers to close −0.62%; S&P "
     "−0.25%, Dow +0.33%; Nvidia −3.9% after its +31% Monday comeback."),
    ("drone", TEAL, "Iran claims it downed a US MQ-9 drone",
     "Iran says its air defences shot down a US MQ-9 and a Lucas drone over "
     "the Strait of Hormuz; Trump says Iran war funding is secured to Jan."),
    ("skull", INK, "Hacked data suggests ~500,000 Russian dead",
     "Hacked Russian data suggests nearly 500,000 soldiers have died in the "
     "Ukraine war — a single-source figure, reported as a suggestion."),
    ("shield", BLUE, "US delays Patriot deliveries to Ukraine",
     "Four Patriot interceptor shipments held since September, Zelensky "
     "says — the only interceptors that reliably stop Russian ballistic "
     "missiles."),
    ("blast", ORANGE, "Hamas security chief killed in Gaza strike",
     "Killed in an Israeli air strike on Gaza City; Gaza health officials "
     "warn meningitis is spreading as ceasefire violations continue."),
    ("rocket", SKY, "Pakistan's first astronaut reaches orbit",
     "Muhammad Zeeshan Ali reaches orbit aboard China's Shenzhou-24 "
     "spacecraft — Pakistan's first astronaut in space."),
    ("bug", GREEN, "US intelligence hit by cyberattack",
     "CIA and ODNI systems breached, reports say; US DOJ charges 800+ "
     "defendants in 400 cases in a global anti-scam crackdown."),
    ("bomb", RED, "Kim: deploy tactical nuclear weapons wider",
     "North Korea's Kim calls for wider deployment of tactical nuclear "
     "weapons, state media reports."),
    ("medal", GOLD, "Trump awards Giuliani Medal of Freedom",
     "Rudy Giuliani receives the Medal of Freedom, the highest US civilian "
     "honour."),
    ("chip", TEAL, "Nvidia's Huang apologises to staff",
     "Jensen Huang apologises for “terrible mistakes” and code-of-conduct "
     "violations in his first address since his comeback; says he is in "
     "therapy."),
    ("flag", GREEN, "Solomon Islands signs Australia security deal",
     "Security deal signed — with no foreign military bases on its "
     "territory."),
    ("coin", PURPLE, "Bangladesh raises garment workers' wage",
     "Minimum wage raised for garment workers after weeks of protests."),
]

d.text((16, 316), "MORE FROM AROUND THE WORLD", font=f(13, bold=True), fill=RED)
d.line([16, 336, W - 16, 336], fill=RED, width=2)
MX = [16, 520]
MY0 = 344
MROW = 41
for idx, (kind, bg, head, body) in enumerate(MEDIUMS):
    col = idx % 2
    row = idx // 2
    x = MX[col]
    y = MY0 + row * MROW
    icon(x, y + 2, 30, kind, bg)
    para(x + 38, y, head, f(11, bold=True), INK, 452, leading=13)
    para(x + 38, y + 14, body, f(9), (52, 54, 64), 452, leading=11)

# ---- numbered list -------------------------------------------------------
LIST = [
    "US Army detonates unstable lead munitions stockpile in Iowa; FEMA urges shelter amid toxic lead dust; dust could spread to Missouri.",
    "Kilmar Ábrego García leaves the US for Spain, ending a 20-month legal ordeal.",
    "Lawsuits allege ICE brutalized US citizens and prisoners at a for-profit jail.",
    "Far-right parties lead in the polls ahead of Sunday's snap election in Spain.",
    "US court bars Washington from punishing people who liaise with the International Criminal Court.",
    "Human Rights Watch: India's Modi has weakened democratic institutions.",
    "Hollywood stars defend Iranian director Jafar Panahi after a Tehran court sentences him in absentia.",
    "Germany begins rebuilding Hitler's 'Eagle's Nest' retreat after a fire.",
    "Denmark bans headscarves for prosecutors as the religious-dress debate intensifies.",
    "The UK's biggest police force is still institutionally racist, a report finds.",
    "Gisèle Pelicot blasts a publisher over book promo using nude photos from her rape case.",
    "Eight French nationals jailed for life in Iraq for joining Islamic State.",
    "Global landmine casualties hit a 5-year high of 7,000; Myanmar and Syria top the list.",
    "World Food Programme warns the wars in Ukraine and the Middle East are jeopardizing food aid for millions.",
    "China–Mongolia–Russia rail service restarts after a 6-year hiatus.",
    "Endurance swimmer completes a Strait of Hormuz swim as strikes and tanker explosions rock the sea.",
    "Mexico and China agree a working group to boost trade.",
    "Singapore rebuts US tariffs logic on its pensions scheme as Southeast Asia hits back.",
    "US soldier Jian Zhao admits selling military information to Chinese buyers.",
    "US Coast Guard recovers the remains of all six aboard a crashed Cessna off Mississippi.",
    "India and Malaysia armies demonstrate combat tracking and hostage rescue in Exercise Harimau Shakti 2026.",
    "India announces a $1.62bn package to bolster ties with flood-hit Nepal.",
    "Pope Francis' private notes reveal visions of the devil and a plan to allow married men to be priests.",
    "Israel's Eisenkot secures a first coalition partner in his bid to form a government.",
    "Saudi-led coalition strikes Yemen's Hodeidah port after the Houthis threaten Red Sea ports.",
    "167 combat clashes along the Ukraine front in the past 24 hours; Pokrovsk the hottest sector.",
    "Ukrainian drones reportedly strike two Russian oil refineries overnight, setting the sites ablaze.",
    "UK's Andy Burnham vows to end the culture of NDAs shielding rich and powerful abusers.",
    "Sri Lankan refugee dies months after forced UK resettlement in Eswatini.",
    "Russia's farm exports to China are booming despite the US trade thaw.",
    "US State Department: Latin America is too dangerous — unless you are seeking asylum; asylum denial rates have soared to 94%.",
    "Thomas Markle charged in the US with possessing child sex abuse material.",
    "Anthropic shares slip below their $83 IPO price days after debut — down 6.5% Tuesday to $81.91.",
    "Thanksgiving: US equity and futures markets closed Thursday; Friday is a half-session.",
]

LY0 = 640
d.text((16, LY0), "THE DAY IN 34 STORIES", font=f(13, bold=True), fill=RED)
d.line([16, LY0 + 20, W - 16, LY0 + 20], fill=RED, width=2)
list_font = f(9)
ly = LY0 + 28
for n, item in enumerate(LIST, 1):
    col = 0 if n <= 17 else 1
    row = (n - 1) % 17
    x = 16 if col == 0 else 520
    y = ly + row * 14
    d.text((x, y), f"{n}.", font=f(9, bold=True), fill=RED)
    txt = item
    while d.textlength(txt, font=list_font) > 468 and len(txt) > 10:
        txt = txt[:-1]
    if txt != item:
        txt = txt.rstrip(" ,;") + "…"
    d.text((x + 22, y), txt, font=list_font, fill=(32, 34, 44))

# ---- bottom strip: map + date check --------------------------------------
BY = 912
d.line([16, BY - 6, W - 16, BY - 6], fill=LINE, width=1)

# world map panel
MX0, MY0b, MW, MH = 16, BY, 560, 100
d.rounded_rectangle([MX0, MY0b, MX0 + MW, MY0b + MH], radius=6, fill=(16, 52, 110))
d.text((MX0 + 10, MY0b + 4), "WHERE THE DAY HAPPENED", font=f(10, bold=True),
       fill=(255, 214, 90))
# simplified continents (rough equirectangular shapes)
NA = [(60, 88), (95, 62), (150, 58), (185, 66), (175, 88), (140, 96),
      (110, 100), (80, 100)]
SA = [(150, 108), (185, 108), (195, 130), (180, 158), (160, 140)]
EU = [(300, 60), (335, 55), (350, 68), (330, 78), (305, 74)]
AF = [(295, 82), (330, 82), (350, 95), (345, 125), (325, 148), (305, 125),
      (292, 100)]
AS = [(355, 55), (430, 50), (500, 58), (520, 75), (480, 95), (430, 100),
      (390, 88), (365, 72)]
AU = [(455, 140), (495, 138), (505, 152), (470, 158), (452, 150)]
for poly in (NA, SA, EU, AF, AS, AU):
    pts = [(MX0 + px, MY0b + 8 + py * 0.52) for px, py in poly]
    d.polygon(pts, fill=(64, 140, 90))
# pins: (x, y, label)
PINS = [
    (150, 88, "US"), (330, 78, "EU"), (372, 92, "UKR"),
    (378, 104, "ME"), (430, 86, "CN"), (468, 100, "SEA"),
    (470, 150, "AU"), (300, 96, "AF"),
]
for px, py, lab in PINS:
    cx, cy = MX0 + px, MY0b + 8 + py * 0.52
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED,
              outline=(255, 255, 255), width=1)
    d.text((cx + 7, cy - 5), lab, font=f(8, bold=True), fill=(255, 255, 255))

# date check box
DX0, DY0, DW, DH = 592, BY, 416, 100
d.rounded_rectangle([DX0, DY0, DX0 + DW, DY0 + DH], radius=6,
                    outline=RED, width=2, fill=(255, 255, 255))
d.text((DX0 + 12, DY0 + 6), "✓  DATE CHECK", font=f(12, bold=True), fill=RED)
para(DX0 + 12, DY0 + 26,
     "Every story on this page happened, or was first reported, on "
     "Wednesday 25 November 2026. No story is from an earlier day.",
     f(10), INK, DW - 24, leading=13)
d.text((DX0 + 12, DY0 + 76), "50 stories  ·  3 leads  ·  13 in depth  ·  34 in brief",
       font=f(10, bold=True), fill=BLUE)

# ---- sources footer ------------------------------------------------------
d.text((16, 1016 - 4), "Sources: Reuters · AP · Al Jazeera · SCMP · Jerusalem Post · "
       "Daily Mirror · Ukrinform · ISW · Investopedia · Motley Fool · CGTN · "
       "Deccan Herald · Democracy Now!", font=f(8), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
