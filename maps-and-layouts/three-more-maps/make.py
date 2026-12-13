"""Plan pictures for three more maps: Gloamwood, Frontier and Skyreach.

Reuses the colours and drawing helpers of ../mvp-layouts/make.py and the two-panel layout of
../tidewater-and-breach/make.py, so the new plans look like the other five. Each picture has two panels:
Gloamwood by day and by night, Frontier at the start and mid-match (outposts held), Skyreach on foot and
with the wind currents.

    python make.py   # writes plan-gloamwood.html, plan-frontier.html, plan-skyreach.html; render with headless Edge
"""
import math
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(OUT, "..", "mvp-layouts"))
import make as base_make  # noqa: E402  (the three maps' helpers)
from make import (BG, LINE, TEXT, MUTED, BLUE, RED, WALL, WALL_EDGE, BRUSH, CAMP, KINDS, SIZE, SCALE,  # noqa: E402
                  W, polyline, circle, towers, legend, mirror_x, mirror_diag, point_flip, four_ways, point_along)

HERO_SIGHT = 14.4          # metres, GameBuilder.HeroSight
NIGHT_SIGHT = HERO_SIGHT * 0.6
LANTERN_R = 6.0
TREE = "#1d4a2a"
TREE_EDGE = "#2c6a3c"
VOID = "#6f9fcb"
ISLAND = "#6d9a55"
ISLAND_EDGE = "#d8d2c0"
BRIDGE = "#c9bfa6"
CURRENT = "#e9f6ff"
CLOUD = "#eef3f8"
OUTPOST = "#c9c2b4"


def team_pairs(pts):
    """Designed for Blue's west quarter on Gloamwood: mirrored west-east (x), then Blue-Red (through the centre)."""
    return four_ways(pts, mirror_x, point_flip)


def diag_pairs(pts):
    """Frontier, like Classic: mirrored across the diagonal (same team), then Blue-Red."""
    return four_ways(pts, mirror_diag, point_flip)


def spread(points_r, ways):
    out = []
    for x, z, r in points_r:
        for p in ways([(x, z)]):
            out.append((p[0][0], p[0][1], r))
    return out


def marker(kind, x, z, ox, oy):
    letter, col, _ = KINDS[kind]
    cx, cy = W(x, z, ox, oy)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="{col}" stroke="#0c1018" stroke-width="2"/>'
            f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" font-size="13" font-weight="700" '
            f'fill="#0c1018">{letter}</text>')


def label(text, x, z, ox, oy, size=13, col=TEXT, anchor="middle"):
    cx, cy = W(x, z, ox, oy)
    return (f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{col}" '
            f'font-weight="600" paint-order="stroke" stroke="#0c1018" stroke-width="3">{text}</text>')


def arrow(a, b, ox, oy, col=TEXT, bend=0.0, width=2.5, dash=None, both=False):
    (ax, az), (bx, bz) = a, b
    p, q = W(ax, az, ox, oy), W(bx, bz, ox, oy)
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    cx, cy = mx - dy * bend, my + dx * bend
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    mid = f"arrow{col[1:]}"
    start = f' marker-start="url(#{mid})"' if both else ""
    return (f'<path d="M{p[0]:.1f},{p[1]:.1f} Q{cx:.1f},{cy:.1f} {q[0]:.1f},{q[1]:.1f}" fill="none" stroke="{col}" '
            f'stroke-width="{width}" marker-end="url(#{mid})"{start}{extra} opacity="0.95"/>')


def swatches(items, x, y):
    out = [f'<text x="{x}" y="{y + 5}" font-size="14" font-weight="600" fill="{TEXT}">Look</text>']
    x += 48
    for col, name in items:
        out.append(f'<rect x="{x}" y="{y - 9}" width="26" height="18" rx="4" fill="{col}" stroke="{LINE}"/>')
        out.append(f'<text x="{x + 34}" y="{y + 5}" font-size="14" fill="{MUTED}">{name}</text>')
        x += 50 + len(name) * 7.4
    return "".join(out)


