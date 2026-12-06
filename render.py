"""render.py — draws the one-page newspaper poster for Sunday 6 Dec 2026.

Pure stdlib (zlib for PNG). All text is rendered with a hand-written 5x7
bitmap font defined below, scaled up; no external assets, no timestamps,
no randomness — the output bytes are fully deterministic.
"""

import zlib

W, H = 1024, 1024

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (178, 34, 28)
BLUE = (24, 64, 120)
TEAL = (14, 110, 105)
GOLD = (176, 128, 20)
GREY = (96, 94, 88)
LIGHT = (232, 226, 210)
WHITE = (255, 255, 255)

# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 rows of 5 bits, '#' = on. Uppercase + digits + punctuation.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    '*': ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
}


def text_width(text, scale):
    return len(text) * 6 * scale - scale


def wrap(text, max_chars):
    """Greedy word wrap; returns list of lines, each <= max_chars."""
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= max_chars:
            cur += ' ' + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


class Canvas:
    def __init__(self, w=W, h=H):
        self.w, self.h = w, h
        self.px = bytearray(PAPER * w * h)

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(color)

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, color)

    def hline(self, x, y, w, color, t=1):
        self.rect(x, y, w, t, color)

    def vline(self, x, y, h, color, t=1):
        self.rect(x, y, t, h, color)

    def text(self, x, y, s, scale, color):
        cx = x
        for ch in s:
            glyph = FONT.get(ch, FONT[' '])
            for r, row in enumerate(glyph):
                for c, bit in enumerate(row):
                    if bit == '1':
                        self.rect(cx + c * scale, y + r * scale, scale, scale, color)
            cx += 6 * scale
        return cx

    def text_center(self, cx, y, s, scale, color):
        self.text(cx - text_width(s, scale) // 2, y, s, scale, color)

    def triangle(self, x0, y0, x1, y1, x2, y2, color):
        # Simple scanline fill for a triangle.
        ys = sorted([y0, y1, y2])
        for y in range(ys[0], ys[2] + 1):
            xs = []
            for (ax, ay, bx, by) in ((x0, y0, x1, y1), (x1, y1, x2, y2), (x2, y2, x0, y0)):
                if ay == by:
                    continue
                if min(ay, by) <= y <= max(ay, by):
                    t = (y - ay) / (by - ay)
                    xs.append(ax + t * (bx - ax))
            if len(xs) >= 2:
                self.rect(int(min(xs)), y, int(max(xs)) - int(min(xs)) + 1, 1, color)

    def circle(self, cx, cy, r, color):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    self.set(x, y, color)

    def png_bytes(self):
        raw = bytearray()
        stride = self.w * 3
        for y in range(self.h):
            raw.append(0)
            raw += self.px[y * stride:(y + 1) * stride]
        comp = zlib.compress(bytes(raw), 6)

        def chunk(tag, data):
            out = len(data).to_bytes(4, 'big') + tag + data
            out += (zlib.crc32(tag + data) & 0xffffffff).to_bytes(4, 'big')
            return out

        ihdr = self.w.to_bytes(4, 'big') + self.h.to_bytes(4, 'big')
        ihdr += bytes([8, 2, 0, 0, 0])
        return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
                + chunk(b'IDAT', comp) + chunk(b'IEND', b''))

# ---------------------------------------------------------------- poster data
# 37 stories, 9 regions. Headlines <= 26 chars (one line at scale 2 in a
# 330 px cell). Bodies wrap at 26 chars; 4-story cells use 1-line bodies,
# 3-story cells use up to 2 lines. All facts verified 6 Dec 2026 (SOURCES.md).

HEROES = {
    "lead": {
        "tag": "LEAD STORY - REPORTED - 6 DEC",
        "head": "F-16 DOWN NEAR HORMUZ",
        "body": ("US JET CRASHED DEC 4; PILOT RESCUED BY AN UNMANNED BOAT. "
                 "PENTAGON PROBES FRIENDLY FIRE, CNN, NYT AND WSJ REPORT."),
    },
    "second": {
        "tag": "KYIV - CONFIRMED - 6 DEC",
        "head": "KYIV HIT AGAIN",
        "body": "15 KILLED IN 2 DAYS; EMBASSY AND ENVOY HOME HIT.",
    },
    "third": {
        "tag": "PAKISTAN - REPORTED - 6 DEC",
        "head": "REKO DIQ RAID",
        "body": "8 WORKERS DEAD; 7 ATTACKERS KILLED. HOSTAGES TAKEN.",
    },
}

