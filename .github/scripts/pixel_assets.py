import os
import random

BG = "#0b0e1a"
PANEL = "#131a2e"
EDGE = "#2a3558"
CYAN = "#39d0ff"
MAGENTA = "#ff4fa3"
AMBER = "#ffd166"
TEXT = "#e6edf3"
MUTED = "#8b93b0"

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "pixel")

FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    "@": [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    ">": ["#....", ".#...", "..#..", "...#.", "..#..", ".#...", "#...."],
    "_": [".....", ".....", ".....", ".....", ".....", ".....", "#####"],
    "(": ["..#", ".#.", "#..", "#..", "#..", ".#.", "..#"],
    ")": ["#..", ".#.", "..#", "..#", "..#", ".#.", "#.."],
    ".": [".", ".", ".", ".", ".", ".", "#"],
    ",": ["..", "..", "..", "..", "..", ".#", "#."],
    ":": [".", "#", ".", ".", ".", "#", "."],
    "!": ["#", "#", "#", "#", "#", ".", "#"],
    "|": ["#", "#", "#", "#", "#", "#", "#"],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}


def text_width(s, size=1):
    w = sum(len(FONT[c][0]) + 1 for c in s) - 1
    return w * size


class Canvas:
    def __init__(self, w, h, scale):
        self.w, self.h, self.scale = w, h, scale
        self.layers = []

    def rect(self, x, y, w, h, color, extra=""):
        self.layers.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"{extra}/>')

    def raw(self, s):
        self.layers.append(s)

    def text(self, s, x, y, color, size=1, extra=""):
        parts = []
        cx = x
        for ch in s:
            glyph = FONT[ch]
            for gy, row in enumerate(glyph):
                run = None
                for gx, px in enumerate(row + "."):
                    if px == "#" and run is None:
                        run = gx
                    elif px != "#" and run is not None:
                        parts.append(
                            f'<rect x="{cx + run * size}" y="{y + gy * size}" width="{(gx - run) * size}" height="{size}"/>'
                        )
                        run = None
            cx += (len(glyph[0]) + 1) * size
        self.layers.append(f'<g fill="{color}"{extra}>{"".join(parts)}</g>')

    def sprite(self, rows, x, y, palette, size=1, extra=""):
        groups = {}
        for gy, row in enumerate(rows):
            run_start, run_ch = None, None
            for gx, ch in enumerate(row + "."):
                if ch != run_ch:
                    if run_ch not in (None, "."):
                        groups.setdefault(run_ch, []).append(
                            f'<rect x="{x + run_start * size}" y="{y + gy * size}" width="{(gx - run_start) * size}" height="{size}"/>'
                        )
                    run_start, run_ch = gx, ch
        out = []
        for ch, rects in groups.items():
            fill, attrs = palette[ch] if isinstance(palette[ch], tuple) else (palette[ch], "")
            out.append(f'<g fill="{fill}"{attrs}>{"".join(rects)}</g>')
        self.layers.append(f'<g{extra}>{"".join(out)}</g>')

    def frame(self, x, y, w, h, fill=PANEL, edge=EDGE, accent=CYAN):
        self.rect(x + 1, y, w - 2, h, edge)
        self.rect(x, y + 1, w, h - 2, edge)
        self.rect(x + 1, y + 1, w - 2, h - 2, fill)
        for cx, cy in [(x + 1, y + 1), (x + w - 2, y + 1), (x + 1, y + h - 2), (x + w - 2, y + h - 2)]:
            self.rect(cx, cy, 1, 1, accent)

    def save(self, name, title):
        W, H = self.w * self.scale, self.h * self.scale
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {self.w} {self.h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{title}"><title>{title}</title>'
            + "".join(self.layers)
            + "</svg>"
        )
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, name), "w") as f:
            f.write(svg)


