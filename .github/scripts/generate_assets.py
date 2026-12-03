import collections
import json
import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "assets")
os.makedirs(OUT_DIR, exist_ok=True)

THEMES = {
    "dark": {
        "canvas": "#0d1117",
        "bg": "#0f1117",
        "surface": "#13161e",
        "surface_2": "#191d27",
        "edge_hi": "#343a49",
        "edge_lo": "#1e222c",
        "divider": "#20242f",
        "ink": "#f2efe9",
        "ink_sub": "#959ca9",
        "ink_muted": "#5d6472",
        "accent": "#e6642e",
        "accent_2": "#f08c55",
        "accent_soft": "rgba(230,100,46,0.14)",
        "silver": "#c9cfd9",
        "grid_dot": "#ffffff",
        "grid_opacity": "0.04",
        "glow": "#ffffff",
        "glow_opacity": "0.055",
        "heat": ["#1a1e28", "#4d2b20", "#8c4226", "#c4542a", "#e6642e"],
        "lang_shades": ["#e6642e", "#d6cfc4", "#9aa1ae", "#68707e", "#444a57", "#2d323d"],
    },
    "light": {
        "canvas": "#ffffff",
        "bg": "#f6f4ee",
        "surface": "#fcfbf8",
        "surface_2": "#efece4",
        "edge_hi": "#d1cdc2",
        "edge_lo": "#e4e1d8",
        "divider": "#e5e2d9",
        "ink": "#14161b",
        "ink_sub": "#565c68",
        "ink_muted": "#8e94a0",
        "accent": "#d04917",
        "accent_2": "#e06d3c",
        "accent_soft": "rgba(208,73,23,0.10)",
        "silver": "#4b515d",
        "grid_dot": "#000000",
        "grid_opacity": "0.045",
        "glow": "#ffffff",
        "glow_opacity": "0.5",
        "heat": ["#e8e5dc", "#edc6b4", "#e39878", "#d96d42", "#d04917"],
        "lang_shades": ["#d04917", "#23262e", "#5b616e", "#8b919d", "#b8bcc4", "#d6d8dd"],
    },
}

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'Cascadia Code', ui-monospace, Consolas, monospace"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def frame_defs(prefix: str, t: dict, rx: int = 16) -> str:
    return f"""
    <linearGradient id="{prefix}-edge" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['edge_hi']}"/>
      <stop offset="100%" stop-color="{t['edge_lo']}"/>
    </linearGradient>
    <radialGradient id="{prefix}-glow" cx="0.18" cy="0.0" r="0.75">
      <stop offset="0%" stop-color="{t['glow']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['glow']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="{prefix}-dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="0.85" fill="{t['grid_dot']}" fill-opacity="{t['grid_opacity']}"/>
    </pattern>"""


