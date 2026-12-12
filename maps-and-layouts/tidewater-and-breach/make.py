"""Plan pictures for the two new maps, Tidewater and Breach.

Reuses the colours and drawing helpers of ../mvp-layouts/make.py, so the new plans look like the three
existing ones. Each picture has two panels: Tidewater at high and low tide, Breach at the start and late
in a match (cracked walls broken).

    python make.py   # writes plan-tidewater.html and plan-breach.html, then render them with headless Edge
"""
import math
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(OUT, "..", "mvp-layouts"))
import make as base_make  # noqa: E402  (the existing plans' helpers)
from make import (BG, LINE, TEXT, MUTED, BLUE, RED, WALL, WALL_EDGE, BRUSH, CAMP, KINDS, SIZE, SCALE,  # noqa: E402
                  W, polyline, circle, towers, legend, mirror_x, mirror_z, point_flip, four_ways)

WATER = "#1f6f86"
WATER_DEEP = "#185a70"
SAND = "#c9b27a"
SAND_DRY = "#d8c48c"
BRIDGE = "#8a6a44"
CRACK = "#e07b2e"
RUBBLE = "#9a9183"
PLAZA = "#8f7a5c"


def all4(pts):
    """Designed for Blue's west/south quarter, mirrored within the team (x) and Blue-Red (z)."""
    return four_ways(pts, mirror_x, mirror_z)


def all4_x_then_z(pts):
    """Designed for Blue's north-west quarter on Breach: mirrored north-south (z) and Blue-Red (x)."""
    return four_ways(pts, mirror_z, mirror_x)


# ---------- Tidewater: two shore lanes round a lagoon; the tide opens sandbars ----------

def tidewater():
    west = [(0, -56), (-34, -52), (-54, -30), (-56, 0), (-54, 30), (-34, 52), (0, 56)]
    walls = []
    for w in ([(-46, -36), (-38, -42)], [(-17, -38), (-10, -40)]):
        walls += all4(w)
    brush = []
    for b in ((-46, -14, 3.2), (-8, -38, 2.6), (-30, -30, 2.6)):
        for p in all4([b[:2]]):
            brush.append((p[0][0], p[0][1], b[2]))
    camps = [p[0] for p in all4([(-24, -42)])]
    # Sandbars rise at low tide: shrine islets to the centre, and a bar across each corner of the lagoon.
    bars = [[(-23, 6), (0, 0)], [(23, -6), (0, 0)]]
    bars += all4([(-37, -17), (-20, -24), (0, -25)])
    return {
        "name": "Tidewater", "sub": "2 shore lanes round a lagoon; low tide raises sandbars across it",
        "ground": "#3f6a3a", "lane": "#cdb37f",
        "blue": (0, -56), "red": (0, 56),
        "lanes": [west, [(-x, z) for x, z in west]],
        # Bridges stay up all match: one from each base to the centre, one from each lane to its shrine islet.
        "paths": [[(0, -44), (0, -9)], [(0, 44), (0, 9)]],
        "bridges": [[(0, -44), (0, -9)], [(0, 44), (0, 9)], [(-44, 6), (-23, 6)], [(44, -6), (23, -6)]],
        "lagoon": (0, 0, 38, 31),
        "islets": [(0, 0, 10), (-23, 6, 6.5), (23, -6, 6.5)],
        "bars": bars,
        "walls": walls, "brush": brush, "camps": camps,
        "spots": [("guardian", 0, 0), ("shrine", -23, 6), ("shrine", 23, -6)],
        "tide_spots": [("shard", -20, -24), ("shard", 20, 24)],
        "look": [("#3f6a3a", "Palm green"), ("#cdb37f", "Sand"), (WATER, "Lagoon"), ("#7fd6d0", "Shallows"),
                 (BRIDGE, "Driftwood"), ("#ffe7a8", "Noon sun")],
    }