# (region title, accent color, [(headline, body), ...])
REGIONS = [
    ("MIDDLE EAST", RED, [
        ("IRAN: TANKERS HIT MINES", "IRGC CLAIM; UNVERIFIED."),
        ("HOUTHI DRONES AT RIYADH", "2 SHOT DOWN; SANAA HIT."),
        ("DOHA: 4 MINISTERS MEET", "SAUDI, EGYPT, PAK, TURKEY."),
        ("HEZBOLLAH PROTESTS, DAY 5", "80+ SECURITY STAFF HURT."),
    ]),
    ("EUROPE + UKRAINE", BLUE, [
        ("ZAPORIZHZHIA REPAIRS BEGIN", "9TH CEASEFIRE HOLDS."),
        ("MI6: 600,000 RUSSIANS DEAD", "UK SPY CHIEF, 6 DEC."),
        ("RUSSIA GAS PIVOTS TO CHINA", "PIPELINE 98.5% DONE."),
        ("GREECE TAX SITE HACKED", "CYBERATTACK DOWNS SITE."),
    ]),
    ("NORTH AMERICA", TEAL, [
        ("HASAN EXECUTED BY ARMY", "FIRST SINCE 1961."),
        ("WALTZ IS PRESS SECRETARY", "STARTS JANUARY."),
        ("US JOBS FELL 6,000 IN NOV", "FORECAST WAS +90,000."),
        ("NVIDIA DELAYS 10-Q FILING", "CONTROL LAPSES CITED."),
    ]),
    ("SOUTH ASIA", GOLD, [
        ("MEHNDI JOINS UNESCO LIST", "HENNA HERITAGE, INDIA."),
        ("NARANG LEADS IOA 2026-30", "FIRST MEDALLIST TO LEAD."),
        ("KAPIL DEV SLAMS GAMBHIR", "'BELOW THE BELT' JIBE."),
        ("INDIA A WOMEN SWEEP 3-0", "VRINDA 83* SEALS WIN."),
    ]),
    ("EAST ASIA", BLUE, [
        ("CHINA SPACE INTERCEPT TEST", "SATELLITE VS MISSILE."),
        ("TUNNEL FIRE KILLS 26", "FUJIAN, TRUCK TYRE FIRE."),
        ("TAIWAN PREMIER BLOCKS $1T", "11TH REFUSAL TO SIGN."),
        ("TSMC 5TH ARIZONA FAB", "TRUMP AT GROUNDBREAKING."),
    ]),
    ("SOUTHEAST ASIA", TEAL, [
        ("FLASH FLOOD HITS ACEH", "OVERNIGHT RAIN BURIED STREETS IN BOULDERS."),
        ("SEMERU ERUPTS IN E JAVA", "ASH 1,000 M UP; FLOW RAN 5 KM. LEVEL III."),
        ("MALAYSIA FLOOD WATCH", "5 KELANTAN DISTRICTS AT RISK IN MONSOON RAIN."),
    ]),
    ("AFRICA", GOLD, [
        ("GAMBIA VOTES, RESULTS DUE", "1.1M VOTERS; BARROW SEEKS 3RD TERM. MARBLE BALLOTS."),
        ("RUTO SHAKES UP KENYA RACE", "MUDAVADI UP, KINDIKI OUT AHEAD OF 2027."),
        ("CHAMELEONE FUNERAL", "CROWDS MOURN UGANDAN STAR AT LARGE PUBLIC FUNERAL."),
    ]),
    ("SPORT", RED, [
        ("MAN UTD 3-1 COVENTRY", "KICK-OFF DELAYED 95 MIN."),
        ("CHELSEA 3-0 LIVERPOOL", "CAICEDO, EMEGHA, ESTEVAO."),
        ("HADJAR'S MAIDEN F1 POLE", "ABU DHABI GP POLE."),
        ("CELTICS 117-103 PISTONS", "NBA CUP SEMI-FINAL."),
    ]),
    ("MARKETS + TECH", INK, [
        ("BITCOIN BELOW $42,000", "FIRST TIME IN 3 YEARS."),
        ("QQQ -2.64%, NVIDIA -7.81%", "DEC 4 SELLOFF."),
        ("TRUMP WARNS 300% TARIFFS", "FIRMS NOT BUILDING IN US."),
        ("AI FOUND REAL CRYPTO FLAWS", "NO IMMEDIATE THREAT."),
    ]),
]

