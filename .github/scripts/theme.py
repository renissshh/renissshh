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
