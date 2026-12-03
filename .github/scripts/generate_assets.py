import collections
import json
import math
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "assets")
README_PATH = os.path.join(ROOT, "README.md")
os.makedirs(OUT_DIR, exist_ok=True)

THEMES = {
    "dark": {
        "ink": "#F0F3F6",
        "ink_mid": "#8B949E",
        "block_1": "#1F242C",
        "block_2": "#161B22",
        "line": "#30363D",
        "accent": "#4F7DF3",
        "accent_soft": "#284488",
        "heat": ["#161B22", "#1C2D4F", "#28488E", "#3B66C9", "#4F7DF3"],
        "lang": ["#4F7DF3", "#E6EDF3", "#8B949E", "#586069", "#3B424B", "#262B32"],
    },
    "light": {
        "ink": "#1F2328",
        "ink_mid": "#656D76",
        "block_1": "#EAECEF",
        "block_2": "#F6F8FA",
        "line": "#D0D7DE",
        "accent": "#2554D7",
        "accent_soft": "#9BB4F3",
        "heat": ["#EBEDF0", "#C5D4FA", "#8CA9F4", "#557EE8", "#2554D7"],
        "lang": ["#2554D7", "#1F2328", "#656D76", "#8C959F", "#B6BDC5", "#DCE0E5"],
    },
}

FONT_DISPLAY = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"


def build_hero(theme: str) -> str:
    """
    Transparent, borderless, strictly flat geometric composition (880 x 260).
    Contains ONLY a giant crisp display wordmark (92px, legible even at 360px mobile!)
    plus pure flat Constructivist geometry representing dual-track telemetry & signal matrices.
    Zero gradients, zero borders, zero small text.
    """
    t = THEMES[theme]

    # Right-side pure flat geometric composition (x=470..880, y=16..244)
    # 1. Flat architectural color planes (no strokes, no shadows, no gradients)
    # 2. Clean 4x4 flat square grid (image frequency domain motif)
    # 3. Bold stepped geometric polyline with one quiet continuous pulse
    grid_rects = []
    gx0, gy0 = 736, 26
    for r in range(4):
        for c in range(4):
            x = gx0 + c * 36
            y = gy0 + r * 36
            if (r == 0 and c == 0) or (r == 1 and c == 1):
                fill = t["accent"]
            elif (r + c) % 2 == 0:
                fill = t["block_1"]
            else:
                fill = t["block_2"]
            grid_rects.append(f'<rect x="{x}" y="{y}" width="28" height="28" fill="{fill}"/>')

    # Vertical stepped flat bars (telemetry harmonic silhouette)
    bars = []
    bar_heights = [46, 74, 118, 92, 152, 194, 138, 86, 126, 68]
    bx0 = 492
    for idx, bh in enumerate(bar_heights):
        bx = bx0 + idx * 22
        by = 232 - bh
        fill = t["accent"] if idx == 5 else (t["block_1"] if idx % 2 == 0 else t["block_2"])
        bars.append(f'<rect x="{bx}" y="{by}" width="14" height="{bh}" fill="{fill}"/>')

    # Clean flat trajectory polyline across the bars
    poly = "M492,196 L536,196 L558,136 L602,136 L624,64 L668,64 L690,118 L734,118 L764,174 L872,174"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="260" viewBox="0 0 880 260" role="img" aria-label="VanemKrAu">
  <!-- Left: Pure Typographic Wordmark (92px -> ~38px on 375px mobile) -->
  <text x="0" y="138" font-family="{FONT_DISPLAY}" font-size="88" font-weight="800" letter-spacing="-3.2" fill="{t['ink']}">VanemKrAu</text>
  <!-- Flat cobalt accent rule -->
  <rect x="2" y="168" width="96" height="6" fill="{t['accent']}"/>
  <!-- Clean large sub-label (28px -> ~12px on 375px mobile, crisp & readable) -->
  <text x="2" y="222" font-family="{FONT_DISPLAY}" font-size="26" font-weight="500" letter-spacing="-0.3" fill="{t['ink_mid']}">Web Tools &amp; Image Algorithms</text>

  <!-- Right: Pure Flat Geometric Composition (transparent canvas, zero borders) -->
  <g>
    {''.join(bars)}
    {''.join(grid_rects)}
    <!-- Horizontal baseline -->
    <rect x="492" y="232" width="380" height="2" fill="{t['line']}"/>
    <!-- Pure flat stepped signal path -->
    <path d="{poly}" fill="none" stroke="{t['ink']}" stroke-width="3" stroke-linecap="square" stroke-linejoin="miter"/>
    <path d="{poly}" fill="none" stroke="{t['accent']}" stroke-width="3" stroke-linecap="square" stroke-dasharray="68 520">
      <animate attributeName="stroke-dashoffset" values="588;0" dur="4.2s" repeatCount="indefinite"/>
    </path>
    <!-- Single solid anchor square -->
    <rect x="618" y="58" width="12" height="12" fill="{t['accent']}"/>
  </g>
