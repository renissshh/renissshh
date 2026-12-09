import datetime
import json
import math
import os
import sys
import urllib.request

from theme import BG, DIM, EDGE, LEVELS, MARBLE, MONO, MUTED, SERIF, SILVER, STONE, shade

WEEKS = 26
A, B = 13, 6.5
LEVEL_INDEX = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        body = json.load(resp)
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def streaks(days):
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, run)
    current = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"] > 0:
            current += 1
        elif i == 0:
            continue
        else:
            break
    return current, longest


def steel_defs():
    out = []
    for i, top in enumerate(LEVELS):
        out.append(
            f'<linearGradient id="t{i}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{shade(top, 1.28)}"/><stop offset="1" stop-color="{shade(top, 0.92)}"/></linearGradient>'
            f'<linearGradient id="l{i}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{shade(top, 0.86)}"/><stop offset="1" stop-color="{shade(top, 0.5)}"/></linearGradient>'
            f'<linearGradient id="r{i}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{shade(top, 0.64)}"/><stop offset="1" stop-color="{shade(top, 0.34)}"/></linearGradient>'
        )
    return "".join(out)


def cube(sx, sy, h, level, edge=True, shine=None):
    a, b = A - 1.1, B - 0.55
    t = sy - h
    pts = lambda ps: " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)
    right = [(sx, t + b), (sx + a, t), (sx + a, sy), (sx, sy + b)]
    out = (
        f'<polygon points="{pts([(sx - a, t), (sx, t + b), (sx, sy + b), (sx - a, sy)])}" fill="url(#l{level})"/>'
        f'<polygon points="{pts(right)}" fill="url(#r{level})"/>'
        f'<polygon points="{pts([(sx, t - b), (sx + a, t), (sx, t + b), (sx - a, t)])}" fill="url(#t{level})"/>'
    )
    if edge:
        out += (
            f'<polyline points="{pts([(sx - a, t), (sx, t + b), (sx + a, t)])}" fill="none" '
            f'stroke="{shade(LEVELS[level], 1.45)}" stroke-width="0.7" stroke-opacity="0.8"/>'
        )
    if shine is not None:
        out += (
            f'<polygon points="{pts(right)}" fill="#fff" opacity="0">'
            f'<animate attributeName="opacity" values="0;0.38;0;0" keyTimes="0;0.12;0.3;1" dur="5s" '
            f'begin="{shine:.2f}s" repeatCount="indefinite"/></polygon>'
        )
    return out


def render(cal):
    weeks = cal["weeks"]
    all_days = [d for w in weeks for d in w["contributionDays"]]
    recent = weeks[-WEEKS:]
    recent_days = [d for w in recent for d in w["contributionDays"]]
    peak = max([d["contributionCount"] for d in recent_days] + [1])
    best = max(all_days, key=lambda d: d["contributionCount"])
    current, longest = streaks(all_days)
    recent_total = sum(d["contributionCount"] for d in recent_days)

    W, H = 760, 300
    ox = 300 + 7 * A
    blocks = []
    cells = []
    for wi, w in enumerate(recent):
        for d in w["contributionDays"]:
            di = datetime.date.fromisoformat(d["date"]).isoweekday() % 7
            cells.append((wi, di, d))
    cells.sort(key=lambda c: (c[0] + c[1], c[0]))
    tallest = max(cells, key=lambda c: c[2]["contributionCount"])
    for wi, di, d in cells:
        count = d["contributionCount"]
        level = LEVEL_INDEX.get(d["contributionLevel"], 0)
        h = 2 if count == 0 else 5 + 58 * math.sqrt(count / peak)
        sx = ox + (wi - di) * A
        sy = 72 + (wi + di) * B
        delay = 0.25 + wi * 0.045 + di * 0.012
        rise = 18 if count == 0 else 34
        blocks.append(
            f'<g opacity="0" transform="translate(0 {rise})">'
            f'<animate attributeName="opacity" from="0" to="1" begin="{delay:.2f}s" dur="0.45s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 {rise}" to="0 0" '
            f'begin="{delay:.2f}s" dur="0.7s" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.8 0.3 1" fill="freeze"/>'
            f"{cube(sx, sy, h, level, edge=count > 0, shine=delay + 1.2 if (wi, di, d) == tallest and count else None)}</g>"
        )

    def stat(y, value, label, d):
        return (
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{d}s" dur="0.6s" fill="freeze"/>'
            f'<text x="34" y="{y}" font-family="{SERIF}" font-size="30" fill="{MARBLE}">{value}</text>'
            f'<text x="34" y="{y + 18}" font-family="{MONO}" font-size="10.5" letter-spacing="2" fill="{MUTED}">{label}</text></g>'
        )

    best_date = datetime.date.fromisoformat(best["date"]).strftime("%d %b").upper()
    side = (
        f'<text x="34" y="44" font-family="{MONO}" font-size="11" letter-spacing="4" fill="{STONE}">CONTRIBUTIONS</text>'
        f'<rect x="34" y="54" width="0" height="1" fill="{DIM}">'
        f'<animate attributeName="width" from="0" to="150" begin="0.1s" dur="0.9s" fill="freeze"/></rect>'
        + stat(98, cal["totalContributions"], "LAST 12 MONTHS", 0.2)
        + stat(152, recent_total, f"LAST {WEEKS} WEEKS", 0.35)
        + stat(206, f"{current}<tspan font-size='16' fill='{MUTED}'> / {longest}</tspan>", "STREAK NOW / BEST", 0.5)
        + stat(260, best["contributionCount"], f"BEST DAY · {best_date}", 0.65)
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="3D contribution graph: {cal["totalContributions"]} contributions in the last year">'
        f"<defs>{SILVER}{steel_defs()}</defs>"
        f'<rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="10" fill="{BG}" stroke="url(#silver)" stroke-width="1.5"/>'
        f'<line x1="250" y1="30" x2="250" y2="{H - 30}" stroke="{EDGE}"/>'
        f"{side}{''.join(blocks)}"
        f'<text x="{W - 24}" y="{H - 18}" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="2" '
        f'fill="{DIM}">EACH BLOCK = ONE DAY</text></svg>'
    )
    return svg


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--sample":
        cal = json.load(open(sys.argv[2]))
        out = sys.argv[3]
    else:
        cal = fetch(os.environ["USERNAME"], os.environ["GITHUB_TOKEN"])
        out = sys.argv[1]
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w") as f:
        f.write(render(cal))


if __name__ == "__main__":
    main()
