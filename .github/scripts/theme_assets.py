import base64
import os
import re

from theme import BG, CHROME, DIM, EDGE, MARBLE, MONO, MUTED, PANEL, SERIF, SILVER, STONE, TOP_HIGHLIGHT

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
ASSETS = os.path.join(ROOT, "assets")
OUT = os.path.join(ASSETS, "theme")

# Icon shapes from Simple Icons (CC0)
TERRAFORM = "M1.44 0v7.575l6.561 3.79V3.787zm21.12 4.227l-6.561 3.791v7.574l6.56-3.787zM8.72 4.23v7.575l6.561 3.787V8.018zm0 8.405v7.575L15.28 24v-7.578z"
LINKEDIN = (
    "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"
)

# file, big figure, its caption, name, two description lines, tools
PROJECTS = [
    (
        "auto-healer",
        "3.0 s",
        "MEDIAN SSH FIX",
        "AWS Security Auto-Healer",
        ("Spots risky AWS changes and fixes them by itself.", "40 of 40 test problems fixed, no one watching."),
        "python · lambda · eventbridge · terraform",
    ),
    (
        "trustvault",
        "AES-256",
        "ENCRYPTED VAULT",
        "TrustVault",
        ("Student documents, checked automatically and", "shared one at a time. Live, with QR proof."),
        "react · node.js · express · mongodb",
    ),
    (
        "rosie",
        "v1.2",
        "RELEASED",
        "R.O.S.I.E.",
        ("A personal AI assistant for Windows and Telegram.", "Runs on a local model first, private by default."),
        "python · ollama · tauri · react",
    ),
]


def fade(begin, rise=8):
    return (
        f'opacity="0" transform="translate(0 {rise})">'
        f'<animate attributeName="opacity" from="0" to="1" begin="{begin}s" dur="0.9s" fill="freeze"/>'
        f'<animateTransform attributeName="transform" type="translate" from="0 {rise}" to="0 0" begin="{begin}s" '
        f'dur="0.9s" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.8 0.3 1" fill="freeze"/'
    )


def banner():
    with open(os.path.join(ASSETS, "david.jpg"), "rb") as f:
        img = base64.b64encode(f.read()).decode()
    W, H = 850, 313
    title = f'x="56" y="150" font-family="{SERIF}" font-size="42" letter-spacing="7"'
    defs = (
        "<defs>"
        f'<image id="david" width="{W}" height="{H}" href="data:image/jpeg;base64,{img}"/>'
        f'<mask id="statue"><use href="#david"/></mask>'
        + CHROME
        + '<linearGradient id="sheen" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="40">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.95"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/>'
        '<animateTransform attributeName="gradientTransform" type="translate" values="-300 0;700 0;700 0" '
        'keyTimes="0;0.4;1" dur="6s" begin="1.8s" repeatCount="indefinite"/></linearGradient>'
        '<linearGradient id="sweep" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="200" y2="120">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.45"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/>'
        '<animateTransform attributeName="gradientTransform" type="translate" values="300 -200;1000 200;1000 200" '
        'keyTimes="0;0.35;1" dur="9s" begin="2.5s" repeatCount="indefinite"/></linearGradient>'
        '<linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#d0d0d0"/><stop offset="1" stop-color="#d0d0d0" stop-opacity="0"/></linearGradient>'
        "</defs>"
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="Marble statue of David beside the words cloud engineer in training">'
        + defs
        + f'<rect width="{W}" height="{H}" fill="#000"/>'
        f'<use href="#david" opacity="0">'
        f'<animate attributeName="opacity" from="0" to="1" dur="1.4s" fill="freeze"/></use>'
        f'<rect x="560" width="{W - 560}" height="{H}" fill="url(#sweep)" mask="url(#statue)"/>'
        f'<g {fade(0.3)}><text {title} fill="url(#chrome)">CLOUD ENGINEER</text>'
        f'<text {title} fill="url(#sheen)">CLOUD ENGINEER</text></g>'
        f'<g {fade(0.55)}><text x="58" y="184" font-family="{SERIF}" font-style="italic" font-size="20" letter-spacing="6" '
        f'fill="{STONE}">in training</text></g>'
        f'<rect x="58" y="206" width="0" height="1" fill="url(#rule)">'
        f'<animate attributeName="width" from="0" to="300" begin="1s" dur="1.1s" fill="freeze"/></rect>'
        f'<g {fade(1.2)}><text x="58" y="234" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{MUTED}">'
        f'&gt; building on aws · python · terraform<tspan fill="{MARBLE}">_<animate attributeName="opacity" '
        f'values="1;1;0;0" dur="1s" repeatCount="indefinite"/></tspan></text></g>'
        f"</svg>"
    )
    with open(os.path.join(OUT, "banner.svg"), "w") as f:
        f.write(svg)


