import math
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
WALL = "#6b6358"
WALL_EDGE = "#8a8174"
BRUSH = "#2f7a3a"
RIVER = "#2f6f9a"
CAMP = "#d9a441"

HALF = 70.0  # maps are 140 x 140m
SIZE = 640   # panel size in px
SCALE = SIZE / (2 * HALF)
LANE_HALF = 5.0
BASE_R = 13.0

# Objective kinds: (letter, colour, name), as in ../mvp-objectives.
KINDS = {
    "shard": ("S", "#38d0c8", "Essence Shards"),
    "shrine": ("C", "#f2c14e", "Shrine"),
    "jugg": ("J", "#a0703f", "Juggernaut"),
    "relic": ("R", "#a35ee0", "Reliquary"),
    "guardian": ("G", "#e0443a", "Guardian"),
}


# ---------- Symmetry helpers (world x, z) ----------

def mirror_diag(pts):      # across the mid lane (x = z): top side <-> bottom side, same team
    return [(z, x) for x, z in pts]


def point_flip(pts):       # through the centre: Blue <-> Red
    return [(-x, -z) for x, z in pts]


def mirror_x(pts):         # x -> -x: Blue <-> Red on Zones and Delve
    return [(-x, z) for x, z in pts]


def mirror_z(pts):         # z -> -z: north <-> south on Zones
    return [(x, -z) for x, z in pts]


def four_ways(pts, first, second):
    a = pts
    b = first(pts)
    return [a, b, second(a), second(b)]


# ---------- The proposed layouts ----------

def classic():
    # Designed once for Blue's top jungle (between the top lane and mid, below the river), then mirrored.
    # Two jungle rooms per quadrant: one near the base, one toward the river, with gaps between the walls as
    # the ways in.
    walls_q = [
        [(-40, -24), (-26, -10)],          # the lower room's side facing mid
        [(-53, 4), (-40, 2)],              # between the two rooms (lane side)
        [(-29, 0), (-21, -5)],             # between the two rooms (mid side)
        [(-47, 27), (-40, 20)],            # the upper room's side facing the river
        [(-17, 8), (-11, 1)],              # where mid meets the river
    ]
    brush_q = [(-48, -20, 3.5), (-34, 2, 3), (-16, 17, 3.5), (-31, 33, 3.5)]
    camps_q = [(-42, -9), (-34, 15)]
    walls, brush, camps = [], [], []
    for w in walls_q:
        walls += four_ways(w, mirror_diag, point_flip)
    for b in brush_q:
        for p in four_ways([b[:2]], mirror_diag, point_flip):
            brush.append((p[0][0], p[0][1], b[2]))
    for c in camps_q:
        camps += [p[0] for p in four_ways([c], mirror_diag, point_flip)]
    return {
        "name": "Classic", "sub": "3 lanes, a river with the objectives, four jungles",
        "ground": "#24371f", "lane": "#8a7656", "mode": "open",
        "blue": (-48, -48), "red": (48, 48),
        "lanes": [
            [(-48, -48), (-58, -30), (-58, 50), (-50, 58), (30, 58), (48, 48)],
            [(-48, -48), (48, 48)],
            [(-48, -48), (-30, -58), (50, -58), (58, -50), (58, 30), (48, 48)],
        ],
        "river": [(-64, 64), (64, -64)],
        "walls": walls, "brush": brush, "camps": camps,
        "zones": [],
        "spots": [("shard", -10, 10), ("shard", 10, -10), ("shrine", -40, 40), ("shrine", 40, -40),
                  ("jugg", 24, -24), ("guardian", -24, 24)],
        "pits": [(-24, 24, 8), (24, -24, 7), (-40, 40, 6), (40, -40, 6), (-10, 10, 3.5), (10, -10, 3.5)],
    }