AVATAR = [
    "....hhhhhhhh....",
    "...hHHHHHHHHh...",
    "..hHhhhhhhhhHh..",
    "..hHhsssssshHh..",
    "..hhsssssssshh..",
    "..hhsesssseshh..",
    "..hhsssssssshh..",
    "..hhhsssssshhh..",
    ".hhhhhhhhhhhhhh.",
    "hhHhhhhhhhhhhHhh",
    "hhHhLLLLLLLLhHhh",
    "hhhhLggggggLhhhh",
    "hhhhLggggggLhhhh",
    "hhhhLLLLLLLLhhhh",
    "hhlllllllllllhhh",
    "..llllllllllll..",
]
AVATAR_PAL = {
    "h": "#2b2550",
    "H": "#4a3f8c",
    "s": "#f2c6a0",
    "e": BG,
    "L": "#3a4266",
    "l": MUTED,
    "g": (CYAN, '><animate attributeName="opacity" values="1;0.55;1;0.8;1" dur="2.4s" repeatCount="indefinite"/'),
}


def twinkle(i):
    dur = 2 + (i % 5) * 0.6
    return f'><animate attributeName="opacity" values="1;0.15;1" dur="{dur}s" begin="{(i * 0.37) % 3:.2f}s" repeatCount="indefinite"/'


