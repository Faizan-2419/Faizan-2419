from lib import *

# ═════════════════════════ SECTION HEADERS ═════════════════════════
def header(name, title, sub, c1, c2):
    W, H = 1000, 104
    defs = lg("ac", [(0, c1, None), (1, c2, None)], 0, 0, 1, 0) + SHINE + lg("fl", [(0, c2, .9), (1, c2, 0)], 0, 0, 1, 0)
    b = card(8, 10, 984, 80, 24, "ac")
    b += cube(58, 46, 22, c1, c2)
    b += T(U7, title, 27, 100, 53, INK, ls=.3)
    b += T(S5, sub, 16, 101, 76, MUTED)
    tw = U7.width(title, 27, .3)
    x0 = 100 + tw + 26
    b += f'<rect x="{x0:.0f}" y="48" width="{960 - x0:.0f}" height="3" rx="1.5" fill="url(#fl)"/>'
    save(name, svg(W, H, b, defs, title))


def divider():
    defs = lg("dv", [(0, ROSE, 0), (.3, ROSE, 1), (.5, GOLD, 1), (.7, TEAL, 1), (1, TEAL, 0)], 0, 0, 1, 0) + rg("dg", GOLD, .9)
    b = '<rect x="20" y="9" width="960" height="3" rx="1.5" fill="url(#dv)"/>'
    b += '<g><circle r="9" fill="url(#dg)"/><circle r="3.2" fill="#fff"/><animateMotion dur="7s" repeatCount="indefinite" path="M30,10.5 L970,10.5"/></g>'
    save("divider.svg", svg(1000, 22, b, defs, "divider"))


# ═════════════════════════ TERMINAL ═════════════════════════
def terminal():
    W = 1000
    rows = [("whoami", "faizanur-rahman"), ("role", "B.Tech CSE undergraduate  ·  AI/ML builder"),
            ("studying", "Vivekananda Global University, Jaipur  ·  2028"), ("cgpa", "8.21 / 10"),
            ("focus", "GenAI agents  ·  NLP  ·  vision  ·  analytics"), ("exploring", "RAG  ·  LangChain  ·  OpenAI API"),
            ("builds", "train, wrap in an API, design the UI, deploy live"), ("open_to", "internships  ·  entry-level roles  ·  collaboration")]
    H = 110 + len(rows) * 38 + 50
    defs = SHINE + lg("tb", [(0, ROSE, None), (.5, GOLD, None), (1, TEAL, None)], 0, 0, 1, 0) + rg("tg", VIOLET, .5) + rg("tr", ROSE, .35)
    defs += f'<clipPath id="tc"><rect width="{W}" height="{H}" rx="28"/></clipPath>'
    b = f'<rect width="{W}" height="{H}" rx="28" fill="#100c33"/><g clip-path="url(#tc)"><circle cx="880" cy="60" r="220" fill="url(#tg)"/><circle cx="110" cy="{H - 30}" r="200" fill="url(#tr)"/></g>'
    b += f'<rect x="38" y="30" width="930" height="{H - 50}" rx="20" fill="#05030f" opacity=".6"/>'
    b += f'<rect x="28" y="22" width="930" height="{H - 50}" rx="20" fill="{NIGHT}"/><rect x="28" y="22" width="930" height="{H - 50}" rx="20" fill="url(#shine)"/>'
    b += f'<rect x="28" y="22" width="930" height="{H - 50}" rx="20" fill="none" stroke="url(#tb)" stroke-width="1.8"/>'
    b += f'<path d="M28 42a20 20 0 0 1 20-20h890a20 20 0 0 1 20 20v26H28z" fill="#1a1546"/>'
    for i, c in enumerate([ROSE, GOLD, TEAL]):
        b += f'<circle cx="{58 + i * 26}" cy="45" r="7" fill="{c}"/>'
    b += T(J5, "faizanur@jaipur  ~  profile", 15, 493, 50, MUTED, anchor="middle")
    y = 118
    for k, v in rows:
        b += T(J7, "$", 17, 60, y, TEAL)
        b += T(J7, k, 17, 84, y, GOLD)
        b += T(J5, "→".replace("→", ">"), 17, 84 + 14 * 10.2, y, MUTED)
        b += T(J5, v, 17, 84 + 16 * 10.2, y, INK)
        y += 38
    b += T(J7, "$", 17, 60, y, TEAL) + f'<rect x="84" y="{y - 16}" width="10" height="20" fill="{ROSE}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>'
    save("terminal.svg", svg(W, H, b, defs, "Profile summary"))