def zones():
    # Designed once for Blue's north quarter, then mirrored north-south and Blue-Red.
    walls_q = [
        [(-40, 8), (-27, 6)],          # the middle path from the base to the centre
        [(-21, 12), (-14, 7)],
        [(-62, 34), (-50, 44)],        # outer: from the base round the back of Grove
        [(-44, 56), (-30, 52), (-20, 56)],
        [(-14, 46), (-8, 54)],
    ]
    brush_q = [(-31, 15, 3.5), (-14, 22, 3), (-38, 46, 3.5), (-10, 62, 3)]
    camps_q = [(-43, 41)]   # the outer jungle, beside the zone (by the lane it would sit on the lane)
    walls, brush, camps = [], [], []
    for w in walls_q:
        walls += four_ways(w, mirror_z, mirror_x)
    for b in brush_q:
        for p in four_ways([b[:2]], mirror_z, mirror_x):
            brush.append((p[0][0], p[0][1], b[2]))
    for c in camps_q:
        camps += [p[0] for p in four_ways([c], mirror_z, mirror_x)]
    paths = [[(-44, 0), (-11, 0)], [(44, 0), (11, 0)]]
    paths += [m for w in [[(-28, 44), (-18, 50), (-3, 44)]] for m in four_ways(w, mirror_z, mirror_x)]
    return {
        "name": "Zones", "sub": "2 lanes through four themed zones, a middle path to the Guardian",
        "ground": "#25342a", "lane": "#86775c", "mode": "open",
        "blue": (-55, 0), "red": (55, 0),
        "lanes": [
            [(-55, 0), (-40, 22), (-18, 30), (0, 16), (18, 30), (40, 22), (55, 0)],
            [(-55, 0), (-40, -22), (-18, -30), (0, -16), (18, -30), (40, -22), (55, 0)],
        ],
        "paths": paths,
        "walls": walls, "brush": brush, "camps": camps,
        "zones": [(-28, 32, 13, "#2f6b4f", "Grove"), (28, 32, 13, "#4a4a86", "Storm"),
                  (-28, -32, 13, "#8a4a2a", "Ember"), (28, -32, 13, "#5f8aa6", "Frost"),
                  (0, 0, 11, "#5a5548", "")],
        "spots": [("shard", 0, 42), ("shard", 0, -42), ("shrine", -28, -32), ("shrine", -28, 32),
                  ("shrine", 28, -32), ("shrine", 28, 32), ("guardian", 0, 0)],
        "pits": [(0, 42, 3.5), (0, -42, 3.5)],
    }


def delve():
    shaft = [(-50, 50), (-32, 26), (-44, -4), (-14, -44), (0, -52), (14, -44), (44, -4), (32, 26), (50, 50)]
    tunnels = [
        [(-32, -20), (-24, -14)], [(32, -20), (24, -14)],     # shard alcoves
        [(-36, 14), (-7, 9)], [(36, 14), (7, 9)],             # the Reliquary chamber, from both arms
        [(-40, 36), (-22, 44), (-6, 36), (-2, 15)],           # a back way from each base to the chamber
        [(40, 36), (22, 44), (6, 36), (2, 15)],
    ]
    chambers = [(0, -52, 12), (0, -63, 6.5), (-24, -14, 4.5), (24, -14, 4.5), (0, 8, 8),
                (-50, 50, BASE_R + 1), (50, 50, BASE_R + 1)]
    lights = [(-38, 12), (38, 12), (-28, -24), (28, -24), (0, -40), (-10, -60), (10, -60), (0, 20),
              (-22, 44), (22, 44)]
    return {
        "name": "Delve", "sub": "1 lane down a carved mine shaft; side chambers and back tunnels",
        "ground": "#1c1a1f", "lane": "#6e5f50", "mode": "cave",
        "blue": (-50, 50), "red": (50, 50),
        "lanes": [shaft],
        "tunnels": tunnels, "chambers": chambers, "lights": lights,
        "walls": [], "brush": [], "camps": [],
        "zones": [(0, -52, 12, "#3b3346", "")],
        "spots": [("shard", -24, -14), ("shard", 24, -14), ("shrine", 0, -52), ("jugg", 0, -63), ("relic", 0, 8)],
        "pits": [],
    }


MAPS = [classic(), zones(), delve()]


# ---------- Drawing ----------

def W(x, z, ox, oy):
    return ox + (x + HALF) * SCALE, oy + (HALF - z) * SCALE


def polyline(pts, ox, oy, colour, width_m, cap="round", opacity=1.0, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'}{W(x, z, ox, oy)[0]:.1f},{W(x, z, ox, oy)[1]:.1f}" for i, (x, z) in enumerate(pts))
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width_m * SCALE:.1f}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round" opacity="{opacity}"{extra}/>')


