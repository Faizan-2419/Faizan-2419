"""Render data-driven SVGs from data/github.json (hero, snake, skyline, stats, languages)."""
import datetime as dt, json, math, os
from lib import *

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
D = json.load(open(os.path.join(ROOT, "data", "github.json"), encoding="utf-8"))
PREVIEW = bool(os.environ.get("PREVIEW"))  # preview renderers ignore SMIL, so skip hidden start states
days = D["contributions"]["days"]
ST = D["contributions"]["stats"]
HEAT = ["#1a1546", "#4c3fb8", "#8b5cf6", "#ff4d8d", "#ffb347"]
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def nice(d):
    x = dt.date.fromisoformat(d)
    return f"{MON[x.month - 1]} {x.day}, {x.year}"


def stamp():
    return D["generated_at"][:10]


# ───────────────────────── 3D neural sphere (precomputed frames, pure SVG/SMIL) ─────────────────────────
def fib(n):
    ga, out = math.pi * (3 - math.sqrt(5)), []
    for i in range(n):
        y = 1 - 2 * (i + .5) / n
        r = math.sqrt(1 - y * y)
        out.append((math.cos(ga * i) * r, y, math.sin(ga * i) * r))
    return out


def rot(p, ay, ax):
    x, y, z = p
    c, s = math.cos(ay), math.sin(ay)
    x, z = x * c + z * s, -x * s + z * c
    c, s = math.cos(ax), math.sin(ax)
    y, z = y * c - z * s, y * s + z * c
    return x, y, z


def proj(p, cx, cy, R, dist=3.4):
    k = dist / (dist - p[2])
    return cx + R * p[0] * k, cy - R * p[1] * k, k