# ═════════════════════════ PILLARS ═════════════════════════
def pillars():
    items = [("AI and ML", "Fine-tuning transformers and classical models (SVM, Random Forest, gradient boosting), packaged with Joblib.", ROSE, VIOLET),
             ("Generative and agentic AI", "LLM apps with Agno agents and the Groq API, structured prompts, and AI voice coaching.", GOLD, ROSE),
             ("Vision and audio", "Face recognition, pose estimation, real-time video over WebRTC, and voice identification.", TEAL, VIOLET),
             ("Data and backend", "Power BI and DAX dashboards, pandas analysis, FastAPI and Streamlit apps on Supabase and SQLite.", LILAC, TEAL)]
    W, tw = 1000, 232
    defs, b, H = SHINE, "", 0
    blocks = []
    for t, d, c1, c2 in items:
        tl = wrap(U7, t, 15, tw - 44)
        dl = wrap(S5, d, 15, tw - 44)
        blocks.append((tl, dl))
    H = 130 + max(len(a) * 22 + len(b_) * 21 for a, b_ in blocks) + 20
    for i, ((t, d, c1, c2), (tl, dl)) in enumerate(zip(items, blocks)):
        x = 10 + i * 247
        defs += lg(f"p{i}", [(0, c1, None), (1, c2, None)], 0, 0, 1, 1) + rg(f"pg{i}", c1, .45)
        b += card(x, 12, tw, H - 24, 24, f"p{i}")
        b += f'<circle cx="{x + 58}" cy="68" r="62" fill="url(#pg{i})"/>' + cube(x + 58, 62, 32, c1, c2, (7, 4 + i * .6))
        y = 128 + 14
        for l in tl:
            b += T(U7, l, 15, x + 22, y, INK)
            y += 22
        y += 6
        for l in dl:
            b += T(S5, l, 15, x + 22, y, MUTED)
            y += 21
    save("pillars.svg", svg(W, H, b, defs, "What I build"))


# ═════════════════════════ SKILLS ═════════════════════════
SK = [
    ("Languages", ["Python"], ["C", "C++", "SQL"], GOLD, ROSE),
    ("Machine learning", ["scikit-learn", "Linear SVM", "Random Forest", "Gradient Boosting", "Regression"], ["Unsupervised", "Reinforcement"], TEAL, LILAC),
    ("Generative and agentic AI", ["LLMs", "Agno", "Groq API", "Prompt design"], ["OpenAI API", "RAG", "LangChain"], ROSE, LILAC),
    ("Deep learning and NLP", ["PyTorch", "Transformers", "Hugging Face", "Fine-tuning"], ["ANN", "CNN", "RNN", "LSTM", "GAN"], GOLD, TEAL),
    ("Vision and audio", ["OpenCV", "MediaPipe", "dlib", "Face recognition", "Pose estimation", "Librosa", "Resemblyzer", "gTTS"], [], ROSE, GOLD),
    ("Backend and databases", ["FastAPI", "Uvicorn", "REST APIs", "Streamlit", "WebRTC", "Jinja2", "Supabase", "SQLite"], [], TEAL, GOLD),
    ("Data and analytics", ["pandas", "NumPy", "Power BI", "DAX", "Power Query", "Data validation"], ["Matplotlib", "Seaborn", "EDA", "Web scraping"], LILAC, ROSE),
    ("Deployment and tools", ["Render", "Streamlit Cloud", "HF Hub", "Git", "GitHub", "Colab", "Jupyter", "Joblib"], ["Git Bash"], GOLD, ROSE),
    ("CS fundamentals", [], ["DSA", "DAA", "OS", "CN", "DBMS", "OOP"], LILAC, TEAL),
]


