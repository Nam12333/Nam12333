"""Builds the animated assets of the profile README and refreshes its live sections.

Runs daily in GitHub Actions (.github/workflows/profile.yml) and can be run locally:
    python scripts/update_profile.py

Writes:
    assets/header-dark.svg, assets/header-light.svg       animated header
    assets/languages-dark.svg, assets/languages-light.svg  language bar of all own public repos
    README.md                                              section between the RECENT markers
Only the standard library is used.
"""

import json
import os
import re
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USER = "Nam12333"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
README = ROOT / "README.md"
FONT = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"

TAGLINES = [
    "Data Science &amp; AI student at HS Düsseldorf",
    "Forecasting with real, public data",
    "AI pipelines that end on paper",
    "Small, private apps that do one job well",
]

THEMES = {
    "dark": {
        "bg1": "#0d1117", "bg2": "#161b22", "border": "#30363d",
        "text": "#f0f6fc", "muted": "#8b949e", "accent": "#7ee787", "accent2": "#79c0ff",
        "grid": "#21262d",
    },
    "light": {
        "bg1": "#ffffff", "bg2": "#f6f8fa", "border": "#d0d7de",
        "text": "#1f2328", "muted": "#59636e", "accent": "#1a7f37", "accent2": "#0969da",
        "grid": "#eaeef2",
    },
}

# Colours as used by GitHub Linguist.
LANG_COLORS = {
    "Python": "#3572A5", "JavaScript": "#f1e05a", "Kotlin": "#A97BFF", "Java": "#b07219",
    "HTML": "#e34c26", "CSS": "#663399", "C++": "#f34b7d", "PowerShell": "#012456",
    "Batchfile": "#C1F12E", "Dockerfile": "#384d54", "Shell": "#89e051",
}


def api(path):
    request = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-readme-updater"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def own_repos():
    repos = api(f"/users/{USER}/repos?per_page=100&type=owner&sort=pushed")
    return [r for r in repos if not r["fork"] and not r["private"] and r["name"] != USER]


# ---------------------------------------------------------------- header

