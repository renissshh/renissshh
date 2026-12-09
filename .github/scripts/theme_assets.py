import base64
import os
import re

from theme import BG, DIM, EDGE, MARBLE, MONO, MUTED, PANEL, SERIF, STONE

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
ASSETS = os.path.join(ROOT, "assets")
OUT = os.path.join(ASSETS, "theme")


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
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="Marble statue of David beside the words cloud engineer in training">'
        f'<rect width="{W}" height="{H}" fill="#000"/>'
        f'<image width="{W}" height="{H}" xlink:href="data:image/jpeg;base64,{img}" opacity="0">'
        f'<animate attributeName="opacity" from="0" to="1" dur="1.4s" fill="freeze"/></image>'
        f'<g {fade(0.3)}><text x="58" y="112" font-family="{MONO}" font-size="12" letter-spacing="5" fill="{MUTED}">'
        f"MCA · PSG TECH · COIMBATORE</text></g>"
        f'<g {fade(0.55)}><text x="56" y="166" font-family="{SERIF}" font-size="42" letter-spacing="7" fill="{MARBLE}">'
        f"CLOUD ENGINEER</text></g>"
        f'<g {fade(0.8)}><text x="58" y="200" font-family="{SERIF}" font-style="italic" font-size="20" letter-spacing="6" '
        f'fill="{STONE}">in training</text></g>'
        f'<rect x="58" y="222" width="0" height="1" fill="{DIM}">'
        f'<animate attributeName="width" from="0" to="250" begin="1s" dur="1.1s" fill="freeze"/></rect>'
        f'<g {fade(1.2)}><text x="58" y="250" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{MUTED}">'
        f'&gt; learning aws · docker · networking<tspan fill="{MARBLE}">_<animate attributeName="opacity" '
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
    with open(os.path.join(OUT, "whoami.svg"), "w") as f:
        f.write(s)


def stack():
    s = open(os.path.join(ASSETS, "stack-v2.svg")).read()
    swaps = {
        "#151516": PANEL,
        "#2a2a2c": EDGE,
        "#e8e4dc": MARBLE,
        "#ff9900": STONE,
        "#ffffff": MARBLE,
    }
    for old, new in swaps.items():
        s = s.replace(old, new)
    s = s.replace(f'stroke="{STONE}" stroke-width="2"', f'stroke="{DIM}" stroke-width="2"')
    with open(os.path.join(OUT, "stack.svg"), "w") as f:
        f.write(s)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner()
    hero()
    stack()
