import collections
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "assets")
README_PATH = os.path.join(ROOT, "README.md")
os.makedirs(OUT_DIR, exist_ok=True)

THEMES = {
    "dark": {
        "surface": "#161B22",
        "surface_alt": "#1D2430",
        "surface_deep": "#10141B",
        "ink": "#F0F6FC",
        "ink_sub": "#9CA6B2",
        "ink_muted": "#6E7681",
        "brand": "#2F6BFF",
        "brand_mid": "#2353CC",
        "brand_alt": "#193B94",
        "brand_ink": "#FFFFFF",
        "pill": "#222936",
        "heat": ["#161B22", "#1B2E59", "#244799", "#2A5AD4", "#2F6BFF"],
        "lang": ["#2F6BFF", "#E6EDF3", "#8B949E", "#586069", "#3B434E", "#262C36"],
    },
    "light": {
        "surface": "#F3F5F8",
        "surface_alt": "#E9EDF3",
        "surface_deep": "#161B24",
        "ink": "#14181F",
        "ink_sub": "#4E5764",
        "ink_muted": "#6B7280",
        "brand": "#2558E6",
        "brand_mid": "#1D47BF",
        "brand_alt": "#153694",
        "brand_ink": "#FFFFFF",
        "pill": "#E2E7F0",
        "heat": ["#ECEFF4", "#C3D4FC", "#8AA8F8", "#507BF0", "#2558E6"],
        "lang": ["#2558E6", "#14181F", "#64748B", "#94A3B8", "#CBD5E1", "#E2E8F0"],
    },
}

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_hero(theme: str) -> str:
    """
    Pure flat, zero-border, zero-gradient color-block poster (680 x 300).
    Rich kinetic flat geometric art on the right + bold readable typography on the left.
    """
    t = THEMES[theme]
    # Rich kinetic geometric composition on right block (x=416..680, w=264, h=300)
    # Center of orbital geometric dial: (548, 132)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="300" viewBox="0 0 680 300" role="img" aria-label="VanemKrAu">
  <defs>
    <clipPath id="hero-clip-{theme}">
      <rect width="680" height="300" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#hero-clip-{theme})">
    <!-- Left flat matte surface -->
    <rect x="0" y="0" width="416" height="300" fill="{t['surface']}"/>
    <!-- Right flat brand block -->
    <rect x="416" y="0" width="264" height="300" fill="{t['brand']}"/>

    <!-- Left Typography & Flat Spec Pills -->
    <text x="34" y="96" font-family="{FONT_SANS}" font-size="58" font-weight="800" letter-spacing="-2.4" fill="{t['ink']}">VanemKrAu</text>
    <rect x="36" y="118" width="54" height="6" fill="{t['brand']}"/>
    <text x="34" y="164" font-family="{FONT_SANS}" font-size="22" font-weight="600" fill="{t['ink']}">做自己能完全掌控的软件</text>
    <text x="34" y="198" font-family="{FONT_SANS}" font-size="16.5" font-weight="500" fill="{t['ink_sub']}">Web Telemetry · Image Forensics · Desktop</text>

    <!-- Bottom flat tag pills inside Hero -->
    <g transform="translate(34, 228)" font-family="{FONT_SANS}" font-size="14.5" font-weight="600">
      <rect width="146" height="34" rx="8" fill="{t['pill']}"/>
      <text x="73" y="22.5" text-anchor="middle" fill="{t['ink']}">aceracercalc.top</text>

      <g transform="translate(156, 0)">
        <rect width="112" height="34" rx="8" fill="{t['pill']}"/>
        <text x="56" y="22.5" text-anchor="middle" fill="{t['ink']}">DWT + WAM</text>
      </g>

      <g transform="translate(278, 0)">
        <rect width="74" height="34" rx="8" fill="{t['brand']}"/>
        <text x="37" y="22.5" text-anchor="middle" fill="{t['brand_ink']}">C++</text>
      </g>
    </g>

    <!-- Right Rich Kinetic Flat Geometric Artwork (zero borders/shadows) -->
    <!-- Background stepped diagonal planes -->
    <polygon points="416,220 680,150 680,300 416,300" fill="{t['brand_mid']}"/>
    <polygon points="480,300 680,210 680,300" fill="{t['brand_alt']}"/>

    <!-- Rotating flat Bauhaus geometric sectors -->
    <g transform="translate(548, 128)">
      <!-- Outer flat disc -->
      <circle cx="0" cy="0" r="82" fill="{t['brand_alt']}"/>
      <!-- Rotating quadrant wedges -->
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="22s" repeatCount="indefinite"/>
        <path d="M0,0 L82,0 A82,82 0 0,1 0,82 Z" fill="{t['brand_ink']}"/>
        <path d="M0,0 L-82,0 A82,82 0 0,1 0,-82 Z" fill="{t['brand_mid']}"/>
      </g>
      <!-- Inner counter-rotating ring cutout & core -->
      <circle cx="0" cy="0" r="44" fill="{t['brand']}"/>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="14s" repeatCount="indefinite"/>
        <rect x="-18" y="-18" width="36" height="36" fill="{t['brand_ink']}"/>
      </g>
      <circle cx="0" cy="0" r="9" fill="{t['brand']}"/>
    </g>

    <!-- Flat equalizer / velocity bars along lower right -->
    <g transform="translate(450, 236)" fill="{t['brand_ink']}">
      <rect x="0" y="18" width="18" height="22" opacity="0.45"/>
      <rect x="26" y="8" width="18" height="32" opacity="0.7"/>
      <rect x="52" y="0" width="18" height="40">
        <animate attributeName="height" values="40;22;40" dur="2.6s" repeatCount="indefinite"/>
        <animate attributeName="y" values="0;18;0" dur="2.6s" repeatCount="indefinite"/>
      </rect>
      <rect x="78" y="12" width="18" height="28" opacity="0.85"/>
      <rect x="104" y="22" width="18" height="18" opacity="0.5"/>
      <rect x="130" y="4" width="66" height="36" opacity="0.95"/>
      <rect x="142" y="14" width="42" height="16" fill="{t['brand']}"/>
    </g>
  </g>
