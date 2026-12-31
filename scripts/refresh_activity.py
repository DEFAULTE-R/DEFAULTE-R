#!/usr/bin/env python3
"""Refresh the public pull-request profile from GitHub Search."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
USER = "DEFAULTE-R"
START = "<!-- pr-activity:start -->"
END = "<!-- pr-activity:end -->"


def fetch_prs(first, today):
    token = os.environ["GITHUB_TOKEN"]
    rows = []
    for page in range(1, 11):
        query = urlencode({
            "q": f"is:pr is:public author:{USER} created:{first}..{today}",
            "sort": "created", "order": "desc", "per_page": 100,
            "page": page,
        })
        req = Request("https://api.github.com/search/issues?" + query,
                      headers={"Authorization": "Bearer " + token,
                               "Accept": "application/vnd.github+json",
                               "X-GitHub-Api-Version": "2022-11-28"})
        with urlopen(req, timeout=30) as response:
            result = json.load(response)
        if result["incomplete_results"] or result["total_count"] > 1000:
            raise RuntimeError("Incomplete search; keeping existing profile")
        rows.extend(result["items"])
        if len(rows) >= result["total_count"]:
            if len({r["html_url"] for r in rows}) != result["total_count"]:
                raise RuntimeError("Search changed during pagination")
            return rows
    raise RuntimeError("Search pagination did not finish")


def normalize(item):
    url = item["html_url"]
    repo = "/".join(url.split("/")[3:5])
    status = ("Merged" if item["pull_request"].get("merged_at") else
              "Draft" if item["state"] == "open" and item.get("draft") else
              "Open" if item["state"] == "open" else "Closed")
    return dict(url=url, repo=repo, number=item["number"], title=item["title"],
                created=item["created_at"][:10], updated=item["updated_at"][:10],
                updated_at=item["updated_at"], status=status)


def render_svg(rows, first, today):
    counts = Counter(r["created"] for r in rows)
    states = Counter(r["status"] for r in rows)
    months = []
    cursor = first.replace(day=1)
    while cursor <= today:
        months.append(cursor)
        cursor = (cursor.replace(day=28) + timedelta(days=4)).replace(day=1)
    monthly = Counter(r["created"][:7] for r in rows)
    max_count = max([1, *monthly.values()])
    first_monday = first - timedelta(days=first.weekday())
    weeks = (today - first_monday).days // 7 + 1
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="360" viewBox="0 0 1080 360" font-family="Arial,sans-serif" fill="#effaff" role="img" aria-labelledby="title desc">',
             '<title id="title">Public pull request activity</title>',
             '<desc id="desc">Rolling 365 days of public pull requests, counted by creation date and current status.</desc>',
             '<rect width="1080" height="360" fill="#081829" rx="18"/>']
    def txt(x, y, value, size=16, color="#a3bed2", anchor="start", extra=""):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" {extra}>{escape(str(value))}</text>')
    txt(40, 40, "PUBLIC PULL REQUESTS", 17, "#74e4ee", extra='letter-spacing="2"')
    txt(1040, 40, f"{first:%d %b %Y} – {today:%d %b %Y} / UTC".upper(), anchor="end")
    txt(40, 112, len(rows), 62, "#ffffff", extra='font-weight="bold"')
    txt(40, 140, "pull requests", 19, "#73e3ef")
    txt(210, 112, len({r["repo"] for r in rows}), 62, "#ffffff", extra='font-weight="bold"')
    txt(210, 140, "repositories", 19, "#73e3ef")
    txt(40, 175, f'{states["Merged"]} merged', 17, "#76e5ab")
    txt(155, 175, f'{states["Open"] + states["Draft"]} open', 17, "#73e3ef")
    txt(260, 175, f'{states["Closed"]} closed', 17, "#e6a1a7")
    spacing = 630 / len(months)
    for i, month in enumerate(months):
        n = monthly[month.isoformat()[:7]]
        x = 405 + i * spacing
        h = max(1, n / max_count * 78)
        width = min(34, spacing - 8)
        parts.append(f'<rect x="{x:.1f}" y="{151-h:.1f}" width="{width:.1f}" height="{h:.1f}" fill="#53d8ed" rx="2"/>')
        txt(round(x + width / 2, 1), 174, month.strftime("%b"), 13, anchor="middle")
        if n:
            txt(round(x + width / 2, 1), round(145-h, 1), n, 14, "#ffffff", "middle")
    txt(40, 204, "Pull requests opened per day • Monday to Sunday", 13)
    palette = ["#16334a", "#388ea8", "#56deee", "#bbf7ff"]
    step = 1000 / weeks
    for offset in range((today - first).days + 1):
        day = first + timedelta(days=offset)
        col = (day - first_monday).days // 7
        n = counts[day.isoformat()]
        color = palette[min(n, 3)]
        parts.append(f'<rect x="{40+col*step:.1f}" y="{215+day.weekday()*15}" width="13" height="12" rx="2" fill="{color}"><title>{day}: {n} PRs opened</title></rect>')
    txt(40, 339, "Rolling 365 days • public GitHub PRs, including own repositories", 13)
    txt(1040, 339, "Current statuses • dates in UTC", 13, anchor="end")
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def markdown_cell(value):
    return re.sub(r"([\\|*_\[\]~<>\x60])", r"\\\1", value.replace("\n", " "))


def render_readme(original, rows):
    if original.count(START) != 1 or original.count(END) != 1:
        raise RuntimeError("Missing or duplicate PR activity markers")
    lines = [START, "### Recently updated pull requests", "",
             "| Repository / PR | Contribution | Status | Updated (UTC) |",
             "| --- | --- | --- | --- |"]
    for r in sorted(rows, key=lambda r: (r["updated_at"], r["url"]), reverse=True)[:8]:
        ref = f'[{r["repo"]}#{r["number"]}]({r["url"]})'
        lines.append(f'| {ref} | {markdown_cell(r["title"])} | {r["status"]} | {r["updated"]} |')
    lines.extend(["", END])
    prefix, rest = original.split(START)
    _, suffix = rest.split(END)
    return prefix + "\n".join(lines) + suffix


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture", type=Path, help="Use saved GitHub API items for offline testing")
    parser.add_argument("--today", type=date.fromisoformat, default=datetime.now(timezone.utc).date())
    args = parser.parse_args()
    first = args.today - timedelta(days=364)
    items = json.loads(args.fixture.read_text()) if args.fixture else fetch_prs(first, args.today)
    rows = [normalize(item) for item in items]
    rows = [r for r in rows if first.isoformat() <= r["created"] <= args.today.isoformat()]
    readme = ROOT / "readme.md"
    new_readme = render_readme(readme.read_text(), rows)
    svg = render_svg(rows, first, args.today)
    readme.write_text(new_readme)
    (ROOT / "profile/activity.svg").write_text(svg)


if __name__ == "__main__":
    main()