def tidewater_panel(m, ox, oy, low):
    out = [f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="{m["ground"]}"/>']
    cx0, cz0, rx, rz = m["lagoon"]
    cx, cy = W(cx0, cz0, ox, oy)
    # Beach ring, then water. At low tide the water pulls back a little and shows the shallows.
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{(rx + 4) * SCALE}" ry="{(rz + 4) * SCALE}" fill="{SAND_DRY}" opacity="0.55"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * SCALE}" ry="{rz * SCALE}" fill="{WATER}"/>')
    if low:
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * SCALE}" ry="{rz * SCALE}" fill="none" '
                   f'stroke="#7fd6d0" stroke-width="{3 * SCALE}" opacity="0.6"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{(rx - 12) * SCALE}" ry="{(rz - 11) * SCALE}" fill="{WATER_DEEP}" opacity="0.6"/>')
    for bar in m["bars"]:
        if low:
            out.append(polyline(bar, ox, oy, SAND, 6.5))
        else:
            out.append(polyline(bar, ox, oy, "#7fd6d0", 6.5, opacity=0.18))
    for x, z, r in m["islets"]:
        out.append(circle(x, z, r + 1.5, ox, oy, SAND_DRY))
        out.append(circle(x, z, r, ox, oy, "#4f7d43"))
    for b in m["bridges"]:
        out.append(polyline(b, ox, oy, "#5b452c", 6.6, cap="butt"))
        out.append(polyline(b, ox, oy, BRIDGE, 5.2, cap="butt"))
    for lane in m["lanes"]:
        out.append(polyline(lane, ox, oy, m["lane"], 10))
    for w in m["walls"]:
        out.append(polyline(w, ox, oy, WALL_EDGE, 5.2))
        out.append(polyline(w, ox, oy, WALL, 3.6))
    for x, z, r in m["brush"]:
        out.append(circle(x, z, r, ox, oy, BRUSH, opacity=0.95))
    for x, z in m["camps"]:
        out.append(circle(x, z, 2.6, ox, oy, "none", CAMP, 2, dash="4 3"))
    out.append(towers(m, ox, oy))
    out.append(base_make.base(m, "blue", ox, oy))
    out.append(base_make.base(m, "red", ox, oy))
    spots = m["spots"] + (m["tide_spots"] if low else [])
    for kind, x, z in spots:
        out.append(marker(kind, x, z, ox, oy))
    if not low:
        for kind, x, z in m["tide_spots"]:
            px, py = W(x, z, ox, oy)
            out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="none" stroke="{KINDS[kind][1]}" '
                       f'stroke-width="2" stroke-dasharray="3 3" opacity="0.7"/>')
    out.append(f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="none" stroke="{LINE}" stroke-width="2"/>')
    return "".join(out)


# ---------- Breach: a walled ruined city between the bases; heroes break the cracked walls ----------

def breach():
    north = [(-56, 0), (-50, 38), (-36, 54), (36, 54), (50, 38), (56, 0)]
    # The city wall, x and z from -30 to 30. Gates on the mid street (west and east); the north and south
    # walls are solid except for three cracked sections each.
    city = []
    city += all4_x_then_z([(-30, 30), (-30, 8)])
    city += all4_x_then_z([(-30, 30), (-22, 30)])
    city += all4_x_then_z([(-14, 30), (-5, 30)])
    cracked = all4_x_then_z([(-22, 30), (-14, 30)]) + [[(-5, 30), (5, 30)], [(-5, -30), (5, -30)]]
    # Inside: a block of ruined houses in each quarter, and the vault and armoury rooms either side of the plaza.
    houses = []
    houses += all4_x_then_z([(-22, 12), (-14, 12), (-14, 20)])
    houses += all4_x_then_z([(-9, 13), (-9, 24)])
    # Outside: rocks and fallen towers in the outskirts.
    rocks = []
    rocks += all4_x_then_z([(-41, 24), (-36, 30)])
    rocks += all4_x_then_z([(-12, 46), (-6, 48)])
    brush = []
    for b in ((-38, 16, 3.2), (-20, 36, 2.8)):
        for p in all4_x_then_z([b[:2]]):
            brush.append((p[0][0], p[0][1], b[2]))
    camps = [p[0] for p in all4_x_then_z([(-22, 43)])]
    return {
        "name": "Breach", "sub": "3 lanes; mid runs through a walled ruin, and its cracked walls can be broken",
        "ground": "#6b5a3e", "lane": "#b39a6e",
        "blue": (-56, 0), "red": (56, 0),
        "lanes": [north, [(x, -z) for x, z in north], [(-56, 0), (56, 0)]],
        "city": city, "cracked": cracked, "houses": houses, "rocks": rocks,
        "brush": brush, "camps": camps,
        "spots": [("relic", 0, 19), ("jugg", 0, -19), ("shard", 0, 42), ("shard", 0, -42)],
        "pits": [(0, 19, 5.5), (0, -19, 5.5), (0, 42, 3.5), (0, -42, 3.5)],
        "look": [("#6b5a3e", "Dust"), ("#b39a6e", "Old road"), ("#c8a878", "Sandstone"), ("#b0583a", "Terracotta"),
                 (CRACK, "Cracked wall"), ("#ffb36b", "Dusk sun")],
    }


def breach_panel(m, ox, oy, late):
    out = [f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="{m["ground"]}"/>']
    # The city floor: paving inside the walls, the plaza at the centre.
    x0, y0 = W(-30, 30, ox, oy)
    out.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{60 * SCALE:.1f}" height="{60 * SCALE:.1f}" fill="#7d6a4b"/>')
    out.append(circle(0, 0, 10, ox, oy, PLAZA))
    for lane in m["lanes"]:
        out.append(polyline(lane, ox, oy, m["lane"], 10))
    for x, z, r in m["pits"]:
        out.append(circle(x, z, r, ox, oy, "#3b3328", opacity=0.9))
    for w in m["rocks"]:
        out.append(polyline(w, ox, oy, WALL_EDGE, 5.2))
        out.append(polyline(w, ox, oy, WALL, 3.6))
    for w in m["houses"]:
        out.append(polyline(w, ox, oy, "#5e3a2a", 4.6, cap="square"))
        out.append(polyline(w, ox, oy, "#b0583a", 3.2, cap="square"))
    for w in m["city"]:
        out.append(polyline(w, ox, oy, "#9c845e", 5.2, cap="square"))
        out.append(polyline(w, ox, oy, "#c8a878", 3.6, cap="square"))
    for w in m["cracked"]:
        if late:
            # Broken: a gap with rubble on both sides.
            (ax, az), (bx, bz) = w
            for t in (0.12, 0.3, 0.7, 0.88):
                px, pz = ax + (bx - ax) * t, az + (bz - az) * t
                off = 2.2 if t < 0.5 else -2.2
                out.append(circle(px, pz + (off if az > 0 else -off), 1.1, ox, oy, RUBBLE))
        else:
            out.append(polyline(w, ox, oy, "#9c845e", 5.2, cap="butt"))
            out.append(polyline(w, ox, oy, CRACK, 3.6, cap="butt", dash="5 4"))
    for x, z, r in m["brush"]:
        out.append(circle(x, z, r, ox, oy, BRUSH, opacity=0.95))
    for x, z in m["camps"]:
        out.append(circle(x, z, 2.6, ox, oy, "none", CAMP, 2, dash="4 3"))
    out.append(towers(m, ox, oy))
    out.append(base_make.base(m, "blue", ox, oy))
    out.append(base_make.base(m, "red", ox, oy))
    for kind, x, z in m["spots"]:
        out.append(marker(kind, x, z, ox, oy))
    if late:
        # Arrows: the new ways into the city.
        for x in (-18, 0, 18):
            for z in (30, -30):
                px, py = W(x, z + (7 if z > 0 else -7), ox, oy)
                qx, qy = W(x, z + (-1 if z > 0 else 1), ox, oy)
                out.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{qx:.1f}" y2="{qy:.1f}" stroke="{TEXT}" '
                           f'stroke-width="2.5" marker-end="url(#arrow)" opacity="0.9"/>')
    out.append(f'<rect x="{ox}" y="{oy}" width="{SIZE}" height="{SIZE}" fill="none" stroke="{LINE}" stroke-width="2"/>')
    return "".join(out)


# ---------- Shared ----------

def marker(kind, x, z, ox, oy):
    letter, col, _ = KINDS[kind]
    cx, cy = W(x, z, ox, oy)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="{col}" stroke="#0c1018" stroke-width="2"/>'
            f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" font-size="13" font-weight="700" '
            f'fill="#0c1018">{letter}</text>')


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
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{TEXT}"/></marker></defs>',
            f'<text x="{pad}" y="36" font-size="24" font-weight="700" fill="{TEXT}">{m["name"]}</text>',
            f'<text x="{pad}" y="60" font-size="14" fill="{MUTED}">{m["sub"]} · 140 × 140m · 3v3</text>']
    for i, (title, note) in enumerate(titles):
        ox = pad + i * (SIZE + pad)
        body.append(f'<text x="{ox}" y="{top + 20}" font-size="17" font-weight="600" fill="{TEXT}">{title}'
                    f'<tspan font-size="14" font-weight="400" fill="{MUTED}">  {note}</tspan></text>')
        body.append(draw(m, ox, top + 34, i == 1))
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
    kinds = {k for k, _, _ in m["spots"] + m.get("tide_spots", [])}
    kinds = sorted(kinds, key=list(KINDS).index)
    return [("letter", KINDS[k][1], f"{KINDS[k][0]} {KINDS[k][2]}") for k in kinds]