NUMBERS = [
    ("15", "KILLED IN KYIV, 2 DAYS"),
    ("600K+", "RUSSIAN TROOPS KILLED"),
    ("26", "DEAD, FUJIAN TUNNEL"),
    ("1.1M", "GAMBIA VOTERS"),
    ("98.5%", "CHINA GAS PIPELINE"),
    ("$42K", "BITCOIN FALLS BELOW"),
]

TIMELINE = [
    ("ASIA MORNING", "FUJIAN FIRE, SEMERU ERUPTS, ACEH FLOOD"),
    ("EUROPE MIDDAY", "KYIV STRIKES, DOHA TALKS, MI6 FIGURE"),
    ("AMERICAS AFTERNOON", "JOBS -6,000, WALTZ NAMED, NVIDIA FILES LATE"),
    ("EVENING SPORT", "F1 POLE FOR HADJAR, CELTICS INTO SEMIS"),
]

DATE_CHECK = ("DATE CHECK - FROM 4-5 DEC, LABELLED: F-16 CRASH 4 DEC; "
              "REKO DIQ, HASAN, FUJIAN 5 DEC; GAMBIA VOTE, FOOTBALL 5 DEC. "
              "LEFT OUT: BUFFETT 2 DEC; RBI 4 DEC; DANANTARA 3 DEC.")

HOW_SURE = ("HOW SURE: C = CONFIRMED, OFFICIAL OR MULTIPLE SOURCES. "
            "R = REPORTED BY ONE OR MORE OUTLETS. K = CLAIMED, UNVERIFIED.")

FOOTER = ("SOURCES: REUTERS, AP, AFP, BBC, AXIOS, CBS, ARAB NEWS, MYKHEL, "
          "ORBIS WEATHER, APPRISED DIGEST, JIST FEED - ALL DATED 6 DEC 2026 "
          "UNLESS LABELLED. BUILT 6 DEC 2026.")


# ---------------------------------------------------------------- drawing
def draw_jet(c, x, y, s, color):
    # Simple top-view jet silhouette built from triangles + rects.
    c.triangle(x, y + 6 * s, x + 22 * s, y + 6 * s, x + 11 * s, y, color)
    c.rect(x + 9 * s, y + 5 * s, 4 * s, 12 * s, color)
    c.triangle(x + 2 * s, y + 8 * s, x + 9 * s, y + 8 * s, x + 9 * s, y + 14 * s, color)
    c.triangle(x + 13 * s, y + 8 * s, x + 20 * s, y + 8 * s, x + 13 * s, y + 14 * s, color)
    c.triangle(x + 9 * s, y + 16 * s, x + 13 * s, y + 16 * s, x + 11 * s, y + 19 * s, color)


def draw_flame(c, x, y, s, color):
    c.triangle(x + 5 * s, y, x + 10 * s, y + 8 * s, x, y + 8 * s, color)
    c.triangle(x + 2 * s, y + 7 * s, x + 8 * s, y + 7 * s, x + 5 * s, y + 14 * s, color)


def draw_ballot(c, x, y, s, color):
    c.rect(x, y + 5 * s, 14 * s, 9 * s, color)
    c.rect(x + 5 * s, y, 4 * s, 5 * s, color)
    c.rect(x + 2 * s, y + 7 * s, 10 * s, 2 * s, WHITE)


