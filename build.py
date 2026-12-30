"""Draws the SignalDesk graphic in the README, light and dark. Standard library only: python3 build.py"""
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {"dark": dict(bg="#0d1117", panel="#151b23", tint="#12261e", line="#30363d", ink="#f0f6fc", mute="#9ea7b3", accent="#3fb950", soft="#2f5d8a"),
          "light": dict(bg="#ffffff", panel="#f6f8fa", tint="#dafbe1", line="#d1d9e0", ink="#1f2328", mute="#59636e", accent="#1a7f37", soft="#94bbdf")}
# Mira's daily OpenRouter tokens in billions, Oct 8 to Nov 7, 2026, from SignalDesk's data
OLD = [11.12, 10.61, 9.59, 10.26, 11.07, 10.54, 10.15, 9.68, 9.93, 9.29, 9.17, 9.75, 12.54, 8.5, 2.18, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
NEW = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 6.5, 15.47, 16.23, 14.47, 12.99, 15.15, 15.39, 15.61, 15.22, 15.28, 13.22, 19.72, 22.03, 21.52, 22.34, 20.37, 16.93, 16.49]
TOTAL = [17.8, 14.77, 12.28, 12.86, 13.95, 13.44, 12.75, 12.31, 12.62, 11.79, 11.67, 12.35, 15.43, 17.99, 20.88, 19.16, 17.13, 15.64, 18.04, 18.22, 18.28, 17.96, 17.96, 15.69, 23.01, 25.86, 25.06, 26.08, 25.12, 21.41, 20.61]


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>'


def card(x, y, w, h, fill, line, width=1.5):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="12" fill="{fill}" stroke="{line}" stroke-width="{width}"/>'


def wrap(h, title, body, c):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {h}" role="img" font-family="{FONT}"><title>{title}</title>'
            f'{card(1, 1, 1198, h - 2, c["bg"], c["line"])}{"".join(body)}</svg>\n')


def signaldesk(c):
    o = [text(48, 66, "Which companies should an AI vendor call this week, and why?", 32, c["ink"], 700),
         text(48, 102, "SignalDesk researches 877 companies from public data and answers that. One real example:", 21, c["mute"]),
         card(48, 132, 1104, 356, c["panel"], c["line"]),
         text(76, 178, "Mira", 32, c["ink"], 700), text(76, 208, "AI assistant inside Telegram", 20, c["mute"])]
    for i, (head, why) in enumerate((("It just switched AI models", "Its main model was replaced in 3 days"),
                                     ("It is growing", "Daily usage up about 70% in a month"),
                                     ("It runs at scale", "528B tokens in a month"))):
        y = 262 + i * 76
        o += [f'<circle cx="88" cy="{y - 7}" r="13" fill="{c["accent"]}"/>', text(88, y, str(i + 1), 17, c["bg"], 700, "middle"),
              text(116, y, head, 23, c["ink"], 700), text(116, y + 28, why, 19, c["mute"])]
    x0, w, base, k = 580, 540, 440, 7.6
    xs = [x0 + w * i / (len(TOTAL) - 1) for i in range(len(TOTAL))]

    def area(low, high, fill):
        pts = [f"{x:.1f},{base - v * k:.1f}" for x, v in zip(xs, high)] + [f"{x:.1f},{base - v * k:.1f}" for x, v in reversed(list(zip(xs, low)))]
        return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'
    both = [a + b for a, b in zip(OLD, NEW)]
    o += [text(x0, 178, "Mira's daily tokens on OpenRouter, billions", 21, c["ink"], 600),
          area([0] * len(xs), NEW, c["accent"]), area(NEW, both, c["soft"]), area(both, TOTAL, c["line"]),
          text(xs[6], 408, "Old model", 20, c["ink"], 700, "middle"), text(xs[22], 390, "New model", 20, c["bg"], 700, "middle"),
          text(xs[27], base - max(TOTAL) * k - 10, "Other models", 17, c["mute"], 400, "middle"),
          text(x0, 468, "Oct 8", 18, c["mute"]), text(x0 + w, 468, "Nov 7", 18, c["mute"], 400, "end")]
    for v in (10, 20):
        o += [f'<line x1="{x0}" x2="{x0 + w}" y1="{base - v * k:.1f}" y2="{base - v * k:.1f}" stroke="{c["mute"]}" stroke-opacity=".35"/>',
              text(x0 - 10, base - v * k + 6, v, 17, c["mute"], 400, "end")]
    o += [text(48, 530, "AI agents do the research. Code checks each claim against its source and drops what it can't confirm.", 21, c["ink"])]
    return wrap(562, "SignalDesk: which companies should an AI vendor call this week, and why? Example: Mira replaced its main AI model in 3 days, usage is up about 70% in a month, and it used 528B tokens in a month on OpenRouter.", o, c)


for name, colors in THEMES.items():
    with open(f"assets/signaldesk-{name}.svg", "w") as f:
        f.write(signaldesk(colors))