def banner():
    rnd = random.Random(7)
    W, H = 240, 72
    c = Canvas(W, H, 4)
    bands = ["#0b0e1a", "#0f1328", "#141938", "#1b1d47", "#252257", "#332a66"]
    band_h = H // len(bands)
    for i, col in enumerate(bands):
        c.rect(0, i * band_h, W, band_h, col)
        if i + 1 < len(bands):
            for x in range(0, W, 2):
                c.rect(x + (0 if (x // 2) % 2 else 1), (i + 1) * band_h - 1, 1, 1, bands[i + 1])
    for i in range(70):
        x, y = rnd.randrange(W), rnd.randrange(0, 44)
        if 24 <= x <= 216 and 5 <= y <= 44:
            continue
        col = rnd.choice([TEXT, TEXT, CYAN, AMBER])
        c.raw(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{col}"{twinkle(i)}></rect>')
    moon = [
        "..#####..",
        ".#######.",
        "####o####",
        "#########",
        "###o#####",
        "#######o#",
        "#########",
        ".#######.",
        "..#####..",
    ]
    c.sprite(moon, 227, 3, {"#": "#fff1c7", "o": "#e8d49a"})
    cloud = ["...####....", ".########..", "###########", ".#########."]
    for cx, cy, d in [(20, 8, 60), (120, 16, 85), (170, 4, 70)]:
        c.raw(
            f'<g opacity="0.35"><animateTransform attributeName="transform" type="translate" '
            f'values="-30 0;{W} 0" dur="{d}s" begin="-{cx * d / W:.1f}s" repeatCount="indefinite"/>'
        )
        c.sprite(cloud, 0, cy, {"#": "#8b93b0"})
        c.raw("</g>")
    ridge = []
    h = 52
    for x in range(W):
        h += rnd.choice([-1, 0, 0, 1])
        h = max(44, min(56, h))
        ridge.append(h)
    for x, top in enumerate(ridge):
        c.rect(x, top, 1, H - top, "#2a2560")
        c.rect(x, top, 1, 1, "#3d3480")
    x = 0
    k = 0
    while x < W:
        bw = rnd.randint(8, 16)
        bh = rnd.randint(10, 22)
        top = H - bh
        c.rect(x, top, bw - 1, bh, "#0e1124")
        c.rect(x, top, bw - 1, 1, "#20264a")
        for wy in range(top + 3, H - 2, 3):
            for wx in range(x + 2, x + bw - 3, 3):
                r = rnd.random()
                if r < 0.35:
                    col = AMBER if rnd.random() < 0.7 else CYAN
                    if rnd.random() < 0.15:
                        c.raw(f'<rect x="{wx}" y="{wy}" width="1" height="1" fill="{col}"{twinkle(k)}></rect>')
                        k += 1
                    else:
                        c.rect(wx, wy, 1, 1, col)
        x += bw
    name = "SRI NITHISH"
    size = 3
    tw = text_width(name, size)
    tx = (W - tw) // 2
    c.text(name, tx + 1, 9, MAGENTA, size)
    c.text(name, tx, 8, TEXT, size)
    sub = "> CLOUD ENGINEER IN TRAINING"
    sw = text_width(sub + "_")
    sx = (W - sw) // 2
    c.text(sub, sx, 35, CYAN)
    c.text(
        "_",
        sx + text_width(sub) + 1,
        35,
        CYAN,
        1,
        '><animate attributeName="opacity" values="1;1;0;0" dur="1s" repeatCount="indefinite"/',
    )
    c.save("banner.svg", "Pixel art night city with the title Sri Nithish, cloud engineer in training")


EQUIPPED = [
    ("JS", "#f7df1e"), ("NODE", "#5fa04e"), ("EXPRESS", TEXT), ("REACT", "#61dafb"),
    ("MONGODB", "#47a248"), ("PYTHON", "#3776ab"), ("JAVA", "#f89820"), ("C", "#a8b9cc"),
    ("LINUX", AMBER), ("GIT", "#f05032"), ("HTML", "#e34f26"), ("TAILWIND", "#38bdf8"),
    ("POSTMAN", "#ff6c37"),
]
TRAINING = ["AWS", "DOCKER", "NETWORKING", "DSA"]


def character_sheet():
    W, H = 320, 178
    c = Canvas(W, H, 3)
    c.frame(0, 0, W, H, fill=BG)
    c.text("CHARACTER SHEET", 10, 6, MAGENTA)
    c.rect(10, 15, W - 20, 1, EDGE)
    c.frame(10, 20, 54, 54, fill=PANEL)
    c.sprite(AVATAR, 13, 23, AVATAR_PAL, 3)
    rows = [
        ("PLAYER", "SRI NITHISH"),
        ("CLASS", "CLOUD ENGINEER (TRAINEE)"),
        ("GUILD", "MCA @ PSG TECH"),
        ("BASE", "COIMBATORE - INDIA"),
        ("QUEST", "SHIP A PROJECT ON AWS"),
    ]
    for i, (k, v) in enumerate(rows):
        y = 22 + i * 11
        c.text(k, 74, y, MUTED)
        c.text(v, 124, y, TEXT if k != "QUEST" else AMBER)
    filled = len(EQUIPPED)
    slots = 15
    c.text(f"INVENTORY {filled}/{slots}", 10, 82, CYAN)
    tw, th, gap = 58, 15, 2
    for i in range(slots):
        col, row = i % 5, i // 5
        x = 10 + col * (tw + gap)
        y = 92 + row * (th + gap)
        if i < filled:
            label, gem = EQUIPPED[i]
            c.frame(x, y, tw, th, fill=PANEL)
            c.rect(x + 3, y + 3, 2, 9, gem)
            lw = text_width(label)
            c.text(label, x + 8 + (tw - 10 - lw) // 2, y + 4, TEXT)
        else:
            c.frame(x, y, tw, th, fill=BG, accent=EDGE)
            c.text("+", x + (tw - 5) // 2, y + 4, EDGE)
    c.text("TRAINING", 10, 146, CYAN)
    for i, skill in enumerate(TRAINING):
        col, row = i % 2, i // 2
        x = 10 + col * 152 if col == 0 else 166
        y = 156 + row * 11
        c.text(skill, x, y, TEXT)
        bx = x + 70
        c.rect(bx, y, 76, 7, EDGE)
        c.rect(bx + 1, y + 1, 74, 5, BG)
        dur = 3 + i * 0.7
        c.raw(
            f'<rect x="{bx + 1}" y="{y + 1}" width="10" height="5" fill="{MAGENTA}">'
            f'<animate attributeName="width" values="6;74;6" dur="{dur}s" repeatCount="indefinite"/></rect>'
        )
    c.save(
        "character-sheet.svg",
        "Character sheet. Skills used: JavaScript, Node.js, Express, React, MongoDB, Python, Java, C, Linux, Git, HTML, "
        "Tailwind, Postman. In training: AWS, Docker, Networking, DSA.",
    )


ICONS = {
    "connect": (
        [".MM.MM.", "MMMMMMM", "MMMMMMM", ".MMMMM.", "..MMM..", "...M..."],
        {"M": MAGENTA},
    ),
    "stats": (
        [".......C", ".....C.C", ".....C.C", "...C.C.C", "...C.C.C", ".C.C.C.C", ".C.C.C.C", "CCCCCCCC"],
        {"C": CYAN},
    ),
    "city": (
        ["..TTTT..", "TTTTTTTT", "LLLLRRRR", "LLLLRRRR", "LLLLRRRR", "LLLLRRRR", ".LLLRRR.", "..LLRR.."],
        {"T": "#6fe3ff", "L": CYAN, "R": "#1784ad"},
    ),
    "snake": (
        ["GGGG....", "G..G....", "G..G..GG", "G..GGGG.", "G.......", "GGGGGGGe"],
        {"G": MAGENTA, "e": TEXT},
    ),
    "quest": (
        ["F.......", "FAAAA...", "FAAAAA..", "FAAAA...", "F.......", "F.......", "F.......", "FF......"],
        {"F": MUTED, "A": AMBER},
    ),
}


def icons():
    for name, (rows, pal) in ICONS.items():
        w, h = len(rows[0]), len(rows)
        c = Canvas(w + 2, h + 2, 3)
        c.sprite(rows, 1, 1, pal)
        c.save(f"icon-{name}.svg", f"{name} icon")


def divider():
    W = 320
    c = Canvas(W, 3, 3)
    for x in range(0, W, 4):
        col = CYAN if (x // 4) % 3 else MAGENTA
        c.rect(x, 1, 2, 1, col)
    c.save("divider.svg", "divider")


def footer():
    rnd = random.Random(3)
    W, H = 320, 46
    c = Canvas(W, H, 3)
    c.rect(0, 0, W, H, BG)
    for i in range(30):
        c.raw(
            f'<rect x="{rnd.randrange(W)}" y="{rnd.randrange(0, 22)}" width="1" height="1" fill="{TEXT}"{twinkle(i)}></rect>'
        )
    c.rect(0, 36, W, 10, "#1b2a3a")
    for x in range(0, W, 2):
        c.rect(x, 35 + (x // 2) % 2, 1, 1, "#2f8a5a")
    c.rect(0, 37, W, 1, "#2f8a5a")
    tree = ["..GG..", ".GGGG.", "GGGGGG", ".GGGG.", "..bb..", "..bb.."]
    for tx in [12, 40, 270, 300]:
        c.sprite(tree, tx, 30, {"G": "#2f8a5a", "b": "#6b4a2b"})
    c.raw(
        f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -1;0 0" '
        f'dur="0.8s" repeatCount="indefinite"/>'
    )
    c.sprite(AVATAR, 150, 19, AVATAR_PAL, 1)
    c.raw("</g>")
    msg = "THANKS FOR VISITING"
    c.text(msg, (W - text_width(msg)) // 2, 4, TEXT)
    cta = "PRESS START TO COLLABORATE"
    c.text(
        cta,
        (W - text_width(cta)) // 2,
        13,
        AMBER,
        1,
        '><animate attributeName="opacity" values="1;1;0.2;1" dur="1.6s" repeatCount="indefinite"/',
    )
    c.save("footer.svg", "Pixel art scene: thanks for visiting, press start to collaborate")


if __name__ == "__main__":
    banner()
    character_sheet()
    icons()
    divider()
    footer()