def build_hero(theme: str, stats: dict) -> str:
    t = THEMES[theme]
    px = f"hero-{theme}"

    # Dual-channel instrument HUD inside right viewport: x=632..1168 (w=536), y=32..348 (h=316)
    vx, vy, vw, vh = 632, 32, 536, 316

    # Perspective grid lines inside HUD
    persp = []
    # Horizontal perspective lines (receding toward top of lower half)
    base_y = vy + 246
    for k in range(6):
        frac = k / 5.0
        yy = base_y - (frac ** 1.35) * 86
        op = 0.25 + 0.35 * (1 - frac)
        persp.append(
            f'<line x1="{vx + 24}" y1="{yy:.1f}" x2="{vx + vw - 24}" y2="{yy:.1f}" '
            f'stroke="{t["divider"]}" stroke-width="1" opacity="{op:.2f}"/>'
        )
    # Converging radial lines
    cx_vp, cy_vp = vx + vw * 0.5, vy + 108
    for i in range(-5, 6):
        bx = cx_vp + i * 48
        tx = cx_vp + i * 20
        persp.append(
            f'<line x1="{tx:.1f}" y1="{vy + 160}" x2="{bx:.1f}" y2="{base_y}" '
            f'stroke="{t["divider"]}" stroke-width="1" opacity="0.55"/>'
        )

    # Energy envelope curve (Ace-Racer-Calc dual-track telemetry curve) + stem needles
    curve_pts = []
    stem_lines = []
    steps = 36
    x_start, x_end = vx + 32, vx + vw - 32
    y_zero = vy + 236
    for idx in range(steps + 1):
        u = idx / steps
        x = x_start + u * (x_end - x_start)
        # Smooth multi-peak telemetry profile
        amp = (
            math.exp(-((u - 0.28) ** 2) / 0.018) * 78
            + math.exp(-((u - 0.62) ** 2) / 0.025) * 108
            + math.exp(-((u - 0.85) ** 2) / 0.012) * 52
            + 12 * math.sin(u * math.pi * 3.0) ** 2
        )
        y = y_zero - amp
        curve_pts.append((x, y))
        is_peak = idx in (10, 22, 31)
        col = t["accent"] if is_peak else t["edge_hi"]
        sw = "1.5" if is_peak else "1"
        stem_lines.append(
            f'<line x1="{x:.1f}" y1="{y_zero}" x2="{x:.1f}" y2="{y + 3:.1f}" '
            f'stroke="{col}" stroke-width="{sw}" opacity="{"0.85" if is_peak else "0.65"}"/>'
        )

    path_d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(curve_pts))
    area_d = f"M{x_start:.1f},{y_zero} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in curve_pts) + f" L{x_end:.1f},{y_zero} Z"

    # Secondary phase curve (silver reference)
    ref_pts = []
    for idx in range(steps + 1):
        u = idx / steps
        x = x_start + u * (x_end - x_start)
        amp = 42 * math.exp(-((u - 0.45) ** 2) / 0.06) + 22 * math.sin(u * math.pi * 2.2 + 0.6) + 28
        ref_pts.append((x, y_zero - amp))
    ref_d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(ref_pts))

    # Mini 4x4 DWT Subband Matrix in upper right corner of HUD
    dwt_cells = []
    mx, my = vx + vw - 98, vy + 46
    for r in range(4):
        for c in range(4):
            cx_c = mx + c * 17
            cy_c = my + r * 17
            if r < 2 and c < 2:
                fill = t["accent"] if (r == 0 and c == 0) else t["accent_2"]
                op = "0.95" if (r == 0 and c == 0) else "0.55"
            elif (r + c) % 2 == 0:
                fill = t["silver"]
                op = "0.28"
            else:
                fill = t["edge_hi"]
                op = "0.45"
            dwt_cells.append(
                f'<rect x="{cx_c}" y="{cy_c}" width="13" height="13" rx="2" fill="{fill}" opacity="{op}"/>'
            )

    # Caliper tick marks along left & bottom of HUD
    ticks = []
    for k in range(0, 17):
        ty = vy + 52 + k * 12
        tw = 8 if k % 4 == 0 else 4
        ticks.append(f'<line x1="{vx + 10}" y1="{ty}" x2="{vx + 10 + tw}" y2="{ty}" stroke="{t["ink_muted"]}" stroke-width="1" opacity="0.6"/>')

    # Peak node coordinates
    px_peak, py_peak = curve_pts[22]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" role="img" aria-labelledby="{px}-title">
  <title id="{px}-title">VanemKrAu — Precision Web Telemetry &amp; Offline Image Forensics</title>
  <defs>
    {frame_defs(px, t, 16)}
    <linearGradient id="{px}-area" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0.0"/>
    </linearGradient>
    <clipPath id="{px}-clip">
      <rect width="1200" height="380" rx="16"/>
    </clipPath>
    <clipPath id="{px}-hud-clip">
      <rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="12"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{px}-clip)">
    <rect width="1200" height="380" fill="{t['surface']}"/>
    <rect width="1200" height="380" fill="url(#{px}-dots)"/>
    <rect width="1200" height="380" fill="url(#{px}-glow)"/>

    <!-- Left Editorial Zone (32px outer margin, strict 8px baseline) -->
    <g font-family="{FONT_MONO}">
      <rect x="40" y="42" width="8" height="8" rx="2" fill="{t['accent']}">
        <animate attributeName="opacity" values="1;0.3;1" dur="3s" repeatCount="indefinite"/>
      </rect>
      <text x="58" y="50" font-size="11.5" font-weight="600" letter-spacing="2.2" fill="{t['ink_sub']}">VANEMKRAU // SHANGHAI · UTC+8</text>
    </g>

    <g font-family="{FONT_SANS}">
      <text x="38" y="138" font-size="60" font-weight="800" letter-spacing="-2.4" fill="{t['ink']}">VanemKrAu</text>
      <text x="40" y="182" font-size="19" font-weight="500" letter-spacing="-0.2" fill="{t['ink_sub']}">
        Web Telemetry <tspan fill="{t['accent']}" font-weight="700">/</tspan> Signal-Domain Image Engineering
      </text>
    </g>

    <!-- Rule with precision segment -->
    <line x1="40" y1="212" x2="584" y2="212" stroke="{t['divider']}" stroke-width="1"/>
    <rect x="40" y="211" width="64" height="2.5" fill="{t['accent']}"/>

    <text x="40" y="252" font-family="{FONT_SANS}" font-size="16.5" font-weight="400" fill="{t['ink']}" opacity="0.9">把算法精度与交互细节拆开重做，直到一切都在掌控之中。</text>

    <!-- Bottom Spec Index Strip (3 structured pills aligned to 8px grid, total 544px) -->
    <g transform="translate(40, 296)" font-family="{FONT_MONO}">
      <rect width="172" height="44" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="14" y="18" font-size="10" font-weight="600" letter-spacing="1.4" fill="{t['ink_muted']}">WEB // LIVE SITE</text>
      <text x="14" y="34" font-size="12" font-weight="600" fill="{t['accent']}">aceracercalc.top</text>

      <g transform="translate(184, 0)">
        <rect width="204" height="44" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="14" y="18" font-size="10" font-weight="600" letter-spacing="1.4" fill="{t['ink_muted']}">MOBILE // FORENSICS</text>
        <text x="14" y="34" font-size="12" font-weight="600" fill="{t['ink']}">DWT-DCT-SVD + WAM</text>
      </g>

      <g transform="translate(400, 0)">
        <rect width="144" height="44" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="14" y="18" font-size="10" font-weight="600" letter-spacing="1.4" fill="{t['ink_muted']}">GITHUB // PUBLIC</text>
        <text x="14" y="34" font-size="12" font-weight="600" fill="{t['ink']}">{stats['public_repos']} Repos · {stats['total_stars']}★</text>
      </g>
    </g>

    <!-- Right HUD Viewport -->
    <g clip-path="url(#{px}-hud-clip)">
      <rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="{t['bg']}"/>
      <!-- Perspective floor -->
      {''.join(persp)}
      <!-- Caliper ticks -->
      {''.join(ticks)}
      <!-- Signal area & stems -->
      <path d="{area_d}" fill="url(#{px}-area)"/>
      {''.join(stem_lines)}
      <!-- Reference silver waveform -->
      <path d="{ref_d}" fill="none" stroke="{t['silver']}" stroke-width="1.3" stroke-opacity="0.45" stroke-dasharray="4 4"/>
      <!-- Primary telemetry curve -->
      <path d="{path_d}" fill="none" stroke="{t['accent']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Traveling pulse along curve -->
      <path d="{path_d}" fill="none" stroke="{t['ink']}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="40 520" opacity="0.9">
        <animate attributeName="stroke-dashoffset" values="560;0" dur="4.8s" repeatCount="indefinite"/>
      </path>

      <!-- Peak Crosshair Lock -->
      <line x1="{px_peak:.1f}" y1="{vy + 46}" x2="{px_peak:.1f}" y2="{y_zero + 8}" stroke="{t['accent']}" stroke-width="1" stroke-dasharray="2 3" opacity="0.65"/>
      <circle cx="{px_peak:.1f}" cy="{py_peak:.1f}" r="4" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="2.2"/>
      <circle cx="{px_peak:.1f}" cy="{py_peak:.1f}" r="9" fill="none" stroke="{t['accent']}" stroke-width="1" opacity="0.55">
        <animate attributeName="r" values="6;14;6" dur="3.6s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.65;0;0.65" dur="3.6s" repeatCount="indefinite"/>
      </circle>

      <!-- DWT Subband mini matrix -->
      <g>
        <rect x="{mx - 8}" y="{my - 8}" width="80" height="80" rx="6" fill="{t['surface']}" stroke="{t['divider']}" stroke-width="1"/>
        {''.join(dwt_cells)}
      </g>

      <!-- HUD Top & Bottom Readouts -->
      <g font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.3">
        <text x="{vx + 20}" y="{vy + 26}" fill="{t['ink_muted']}">TELEMETRY // DUAL-TRACK &amp; DWT MATRIX</text>
        <text x="{vx + 20}" y="{vy + 44}" fill="{t['accent']}">PEAK ΔE = 100.0%</text>
        <text x="{vx + 20}" y="{vy + vh - 18}" fill="{t['ink_muted']}">60HZ FRAME LOCK</text>
        <text x="{vx + vw - 20}" y="{vy + vh - 18}" text-anchor="end" fill="{t['ink_sub']}">SUBBAND LL/LH/HL/HH</text>
      </g>
    </g>
    <rect x="{vx + 0.5}" y="{vy + 0.5}" width="{vw - 1}" height="{vh - 1}" rx="12" fill="none" stroke="{t['divider']}" stroke-width="1"/>
  </g>

  <rect x="0.5" y="0.5" width="1199" height="379" rx="16" fill="none" stroke="url(#{px}-edge)" stroke-width="1"/>