</svg>
'''


def build_lang_bar(theme: str, langs: list) -> str:
    """
    Borderless, strictly flat horizontal language proportion strip (880 x 12).
    No text inside SVG so mobile rendering stays sharp; text labels live in native Markdown below.
    """
    t = THEMES[theme]
    total = sum(sz for _, sz in langs) or 1
    rects = []
    cur_x = 0.0
    gap = 4.0
    usable = 880.0 - gap * max(0, len(langs) - 1)
    for idx, (_, sz) in enumerate(langs):
        w = max(8.0, (sz / total) * usable)
        if idx == len(langs) - 1:
            w = max(4.0, 880.0 - cur_x)
        col = t["lang"][min(idx, len(t["lang"]) - 1)]
        rects.append(f'<rect x="{cur_x:.1f}" y="0" width="{w:.1f}" height="10" fill="{col}"/>')
        cur_x += w + gap

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="10" viewBox="0 0 880 10" role="img" aria-label="Language distribution bar">
  {''.join(rects)}
</svg>
'''


def build_contrib_grid(theme: str, weeks: list) -> str:
    """
    Borderless, transparent 26-week flat contribution grid (880 x 214).
    Large 26x26px flat squares with 8px gap -> crisp 11px+ squares even on 375px mobile!
    Zero small text inside SVG.
    """
    t = THEMES[theme]
    recent = weeks[-26:]
    cell = 26
    gap = 8
    # 26 * 26 + 25 * 8 = 676 + 200 = 876px (centered in 880 -> offset 2px)
    # 7 * 26 + 6 * 8 = 182 + 48 = 230px
    ox = 2
    oy = 0
    max_cnt = max((d["contributionCount"] for w in recent for d in w["contributionDays"]), default=1) or 1
    cells = []
    for wi, week in enumerate(recent):
        for di, day in enumerate(week["contributionDays"]):
            cnt = day["contributionCount"]
            if cnt == 0:
                lvl = 0
            else:
                ratio = cnt / max_cnt
                lvl = 1 if ratio <= 0.25 else (2 if ratio <= 0.5 else (3 if ratio <= 0.75 else 4))
            x = ox + wi * (cell + gap)
            y = oy + di * (cell + gap)
            cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{t["heat"][lvl]}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="230" viewBox="0 0 880 230" role="img" aria-label="26-week contribution activity matrix">
  {''.join(cells)}
