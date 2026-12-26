#!/usr/bin/env python3
import json
import os
import urllib.request
import xml.sax.saxutils as sax
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

USERNAME = "rajvarshith14"
OUT = Path("assets/activity.svg")
API = f"https://api.github.com/users/{USERNAME}/events/public?per_page=100"

def fetch_events():
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-activity-svg",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(API, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)

def render(events):
    now = datetime.now(timezone.utc)
    start = now.date() - timedelta(days=13)
    counts, kinds = Counter(), Counter()
    for event in events:
        try:
            when = datetime.fromisoformat(event["created_at"].replace("Z", "+00:00"))
        except (KeyError, ValueError):
            continue
        if when.date() >= start:
            counts[when.date()] += 1
            kinds[event.get("type", "Other")] += 1

    peak = max(counts.values(), default=1)
    bars = []
    for index in range(14):
        day = start + timedelta(days=index)
        value = counts.get(day, 0)
        height = max(3, round(54 * value / peak)) if value else 3
        x, y = 34 + index * 66, 116 - height
        opacity = (0.45 + 0.55 * value / peak) if value else 0.22
        bars.append(
            f'<rect x="{x}" y="{y}" width="34" height="{height}" rx="4" fill="#78917F" opacity="{opacity:.2f}"/>'
            f'<text x="{x+17}" y="139" text-anchor="middle" fill="#AAB8AC" font-family="Arial,sans-serif" font-size="10">{day.strftime("%d")}</text>'
        )
    total = sum(counts.values())
    summary = " · ".join(f"{name.replace('Event','')} {n}" for name, n in kinds.most_common(2))
    summary = summary or "No recent public events returned"
    updated = now.strftime("%d %b %Y · %H:%M UTC")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="190" viewBox="0 0 1000 190" role="img" aria-labelledby="title desc">
<title id="title">Recent public GitHub activity</title>
<desc id="desc">{total} public events observed in the recent 14-day window.</desc>
<rect width="1000" height="190" rx="14" fill="#101713"/><rect x="1" y="1" width="998" height="188" rx="13" fill="none" stroke="#345340"/>
<text x="34" y="34" fill="#D69B45" font-family="Arial,sans-serif" font-size="11" letter-spacing="2">PUBLIC WORK LOG / LAST 14 DAYS</text>
<text x="34" y="82" fill="#F0F1EB" font-family="Georgia,serif" font-size="38">{total}</text>
<text x="34" y="103" fill="#AAB8AC" font-family="Arial,sans-serif" font-size="11">events observed</text>
<text x="34" y="163" fill="#78917F" font-family="Arial,sans-serif" font-size="10">{sax.escape(summary[:58])}</text>
{''.join(bars)}
<text x="958" y="163" text-anchor="end" fill="#78917F" font-family="Arial,sans-serif" font-size="10">UPDATED {updated}</text></svg>'''

def main():
    try:
        svg = render(fetch_events())
    except Exception as error:
        print(f"Could not refresh activity panel: {error}")
        return
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUT}")

if __name__ == "__main__":
    main()