</svg>
'''


def build_featured_calc(theme: str, stars: int) -> str:
    t = THEMES[theme]
    px = f"calc-{theme}"
    # 588 x 316 card
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="588" height="316" viewBox="0 0 588 316" role="img" aria-label="Ace-Racer-Calc">
  <defs>
    {frame_defs(px, t, 12)}
    <clipPath id="{px}-clip">
      <rect width="588" height="316" rx="12"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{px}-clip)">
    <rect width="588" height="316" fill="{t['surface']}"/>
    <rect width="588" height="316" fill="url(#{px}-glow)"/>
    <rect x="32" y="0" width="56" height="3" fill="{t['accent']}"/>

    <!-- Top Metadata Row -->
    <text x="32" y="38" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.8" fill="{t['ink_muted']}">
      <tspan fill="{t['accent']}">01</tspan>  //  WEB TELEMETRY
    </text>
    <g transform="translate(414, 21)">
      <rect width="142" height="24" rx="6" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-opacity="0.35" stroke-width="1"/>
      <circle cx="12" cy="12" r="3" fill="{t['accent']}"/>
      <text x="22" y="16" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{t['accent']}">aceracercalc.top</text>
    </g>

    <!-- Title & Subtitle -->
    <text x="32" y="80" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="-0.6" fill="{t['ink']}">Ace-Racer-Calc</text>
    <text x="32" y="114" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{t['ink_sub']}">《王牌竞速》双轨大招能量与芯片精密测算网站</text>
    <text x="32" y="138" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{t['ink_sub']}">首发一大与无限循环并行推演 · 六种氮气规格与赋能矩阵</text>

    <!-- Embedded Architectural Diagram Box (524 x 88) -->
    <g transform="translate(32, 160)">
      <rect width="524" height="88" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="16" y="22" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.4" fill="{t['ink_muted']}">DUAL-TRACK SIMULATION // PHASE LOCK</text>
      <text x="508" y="22" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t['accent']}">100% THRESHOLD</text>

      <!-- Threshold dashed guide -->
      <line x1="16" y1="40" x2="508" y2="40" stroke="{t['divider']}" stroke-width="1" stroke-dasharray="3 3"/>
      <!-- Track A: 首发一大 -->
      <polyline points="16,72 96,72 132,54 210,54 256,40 508,40" fill="none" stroke="{t['silver']}" stroke-width="1.5" opacity="0.6"/>
      <!-- Track B: 无限循环 -->
      <polyline points="16,72 68,58 148,40 156,72 224,52 296,40 304,72 372,50 444,40 452,72 508,54" fill="none" stroke="{t['accent']}" stroke-width="2" stroke-linejoin="round"/>
      <circle cx="148" cy="40" r="3" fill="{t['accent']}"/>
      <circle cx="296" cy="40" r="3" fill="{t['accent']}"/>
      <circle cx="444" cy="40" r="3" fill="{t['accent']}"/>
    </g>

    <!-- Footer Tags & Stars -->
    <g transform="translate(32, 266)" font-family="{FONT_MONO}" font-size="11.5">
      <rect width="92" height="26" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="46" y="17" text-anchor="middle" fill="{t['ink_sub']}">JavaScript</text>

      <g transform="translate(100, 0)">
        <rect width="62" height="26" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="31" y="17" text-anchor="middle" fill="{t['ink_sub']}">HTML5</text>
      </g>

      <g transform="translate(170, 0)">
        <rect width="96" height="26" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="48" y="17" text-anchor="middle" fill="{t['ink_sub']}">Dual-Track</text>
      </g>
    </g>

    <text x="556" y="284" text-anchor="end" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{t['ink_muted']}">★ {stars}  <tspan fill="{t['accent']}">↗</tspan></text>
  </g>
  <rect x="0.5" y="0.5" width="587" height="315" rx="12" fill="none" stroke="url(#{px}-edge)" stroke-width="1"/>
</svg>
'''


