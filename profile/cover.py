"""The cover. The sea and the sky lines are a year of GitHub contributions, one ridge per weekday.
Python's standard library only.   python cover.py <login> <folder>"""
import datetime as D
import json
import math
import pathlib
import re
import sys
import urllib.request
from types import SimpleNamespace

DAY = SimpleNamespace(page="#FBF4E6", sky1="#FF4B2B", sky2="#FF8A3D", sky3="#FFC23D", name="#FF3414", sea1="#1230D8", sea2="#1230D8",
                      d0="#1230D8", d1="#0E27BC", d2="#091B8C", d3="#050F58", line="#5570FF", paper="#FBF4E6", text="#FBF4E6",
                      soft="#BAC6FF", hot="#FFC93D", cut="#1230D8", rule="#7F92F2")
NIGHT = SimpleNamespace(page="#060914", sky1="#27336B", sky2="#3A4A96", sky3="#5468C8", name="#FFB22E", sea1="#FFB84D", sea2="#5F7DFF",
                        d0="#060914", d1="#070B1B", d2="#060A18", d3="#04060F", line="#2C3E92", paper="#B9C8FF", text="#E4EAFF",
                        soft="#8C9EEC", hot="#FFB22E", cut="#0B1236", rule="#2F3F8C")

STEP = 10


def blur(v, s):
    r = int(3 * s + 1)
    k = [math.exp(-i * i / 2 / s / s) for i in range(-r, r + 1)]
    out = []
    for i in range(len(v)):
        near = [(v[i + j - r], w) for j, w in enumerate(k) if 0 <= i + j - r < len(v)]
        out.append(sum(a * w for a, w in near) / sum(w for _, w in near))
    return out


def ridges(days, xs, width):
    """seven smooth curves from 0 to 1, Sunday first"""
    lead = (D.date.fromisoformat(days[0][0]).weekday() + 1) % 7
    n = (len(days) + lead + 6) // 7
    grid = [[0] * n for _ in range(7)]
    for i, (_, c) in enumerate(days):
        grid[(i + lead) % 7][(i + lead) // 7] = c
    top = max(map(max, grid)) or 1
    out = []
    for row in grid:
        v, line = blur([(c / top) ** .5 for c in row], .8), []
        for x in xs:
            t = min(max(x / width * (n - 1), 0), n - 1.0001)
            i, f = int(t), t - int(t)
            a, b, c, d = (v[min(max(i + k, 0), n - 1)] for k in (-1, 0, 1, 2))
            line.append(max(0, b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a)))))
        out.append(line)
    top = max(map(max, out)) or 1
    return [[u / top for u in line] for line in out]


def num(v):
    t = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t.replace("0.", ".", 1) if t.startswith(("0.", "-0.")) else t


def path(xs, ys):
    """a smooth line through the points, written as short relative curves"""
    p = list(zip(xs, ys))
    cx, cy, out, first = p[0][0], round(p[0][1], 1), f"M{p[0][0]:g} {p[0][1]:.1f}q", True
    for a, b in zip(p[1:], p[2:] + p[-1:]):
        v = [a[0] - cx, a[1] - cy, (a[0] + b[0]) / 2 - cx, (a[1] + b[1]) / 2 - cy]
        for t in map(num, v):
            out += ("" if first or t[0] == "-" else " ") + t
            first = False
        cx, cy = cx + v[2], round(cy + round(v[3], 1), 1)
    return out


WIDE = dict(W=880, H=600, hz=356, boat=(14, 146, .4), amp=(30, 58), pitch=(3, 3.8), name="name")
PHONE = dict(W=440, H=600, hz=386, boat=(-99.5, 232, .3), amp=(20, 40), pitch=(3, 3), name="name_phone")