</svg>
'''


def build_project_calc(theme: str, stars: int) -> str:
    """
    Full-width pure flat borderless card with rich kinetic dual-track art (680 x 212).
    """
    t = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="212" viewBox="0 0 680 212" role="img" aria-label="Ace-Racer-Calc">
  <defs>
    <clipPath id="calc-clip-{theme}">
      <rect width="680" height="212" rx="14"/>
    </clipPath>
    <clipPath id="calc-left-{theme}">
      <rect x="0" y="0" width="188" height="212"/>
    </clipPath>
  </defs>

  <g clip-path="url(#calc-clip-{theme})">
    <!-- Left Rich Brand Art Block -->
    <g clip-path="url(#calc-left-{theme})">
      <rect x="0" y="0" width="188" height="212" fill="{t['brand']}"/>
      <!-- Diagonal flat geometric speed bands -->
      <polygon points="-20,212 96,0 148,0 32,212" fill="{t['brand_mid']}"/>
      <polygon points="88,212 188,28 188,120 138,212" fill="{t['brand_alt']}"/>

      <!-- Dual-Track Animated Chevrons -->
      <g transform="translate(36, 62)" fill="{t['brand_ink']}">
        <polygon points="0,0 26,0 50,44 26,88 0,88 24,44"/>
        <polygon points="36,0 62,0 86,44 62,88 36,88 60,44" opacity="0.6">
          <animate attributeName="opacity" values="0.35;0.95;0.35" dur="2.4s" repeatCount="indefinite"/>
        </polygon>
        <polygon points="72,0 98,0 122,44 98,88 72,88 96,44" opacity="0.3">
          <animate attributeName="opacity" values="0.2;0.75;0.2" dur="2.4s" begin="0.4s" repeatCount="indefinite"/>
        </polygon>
      </g>

      <!-- Clean flat corner badge -->
      <rect x="20" y="20" width="54" height="24" rx="6" fill="{t['brand_alt']}"/>
      <text x="47" y="36" text-anchor="middle" font-family="{FONT_SANS}" font-size="12" font-weight="700" fill="{t['brand_ink']}">WEB</text>
    </g>

    <!-- Right Flat Matte Surface -->
    <rect x="188" y="0" width="492" height="212" fill="{t['surface']}"/>

    <!-- Title & Stars -->
    <text x="218" y="54" font-family="{FONT_SANS}" font-size="32" font-weight="800" letter-spacing="-0.8" fill="{t['ink']}">Ace-Racer-Calc</text>
    <g transform="translate(588, 28)">
      <rect width="66" height="32" rx="8" fill="{t['pill']}"/>
      <text x="33" y="21.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="{t['brand']}">★ {stars}</text>
    </g>

    <!-- Two crisp readable lines -->
    <text x="218" y="92" font-family="{FONT_SANS}" font-size="19.5" font-weight="500" fill="{t['ink']}">《王牌竞速》双轨大招能量与芯片测算网站</text>
    <text x="218" y="122" font-family="{FONT_SANS}" font-size="17" font-weight="400" fill="{t['ink_sub']}">首发一大与无限循环并行 · 六种氮气与赋能模拟</text>

    <!-- Bottom Flat Elements: Action Pill + Stack Pills + Flat Energy Bars -->
    <g transform="translate(218, 148)" font-family="{FONT_SANS}" font-size="16" font-weight="600">
      <rect width="176" height="38" rx="8" fill="{t['brand']}"/>
      <text x="88" y="24.5" text-anchor="middle" fill="{t['brand_ink']}">aceracercalc.top</text>

      <g transform="translate(186, 0)">
        <rect width="114" height="38" rx="8" fill="{t['pill']}"/>
        <text x="57" y="24.5" text-anchor="middle" fill="{t['ink']}">JavaScript</text>
      </g>

      <!-- Mini flat energy step bars -->
      <g transform="translate(362, 6)">
        <rect x="0" y="18" width="10" height="10" rx="2" fill="{t['pill']}"/>
        <rect x="14" y="14" width="10" height="14" rx="2" fill="{t['pill']}"/>
        <rect x="28" y="9" width="10" height="19" rx="2" fill="{t['brand']}" opacity="0.55"/>
        <rect x="42" y="4" width="10" height="24" rx="2" fill="{t['brand']}" opacity="0.8"/>
        <rect x="56" y="0" width="10" height="28" rx="2" fill="{t['brand']}"/>
      </g>
    </g>
  </g>
</svg>
'''