def draw_poster():
    c = Canvas()
    # --- masthead
    c.rect(0, 0, W, 64, INK)
    c.text(12, 12, "THE WORLD IN ONE DAY", 4, WHITE)
    c.text(12, 44, "SUNDAY 6 DECEMBER 2026", 2, GOLD)
    right = "37 STORIES - 9 REGIONS"
    c.text(W - 12 - text_width(right, 2), 12, right, 2, WHITE)
    c.text(W - 12 - text_width("ONE PAGE, ONE DAY", 2), 40, "ONE PAGE, ONE DAY", 2, LIGHT)
    c.hline(0, 64, W, RED, 4)

    # --- hero band
    hx, hy, hw = 12, 74, 640
    c.rect(hx, hy, hw, 122, WHITE)
    c.rect(hx, hy, hw, 4, RED)
    c.text(hx + 10, hy + 12, HEROES["lead"]["tag"], 1, RED)
    c.text(hx + 10, hy + 30, HEROES["lead"]["head"], 3, INK)
    lines = wrap(HEROES["lead"]["body"], 44)
    yy = hy + 62
    for ln in lines:
        c.text(hx + 10, yy, ln, 2, INK)
        yy += 18
    draw_jet(c, hx + hw - 92, hy + 78, 2, BLUE)

    rx, rw = 664, 348
    for i, key in enumerate(("second", "third")):
        hy2 = hy + i * 63
        hero = HEROES[key]
        c.rect(rx, hy2, rw, 59, LIGHT)
        c.rect(rx, hy2, 4, 59, RED if i == 0 else BLUE)
        c.text(rx + 12, hy2 + 6, hero["tag"], 1, RED if i == 0 else BLUE)
        c.text(rx + 12, hy2 + 20, hero["head"], 2, INK)
        for ln in wrap(hero["body"], 27):
            c.text(rx + 12, hy2 + 40, ln, 1, INK)
            hy2 += 10

    # --- numbers strip
    ny, nh = 204, 46
    bw = (W - 24 - 5 * 6) // 6
    for i, (num, label) in enumerate(NUMBERS):
        bx = 12 + i * (bw + 6)
        c.rect(bx, ny, bw, nh, INK if i % 2 == 0 else RED)
        c.text_center(bx + bw // 2, ny + 5, num, 3, WHITE)
        c.text_center(bx + bw // 2, ny + 30, label, 1, LIGHT)

    # --- region grid: 3 cols x 3 rows
    gx, gy = 12, 258
    cw, ch, gap = 330, 190, 6
    for idx, (title, accent, stories) in enumerate(REGIONS):
        col, row = idx % 3, idx // 3
        x = gx + col * (cw + gap)
        y = gy + row * (ch + gap)
        c.rect(x, y, cw, ch, WHITE)
        c.rect(x, y, cw, 22, accent)
        c.text(x + 8, y + 4, title, 2, WHITE)
        c.text(x + cw - 8 - text_width(str(len(stories)) + " STORIES", 1),
               y + 7, str(len(stories)) + " STORIES", 1, WHITE)
        yy = y + 30
        for head, body in stories:
            c.text(x + 8, yy, head, 2, INK)
            yy += 17
            for ln in wrap(body, 26):
                c.text(x + 8, yy, ln, 2, GREY)
                yy += 15
            yy += 4

    # --- bottom band
    by = gy + 3 * ch + 2 * gap + 8  # 862
    # timeline (two lines)
    c.rect(12, by, 1000, 26, BLUE)
    c.text(20, by + 4, "THE DAY IN UTC:", 1, WHITE)
    c.text(20, by + 15, "ASIA: FUJIAN, SEMERU, ACEH  |  EUROPE: KYIV, DOHA, MI6", 1, WHITE)
    c.text(560, by + 4, "AMERICAS: JOBS -6,000, WALTZ, NVIDIA", 1, WHITE)
    c.text(560, by + 15, "EVENING: F1 POLE FOR HADJAR, CELTICS WIN", 1, WHITE)
    # date check
    dy = by + 34
    c.rect(12, dy, 1000, 60, LIGHT)
    c.rect(12, dy, 4, 60, RED)
    yy = dy + 6
    for ln in wrap(DATE_CHECK, 82):
        c.text(24, yy, ln, 2, INK)
        yy += 17
    # how sure + footer
    fy = dy + 68
    yy = fy + 4
    for ln in wrap(HOW_SURE, 82):
        c.text(12, yy, ln, 2, INK)
        yy += 17
    yy += 2
    for ln in wrap(FOOTER, 100):
        c.text(12, yy, ln, 1, GREY)
        yy += 11
    c.hline(0, H - 4, W, RED, 4)
    return c


def main():
    poster = draw_poster()
    return poster.png_bytes()