def cover(days, art, night, phone):
    t, s = NIGHT if night else DAY, PHONE if phone else WIDE
    W, H, hz, (bx, by, bs) = s["W"], s["H"], s["hz"], s["boat"]
    xs = list(range(-20, W + 21, STEP))
    U = ridges(days, xs, W)
    total = [sum(u[i] for u in U) / 7 for i in range(len(xs))]

    sky, y = [], 2.6
    while y < hz + 36:
        a = 34 * math.exp(min(0, y - hz) / 64)
        sky.append(path(xs, [y - a * u + .5 * math.sin(k * .27 + len(sky) * .5) for k, u in enumerate(total)]))
        y += 5.2
    lines = "".join(f'<use href="#l{i}" style="animation-delay:{-i * .11:.2f}s"/>' for i in range(len(sky)))

    base = [hz + 8 + (H - hz - 66) * (r / 6) ** 1.5 for r in range(7)]

    def ridge(r):
        amp, p = s["amp"][0] + s["amp"][1] * r / 6, s["pitch"][0] + s["pitch"][1] * r / 6
        end = base[r + 1] + 10 if r < 6 else H + 14
        count, L = (end - base[r] + amp * .8) / p, []
        while base[r] + len(L) * p < end + (r == 6) * 40:
            k = len(L)
            f = max(0, 1 - k / count) ** 1.2
            L.append(path(xs, [base[r] + k * p - amp * f * u + .8 * math.sin(j * .41 + k * 1.3 + r) * (.4 + r / 9) for j, u in enumerate(U[r])]))
        body = f'<path d="{L[0]}V{H + 90}H-20Z" fill="{t.page}"/>'
        draw = lambda d, w: f'<path d="{d}" stroke-width="{w:.2f}"/>'
        if r < 6:
            ink = draw("".join(L), p * .6)
        else:  # the nearest wave closes up into the water below
            grow = [min(1, max(0, (base[r] + k * p - base[r] - 4) / (H - 42 - base[r]))) for k in range(len(L))]
            ink = "".join(draw(d, p * (.6 - .52 * g if night else .6 + .5 * g)) for d, g in zip(L, grow) if g < 1 or not night)
        return (f'<g class="w" style="animation-delay:{-r * 1.15:.2f}s;animation-duration:{6 + r * .35:.2f}s">{body}'
                f'<g fill="none" stroke="url(#sea)">{ink}</g></g>')

    part = lambda k, fill, x="": f'<path d="{art["boat"][k]}" fill="{fill}"{x}/>'
    if not night:
        paint = (part("solid", "#FFF") + part("bottom", "#FF3414") + part("trim", "#1230D8") + f'<g transform="scale(.25)">{part("shade", "#0B0B12")}</g>'
           + part("ink", "#0B0B12", ' fill-rule="evenodd"') + part("bow", "#1230D8", ' stroke="#FFF" stroke-width="12" paint-order="stroke" stroke-linejoin="round"'))
    else:
        paint = (part("ink", "#B9C8FF", ' fill-rule="evenodd" opacity=".85"') + part("solid", "#070B1A") + part("bottom", "#7A1D14")
             + f'<g transform="scale(.25)">{part("light", "url(#lamp)")}</g>' + part("glass", "#FFD27A") + part("bow", "#FFE7B8"))
    glow = f'<ellipse cx="{bx + 1230 * bs:.0f}" cy="{by + 350 * bs:.0f}" rx="{375 * bs:.0f}" ry="{230 * bs:.0f}" fill="url(#halo)"/>'
    place = f'<g transform="translate({bx} {by}) scale({bs})">'
    boat = f'<g class="b">{glow if night else ""}{place}{paint}</g></g>'

    count, first, last = sum(c for _, c in days), D.date.fromisoformat(days[0][0]), D.date.fromisoformat(days[-1][0])
    span = f"{first:%b %Y} to {last:%b %Y}"
    m, b = (16, H - 15) if phone else (22, H - 17)
    def say(x, y, size, text, right=False):
        k, pen, out = size / 1000, 0, ""
        for ch in text:
            wide, d = art["glyphs"][ch]
            out += f'<path transform="translate({pen})" d="{d}"/>' if d else ""
            pen += wide
        return f'<g transform="translate({x - (pen * k if right else 0):.1f} {y}) scale({k} {-k})">{out}</g>'

    words = (f'<g fill="{t.text}"><path transform="translate({m} {b})" d="{art["label"]}"/>'
             + say(W - m, b, 14, f"{count:,} contributions" + ("" if phone else f", {span}"), True) + "</g>")
    css = ("@keyframes swell{0%,100%{transform:translate(-6px,3px)}50%{transform:translate(6px,-4px)}}"
           "@keyframes ride{0%,100%{transform:translateY(5px) rotate(-1deg)}50%{transform:translateY(-3px) rotate(1deg)}}"
           "@keyframes breathe{0%,100%{transform:translateY(-1.3px)}50%{transform:translateY(1.3px)}}"
           ".s use{animation:breathe 5s ease-in-out infinite}.w{animation:swell 7s ease-in-out infinite}"
           f".b{{animation:ride 7s ease-in-out infinite;transform-origin:{bx + 1065 * bs:.0f}px {by + 690 * bs:.0f}px}}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    stop = lambda o, c, a=1: f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>'
    defs = ("".join(f'<path id="l{i}" d="{d}"/>' for i, d in enumerate(sky)) + f'<clipPath id="n"><path d="{art[s["name"]]}"/></clipPath>'
            f'<clipPath id="c"><path d="M0 {H + 9}V10Q0 0 10 0H{W - 10}Q{W} 0 {W} 10V{H + 9}Z"/></clipPath>'
            f'<linearGradient id="sky" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{hz}">{stop(0, t.sky1)}{stop(.55, t.sky2)}{stop(1, t.sky3)}</linearGradient>'
            f'<radialGradient id="sea" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="matrix({1000 * bs} 0 0 {700 * bs} {bx + 1140 * bs:.0f} {by + 700 * bs:.0f})">{stop(0, t.sea1)}{stop(1, t.sea2)}</radialGradient>'
            f'<radialGradient id="lamp" gradientUnits="userSpaceOnUse" cx="4900" cy="1500" r="4000">{stop(0, "#FFE3A8")}{stop(.45, "#FFC46B")}{stop(1, "#7F97FF")}</radialGradient>'
            f'<radialGradient id="halo">{stop(0, "#FFB22E", .42)}{stop(1, "#FFB22E", 0)}</radialGradient>')
    back = "".join(ridge(r) for r in range(3))
    front = "".join(ridge(r) for r in range(3, 7))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="none" style="overflow:visible" role="img"><title>A shrimp boat on a sea drawn from {count:,} GitHub contributions, {span}.</title>'
            f'<style>{css}</style><defs>{defs}</defs><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{t.page}"/>'
            f'<g class="s" fill="none" stroke="url(#sky)" stroke-width="1.3">{lines}</g>'
            f'<g clip-path="url(#n)"><g class="s" fill="none" stroke="{t.name}" stroke-width="3.9">{lines}</g></g>'
            f'{back}{boat}{front}<rect y="{H - 40}" width="{W}" height="42" fill="{t.d0}"/><path d="M0 {H}H{W}" stroke="{t.rule}" stroke-width="1.5"/>{words}</g></svg>')


