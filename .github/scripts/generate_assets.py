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
        "heat": ["#1E2530", "#1B2E59", "#244799", "#2A5AD4", "#2F6BFF"],
        "lang": ["#2F6BFF", "#E6EDF3", "#8B949E", "#586069", "#3B434E", "#2C333D"],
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
        "heat": ["#E2E6ED", "#C3D4FC", "#8AA8F8", "#507BF0", "#2558E6"],
        "lang": ["#2558E6", "#14181F", "#64748B", "#94A3B8", "#CBD5E1", "#D8DEE6"],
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
    t = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="300" viewBox="0 0 680 300" role="img" aria-label="VanemKrAu">
  <defs>
    <clipPath id="hero-clip-{theme}">
      <rect width="680" height="300" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#hero-clip-{theme})">
    <rect x="0" y="0" width="416" height="300" fill="{t['surface']}"/>
    <rect x="416" y="0" width="264" height="300" fill="{t['brand']}"/>

    <text x="34" y="96" font-family="{FONT_SANS}" font-size="58" font-weight="800" letter-spacing="-2.4" fill="{t['ink']}">VanemKrAu</text>
    <rect x="36" y="118" width="54" height="6" fill="{t['brand']}"/>
    <text x="34" y="164" font-family="{FONT_SANS}" font-size="22" font-weight="600" fill="{t['ink']}">做自己能完全掌控的软件</text>
    <text x="34" y="198" font-family="{FONT_SANS}" font-size="16.5" font-weight="500" fill="{t['ink_sub']}">Web Telemetry · Image Forensics · Desktop</text>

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

    <polygon points="416,220 680,150 680,300 416,300" fill="{t['brand_mid']}"/>
    <polygon points="480,300 680,210 680,300" fill="{t['brand_alt']}"/>

    <g transform="translate(548, 128)">
      <circle cx="0" cy="0" r="82" fill="{t['brand_alt']}"/>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="22s" repeatCount="indefinite"/>
        <path d="M0,0 L82,0 A82,82 0 0,1 0,82 Z" fill="{t['brand_ink']}"/>
        <path d="M0,0 L-82,0 A82,82 0 0,1 0,-82 Z" fill="{t['brand_mid']}"/>
      </g>
      <circle cx="0" cy="0" r="44" fill="{t['brand']}"/>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="14s" repeatCount="indefinite"/>
        <rect x="-18" y="-18" width="36" height="36" fill="{t['brand_ink']}"/>
      </g>
      <circle cx="0" cy="0" r="9" fill="{t['brand']}"/>
    </g>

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
    <g clip-path="url(#calc-left-{theme})">
      <rect x="0" y="0" width="188" height="212" fill="{t['brand']}"/>
      <polygon points="-20,212 96,0 148,0 32,212" fill="{t['brand_mid']}"/>
      <polygon points="88,212 188,28 188,120 138,212" fill="{t['brand_alt']}"/>

      <g transform="translate(36, 62)" fill="{t['brand_ink']}">
        <polygon points="0,0 26,0 50,44 26,88 0,88 24,44"/>
        <polygon points="36,0 62,0 86,44 62,88 36,88 60,44" opacity="0.6">
          <animate attributeName="opacity" values="0.35;0.95;0.35" dur="2.4s" repeatCount="indefinite"/>
        </polygon>
        <polygon points="72,0 98,0 122,44 98,88 72,88 96,44" opacity="0.3">
          <animate attributeName="opacity" values="0.2;0.75;0.2" dur="2.4s" begin="0.4s" repeatCount="indefinite"/>
        </polygon>
      </g>

      <rect x="20" y="20" width="54" height="24" rx="6" fill="{t['brand_alt']}"/>
      <text x="47" y="36" text-anchor="middle" font-family="{FONT_SANS}" font-size="12" font-weight="700" fill="{t['brand_ink']}">WEB</text>
    </g>

    <rect x="188" y="0" width="492" height="212" fill="{t['surface']}"/>

    <text x="218" y="54" font-family="{FONT_SANS}" font-size="32" font-weight="800" letter-spacing="-0.8" fill="{t['ink']}">Ace-Racer-Calc</text>
    <g transform="translate(588, 28)">
      <rect width="66" height="32" rx="8" fill="{t['pill']}"/>
      <text x="33" y="21.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="{t['brand']}">★ {stars}</text>
    </g>

    <text x="218" y="92" font-family="{FONT_SANS}" font-size="19.5" font-weight="500" fill="{t['ink']}">《王牌竞速》双轨大招能量与芯片测算网站</text>
    <text x="218" y="122" font-family="{FONT_SANS}" font-size="17" font-weight="400" fill="{t['ink_sub']}">首发一大与无限循环并行 · 六种氮气与赋能模拟</text>

    <g transform="translate(218, 148)" font-family="{FONT_SANS}" font-size="16" font-weight="600">
      <rect width="176" height="38" rx="8" fill="{t['brand']}"/>
      <text x="88" y="24.5" text-anchor="middle" fill="{t['brand_ink']}">aceracercalc.top</text>

      <g transform="translate(186, 0)">
        <rect width="114" height="38" rx="8" fill="{t['pill']}"/>
        <text x="57" y="24.5" text-anchor="middle" fill="{t['ink']}">JavaScript</text>
      </g>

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
    t = THEMES[theme]
    left_bg = t["surface_deep"]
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
                col, op = t["brand"], "1"
            elif v == 3:
                col, op = "#FFFFFF", "0.95"
            elif v == 1:
                col, op = "#FFFFFF", "0.22"
            else:
                col, op = "#FFFFFF", "0.07"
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
    <rect x="0" y="0" width="188" height="212" fill="{left_bg}"/>
    <polygon points="128,0 188,0 188,60" fill="{t['brand']}" opacity="0.25"/>
    {''.join(cells)}
    <rect x="20" y="20" width="76" height="24" rx="6" fill="#FFFFFF" opacity="0.12"/>
    <text x="58" y="36" text-anchor="middle" font-family="{FONT_SANS}" font-size="12" font-weight="700" fill="#FFFFFF">ANDROID</text>

    <rect x="188" y="0" width="492" height="212" fill="{t['surface']}"/>

    <text x="218" y="54" font-family="{FONT_SANS}" font-size="32" font-weight="800" letter-spacing="-0.8" fill="{t['ink']}">blind-watermark-app</text>
    <g transform="translate(588, 28)">
      <rect width="66" height="32" rx="8" fill="{t['pill']}"/>
      <text x="33" y="21.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="{t['brand']}">★ {stars}</text>
    </g>

    <text x="218" y="92" font-family="{FONT_SANS}" font-size="19.5" font-weight="500" fill="{t['ink']}">离线图片盲水印安卓端 · 免原图即可精准提取</text>
    <text x="218" y="122" font-family="{FONT_SANS}" font-size="17" font-weight="400" fill="{t['ink_sub']}">DWT-DCT-SVD + WAM 双引擎 · 零参数自动识别</text>

    <g transform="translate(218, 148)" font-family="{FONT_SANS}" font-size="16" font-weight="600">
      <rect width="144" height="38" rx="8" fill="{t['brand']}"/>
      <text x="72" y="24.5" text-anchor="middle" fill="{t['brand_ink']}">DWT + WAM</text>

      <g transform="translate(154, 0)">
        <rect width="176" height="38" rx="8" fill="{t['pill']}"/>
        <text x="88" y="24.5" text-anchor="middle" fill="{t['ink']}">Flutter · C++ FFI</text>
      </g>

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


