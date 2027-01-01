#!/usr/bin/env python3
"""Generate the self-hosted SVG cards used by the profile README.

Data comes from the GitHub GraphQL and REST APIs. Set GITHUB_TOKEN to raise the
rate limit; the token is never written to disk.
"""
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

LOGIN = os.environ.get("PROFILE_LOGIN", "necatbudak")
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()

THEMES = {
    "dark": {
        "bg": "#0b1220",
        "card": "#0f1a2e",
        "border": "#1e3350",
        "text": "#e6edf7",
        "muted": "#8aa0bd",
        "empty": "#16263d",
        "accent": "#22d3ee",
        "accent2": "#34d399",
        "grid": "#1b2c46",
        "levels": ["#0e4429", "#006d32", "#26a641", "#39d353"],
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f8fafc",
        "border": "#d7e1ec",
        "text": "#0f172a",
        "muted": "#5b6b82",
        "empty": "#e9eef5",
        "accent": "#0891b2",
        "accent2": "#059669",
        "grid": "#e2e8f0",
        "levels": ["#9be9a8", "#40c463", "#30a14e", "#216e39"],
    },
}

LANG_COLORS = [
    "#22d3ee", "#34d399", "#f59e0b", "#a78bfa",
    "#f472b6", "#fb7185", "#2dd4bf", "#84cc16",
]

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def api(url, method="GET", payload=None):
    headers = {
        "User-Agent": "necat-profile-assets",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))