def calendar(login):
    """the public contribution calendar, the same one the profile page shows"""
    q = urllib.request.Request(f"https://github.com/users/{login}/contributions", headers={"User-Agent": "profile-cover"})
    page = urllib.request.urlopen(q, timeout=30).read().decode()
    date = {i: d for d, i in re.findall(r'data-date="([\d-]+)" id="([\w-]+)"', page)}
    count = {i: 0 if n == "No" else int(n.replace(",", "")) for i, n in re.findall(r'<tool-tip[^>]* for="([\w-]+)"[^>]*>\s*(No|[\d,]+) contribution', page)}
    days = sorted([d, count[i]] for i, d in date.items())
    total = int(re.search(r"([\d,]+)\s+contributions?\s+in the last year", page)[1].replace(",", ""))
    if len(days) < 360 or sum(n for _, n in days) != total:
        sys.exit(f"The calendar page has changed: {len(days)} days add up to {sum(n for _, n in days)}, the page says {total}.")
    return days


if __name__ == "__main__":
    login, out = sys.argv[1], pathlib.Path(sys.argv[2])
    art = json.loads((pathlib.Path(__file__).parent / "art.json").read_text())
    days = calendar(login)
    out.mkdir(exist_ok=True)
    for name, night, phone in (("day", 0, 0), ("night", 1, 0), ("day-phone", 0, 1), ("night-phone", 1, 1)):
        (out / f"cover-{name}.svg").write_text(cover(days, art, night, phone), encoding="utf-8", newline="\n")
    print(f"{sum(n for _, n in days):,} contributions, {days[0][0]} to {days[-1][0]}")