def fmt(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def anim(attr, vals, dur, extra=""):
    return f'<animate attributeName="{attr}" values="{";".join(vals)}" dur="{dur}s" repeatCount="indefinite" {extra}/>'


def neural_sphere(cx, cy, R, frames=48, dur=26, n=58, tilt=.38):
    pts = fib(n)
    edges = set()
    for i, p in enumerate(pts):
        near = sorted(range(n), key=lambda j: -(p[0] * pts[j][0] + p[1] * pts[j][1] + p[2] * pts[j][2]))[1:4]
        for j in near:
            edges.add((min(i, j), max(i, j)))
    edges = sorted(edges)
    seq = [i / frames * 2 * math.pi for i in range(frames + 1)]
    P = [[rot(p, a, tilt) for p in pts] for a in seq]
    S = [[proj(q, cx, cy, R) for q in fr] for fr in P]
    out = ""
    # edges
    for (a, b) in edges:
        x1, y1, x2, y2, op = [], [], [], [], []
        for f in range(frames + 1):
            za, zb = P[f][a][2], P[f][b][2]
            x1.append(fmt(S[f][a][0])); y1.append(fmt(S[f][a][1])); x2.append(fmt(S[f][b][0])); y2.append(fmt(S[f][b][1]))
            op.append("%.2f" % (.05 + .5 * ((za + zb) / 2 + 1) / 2))
        col = mix(ROSE, TEAL, (pts[a][1] + 1) / 2)
        out += (f'<line x1="{x1[0]}" y1="{y1[0]}" x2="{x2[0]}" y2="{y2[0]}" stroke="{col}" stroke-width="1.1" stroke-opacity="{op[0]}">'
                + anim("x1", x1, dur) + anim("y1", y1, dur) + anim("x2", x2, dur) + anim("y2", y2, dur) + anim("stroke-opacity", op, dur) + "</line>")
    # nodes
    ramp = [ROSE, GOLD, TEAL, LILAC]
    for i in range(n):
        t = (pts[i][1] + 1) / 2 * (len(ramp) - 1)
        col = mix(ramp[int(t)], ramp[min(int(t) + 1, 3)], t - int(t))
        xs, ys, rs, os_ = [], [], [], []
        for f in range(frames + 1):
            x, y, k = S[f][i]
            z = P[f][i][2]
            xs.append(fmt(x)); ys.append(fmt(y)); rs.append("%.1f" % (1.6 + 3.2 * (z + 1) / 2)); os_.append("%.2f" % (.25 + .75 * (z + 1) / 2))
        out += (f'<circle cx="{xs[0]}" cy="{ys[0]}" r="{rs[0]}" fill="{col}" opacity="{os_[0]}">' + anim("cx", xs, dur) + anim("cy", ys, dur)
                + anim("r", rs, dur) + anim("opacity", os_, dur) + "</circle>")
    # two orbit rings in 3D
    for ri, (tx, col, rad) in enumerate([(1.15, GOLD, 1.28), (-.7, TEAL, 1.45)]):
        ds = []
        for f in range(frames + 1):
            pts2 = []
            for t in range(48):
                a = t / 48 * 2 * math.pi
                q = rot(rot((math.cos(a) * rad, 0, math.sin(a) * rad), 0, tx), seq[f] * (1 if ri == 0 else -1) * .5, tilt)
                x, y, _ = proj(q, cx, cy, R)
                pts2.append(f"{fmt(x)} {fmt(y)}")
            ds.append("M" + " L".join(pts2) + "Z")
        out += (f'<path d="{ds[0]}" fill="none" stroke="{col}" stroke-opacity=".55" stroke-width="1.4" stroke-dasharray="2 6">'
                + anim("d", ds, dur) + "</path>")
    return out


# ───────────────────────── HERO ─────────────────────────
def hero():
    W, H = 1000, 520
    cx, cy, R = 775, 255, 165
    defs = (lg("bg", [(0, "#0c0a24", None), (.55, "#1b1150", None), (1, "#2b1148", None)], 0, 0, 1, 1)
            + rg("gR", ROSE, .42) + rg("gT", TEAL, .30) + rg("gG", GOLD, .26) + rg("gV", VIOLET, .38) + rg("core", LILAC, .55)
            + '<linearGradient id="gridv" x1="0" y1="350" x2="0" y2="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ff4d8d" stop-opacity="0"/><stop offset="1" stop-color="#ff4d8d" stop-opacity=".55"/></linearGradient>')
    b = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    b += f'<circle cx="110" cy="70" r="360" fill="url(#gR)"/><circle cx="940" cy="470" r="330" fill="url(#gT)"/><circle cx="870" cy="40" r="260" fill="url(#gG)"/><circle cx="{cx}" cy="{cy}" r="260" fill="url(#gV)"/>'
    random.seed(11)
    for i in range(36):
        x, y, r = random.randint(8, 992), random.randint(8, 330), random.choice([1, 1.2, 1.6])
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".5"><animate attributeName="opacity" values=".1;.9;.1" dur="{random.uniform(2.5, 6):.1f}s" repeatCount="indefinite"/></circle>'
    hz = 350
    for k in range(-14, 15):
        b += f'<line x1="500" y1="{hz}" x2="{500 + k * 95}" y2="{H}" stroke="url(#gridv)" stroke-width="1.1"/>'
    for i in range(1, 8):
        t = (i / 7) ** 2
        y = hz + (H - hz) * t
        b += f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" stroke="{ROSE}" stroke-opacity="{.07 + .4 * t:.2f}" stroke-width="1.1"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{R * 1.05}" fill="url(#core)"/>'
    b += neural_sphere(cx, cy, R)
    # HUD frame
    for (x, y, sx, sy) in [(24, 24, 1, 1), (976, 24, -1, 1), (24, 496, 1, -1), (976, 496, -1, -1)]:
        b += f'<path d="M{x} {y + sy * 22} V{y} H{x + sx * 22}" fill="none" stroke="{TEAL}" stroke-opacity=".7" stroke-width="2"/>'
    b += T(J7, "~/faizan  $ ./intelligence --live", 14, 56, 58, TEAL)
    b += f'<rect x="{56 + J7.width("~/faizan  $ ./intelligence --live", 14) + 8:.0f}" y="46" width="8" height="15" fill="{ROSE}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>'
    b += T(S7, "Hello, I’m", 22, 56, 112, GOLD, ls=1.5)
    d1, b1 = extrude(U9, "FAIZANUR", 74, 54, 196, 13, [(0, "#ffe29a", None), (.55, GOLD, None), (1, ROSE, None)], "#2a0b3a", "#c23a78", "n1")
    d2, b2 = extrude(U9, "RAHMAN", 74, 54, 282, 13, [(0, "#ffe29a", None), (.55, GOLD, None), (1, ROSE, None)], "#2a0b3a", "#c23a78", "n2")
    defs += d1 + d2
    b += b1 + b2
    b += T(S7, "AI / ML Engineer  ·  Generative AI  ·  Computer Vision", 20, 56, 332, INK, ls=.3)
    b += T(S5, "Data Analytics  ·  FastAPI backends  ·  B.Tech CSE, Jaipur", 19, 56, 358, MUTED, ls=.3)
    x = 56
    chips = [(f"{D['user'].get('public_repos', len(D.get('repos', [])))} public repositories", TEAL),
             (f"{ST['total']} contributions in the last year", GOLD), (f"{ST['active_days']} active days", ROSE)]
    for t, c in chips:
        r, w = chip(S7, t, 15, x, 392, 34, 16, "#1d1650", c, INK)
        b += r
        x += w + 10
    b += T(J5, f"Jaipur 26.91°N 75.79°E   ·   live data refreshed {stamp()}", 13, 56, 470, MUTED)
    b += T(J5, "scroll down for the interactive 3D lab", 13, 944, 470, MUTED, anchor="end")
    return svg(W, H, b, defs, "Faizanur Rahman, AI and ML engineer. Rotating 3D neural network.")


# ───────────────────────── contribution grid helpers ─────────────────────────
def grid():
    g = {}
    for d in days:
        g[(d["week"], d["weekday"])] = d
    return g, max(d["week"] for d in days) + 1


def title_block(title, sub, W):
    return T(U7, title, 22, 30, 44, INK) + T(S5, sub, 15, 30, 68, MUTED)


def legend(x, y):
    s = T(S5, "Less", 13, x, y + 11, MUTED)
    cx = x + 36
    for c in HEAT:
        s += f'<rect x="{cx}" y="{y}" width="14" height="14" rx="3.5" fill="{c}"/>'
        cx += 19
    return s + T(S5, "More", 13, cx + 4, y + 11, MUTED)


# ───────────────────────── 3D contribution skyline ─────────────────────────
def skyline():
    g, nw = grid()
    mx = max(d["count"] for d in days) or 1
    dx, bw, rp, bdp, k1, k2 = 17.0, 13.5, 13.0, 10.5, .42, .62
    ox, oy = bdp * k1, bdp * k2
    x0, y0 = 30, 330
    W, H = 1000, 440
    defs = (lg("bg", [(0, "#120d36", None), (1, "#0c0a24", None)], 0, 0, 0, 1) + rg("beam", GOLD, .9)
            + f'<linearGradient id="gnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".18"/><stop offset="1" stop-color="{ROSE}" stop-opacity=".05"/></linearGradient>')
    b = f'<rect width="{W}" height="{H}" rx="26" fill="url(#bg)"/><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="25" fill="none" stroke="{LINE}" stroke-width="1.6"/>'
    b += title_block("Contribution skyline", f"{ST['total']} contributions in the last year · every day is a tower · built from my public calendar", W)
    # ground slab
    gx1, gx2 = x0 - 8, x0 + (nw - 1) * dx + bw + 6 * rp * k1 + ox + 8
    b += f'<polygon points="{gx1},{y0 + 10} {gx2 - 6 * rp * k1 - ox},{y0 + 10} {gx2},{y0 - 6 * rp * k2 - oy - 8} {gx1 + 6 * rp * k1 + ox},{y0 - 6 * rp * k2 - oy - 8}" fill="url(#gnd)"/>'
    # tiles
    for (w, r), d in sorted(g.items(), key=lambda kv: (-kv[0][1] * -1, kv[0][0])):
        pass
    cells = sorted(g.items(), key=lambda kv: (kv[0][1], kv[0][0]))  # row (back→front), then column
    zd = lambda r: (6 - r) * rp
    for (w, r), d in cells:
        X, Y = x0 + w * dx + zd(r) * k1, y0 - zd(r) * k2
        b += f'<polygon points="{X:.1f},{Y:.1f} {X + bw:.1f},{Y:.1f} {X + bw + ox:.1f},{Y - oy:.1f} {X + ox:.1f},{Y - oy:.1f}" fill="{HEAT[0]}" opacity=".85"/>'
    best = None
    for (w, r), d in cells:
        if d["count"] <= 0:
            continue
        X, Y = x0 + w * dx + zd(r) * k1, y0 - zd(r) * k2
        h = 8 + 150 * (d["count"] / mx) ** .6
        c = HEAT[max(1, d["level"])]
        front, side, top = shade(c, .12), shade(c, .45), shade(c, -.18)
        body = (f'<rect x="0" y="{-h:.1f}" width="{bw}" height="{h:.1f}" fill="{front}"/>'
                f'<polygon points="{bw},0 {bw + ox:.1f},{-oy:.1f} {bw + ox:.1f},{-h - oy:.1f} {bw},{-h:.1f}" fill="{side}"/>'
                f'<polygon points="0,{-h:.1f} {bw},{-h:.1f} {bw + ox:.1f},{-h - oy:.1f} {ox:.1f},{-h - oy:.1f}" fill="{top}"/>'
                f'<polyline points="0,{-h:.1f} {bw},{-h:.1f} {bw + ox:.1f},{-h - oy:.1f}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>')
        begin = .15 + w * .045
        start = "" if PREVIEW else ' transform="scale(1 0)"'
        breathe = (f'<g>{body}<animateTransform attributeName="transform" type="scale" values="1 1;1 1.06;1 1" dur="5.5s" '
                   f'begin="{begin + 1.6 + w * .1:.2f}s" repeatCount="indefinite"/></g>')
        b += (f'<g transform="translate({X:.1f},{Y:.1f})"><g{start}>{breathe}'
              f'<animateTransform attributeName="transform" type="scale" values="1 0;1 1" dur=".9s" begin="{begin:.2f}s" fill="freeze" '
              f'calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/></g></g>')
        if best is None or d["count"] > best[0]["count"]:
            best = (d, X, Y, h)
    if best:
        d, X, Y, h = best
        tx, ty = X + bw / 2 + ox / 2, Y - h - oy - 4
        b += f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="16" fill="url(#beam)"><animate attributeName="r" values="10;20;10" dur="2.4s" repeatCount="indefinite"/></circle>'
        b += f'<path d="M{tx:.1f} {ty:.1f} L{tx + 34:.1f} {ty - 22:.1f} H{tx + 60:.1f}" fill="none" stroke="{GOLD}" stroke-width="1.5"/>'
        b += T(S7, f"Best day: {d['count']} contributions", 14, tx + 66, ty - 17, GOLD)
        b += T(S5, nice(d["date"]), 13, tx + 66, ty + 1, MUTED)
    # month labels
    prev, last = None, -9
    for w in range(nw):
        d = g.get((w, 0)) or g.get((w, 3))
        if not d:
            continue
        m = int(d["date"][5:7])
        if m != prev:
            if w - last >= 3:
                b += T(S7, MON[m - 1], 13, x0 + w * dx, y0 + 28, MUTED)
                last = w
            prev = m
    b += legend(W - 200, H - 36)
    b += T(S5, f"active days {ST['active_days']}   ·   longest streak {ST['longest_streak']}   ·   current streak {ST['current_streak']}", 13, 30, H - 25, MUTED)
    return svg(W, H, b, defs, f"3D skyline of {ST['total']} GitHub contributions in the last year")


# ───────────────────────── snake over the real heatmap ─────────────────────────
def snake():
    g, nw = grid()
    cs, pitch, L = 15, 18, 8
    x0, y0 = 23, 100
    W, H = 1000, y0 + 7 * pitch + 66
    path = []
    for w in range(nw):
        rows = range(7) if w % 2 == 0 else range(6, -1, -1)
        path += [(w, r) for r in rows if (w, r) in g]
    n = len(path)
    N = n + L + 28
    step = .07
    T_ = N * step
    pos = lambda c, r: (x0 + c * pitch, y0 + r * pitch)
    defs = lg("bg", [(0, "#120d36", None), (1, "#0c0a24", None)], 0, 0, 0, 1) + rg("hg", GOLD, .7)
    b = f'<rect width="{W}" height="{H}" rx="26" fill="url(#bg)"/><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="25" fill="none" stroke="{LINE}" stroke-width="1.6"/>'
    b += title_block("Contribution snake", f"it eats my real contributions, {ST['total']} in the last year · refreshed daily", W)
    when = {p: i for i, p in enumerate(path)}
    for (w, r), d in sorted(g.items()):
        x, y = pos(w, r)
        c = HEAT[d["level"]]
        if d["level"] == 0:
            b += f'<rect x="{x}" y="{y}" width="{cs}" height="{cs}" rx="4" fill="{c}"/>'
        else:
            f = (when[(w, r)] + 1) / N
            b += (f'<rect x="{x}" y="{y}" width="{cs}" height="{cs}" rx="4" fill="{c}">'
                  f'<animate attributeName="fill" dur="{T_:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{f:.4f};{min(f + .012, .999):.4f};1" values="{c};#ffffff;{HEAT[0]};{HEAT[0]}"/></rect>')
    prev, last = None, -9
    for w in range(nw):
        d = g.get((w, 0)) or g.get((w, 3))
        if d and int(d["date"][5:7]) != prev:
            prev = int(d["date"][5:7])
            if w - last >= 3:
                b += T(S7, MON[prev - 1], 13, x0 + w * pitch, y0 - 10, MUTED)
                last = w
    for k in range(L, -1, -1):  # tail first so the head draws on top
        xs, ys = [], []
        for t in range(N):
            i = t - k
            c, r = path[i] if 0 <= i < n else (-9, -9)
            x, y = pos(c, r)
            xs.append(str(x)); ys.append(str(y))
        col = GOLD if k == 0 else mix(ROSE, VIOLET, k / L)
        sz = cs if k == 0 else cs - 1 - k * .35
        off = (cs - sz) / 2
        op = 1 if k == 0 else max(.35, 1 - k * .09)
        b += (f'<rect x="{xs[0]}" y="{ys[0]}" width="{sz:.1f}" height="{sz:.1f}" rx="5" fill="{col}" opacity="{op:.2f}" transform="translate({off:.1f},{off:.1f})">'
              f'<animate attributeName="x" dur="{T_:.2f}s" repeatCount="indefinite" calcMode="discrete" values="{";".join(xs)}"/>'
              f'<animate attributeName="y" dur="{T_:.2f}s" repeatCount="indefinite" calcMode="discrete" values="{";".join(ys)}"/></rect>')
    b += legend(W - 200, H - 36)
    b += T(S5, f"best day {ST['best_day']['count']} on {nice(ST['best_day']['date'])}" if ST.get("best_day") else "", 13, 30, H - 25, MUTED)
    return svg(W, H, b, defs, "Snake animation eating the real GitHub contribution heatmap")


# ───────────────────────── stats + languages ─────────────────────────
def stats():
    W, H = 1000, 190
    items = [(str(D["user"].get("public_repos", len(D["repos"]))), "public repositories", "all on GitHub", ROSE, GOLD),
             (str(ST["total"]), "contributions", "in the last 12 months", TEAL, LILAC),
             (str(ST["active_days"]), "active days", f"best day: {ST['best_day']['count'] if ST.get('best_day') else 0}", GOLD, ROSE),
             (str(ST["longest_streak"]), "day streak", f"current streak: {ST['current_streak']}", LILAC, TEAL)]
    defs, b = SHINE, ""
    for i, (n, l1, l2, c1, c2) in enumerate(items):
        x = 10 + i * 248
        defs += lg(f"s{i}", [(0, c1, None), (1, c2, None)], 0, 0, 1, 1)
        b += card(x, 14, 232, 160, 22, f"s{i}")
        size = 58 if len(n) < 3 else 48
        d, bb = extrude(U9, n, size, x + 116, 100, 8, [(0, mix(c1, "#fff", .5), None), (.6, c1, None), (1, c2, None)], "#12081f", shade(c2, .55), f"st{i}", "middle", .8)
        defs += d
        b += bb + T(S7, l1, 16, x + 116, 133, INK, anchor="middle") + T(S5, l2, 14, x + 116, 154, MUTED, anchor="middle")
    return svg(W, H, b, defs, "Live GitHub numbers")


def languages():
    langs = D.get("languages", [])[:8]
    W, H = 1000, 250
    basis = "share of public repositories by primary language" if D.get("languages_basis") == "repositories" else "share of code bytes in public repositories"
    defs = '<clipPath id="bar"><rect x="30" y="86" width="940" height="26" rx="13"><animate attributeName="width" values="0;940" dur="1.6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/></rect></clipPath>'
    b = f'<rect width="{W}" height="{H}" rx="26" fill="url(#bgx)"/><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="25" fill="none" stroke="{LINE}" stroke-width="1.6"/>'
    defs += lg("bgx", [(0, "#120d36", None), (1, "#0c0a24", None)], 0, 0, 0, 1)
    b += title_block("Languages", basis + ". Not a skill rating", W)
    x = 30
    tot = sum(l["value"] for l in langs) or 1
    segs = ""
    for l in langs:
        w = 940 * l["value"] / tot
        segs += f'<rect x="{x:.1f}" y="86" width="{w + .5:.1f}" height="26" fill="{l["color"]}"/>'
        x += w
    b += f'<g clip-path="url(#bar)">{segs}</g>'
    for i, l in enumerate(langs):
        cx, cy = 30 + (i % 4) * 236, 150 + (i // 4) * 40
        b += f'<circle cx="{cx + 7}" cy="{cy}" r="7" fill="{l["color"]}"/>' + T(S7, l["name"], 15, cx + 22, cy + 5, INK) + T(S5, f"{l['share']}%", 14, cx + 22 + S7.width(l["name"], 15) + 8, cy + 5, MUTED)
    return svg(W, H, b, defs, "Language mix across public repositories")


if __name__ == "__main__":
    for name, fn in [("hero.svg", hero), ("skyline.svg", skyline), ("snake.svg", snake), ("stats.svg", stats), ("languages.svg", languages)]:
        save(name, fn())
    for f in (U9, U7, S5, S7, J5, J7):
        if f.missing:
            print("MISSING GLYPHS", f.missing)
