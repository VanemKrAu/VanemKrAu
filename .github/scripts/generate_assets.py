import collections
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import font_assets

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "assets", "geek")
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
        "stat_main": "#0D9488",
        "calc": "#7C3AED",
        "calc_mid": "#4F46E5",
        "calc_alt": "#2563EB",
        "wm": "#2F6BFF",
        "teal": "#38BDF8",
        "amber": "#FBBF24",
        "rose": "#FB7185",
        "pill": "#222936",
        "heat": ["#1E2530", "#0E4429", "#006D32", "#26A641", "#39D353"],
        "lang": ["#EA580C", "#EAB308", "#3B82F6", "#14B8A6", "#475569", "#F43F5E"],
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
        "stat_main": "#0F766E",
        "calc": "#6D28D9",
        "calc_mid": "#4338CA",
        "calc_alt": "#1D4ED8",
        "wm": "#2558E6",
        "teal": "#0284C7",
        "amber": "#D97706",
        "rose": "#E11D48",
        "pill": "#E2E7F0",
        "heat": ["#E2E6ED", "#9BE9A8", "#40C463", "#30A14E", "#216E39"],
        "lang": ["#EA580C", "#CA8A04", "#2563EB", "#0D9488", "#475569", "#E11D48"],
    },
}

LANG_COLORS = {
    "HTML": "#EA580C",
    "JavaScript": "#EAB308",
    "TypeScript": "#3B82F6",
    "Python": "#3B82F6",
    "Dart": "#14B8A6",
    "C++": "#475569",
    "C": "#64748B",
    "CSS": "#F43F5E",
    "Rust": "#D97706",
    "Shell": "#10B981",
    "Other": "#64748B",
}