def circle(x, z, r_m, ox, oy, fill, stroke="none", sw=0, opacity=1.0, dash=None):
    cx, cy = W(x, z, ox, oy)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_m * SCALE:.1f}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}" opacity="{opacity}"{extra}/>')


def base(m, team, ox, oy):
    x, z = m["blue"] if team == "blue" else m["red"]
    col = BLUE if team == "blue" else RED
    out = [circle(x, z, BASE_R, ox, oy, col, opacity=0.28)]
    # The rim wall, with gaps where lanes leave the base.
    gaps = []
    for lane in m["lanes"]:
        pts = lane if team == "blue" else list(reversed(lane))
        a, b = pts[0], pts[1]
        gaps.append(math.atan2(b[1] - a[1], b[0] - a[0]))
    for path in m.get("paths", []):   # paths that start at the base get a gap too
        for px, pz in (path[0], path[-1]):
            if math.dist((px, pz), (x, z)) < BASE_R + 6:
                gaps.append(math.atan2(pz - z, px - x))
    steps = 72
    seg = []
    for i in range(steps + 1):
        ang = 2 * math.pi * i / steps
        near_gap = any(abs((ang - g + math.pi) % (2 * math.pi) - math.pi) < 0.42 for g in gaps)
        if near_gap:
            if len(seg) > 1:
                out.append(polyline(seg, ox, oy, WALL_EDGE, 1.6, cap="butt"))
            seg = []
            continue
        seg.append((x + BASE_R * math.cos(ang), z + BASE_R * math.sin(ang)))
    if len(seg) > 1:
        out.append(polyline(seg, ox, oy, WALL_EDGE, 1.6, cap="butt"))
    cx, cy = W(x, z, ox, oy)
    out.append(f'<rect x="{cx - 9}" y="{cy - 9}" width="18" height="18" rx="3" fill="{col}" '
               f'transform="rotate(45 {cx} {cy})"/>')
    return "".join(out)


def towers(m, ox, oy):
    out = []
    for lane in m["lanes"]:
        for frac, col in ((0.17, BLUE), (0.33, BLUE), (0.67, RED), (0.83, RED)):
            x, z = point_along(lane, frac)
            cx, cy = W(x, z, ox, oy)
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{col}" stroke="#0c1018" stroke-width="2"/>')
    return "".join(out)


def point_along(pts, frac):
    lengths = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    target = sum(lengths) * frac
    for i, l in enumerate(lengths):
        if target <= l:
            t = target / l
            return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t)
        target -= l
    return pts[-1]


