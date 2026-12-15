# Builds the extension icons (16/32/48/128 PNG) from one shape definition.
# Same red shield as API Actions for Qualys, with an "open in new tab" glyph
# (box with an arrow coming out of the top-right corner) instead of the "A".
# Deliberately not the Qualys logo: flat-topped shield, no swirl.
# Run: python tools/make-icons.py
from pathlib import Path
from PIL import Image, ImageDraw

RED = (237, 46, 38, 255)   # #ED2E26, matches API Actions for Qualys
WHITE = (255, 255, 255, 255)
OUT = Path(__file__).parent.parent / 'icons'
SS = 8                      # supersampling factor for smooth edges


def bezier(p0, p1, p2, p3, n=40):
    return [(
        (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0],
        (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1],
    ) for t in (i / n for i in range(n + 1))]


def shield(u):
    """Shield outline on a 128-unit grid, scaled by u. Same as API Actions."""
    L, R, T, MID = 14, 114, 6, 64
    r = 26  # top corner radius
    pts = []
    pts += bezier((L, T + r), (L, T + r * 0.45), (L + r * 0.45, T), (L + r, T), 10)
    pts += [(R - r, T)]
    pts += bezier((R - r, T), (R - r * 0.45, T), (R, T + r * 0.45), (R, T + r), 10)
    pts += [(R, 66)]
    pts += bezier((R, 66), (R, 98), (88, 114), (MID, 124))
    pts += bezier((MID, 124), (40, 114), (L, 98), (L, 66))
    return [(x * u, y * u) for x, y in pts]


def glyph(d, u):
    """Open-in-new-tab glyph on the 128-unit grid, centred on the shield's face."""
    w = 11 * u                         # stroke width
    dx = 6                             # nudge right so the box sits centred on the shield
    x0, y0, x1, y1 = 34 + dx, 36, 82 + dx, 84    # the box
    gap = 22                           # open stretch at the top-right corner
    box = [(x0 + gap + 4, y0), (x0, y0), (x0, y1), (x1, y1), (x1, y0 + gap + 4)]
    d.line([(x * u, y * u) for x, y in box], fill=WHITE, width=int(w), joint='curve')
    for x, y in [(x0, y0), (x0, y1), (x1, y1)]:   # round the corners
        d.ellipse([x * u - w / 2, y * u - w / 2, x * u + w / 2, y * u + w / 2], fill=WHITE)
    for x, y in [box[0], box[-1]]:                # round the open ends
        d.ellipse([x * u - w / 2, y * u - w / 2, x * u + w / 2, y * u + w / 2], fill=WHITE)
    # Arrow from inside the box out past the open corner
    tip = (96 + dx, 22)
    d.line([((58 + dx) * u, 60 * u), ((tip[0] - 10) * u, (tip[1] + 10) * u)], fill=WHITE, width=int(w))
    head = 30
    d.polygon([(tip[0] * u, tip[1] * u), ((tip[0] - head) * u, tip[1] * u), (tip[0] * u, (tip[1] + head) * u)], fill=WHITE)


def render(size):
    big = 128 * SS
    img = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon(shield(SS), fill=RED)
    glyph(d, SS)
    return img.resize((size, size), Image.LANCZOS)


for s in (16, 32, 48, 128):
    render(s).save(OUT / f'icon{s}.png')
    print('wrote', OUT / f'icon{s}.png')
