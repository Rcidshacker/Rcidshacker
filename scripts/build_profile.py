"""Draw the SVGs used by the profile README from live GitHub data.

Standard library only. Needs a token in GITHUB_TOKEN:
    $env:GITHUB_TOKEN = gh auth token; py scripts/build_profile.py
"""

import base64
import datetime as dt
import json
import math
import os
import random
import textwrap
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USER = "Rcidshacker"
OUT = Path(__file__).resolve().parent.parent / "assets"
MAP_SIZE = 18

TAGLINE = ("Teaching AI agents to finish what they start. Deep in agentic systems, "
           "building verified things with Python, FastAPI and LangGraph.")

# (repo, blurb, stack) for the latest-work cards, newest first.
RECENT = [
    ("rocket-kun", "Teaching a lunar lander to land with PPO: reward hacking, reward shaping, and copying a teacher first.", "Python · PPO · Gymnasium"),
    ("auditbench", "EU AI Act pre-screener that checks long technical files section by section, built on a pre-registered study.", "Python · FastAPI · Nemotron"),
    ("Symphony", "A terminal music player that understands what you want to hear. Local files, YouTube and synced lyrics.", "Rust"),
    ("mcp-signature-firewall", "Cost and latency optimizer for an LLM attack classifier on MCP traffic. Work in progress.", "Python · MCP · Nemotron"),
    ("jev-tools", "Claude Code plugin where a tiny decision model makes the cheap, frequent judgments. Shadow mode by default.", "Python · Claude Code"),
    ("primitive-gpu", "Turns images into geometric shapes, with the shape search running on the GPU. CUDA port of fogleman/primitive.", "Go · CUDA"),
]

# (repo, blurb, stack) for the featured cards.
FEATURED = [
    ("local-clara-agent", "Neuro-symbolic RAG agent, fully local. Hybrid memory, HyDE retrieval, self-correcting web fallback.", "Python · LangGraph · DSPy · Ollama"),
    ("Multi-AI-Agent", "Four agents that research, write, review and publish tech articles to Dev.to on their own.", "Python · LangGraph · Llama 3.1 · Flutter"),
    ("parkinson-speech-detection", "Cross-lingual Parkinson's detection from voice, with an 88-feature eGeMAPS pipeline.", "Python · scikit-learn · openSMILE"),
    ("autotrade-ai", "Multi-agent trading platform where 8 investor personas debate every trade before execution.", "Next.js · TypeScript · Python"),
    ("airmouse", "Gesture-controlled virtual mouse for Windows, using MediaPipe to track both hands through a webcam.", "Python · MediaPipe"),
    ("Obsidian-MCP-server", "MCP server giving Claude read and write access to an Obsidian vault: notes as agent memory.", "TypeScript · MCP SDK"),
]

BG, PANEL, LINE = "#0d1117", "#151b26", "#2a3142"
TEXT, MUTED, ACCENT = "#f0f3f9", "#8b949e", "#a960ff"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"
LANGS = {
    "Python": ("#3572a5", "Py"), "TypeScript": ("#3178c6", "TS"), "JavaScript": ("#c9a227", "JS"),
    "Rust": ("#c4714a", "Rs"), "Go": ("#00a5c8", "Go"), "PowerShell": ("#5b6f9c", "PS"),
    "C++": ("#d0577f", "C+"), "HTML": ("#d2562f", "H"),
}
OTHER = ("#6e7681", "··")

QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    avatarUrl(size: 112)
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        name stargazerCount pushedAt
        primaryLanguage { name }
        repositoryTopics(first: 20) { nodes { topic { name } } }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