def build_stack_badges(theme: str) -> str:
    """
    8 flat, borderless tech-stack icon badges in a 4x2 grid (680 x 124).
    Each tile: 161 x 56 (12px gap -> 4*161 + 3*12 = 680), matching the 4-tile stats grid above/below!
    Custom flat vector glyph on left + bold 17px label on right.
    """
    t = THEMES[theme]
    # (name, icon_bg, glyph_svg_in_28x28)
    items = [
        (
            "JavaScript",
            t["brand"],
            f'<text x="14" y="20" text-anchor="middle" font-family="{FONT_SANS}" font-size="13" font-weight="800" fill="{t["brand_ink"]}">JS</text>',
        ),
        (
            "HTML5",
            t["pill"],
            f'<polygon points="6,5 22,5 20.5,20 14,23 7.5,20" fill="{t["ink"]}"/>'
            f'<polygon points="10,9 18,9 17.5,13 12,13 12.2,16 17.2,16 16.8,19 14,20 11.2,19" fill="{t["pill"]}"/>',
        ),
        (
            "Flutter",
            t["brand"],
            f'<polygon points="15,4 6,13 9,16 21,4" fill="{t["brand_ink"]}"/>'
            f'<polygon points="15,13 10.5,17.5 15,22 21,22 16.5,17.5 21,13" fill="{t["brand_ink"]}" opacity="0.75"/>',
        ),
        (
            "Dart",
            t["pill"],
            f'<polygon points="7,8 17,4 24,11 24,22 14,22 7,15" fill="{t["ink"]}"/>'
            f'<polygon points="7,8 17,4 17,15" fill="{t["brand"]}"/>',
        ),
        (
            "C++20",
            t["pill"],
            f'<polygon points="14,3 23.5,8.5 23.5,19.5 14,25 4.5,19.5 4.5,8.5" fill="{t["ink"]}"/>'
            f'<text x="14" y="17.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.5" font-weight="800" fill="{t["pill"]}">C++</text>',
        ),
        (
            "Python",
            t["brand"],
            f'<rect x="6" y="5" width="11" height="9" rx="3" fill="{t["brand_ink"]}"/>'
            f'<rect x="11" y="14" width="11" height="9" rx="3" fill="{t["brand_ink"]}" opacity="0.65"/>',
        ),
        (
            "Direct3D",
            t["pill"],
            f'<polygon points="14,4 23,9 14,14 5,9" fill="{t["brand"]}"/>'
            f'<polygon points="5,11 13,15.5 13,24 5,19.5" fill="{t["ink"]}" opacity="0.8"/>'
            f'<polygon points="23,11 15,15.5 15,24 23,19.5" fill="{t["ink"]}" opacity="0.45"/>',
        ),
        (
            "FFmpeg",
            t["pill"],
            f'<polyline points="5,20 11,8 17,20 23,8" fill="none" stroke="{t["brand"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
        ),
    ]

    w, h, gap = 161, 56, 12
    tiles = []
    for idx, (label, icon_bg, glyph) in enumerate(items):
        col = idx % 4
        row = idx // 4
        x = col * (w + gap)
        y = row * (h + gap)
        tiles.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect width="{w}" height="{h}" rx="12" fill="{t["surface"]}"/>'
            f'<g transform="translate(12, 14)">'
            f'<rect width="28" height="28" rx="7" fill="{icon_bg}"/>'
            f'{glyph}'
            f'</g>'
            f'<text x="50" y="34" font-family="{FONT_SANS}" font-size="17" font-weight="700" fill="{t["ink"]}">{esc(label)}</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="124" viewBox="0 0 680 124" role="img" aria-label="Tech Stack Badges">
  {''.join(tiles)}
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
    w, gap = 161, 12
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