def esc(text):
    return (str(text).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def fetch():
    query = """
    query($login: String!) {
      user(login: $login) {
        login name createdAt
        followers { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
          totalCount
          nodes { name stargazerCount }
        }
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount } }
          }
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
        }
      }
    }
    """
    data = api("https://api.github.com/graphql", "POST", {"query": query, "variables": {"login": LOGIN}})["data"]["user"]
    days = []
    for week in data["contributionsCollection"]["contributionCalendar"]["weeks"]:
        days.extend(week["contributionDays"])
    data["days"] = days

    repos = api(f"https://api.github.com/users/{LOGIN}/repos?per_page=100&type=owner")
    langs = {}
    for repo in repos:
        if repo.get("fork") or repo.get("private"):
            continue
        try:
            parts = api(repo["languages_url"])
        except Exception:
            continue
        for name, size in parts.items():
            langs[name] = langs.get(name, 0) + int(size)
    data["languages"] = dict(sorted(langs.items(), key=lambda kv: kv[1], reverse=True))
    return data


def streaks(days):
    counts = [d["contributionCount"] for d in days]
    longest = cur = 0
    for value in counts:
        if value > 0:
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0
    tail = 0
    for value in reversed(counts):
        if value > 0:
            tail += 1
        else:
            break
    return tail, longest


def fmt(value):
    return f"{value:,}"


def shell(theme, height, title, subtitle):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{height}" viewBox="0 0 880 {height}" role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{theme['accent']}"/>
      <stop offset="1" stop-color="{theme['accent2']}"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0" stop-color="{theme['accent']}" stop-opacity="0.35"/>
      <stop offset="1" stop-color="{theme['accent2']}"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="879" height="{height - 1}" rx="18" fill="{theme['card']}" stroke="{theme['border']}"/>
  <rect x="24" y="22" width="4" height="16" rx="2" fill="url(#accent)"/>
  <text x="38" y="35" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="12" letter-spacing="2.2" fill="{theme['accent']}">{esc(title)}</text>
  <text x="856" y="35" text-anchor="end" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="11" fill="{theme['muted']}">{esc(subtitle)}</text>
'''


def heatmap_svg(data, theme):
    days = data["days"]
    total = data["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    active = sum(1 for d in days if d["contributionCount"] > 0)
    current, longest = streaks(days)
    first = date.fromisoformat(days[0]["date"])
    offset = (first.weekday() + 1) % 7
    cols = (len(days) + offset + 6) // 7

    cell, gap = 12, 3
    step = cell + gap
    left, top = 46, 78
    width = 880
    height = 234

    def level(count):
        if count <= 0:
            return 0
        if count <= 2:
            return 1
        if count <= 5:
            return 2
        if count <= 8:
            return 3
        return 4

    parts = [shell(theme, height, "CONTRIBUTION MATRIX", f"{days[0]['date']}  ->  {days[-1]['date']}")]
    parts.append(f'  <text x="26" y="78" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" font-size="34" font-weight="700" fill="{theme["text"]}">{fmt(total)}</text>\n')
    parts.append(f'  <text x="26" y="98" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" font-size="12" fill="{theme["muted"]}">contributions in the last year</text>\n')

    status = f"{active} active days  /  {current}-day current streak  /  {longest}-day longest streak"
    parts.append(f'  <text x="856" y="82" text-anchor="end" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="11" fill="{theme["muted"]}">{esc(status)}</text>\n')

    seen_months = {}
    for index, day in enumerate(days):
        d = date.fromisoformat(day["date"])
        col = (index + offset) // 7
        row = (index + offset) % 7
        x = left + col * step
        y = top + 22 + row * step
        fill = theme["empty"] if day["contributionCount"] == 0 else theme["levels"][level(day["contributionCount"]) - 1]
        parts.append(f'  <rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}"><title>{day["date"]}: {day["contributionCount"]} contribution(s)</title></rect>\n')
        key = (d.year, d.month)
        if key not in seen_months:
            seen_months[key] = col

    for (year, month), col in sorted(seen_months.items(), key=lambda kv: kv[1]):
        x = left + col * step
        if x > width - 60:
            continue
        label = MONTHS[month - 1] if month != 1 else f"Jan {str(year)[2:]}"
        parts.append(f'  <text x="{x}" y="{top + 14}" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="10" fill="{theme["muted"]}">{label}</text>\n')

    for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(f'  <text x="{left - 8}" y="{top + 22 + row * step + 10}" text-anchor="end" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="10" fill="{theme["muted"]}">{label}</text>\n')

    lx = 688
    ly = 204
    parts.append(f'  <text x="{lx - 10}" y="{ly + 10}" text-anchor="end" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="10" fill="{theme["muted"]}">less</text>\n')
    for i in range(5):
        fill = theme["empty"] if i == 0 else theme["levels"][i - 1]
        parts.append(f'  <rect x="{lx + i * 16}" y="{ly}" width="12" height="12" rx="2.5" fill="{fill}"/>\n')
    parts.append(f'  <text x="{lx + 5 * 16 + 4}" y="{ly + 10}" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="10" fill="{theme["muted"]}">more</text>\n')
    parts.append(f'  <text x="26" y="214" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="10" fill="{theme["muted"]}">"{LOGIN}"  -  rendered from the GitHub GraphQL API</text>\n')
    parts.append("</svg>\n")
    return "".join(parts)


def stats_svg(data, theme):
    cc = data["contributionsCollection"]
    cal = cc["contributionCalendar"]["totalContributions"]
    current, longest = streaks(data["days"])
    repos = data["repositories"]["totalCount"]
    active = sum(1 for d in data["days"] if d["contributionCount"] > 0)
    since = data["createdAt"][:4]

    tiles = [
        ("COMMITS", fmt(cc["totalCommitContributions"])),
        ("PULL REQUESTS", fmt(cc["totalPullRequestContributions"])),
        ("ISSUES", fmt(cc["totalIssueContributions"])),
        ("PUBLIC REPOS", fmt(repos)),
        ("ACTIVE DAYS", f"{active}/{len(data['days'])}"),
        ("LONGEST STREAK", f"{longest}d"),
        ("LANGUAGES", str(len(data["languages"]))),
        ("CODING SINCE", "2009"),
    ]
    width, height = 880, 228
    parts = [shell(theme, height, "SIGNAL", f"on GitHub since {since}")]
    parts.append(f'  <text x="26" y="88" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" font-size="40" font-weight="800" fill="{theme["text"]}">{fmt(cal)}</text>\n')
    parts.append(f'  <text x="26" y="110" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" font-size="12" fill="{theme["muted"]}">contributions in the last 12 months across {active} active days</text>\n')

    start_x, top = 26, 132
    tile_w, tile_h, gap_x, gap_y = 199, 38, 10, 10
    for i, (label, value) in enumerate(tiles):
        col = i % 4
        row = i // 4
        x = start_x + col * (tile_w + gap_x)
        y = top + row * (tile_h + gap_y)
        parts.append(f'  <rect x="{x}" y="{y}" width="{tile_w}" height="{tile_h}" rx="9" fill="{theme["bg"]}" stroke="{theme["border"]}"/>\n')
        parts.append(f'  <text x="{x + 12}" y="{y + 16}" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="9" letter-spacing="1" fill="{theme["muted"]}">{label}</text>\n')
        parts.append(f'  <text x="{x + 12}" y="{y + 32}" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" font-size="16" font-weight="700" fill="{theme["text"]}">{value}</text>\n')
    parts.append("</svg>\n")
    return "".join(parts)


def activity_svg(data, theme):
    monthly = {}
    for d in data["days"]:
        key = d["date"][:7]
        monthly[key] = monthly.get(key, 0) + d["contributionCount"]
    items = sorted(monthly.items())
    width, height = 880, 244
    left, right, top, bottom = 40, 24, 74, 62
    plot_w, plot_h = width - left - right, height - top - bottom
    peak = max(v for _, v in items) or 1
    parts = [shell(theme, height, "ACTIVITY BY MONTH", f"{sum(v for _, v in items):,} contributions")]
    parts.append(f'  <line x1="{left}" y1="{top + plot_h}" x2="{width - right}" y2="{top + plot_h}" stroke="{theme["grid"]}" stroke-width="1"/>\n')
    for frac in (0.25, 0.5, 0.75, 1.0):
        y = top + plot_h - frac * plot_h
        parts.append(f'  <line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="{theme["grid"]}" stroke-width="1" stroke-dasharray="3 5" opacity="0.7"/>\n')
        parts.append(f'  <text x="{left - 8}" y="{y + 4:.1f}" text-anchor="end" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="9" fill="{theme["muted"]}">{int(round(peak * frac))}</text>\n')
    slot = plot_w / len(items)
    bar_w = min(34, slot * 0.56)
    for i, (key, value) in enumerate(items):
        x = left + i * slot + (slot - bar_w) / 2
        h = (value / peak) * plot_h if peak else 0
        y = top + plot_h - h
        parts.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" rx="4" fill="url(#bar)"><title>{key}: {value}</title></rect>\n')
        parts.append(f'  <text x="{x + bar_w / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="10" fill="{theme["text"]}">{value}</text>\n')
        year, month = key.split("-")
        label = MONTHS[int(month) - 1]
        parts.append(f'  <text x="{x + bar_w / 2:.1f}" y="{top + plot_h + 18}" text-anchor="middle" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="10" fill="{theme["muted"]}">{label}</text>\n')
        if month == "01":
            parts.append(f'  <text x="{x + bar_w / 2:.1f}" y="{top + plot_h + 32}" text-anchor="middle" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="9" fill="{theme["muted"]}">{year}</text>\n')
    parts.append("</svg>\n")
    return "".join(parts)


def languages_svg(data, theme):
    langs = data["languages"]
    total = sum(langs.values()) or 1
    top = list(langs.items())[:7]
    other = total - sum(v for _, v in top)
    if other > 0:
        top.append(("Other", other))
    width, height = 880, 226
    parts = [shell(theme, height, "LANGUAGE SPECTRUM", f"{len(langs)} languages in public code")]
    bar_x, bar_y, bar_w, bar_h = 26, 62, width - 52, 18
    parts.append(f'  <clipPath id="langbar"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="9"/></clipPath>\n')
    parts.append('  <g clip-path="url(#langbar)">\n')
    cursor = bar_x
    for i, (name, value) in enumerate(top):
        w = bar_w * value / total
        color = LANG_COLORS[i % len(LANG_COLORS)] if name != "Other" else theme["muted"]
        parts.append(f'    <rect x="{cursor:.1f}" y="{bar_y}" width="{max(w, 0.5):.1f}" height="{bar_h}" fill="{color}"><title>{esc(name)}: {value / total * 100:.1f}%</title></rect>\n')
        cursor += w
    parts.append("  </g>\n")
    start_x, row_y = 26, 112
    col_w = (width - 52) / 2
    for i, (name, value) in enumerate(top):
        col = i % 2
        row = i // 2
        x = start_x + col * col_w
        y = row_y + row * 28
        color = LANG_COLORS[i % len(LANG_COLORS)] if name != "Other" else theme["muted"]
        pct = value / total * 100
        parts.append(f'  <circle cx="{x + 6}" cy="{y - 4}" r="5" fill="{color}"/>\n')
        parts.append(f'  <text x="{x + 20}" y="{y}" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" font-size="13" font-weight="600" fill="{theme["text"]}">{esc(name)}</text>\n')
        parts.append(f'  <text x="{x + col_w - 24}" y="{y}" text-anchor="end" font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="12" fill="{theme["muted"]}">{pct:.1f}%</text>\n')
    parts.append("</svg>\n")
    return "".join(parts)


def write(name, content):
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / name).write_text(content, encoding="utf-8")


def main():
    data = fetch()
    for theme_name, theme in THEMES.items():
        write(f"heatmap-{theme_name}.svg", heatmap_svg(data, theme))
        write(f"stats-{theme_name}.svg", stats_svg(data, theme))
        write(f"activity-{theme_name}.svg", activity_svg(data, theme))
        write(f"languages-{theme_name}.svg", languages_svg(data, theme))
    current, longest = streaks(data["days"])
    print(f"total={data['contributionsCollection']['contributionCalendar']['totalContributions']} "
          f"active={sum(1 for d in data['days'] if d['contributionCount'] > 0)}/{len(data['days'])} "
          f"streak={current}/{longest} languages={len(data['languages'])}")
    for name in sorted(p.name for p in ASSETS.glob("*.svg")):
        print("wrote", name)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("asset generation failed:", exc, file=sys.stderr)
        sys.exit(1)