def skills():
    W, cw, gap, fs, ch = 1000, 316, 16, 14, 28
    layouts = []
    for title, ap, le, c1, c2 in SK:
        inner = cw - 36
        x = y = 0
        pos = []
        for kind, lst in (("a", ap), ("l", le)):
            for t in lst:
                w = S7.width(t, fs) + 22
                if x + w > inner and x > 0:
                    x, y = 0, y + ch + 9
                pos.append((kind, t, x, y, w))
                x += w + 8
        layouts.append((y + ch, pos))
    defs, b = SHINE, ""
    b += f'<rect width="{W}" height="2000" rx="26" fill="{NIGHT}"/>'
    # legend
    b += f'<rect x="14" y="16" width="26" height="14" rx="7" fill="{GOLD}"/>' + T(S5, "Used in a project", 15, 48, 28, INK)
    b += f'<rect x="196" y="16" width="26" height="14" rx="7" fill="none" stroke="{MUTED}" stroke-dasharray="4 3" stroke-width="1.4"/>' + T(S5, "Learned, not yet used in a project", 15, 230, 28, MUTED)
    y0 = 52
    for r in range(3):
        row = SK[r * 3:r * 3 + 3]
        hh = 56 + max(layouts[r * 3 + i][0] for i in range(3)) + 20
        for i, (title, ap, le, c1, c2) in enumerate(row):
            x = 10 + i * (cw + gap)
            n = r * 3 + i
            defs += lg(f"k{n}", [(0, c1, None), (1, c2, None)], 0, 0, 1, 0)
            b += card(x, y0, cw, hh, 22, f"k{n}")
            b += f'<rect x="{x + 18}" y="{y0 + 22}" width="6" height="22" rx="3" fill="url(#k{n})"/>'
            b += T(U7, title, 14.5, x + 34, y0 + 39, INK)
            for kind, t, px, py, w in layouts[n][1]:
                cx, cy = x + 18 + px, y0 + 58 + py
                if kind == "a":
                    rr, _ = chip(S7, t, fs, cx, cy, ch, 11, f"url(#k{n})", None, NIGHT)
                else:
                    rr, _ = chip(S7, t, fs, cx, cy, ch, 11, "none", MUTED, "#d6d0f7", "4 3", 1.4)
                b += rr
        y0 += hh + 16
    b = b.replace('height="2000"', f'height="{y0}"', 1)
    save("skills.svg", svg(W, y0, b, defs, "Skills: used in projects and learned"))


# ═════════════════════════ PROJECT CARDS ═════════════════════════
PROJ = [
    ("project-snapclass.svg", "SnapClass", "Computer vision  and  voice ID", "128-D", ["dlib face embeddings,", "teacher approves every match"],
     "Attendance by face or voice, with a teacher approving every prediction before it is saved.",
     ["Python", "dlib", "Linear SVM", "Resemblyzer", "Librosa", "Streamlit", "Supabase"], [("Live demo", TEAL), ("Human in the loop", LILAC)], ROSE, VIOLET),
    ("project-sumora.svg", "Sumora AI", "NLP  and  FastAPI backend", "60.5M", ["parameters in the fine-tuned", "T5-small summarizer"],
     "A fine-tuned T5-small turns long chat dialogues into short summaries, served by a FastAPI backend.",
     ["PyTorch", "Transformers", "T5-small", "FastAPI", "Render", "HF Hub"], [("Live demo", TEAL), ("Model on Hugging Face", GOLD)], GOLD, ROSE),
    ("project-youtube.svg", "AI YouTube Video Analyzer", "Agentic AI", "5", ["structured sections from", "every video transcript"],
     "An Agno agent reads a YouTube transcript and returns a title, summary, key points, concepts and takeaways.",
     ["Agno", "Groq API", "gpt-oss-120b", "Streamlit", "YouTubeTools"], [("Live demo", TEAL), ("Works only from the transcript", LILAC)], TEAL, VIOLET),
    ("project-ipl.svg", "IPL Performance Intelligence", "Data analytics  and  ML", "0.644", ["R² on 237 test matches,", "MAE 15.83 runs"],
     "A five-page Power BI report with cricket-aware DAX, plus a model that predicts the final innings score.",
     ["Power BI", "DAX", "Power Query", "pandas", "scikit-learn", "Gradient Boosting"], [("Report file in repo", GOLD), ("Shared on LinkedIn", LILAC)], GOLD, TEAL),
    ("project-changi.svg", "Changi Atmosphere", "Machine learning", "6", ["weather features predict", "next-day rainfall in mm"],
     "A Random Forest model and Streamlit app that estimate tomorrow’s rainfall from today’s weather readings.",
     ["Random Forest", "scikit-learn", "pandas", "Joblib", "Streamlit"], [("Live demo", TEAL), ("Input validation", LILAC)], TEAL, LILAC),
    ("project-gym.svg", "AI Real-Time Gym Coach", "Computer vision  and  generative AI", "5", ["exercises tracked live:", "reps counted, form flagged"],
     "Real-time pose tracking counts reps and flags form, with AI voice coaching and a workout planner.",
     ["MediaPipe", "OpenCV", "WebRTC", "Groq API", "gTTS", "SQLite", "Streamlit"], [("Demo coming soon", GOLD), ("Working prototype", LILAC)], ROSE, GOLD),
]