</svg>
'''


def parse_stats(json_path: str) -> dict:
    with open(json_path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    u = raw["data"]["user"]
    repos = u["repositories"]["nodes"]
    lang_counter = collections.Counter()
    stars_by_repo = {}
    for r in repos:
        stars_by_repo[r["name"]] = r["stargazerCount"]
        for edge in r["languages"]["edges"]:
            lang_counter[edge["node"]["name"]] += edge["size"]

    top_langs = lang_counter.most_common(5)
    other_size = sum(v for _, v in lang_counter.most_common()[5:])
    if other_size > 0:
        top_langs.append(("Other", other_size))

    cc = u["contributionsCollection"]
    cal = cc["contributionCalendar"]
    total_lang_bytes = sum(sz for _, sz in top_langs) or 1
    lang_summary = " · ".join(f"**{name}** {sz / total_lang_bytes * 100:.1f}%" for name, sz in top_langs)

    weeks = cal["weeks"]
    recent_26 = weeks[-26:]
    date_start = recent_26[0]["contributionDays"][0]["date"] if recent_26 and recent_26[0]["contributionDays"] else ""
    date_end = recent_26[-1]["contributionDays"][-1]["date"] if recent_26 and recent_26[-1]["contributionDays"] else ""

    return {
        "public_repos": u["repositories"]["totalCount"],
        "total_stars": sum(r["stargazerCount"] for r in repos),
        "calc_stars": stars_by_repo.get("Ace-Racer-Calc", 3),
        "wm_stars": stars_by_repo.get("blind-watermark-app", 3),
        "total_contributions": cal["totalContributions"],
        "commits_1y": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "languages": top_langs,
        "lang_summary": lang_summary,
        "weeks": weeks,
        "date_start": date_start,
        "date_end": date_end,
    }


def update_readme_telemetry(stats: dict):
    if not os.path.exists(README_PATH):
        return
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    block = (
        f"<!-- TELEMETRY:START -->\n"
        f"年度贡献 **{stats['total_contributions']:,}** &nbsp;·&nbsp; "
        f"代码提交 **{stats['commits_1y']:,}** &nbsp;·&nbsp; "
        f"公开仓库 **{stats['public_repos']}** &nbsp;·&nbsp; "
        f"获星 **{stats['total_stars']}**\n\n"
        f"{stats['lang_summary']}\n\n"
        f"<p>\n"
        f"  <picture>\n"
        f"    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/lang-bar-dark.svg\">\n"
        f"    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/lang-bar-light.svg\">\n"
        f"    <img alt=\"语言占比\" src=\"./assets/lang-bar-dark.svg\" width=\"100%\">\n"
        f"  </picture>\n"
        f"</p>\n\n"
        f"<p>\n"
        f"  <picture>\n"
        f"    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/contrib-dark.svg\">\n"
        f"    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/contrib-light.svg\">\n"
        f"    <img alt=\"近半年贡献方阵\" src=\"./assets/contrib-dark.svg\" width=\"100%\">\n"
        f"  </picture>\n"
        f"</p>\n\n"
        f"<sub>近 26 周活跃方阵（{stats['date_start']} 至 {stats['date_end']}）</sub>\n"
        f"<!-- TELEMETRY:END -->"
    )

    new_content = re.sub(
        r"<!-- TELEMETRY:START -->.*?<!-- TELEMETRY:END -->",
        block,
        content,
        flags=re.DOTALL,
    )
    new_content = re.sub(
        r"<!-- CALC_STARS -->.*?<!-- /CALC_STARS -->",
        f"<!-- CALC_STARS -->★ {stats['calc_stars']}<!-- /CALC_STARS -->",
        new_content,
    )
    new_content = re.sub(
        r"<!-- WM_STARS -->.*?<!-- /WM_STARS -->",
        f"<!-- WM_STARS -->★ {stats['wm_stars']}<!-- /WM_STARS -->",
        new_content,
    )
    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(new_content)


def main():
    json_path = sys.argv[1] if len(sys.argv) > 1 else r"E:\WorkSpace\.agent_tmp\gh_stats.json"
    stats = parse_stats(json_path)
    for theme in ("dark", "light"):
        with open(os.path.join(OUT_DIR, f"hero-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_hero(theme))
        with open(os.path.join(OUT_DIR, f"lang-bar-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_lang_bar(theme, stats["languages"]))
        with open(os.path.join(OUT_DIR, f"contrib-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_contrib_grid(theme, stats["weeks"]))
    update_readme_telemetry(stats)
    print("Generated flat borderless assets and updated README.")


if __name__ == "__main__":
    main()
