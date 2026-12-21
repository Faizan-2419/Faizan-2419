import os, random, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")

# ───────────── palette: "Jaipur Aurora" ─────────────
NIGHT, NIGHT2, CARD = "#0c0a24", "#15113a", "#17123f"
ROSE, GOLD, TEAL, VIOLET, LILAC = "#ff4d8d", "#ffb347", "#2de2c4", "#7c5cff", "#a78bfa"
INK, MUTED, LINE = "#f4efff", "#aaa3d6", "#2e2766"


def hx(c):
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    A, B = hx(a), hx(b)
    return "#%02x%02x%02x" % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))


def shade(c, f):
    return mix(c, "#000000", f) if f > 0 else mix(c, "#ffffff", -f)


class Font:
    def __init__(s, pkg, file):
        s.f = TTFont(os.path.join(FD, file))
        s.upm = s.f["head"].unitsPerEm
        s.cmap = s.f.getBestCmap()
        s.gs = s.f.getGlyphSet()
        s.hmtx = s.f["hmtx"]
        s.missing = set()

    def g(s, ch):
        n = s.cmap.get(ord(ch))
        if n is None:
            s.missing.add(ch)
            n = ".notdef"
        return n

    def width(s, t, size, ls=0):
        return sum(s.hmtx[s.g(c)][0] for c in t) * size / s.upm + ls * len(t)

    def d(s, t, size, x, y, ls=0, anchor="start"):
        w = s.width(t, size, ls)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        k = size / s.upm
        out, cx = [], x
        for c in t:
            n = s.g(c)
            pen = SVGPathPen(s.gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
            s.gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
            out.append(pen.getCommands())
            cx += s.hmtx[n][0] * k + ls
        return "".join(out)


U9 = Font("unbounded", "unbounded-latin-900-normal.woff2")
U7 = Font("unbounded", "unbounded-latin-700-normal.woff2")
S5 = Font("space-grotesk", "space-grotesk-latin-500-normal.woff2")
S7 = Font("space-grotesk", "space-grotesk-latin-700-normal.woff2")
J5 = Font("jetbrains-mono", "jetbrains-mono-latin-500-normal.woff2")
J7 = Font("jetbrains-mono", "jetbrains-mono-latin-700-normal.woff2")


def T(font, text, size, x, y, fill, ls=0, anchor="start", extra=""):
    return f'<path d="{font.d(text, size, x, y, ls, anchor)}" fill="{fill}" {extra}/>'


def wrap(font, text, size, maxw, ls=0):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.width(t, size, ls) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def lg(id, stops, x1=0, y1=0, x2=1, y2=0, units=None):
    u = f' gradientUnits="{units}"' if units else ""
    st = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else "") + "/>" for o, c, a in stops)
    return f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{st}</linearGradient>'


def rg(id, c, a0=0.5, a1=0.0):
    return (f'<radialGradient id="{id}"><stop offset="0" stop-color="{c}" stop-opacity="{a0}"/>'
            f'<stop offset="1" stop-color="{c}" stop-opacity="{a1}"/></radialGradient>')


def svg(w, h, body, defs="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title><defs>{defs}</defs>{body}</svg>')


def save(name, s):
    open(f"{OUT}/{name}", "w", encoding="utf-8").write(s)
    print(name, len(s) // 1024, "KB")


def cube(cx, cy, s, c1, c2, anim=None):
    k = 0.866
    top = f"{cx},{cy - s} {cx + k * s},{cy - s / 2} {cx},{cy} {cx - k * s},{cy - s / 2}"
    left = f"{cx - k * s},{cy - s / 2} {cx},{cy} {cx},{cy + s} {cx - k * s},{cy + s / 2}"
    right = f"{cx},{cy} {cx + k * s},{cy - s / 2} {cx + k * s},{cy + s / 2} {cx},{cy + s}"
    g = (f'<polygon points="{left}" fill="{shade(c2, .18)}"/><polygon points="{right}" fill="{shade(c2, .42)}"/>'
         f'<polygon points="{top}" fill="{shade(c1, -.12)}"/>'
         f'<polyline points="{cx - k * s},{cy - s / 2} {cx},{cy} {cx + k * s},{cy - s / 2}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.2"/>'
         f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy + s}" stroke="#fff" stroke-opacity=".18" stroke-width="1.2"/>')
    if anim:
        dy, dur = anim
        g += (f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {-dy};0 0" '
              f'dur="{dur}s" repeatCount="indefinite"/>')
        return f"<g>{g}</g>"
    return f"<g>{g}</g>"


def extrude(font, text, size, x, y, depth, c_face_stops, c_dark, c_mid, pid, anchor="start", step=0.85, ls=0):
    """3D extruded text: stacked offset copies + gradient face. Returns (defs, body)."""
    d = font.d(text, size, x, y, ls, anchor)
    defs = f'<path id="{pid}" d="{d}"/>' + lg(pid + "f", c_face_stops, 0, 0, 0, 1)
    body = ""
    for i in range(depth, 0, -1):
        body += f'<use xlink:href="#{pid}" x="{i * step:.2f}" y="{i * step:.2f}" fill="{mix(c_mid, c_dark, i / depth)}"/>'
    body += f'<use xlink:href="#{pid}" fill="url(#{pid}f)"/>'
    return defs, body


def chip(font, text, size, x, y, h, padx, fill, stroke=None, tcol=NIGHT, dash=None, sw=1.2):
    w = font.width(text, size) + padx * 2
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    r = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{fill}"{st}{ds}/>'
         + T(font, text, size, x + padx, y + h / 2 + size * 0.35, tcol))
    return r, w


def card(x, y, w, h, rx=22, stroke_id=None, fill=CARD, shadow=True):
    s = ""
    if shadow:
        s += f'<rect x="{x + 5}" y="{y + 8}" width="{w}" height="{h}" rx="{rx}" fill="#05030f" opacity=".55"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#shine)"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{("url(#" + stroke_id + ")") if stroke_id else LINE}" stroke-width="1.6"/>'
    return s


SHINE = lg("shine", [(0, "#ffffff", .10), (.5, "#ffffff", .0), (1, "#ffffff", .0)], 0, 0, 0, 1)
