import os

OUT = os.path.dirname(os.path.abspath(__file__))

BG = "#0c1018"
PANEL = "#141a26"
LINE = "#2a3446"
TEXT = "#e8ecf3"
MUTED = "#8d97a8"
GOLD = "#f2c14e"
BLUE = "#3b82f6"
RED = "#ef4444"

# Objective kinds: (letter, colour, name).
KINDS = {
    "shard": ("S", "#38d0c8", "Essence Shards"),
    "shrine": ("C", "#f2c14e", "Shrine (capture)"),
    "jugg": ("J", "#a0703f", "Juggernaut"),
    "relic": ("R", "#a35ee0", "Reliquary"),
    "guardian": ("G", "#e0443a", "Guardian"),
}

# The layouts as GameBuilder.Layouts() builds them (world x, z; 140 x 140m), plus the proposed spots.
MAPS = [
    {
        "name": "Classic",
        "ground": "#24371f", "lane": "#8a7656",
        "blue": (-48, -48), "red": (48, 48),
        "lanes": [
            [(-48, -48), (-58, -30), (-58, 50), (-50, 58), (30, 58), (48, 48)],
            [(-48, -48), (48, 48)],
            [(-48, -48), (-30, -58), (50, -58), (58, -50), (58, 30), (48, 48)],
        ],
        "zones": [],
        "spots": [("shard", -10, 10), ("shard", 10, -10), ("shrine", -40, 40), ("shrine", 40, -40),
                  ("jugg", 24, -24), ("guardian", -24, 24)],
    },
    {
        "name": "Zones",
        "ground": "#25342a", "lane": "#86775c",
        "blue": (-55, 0), "red": (55, 0),
        "lanes": [
            [(-55, 0), (-40, 22), (-18, 30), (0, 16), (18, 30), (40, 22), (55, 0)],
            [(-55, 0), (-40, -22), (-18, -30), (0, -16), (18, -30), (40, -22), (55, 0)],
        ],
        "zones": [(-28, 32, 13, "#2f5a4c"), (28, 32, 13, "#334a62"), (-28, -32, 13, "#5e4130"),
                  (28, -32, 13, "#4c5b68"), (0, 0, 11, "#56524a")],
        "spots": [("shard", 0, 42), ("shard", 0, -42), ("shrine", -28, 32), ("shrine", 28, 32),
                  ("shrine", -28, -32), ("shrine", 28, -32), ("guardian", 0, 0)],
    },
    {
        "name": "Delve",
        "ground": "#1d1b20", "lane": "#6b5c4d",
        "blue": (-50, 50), "red": (50, 50),
        "lanes": [
            [(-50, 50), (-32, 26), (-44, -4), (-14, -44), (0, -52), (14, -44), (44, -4), (32, 26), (50, 50)],
        ],
        "zones": [(0, -52, 12, "#3f3646")],
        "spots": [("shard", -24, -14), ("shard", 24, -14), ("shrine", 0, -52), ("jugg", 0, -64),
                  ("relic", 0, 8)],
    },
]

SIZE = 320          # map square in pixels
HALF = 70.0         # MapHalfSize
PAD = 28
TOP = 64


def to_px(x, z, ox, oy):
    s = SIZE / (2 * HALF)
    return ox + (x + HALF) * s, oy + (HALF - z) * s


def panel(m, ox, oy):
    s = []
    s.append(f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" rx="10" fill="{m["ground"]}" stroke="{LINE}"/>')
    for (x, z, r, c) in m["zones"]:
        cx, cy = to_px(x, z, ox, oy)
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * SIZE / (2 * HALF):.1f}" fill="{c}" opacity="0.9"/>')
    for lane in m["lanes"]:
        pts = " ".join(f"{to_px(x, z, ox, oy)[0]:.1f},{to_px(x, z, ox, oy)[1]:.1f}" for x, z in lane)
        s.append(f'<polyline points="{pts}" fill="none" stroke="{m["lane"]}" stroke-width="13" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')
    for (team, col) in (("blue", BLUE), ("red", RED)):
        cx, cy = to_px(*m[team], ox, oy)
        s.append(f'<rect x="{cx - 11:.1f}" y="{cy - 11:.1f}" width="22" height="22" rx="4" fill="{col}" '
                 f'stroke="#0c1018" stroke-width="2"/>')
    for (kind, x, z) in m["spots"]:
        letter, col, _ = KINDS[kind]
        cx, cy = to_px(x, z, ox, oy)
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="12" fill="{col}" stroke="#0c1018" stroke-width="2.5"/>')
        s.append(f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" font-size="14" font-weight="700" '
                 f'fill="#0c1018">{letter}</text>')
    s.append(f'<text x="{ox + SIZE / 2}" y="{oy - 14}" text-anchor="middle" font-size="22" font-weight="700" '
             f'fill="{TEXT}">{m["name"]}</text>')
    return "".join(s)


def placement():
    w = PAD + len(MAPS) * (SIZE + PAD)
    legend_y = TOP + SIZE + 34
    h = legend_y + 46
    body = [f'<rect width="{w}" height="{h}" fill="{BG}"/>']
    for i, m in enumerate(MAPS):
        body.append(panel(m, PAD + i * (SIZE + PAD), TOP))
    x = PAD
    items = [(KINDS[k][0], KINDS[k][1], KINDS[k][2], "circle") for k in KINDS]
    items += [("", BLUE, "Blue core", "rect"), ("", RED, "Red core", "rect")]
    for letter, col, name, shape in items:
        if shape == "circle":
            body.append(f'<circle cx="{x + 11}" cy="{legend_y}" r="11" fill="{col}"/>'
                        f'<text x="{x + 11}" y="{legend_y + 5}" text-anchor="middle" font-size="13" font-weight="700" '
                        f'fill="#0c1018">{letter}</text>')
        else:
            body.append(f'<rect x="{x}" y="{legend_y - 10}" width="20" height="20" rx="4" fill="{col}"/>')
        body.append(f'<text x="{x + 28}" y="{legend_y + 5}" font-size="15" fill="{MUTED}">{name}</text>')
        x += 40 + len(name) * 8.2
    html = (f'<!DOCTYPE html><html><body style="margin:0;background:{BG}">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'font-family="Segoe UI, Arial, sans-serif">{"".join(body)}</svg></body></html>')
    return html, int(w), int(h)


IMAGES = {"placement": placement()}

if __name__ == "__main__":
    for name, (html, w, h) in IMAGES.items():
        with open(os.path.join(OUT, f"{name}.html"), "w", encoding="utf-8") as f:
            f.write(html)
        print(name, w, h)