def to_marble(match):
    r, g, b = (int(v) for v in match.groups())
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    return f"rgb({round(lum)},{round(lum * 0.99)},{round(lum * 0.975)})"


def hero():
    s = open(os.path.join(ASSETS, "hero.svg")).read()
    s = re.sub(r"rgb\((\d+),\s*(\d+),\s*(\d+)\)", to_marble, s)
    swaps = {
        "#c1121f": STONE,
        "#e8e4dc": MARBLE,
        "#8a8680": MUTED,
        "#4a4a4d": DIM,
        "#161617": PANEL,
        "#0b0b0c": BG,
        "#2a2a2c": EDGE,
        'fill="#000"': f'fill="{BG}"',
    }
    for old, new in swaps.items():
        s = s.replace(old, new)
    card_open = '<svg x="280" y="107" width="520" height="250" viewBox="0 0 520 250">'
    s = s.replace(card_open, card_open + "<defs>" + SILVER + TOP_HIGHLIGHT + "</defs>")
    s = s.replace(
        f'rx="8" fill="{BG}" stroke="{EDGE}" stroke-width="2"/>',
        f'rx="8" fill="{BG}" stroke="url(#silver)" stroke-width="1.5"/>',
    )
    s = s.replace(
        f'<rect x="1" y="1" width="518" height="34" rx="8" fill="{PANEL}"/>',
        f'<rect x="1.5" y="1.5" width="517" height="34" rx="7" fill="{PANEL}"/>'
        '<rect x="40" y="1.6" width="440" height="1" fill="url(#tophl)"/>',
    )
    s = s.replace(
        '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="464" viewBox="0 0 800 464">'
        '<svg x="0" y="0" width="260" height="464" viewBox="0 0 392 700">',
        '<svg xmlns="http://www.w3.org/2000/svg" width="676" height="250" viewBox="0 0 676 250">'
        '<svg x="0" y="0" width="140" height="250" viewBox="0 0 392 700">',
    )
    s = s.replace(card_open, '<svg x="156" y="0" width="520" height="250" viewBox="0 0 520 250">')
    s = s.replace("→ reliable software", "→ self-healing AWS security")
    with open(os.path.join(OUT, "whoami.svg"), "w") as f:
        f.write(s)


def stack():
    s = open(os.path.join(ASSETS, "stack-v2.svg")).read()
    tile = '<rect x="1" y="1" width="62" height="62" rx="12" fill="#151516" stroke="#2a2a2c" stroke-width="2"/>'
    extra = (
        f'<g transform="translate(546 0)">{tile}'
        f'<path transform="translate(16 16) scale(1.33)" fill="#e8e4dc" d="{TERRAFORM}"/></g>'
        f'<g transform="translate(546 78)">{tile}<text x="32" y="39" text-anchor="middle" font-size="20" '
        'font-weight="bold" fill="#e8e4dc" font-family="Arial,Helvetica,sans-serif" letter-spacing="-0.5">Java</text></g>'
    )
    s = s.replace('width="532" height="142" viewBox="0 0 532 142"', 'width="610" height="142" viewBox="0 0 610 142"')
    s = s.replace("</svg>", extra + "</svg>")
    s = s.replace("#151516", PANEL)
    s = re.sub(r'stroke="#(?:2a2a2c|ff9900)" stroke-width="2"', 'stroke="url(#silver)" stroke-width="1.5"', s)
    for old in ("#ff9900", "#e8e4dc", "#ffffff"):
        s = s.replace(f'"{old}"', '"url(#chrome)"')
    tiles = re.findall(r'<g transform="translate\((\d+) (\d+)\)">', s)
    defs = (
        "<defs>" + SILVER + CHROME + '<clipPath id="tile"><rect x="1" y="1" width="62" height="62" rx="12"/></clipPath>'
        '<linearGradient id="glint" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.28"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
    )
    overlays = []
    for x, y in tiles:
        begin = 1 + (int(x) // 78) * 0.12 + (int(y) // 78) * 0.35
        overlays.append(
            f'<g transform="translate({x} {y})" clip-path="url(#tile)"><g>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;150 0;150 0" keyTimes="0;0.14;1" '
            f'dur="7s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f'<rect x="-60" y="-10" width="36" height="90" fill="url(#glint)" transform="skewX(-18)"/></g></g>'
        )
    head_end = s.index(">") + 1
    s = s[:head_end] + defs + s[head_end:]
    s = s.replace("</svg>", "".join(overlays) + "</svg>")
    with open(os.path.join(OUT, "stack.svg"), "w") as f:
        f.write(s)


def divider():
    W = 560
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="2" viewBox="0 0 {W} 2" role="img" aria-label="divider">'
        '<defs><linearGradient id="hair" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#9a9a9a" stop-opacity="0"/><stop offset="0.5" stop-color="#e0e0e0"/>'
        '<stop offset="1" stop-color="#9a9a9a" stop-opacity="0"/></linearGradient></defs>'
        f'<rect y="0.5" width="{W}" height="1" fill="url(#hair)"/></svg>'
    )
    with open(os.path.join(OUT, "divider.svg"), "w") as f:
        f.write(svg)