def build_project_watermark(theme: str, stars: int) -> str:
    """
    Full-width pure flat borderless card with rich 5x5 DWT-WAM matrix art (680 x 212).
    """
    t = THEMES[theme]
    left_bg = t["surface_deep"]

    # 5x5 frequency matrix pattern on left block
    pattern = [
        [2, 2, 1, 0, 1],
        [2, 2, 0, 1, 0],
        [1, 0, 3, 1, 2],
        [0, 1, 1, 3, 0],
        [1, 0, 2, 0, 1],
    ]
    cells = []
    for r in range(5):
        for c in range(5):
            v = pattern[r][c]
            cx = 30 + c * 26
            cy = 56 + r * 26
            if v == 2:
                col = t["brand"]
                op = "1"
            elif v == 3:
                col = "#FFFFFF"
                op = "0.95"
            elif v == 1:
                col = "#FFFFFF"
                op = "0.22"
            else:
                col = "#FFFFFF"
                op = "0.07"
            anim = (
                '<animate attributeName="opacity" values="0.95;0.35;0.95" dur="3s" repeatCount="indefinite"/>'
                if v == 3
                else ""
            )
            cells.append(f'<rect x="{cx}" y="{cy}" width="20" height="20" rx="3" fill="{col}" opacity="{op}">{anim}</rect>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="212" viewBox="0 0 680 212" role="img" aria-label="blind-watermark-app">
  <defs>
    <clipPath id="wm-clip-{theme}">
      <rect width="680" height="212" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#wm-clip-{theme})">
    <!-- Left Deep Contrast Block -->
    <rect x="0" y="0" width="188" height="212" fill="{left_bg}"/>
    <!-- Top corner geometric accent slice -->
    <polygon points="128,0 188,0 188,60" fill="{t['brand']}" opacity="0.25"/>
    {''.join(cells)}
    <rect x="20" y="20" width="76" height="24" rx="6" fill="#FFFFFF" opacity="0.12"/>
    <text x="58" y="36" text-anchor="middle" font-family="{FONT_SANS}" font-size="12" font-weight="700" fill="#FFFFFF">ANDROID</text>

    <!-- Right Flat Matte Surface -->
    <rect x="188" y="0" width="492" height="212" fill="{t['surface']}"/>

    <!-- Title & Stars -->
    <text x="218" y="54" font-family="{FONT_SANS}" font-size="32" font-weight="800" letter-spacing="-0.8" fill="{t['ink']}">blind-watermark-app</text>
    <g transform="translate(588, 28)">
      <rect width="66" height="32" rx="8" fill="{t['pill']}"/>
      <text x="33" y="21.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="{t['brand']}">★ {stars}</text>
    </g>

    <!-- Two crisp readable lines -->
    <text x="218" y="92" font-family="{FONT_SANS}" font-size="19.5" font-weight="500" fill="{t['ink']}">离线图片盲水印安卓端 · 免原图即可精准提取</text>
    <text x="218" y="122" font-family="{FONT_SANS}" font-size="17" font-weight="400" fill="{t['ink_sub']}">DWT-DCT-SVD + WAM 双引擎 · 零参数自动识别</text>

    <!-- Bottom Flat Elements -->
    <g transform="translate(218, 148)" font-family="{FONT_SANS}" font-size="16" font-weight="600">
      <rect width="144" height="38" rx="8" fill="{t['brand']}"/>
      <text x="72" y="24.5" text-anchor="middle" fill="{t['brand_ink']}">DWT + WAM</text>

      <g transform="translate(154, 0)">
        <rect width="176" height="38" rx="8" fill="{t['pill']}"/>
        <text x="88" y="24.5" text-anchor="middle" fill="{t['ink']}">Flutter · C++ FFI</text>
      </g>

      <!-- Mini flat 2x2 subband squares -->
      <g transform="translate(396, 5)">
        <rect x="0" y="0" width="12" height="12" rx="2" fill="{t['brand']}"/>
        <rect x="16" y="0" width="12" height="12" rx="2" fill="{t['pill']}"/>
        <rect x="0" y="16" width="12" height="12" rx="2" fill="{t['pill']}"/>
        <rect x="16" y="16" width="12" height="12" rx="2" fill="{t['brand']}" opacity="0.6"/>
      </g>
    </g>
  </g>
</svg>
'''


def build_stats_strip(theme: str, stats: dict) -> str:
    t = THEMES[theme]
    tiles = [
        ("年度贡献", f"{stats['total_contributions']:,}", True),
        ("代码提交", f"{stats['commits_1y']:,}", False),
        ("公开仓库", f"{stats['public_repos']}", False),
        ("公开获星", f"{stats['total_stars']}", False),
    ]
    w = 161
    gap = 12
    blocks = []
    for i, (label, val, hi) in enumerate(tiles):
        x = i * (w + gap)
        bg = t["brand"] if hi else t["surface"]
        num_col = t["brand_ink"] if hi else t["ink"]
        lbl_col = t["brand_ink"] if hi else t["ink_sub"]
        lbl_op = "0.9" if hi else "1"
        blocks.append(
            f'<g transform="translate({x}, 0)">'
            f'<rect width="{w}" height="118" rx="12" fill="{bg}"/>'
            f'<text x="18" y="38" font-family="{FONT_SANS}" font-size="20" font-weight="600" fill="{lbl_col}" opacity="{lbl_op}">{esc(label)}</text>'
            f'<text x="18" y="90" font-family="{FONT_SANS}" font-size="38" font-weight="800" letter-spacing="-1" fill="{num_col}">{esc(val)}</text>'
            f'</g>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="118" viewBox="0 0 680 118" role="img" aria-label="GitHub Stats">
  {''.join(blocks)}
</svg>
'''


def build_lang_bar(theme: str, langs: list) -> str:
    t = THEMES[theme]
    total = sum(sz for _, sz in langs) or 1
    rects = []
    cur_x = 0.0
    gap = 4.0
    usable = 680.0 - gap * max(0, len(langs) - 1)
    for idx, (_, sz) in enumerate(langs):
        w = max(8.0, (sz / total) * usable)
        if idx == len(langs) - 1:
            w = max(4.0, 680.0 - cur_x)
        col = t["lang"][min(idx, len(t["lang"]) - 1)]
        rects.append(f'<rect x="{cur_x:.1f}" y="0" width="{w:.1f}" height="12" rx="3" fill="{col}"/>')
        cur_x += w + gap

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="12" viewBox="0 0 680 12" role="img" aria-label="Language allocation">
  {''.join(rects)}
</svg>
'''


def build_contrib_grid(theme: str, weeks: list) -> str:
    t = THEMES[theme]
    recent = weeks[-20:]
    cell = 28
    gap = 6
    ox = 3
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
            y = di * (cell + gap)
            cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{t["heat"][lvl]}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="232" viewBox="0 0 680 232" role="img" aria-label="20-week contribution matrix">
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
    recent_20 = weeks[-20:]
    date_start = recent_20[0]["contributionDays"][0]["date"] if recent_20 and recent_20[0]["contributionDays"] else ""
    date_end = recent_20[-1]["contributionDays"][-1]["date"] if recent_20 and recent_20[-1]["contributionDays"] else ""

    return {
        "public_repos": u["repositories"]["totalCount"],
        "total_stars": sum(r["stargazerCount"] for r in repos),
        "calc_stars": stars_by_repo.get("Ace-Racer-Calc", 3),
        "wm_stars": stars_by_repo.get("blind-watermark-app", 3),
        "total_contributions": cal["totalContributions"],
        "commits_1y": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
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
        f"<p align=\"center\">\n"
        f"  <picture>\n"
        f"    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/stats-dark.svg\">\n"
        f"    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/stats-light.svg\">\n"
        f"    <img alt=\"GitHub Stats\" src=\"./assets/stats-dark.svg\" width=\"680\">\n"
        f"  </picture>\n"
        f"</p>\n\n"
        f"<p align=\"center\">\n"
        f"  {stats['lang_summary']}\n"
        f"</p>\n\n"
        f"<p align=\"center\">\n"
        f"  <picture>\n"
        f"    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/lang-bar-dark.svg\">\n"
        f"    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/lang-bar-light.svg\">\n"
        f"    <img alt=\"语言占比\" src=\"./assets/lang-bar-dark.svg\" width=\"680\">\n"
        f"  </picture>\n"
        f"</p>\n\n"
        f"<p align=\"center\">\n"
        f"  <picture>\n"
        f"    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/contrib-dark.svg\">\n"
        f"    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/contrib-light.svg\">\n"
        f"    <img alt=\"近 20 周贡献方阵\" src=\"./assets/contrib-dark.svg\" width=\"680\">\n"
        f"  </picture>\n"
        f"</p>\n\n"
        f"<p align=\"center\"><sub>近 20 周贡献方阵（{stats['date_start']} 至 {stats['date_end']}）</sub></p>\n"
        f"<!-- TELEMETRY:END -->"
    )

    new_content = re.sub(
        r"<!-- TELEMETRY:START -->.*?<!-- TELEMETRY:END -->",
        block,
        content,
        flags=re.DOTALL,
    )
    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(new_content)


def main():
    json_path = sys.argv[1] if len(sys.argv) > 1 else r"E:\WorkSpace\.agent_tmp\gh_stats_v4.json"
    stats = parse_stats(json_path)
    for theme in ("dark", "light"):
        with open(os.path.join(OUT_DIR, f"hero-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_hero(theme))
        with open(os.path.join(OUT_DIR, f"card-calc-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_project_calc(theme, stats["calc_stars"]))
        with open(os.path.join(OUT_DIR, f"card-watermark-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_project_watermark(theme, stats["wm_stars"]))
        with open(os.path.join(OUT_DIR, f"stats-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_stats_strip(theme, stats))
        with open(os.path.join(OUT_DIR, f"lang-bar-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_lang_bar(theme, stats["languages"]))
        with open(os.path.join(OUT_DIR, f"contrib-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_contrib_grid(theme, stats["weeks"]))
    update_readme_telemetry(stats)
    print("Generated upgraded v4.1 flat rich SVGs.")


if __name__ == "__main__":
    main()
