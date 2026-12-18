#!/usr/bin/env python3
"""Render an animated, repository-hosted SVG from GitHub's visible contribution calendar."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
from pathlib import Path
from urllib.request import Request, urlopen

QUERY = """
query ProfileActivity($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount weekday } }
      }
    }
  }
}
"""
PALETTE = ("#20323b", "#174b43", "#207d65", "#2ab68a", "#48e4ae")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "activity.svg"


def fetch(login: str, token: str) -> dict:
    payload = json.dumps({"query": QUERY, "variables": {"login": login}}).encode("utf-8")
    request = Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
            "User-Agent": "ElianProtocol-activity",
        },
        method="POST",
    )
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError("GitHub GraphQL did not return the contribution calendar. Check the Actions token permissions.")
    user = result.get("data", {}).get("user")
    if not user:
        raise RuntimeError("The specified GitHub account is unavailable.")
    return user["contributionsCollection"]["contributionCalendar"]


def render(calendar: dict) -> str:
    weeks = calendar["weeks"]
    if not weeks or len(weeks) > 54:
        raise ValueError("Unexpected number of weeks in GitHub contribution calendar")
    cells = {}
    for x, week in enumerate(weeks):
        for day in week["contributionDays"]:
            y = int(day["weekday"])
            count = int(day["contributionCount"])
            if not 0 <= y <= 6 or count < 0:
                raise ValueError("Invalid calendar cell")
            date = dt.date.fromisoformat(day["date"])
            cells[(x, y)] = (count, date)

    if not cells:
        raise ValueError("Calendar contains no dates")

    counts = [count for count, _ in cells.values()]
    maximum = max(counts, default=1)
    active = sum(c > 0 for c in counts)
    total = int(calendar["totalContributions"])
    last = max(date for _, date in cells.values())
    start = min(date for _, date in cells.values())

    # 53 weeks fit in the viewBox comfortably at a 16 px pitch.
    width, height = 1000, 245
    dx = dy = 16
    ox, oy = 90, 91
    side = 12
    duration = 34.0
    cycle = [(x, y) for x in range(len(weeks)) for y in (range(7) if x % 2 == 0 else range(6, -1, -1))]
    visit = {cell: i for i, cell in enumerate(cycle)}

    def pos(x, y):
        return ox + x * dx, oy + y * dy

    def level(count):
        if count <= 0:
            return 0
        # Square-root scaling keeps small contribution counts visible.
        return min(4, max(1, math.ceil(4 * math.sqrt(count / max(1, maximum)))))

    calendar_svg = []
    for (x, y), (count, date) in cells.items():
        px, py = pos(x, y)
        color = PALETTE[level(count)]
        animation = ""
        if count > 0:
            # Temporarily dim squares just after the snake's head passes them.
            t = max(0.001, min(0.98, visit[(x, y)] / max(1, len(cycle) - 1) * 0.96 + 0.005))
            animation = (
                f'<animate attributeName="fill" values="{color};{PALETTE[0]};{PALETTE[0]}" '
                f'keyTimes="0;{t:.5f};1" calcMode="discrete" dur="{duration}s" repeatCount="indefinite"/>'
            )
        calendar_svg.append(f'<rect x="{px-6}" y="{py-6}" width="{side}" height="{side}" rx="2.6" fill="{color}">'
                            f'<title>{date.isoformat()}: {count} contributions</title>{animation}</rect>')

    # Month labels: first actual date of each new month, with spacing to avoid collisions.
    labels = []
    seen = set()
    prev_x = -100
    for (x, y), (_, date) in sorted(cells.items(), key=lambda item: item[1][1]):
        k = (date.year, date.month)
        if k not in seen:
            seen.add(k)
            if x * dx - prev_x >= 41:
                labels.append(f'<text x="{ox+x*dx-6}" y="73">{date.strftime("%b")}</text>')
                prev_x = x * dx

    # Serpentine path is a genuine traversal of the visible contribution grid.
    points = [pos(x, y) for x, y in cycle]
    path = "M" + " L".join(f"{x} {y}" for x, y in points)
    snake = []
    for i, (radius, color) in enumerate(((4.5, "#a5ffce"), (4.1, "#6cf2b6"), (3.8, "#3bd6a3"), (3.3, "#35af8b"))):
        # A slight delay keeps body segments behind the lead circle.
        snake.append(f'<circle r="{radius}" fill="{color}" stroke="#0b1720" stroke-width=".5">'
                     f'<animateMotion path="{path}" dur="{duration}s" begin="{-((3-i)*.095):.3f}s" '
                     'repeatCount="indefinite" calcMode="paced"/></circle>')
    # Fixed SVG fallback remains a fully legible contribution calendar without animation support.
    legend = "".join(f'<rect x="{750+i*17}" y="217" width="12" height="12" rx="2.5" fill="{color}"/>' for i, color in enumerate(PALETTE))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">
<title id="title">GitHub contribution activity</title>
<desc id="description">{total} contributions; {active} active days; {start.isoformat()} through {last.isoformat()}. An animated snake traverses the actual contribution calendar.</desc>
<rect x="1" y="1" width="998" height="243" rx="14" fill="#0b1720" stroke="#27424b"/>
<g font-family="system-ui,Arial,sans-serif">
<text x="29" y="30" fill="#35e4ac" font-size="12" font-weight="700" letter-spacing="2">CONTRIBUTION ACTIVITY</text>
<text x="29" y="55" font-size="19" font-weight="700" fill="#eaf9f4">{total:,} contributions</text>
<text x="265" y="54" font-size="13" fill="#9bb3bc">{active} active days</text>
<text x="972" y="30" text-anchor="end" font-size="11" fill="#839ba5">{start.isoformat()} — {last.isoformat()}</text>
<text x="29" y="{oy+dy+4}" fill="#91a8b2" font-size="11">Mon</text>
<text x="29" y="{oy+3*dy+4}" fill="#91a8b2" font-size="11">Wed</text>
<text x="29" y="{oy+5*dy+4}" fill="#91a8b2" font-size="11">Fri</text>
<g fill="#91a8b2" font-size="11">{''.join(labels)}</g>
{''.join(calendar_svg)}
<g>{''.join(reversed(snake))}</g>
<line x1="29" y1="207" x2="971" y2="207" stroke="#26414a"/>
<text x="29" y="228" font-size="11" fill="#91a8b2">GitHub calendar · refreshed automatically · animation is decorative</text>
<text x="738" y="228" text-anchor="end" font-size="10" fill="#91a8b2">Less</text>{legend}<text x="846" y="228" font-size="10" fill="#91a8b2">More</text>
</g>
</svg>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--login", default="ElianProtocol")
    parser.add_argument("--fixture", type=Path, help="Local calendar JSON for offline testing")
    parser.add_argument("--output", type=Path, default=OUT)
    args = parser.parse_args()
    if args.fixture:
        calendar = json.loads(args.fixture.read_text(encoding="utf-8"))
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            parser.error("GITHUB_TOKEN must be supplied by GitHub Actions")
        calendar = fetch(args.login, token)
    svg = render(calendar)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(svg + "\n", encoding="utf-8")
    print("Updated contribution SVG successfully.")


if __name__ == "__main__":
    main()
