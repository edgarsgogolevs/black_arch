"""The BlackWhite Warmer palette. Every app's colors are generated from this file.

After a change: python3 extras/build.py && omarchy theme refresh
"""

BG = "#000000"

# Text, brightest first. Plain code (variables) is INK, so nothing in use looks switched off;
# gray is left for what you may skip: comments, punctuation, hints.
WHITE = "#FBF6EE"
INK = "#F0EADF"
PROP = "#E4DCCE"      # properties, a small step below variables
OPERATOR = "#B3AA9D"
DOC = "#ABA092"
COMMENT = "#9A9084"
PUNCT = "#958D82"
FAINT = "#7A7166"     # line numbers, ghost text, dim terminal output

# Code. One hue per role; no bold anywhere.
STRING = "#D6CB98"    # sand
NUMBER = "#E8B88F"    # peach: numbers, constants, escapes
KEYWORD = "#D4A5AB"   # rose
TYPE = "#BCC59E"      # sage
FUNC = "#9DB2CF"      # blue: where a function is defined, headings
CALL = "#B6C7DE"      # lighter blue: where it is called

# Status. Kept apart from the code colors, so a warning can't be mistaken for a string.
RED = "#E08080"
AMBER = "#DFA350"
GREEN = "#9DC48A"
INFO = "#7CC2C0"

# Surfaces
SURFACE = "#12100D"
RAISED = "#1D1A16"
SELECTED = "#2A2620"
SELECTION = "#35322B"  # selected text
LINE = "#5C554D"       # borders
ACCENT = "#A69C8F"     # focused borders and labels in Omarchy

# name: (normal, bright)
ANSI = {
    "black": (SELECTED, FAINT),
    "red": (RED, "#EC9A9A"),
    "green": (GREEN, "#B5D6A3"),
    "yellow": (STRING, "#E6E1B4"),
    "blue": (FUNC, CALL),
    "magenta": ("#C9A3B6", "#DDBCCB"),
    "cyan": ("#9EC4BE", "#B8D6D1"),
    "white": (INK, WHITE),
}


def tint(color):
    """Give a neutral gray (#RRGGBB or #RRGGBBAA) the warmth of the palette; leave others alone."""
    r, g, b = (int(color[i : i + 2], 16) for i in (1, 3, 5))
    if not r == g == b or r == 0:
        return color
    if r == 255:
        return WHITE + color[7:]
    warm = (min(255, round(r * k)) for k in (1.07, 1.0, 0.89))
    return "#" + "".join(f"{c:02X}" for c in warm) + color[7:]


def _lum(color):
    c = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b=BG):
    hi, lo = sorted((_lum(a), _lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def distance(a, b):
    """Perceived difference (OKLab, x100). Under about 5 two text colors look alike."""

    def lab(color):
        r, g, b = (int(color[i : i + 2], 16) / 255 for i in (1, 3, 5))
        r, g, b = (x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in (r, g, b))
        l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459945 * b) ** (1 / 3)
        m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
        s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
        return (
            0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s,
        )

    return 100 * sum((x - y) ** 2 for x, y in zip(lab(a), lab(b))) ** 0.5


def check():
    text = dict(INK=INK, PROP=PROP, OPERATOR=OPERATOR, COMMENT=COMMENT, PUNCT=PUNCT, STRING=STRING, NUMBER=NUMBER,
                KEYWORD=KEYWORD, TYPE=TYPE, FUNC=FUNC, CALL=CALL, RED=RED, AMBER=AMBER, GREEN=GREEN, INFO=INFO)
    for name, color in text.items():
        assert contrast(color) >= 4.5, f"{name} {color} is too dim: {contrast(color):.1f}:1"
    for status in ("RED", "AMBER", "INFO"):
        for role in ("INK", "STRING", "NUMBER", "KEYWORD", "TYPE", "FUNC", "CALL"):
            d = distance(text[status], text[role])
            assert d >= 5, f"{status} looks like {role}: {d:.1f}"


check()