FONT_SANS = font_assets.FONT_CJK
FONT_DISPLAY = font_assets.FONT_DISPLAY
FONT_MONO = font_assets.FONT_MONO
FONT_CJK = font_assets.FONT_CJK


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
    {font_assets.build_font_style()}
    <clipPath id="hero-clip-{theme}">
      <rect width="680" height="300" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#hero-clip-{theme})">
    <rect x="0" y="0" width="416" height="300" fill="{t['surface']}"/>
    <rect x="416" y="0" width="264" height="300" fill="{t['brand']}"/>

    <text x="34" y="96" font-family="{FONT_DISPLAY}" font-size="58" font-weight="700" letter-spacing="-2.2" fill="{t['ink']}">VanemKrAu</text>
    <rect x="36" y="118" width="54" height="6" fill="{t['brand']}"/>
    <text x="34" y="164" font-family="{FONT_SANS}" font-size="22" font-weight="600" fill="{t['ink']}">做自己能完全掌控的软件</text>
    <text x="34" y="198" font-family="{FONT_SANS}" font-size="16.5" font-weight="500" fill="{t['ink_sub']}">Web Telemetry · Image Forensics · Desktop</text>

    <g transform="translate(34, 228)" font-family="{FONT_MONO}" font-size="13.5" font-weight="700">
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
    {font_assets.build_font_style()}
    <clipPath id="calc-clip-{theme}">
      <rect width="680" height="212" rx="14"/>
    </clipPath>
    <clipPath id="calc-left-{theme}">
      <rect x="0" y="0" width="188" height="212"/>
    </clipPath>
    <linearGradient id="calc-grad-{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['calc']}"/>
      <stop offset="52%" stop-color="{t['calc_mid']}"/>
      <stop offset="100%" stop-color="{t['calc_alt']}"/>
    </linearGradient>
    <linearGradient id="calc-btn-{theme}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['calc']}"/>
      <stop offset="100%" stop-color="{t['calc_alt']}"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#calc-clip-{theme})">
    <g clip-path="url(#calc-left-{theme})">
      <rect x="0" y="0" width="188" height="212" fill="url(#calc-grad-{theme})"/>
      <polygon points="-20,212 96,0 148,0 32,212" fill="#FFFFFF" opacity="0.10"/>
      <polygon points="88,212 188,28 188,120 138,212" fill="#000000" opacity="0.16"/>

      <g transform="translate(36, 62)" fill="{t['brand_ink']}">
        <polygon points="0,0 26,0 50,44 26,88 0,88 24,44"/>
        <polygon points="36,0 62,0 86,44 62,88 36,88 60,44" opacity="0.6">
          <animate attributeName="opacity" values="0.35;0.95;0.35" dur="2.4s" repeatCount="indefinite"/>
        </polygon>
        <polygon points="72,0 98,0 122,44 98,88 72,88 96,44" opacity="0.3">
          <animate attributeName="opacity" values="0.2;0.75;0.2" dur="2.4s" begin="0.4s" repeatCount="indefinite"/>
        </polygon>
      </g>

      <rect x="20" y="20" width="54" height="24" rx="6" fill="{t['calc_alt']}"/>
      <text x="47" y="36" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['brand_ink']}">WEB</text>
    </g>

    <rect x="188" y="0" width="492" height="212" fill="{t['surface']}"/>

    <text x="218" y="54" font-family="{FONT_DISPLAY}" font-size="32" font-weight="700" letter-spacing="-0.9" fill="{t['ink']}">Ace-Racer-Calc</text>
    <g transform="translate(588, 28)">
      <rect width="66" height="32" rx="8" fill="{t['pill']}"/>
      <text x="33" y="21.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['calc']}">★ {stars}</text>
    </g>

    <text x="218" y="92" font-family="{FONT_SANS}" font-size="19.5" font-weight="500" fill="{t['ink']}">《王牌竞速》双轨大招能量与芯片测算网站</text>
    <text x="218" y="122" font-family="{FONT_SANS}" font-size="17" font-weight="400" fill="{t['ink_sub']}">首发一大与无限循环并行 · 六种氮气与赋能模拟</text>

    <g transform="translate(218, 148)" font-family="{FONT_MONO}" font-size="14" font-weight="700">
      <rect width="176" height="38" rx="8" fill="url(#calc-btn-{theme})"/>
      <text x="88" y="24.5" text-anchor="middle" fill="{t['brand_ink']}">aceracercalc.top</text>

      <g transform="translate(186, 0)">
        <rect width="114" height="38" rx="8" fill="{t['pill']}"/>
        <text x="57" y="24.5" text-anchor="middle" fill="{t['ink']}">JavaScript</text>
      </g>

      <g transform="translate(362, 6)">
        <rect x="0" y="18" width="10" height="10" rx="2" fill="{t['pill']}"/>
        <rect x="14" y="14" width="10" height="14" rx="2" fill="{t['pill']}"/>
        <rect x="28" y="9" width="10" height="19" rx="2" fill="{t['calc']}" opacity="0.55"/>
        <rect x="42" y="4" width="10" height="24" rx="2" fill="{t['calc']}" opacity="0.8"/>
        <rect x="56" y="0" width="10" height="28" rx="2" fill="{t['calc']}"/>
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
                col, op = t["wm"], "1"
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
    {font_assets.build_font_style()}
    <clipPath id="wm-clip-{theme}">
      <rect width="680" height="212" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#wm-clip-{theme})">
    <rect x="0" y="0" width="188" height="212" fill="{left_bg}"/>
    <polygon points="128,0 188,0 188,60" fill="{t['wm']}" opacity="0.25"/>
    {''.join(cells)}
    <rect x="20" y="20" width="76" height="24" rx="6" fill="#FFFFFF" opacity="0.12"/>
    <text x="58" y="36" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="#FFFFFF">ANDROID</text>

    <rect x="188" y="0" width="492" height="212" fill="{t['surface']}"/>

    <text x="218" y="54" font-family="{FONT_DISPLAY}" font-size="30" font-weight="700" letter-spacing="-0.8" fill="{t['ink']}">blind-watermark-app</text>
    <g transform="translate(588, 28)">
      <rect width="66" height="32" rx="8" fill="{t['pill']}"/>
      <text x="33" y="21.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['wm']}">★ {stars}</text>
    </g>

    <text x="218" y="92" font-family="{FONT_SANS}" font-size="19.5" font-weight="500" fill="{t['ink']}">离线图片盲水印安卓端 · 免原图即可精准提取</text>
    <text x="218" y="122" font-family="{FONT_SANS}" font-size="17" font-weight="400" fill="{t['ink_sub']}">DWT-DCT-SVD + WAM 双引擎 · 零参数自动识别</text>

    <g transform="translate(218, 148)" font-family="{FONT_MONO}" font-size="13.5" font-weight="700">
      <rect width="144" height="38" rx="8" fill="{t['wm']}"/>
      <text x="72" y="24.5" text-anchor="middle" fill="{t['brand_ink']}">DWT + WAM</text>

      <g transform="translate(154, 0)">
        <rect width="176" height="38" rx="8" fill="{t['pill']}"/>
        <text x="88" y="24.5" text-anchor="middle" fill="{t['ink']}">Flutter · C++ FFI</text>
      </g>

      <g transform="translate(396, 5)">
        <rect x="0" y="0" width="12" height="12" rx="2" fill="{t['wm']}"/>
        <rect x="16" y="0" width="12" height="12" rx="2" fill="{t['pill']}"/>
        <rect x="0" y="16" width="12" height="12" rx="2" fill="{t['pill']}"/>
        <rect x="16" y="16" width="12" height="12" rx="2" fill="{t['wm']}" opacity="0.6"/>
      </g>
    </g>
  </g>