def build_lang_panel(theme: str, langs: list) -> str:
    """
    Pure flat borderless language distribution card (680 x 148).
    Replaces raw Markdown text with color-matched flat language badges + proportion bar!
    """
    t = THEMES[theme]
    total = sum(sz for _, sz in langs) or 1
    bar_x, bar_y, bar_w = 24, 58, 632
    gap = 4.0
    usable = bar_w - gap * max(0, len(langs) - 1)
    rects = []
    badges = []
    cur_x = float(bar_x)

    for idx, (name, sz) in enumerate(langs):
        frac = sz / total
        w = max(8.0, frac * usable)
        if idx == len(langs) - 1:
            w = max(4.0, (bar_x + bar_w) - cur_x)
        col = t["lang"][min(idx, len(t["lang"]) - 1)]
        rects.append(f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{w:.1f}" height="12" rx="3" fill="{col}"/>')
        cur_x += w + gap

        bx = 24 + (idx % 3) * 214
        by = 92 + (idx // 3) * 32
        pct = frac * 100
        badges.append(
            f'<g transform="translate({bx}, {by})">'
            f'<rect x="0" y="0" width="14" height="14" rx="4" fill="{col}"/>'
            f'<text x="22" y="13" font-family="{FONT_SANS}" font-size="17" font-weight="700" fill="{t["ink"]}">'
            f'{esc(name)} <tspan font-weight="500" fill="{t["ink_sub"]}">{pct:.1f}%</tspan></text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="156" viewBox="0 0 680 156" role="img" aria-label="Language distribution">
  <rect width="680" height="156" rx="14" fill="{t['surface']}"/>
  <text x="24" y="38" font-family="{FONT_SANS}" font-size="19" font-weight="700" fill="{t['ink']}">语言构成</text>
  <text x="656" y="38" text-anchor="end" font-family="{FONT_SANS}" font-size="15" font-weight="500" fill="{t['ink_muted']}">公开原创仓库</text>
  {''.join(rects)}
  {''.join(badges)}
</svg>
'''


def build_contrib_panel(theme: str, weeks: list, date_start: str, date_end: str) -> str:
    """
    Pure flat borderless 20-week contribution card (680 x 292).
    """
    t = THEMES[theme]
    recent = weeks[-20:]
    cell = 26
    gap = 6
    ox = 23
    oy = 62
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
            cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{t["heat"][lvl]}"/>')

    legend = []
    for lvl in range(5):
        lx = 576 + lvl * 16
        legend.append(f'<rect x="{lx}" y="26" width="12" height="12" rx="3" fill="{t["heat"][lvl]}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="304" viewBox="0 0 680 304" role="img" aria-label="20-week contribution matrix">
  <rect width="680" height="304" rx="14" fill="{t['surface']}"/>
  <text x="24" y="38" font-family="{FONT_SANS}" font-size="19" font-weight="700" fill="{t['ink']}">近 20 周贡献</text>
  <text x="156" y="38" font-family="{FONT_SANS}" font-size="15" font-weight="500" fill="{t['ink_muted']}">{esc(date_start)} — {esc(date_end)}</text>
  {''.join(legend)}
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
        "weeks": weeks,
        "date_start": date_start,
        "date_end": date_end,
    }


def update_readme_telemetry():
    if not os.path.exists(README_PATH):
        return
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    block = (
        "<!-- TELEMETRY:START -->\n"
        "<p align=\"center\">\n"
        "  <picture>\n"
        "    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/stats-dark.svg\">\n"
        "    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/stats-light.svg\">\n"
        "    <img alt=\"GitHub Stats\" src=\"./assets/stats-dark.svg\" width=\"680\">\n"
        "  </picture>\n"
        "</p>\n\n"
        "<p align=\"center\">\n"
        "  <picture>\n"
        "    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/lang-dark.svg\">\n"
        "    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/lang-light.svg\">\n"
        "    <img alt=\"语言构成\" src=\"./assets/lang-dark.svg\" width=\"680\">\n"
        "  </picture>\n"
        "</p>\n\n"
        "<p align=\"center\">\n"
        "  <picture>\n"
        "    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/contrib-dark.svg\">\n"
        "    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/contrib-light.svg\">\n"
        "    <img alt=\"近 20 周贡献方阵\" src=\"./assets/contrib-dark.svg\" width=\"680\">\n"
        "  </picture>\n"
        "</p>\n"
        "<!-- TELEMETRY:END -->"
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
    json_path = sys.argv[1] if len(sys.argv) > 1 else r"E:\WorkSpace\.agent_tmp\gh_stats_v5.json"
    stats = parse_stats(json_path)
    for theme in ("dark", "light"):
        with open(os.path.join(OUT_DIR, f"hero-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_hero(theme))
        with open(os.path.join(OUT_DIR, f"card-calc-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_project_calc(theme, stats["calc_stars"]))
        with open(os.path.join(OUT_DIR, f"card-watermark-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_project_watermark(theme, stats["wm_stars"]))
        with open(os.path.join(OUT_DIR, f"stack-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_stack_badges(theme))
        with open(os.path.join(OUT_DIR, f"stats-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_stats_strip(theme, stats))
        with open(os.path.join(OUT_DIR, f"lang-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_lang_panel(theme, stats["languages"]))
        with open(os.path.join(OUT_DIR, f"contrib-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_contrib_panel(theme, stats["weeks"], stats["date_start"], stats["date_end"]))
    update_readme_telemetry()
    print("Generated v5 SVG badges and telemetry panels.")


if __name__ == "__main__":
    main()
