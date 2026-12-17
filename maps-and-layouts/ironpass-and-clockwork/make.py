# Draws ironpass.png and clockwork.png: the game's own map pictures (map-*.png, copied from moba-arpg-game
# Assets/_Project/Scenes/Map_<Id>_Minimap.png) with the objectives on top. Coordinates are the game's metres.
#   python make.py, then render each .html with headless Edge (see the idea-writeup skill).
import base64

SIZE, PAD, TOP, KEY = 620, 24, 64, 76
INK, DIM, BACK = "#e8eaf0", "#9aa3b5", "#151821"
AMBER, TEAL, GOLD, VIOLET, CYAN, RED = "#ffab38", "#40d9cc", "#ffd14d", "#c39bff", "#8fe9ff", "#ff6a5a"


def at(x, z):
    return (x + 70) / 140 * SIZE, (70 - z) / 140 * SIZE


def diamond(x, z, color, r=9):
    px, py = at(x, z)
    return f'<path d="M{px} {py - r}L{px + r} {py}L{px} {py + r}L{px - r} {py}Z" fill="{color}" stroke="#000" stroke-width="1.5"/>'


def dot(x, z, color, r=6):
    px, py = at(x, z)
    return f'<circle cx="{px}" cy="{py}" r="{r}" fill="{color}" stroke="#000" stroke-width="1.5"/>'


def gate(x, z, across_z, color, shut):
    (px, py), half = at(x, z), 4.5 / 140 * SIZE
    dx, dy = (0, half) if across_z else (half, 0)
    dash = "" if shut else ' stroke-dasharray="3 5" opacity="0.75"'
    return f'<line x1="{px - dx}" y1="{py - dy}" x2="{px + dx}" y2="{py + dy}" stroke="{color}" stroke-width="{7 if shut else 3}"{dash}/>'


def route(points, color):
    d = "M" + "L".join(f"{a} {b}" for a, b in (at(*p) for p in points))
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>'


def label(x, z, text, color=INK, anchor="middle", dy=0):
    px, py = at(x, z)
    return (f'<text x="{px}" y="{py + dy}" fill="{color}" font-size="15" font-weight="600" text-anchor="{anchor}" '
            f'paint-order="stroke" stroke="#000" stroke-width="4">{text}</text>')


def panel(image, title, marks, left):
    data = base64.b64encode(open(image, "rb").read()).decode()
    return (f'<g transform="translate({left},{TOP})"><text x="0" y="-16" fill="{INK}" font-size="20" font-weight="600">{title}</text>'
            f'<image href="data:image/png;base64,{data}" width="{SIZE}" height="{SIZE}" style="image-rendering:pixelated"/>'
            f'{"".join(marks)}</g>')


def key(entries, width):
    x, out = PAD, []
    for shape, color, text in entries:
        y = TOP + SIZE + 40
        if shape == "diamond":
            out.append(f'<path d="M{x + 8} {y - 8}l8 8l-8 8l-8 -8Z" fill="{color}" stroke="#000"/>')
        elif shape == "dot":
            out.append(f'<circle cx="{x + 8}" cy="{y}" r="6" fill="{color}" stroke="#000"/>')
        else:
            out.append(f'<line x1="{x}" y1="{y}" x2="{x + 18}" y2="{y}" stroke="{color}" stroke-width="{6 if shape == "shut" else 3}"'
                       f'{"" if shape == "shut" else " stroke-dasharray=" + chr(34) + "3 4" + chr(34)}/>')
        out.append(f'<text x="{x + 26}" y="{y + 5}" fill="{DIM}" font-size="15">{text}</text>')
        x += 46 + len(text) * 7.6
    return "".join(out)


def page(panels, entries):
    width = PAD * 2 + SIZE * len(panels) + PAD * (len(panels) - 1)
    height = TOP + SIZE + KEY
    body = "".join(panel(*p, PAD + i * (SIZE + PAD)) for i, p in enumerate(panels))
    return (f'<!doctype html><meta charset="utf-8"><body style="margin:0;background:{BACK}">'
            f'<svg width="{width}" height="{height}" font-family="Segoe UI, sans-serif">{body}{key(entries, width)}</svg>', width, height)


def ironpass():
    camps = [dot(x, z, GOLD) for x in (-27, 27) for z in (-19, 19)]
    ring = f'<circle cx="{at(0, 0)[0]}" cy="{at(0, 0)[1]}" r="{5 / 140 * SIZE}" fill="none" stroke="{RED}" stroke-width="2.5"/>'
    marks = camps + [ring, diamond(0, 0, RED), diamond(0, 21, VIOLET), diamond(0, -21, VIOLET), diamond(0, 51, CYAN), diamond(0, -51, CYAN),
                     label(0, 0, "War Cart", dy=44), label(0, 21, "Shrine", dy=-16), label(0, -21, "Shrine", dy=28),
                     label(0, 51, "Shard", dy=-14), label(0, -51, "Shard", dy=26),
                     label(-34, 0, "Blue's end", dy=-12), label(34, 0, "Red's end", dy=-12)]
    return page([("map-ironpass.png", "Ironpass", marks)],
                [("diamond", RED, "War Cart"), ("diamond", VIOLET, "Shrine"), ("diamond", CYAN, "Shard"), ("dot", GOLD, "Jungle camp")])


def clockwork():
    def marks(hall):
        m = [gate(x, 0, True, AMBER, not hall) for x in (-21.5, 21.5)]
        m += [gate(x, z, False, TEAL, hall) for x in (-38, 38) for z in (-14.5, 14.5)]
        m += [dot(sx * x, sz * z, GOLD) for x, z in ((21, 27), (54, 49)) for sx in (-1, 1) for sz in (-1, 1)]
        if hall:
            m += [route([(0, 0), (-30, 0)], AMBER), route([(0, 0), (30, 0)], AMBER)]
        else:
            m += [route([(s * 10, -55), (s * 30, -53), (s * 42, -42), (s * 38, -24), (s * 38, 24), (s * 42, 42), (s * 30, 53), (s * 10, 55)], TEAL)
                  for s in (-1, 1)]
        m += [diamond(-35, 0, RED), diamond(35, 0, VIOLET), diamond(-16.5, 0, CYAN, 7), diamond(16.5, 0, CYAN, 7),
              dot(-9.5, 0, INK, 5), dot(9.5, 0, INK, 5),
              label(-35, 0, "Guardian", dy=-18), label(35, 0, "Reliquary", dy=-18)]
        return m
    return page([("map-clockwork.png", "Gallery gates open (the start)", marks(False)), ("map-clockwork.png", "Hall gates open", marks(True))],
                [("shut", AMBER, "Hall gate, shut"), ("shut", TEAL, "Gallery gate, shut"), ("open", DIM, "Open gate, or the way through"),
                 ("dot", INK, "Lever"), ("diamond", RED, "Guardian"), ("diamond", VIOLET, "Reliquary"), ("diamond", CYAN, "Shard"), ("dot", GOLD, "Camp")])


for name, (html, w, h) in {"ironpass": ironpass(), "clockwork": clockwork()}.items():
    open(f"{name}.html", "w", encoding="utf-8").write(html)
    print(name, w, h)