def build_featured_watermark(theme: str, stars: int) -> str:
    t = THEMES[theme]
    px = f"wm-{theme}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="588" height="316" viewBox="0 0 588 316" role="img" aria-label="blind-watermark-app">
  <defs>
    {frame_defs(px, t, 12)}
    <clipPath id="{px}-clip">
      <rect width="588" height="316" rx="12"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{px}-clip)">
    <rect width="588" height="316" fill="{t['surface']}"/>
    <rect width="588" height="316" fill="url(#{px}-glow)"/>
    <rect x="32" y="0" width="56" height="3" fill="{t['accent']}"/>

    <!-- Top Metadata Row -->
    <text x="32" y="38" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.8" fill="{t['ink_muted']}">
      <tspan fill="{t['accent']}">02</tspan>  //  IMAGE FORENSICS
    </text>
    <g transform="translate(432, 21)">
      <rect width="124" height="24" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="62" y="16" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{t['ink_sub']}">OFFLINE · ONNX</text>
    </g>

    <!-- Title & Subtitle -->
    <text x="32" y="80" font-family="{FONT_SANS}" font-size="26" font-weight="800" letter-spacing="-0.6" fill="{t['ink']}">blind-watermark-app</text>
    <text x="32" y="114" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{t['ink_sub']}">离线图片盲水印安卓 App · 嵌入免原图即可精准提取</text>
    <text x="32" y="138" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{t['ink_sub']}">DWT-DCT-SVD + WAM 双引擎 · 零参数自动识别</text>

    <!-- Embedded Pipeline Diagram Box (524 x 88) -->
    <g transform="translate(32, 160)" font-family="{FONT_MONO}">
      <rect width="524" height="88" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="16" y="22" font-size="10" letter-spacing="1.4" fill="{t['ink_muted']}">SIGNAL PIPELINE // ZERO-ORIGINAL EXTRACTION</text>

      <!-- Node 1: INPUT -->
      <rect x="16" y="36" width="96" height="36" rx="6" fill="{t['surface']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="64" y="58" text-anchor="middle" font-size="11" fill="{t['ink_sub']}">IMAGE</text>

      <line x1="112" y1="54" x2="142" y2="54" stroke="{t['edge_hi']}" stroke-width="1.2"/>
      <polygon points="142,51 148,54 142,57" fill="{t['edge_hi']}"/>

      <!-- Node 2: DWT-DCT-SVD -->
      <rect x="148" y="36" width="128" height="36" rx="6" fill="{t['surface']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="212" y="58" text-anchor="middle" font-size="11" fill="{t['ink']}">DWT-DCT-SVD</text>

      <line x1="276" y1="54" x2="306" y2="54" stroke="{t['edge_hi']}" stroke-width="1.2"/>
      <polygon points="306,51 312,54 306,57" fill="{t['edge_hi']}"/>

      <!-- Node 3: WAM / FFI -->
      <rect x="312" y="36" width="102" height="36" rx="6" fill="{t['surface']}" stroke="{t['accent']}" stroke-opacity="0.55" stroke-width="1"/>
      <text x="363" y="58" text-anchor="middle" font-size="11" font-weight="600" fill="{t['accent']}">WAM + FFI</text>

      <line x1="414" y1="54" x2="438" y2="54" stroke="{t['accent']}" stroke-width="1.2"/>
      <polygon points="438,51 444,54 438,57" fill="{t['accent']}"/>

      <!-- Node 4: MARK -->
      <rect x="444" y="36" width="64" height="36" rx="6" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-opacity="0.4" stroke-width="1"/>
      <text x="476" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="{t['accent']}">MARK</text>
    </g>

    <!-- Footer Tags & Stars -->
    <g transform="translate(32, 266)" font-family="{FONT_MONO}" font-size="11.5">
      <rect width="74" height="26" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="37" y="17" text-anchor="middle" fill="{t['ink_sub']}">Flutter</text>

      <g transform="translate(82, 0)">
        <rect width="54" height="26" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="27" y="17" text-anchor="middle" fill="{t['ink_sub']}">Dart</text>
      </g>

      <g transform="translate(144, 0)">
        <rect width="76" height="26" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="38" y="17" text-anchor="middle" fill="{t['ink_sub']}">C++ FFI</text>
      </g>

      <g transform="translate(228, 0)">
        <rect width="60" height="26" rx="6" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="30" y="17" text-anchor="middle" fill="{t['ink_sub']}">ONNX</text>
      </g>
    </g>

    <text x="556" y="284" text-anchor="end" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{t['ink_muted']}">★ {stars}  <tspan fill="{t['accent']}">↗</tspan></text>
  </g>
  <rect x="0.5" y="0.5" width="587" height="315" rx="12" fill="none" stroke="url(#{px}-edge)" stroke-width="1"/>