</svg>
'''


OFFICIAL_PATHS = {
    "JavaScript": "M0 0h24v24H0V0zm22.034 18.276c-.175-1.095-.888-2.015-3.003-2.873-.736-.345-1.554-.585-1.797-1.14-.091-.33-.105-.51-.046-.705.15-.646.915-.84 1.515-.66.39.12.75.42.976.9 1.034-.676 1.034-.676 1.755-1.125-.27-.42-.404-.601-.586-.78-.63-.705-1.469-1.065-2.834-1.034l-.705.089c-.676.165-1.32.525-1.71 1.005-1.14 1.291-.811 3.541.569 4.471 1.365 1.02 3.361 1.244 3.616 2.205.24 1.17-.87 1.545-1.966 1.41-.811-.18-1.26-.586-1.755-1.336l-1.83 1.051c.21.48.45.689.81 1.109 1.74 1.756 6.09 1.666 6.871-1.004.029-.09.24-.705.074-1.65l.046.067zm-8.983-7.245h-2.248c0 1.938-.009 3.864-.009 5.805 0 1.232.063 2.363-.138 2.711-.33.689-1.18.601-1.566.48-.396-.196-.597-.466-.83-.855-.063-.105-.11-.196-.127-.196l-1.825 1.125c.305.63.75 1.172 1.324 1.517.855.51 2.004.675 3.207.405.783-.226 1.458-.691 1.811-1.411.51-.93.402-2.07.397-3.346.012-2.054 0-4.109 0-6.179l.004-.056z",
    "HTML5": "M1.5 0h21l-1.91 21.563L11.977 24l-8.564-2.438L1.5 0zm7.031 9.75l-.232-2.718 10.059.003.23-2.622L5.412 4.41l.698 8.01h9.126l-.326 3.426-2.91.804-2.955-.81-.188-2.11H6.248l.33 4.171L12 19.351l5.379-1.443.744-8.157H8.531z",
    "Flutter": "M14.314 0L2.3 12 6 15.7 21.684.013h-7.357zm.014 11.072L7.857 17.53l6.47 6.47H21.7l-6.46-6.468 6.46-6.46h-7.37z",
    "Dart": "M4.105 4.105S9.158 1.58 11.684.316a3.079 3.079 0 0 1 1.481-.315c.766.047 1.677.788 1.677.788L24 9.948v9.789h-4.263V24H9.789l-9-9C.303 14.5 0 13.795 0 13.105c0-.319.18-.818.316-1.105l3.789-7.895zm.679.679v11.787c.002.543.021 1.024.498 1.508L10.204 23h8.533v-4.263L4.784 4.784zm12.055-.678c-.899-.896-1.809-1.78-2.74-2.643-.302-.267-.567-.468-1.07-.462-.37.014-.87.195-.87.195L6.341 4.105l10.498.001z",
    "C++20": "M22.394 6c-.167-.29-.398-.543-.652-.69L12.926.22c-.509-.294-1.34-.294-1.848 0L2.26 5.31c-.508.293-.923 1.013-.923 1.6v10.18c0 .294.104.62.271.91.167.29.398.543.652.69l8.816 5.09c.508.293 1.34.293 1.848 0l8.816-5.09c.254-.147.485-.4.652-.69.167-.29.27-.616.27-.91V6.91c.003-.294-.1-.62-.268-.91zM12 19.11c-3.92 0-7.109-3.19-7.109-7.11 0-3.92 3.19-7.11 7.11-7.11a7.133 7.133 0 016.156 3.553l-3.076 1.78a3.567 3.567 0 00-3.08-1.78A3.56 3.56 0 008.444 12 3.56 3.56 0 0012 15.555a3.57 3.57 0 003.08-1.778l3.078 1.78A7.135 7.135 0 0112 19.11zm7.11-6.715h-.79v.79h-.79v-.79h-.79v-.79h.79v-.79h.79v.79h.79zm2.962 0h-.79v.79h-.79v-.79h-.79v-.79h.79v-.79h.79v.79h.79z",
    "Python": "M14.25.18l.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98l-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95l.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25l-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z",
    "WebGPU": "m0 4.784 8.652 14.432 8.652-14.432zm22.032.145L20.07 8.202H24L22.032 4.93zm-4.46 0-4.192 6.993h8.384zm2.498 3.575 1.962 3.273L24 8.504zm-6.69 3.72 4.192 6.992 4.192-6.992z",
    "FFmpeg": "M21.72 17.91V6.5l-.53-.49L9.05 18.52l-1.29-.06L24 1.53l-.33-.95-11.93 1-5.75 6.6v-.23l4.7-5.39-1.38-.77-9.11.77v2.85l1.91.46v.01l.19-.01-.56.66v10.6c.609-.126 1.22-.241 1.83-.36L14.12 5.22l.83-.04L0 21.44l9.67.82 1.35-.77 6.82-6.74v2.15l-5.72 5.57 11.26.95.35-.94v-3.16l-3.29-.18c.434-.403.858-.816 1.28-1.23z",
}


def build_stack_badges(theme: str) -> str:
    """
    8 flat, borderless tech-stack icon badges in a 4x2 grid (680 x 124).
    Uses verified Simple Icons official 24x24 SVG paths.
    """
    t = THEMES[theme]
    items = [
        ("JavaScript", "#EAB308", "#111827"),
        ("HTML5", "#EA580C", "#FFFFFF"),
        ("Flutter", "#0284C7", "#FFFFFF"),
        ("Dart", "#0891B2", "#FFFFFF"),
        ("C++20", "#475569", "#FFFFFF"),
        ("Python", "#2563EB", "#FFFFFF"),
        ("WebGPU", "#E11D48", "#FFFFFF"),
        ("FFmpeg", "#16A34A", "#FFFFFF"),
    ]

    w, h, gap = 161, 56, 12
    tiles = []
    for idx, (label, icon_bg, icon_fg) in enumerate(items):
        col = idx % 4
        row = idx // 4
        x = col * (w + gap)
        y = row * (h + gap)
        d = OFFICIAL_PATHS[label]
        # Scale 24x24 official icon to 18x18 centered inside 28x28 rounded container (offset 5,5; scale 0.75)
        tiles.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect width="{w}" height="{h}" rx="12" fill="{t["surface"]}"/>'
            f'<g transform="translate(12, 14)">'
            f'<rect width="28" height="28" rx="7" fill="{icon_bg}"/>'
            f'<g transform="translate(5, 5) scale(0.75)">'
            f'<path d="{d}" fill="{icon_fg}"/>'
            f'</g>'
            f'</g>'
            f'<text x="50" y="34" font-family="{FONT_DISPLAY}" font-size="16.5" font-weight="700" fill="{t["ink"]}">{esc(label)}</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="124" viewBox="0 0 680 124" role="img" aria-label="Tech Stack Badges">
  <defs>{font_assets.build_font_style(use_display=True, use_mono=False, use_cjk_reg=False, use_cjk_bold=False)}</defs>
  {''.join(tiles)}
</svg>
'''