def plan_tidewater():
    m = tidewater()
    items = [("line", m["lane"], "Lane"), ("dot", BLUE, "Blue tower / base"), ("dot", RED, "Red tower / base"),
             ("line", WATER, "Lagoon"), ("line", BRIDGE, "Bridge"), ("line", SAND, "Sandbar (low tide)"),
             ("line", WALL, "Rocks"), ("dot", BRUSH, "Brush"), ("dash", CAMP, "Jungle camp")] + objective_items(m)
    return two_panels(m, tidewater_panel,
                      [("High tide", "most of the match: bridges only"),
                       ("Low tide", "40s every 2:00: sandbars rise, shards wash up")], items)


def plan_breach():
    m = breach()
    items = [("line", m["lane"], "Lane"), ("dot", BLUE, "Blue tower / base"), ("dot", RED, "Red tower / base"),
             ("line", "#c8a878", "City wall"), ("line", CRACK, "Cracked wall"), ("dot", RUBBLE, "Rubble (broken)"),
             ("line", "#b0583a", "Ruined houses"), ("line", WALL, "Rocks"), ("dot", BRUSH, "Brush"),
             ("dash", CAMP, "Jungle camp")] + objective_items(m)
    return two_panels(m, breach_panel,
                      [("At the start", "the city is sealed: in only by the mid street"),
                       ("Late game", "every cracked wall broken: six new ways in")], items)


IMAGES = {"plan-tidewater": plan_tidewater(), "plan-breach": plan_breach()}

if __name__ == "__main__":
    for name, (html, w, h) in IMAGES.items():
        with open(os.path.join(OUT, f"{name}.html"), "w", encoding="utf-8") as f:
            f.write(html)
        print(name, w, h)
