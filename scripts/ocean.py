"""Draw the last year of GitHub contributions as an ocean: each week is a column of water,
a swell rolls across it from left to right, and a surfer rides the crest.

Usage: GITHUB_TOKEN=... python3 scripts/ocean.py <login> <out_dir>
Writes ocean-light.svg and ocean-dark.svg. Standard library only.
"""

import json
import os
import sys
import urllib.request
from datetime import date

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
"""

LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]

# Palette: #086288 deep, #4D8DBA steel, #97D7FF sky, #FFEFC4 cream
THEMES = {
    "light": {
        # (color, opacity) per level: calm water to big swell
        "cells": [("#97D7FF", .35), ("#FFEFC4", 1), ("#97D7FF", 1), ("#4D8DBA", 1), ("#086288", 1)],
        "sea_back": ("#97D7FF", .22),
        "sea_front": ("#97D7FF", .3),
        "text": "#086288",
        "muted": "#4D8DBA",
        "board": "#FFEFC4",
        "board_stripe": "#086288",
        "rider": "#086288",
        "foam": "#4D8DBA",
    },
    "dark": {
        "cells": [("#4D8DBA", .3), ("#086288", 1), ("#4D8DBA", 1), ("#97D7FF", 1), ("#FFEFC4", 1)],
        "sea_back": ("#086288", .3),
        "sea_front": ("#086288", .45),
        "text": "#97D7FF",
        "muted": "#4D8DBA",
        "board": "#FFEFC4",
        "board_stripe": "#4D8DBA",
        "rider": "#FFEFC4",
        "foam": "#97D7FF",
    },
}

CELL, GAP = 11, 3
STEP = CELL + GAP
LEFT, TOP = 40, 104
PERIOD = 7.0  # seconds for one swell to cross and the sea to settle
LAG = 0.085  # seconds between neighbouring weeks reaching the crest
PEAK_AT = 0.06  # fraction of the period when a column is highest
LIFT = 9  # pixels the crest lifts a column


def fetch(login: str, token: str) -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        raise SystemExit(f"GitHub API error: {data['errors']}")
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def wave_path(width: int, y: float, amp: float, length: float) -> str:
    """A repeating sine-like wave, two screens wide so it can slide left forever."""
    parts = [f"M0 {y}"]
    x = 0.0
    up = True
    while x < width * 2 + length:
        cx = x + length / 2
        parts.append(f"Q{cx:.1f} {y - amp if up else y + amp:.1f} {x + length:.1f} {y}")
        x += length
        up = not up
    parts.append(f"V{y + 200} H0 Z")
    return " ".join(parts)


def render(cal: dict, theme: dict) -> str:
    weeks = cal["weeks"]
    cols = len(weeks)
    width = LEFT * 2 + cols * STEP
    grid_h = 7 * STEP
    height = TOP + grid_h + 58
    cross = (cols - 1) * LAG
    t = theme

    out = []
    out.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="{cal["totalContributions"]} contributions in the last year, drawn as an ocean swell">'
    )
    out.append("<style>")
    out.append(
        f"""