def panel(m, ox, oy):
    out = [f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="{m["ground"]}"/>']
    if m["mode"] == "cave":
        # Solid rock everywhere; the lane, tunnels and chambers are carved out of it.
        out = [f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="#3a352f"/>']
        floor = "#1f1c22"
        for t in m["tunnels"]:
            out.append(polyline(t, ox, oy, floor, 6))
        for x, z, r in m["chambers"]:
            out.append(circle(x, z, r, ox, oy, floor))
        out.append(polyline(m["lanes"][0], ox, oy, floor, LANE_HALF * 2 + 4))
    for t in m.get("paths", []):
        out.append(polyline(t, ox, oy, "#4a4636", 5, opacity=0.9))
    if "river" in m:
        out.append(polyline(m["river"], ox, oy, RIVER, 8, cap="butt", opacity=0.85))
    for x, z, r, col, _ in m["zones"]:
        out.append(circle(x, z, r, ox, oy, col, opacity=0.85))
    for lane in m["lanes"]:
        out.append(polyline(lane, ox, oy, m["lane"], LANE_HALF * 2))
    for x, z, r in m["pits"]:
        out.append(circle(x, z, r, ox, oy, "#3b3328", opacity=0.9))
    for w in m["walls"]:
        out.append(polyline(w, ox, oy, WALL_EDGE, 5.2))
        out.append(polyline(w, ox, oy, WALL, 3.6))
    for x, z, r in m["brush"]:
        out.append(circle(x, z, r, ox, oy, BRUSH, opacity=0.95))
    for x, z in m["camps"]:
        out.append(circle(x, z, 2.6, ox, oy, "none", CAMP, 2, dash="4 3"))
    for x, z in m.get("lights", []):
        out.append(circle(x, z, 1.2, ox, oy, "#ffcf6a"))
        out.append(circle(x, z, 4, ox, oy, "#ffcf6a", opacity=0.12))
    for x, z, r, _, label in m["zones"]:
        if label:
            cx, cy = W(x, z + r + 2.5, ox, oy)
            out.append(f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" font-size="13" fill="{TEXT}" '
                       f'opacity="0.85">{label}</text>')
    out.append(towers(m, ox, oy))
    out.append(base(m, "blue", ox, oy))
    out.append(base(m, "red", ox, oy))
    for kind, x, z in m["spots"]:
        letter, col, _ = KINDS[kind]
        cx, cy = W(x, z, ox, oy)
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="{col}" stroke="#0c1018" stroke-width="2"/>'
                   f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" font-size="13" font-weight="700" '
                   f'fill="#0c1018">{letter}</text>')
    out.append(f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="none" stroke="{LINE}" stroke-width="2"/>')
    return "".join(out)


def legend(items, x, y):
    out = []
    for kind, col, name in items:
        if kind == "letter":
            letter = name[0]
            out.append(f'<circle cx="{x + 10}" cy="{y}" r="10" fill="{col}"/>'
                       f'<text x="{x + 10}" y="{y + 5}" text-anchor="middle" font-size="12" font-weight="700" '
                       f'fill="#0c1018">{letter}</text>')
            name = name[2:]
        elif kind == "dash":
            out.append(f'<circle cx="{x + 10}" cy="{y}" r="8" fill="none" stroke="{col}" stroke-width="2" '
                       f'stroke-dasharray="4 3"/>')
        elif kind == "line":
            out.append(f'<rect x="{x}" y="{y - 4}" width="20" height="8" rx="3" fill="{col}"/>')
        else:
            out.append(f'<circle cx="{x + 10}" cy="{y}" r="8" fill="{col}"/>')
        out.append(f'<text x="{x + 28}" y="{y + 5}" font-size="14" fill="{MUTED}">{name}</text>')
        x += 44 + len(name) * 7.4
    return "".join(out)


def plan(m):
    pad = 24
    top = 74
    w = SIZE + pad * 2
    h = top + SIZE + 126
    body = [f'<rect width="{w}" height="{h}" fill="{BG}"/>',
            f'<text x="{pad}" y="36" font-size="24" font-weight="700" fill="{TEXT}">{m["name"]}</text>',
            f'<text x="{pad}" y="60" font-size="14" fill="{MUTED}">{m["sub"]} · 140 × 140m</text>',
            panel(m, pad, top)]
    row1 = [("line", m["lane"], "Lane"), ("dot", BLUE, "Blue tower / base"), ("dot", RED, "Red tower / base")]
    if m["mode"] == "cave":
        row1 += [("line", "#3a352f", "Solid rock"), ("dot", "#ffcf6a", "Light (torch, crystal)")]
    else:
        row1 += [("line", WALL, "Wall / cliff"), ("dot", BRUSH, "Brush"), ("dash", CAMP, "Jungle camp")]
        if "river" in m:
            row1.append(("line", RIVER, "River"))
        if m.get("paths"):
            row1.append(("line", "#4a4636", "Path"))
    kinds = sorted({k for k, _, _ in m["spots"]}, key=list(KINDS).index)
    row2 = [("letter", KINDS[k][1], f"{KINDS[k][0]} {KINDS[k][2]}") for k in kinds]
    items = row1 + row2
    for i in range(0, len(items), 4):
        body.append(legend(items[i:i + 4], pad, top + SIZE + 30 + 30 * (i // 4)))
    html = (f'<!DOCTYPE html><html><body style="margin:0;background:{BG}">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'font-family="Segoe UI, Arial, sans-serif">{"".join(body)}</svg></body></html>')
    return html, int(w), int(h)


IMAGES = {f"plan-{m['name'].lower()}": plan(m) for m in MAPS}

if __name__ == "__main__":
    for name, (html, w, h) in IMAGES.items():
        with open(os.path.join(OUT, f"{name}.html"), "w", encoding="utf-8") as f:
            f.write(html)
        print(name, w, h)