def glint(width, height, begin):
    return (
        '<linearGradient id="glint" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.09"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="card"><rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="10"/></clipPath>',
        f'<g clip-path="url(#card)"><rect x="-220" y="-10" width="150" height="{height + 20}" fill="url(#glint)" '
        'transform="skewX(-18)"><animate attributeName="x" values="-220;900;900" keyTimes="0;0.22;1" dur="9s" '
        f'begin="{begin}s" repeatCount="indefinite"/></rect></g>',
    )


def projects():
    W, H = 680, 132
    for i, (name, figure, caption, title, lines, tools) in enumerate(PROJECTS):
        glint_defs, glint_layer = glint(W, H, 1.5 + i * 0.5)
        size = 34 if len(figure) < 6 else 28
        text = "".join(
            f'<text x="196" y="{67 + n * 20}" font-family="{MONO}" font-size="13" fill="{MARBLE}">{line}</text>'
            for n, line in enumerate(lines)
        )
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="{title}: {" ".join(lines)}"><defs>' + SILVER + CHROME + TOP_HIGHLIGHT + glint_defs + "</defs>"
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{BG}" stroke="url(#silver)" stroke-width="1.5"/>'
            f'<rect x="60" y="1.6" width="{W - 120}" height="1" fill="url(#tophl)"/>'
            f'<text x="88" y="70" text-anchor="middle" font-family="{SERIF}" font-size="{size}" fill="url(#chrome)">{figure}</text>'
            f'<text x="88" y="93" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="1.5" '
            f'fill="{MUTED}">{caption}</text>'
            f'<rect x="171" y="24" width="1" height="{H - 48}" fill="{EDGE}"/>'
            f'<text x="195" y="39" font-family="{SERIF}" font-size="20" letter-spacing="1" fill="url(#chrome)">{title}</text>'
            f'<text x="648" y="38" text-anchor="end" font-family="{MONO}" font-size="16" fill="{STONE}">→</text>'
            + text
            + f'<text x="196" y="113" font-family="{MONO}" font-size="11.5" fill="{MUTED}">{tools}</text>'
            + glint_layer
            + "</svg>"
        )
        with open(os.path.join(OUT, f"project-{name}.svg"), "w") as f:
            f.write(svg)


def connect():
    W, H = 220, 48
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        'aria-label="Connect on LinkedIn"><defs>' + SILVER + CHROME + "</defs>"
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{PANEL}" stroke="url(#silver)" stroke-width="1.5"/>'
        f'<path transform="translate(24 14) scale(0.83)" fill="url(#chrome)" d="{LINKEDIN}"/>'
        f'<text x="58" y="29" font-family="{MONO}" font-size="13" letter-spacing="1" fill="{MARBLE}">linkedin</text>'
        f'<text x="{W - 24}" y="29" text-anchor="end" font-family="{MONO}" font-size="14" fill="{STONE}">→</text></svg>'
    )
    with open(os.path.join(OUT, "linkedin.svg"), "w") as f:
        f.write(svg)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner()
    hero()
    stack()
    divider()
    projects()
    connect()