def build_stats_strip(theme: str, stats: dict) -> str:
    t = THEMES[theme]
    tiles = [
        ("年度贡献", f"{stats['total_contributions']:,}", True, t["stat_main"]),
        ("代码提交", f"{stats['commits_1y']:,}", False, t["teal"]),
        ("公开仓库", f"{stats['public_repos']}", False, t["amber"]),
        ("公开获星", f"{stats['total_stars']}", False, t["rose"]),
    ]
    w, gap = 161, 12
    blocks = []
    for i, (label, val, hi, accent) in enumerate(tiles):
        x = i * (w + gap)
        bg = accent if hi else t["surface"]
        num_col = t["brand_ink"] if hi else accent
        lbl_col = t["brand_ink"] if hi else t["ink_sub"]
        lbl_op = "0.92" if hi else "1"
        bar = "" if hi else f'<rect x="18" y="0" width="44" height="4" rx="2" fill="{accent}"/>'
        blocks.append(
            f'<g transform="translate({x}, 0)">'
            f'<rect width="{w}" height="118" rx="12" fill="{bg}"/>{bar}'
            f'<text x="18" y="38" font-family="{FONT_SANS}" font-size="20" font-weight="600" fill="{lbl_col}" opacity="{lbl_op}">{esc(label)}</text>'
            f'<text x="18" y="88" font-family="{FONT_MONO}" font-size="33" font-weight="700" letter-spacing="-1.2" fill="{num_col}">{esc(val)}</text>'
            f'</g>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="118" viewBox="0 0 680 118" role="img" aria-label="GitHub Stats">
  <defs>{font_assets.build_font_style(use_display=False, use_mono=True, use_cjk_reg=False, use_cjk_bold=True)}</defs>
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
        col = LANG_COLORS.get(name, t["lang"][min(idx, len(t["lang"]) - 1)])
        rects.append(f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{w:.1f}" height="12" rx="3" fill="{col}"/>')
        cur_x += w + gap

        bx = 24 + (idx % 3) * 214
        by = 92 + (idx // 3) * 32
        pct = frac * 100
        badges.append(
            f'<g transform="translate({bx}, {by})">'
            f'<rect x="0" y="0" width="14" height="14" rx="4" fill="{col}"/>'
            f'<text x="22" y="13" font-family="{FONT_DISPLAY}" font-size="16" font-weight="700" fill="{t["ink"]}">'
            f'{esc(name)} <tspan font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{t["ink_sub"]}">{pct:.1f}%</tspan></text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="156" viewBox="0 0 680 156" role="img" aria-label="Language distribution">
  <defs>{font_assets.build_font_style()}</defs>
  <rect width="680" height="156" rx="14" fill="{t['surface']}"/>
  <text x="24" y="38" font-family="{FONT_SANS}" font-size="19" font-weight="700" fill="{t['ink']}">语言构成</text>
  <text x="656" y="38" text-anchor="end" font-family="{FONT_SANS}" font-size="15" font-weight="500" fill="{t['ink_muted']}">公开原创仓库</text>
  {''.join(rects)}
  {''.join(badges)}
</svg>
'''


def build_contrib_panel(theme: str, weeks: list, date_start: str, date_end: str) -> str:
    """
    Pure flat borderless 20-week contribution card (680 x 332).
    High-contrast date range, clear Less/More legend, and bottom unit caption.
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
        lx = 548 + lvl * 17
        legend.append(f'<rect x="{lx}" y="26" width="13" height="13" rx="3" fill="{t["heat"][lvl]}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="332" viewBox="0 0 680 332" role="img" aria-label="20-week contribution matrix">
  <defs>{font_assets.build_font_style(use_display=False, use_mono=True, use_cjk_reg=True, use_cjk_bold=True)}</defs>
  <rect width="680" height="332" rx="14" fill="{t['surface']}"/>
  <text x="24" y="39" font-family="{FONT_SANS}" font-size="20" font-weight="700" fill="{t['ink']}">近 20 周贡献</text>
  <text x="162" y="39" font-family="{FONT_MONO}" font-size="13.5" font-weight="700" fill="{t['ink_sub']}">{esc(date_start)}<tspan font-family="{FONT_CJK}" font-weight="500"> 至 </tspan>{esc(date_end)}</text>
  <text x="538" y="37" text-anchor="end" font-family="{FONT_SANS}" font-size="14" font-weight="500" fill="{t['ink_sub']}">少</text>
  {''.join(legend)}
  <text x="656" y="37" text-anchor="end" font-family="{FONT_SANS}" font-size="14" font-weight="500" fill="{t['ink_sub']}">多</text>
  {''.join(cells)}
  <text x="24" y="310" font-family="{FONT_SANS}" font-size="14.5" font-weight="500" fill="{t['ink_sub']}">每格代表 1 天 · 从左至右按周排列，颜色越深当日贡献越多</text>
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


def update_readme_telemetry(stats: dict):
    if not os.path.exists(README_PATH):
        return
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    block = (
        "<!-- TELEMETRY:START -->\n"
        "<p align=\"center\">\n"
        "  <picture>\n"
        "    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/geek/stats-dark.svg\">\n"
        "    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/geek/stats-light.svg\">\n"
        "    <img alt=\"GitHub Stats\" src=\"./assets/geek/stats-dark.svg\" width=\"680\">\n"
        "  </picture>\n"
        "</p>\n\n"
        "<p align=\"center\">\n"
        "  <picture>\n"
        "    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/geek/lang-dark.svg\">\n"
        "    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/geek/lang-light.svg\">\n"
        "    <img alt=\"语言构成\" src=\"./assets/geek/lang-dark.svg\" width=\"680\">\n"
        "  </picture>\n"
        "</p>\n\n"
        "<p align=\"center\">\n"
        "  <picture>\n"
        "    <source media=\"(prefers-color-scheme: dark)\" srcset=\"./assets/geek/contrib-dark.svg\">\n"
        "    <source media=\"(prefers-color-scheme: light)\" srcset=\"./assets/geek/contrib-light.svg\">\n"
        "    <img alt=\"近 20 周贡献方阵\" src=\"./assets/geek/contrib-dark.svg\" width=\"680\">\n"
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
    update_readme_telemetry(stats)
    print("Generated v5 SVG badges and telemetry panels.")


if __name__ == "__main__":
    main()