</svg>
'''


def build_telemetry(theme: str, stats: dict) -> str:
    t = THEMES[theme]
    px = f"tel-{theme}"

    # Left: 2x2 metrics (x=32..360)
    # Right Top: Language Bar (x=408..1168)
    # Right Bottom: 53-week Contribution Matrix (x=408..1168)
    bar_x, bar_y, bar_w = 408, 74, 760
    langs = stats["languages"]
    total_bytes = sum(sz for _, sz in langs) or 1

    bar_rects = []
    legend_items = []
    cur_x = bar_x
    for idx, (name, sz) in enumerate(langs):
        frac = sz / total_bytes
        seg_w = max(4.0, frac * bar_w)
        if idx == len(langs) - 1:
            seg_w = (bar_x + bar_w) - cur_x
        color = t["lang_shades"][min(idx, len(t["lang_shades"]) - 1)]
        bar_rects.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{max(0, seg_w - 2):.1f}" height="8" rx="2" fill="{color}"/>'
        )
        cur_x += seg_w

        lx = bar_x + (idx % 3) * 252
        ly = bar_y + 28 + (idx // 3) * 22
        pct = frac * 100
        legend_items.append(
            f'<rect x="{lx}" y="{ly - 8}" width="8" height="8" rx="2" fill="{color}"/>'
            f'<text x="{lx + 16}" y="{ly}" font-family="{FONT_MONO}" font-size="11.5" fill="{t["ink_sub"]}">'
            f'{esc(name)} <tspan fill="{t["ink_muted"]}">{pct:.1f}%</tspan></text>'
        )

    # 53-week heatmap matrix (53 cols x 7 rows), exact 760px width (408..1168)
    weeks = stats["weeks"][-53:]
    cell = 11
    gap = 3.4
    hm_x = 408
    hm_y = 180
    max_cnt = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=1) or 1
    heat_cells = []
    for wi, week in enumerate(weeks):
        for di, day in enumerate(week["contributionDays"]):
            cnt = day["contributionCount"]
            if cnt == 0:
                lvl = 0
            else:
                ratio = cnt / max_cnt
                lvl = 1 if ratio <= 0.25 else (2 if ratio <= 0.5 else (3 if ratio <= 0.75 else 4))
            cx_h = hm_x + wi * (cell + gap)
            cy_h = hm_y + di * (cell + gap)
            heat_cells.append(
                f'<rect x="{cx_h:.1f}" y="{cy_h:.1f}" width="{cell}" height="{cell}" rx="2" fill="{t["heat"][lvl]}"/>'
            )

    # Legend swatches
    leg_swatches = []
    for lvl in range(5):
        lx = 1104 + lvl * 13
        leg_swatches.append(f'<rect x="{lx}" y="156" width="10" height="10" rx="2" fill="{t["heat"][lvl]}"/>')

    date_start = weeks[0]["contributionDays"][0]["date"] if weeks and weeks[0]["contributionDays"] else ""
    date_end = weeks[-1]["contributionDays"][-1]["date"] if weeks and weeks[-1]["contributionDays"] else ""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="304" viewBox="0 0 1200 304" role="img" aria-label="GitHub Telemetry &amp; Contribution Matrix">
  <defs>
    {frame_defs(px, t, 12)}
    <clipPath id="{px}-clip">
      <rect width="1200" height="304" rx="12"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{px}-clip)">
    <rect width="1200" height="304" fill="{t['surface']}"/>
    <rect width="1200" height="304" fill="url(#{px}-glow)"/>

    <!-- Vertical Divider between KPIs and Charts -->
    <line x1="368" y1="28" x2="368" y2="276" stroke="{t['divider']}" stroke-width="1"/>

    <!-- Left Header -->
    <text x="32" y="42" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.8" fill="{t['ink_muted']}">
      <tspan fill="{t['accent']}">03</tspan>  //  GITHUB TELEMETRY
    </text>

    <!-- 2x2 KPI Grid -->
    <g transform="translate(32, 82)">
      <rect width="146" height="88" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
      <text x="16" y="28" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2" fill="{t['ink_muted']}">CONTRIBUTIONS</text>
      <text x="16" y="64" font-family="{FONT_SANS}" font-size="28" font-weight="800" fill="{t['ink']}">{stats['total_contributions']:,}</text>

      <g transform="translate(158, 0)">
        <rect width="146" height="88" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="16" y="28" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2" fill="{t['ink_muted']}">COMMITS (1Y)</text>
        <text x="16" y="64" font-family="{FONT_SANS}" font-size="28" font-weight="800" fill="{t['accent']}">{stats['commits_1y']:,}</text>
      </g>

      <g transform="translate(0, 100)">
        <rect width="146" height="88" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="16" y="28" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2" fill="{t['ink_muted']}">PUBLIC STARS</text>
        <text x="16" y="64" font-family="{FONT_SANS}" font-size="28" font-weight="800" fill="{t['ink']}">{stats['total_stars']}</text>
      </g>

      <g transform="translate(158, 100)">
        <rect width="146" height="88" rx="8" fill="{t['surface_2']}" stroke="{t['divider']}" stroke-width="1"/>
        <text x="16" y="28" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2" fill="{t['ink_muted']}">PRS / ISSUES</text>
        <text x="16" y="64" font-family="{FONT_SANS}" font-size="28" font-weight="800" fill="{t['ink']}">{stats['prs']} / {stats['issues']}</text>
      </g>
    </g>

    <!-- Right Top: Language Distribution -->
    <text x="408" y="42" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.8" fill="{t['ink_muted']}">LANGUAGE ALLOCATION // PUBLIC REPOS</text>
    <text x="1168" y="42" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t['ink_muted']}">MONOCHROME SPECTRUM</text>
    {''.join(bar_rects)}
    {''.join(legend_items)}

    <!-- Right Bottom: 53-Week Contribution Matrix -->
    <text x="408" y="165" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.4" fill="{t['ink_muted']}">ACTIVITY MATRIX // {date_start} → {date_end}</text>
    <text x="1096" y="165" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t['ink_muted']}">LESS</text>
    {''.join(leg_swatches)}
    {''.join(heat_cells)}
  </g>
  <rect x="0.5" y="0.5" width="1199" height="303" rx="12" fill="none" stroke="url(#{px}-edge)" stroke-width="1"/>
</svg>
'''