def header_svg(theme):
    c = THEMES[theme]
    cycle = 3 * len(TAGLINES)
    taglines = "\n".join(
        f'  <text class="tag{" first" if i == 0 else ""}" x="48" y="150" style="animation-delay:{i * 3}s">{t}</text>'
        for i, t in enumerate(TAGLINES))
    # A small forecast chart on the right: observed counts and the counterfactual.
    observed = "M560 150 C590 120 610 160 640 128 S690 92 720 118 S770 150 800 104 S840 70 860 84"
    forecast = "M560 146 C592 128 612 150 640 134 S690 108 720 124 S770 140 800 116 S840 96 860 100"
    grid = "\n".join(
        f'  <line x1="560" y1="{y}" x2="860" y2="{y}" stroke="{c["grid"]}" stroke-width="1"/>'
        for y in (70, 100, 130, 160))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="210" viewBox="0 0 900 210" role="img" aria-labelledby="title">
  <title id="title">Hi, I'm Nam. Data Science and AI student.</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c["bg1"]}"/>
      <stop offset="1" stop-color="{c["bg2"]}"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{c["accent2"]}"/>
      <stop offset="1" stop-color="{c["accent"]}"/>
    </linearGradient>
  </defs>
  <style>
    .hello {{ font: 600 22px {FONT}; fill: {c["muted"]}; }}
    .name {{ font: 800 56px {FONT}; fill: url(#name); }}
    .tag {{ font: 500 21px {FONT}; fill: {c["text"]}; opacity: 0; animation: cycle {cycle}s infinite; }}
    @keyframes cycle {{
      0% {{ opacity: 0; transform: translateY(10px); }}
      4%, 21% {{ opacity: 1; transform: translateY(0); }}
      25%, 100% {{ opacity: 0; transform: translateY(-10px); }}
    }}
    .line {{ fill: none; stroke-linecap: round; stroke-dasharray: 100; stroke-dashoffset: 100;
             animation: draw 7s ease-in-out infinite; }}
    .observed {{ stroke: {c["accent"]}; stroke-width: 3; }}
    .forecast {{ stroke: {c["accent2"]}; stroke-width: 2; animation-delay: .6s; }}
    @keyframes draw {{ 0% {{ stroke-dashoffset: 100; }} 45%, 80% {{ stroke-dashoffset: 0; }} 100% {{ stroke-dashoffset: -100; }} }}
    .pen {{ fill: {c["accent"]}; animation: pulse 1.4s ease-in-out infinite; transform-origin: 860px 84px; }}
    @keyframes pulse {{ 50% {{ transform: scale(1.6); opacity: .5; }} }}
    .legend {{ font: 500 12px {FONT}; fill: {c["muted"]}; }}
    @media (prefers-reduced-motion: reduce) {{
      .tag, .line, .pen {{ animation: none; }}
      .tag.first {{ opacity: 1; }}
      .line {{ stroke-dashoffset: 0; }}
    }}
  </style>
  <rect x="1" y="1" width="898" height="208" rx="16" fill="url(#bg)" stroke="{c["border"]}"/>
  <text class="hello" x="48" y="62">Hi there, I'm</text>
  <text class="name" x="44" y="118">Nam</text>
{taglines}
{grid}
  <path class="line forecast" d="{forecast}" pathLength="100"/>
  <path class="line observed" d="{observed}" pathLength="100"/>
  <circle class="pen" cx="860" cy="84" r="4"/>
  <circle cx="568" cy="186" r="4" fill="{c["accent"]}"/>
  <text class="legend" x="578" y="190">observed</text>
  <circle cx="652" cy="186" r="4" fill="{c["accent2"]}"/>
  <text class="legend" x="662" y="190">forecast</text>
</svg>
'''


# ---------------------------------------------------------------- languages

def languages_svg(theme, shares):
    c = THEMES[theme]
    width, bar_x, bar_w = 900, 32, 836
    parts, legend, x = [], [], bar_x
    for i, (name, share) in enumerate(shares):
        w = bar_w * share
        color = LANG_COLORS.get(name, c["muted"])
        parts.append(
            f'    <rect class="seg" x="{x:.1f}" y="62" width="{w:.1f}" height="14" fill="{color}" '
            f'style="animation-delay:{i * 0.15:.2f}s"/>')
        x += w
        col, row = i % 4, i // 4
        lx, ly = 32 + col * 212, 112 + row * 30
        legend.append(
            f'  <g class="item" style="animation-delay:{0.6 + i * 0.1:.2f}s">'
            f'<circle cx="{lx + 6}" cy="{ly - 5}" r="6" fill="{color}"/>'
            f'<text class="lang" x="{lx + 20}" y="{ly}">{escape(name)}</text>'
            f'<text class="pct" x="{lx + 190}" y="{ly}" text-anchor="end">{share * 100:.1f} %</text></g>')
    rows = (len(shares) + 3) // 4
    height = 112 + rows * 30
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
  <title id="title">Languages across my public repositories</title>
  <style>
    .head {{ font: 700 18px {FONT}; fill: {c["text"]}; }}
    .sub {{ font: 400 13px {FONT}; fill: {c["muted"]}; }}
    .lang {{ font: 600 14px {FONT}; fill: {c["text"]}; }}
    .pct {{ font: 400 14px {FONT}; fill: {c["muted"]}; }}
    .seg {{ transform-box: fill-box; transform-origin: left; animation: grow .7s ease-out backwards; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} }}
    .item {{ animation: fade .5s ease-out backwards; }}
    @keyframes fade {{ from {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .seg, .item {{ animation: none; }} }}
  </style>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" fill="{c["bg1"]}" stroke="{c["border"]}"/>
  <text class="head" x="32" y="40">Languages</text>
  <text class="sub" x="868" y="40" text-anchor="end">across my own public repositories, updated daily</text>
  <clipPath id="round"><rect x="{bar_x}" y="62" width="{bar_w}" height="14" rx="7"/></clipPath>
  <rect x="{bar_x}" y="62" width="{bar_w}" height="14" rx="7" fill="{c["grid"]}"/>
  <g clip-path="url(#round)">
{chr(10).join(parts)}
  </g>
{chr(10).join(legend)}
</svg>
'''


def language_shares(repos, top=7):
    totals = {}
    for repo in repos:
        for name, size in api(f"/repos/{USER}/{repo['name']}/languages").items():
            totals[name] = totals.get(name, 0) + size
    total = sum(totals.values()) or 1
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    shares = [(name, size / total) for name, size in ranked[:top]]
    rest = sum(size for _, size in ranked[top:]) / total
    if rest > 0:
        shares.append(("Other", rest))
    return shares


# ---------------------------------------------------------------- recent repos

def recent_section(repos, count=5):
    lines = ["| Repository | What it is | ⭐ | Last push |", "|---|---|:-:|---|"]
    for repo in repos[:count]:
        description = (repo["description"] or "–").replace("|", "/")
        if len(description) > 110:
            description = description[:107].rstrip() + "…"
        lines.append(
            f"| [**{repo['name']}**]({repo['html_url']}) | {description} | "
            f"{repo['stargazers_count']} | {repo['pushed_at'][:10]} |")
    return "\n".join(lines)


def replace_section(text, marker, content):
    pattern = re.compile(rf"(<!-- {marker}:START -->).*?(<!-- {marker}:END -->)", re.S)
    return pattern.sub(lambda m: m.group(1) + "\n" + content + "\n" + m.group(2), text)


def main():
    ASSETS.mkdir(exist_ok=True)
    repos = own_repos()
    shares = language_shares(repos)
    for theme in THEMES:
        (ASSETS / f"header-{theme}.svg").write_text(header_svg(theme), encoding="utf-8", newline="\n")
        (ASSETS / f"languages-{theme}.svg").write_text(languages_svg(theme, shares), encoding="utf-8", newline="\n")
    text = README.read_text(encoding="utf-8")
    README.write_text(replace_section(text, "RECENT", recent_section(repos)), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
