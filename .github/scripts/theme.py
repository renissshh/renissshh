BG = "#0a0a0a"
PANEL = "#121212"
EDGE = "#262626"
MARBLE = "#e8e6e3"
STONE = "#b3b0aa"
MUTED = "#8c8a86"
DIM = "#4a4946"

LEVELS = ["#1c1c1c", "#4a4946", "#7d7b76", "#b3b0aa", "#ece9e4"]

SERIF = "Georgia, 'Times New Roman', serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def shade(hex_color, factor):
    r, g, b = (int(hex_color[i : i + 2], 16) for i in (1, 3, 5))
    return "#{:02x}{:02x}{:02x}".format(*(max(0, min(255, round(v * factor))) for v in (r, g, b)))


SILVER = (
    '<linearGradient id="silver" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#6a6a6a"/><stop offset="0.28" stop-color="#e9e9e9"/>'
    '<stop offset="0.52" stop-color="#565656"/><stop offset="0.78" stop-color="#c4c4c4"/>'
    '<stop offset="1" stop-color="#444444"/></linearGradient>'
)
CHROME = (
    '<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#ffffff"/><stop offset="0.45" stop-color="#d6d6d6"/>'
    '<stop offset="0.52" stop-color="#8e8e8e"/><stop offset="0.64" stop-color="#f0f0f0"/>'
    '<stop offset="1" stop-color="#a6a6a6"/></linearGradient>'
)
TOP_HIGHLIGHT = (
    '<linearGradient id="tophl" x1="0" y1="0" x2="1" y2="0">'
    '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/>'
    '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
)
