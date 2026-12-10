"""Draw last year's GitHub contributions as an audio waveform, one bar per week."""

import json
import math
import os
import urllib.request
from pathlib import Path

QUERY = """query($login: String!) {
  user(login: $login) { contributionsCollection { contributionCalendar {
    weeks { contributionDays { contributionCount } } } } }
}"""

# GitHub's own contribution greens, so the strip reads as the same data as the calendar.
COLORS = {"light": "#2da44e", "dark": "#3fb950"}
PITCH, BAR, HEIGHT, HALF_MAX, HALF_MIN = 16, 6, 96, 44, 2


def weekly_totals(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}"},
    )
    with urllib.request.urlopen(req) as resp:
        weeks = json.load(resp)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]


def render(totals, color):
    top = max(totals) or 1
    mid = HEIGHT / 2
    bars = []
    for i, n in enumerate(totals):
        # sqrt keeps one busy week from flattening the rest, and empty weeks stay a thin line, like silence.
        half = max(HALF_MIN, HALF_MAX * math.sqrt(n / top))
        x = i * PITCH + (PITCH - BAR) / 2
        bars.append(
            f'<rect x="{x:g}" y="{mid - half:.1f}" width="{BAR}" height="{2 * half:.1f}" rx="3" '
            f'style="animation-delay:{i * 25}ms"/>'
        )
    width = len(totals) * PITCH
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{HEIGHT}" '
        f'viewBox="0 0 {width} {HEIGHT}" role="img">'
        "<style>rect{fill:%s;transform-box:fill-box;transform-origin:center;"
        "animation:grow .6s ease-out both}"
        "@keyframes grow{from{transform:scaleY(.05)}}"
        "@media (prefers-reduced-motion:reduce){rect{animation:none}}</style>"
        "%s</svg>\n"
    ) % (color, "".join(bars))


if __name__ == "__main__":
    assert render([0, 4, 1], "#000").count("<rect") == 3 and 'height="88.0"' in render([0, 4], "#000")
    totals = weekly_totals(os.environ["USERNAME"], os.environ["GITHUB_TOKEN"])
    out = Path("waveform")
    out.mkdir(exist_ok=True)
    for mode, color in COLORS.items():
        (out / f"{mode}.svg").write_text(render(totals, color), encoding="utf-8")
    print(f"{len(totals)} weeks, {sum(totals)} contributions")