def project_cards():
    for fn, title, cat, num, lab, tag, tech, status, c1, c2 in PROJ:
        W, H = 1000, 312
        defs = SHINE + lg("ac", [(0, c1, None), (1, c2, None)], 0, 0, 1, 1) + rg("gl", c1, .5) + lg("pn", [(0, c1, .22), (1, c2, .06)], 0, 0, 1, 1)
        b = card(8, 10, 984, 290, 28, "ac")
        b += f'<rect x="26" y="28" width="300" height="254" rx="20" fill="url(#pn)"/>'
        defs += '<clipPath id="pc"><rect x="26" y="28" width="300" height="254" rx="20"/></clipPath>'
        b += f'<g clip-path="url(#pc)"><circle cx="300" cy="60" r="120" fill="url(#gl)"/></g>' + cube(280, 70, 30, c1, c2, (6, 5))
        size = 74
        while U9.width(num, size) > 262:
            size -= 2
        d, bb = extrude(U9, num, size, 54, 168, 10, [(0, mix(c1, "#fff", .55), None), (.55, c1, None), (1, c2, None)], "#12081f", shade(c2, .5), "m", step=.85)
        defs += d
        b += bb
        b += T(S7, lab[0], 16, 54, 218, INK) + T(S5, lab[1], 16, 54, 241, MUTED)
        x = 360
        r, w = chip(S7, cat, 14, x, 34, 28, 14, "none", c1, INK, None, 1.4)
        b += r
        ts = 27
        while U7.width(title, ts) > 590:
            ts -= 1
        b += T(U7, title, ts, x, 98, INK)
        y = 130
        for l in wrap(S5, tag, 17, 590):
            b += T(S5, l, 17, x, y, "#d9d3f7")
            y += 24
        # tech chips
        cx, cy = x, 188
        for t in tech:
            wd = S7.width(t, 14) + 24
            if cx + wd > 970:
                cx, cy = x, cy + 36
            r, w = chip(S7, t, 14, cx, cy, 28, 12, f"url(#ac)", None, NIGHT)
            b += r
            cx += w + 8
        # status
        cx = x
        for t, c in status:
            r, w = chip(S7, t, 14, cx, 250, 30, 30, "#1d1650", c, INK, None, 1.4)
            b += r
            b += f'<circle cx="{cx + 16}" cy="265" r="4.5" fill="{c}"/>'
            cx += w + 10
        save(fn, svg(W, H, b, defs, f"{title} project card"))


# ═════════════════════════ ROLE GUIDE ═════════════════════════
def roles():
    rows = [("AI / ML Engineer", ["Sumora AI", "IPL Performance Intelligence", "SnapClass"], ROSE, VIOLET),
            ("Generative / Agentic AI Developer", ["AI YouTube Video Analyzer", "Sumora AI", "AI Real-Time Gym Coach"], GOLD, ROSE),
            ("Data Analyst / Power BI Developer", ["IPL Performance Intelligence", "Changi Atmosphere"], TEAL, LILAC),
            ("Python Backend (FastAPI) Developer", ["Sumora AI", "SnapClass", "AI Real-Time Gym Coach"], LILAC, TEAL),
            ("Computer Vision Engineer", ["AI Real-Time Gym Coach", "SnapClass"], ROSE, GOLD)]
    W, rh = 1000, 76
    H = 24 + len(rows) * (rh + 12)
    defs, b = SHINE, ""
    for i, (role, prj, c1, c2) in enumerate(rows):
        y = 12 + i * (rh + 12)
        defs += lg(f"r{i}", [(0, c1, None), (1, c2, None)], 0, 0, 1, 0)
        b += card(10, y, 980, rh, 20, f"r{i}")
        b += f'<rect x="10" y="{y}" width="8" height="{rh}" rx="4" fill="url(#r{i})"/>'
        ls = wrap(U7, role, 13, 232)
        ty = y + rh / 2 - (len(ls) - 1) * 10 + 5
        for l in ls:
            b += T(U7, l, 13, 38, ty, INK)
            ty += 20
        cx = 300
        for j, p in enumerate(prj):
            r, w = chip(S7, p, 14, cx, y + rh / 2 - 15, 30, 13, f"url(#r{i})", None, NIGHT)
            b += r
            cx += w
            if j < len(prj) - 1:
                b += f'<path d="M{cx + 8} {y + rh / 2 - 6} l8 6 l-8 6" fill="none" stroke="{MUTED}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
                cx += 26
    save("role-guide.svg", svg(W, H, b, defs, "Which projects to read first for each role"))