def build_stack(theme: str) -> str:
    t = THEMES[theme]
    px = f"stk-{theme}"
    cols = [
        ("A", "WEB & TELEMETRY", ["JavaScript / ES2024", "HTML5 / Canvas 2D", "Dual-Track Simulation", "WebGPU / Shaders"]),
        ("B", "SIGNAL & FORENSICS", ["Flutter / Dart", "C++20 / Native FFI", "DWT-DCT-SVD", "WAM / ONNX Runtime"]),
        ("C", "DESKTOP & PIPELINE", ["Direct3D 11 / Win32", "FFmpeg 7.1 Decode", "Python / Automation", "GitHub Actions CI"]),
    ]

    blocks = []
    for i, (idx, title, items) in enumerate(cols):
        x0 = i * 400
        if i > 0:
            blocks.append(f'<line x1="{x0}" y1="60" x2="{x0}" y2="188" stroke="{t["divider"]}" stroke-width="1"/>')
        blocks.append(
            f'<text x="{x0 + 32}" y="76" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.8" fill="{t["ink_muted"]}">'
            f'<tspan fill="{t["accent"]}">{esc(idx)}</tspan>  //  {esc(title)}</text>'
            f'<line x1="{x0 + 32}" y1="90" x2="{x0 + 368}" y2="90" stroke="{t["divider"]}" stroke-width="1"/>'
        )
        for ri, item in enumerate(items):
            yy = 116 + ri * 23
            blocks.append(
                f'<rect x="{x0 + 32}" y="{yy - 7}" width="5" height="5" rx="1" fill="{t["accent"] if ri == 0 else t["edge_hi"]}"/>'
                f'<text x="{x0 + 46}" y="{yy}" font-family="{FONT_MONO}" font-size="12.5" fill="{t["ink"] if ri == 0 else t["ink_sub"]}">{esc(item)}</text>'
            )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="216" viewBox="0 0 1200 216" role="img" aria-label="Engineering Stack">
  <defs>
    {frame_defs(px, t, 12)}
  </defs>
  <rect width="1200" height="216" rx="12" fill="{t['surface']}"/>
  <rect width="1200" height="216" rx="12" fill="url(#{px}-glow)"/>
  <text x="32" y="38" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.8" fill="{t['ink_muted']}">
    <tspan fill="{t['accent']}">04</tspan>  //  ENGINEERING STACK
  </text>
  <text x="1168" y="38" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.4" fill="{t['ink_muted']}">SHANGHAI · BUILT WITH PRECISION</text>
  {''.join(blocks)}
  <rect x="0.5" y="0.5" width="1199" height="215" rx="12" fill="none" stroke="url(#{px}-edge)" stroke-width="1"/>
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
        "weeks": cal["weeks"],
    }


def main():
    json_path = sys.argv[1] if len(sys.argv) > 1 else r"E:\WorkSpace\.agent_tmp\gh_stats.json"
    stats = parse_stats(json_path)
    for theme in ("dark", "light"):
        with open(os.path.join(OUT_DIR, f"hero-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_hero(theme, stats))
        with open(os.path.join(OUT_DIR, f"card-calc-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_featured_calc(theme, stats["calc_stars"]))
        with open(os.path.join(OUT_DIR, f"card-watermark-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_featured_watermark(theme, stats["wm_stars"]))
        with open(os.path.join(OUT_DIR, f"telemetry-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_telemetry(theme, stats))
        with open(os.path.join(OUT_DIR, f"stack-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_stack(theme))
    print("Generated all unified design-system SVGs.")


if __name__ == "__main__":
    main()
