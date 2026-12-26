#!/usr/bin/env python3
import json, os, urllib.request, xml.sax.saxutils as sax
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

USERNAME = "rajvarshith14"
OUTPUT = Path("assets/activity.svg")
ENDPOINT = f"https://api.github.com/users/{USERNAME}/events/public?per_page=100"

def get_events():
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "rajvarshith-profile-activity", "X-GitHub-Api-Version": "2022-11-28"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(ENDPOINT, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as response:
        return json.load(response)

def build_svg(events):
    now = datetime.now(timezone.utc)
    first_day = now.date() - timedelta(days=13)
    daily, kinds = Counter(), Counter()
    for event in events:
        try:
            timestamp = datetime.fromisoformat(event["created_at"].replace("Z", "+00:00"))
        except (KeyError, TypeError, ValueError):
            continue
        if first_day <= timestamp.date() <= now.date():
            daily[timestamp.date()] += 1
            kinds[event.get("type", "Other")] += 1

    peak = max(daily.values(), default=1)
    bars = []
    for offset in range(14):
        day = first_day + timedelta(days=offset)
        count = daily.get(day, 0)
        height = max(3, round(52 * count / peak)) if count else 3
        x, y = 32 + offset * 66, 119 - height
        opacity = 0.25 + 0.75 * count / peak if count else 0.18
        bars.append(
            f'<rect x="{x}" y="{y}" width="34" height="{height}" rx="4" fill="#78977D" opacity="{opacity:.2f}"/>'
            f'<text x="{x+17}" y="143" text-anchor="middle" fill="#AFC0B0" font-family="Arial,sans-serif" font-size="10">{day.strftime("%d")}</text>'
        )
    total = sum(daily.values())
    summary = " / ".join(f"{kind.removesuffix('Event')} {n}" for kind, n in kinds.most_common(2)) or "No recent public events returned"
    updated = now.strftime("%d %b %Y · %H:%M UTC")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="190" viewBox="0 0 1000 190" role="img" aria-labelledby="title desc">
<title id="title">Recent public GitHub activity</title><desc id="desc">{total} public events observed in the recent 14-day window.</desc>
<rect width="1000" height="190" rx="14" fill="#101B14"/><rect x="1" y="1" width="998" height="188" rx="13" fill="none" stroke="#3D5A43"/>
<text x="32" y="34" fill="#D6A45B" font-family="Arial,sans-serif" font-size="11" letter-spacing="2">FIELD LOG / LAST 14 DAYS</text>
<text x="32" y="86" fill="#F0F1E9" font-family="Georgia,serif" font-size="39">{total}</text>
<text x="32" y="107" fill="#AFC0B0" font-family="Arial,sans-serif" font-size="11">events observed</text>
<text x="32" y="168" fill="#91A695" font-family="Arial,sans-serif" font-size="10">{sax.escape(summary[:52])}</text>
{''.join(bars)}
<text x="968" y="168" text-anchor="end" fill="#91A695" font-family="Arial,sans-serif" font-size="10">UPDATED {updated}</text></svg>'''

def main():
    try:
        svg = build_svg(get_events())
    except Exception as exc:
        raise SystemExit(f"Activity refresh failed: {exc}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(svg, encoding="utf-8")
    print(f"Updated {OUTPUT}")

if __name__ == "__main__":
    main()