# ═════════════════════════ EDUCATION ═════════════════════════
def education():
    W, H = 1000, 380
    defs = SHINE
    b = f'<rect width="{W}" height="{H}" rx="26" fill="{NIGHT}"/>'
    rows = [("B.Tech in Computer Science and Engineering", "Vivekananda Global University, Jaipur", "Expected 2028", "8.21", "CGPA / 10", ROSE, GOLD),
            ("Intermediate (BSEB)", "Gulab Memorial College, Bettiah", "Completed 2023", "72.23%", "score", TEAL, LILAC)]
    for i, (t, s, yr, n, nl, c1, c2) in enumerate(rows):
        y = 12 + i * 126
        defs += lg(f"e{i}", [(0, c1, None), (1, c2, None)], 0, 0, 1, 0)
        b += card(10, y, 980, 110, 24, f"e{i}")
        b += cube(60, y + 52, 24, c1, c2)
        for k, l in enumerate(wrap(U7, t, 18, 560)):
            b += T(U7, l, 18, 106, y + 44 + k * 26, INK)
        off = 26 * (len(wrap(U7, t, 18, 560)) - 1)
        b += T(S7, s, 17, 106, y + 70 + off, "#d9d3f7") + T(S5, yr, 15, 106, y + 92 + off, MUTED)
        d, bb = extrude(U9, n, 38, 960, y + 62, 7, [(0, mix(c1, "#fff", .5), None), (.6, c1, None), (1, c2, None)], "#12081f", shade(c2, .5), f"ed{i}", "end", .8)
        defs += d
        b += bb + T(S5, nl, 15, 960, y + 90, MUTED, anchor="end")
    b += T(U7, "Coursework", 15, 30, 296, INK)
    cx, cy = 30, 312
    for t in ["Data Structures and Algorithms", "Design and Analysis of Algorithms", "Operating Systems", "Computer Networks", "DBMS", "OOP", "AI and Machine Learning"]:
        w = S7.width(t, 14) + 24
        if cx + w > 970:
            cx, cy = 30, cy + 34
        r, w = chip(S7, t, 14, cx, cy, 28, 12, "#1d1650", LINE, INK, None, 1.4)
        b += r
        cx += w + 8
    save("education.svg", svg(W, H, b, defs, "Education"))


# ═════════════════════════ ROADMAP ═════════════════════════
def roadmap():
    done = ["Fine-tuned and deployed a transformer summarizer (Sumora AI)", "Built an LLM agent with Agno and Groq", "Shipped a Power BI report with an ML prediction page", "Published a fine-tuned model to Hugging Face Hub"]
    nxt = ["ROUGE evaluation for Sumora AI on held-out SAMSum dialogues", "MAE, RMSE and R² for Changi Atmosphere", "Test SnapClass on a larger labeled set and publish measured results", "Publish the Gym Coach live demo and measure its frame rate", "Build a RAG project with LangChain"]
    W = 1000
    cw = 482
    def col_h(items):
        return sum(len(wrap(S5, t, 16, cw - 90)) * 21 + 18 for t in items)
    H = 110 + max(col_h(done), col_h(nxt)) + 10
    defs, b = SHINE, ""
    for ci, (ttl, items, c1, c2, done_) in enumerate([("Shipped", done, TEAL, LILAC, True), ("Up next", nxt, GOLD, ROSE, False)]):
        x = 10 + ci * (cw + 16)
        defs += lg(f"m{ci}", [(0, c1, None), (1, c2, None)], 0, 0, 1, 0)
        b += card(x, 12, cw, H - 24, 24, f"m{ci}")
        b += T(U7, ttl, 22, x + 28, 56, INK) + f'<rect x="{x + 28}" y="68" width="60" height="4" rx="2" fill="url(#m{ci})"/>'
        y = 108
        for t in items:
            ls = wrap(S5, t, 16, cw - 90)
            if done_:
                b += f'<circle cx="{x + 42}" cy="{y - 5}" r="11" fill="url(#m{ci})"/><path d="M{x + 36} {y - 5} l4 5 l8 -10" fill="none" stroke="{NIGHT}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            else:
                b += f'<circle cx="{x + 42}" cy="{y - 5}" r="10" fill="none" stroke="url(#m{ci})" stroke-width="2.2" stroke-dasharray="3 3"/>'
            for l in ls:
                b += T(S5, l, 16, x + 66, y, "#e5e0fb")
                y += 21
            y += 18
    save("roadmap.svg", svg(W, H, b, defs, "Roadmap"))


