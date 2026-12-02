#!/usr/bin/env python3
"""Generate GitHub-native SVG cards (Overview Statistics & Top Languages) in light and dark themes."""

import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "ForthgoerGa")
TOKEN = os.environ.get("METRICS_TOKEN") or os.environ.get("GITHUB_TOKEN")
OUT_DIR = Path(os.environ.get("OUTPUT_DIR", "dist"))
OUT_DIR.mkdir(parents=True, exist_ok=True)

QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    contributionsCollection {
      contributionCalendar {
        totalContributions
      }
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      restrictedContributionsCount
    }
    pullRequests(states: MERGED) {
      totalCount
    }
    organizations(first: 20) {
      totalCount
    }
    repositoriesContributedTo(
      first: 1
      contributionTypes: [COMMIT, ISSUE, PULL_REQUEST, REPOSITORY]
    ) {
      totalCount
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        name
        stargazerCount
        forkCount
        isPrivate
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
    forkedRepos: repositories(first: 100, ownerAffiliations: OWNER, isFork: true) {
      nodes {
        stargazerCount
        forkCount
      }
    }
  }
}
"""


def fetch_stats():
    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "profile-visuals-action",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    return data["data"]["user"]


def escape_xml(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


THEMES = {
    "light": {
        "bg": "#ffffff",
        "border": "#d0d7de",
        "title": "#0969da",
        "text": "#24292f",
        "muted": "#57606a",
        "icon": "#57606a",
        "track": "#eaeef2",
    },
    "dark": {
        "bg": "#0d1117",
        "border": "#30363d",
        "title": "#58a6ff",
        "text": "#c9d1d9",
        "muted": "#8b949e",
        "icon": "#8b949e",
        "track": "#21262d",
    },
}

ICONS = {
    "star": "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z",
    "fork": "M5 5.372v.878c0 .414.336.75.75.75h4.5a.75.75 0 0 0 .75-.75v-.878a2.25 2.25 0 1 1 1.5 0v.878a2.25 2.25 0 0 1-2.25 2.25h-1.5v2.128a2.251 2.251 0 1 1-1.5 0V8.5h-1.5A2.25 2.25 0 0 1 3.5 6.25v-.878a2.25 2.25 0 1 1 1.5 0ZM5 3.25a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Zm6.75.75a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm-3 8.75a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Z",
    "contrib": "M1 2.5A2.5 2.5 0 0 1 3.5 0h8.75a.75.75 0 0 1 .75.75v3.5a.75.75 0 0 1-1.5 0V1.5h-8a1 1 0 0 0-1 1v6.708A2.493 2.493 0 0 1 3.5 9h3.25a.75.75 0 0 1 0 1.5H3.5a1 1 0 0 0 0 2h5.75a.75.75 0 0 1 0 1.5H3.5A2.5 2.5 0 0 1 1 11.5Zm13.23 7.79h-.001l-1.224-1.224v6.184a.75.75 0 0 1-1.5 0V9.066L10.28 10.29a.75.75 0 0 1-1.06-1.061l2.505-2.504a.75.75 0 0 1 1.06 0L15.29 9.23a.751.751 0 0 1-.018 1.042.751.751 0 0 1-1.042.018Z",
    "pr": "M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354ZM3.75 2.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm0 9.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm8.25.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Z",
    "repo": "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8Z",
    "org": "M1.75 16A1.75 1.75 0 0 1 0 14.25V1.75C0 .784.784 0 1.75 0h8.5C11.216 0 12 .784 12 1.75v12.5c0 .085-.006.168-.018.25h2.268a.25.25 0 0 0 .25-.25V8.285a.25.25 0 0 0-.111-.208l-1.055-.703a.749.749 0 1 1 .832-1.248l1.055.703c.487.325.779.871.779 1.456v5.965A1.75 1.75 0 0 1 14.25 16h-3.5a.766.766 0 0 1-.197-.026c-.099.017-.2.026-.303.026h-3a.75.75 0 0 1-.75-.75V14h-1v1.25a.75.75 0 0 1-.75.75Zm-.25-1.75c0 .138.112.25.25.25H4v-1.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 .75.75v1.25h2.25a.25.25 0 0 0 .25-.25V1.75a.25.25 0 0 0-.25-.25h-8.5a.25.25 0 0 0-.25.25Z",
}


def render_overview_svg(user: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    owned = user["repositories"]["nodes"]
    forked = user["forkedRepos"]["nodes"]
    stars = sum(r["stargazerCount"] for r in owned) + sum(r["stargazerCount"] for r in forked)
    forks = sum(r["forkCount"] for r in owned) + sum(r["forkCount"] for r in forked)
    contribs_year = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    merged_prs = user["pullRequests"]["totalCount"]
    repos_contributed = user["repositoriesContributedTo"]["totalCount"] + user["repositories"]["totalCount"]
    orgs = user["organizations"]["totalCount"]

    rows = [
        ("star", "Stars", f"{stars:,}"),
        ("fork", "Forks", f"{forks:,}"),
        ("contrib", "Contributions (last year)", f"{contribs_year:,}"),
        ("pr", "Merged pull requests", f"{merged_prs:,}"),
        ("repo", "Repositories", f"{repos_contributed:,}"),
        ("org", "Organizations", f"{orgs:,}"),
    ]

    row_svg = []
    for idx, (icon_key, label, value) in enumerate(rows):
        y = 58 + idx * 25
        row_svg.append(
            f'<g transform="translate(20, {y - 12})">'
            f'<svg width="14" height="14" viewBox="0 0 16 16" fill="{t["icon"]}">'
            f'<path d="{ICONS[icon_key]}"/></svg></g>'
            f'<text x="42" y="{y}" class="label">{escape_xml(label)}</text>'
            f'<text x="380" y="{y}" class="value" text-anchor="end">{escape_xml(value)}</text>'
        )

    return f'''<svg width="400" height="206" viewBox="0 0 400 206" xmlns="http://www.w3.org/2000/svg">
  <style>
    .title {{ font: 600 14px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {t["title"]}; }}
    .label {{ font: 400 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {t["text"]}; }}
    .value {{ font: 600 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {t["text"]}; font-variant-numeric: tabular-nums; }}
  </style>
  <rect x="0.5" y="0.5" width="399" height="205" rx="6" fill="{t["bg"]}" stroke="{t["border"]}" />
  <text x="20" y="30" class="title">{escape_xml(USERNAME)}&apos;s GitHub Statistics</text>
  {"".join(row_svg)}
</svg>
'''


def render_languages_svg(user: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    lang_sizes = {}
    lang_colors = {}

    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            size = edge["size"]
            color = edge["node"]["color"] or "#8b949e"
            lang_sizes[name] = lang_sizes.get(name, 0) + size
            lang_colors[name] = color

    total = sum(lang_sizes.values()) or 1
    ranked = sorted(lang_sizes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = ranked[:10]

    bar_x = 20.0
    bar_w = 360.0
    bar_segments = []
    cur_x = bar_x
    for name, size in top_langs:
        w = (size / total) * bar_w
        if w < 1.0:
            continue
        bar_segments.append(
            f'<rect x="{cur_x:.2f}" y="46" width="{w:.2f}" height="8" fill="{lang_colors[name]}" />'
        )
        cur_x += w

    legend_svg = []
    for idx, (name, size) in enumerate(top_langs):
        col = idx % 2
        row = idx // 2
        x = 20 + col * 185
        y = 80 + row * 24
        pct = (size / total) * 100.0
        short_name = name if len(name) <= 17 else name[:15] + "…"
        legend_svg.append(
            f'<circle cx="{x + 4}" cy="{y - 4}" r="4" fill="{lang_colors[name]}" />'
            f'<text x="{x + 14}" y="{y}" class="lang">{escape_xml(short_name)}</text>'
            f'<text x="{x + 175}" y="{y}" class="pct" text-anchor="end">{pct:.1f}%</text>'
        )

    return f'''<svg width="400" height="206" viewBox="0 0 400 206" xmlns="http://www.w3.org/2000/svg">
  <style>
    .title {{ font: 600 14px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {t["title"]}; }}
    .lang {{ font: 600 11.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {t["text"]}; }}
    .pct {{ font: 400 11.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {t["muted"]}; font-variant-numeric: tabular-nums; }}
  </style>
  <defs>
    <clipPath id="bar-clip">
      <rect x="20" y="46" width="360" height="8" rx="4" />
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="399" height="205" rx="6" fill="{t["bg"]}" stroke="{t["border"]}" />
  <text x="20" y="30" class="title">Languages Used (By File Size)</text>
  <rect x="20" y="46" width="360" height="8" rx="4" fill="{t["track"]}" />
  <g clip-path="url(#bar-clip)">
    {"".join(bar_segments)}
  </g>
  {"".join(legend_svg)}
</svg>
'''


def main():
    if not TOKEN:
        raise RuntimeError("Missing GITHUB_TOKEN or METRICS_TOKEN")
    user = fetch_stats()
    for theme in ("light", "dark"):
        (OUT_DIR / f"overview-{theme}.svg").write_text(
            render_overview_svg(user, theme), encoding="utf-8"
        )
        (OUT_DIR / f"languages-{theme}.svg").write_text(
            render_languages_svg(user, theme), encoding="utf-8"
        )
    print(f"Generated stats SVGs for {USERNAME} in {OUT_DIR}")


if __name__ == "__main__":
    main()