"""


def fetch():
    token = os.environ["GITHUB_TOKEN"].strip()
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-builder"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if "errors" in payload:
        raise SystemExit(payload["errors"])
    user = payload["data"]["user"]
    with urllib.request.urlopen(user["avatarUrl"], timeout=30) as response:
        mime = response.headers.get_content_type()
        user["avatar"] = f"data:{mime};base64,{base64.b64encode(response.read()).decode()}"
    return user


def text(x, y, value, size=12, fill=TEXT, weight=400, family=SANS, anchor="start", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(value))}</text>')


def badge(x, y, r, language):
    color, short = LANGS.get(language, OTHER)
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'
            + text(x, y + r * 0.33, short, round(r * 0.9, 1), "#fff", 700, anchor="middle"))


def avatar(href, x, y, r, key):
    return (f'<clipPath id="{key}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'
            f'<image href="{href}" x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" clip-path="url(#{key})"/>'
            f'<circle cx="{x}" cy="{y}" r="{r + 2}" fill="none" stroke="{ACCENT}" stroke-width="2.5"/>')


def save(filename, width, height, body, label):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">'
           f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="{BG}" stroke="{LINE}"/>'
           f'{body}</svg>')
    (OUT / filename).write_text(svg, encoding="utf-8")


def heading(kicker, title, subtitle=""):
    out = text(30, 36, kicker, 11, ACCENT, 700, MONO, extra='letter-spacing="2"')
    out += text(30, 62, title, 20, TEXT, 700)
    return out + (text(30, 81, subtitle, 11.5, MUTED) if subtitle else "")


# ---------------------------------------------------------------- project map

# Outline behind map labels so connecting lines do not cut through them.
HALO = f'paint-order="stroke" stroke="{BG}" stroke-width="3" stroke-linejoin="round"'

def language_of(repo):
    return (repo["primaryLanguage"] or {}).get("name", "Other")


def topics_of(repo):
    return {n["topic"]["name"] for n in repo["repositoryTopics"]["nodes"]}


def links_between(repos):
    """Join each repo to its two closest relatives by shared topics, then language."""
    edges = set()
    degree = [0] * len(repos)
    for i, a in enumerate(repos):
        scored = []
        for j, b in enumerate(repos):
            score = 3 * len(topics_of(a) & topics_of(b)) + (language_of(a) == language_of(b))
            if i != j and score:
                scored.append((-score, degree[j], j))
        for _, _, j in sorted(scored)[:2]:
            edge = (min(i, j), max(i, j))
            if edge not in edges:
                edges.add(edge)
                degree[i] += 1
                degree[j] += 1
    return sorted(edges)


def layout(radii, widths, edges, width, top, bottom):
    """Seeded force layout around a fixed centre, then push apart overlapping labels."""
    rng = random.Random(7)
    cx, cy = width / 2, (top + bottom) / 2
    count = len(radii)
    pos = [[cx + 190 * math.cos(2 * math.pi * i / count) + rng.uniform(-9, 9),
            cy + 130 * math.sin(2 * math.pi * i / count) + rng.uniform(-9, 9)] for i in range(count)]

    def clamp(i):
        half = widths[i] / 2 + 8
        pos[i][0] = min(max(pos[i][0], half + 12), width - half - 12)
        pos[i][1] = min(max(pos[i][1], top + radii[i]), bottom - radii[i] - 30)

    linked = {i for edge in edges for i in edge}
    for step in range(400):
        heat = 1 - step / 400
        move = [[0.0, 0.0] for _ in range(count)]
        for i in range(count):
            for j in range(count):
                if i != j:
                    dx, dy = pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]
                    d2 = max(dx * dx + dy * dy, 100)
                    move[i][0] += 650 * dx / d2
                    move[i][1] += 650 * dy / d2
            pull = 1 if i in linked else 2.6  # unlinked repos would drift to the corners
            move[i][0] += (cx - pos[i][0]) * 0.04 * pull
            move[i][1] += (cy - pos[i][1]) * 0.062 * pull
        for i, j in edges:
            dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
            for axis, delta in enumerate((dx, dy)):
                move[i][axis] += delta * 0.03
                move[j][axis] -= delta * 0.03
        for i in range(count):
            length = math.hypot(*move[i]) or 1
            limit = min(length, 14 * heat + 0.5)
            pos[i][0] += move[i][0] / length * limit
            pos[i][1] += move[i][1] / length * limit
            clamp(i)

    def box(i):
        x, y = pos[i]
        half = max(widths[i] / 2, radii[i])
        return x - half - 4, y - radii[i] - 4, x + half + 4, y + radii[i] + 30

    centre_box = (cx - 46, cy - 46, cx + 46, cy + 46)
    for _ in range(600):
        moved = False
        for i in range(count):
            for j in [*range(count), None]:
                if i == j:
                    continue
                a, b = box(i), centre_box if j is None else box(j)
                ox = min(a[2], b[2]) - max(a[0], b[0])
                oy = min(a[3], b[3]) - max(a[1], b[1])
                if ox > 0 and oy > 0:
                    axis = 0 if ox < oy else 1
                    other = (a[axis] + a[axis + 2]) / 2 - (b[axis] + b[axis + 2]) / 2
                    pos[i][axis] += math.copysign(min(ox, oy) / 2 + 0.5, other or 1)
                    clamp(i)
                    moved = True
        if not moved:
            break
    return pos, (cx, cy)


def project_map(user, repos):
    width, height = 840, 590
    shown = sorted(repos, key=lambda r: r["pushedAt"], reverse=True)
    # Latest work is always on the map; stars, then push date, fill the other places.
    latest = {name for name, _, _ in RECENT}
    shown = sorted(shown, key=lambda r: (r["name"] in latest, r["stargazerCount"]), reverse=True)[:MAP_SIZE]
    names = [r["name"] if len(r["name"]) <= 22 else r["name"][:20] + "…" for r in shown]
    radii = [min(13 + 7 * math.sqrt(r["stargazerCount"]), 30) for r in shown]
    widths = [len(n) * 6.1 for n in names]
    edges = links_between(shown)
    pos, (cx, cy) = layout(radii, widths, edges, width, 105, height - 40)

    body = heading("PROJECT MAP", "Everything I build, and how it connects",
                   f"{len(shown)} of {len(repos)} public repos: latest and most starred. Lines join shared languages or topics.")
    for x, y in pos:
        body += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{ACCENT}" stroke-opacity="0.12"/>'
    for i, j in edges:
        body += (f'<line x1="{pos[i][0]:.1f}" y1="{pos[i][1]:.1f}" x2="{pos[j][0]:.1f}" y2="{pos[j][1]:.1f}" '
                 f'stroke="{LANGS.get(language_of(shown[i]), OTHER)[0]}" stroke-opacity="0.6" stroke-width="1.3"/>')
    for repo, name, r, (x, y) in zip(shown, names, radii, pos):
        body += badge(x, y, round(r, 1), language_of(repo))
        body += text(x, y + r + 13, name, 11, TEXT, 600, anchor="middle", extra=HALO)
        body += text(x, y + r + 25, f'★ {repo["stargazerCount"]}', 9.5, MUTED, family=MONO, anchor="middle", extra=HALO)
    body += avatar(user["avatar"], cx, cy, 36, "me-map")

    counts = {}
    for repo in shown:
        counts[language_of(repo)] = counts.get(language_of(repo), 0) + 1
    x = 30
    for language, n in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        label = f"{language} · {n}"
        body += badge(x + 8, height - 22, 8, language) + text(x + 22, height - 18, label, 11, MUTED, family=MONO)
        x += 44 + len(label) * 6.7
    save("project-map.svg", width, height, body, "Map of my public repositories")


# ---------------------------------------------------------------- other panels

def banner(user, repos):
    stars = sum(r["stargazerCount"] for r in repos)
    body = heading("AGENTIC SYSTEMS ENGINEER", user["name"] or USER)
    for n, row in enumerate(textwrap.wrap(TAGLINE, 80)[:3]):
        body += text(30, 92 + n * 20, row, 13.5, "#c9d1d9")
    facts = (f'{user["followers"]["totalCount"]} followers  ·  '
             f'{len(repos)} repositories  ·  ★ {stars} stars')
    body += text(30, 164, facts, 11.5, MUTED, family=MONO, extra='xml:space="preserve"')
    body += avatar(user["avatar"], 740, 95, 54, "me-banner")
    save("banner.svg", 840, 190, body, f'{user["name"]}: {TAGLINE}')


def card(repo, blurb, stack):
    name = repo["name"]
    body = f'<rect x="1" y="1" width="408" height="148" rx="11" fill="{PANEL}"/>'
    body += text(22, 38, name, 17 if len(name) <= 24 else 15, TEXT, 700)
    rows = textwrap.wrap(blurb, 60)
    assert len(rows) <= 3, f"blurb too long for {name}"
    for n, row in enumerate(rows):
        body += text(22, 64 + n * 18, row, 12, "#b4bdca")
    body += f'<line x1="1" y1="116" x2="409" y2="116" stroke="{LINE}"/>'
    body += badge(30, 133, 9, next((s for s in stack.split(" · ") if s in LANGS), language_of(repo)))
    body += text(46, 137, stack, 10.5, MUTED, family=MONO)
    body += text(390, 137, f'★ {repo["stargazerCount"]}', 11, MUTED, family=MONO, anchor="end")
    save(f"card-{name}.svg", 410, 150, body, f"{name}: {blurb}")


def longest_streak(days):
    longest = run = 0
    for day in days:
        run = run + 1 if day["contributionCount"] else 0
        longest = max(longest, run)
    return longest


def activity(user):
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = calendar["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    longest = longest_streak(days)
    active = sum(1 for d in days if d["contributionCount"])
    shades = {"NONE": "#1b2230", "FIRST_QUARTILE": "#3b2263", "SECOND_QUARTILE": "#5b2f96",
              "THIRD_QUARTILE": "#8247cc", "FOURTH_QUARTILE": "#bd85ff"}
    body = heading("ACTIVITY LOG · LAST 26 WEEKS", "Showing up")
    body += text(810, 36, f'as of {dt.date.fromisoformat(days[-1]["date"]):%d %b %Y}', 10, MUTED, family=MONO, anchor="end")
    for col, week in enumerate(weeks[-26:]):
        for day in week["contributionDays"]:
            row = (dt.date.fromisoformat(day["date"]).weekday() + 1) % 7
            body += (f'<rect x="{30 + col * 19}" y="{84 + row * 19}" width="15" height="15" rx="3.5" '
                     f'fill="{shades[day["contributionLevel"]]}"/>')
    plural = lambda n: f"{n} day" if n == 1 else f"{n} days"
    stats = [("ACTIVE DAYS · 1 YEAR", plural(active)), ("LONGEST STREAK · 1 YEAR", plural(longest)),
             ("CONTRIBUTIONS · 1 YEAR", f'{calendar["totalContributions"]:,}')]
    for n, (label, value) in enumerate(stats):
        body += text(575, 94 + n * 48, label, 10, MUTED, family=MONO, extra='letter-spacing="1"')
        body += text(575, 118 + n * 48, value, 21, TEXT, 700)
    save("activity.svg", 840, 240, body, f'{calendar["totalContributions"]} contributions in the last year')


def main():
    OUT.mkdir(exist_ok=True)
    user = fetch()
    repos = [r for r in user["repositories"]["nodes"] if r["name"] != USER]
    by_name = {r["name"]: r for r in repos}
    project_map(user, repos)
    banner(user, repos)
    for name, blurb, stack in RECENT + FEATURED:
        card(by_name[name], blurb, stack)
    activity(user)
    print(f"Wrote {len(list(OUT.glob('*.svg')))} SVGs to {OUT}")


if __name__ == "__main__":
    main()