# ═════════════════════════ FOOTER ═════════════════════════
def footer():
    W, H = 1000, 330
    defs = (lg("fb", [(0, "#1b1150", None), (1, NIGHT, None)], 0, 0, 0, 1) + rg("fr", ROSE, .45) + rg("ft", TEAL, .35) + rg("fg", GOLD, .3)
            + lg("w1", [(0, ROSE, .55), (.5, VIOLET, .55), (1, TEAL, .55)], 0, 0, 1, 0) + lg("w2", [(0, GOLD, .45), (1, ROSE, .45)], 0, 0, 1, 0))
    b = f'<rect width="{W}" height="{H}" rx="30" fill="url(#fb)"/>'
    b += f'<circle cx="150" cy="60" r="300" fill="url(#fr)"/><circle cx="880" cy="300" r="300" fill="url(#ft)"/><circle cx="560" cy="40" r="200" fill="url(#fg)"/>'
    b += ('<path d="M0 250 C 160 200 300 300 500 250 S 850 200 1000 255 V330 H0Z" fill="url(#w1)"><animate attributeName="d" dur="9s" repeatCount="indefinite" '
          'values="M0 250 C 160 200 300 300 500 250 S 850 200 1000 255 V330 H0Z;M0 262 C 180 300 320 200 500 258 S 830 300 1000 245 V330 H0Z;M0 250 C 160 200 300 300 500 250 S 850 200 1000 255 V330 H0Z"/></path>')
    b += ('<path d="M0 285 C 200 250 330 320 520 285 S 860 250 1000 290 V330 H0Z" fill="url(#w2)"><animate attributeName="d" dur="7s" repeatCount="indefinite" '
          'values="M0 285 C 200 250 330 320 520 285 S 860 250 1000 290 V330 H0Z;M0 292 C 200 320 330 250 520 292 S 860 320 1000 282 V330 H0Z;M0 285 C 200 250 330 320 520 285 S 860 250 1000 290 V330 H0Z"/></path>')
    d1, b1 = extrude(U9, "Let’s build", 54, 500, 100, 11, [(0, "#ffe29a", None), (.55, GOLD, None), (1, ROSE, None)], "#2a0b3a", "#c23a78", "f1", "middle")
    d2, b2 = extrude(U9, "something useful", 54, 500, 176, 11, [(0, "#bff7ec", None), (.55, TEAL, None), (1, LILAC, None)], "#0c1a3a", "#3a4fb0", "f2", "middle")
    defs += d1 + d2
    b += b1 + b2
    b += T(S5, "Open to internships, entry-level roles and collaboration in AI/ML,", 18, 500, 222, INK, anchor="middle")
    b += T(S5, "generative AI, data analytics and Python backend work.", 18, 500, 246, INK, anchor="middle")
    save("footer.svg", svg(W, H, b, defs, "Let’s build something useful"))


for n, t, s, c1, c2 in [("h-about.svg", "About me", "The short version, in a terminal", ROSE, GOLD),
                        ("h-build.svg", "What I build", "Four areas, one habit: ship it live", GOLD, TEAL),
                        ("h-stack.svg", "Tech stack", "Filled chips are used in projects, dashed chips are still being learned", TEAL, VIOLET),
                        ("h-projects.svg", "Featured projects", "Six projects, each built end to end", ROSE, VIOLET),
                        ("h-roles.svg", "Role guide", "Where to start, depending on what you are hiring for", LILAC, ROSE),
                        ("h-edu.svg", "Education", "Where I study and what I study", GOLD, ROSE),
                        ("h-activity.svg", "GitHub activity", "Live stats, refreshed automatically", TEAL, LILAC),
                        ("h-intel.svg", "GitHub intelligence", "Real data from my public profile, refreshed automatically", GOLD, ROSE),
                        ("h-lab.svg", "Interactive 3D lab", "Drag, rotate and explore. Runs in your browser", TEAL, LILAC),
                        ("h-roadmap.svg", "Roadmap", "What is shipped and what comes next", ROSE, GOLD)]:
    header(n, t, s, c1, c2)
divider(); terminal(); pillars(); skills(); project_cards(); roles(); education(); roadmap(); footer()
for f in (U9, U7, S5, S7, J5, J7):
    if f.missing:
        print("MISSING GLYPHS", f.missing)
