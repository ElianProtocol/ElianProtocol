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
PALETTE = ("#1c303c", "#185750", "#138570", "#21c89b", "#5ff8bc")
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

    dx = dy = 17
    ox, oy = 69, 103
    side = 13
    # Visit active columns from left to right. Cross empty stretches in gentle steps.
    y = 3
    cycle = [(-1, y)]
    for x in range(len(weeks)):
        targets = [row for row in range(7) if cells.get((x, row), (0,))[0]]
        cycle.append((x, y))
        if not targets and x % 5 == 2:
            targets = [1 if (x // 5) % 2 == 0 else 5]
        if targets and abs(y - targets[-1]) < abs(y - targets[0]):
            targets.reverse()
        for row in targets:
            while y != row:
                y += 1 if y < row else -1
                cycle.append((x, y))
    cycle.append((len(weeks), y))
    # One shared clock. Include the tail exit and a pause showing the restored grid.
    steps = len(cycle) + 22
    duration = f"{steps * 0.145:.3f}s"
    def clock(i):
        return f"{i / steps:.9f}"
    hits = {}
    for i, point in enumerate(cycle):
        if cells.get(point, (0,))[0]:
            hits.setdefault(point, i)
    assert len(hits) == active
    restore = clock(len(cycle) + 8)
    shared = f'dur="{duration}" repeatCount="indefinite"'
    flashes = []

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
            i = hits[x, y]
            # Change only after arrival, including on vertical turns.
            t = clock(i + 0.04)
            animation = (
                f'<animate attributeName="fill" values="{color};{PALETTE[0]};{color};{color}" '
                f'keyTimes="0;{t};{restore};1" calcMode="discrete" {shared}/>'
            )
            flashes.append(
                f'<circle cx="{px}" cy="{py}" r="0" fill="none" stroke="#76ffda" stroke-width="1.6" opacity="0">'
                f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t};{clock(i+.22)};{clock(i+2.6)};1" {shared}/>'
                f'<animate attributeName="r" values="7;7;18;18" keyTimes="0;{t};{clock(i+2.6)};1" {shared}/></circle>'
            )
        calendar_svg.append(f'<rect class="day" style="--day:{color}" x="{px-6.5}" y="{py-6.5}" width="{side}" height="{side}" rx="2.6" fill="{color}">'
                            f'<title>{date.isoformat()}: {count} contributions</title>{animation}</rect>')

    # Month labels: first actual date of each new month, with spacing to avoid collisions.
    labels = []
    seen = set()
    prev_x = -100
    for (x, y), (_, date) in sorted(cells.items(), key=lambda item: item[1][1]):
        k = (date.year, date.month)
        if k not in seen:
            seen.add(k)
            if date == start and date.day > 10 and (last - start).days > 31:
                continue
            if x * dx - prev_x >= 41:
                labels.append(f'<text x="{ox+x*dx-6}" y="82">{date.strftime("%b")}</text>')
                prev_x = x * dx

    snake = []
    colors = ['#fff8d5', '#ffe28c', '#ffc973', '#ffa668', '#f28260', '#cd635c', '#9c5261']
    for lag, color in enumerate(colors):
        # Shift the coordinates, never the animation clock. Keep all segments off-grid at reset.
        points = [(-1, 3)] * lag + cycle
        points += [points[-1]] * (steps + 1 - len(points))
        values = ';'.join(f'{a} {b}' for a, b in (pos(*q) for q in points))
        size = 14 - lag
        face = ('<circle cx="3" cy="-2.7" r="1.5" fill="#19242b"/>'
                '<circle cx="3" cy="2.7" r="1.5" fill="#19242b"/>') if not lag else ''
        snake.append(
            f'<g transform="translate(-60 -60)"><rect x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" '
            f'rx="{size*.39:.2f}" fill="{color}" stroke="#0a1823" stroke-width="1"/>{face}'
            f'<animateTransform attributeName="transform" type="translate" values="{values}" calcMode="linear" {shared}/></g>'
        )
    legend = ''.join(f'<rect x="{839+i*18}" y="237" width="13" height="13" rx="3" fill="{color}"/>' for i,color in enumerate(PALETTE))
    days = ''.join(f'<text x="23" y="{oy+dy*j+4}">{label}</text>' for j,label in [(1,'Mon'),(3,'Wed'),(5,'Fri')])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="268" viewBox="0 0 1000 268" role="img" aria-labelledby="title description">
<title id="title">ElianProtocol · Contribution trail</title>
<desc id="description">{total} contributions on {active} active days. {start} through {last}.</desc>
<defs>
<linearGradient id="panel" x2="1" y2=".6"><stop stop-color="#103134"/><stop offset=".58" stop-color="#0b1823"/><stop offset="1" stop-color="#101c2a"/></linearGradient>
<clipPath id="grid"><rect x="{ox-8}" y="{oy-9}" width="{len(weeks)*dx-1}" height="120"/></clipPath>
<style>@media (prefers-reduced-motion: reduce) {{.motion {{display:none}} .day {{fill:var(--day)!important}}}}</style>
</defs>
<rect x="1" y="1" width="998" height="266" rx="17" fill="url(#panel)" stroke="#284553"/>
<g font-family="DejaVu Sans,Arial,sans-serif">
<path d="M25 35h8l5-12 8 24 6-12h9" fill="none" stroke="#55edbe" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
<text x="74" y="41" fill="#eafff8" font-size="19" font-weight="700">Contribution trail</text>
<text x="975" y="40" text-anchor="end" font-size="15" fill="#b3cbd3"><tspan fill="#64f4c4" font-weight="700">{total:,}</tspan> contributions  ·  <tspan fill="#f3fbff" font-weight="700">{active}</tspan> active days</text>
<path d="M24 59H976" stroke="#28414b"/>
<g fill="#a2bcc7" font-size="12">{days}{''.join(labels)}</g>
{''.join(calendar_svg)}
<g class="motion">{''.join(flashes)}<g clip-path="url(#grid)">{''.join(reversed(snake))}</g></g>
<g fill="#9ab4c3" font-size="12">
<text x="24" y="248">{start:%d %b %Y}  —  {last:%d %b %Y}</text>
<text x="829" y="248" text-anchor="end">Less</text>{legend}<text x="935" y="248">More</text>
</g></g></svg>'''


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