.col {{ animation: swell {PERIOD}s ease-in-out infinite; }}
@keyframes swell {{
  0% {{ transform: translateY(0); }}
  {PEAK_AT * 100:.1f}% {{ transform: translateY(-{LIFT}px); }}
  {PEAK_AT * 200:.1f}% {{ transform: translateY(0); }}
  100% {{ transform: translateY(0); }}
}}
.cap {{ opacity: 0; animation: cap {PERIOD}s ease-in-out infinite; }}
@keyframes cap {{
  0% {{ opacity: 0; }}
  {PEAK_AT * 100:.1f}% {{ opacity: .95; }}
  {PEAK_AT * 260:.1f}% {{ opacity: 0; }}
  100% {{ opacity: 0; }}
}}
.drift {{ animation: drift 9s linear infinite; }}
.drift.slow {{ animation-duration: 15s; }}
@keyframes drift {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-160px); }} }}
.surfer {{ animation: ride {PERIOD}s linear infinite; }}
@keyframes ride {{
  0% {{ transform: translate({LEFT - 3 * STEP}px, 0); opacity: 0; }}
  3% {{ opacity: 1; }}
  {(PEAK_AT * PERIOD + cross + 0.25) / PERIOD * 100:.1f}% {{ transform: translate({LEFT + cols * STEP + 4}px, 0); opacity: 1; }}
  {(PEAK_AT * PERIOD + cross + 0.55) / PERIOD * 100:.1f}% {{ opacity: 0; }}
  100% {{ transform: translate({LEFT + cols * STEP + 4}px, 0); opacity: 0; }}
}}
.bob {{ animation: bob 1.1s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: 50% 100%; }}
@keyframes bob {{ from {{ transform: rotate(-7deg); }} to {{ transform: rotate(3deg) translateY(-1px); }} }}
text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
@media (prefers-reduced-motion: reduce) {{ .col, .cap, .drift, .surfer, .bob {{ animation: none; }} .surfer {{ opacity: 0; }} }}
"""
    )
    out.append("</style>")

    # Title and total
    out.append(
        f'<text x="{LEFT}" y="30" font-size="15" font-weight="600" fill="{t["text"]}">'
        f'{cal["totalContributions"]:,} contributions in the last year</text>'
    )
    out.append(
        f'<text x="{LEFT}" y="50" font-size="12" fill="{t["muted"]}">'
        f"Each column is a week. The swell rolls through once every {PERIOD:g} seconds.</text>"
    )

    # Open sea behind the grid
    sea_top = TOP - 12
    out.append(f'<clipPath id="sea"><rect x="0" y="0" width="{width}" height="{height}" rx="14"/></clipPath>')
    out.append('<g clip-path="url(#sea)">')
    out.append(f'<path class="drift slow" fill="{t["sea_back"][0]}" fill-opacity="{t["sea_back"][1]}" d="{wave_path(width, sea_top, 5, 80)}"/>')
    out.append(f'<path class="drift" fill="{t["sea_front"][0]}" fill-opacity="{t["sea_front"][1]}" d="{wave_path(width, sea_top + 8, 4, 80)}"/>')
    out.append("</g>")

    # Month labels
    last_month = None
    for c, week in enumerate(weeks):
        first = week["contributionDays"][0]["date"]
        m = date.fromisoformat(first).strftime("%b")
        if m != last_month and c < cols - 2:
            if last_month is not None:
                out.append(
                    f'<text x="{LEFT + c * STEP}" y="{TOP + grid_h + 12}" font-size="10" fill="{t["muted"]}">{m}</text>'
                )
            last_month = m

    # The water: one animated column per week
    for c, week in enumerate(weeks):
        delay = c * LAG
        out.append(f'<g class="col" style="animation-delay:{delay:.3f}s">')
        out.append(
            f'<rect class="cap" style="animation-delay:{delay:.3f}s" x="{LEFT + c * STEP - 1}" y="{TOP - 5}" '
            f'width="{CELL + 2}" height="3" rx="1.5" fill="{t["foam"]}"/>'
        )
        for day in week["contributionDays"]:
            r = date.fromisoformat(day["date"]).isoweekday() % 7  # Sunday = 0
            level = LEVELS.index(day["contributionLevel"]) if day["contributionLevel"] in LEVELS else 0
            x, y = LEFT + c * STEP, TOP + r * STEP
            n = day["contributionCount"]
            label = f'{n} contribution{"s" if n != 1 else ""} on {day["date"]}'
            out.append(
                f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{t["cells"][level][0]}" fill-opacity="{t["cells"][level][1]}">'
                f"<title>{label}</title></rect>"
            )
        out.append("</g>")

    # Surfer riding the crest
    sy = TOP - LIFT - 21
    out.append(f'<g class="surfer"><g transform="translate(-9 {sy})"><g class="bob">')
    out.append(f'<ellipse cx="9" cy="19" rx="10" ry="2.6" fill="{t["board"]}"/>')
    out.append(f'<line x1="1" y1="19" x2="17" y2="19" stroke="{t["board_stripe"]}" stroke-width=".9"/>')
    out.append(
        f'<path d="M5 18 L8 12 L11 18 M8 12 L9 6 M9 8 L4 9 M9 8 L14 6.5" fill="none" stroke="{t["rider"]}" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    out.append(f'<circle cx="9.4" cy="3.6" r="2.3" fill="{t["rider"]}"/>')
    out.append(f'<path d="M-2 20 q-6 -3 -12 0" fill="none" stroke="{t["foam"]}" stroke-width="1.4" stroke-linecap="round" opacity=".9"/>')
    out.append("</g></g></g>")

    # Legend
    ly = TOP + grid_h + 30
    out.append(f'<text x="{LEFT}" y="{ly + 9}" font-size="11" fill="{t["muted"]}">Calm</text>')
    for i, (color, alpha) in enumerate(t["cells"]):
        out.append(
            f'<rect x="{LEFT + 34 + i * 15}" y="{ly}" width="{CELL}" height="{CELL}" rx="3" fill="{color}" fill-opacity="{alpha}"/>'
        )
    out.append(f'<text x="{LEFT + 34 + 5 * 15 + 4}" y="{ly + 9}" font-size="11" fill="{t["muted"]}">Big swell</text>')
    out.append(
        f'<text x="{width - LEFT}" y="{ly + 9}" font-size="11" text-anchor="end" fill="{t["muted"]}">'
        f"Updated {date.today().isoformat()}</text>"
    )
    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    login, out_dir = sys.argv[1], sys.argv[2]
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is not set")
    cal = fetch(login, token)
    os.makedirs(out_dir, exist_ok=True)
    for name, theme in THEMES.items():
        with open(os.path.join(out_dir, f"ocean-{name}.svg"), "w", encoding="utf-8") as f:
            f.write(render(cal, theme))
    print(f"Wrote ocean-light.svg and ocean-dark.svg ({cal['totalContributions']} contributions)")


if __name__ == "__main__":
    main()