def two_panels(m, draw, titles, legend_items):
    pad = 24
    top = 74
    w = SIZE * 2 + pad * 3
    rows = math.ceil(len(legend_items) / 7)
    h = top + 34 + SIZE + 40 + rows * 30 + 44
    body = [f'<rect width="{w}" height="{h}" fill="{BG}"/>',
            "<defs>" + "".join(
                f'<marker id="arrow{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
                f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
                for c in (TEXT, BLUE, RED, CURRENT)) + "</defs>",
            f'<text x="{pad}" y="36" font-size="24" font-weight="700" fill="{TEXT}">{m["name"]}</text>',
            f'<text x="{pad}" y="60" font-size="14" fill="{MUTED}">{m["sub"]} · 140 × 140m · 3v3</text>']
    for i, (title, note) in enumerate(titles):
        ox = pad + i * (SIZE + pad)
        body.append(f'<text x="{ox}" y="{top + 20}" font-size="17" font-weight="600" fill="{TEXT}">{title}'
                    f'<tspan font-size="14" font-weight="400" fill="{MUTED}">  {note}</tspan></text>')
        body.append(f'<svg x="{ox}" y="{top + 34}" width="{SIZE}" height="{SIZE}" overflow="hidden">'
                    f'{draw(m, 0, 0, i == 1)}</svg>')
    y = top + 34 + SIZE + 34
    for i in range(0, len(legend_items), 7):
        body.append(legend(legend_items[i:i + 7], pad, y))
        y += 30
    body.append(swatches(m["look"], pad, y + 8))
    html = (f'<!DOCTYPE html><html><body style="margin:0;background:{BG}">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'font-family="Segoe UI, Arial, sans-serif">{"".join(body)}</svg></body></html>')
    return html, int(w), int(h)


def objective_items(m):
    kinds = sorted({k for k, _, _ in m["spots"]}, key=list(KINDS).index)
    return [("letter", KINDS[k][1], f"{KINDS[k][0]} {KINDS[k][2]}") for k in kinds]


def frame(ox, oy):
    return f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="none" stroke="{LINE}" stroke-width="2"/>'


# ---------- Gloamwood: 3 lanes through a dark forest; day and night ----------

def gloamwood():
    west = [(0, -56), (-30, -52), (-52, -34), (-57, 0), (-52, 34), (-30, 52), (0, 56)]
    # Mid winds through the trees; the S-bend is the same for both teams (turned round the centre).
    mid = [(0, -56), (0, -40), (9, -26), (9, -10), (0, 0), (-9, 10), (-9, 26), (0, 40), (0, 56)]
    trees_q = [
        [(-46, -24), (-38, -16)],
        [(-30, -44), (-20, -40)],
        [(-26, -26), (-22, -14)],
        [(-44, -4), (-38, 0)],
    ]
    trees = [w for t in trees_q for w in team_pairs(t)]
    brush = spread([(-36, -28, 3), (-16, -34, 2.6), (-30, -12, 3), (-20, 2, 2.6)], team_pairs)
    camps = [p[0] for p in team_pairs([(-28, -34)])]
    lanterns = []
    for lane in (west, [(-x, z) for x, z in west], mid):
        for f in (0.12, 0.27, 0.42, 0.58, 0.73, 0.88):
            lanterns.append(point_along(lane, f))
    return {
        "name": "Gloamwood", "sub": "3 lanes through a dark forest; at night sight shrinks to what the lanterns light",
        "ground": "#2b4a2c", "lane": "#8c7a58",
        "blue": (0, -56), "red": (0, 56),
        "lanes": [west, [(-x, z) for x, z in west], mid],
        "trees": trees, "brush": brush, "camps": camps, "lanterns": lanterns,
        "spots": [("shrine", -32, 8), ("shrine", 32, -8), ("shard", -44, -12), ("shard", 44, 12)],
        "pits": [(-32, 8, 6), (32, -8, 6), (-44, -12, 3.5), (44, 12, 3.5)],
        "look": [("#2b4a2c", "Moss"), ("#8c7a58", "Forest road"), (TREE, "Old trees"), ("#ffd27a", "Lantern"),
                 ("#9fb8e8", "Moonlight"), ("#6a5acd", "Wisps")],
    }


def gloamwood_panel(m, ox, oy, night):
    out = [f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="{m["ground"]}"/>']
    for x, z, r in m["pits"]:
        out.append(circle(x, z, r, ox, oy, "#203821", opacity=0.9))
    for lane in m["lanes"]:
        out.append(polyline(lane, ox, oy, m["lane"], 10))
    for w in m["trees"]:
        out.append(polyline(w, ox, oy, TREE_EDGE, 6.4))
        out.append(polyline(w, ox, oy, TREE, 4.8))
    for x, z, r in m["brush"]:
        out.append(circle(x, z, r, ox, oy, BRUSH, opacity=0.95))
    for x, z in m["camps"]:
        out.append(circle(x, z, 2.6, ox, oy, "none", CAMP, 2, dash="4 3"))
    out.append(towers(m, ox, oy))
    out.append(base_make.base(m, "blue", ox, oy))
    out.append(base_make.base(m, "red", ox, oy))
    for kind, x, z in m["spots"]:
        if kind == "shard" and not night:
            continue
        out.append(marker(kind, x, z, ox, oy))
    if night:
        out.append(f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="#050a1c" opacity="0.6"/>')
        for x, z in m["lanterns"]:
            out.append(circle(x, z, LANTERN_R, ox, oy, "#ffd27a", opacity=0.22))
        for kind, x, z in m["spots"]:
            out.append(marker(kind, x, z, ox, oy))
    for x, z in m["lanterns"]:
        out.append(circle(x, z, 0.9, ox, oy, "#ffd27a"))
    # A hero in the west woods: how far it sees.
    hx, hz = -30, -24
    out.append(circle(hx, hz, 1.3, ox, oy, BLUE, "#0c1018", 2))
    out.append(circle(hx, hz, HERO_SIGHT, ox, oy, "none", "#9fb8e8", 2, dash="6 4",
                      opacity=0.5 if night else 0.9))
    if night:
        out.append(circle(hx, hz, NIGHT_SIGHT, ox, oy, "#9fb8e8", "#9fb8e8", 2, opacity=0.35))
        out.append(label("night sight 8.6m", hx, hz - NIGHT_SIGHT - 2.5, ox, oy, 12, "#cfe0ff"))
    else:
        out.append(label("sight 14.4m", hx, hz - HERO_SIGHT - 2.5, ox, oy, 12, "#cfe0ff"))
    out.append(frame(ox, oy))
    return "".join(out)


def plan_gloamwood():
    m = gloamwood()
    items = [("line", m["lane"], "Lane"), ("dot", BLUE, "Blue tower / base"), ("dot", RED, "Red tower / base"),
             ("line", TREE, "Old trees (wall)"), ("dot", BRUSH, "Brush"), ("dash", CAMP, "Jungle camp"),
             ("dot", "#ffd27a", "Lantern (lit at night)"), ("dash", "#9fb8e8", "A hero's sight")] + objective_items(m)
    return two_panels(m, gloamwood_panel,
                      [("Day", "2:30 at a time: normal sight"),
                       ("Night", "1:30 at a time: 60% sight, except in lantern light; shards appear")], items)


# ---------- Frontier: 2 lanes round open steppe; capture outposts, then teleport to them ----------

def frontier():
    rocks_q = [[(-46, -14), (-42, -2)], [(-36, 14), (-26, 18)], [(-20, -2), (-9, 4)]]
    rocks = [w for r in rocks_q for w in diag_pairs(r)]
    brush = spread([(-44, 22, 3), (-38, -24, 2.6)], diag_pairs)
    camps = [p[0] for p in diag_pairs([(-30, -40)])]
    return {
        "name": "Frontier", "sub": "2 lanes round open steppe; capture outposts that shoot, see and take you there",
        "ground": "#6b6a3a", "lane": "#a58f63",
        "blue": (-48, -48), "red": (48, 48),
        "lanes": [
            [(-48, -48), (-58, -30), (-58, 50), (-50, 58), (30, 58), (48, 48)],
            [(-48, -48), (-30, -58), (50, -58), (58, -50), (58, 30), (48, 48)],
        ],
        "rocks": rocks, "brush": brush, "camps": camps,
        # Outposts: two on the anti-diagonal (as far from both bases), one forward of each base.
        "outposts": [("west", -30, 30), ("east", 30, -30), ("blue", -18, -18), ("red", 18, 18)],
        "spots": [("jugg", 0, 0), ("shard", -42, 42), ("shard", 42, -42)],
        "pits": [(0, 0, 7), (-42, 42, 3.5), (42, -42, 3.5)],
        "look": [("#6b6a3a", "Steppe grass"), ("#a58f63", "Wagon road"), (OUTPOST, "Palisade"),
                 ("#8a6a44", "Timber"), ("#e8d9a8", "Wide sky")],
    }


def outpost(x, z, owner, ox, oy):
    col = {"blue": BLUE, "red": RED}.get(owner, OUTPOST)
    out = []
    if owner:
        out.append(circle(x, z, 12, ox, oy, col, opacity=0.12))
    out.append(circle(x, z, 4, ox, oy, "none", col, 2.5, dash="5 3"))
    cx, cy = W(x, z, ox, oy)
    s = 3 * SCALE
    out.append(f'<rect x="{cx - s:.1f}" y="{cy - s:.1f}" width="{2 * s:.1f}" height="{2 * s:.1f}" fill="{col}" '
               f'stroke="#0c1018" stroke-width="2" transform="rotate(45 {cx:.1f} {cy:.1f})"/>')
    out.append(f'<text x="{cx:.1f}" y="{cy + 4.5:.1f}" text-anchor="middle" font-size="12" font-weight="700" '
               f'fill="#0c1018">O</text>')
    return "".join(out)


def frontier_panel(m, ox, oy, later):
    out = [f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="{m["ground"]}"/>']
    for x, z, r in m["pits"]:
        out.append(circle(x, z, r, ox, oy, "#4f4e2a", opacity=0.9))
    for lane in m["lanes"]:
        out.append(polyline(lane, ox, oy, m["lane"], 10))
    for w in m["rocks"]:
        out.append(polyline(w, ox, oy, WALL_EDGE, 5.2))
        out.append(polyline(w, ox, oy, WALL, 3.6))
    for x, z, r in m["brush"]:
        out.append(circle(x, z, r, ox, oy, BRUSH, opacity=0.95))
    for x, z in m["camps"]:
        out.append(circle(x, z, 2.6, ox, oy, "none", CAMP, 2, dash="4 3"))
    out.append(towers(m, ox, oy))
    out.append(base_make.base(m, "blue", ox, oy))
    out.append(base_make.base(m, "red", ox, oy))
    owners = {"west": "blue", "blue": "blue", "red": "red", "east": None} if later else {}
    for name, x, z in m["outposts"]:
        out.append(outpost(x, z, owners.get(name), ox, oy))
    for kind, x, z in m["spots"]:
        out.append(marker(kind, x, z, ox, oy))
    if later:
        out.append(arrow((-44, -42), (-31, 25), ox, oy, BLUE, bend=-0.12, dash="7 4"))
        out.append(arrow((-42, -44), (-21, -21), ox, oy, BLUE, bend=0.15, dash="7 4"))
        out.append(arrow((44, 42), (21, 21), ox, oy, RED, bend=0.15, dash="7 4"))
        out.append(label("contested", 30, -36.5, ox, oy, 12))
    out.append(frame(ox, oy))
    return "".join(out)


def plan_frontier():
    m = frontier()
    items = [("line", m["lane"], "Lane"), ("dot", BLUE, "Blue tower / base"), ("dot", RED, "Red tower / base"),
             ("dot", OUTPOST, "Outpost (neutral)"), ("dash", OUTPOST, "Capture ring"),
             ("line", BLUE, "Teleport from base"), ("line", WALL, "Rocks"), ("dot", BRUSH, "Tall grass"),
             ("dash", CAMP, "Jungle camp")] + objective_items(m)
    return two_panels(m, frontier_panel,
                      [("At the start", "four neutral outposts, open from 2:00"),
                       ("Mid-match", "held outposts shoot, see 12m, and take heroes there from base")], items)


# ---------- Skyreach: 1 lane across floating islands; wind currents join the rest ----------

def skyreach():
    lane = [(-56, 0), (-38, 5), (-20, -5), (0, 0), (20, -5), (38, 5), (56, 0)]
    lane_islands = [(-38, 5, 9), (-20, -5, 8), (0, 0, 11), (20, -5, 8), (38, 5, 9)]
    side_islands = [(0, 40, 12), (0, -40, 12), (-36, 34, 8.5), (-36, -34, 8.5), (36, 34, 8.5), (36, -34, 8.5)]
    # Each base has walkways to its own two jungle islands.
    walkways = [[(-50, 12), (-40, 27)], [(-50, -12), (-40, -27)], [(50, 12), (40, 27)], [(50, -12), (40, -27)]]
    # Wind currents, both ways: (from, to). Mirrored for Red.
    blue_side = [((-36, 26), (-37, 13)), ((-27, 37), (-12, 40)), ((-27, -37), (-12, -40)), ((-22, -12), (-31, -27))]
    currents = [((0, 10), (0, 29)), ((0, -10), (0, -29))]
    for a, b in blue_side:
        currents.append((a, b))
        currents.append(((-a[0], a[1]), (-b[0], b[1])))
    clouds = [(-7, 46, 2.6), (7, 46, 2.6), (-7, -46, 2.6), (7, -46, 2.6), (0, -6, 2.6)]
    return {
        "name": "Skyreach", "sub": "1 lane across floating islands; wind currents carry heroes to the others",
        "ground": VOID, "lane": BRIDGE,
        "blue": (-56, 0), "red": (56, 0),
        "lanes": [lane],
        "lane_islands": lane_islands, "side_islands": side_islands, "walkways": walkways,
        "currents": currents, "clouds": clouds,
        "camps": [(-38, 36), (-38, -32), (38, 36), (38, -32)],
        "spots": [("guardian", 0, 40), ("relic", 0, -40)],
        "look": [(VOID, "Open sky"), (ISLAND, "Island grass"), (ISLAND_EDGE, "White stone"), (BRIDGE, "Bridges"),
                 (CURRENT, "Wind currents"), ("#ffe9a8", "High sun")],
    }


def island(x, z, r, ox, oy):
    return circle(x, z, r + 1.2, ox, oy, ISLAND_EDGE) + circle(x, z, r, ox, oy, ISLAND)


def skyreach_panel(m, ox, oy, wind):
    out = [f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="{VOID}"/>']
    for i, (x, z) in enumerate([(-50, 52), (58, 58), (54, -54), (-50, -56), (60, 22)]):
        out.append(circle(x, z, 7 + i % 3, ox, oy, CLOUD, opacity=0.35))
    for team in ("blue", "red"):
        x, z = m[team]
        out.append(island(x, z, 16, ox, oy))
    for x, z, r in m["lane_islands"] + m["side_islands"]:
        out.append(island(x, z, r, ox, oy))
    for w in m["walkways"]:
        out.append(polyline(w, ox, oy, "#8f8670", 6.2, cap="butt"))
        out.append(polyline(w, ox, oy, BRIDGE, 5, cap="butt"))
    for lane in m["lanes"]:
        out.append(polyline(lane, ox, oy, "#8f8670", 11, cap="butt"))
        out.append(polyline(lane, ox, oy, BRIDGE, 10, cap="butt"))
    for x, z, r in m["clouds"]:
        out.append(circle(x, z, r, ox, oy, CLOUD, opacity=0.85))
    for x, z in m["camps"]:
        out.append(circle(x, z, 2.6, ox, oy, "none", CAMP, 2, dash="4 3"))
    out.append(towers(m, ox, oy))
    out.append(base_make.base(m, "blue", ox, oy))
    out.append(base_make.base(m, "red", ox, oy))
    for kind, x, z in m["spots"]:
        out.append(marker(kind, x, z, ox, oy))
    for a, b in m["currents"]:
        for x, z in (a, b):
            out.append(circle(x, z, 1.8, ox, oy, "none", CURRENT, 2))
        if wind:
            out.append(arrow(a, b, ox, oy, CURRENT, bend=0.18, width=2.5, dash="6 4", both=True))
    if not wind:
        out.append(label("on foot: only the lane and each base's own islands", 0, 63, ox, oy, 13))
    out.append(frame(ox, oy))
    return "".join(out)


def plan_skyreach():
    m = skyreach()
    items = [("line", BRIDGE, "Lane (bridges)"), ("dot", BLUE, "Blue tower / base"), ("dot", RED, "Red tower / base"),
             ("dot", ISLAND, "Island"), ("dot", VOID, "Open sky (no walking)"), ("dash", CURRENT, "Wind current (both ways)"),
             ("dot", CLOUD, "Cloud bank (brush)"), ("dash", CAMP, "Jungle camp")] + objective_items(m)
    return two_panels(m, skyreach_panel,
                      [("On foot", "the lane, and walkways to each base's islands"),
                       ("With the winds", "step on a current, land on the next island in 1.2s")], items)


IMAGES = {"plan-gloamwood": plan_gloamwood(), "plan-frontier": plan_frontier(), "plan-skyreach": plan_skyreach()}

if __name__ == "__main__":
    for name, (html, w, h) in IMAGES.items():
        with open(os.path.join(OUT, f"{name}.html"), "w", encoding="utf-8") as f:
            f.write(html)
        print(name, w, h)
