"""Draws the README graphics. Standard library only: python3 build.py

The header plots a real result. SignalDesk's chat agent passed 26 of 27 evals, so with a
flat prior the pass rate has a Beta(27, 2) posterior.
"""
from math import exp, lgamma, log

PASSED, FAILED = 26, 1
A, B = PASSED + 1, FAILED + 1
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "dark": dict(bg="#0a0a0a", panel="#111111", line="#333333", ink="#e8e8e8", mute="#a0a0a0",
                 accent="#00ff88", fill="#00ff88", op=".14", gate="#0d2419"),
    "light": dict(bg="#ffffff", panel="#f6f8f7", line="#c9d1cd", ink="#16201b", mute="#55605a",
                  accent="#007a45", fill="#00a85f", op=".16", gate="#e3f6ec"),
}


def pdf(x):
    if not 0 < x < 1:
        return 0.0
    return exp(lgamma(A + B) - lgamma(A) - lgamma(B) + (A - 1) * log(x) + (B - 1) * log(1 - x))


def interval(mass=0.95, n=200_000):
    """Equal-tailed credible interval by numeric integration."""
    lo = hi = None
    total = 0.0
    for i in range(n):
        x = (i + 0.5) / n
        total += pdf(x) / n
        if lo is None and total >= (1 - mass) / 2:
            lo = x
        if hi is None and total >= 1 - (1 - mass) / 2:
            hi = x
    return lo, hi


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{s}</text>')


def wrap(w, h, title, body, c):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" font-family="{FONT}">'
            f'<title>{title}</title><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{c["bg"]}" '
            f'stroke="{c["line"]}"/>{body}</svg>\n')


def hero(c):
    lo, hi = interval()
    x0, x1, base, top = 640, 1130, 330, 120
    lowest = 0.6
    peak = max(pdf(i / 1000) for i in range(1000))
    X = lambda p: x0 + (p - lowest) / (1 - lowest) * (x1 - x0)
    Y = lambda d: base - d / peak * (base - top)
    grid = [lowest + (1 - lowest) * i / 240 for i in range(241)]
    curve = " ".join(f"{'M' if i == 0 else 'L'}{X(p):.1f},{Y(pdf(p)):.1f}" for i, p in enumerate(grid))
    band = [p for p in grid if lo <= p <= hi]
    area = (f"M{X(lo):.1f},{base} L{X(lo):.1f},{Y(pdf(lo)):.1f} " + " ".join(f"L{X(p):.1f},{Y(pdf(p)):.1f}" for p in band)
            + f" L{X(hi):.1f},{Y(pdf(hi)):.1f} L{X(hi):.1f},{base}Z")
    o = [text(56, 128, "Alec Gilarde", 54, c["ink"], 700),
         text(58, 182, "Applied AI and data science", 24, c["ink"]),
         text(58, 238, "I build agents, retrieval", 21, c["mute"]),
         text(58, 268, "and the evals that check them.", 21, c["mute"]),
         text(58, 334, "heuralabs.ai", 21, c["accent"], 600)]
    o.append(text(x0, 62, f"{PASSED} of {PASSED+FAILED} evals passed.", 22, c["ink"], 600))
    o.append(text(x0, 91, "How good is the agent, really?", 20, c["mute"]))
    o.append(f'<path d="{area}" fill="{c["fill"]}" fill-opacity="{c["op"]}"/>')
    o.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="{c["line"]}" stroke-width="1.5"/>')
    o.append(f'<path d="{curve}" fill="none" stroke="{c["accent"]}" stroke-width="3" stroke-linejoin="round"/>')
    for p in (0.6, 0.7, 0.8, 0.9, 1.0):
        o.append(text(round(X(p)), base + 27, f"{p:.0%}", 18, c["mute"], 400, "middle"))
    o.append(text(x0, 172, "95% sure it's", 20, c["mute"]))
    o.append(text(x0, 200, f"{lo:.0%} to {hi:.0%}", 22, c["ink"], 600))
    o.append(f'<path d="M{x0+150},192 L{X(0.9)-6:.0f},250" stroke="{c["mute"]}" stroke-width="1.5" fill="none"/>')
    o.append(text((x0 + x1) // 2, base + 58, "true pass rate, flat prior", 17, c["mute"], 400, "middle"))
    return wrap(1200, 412, f"Alec Gilarde. 26 of 27 evals passed: 95% credible interval {lo:.0%} to {hi:.0%}.", "".join(o), c)


def arch(c):
    o = [f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
         f'orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="{c["mute"]}"/></marker></defs>']

    def box(x, y, w, h, lines, gate=False):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c["gate"] if gate else c["panel"]}" '
                 f'stroke="{c["accent"] if gate else c["line"]}" stroke-width="{2.5 if gate else 1.5}"/>')
        start = y + h / 2 - (len(lines) - 1) * 13 + 6
        for i, s in enumerate(lines):
            o.append(text(x + w / 2, round(start + i * 26), s, 20 if i == 0 else 17, c["ink"] if i == 0 else c["mute"],
                          600 if i == 0 else 400, "middle"))

    def arrow(d, dash=False):
        o.append(f'<path d="{d}" fill="none" stroke="{c["mute"]}" stroke-width="2" marker-end="url(#a)"'
                 f'{" stroke-dasharray=\"6 6\"" if dash else ""}/>')

    o.append(text(40, 50, "SignalDesk: agents propose, code decides", 24, c["ink"], 700))
    y, h = 150, 110
    box(40, y, 200, h, ["Collect", "GitHub, jobs,", "OpenRouter, web"])
    box(290, y, 200, h, ["Research", "agents make", "claims"])
    box(540, y, 230, h, ["Check", "is the exact quote", "on the page?"], True)
    box(820, y, 150, h, ["Score", "fit and", "timing"])
    box(1020, y, 140, h, ["Route", "to the", "right team"])
    m = y + h // 2
    arrow(f"M240,{m} H286"); arrow(f"M490,{m} H536"); arrow(f"M770,{m} H816"); arrow(f"M970,{m} H1016")
    arrow(f"M140,{y} V104 H895 V{y-4}")
    o.append(text(517, 94, "numbers come from scrapers, never from a model", 17, c["mute"], 400, "middle"))
    box(430, 330, 200, 64, ["No quote", "dropped"])
    box(690, 330, 280, 64, ["Changes the outcome", "a person approves it"])
    arrow(f"M600,{y+h} V326", True)
    arrow(f"M720,{y+h} V326", True)
    arrow(f"M895,330 V{y+h+4}", True)
    return wrap(1200, 430, "SignalDesk architecture: sources feed research agents, code checks every quote, "
                "a person approves facts that change the outcome, then leads are scored and routed.", "".join(o), c)


for name, colors in THEMES.items():
    for kind, draw in (("hero", hero), ("signaldesk", arch)):
        with open(f"assets/{kind}-{name}.svg", "w") as f:
            f.write(draw(colors))
print("95% interval: {:.4f} to {:.4f}".format(*interval()))
