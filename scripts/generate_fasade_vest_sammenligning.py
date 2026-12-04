#!/usr/bin/env python3
"""Visual 3-row architectural WEST FACADE comparison (pixel-aligned X = 0..1166):
  1. REFERANSE — I DAG (Konsolidering):  4,07 m stamme (3,65 m innv.) · 32,7° tverrgavl
  2. ALT A — Utvide +65 cm NORDover:     4,72 m stamme (4,30 m innv.) · 32,7° tverrgavl (nesten 100 % symmetrisk!)
  3. ALT C — Utvide +45 cm SØRover:      4,52 m stamme (4,10 m innv.) · 25° underordnet tverrgavl

Shows exact 1:1 roof pitch (32,7° vs 25°), ridge heights, chimney clearance,
+20 cm exterior insulation cladding edges, 60 cm gable eaves overhang vs.
Spisestue/Sofastue SV window (Y=9,20), and Gard./Bod window impact.

Does NOT modify any locked Konsolidering master drawings.

Outputs:
  - assets/images/drawings/sammenligning_fasade_vest_ac.svg
  - assets/images/drawings/sammenligning_fasade_vest_ac.png
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc
from generate_fasader_konsolidering import (
    TOTAL_L, NORTH_D, Z_EAVES, Z_RIDGE_MAIN, Z_NORTH_EAVES, Z_NORTH_RIDGE,
    T_MAIN, draw_picket_railing,
)

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_west_variant(d: ElevDraw, cfg: dict):
    """Draw West elevation (11,66 m main body + north overbygg + south veranda glimpse + custom west wing)."""
    wy1 = cfg["wy1"]
    wy2 = cfg["wy2"]
    deg = cfg["deg"]
    w_cw = wy2 - wy1
    wmid = (wy1 + wy2) / 2.0
    t_wing = math.tan(math.radians(deg))
    z_ridge_wing = Z_EAVES + (w_cw / 2.0) * t_wing
    ext_iso = 20.0  # +20 cm exterior insulation outside frame

    # Sky & ground strip
    d.rect(-260, -985, 1690, 985, fill="#f0f9ff", opacity=0.45)
    d.rect(-260, 0, 1690, 38, fill="#dcfce7", opacity=0.8)
    d.line(-260, 0, 1430, 0, stroke="#15803d", sw=3)

    # North overbygg (2,10 m deep, 27° roof)
    d.rect(-NORTH_D, -Z_NORTH_EAVES, 16, Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#334155", sw=1.5)
    d.rect(-NORTH_D, -22, NORTH_D, 22, fill="#94a3b8", stroke="#334155", sw=1.4)
    d.poly([(-NORTH_D - 30, -Z_NORTH_EAVES), (0, -Z_NORTH_EAVES), (0, -Z_NORTH_RIDGE), (-NORTH_D - 30, -Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(int(-Z_NORTH_RIDGE) + 22, int(-Z_NORTH_EAVES), 26):
        d.line(-NORTH_D - 26, ry, -2, ry, stroke="#334155", sw=0.9)
    d.text(-NORTH_D / 2 - 12, -Z_NORTH_RIDGE - 16, "Nord-overbygg (27°)", size=10, weight="700", fill="#0369a1")

    # Main 11,66 m west wall
    d.rect(0, -Z_EAVES, TOTAL_L, Z_EAVES, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -Z_EAVES, TOTAL_L, Z_EAVES - 40)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main 32,7° roof (overhang -60..1226) + Velux skylights
    d.poly([(-60, -600), (TOTAL_L + 60, -600), (TOTAL_L + 60, -Z_RIDGE_MAIN), (-60, -Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-56, ry, TOTAL_L + 56, ry, stroke="#334155", sw=1)
    # Double stacked Velux over Trapp (100..220)
    d.rect(96, -829, 128, 185, fill="#0f172a", stroke="#334155", sw=1.5)
    d.rect(100, -825, 120, 86, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(106, -819, 108, 34, fill="#dbeafe", stroke="none", opacity=0.45)
    d.rect(100, -733, 120, 85, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(106, -727, 108, 34, fill="#dbeafe", stroke="none", opacity=0.45)
    # Single Velux over SV (920..1040)
    d.rect(916, -829, 128, 143, fill="#0f172a", stroke="#334155", sw=1.4)
    d.rect(920, -825, 120, 135, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(926, -819, 108, 54, fill="#dbeafe", stroke="none", opacity=0.45)

    # Original brick chimney on west slope (Y=720..775)
    d.rect(720, -905, 55, 195, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(714, -915, 67, 11, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(748, -932, cfg["pipe_label"], size=11, weight="800", fill="#9a3412")

    # Main wall windows NORTH of west wing
    d.kors_win(100, -270, 120, 140, single=False)
    d.kors_win(100, -550, 120, 140, single=False)
    d.text(160, -95, "Trapp", size=10, weight="700", fill="#64748b")
    if cfg["keep_gard_win"]:
        d.kors_win(305, -270, 60, 140, single=True)
        d.kors_win(305, -550, 60, 140, single=True)
        d.text(335, -95, "Gard./Bod", size=9.2, weight="700", fill="#64748b")
    else:
        # Clean clapboard where old Gard/Bod window was (west wing moved north to Y=3,50)
        d.text(282, -200, "Ren vegg", size=9.2, weight="700", fill="#94a3b8")
        d.text(282, -186, "(Gard. utgår)", size=8.2, weight="600", fill="#94a3b8")

    # Main wall windows SOUTH of west wing (FIXED 1947 position: 920..1040!)
    d.kors_win(920, -270, 120, 140, single=False)
    d.text(980, -95, "Spisestue", size=10, weight="700", fill="#64748b")
    d.kors_win(920, -550, 120, 140, single=False)
    d.text(980, -376, "Sofastue 2.etg", size=10, weight="700", fill="#64748b")

    # South Veranda glimpse (right)
    d.rect(TOTAL_L, -320, 230, 20, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(TOTAL_L + 210, -300, 14, 278, fill="#ffffff", stroke="#334155", sw=1.5)
    draw_picket_railing(d, TOTAL_L, TOTAL_L + 230, 320, 102)
    d.text(TOTAL_L + 115, -438, "Syd-veranda 2,30 m", size=9.8, weight="700", fill="#047857")

    # --- WEST WING (1.etg Stue + 2.etg Covered West Veranda + Gable) ---
    # +20 cm exterior insulation cladding zone on north & south edges (light cyan tint + vertical edge line!)
    d.rect(wy1 - ext_iso, -320, ext_iso, 320, fill="#bae6fd", opacity=0.60, stroke="#0284c7", sw=1.4)
    d.rect(wy2, -320, ext_iso, 320, fill="#bae6fd", opacity=0.60, stroke="#0284c7", sw=1.4)

    # Cast shadow on right
    d.rect(wy2 + ext_iso, -315, 18, 315, fill="#94a3b8", opacity=0.30)

    # 1.etg Stue outer wall (frame width wy1..wy2)
    d.rect(wy1, -320, w_cw, 320, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(wy1, -320, w_cw, 280)
    d.rect(wy1, -40, w_cw, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # Centered 3-bay on 1.etg Stue: M6×14 + M16×23 (160 cm double veranda door!) + M6×14
    post = 16 if w_cw <= 420 else 24
    d_x1 = wmid - 80
    d_x2 = wmid + 80
    d.kors_win(d_x1 - post - 60, -270, 60, 140, single=True)
    d.french_door_kors(d_x1, -270, 160, 228)
    d.kors_win(d_x2 + post, -270, 60, 140, single=True)

    # 2.etg OPEN COVERED WEST VERANDA (Z=320..610)
    d.rect(wy1, -Z_EAVES, w_cw, Z_EAVES - 320, fill="#e2e8f0", opacity=0.38, stroke="#334155", sw=1.2)
    # Recessed 2.etg 160 cm veranda door aligned 100 % above 1.etg door!
    d.french_door_kors(d_x1, -550, 160, 228)
    # Fascia beam + 2 corner columns + white picket railing
    d.rect(wy1 - 4, -320, w_cw + 8, 22, fill="#ffffff", stroke="#0f172a", sw=2.0)
    d.rect(wy1 + 4, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(wy2 - 22, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, wy1 + 22, wy2 - 22, 320, 102)
    ver_m2 = (w_cw / 100.0) * 3.0

    # Cross-gable triangle (exact pitch deg, 60 cm eaves overhang!)
    z_rw = -z_ridge_wing
    z_ov_w = -(Z_EAVES - 60.0 * t_wing)
    d.poly([(wy1 - 60, z_ov_w), (wmid, z_rw), (wy2 + 60, z_ov_w)], fill="#ffffff", stroke="#0f172a", sw=2.8)
    for sy in range(-615, int(z_rw) + 8, -22):
        frac = (-sy - (-z_ov_w)) / (z_ridge_wing - (-z_ov_w))
        hw = (w_cw / 2.0 + 60) * (1.0 - frac) - 12
        if hw > 16:
            d.line(wmid - hw, sy, wmid + hw, sy, stroke="#e2e8f0", sw=0.9)
    # Dark roof verge along gable
    d.poly([
        (wy1 - 64, z_ov_w + 2), (wmid, z_rw - 15), (wy2 + 64, z_ov_w + 2),
        (wy2 + 52, z_ov_w + 12), (wmid, z_rw + 4), (wy1 - 52, z_ov_w + 12),
    ], fill="#1e293b", stroke="#0f172a", sw=2)

    # Crisp label inside white gable triangle + bright pill label above ridge on dark roof!
    d.text(wmid, z_ov_w - 22, f"Overbygd Vest-veranda {ver_m2:.1f} m²", size=11.0, weight="800", fill="#047857")
    pitch_txt = f"{deg:.1f}° tverrgavl · møne {z_ridge_wing/100:.2f} m" if deg != 25.0 else f"25° tverrgavl · møne {z_ridge_wing/100:.2f} m"
    d.rect(wmid - 118, z_rw - 42, 236, 22, fill="#0f172a", opacity=0.88, stroke=cfg["pill_border"], sw=1.4)
    d.text(wmid, z_rw - 27, pitch_txt, size=11.0, weight="800", fill="#ffffff")

    # Highlight clearance between insulated south corner (wy2+20) & SV window (920), AND eave tip (wy2+60) vs 920!
    sv_iso_gap = 920 - (wy2 + ext_iso)
    gap_col = "#dc2626" if sv_iso_gap < 45 else "#059669"
    # Horizontal clearance line at Z = 195 (middle of 1.etg window)
    d.line(wy2 + ext_iso, -195, 920, -195, stroke=gap_col, sw=2.4)
    d.line(wy2 + ext_iso, -206, wy2 + ext_iso, -184, stroke=gap_col, sw=2.2)
    d.line(920, -206, 920, -184, stroke=gap_col, sw=2.2)
    mid_g = (wy2 + ext_iso + 920) / 2.0
    d.rect(mid_g - 26, -234, 52, 22, fill="#ffffff", stroke=gap_col, sw=1.4)
    d.text(mid_g, -219, f"{sv_iso_gap:.0f} cm", size=10.2, weight="800", fill=gap_col)

    # Flag eave overlap on Alt C!
    if wy2 + 60 > 920:
        d.line(wy2 + 60, z_ov_w + 6, wy2 + 60, -548, stroke="#dc2626", sw=2.0, dash="4,3")
        d.rect(wy2 + 72, -622, 198, 36, fill="#fef2f2", stroke="#dc2626", sw=1.6)
        d.text(wy2 + 171, -607, "OBS: 60 cm takutstikk går", size=9.6, weight="800", fill="#b91c1c")
        d.text(wy2 + 171, -593, "7 cm OVER SV-vindu 2.etg!", size=9.6, weight="800", fill="#b91c1c")

    # Slate terrace strip at base
    d.rect(0, -22, TOTAL_L + 230, 22, fill="#64748b", opacity=0.78, stroke="#334155", sw=1.4)

    # Exact bottom dimension chain (NORD | VEST-FLØY | SØR)
    d.dim_h(-NORTH_D, 0, 58, "2,10 m", color="#ea580c", bold=True)
    d.dim_h(0, wy1, 58, f"{wy1/100:.2f} m (NV)", color="#059669", bold=True)
    d.dim_h(wy1, wy2, 58, f"{w_cw/100:.2f} m stamme ({(w_cw-42)/100:.2f} m innv.)", color="#0f172a", bold=True)
    d.dim_h(wy2, TOTAL_L, 58, f"{(TOTAL_L-wy2)/100:.2f} m (SV)", color=gap_col, bold=True)


def build_west_facade_comparison():
    W_CANVAS, H_CANVAS = 2040, 3180
    els = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_CANVAS} {H_CANVAS}" width="{W_CANVAS}" height="{H_CANVAS}">',
        '<defs><style>text { font-family: "Inter", "Segoe UI", system-ui, sans-serif; }</style></defs>',
        f'<rect width="{W_CANVAS}" height="{H_CANVAS}" fill="#f1f5f9"/>',
    ]

    # Top banner
    els.append(f'<rect x="0" y="0" width="{W_CANVAS}" height="122" fill="#0f172a"/>')
    els.append('<text x="48" y="48" font-size="30" font-weight="800" fill="#ffffff">Myrteveien 6 — Fasade VEST: Sammenligning av I DAG vs. ALT A vs. ALT C</text>')
    els.append('<text x="48" y="82" font-size="16" font-weight="600" fill="#cbd5e1">100 % loddrett linjert (Nord = venstre, Sør = høyre) · Viser eksakt takvinkel (32,7° vs 25°), mønehøyde, +20 cm utv. etterisolering (lys blå), pipe &amp; SV-vindu</text>')
    els.append('<text x="48" y="106" font-size="14" font-weight="700" fill="#93c5fd">Alle tre har 160 × 230 cm dobbel verandadør (≥150 cm åpning) i både 1. etg og 2. etg + symmetriske 60×140 sidevinduer</text>')

    variants = [
        {
            "title": "1. REFERANSE — I DAG (Konsolidering · Stue 25,4 m² · 4,07 m stamme → 3,65 m innv.)",
            "badge": "Stue 25,4 m² · 32,7° tak · 4,15 | 4,07 | 3,44 m",
            "badge_bg": "#475569",
            "pill_border": "#94a3b8",
            "wy1": 415.0, "wy2": 822.0, "deg": 32.7,
            "keep_gard_win": True,
            "pipe_label": "Orig. pipe (+33 cm klar av kilrenne!)",
            "note": "Stue 25,4 m² · M/ 20 cm utv. isol.: 3,95 | 4,47 | 3,24 m · Harmonisk 32,7° gavl + 78 cm luft til SV-vindu + Gard./Bod-vinduer beholdt — men smal 3,65 m stue.",
            "note_col": "#334155",
            "py": 146,
        },
        {
            "title": "2. ALT A & ALT B — Utvide +65 cm NORDover (Stue 29,0 / 27,9 m² · 4,72 m stamme → 4,30 m innv.)",
            "badge": "Stue 29,0 / 27,9 m² · 32,7° tak · 3,50 | 4,72 | 3,44 m",
            "badge_bg": "#059669",
            "pill_border": "#34d399",
            "wy1": 350.0, "wy2": 822.0, "deg": 32.7,
            "keep_gard_win": False,
            "pipe_label": "Orig. pipe (+33 cm klar — UENDRET!)",
            "note": "IDENTISK FASADE FOR ALT A (29,0 m²) & ALT B (27,9 m² + 3,2 m² L-Walk-in): M/ isol.: 3,30 | 5,12 | 3,24 m (kun 6 cm fra symmetri!), 32,7° gavl, 14,2 m² Veranda & 78 cm til SV-vindu!",
            "note_col": "#047857",
            "py": 1152,
        },
        {
            "title": "3. ALT C — Utvide +40 cm NORDover (Stue 27,7 m² · 4,47 m stamme → 4,05 m innv.)",
            "badge": "Stue 27,7 m² · 32,7° tak · 3,75 | 4,47 | 3,44 m",
            "badge_bg": "#d97706",
            "pill_border": "#fbbf24",
            "wy1": 375.0, "wy2": 822.0, "deg": 32.7,
            "keep_gard_win": False,
            "pipe_label": "Orig. pipe (+33 cm klar — UENDRET!)",
            "note": "Stue 27,7 m² (+2,3 m²) · M/ 20 cm utv. isol.: 3,55 | 4,87 | 3,24 m · Full 32,7° gavl (7,53 m møne), 13,4 m² Veranda, uendret pipeklaring, 78 cm til SV-vindu & kompakt 2,9 m² Walk-in!",
            "note_col": "#047857",
            "py": 2158,
        },
    ]

    CARD_W, CARD_H = 1968, 982
    scale = 1.08
    # Align X = 0 across ALL 3 rows identically!
    ox_common = 356.0  # puts -260 at ~75 px, 1430 at ~1900 px

    for v in variants:
        px, py = 36, v["py"]
        els.append(f'<rect x="{px}" y="{py}" width="{CARD_W}" height="{CARD_H}" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
        els.append(f'<path d="M {px+14} {py} L {px+CARD_W-14} {py} Q {px+CARD_W} {py} {px+CARD_W} {py+14} L {px+CARD_W} {py+58} L {px} {py+58} L {px} {py+14} Q {px} {py} {px+14} {py} Z" fill="#f8fafc"/>')
        els.append(f'<line x1="{px}" y1="{py+58}" x2="{px+CARD_W}" y2="{py+58}" stroke="#e2e8f0" stroke-width="1.5"/>')
        els.append(f'<text x="{px+24}" y="{py+38}" font-size="21" font-weight="800" fill="#0f172a">{esc(v["title"])}</text>')

        bw = max(430, int(len(v["badge"]) * 8.6 + 44))
        els.append(f'<rect x="{px+CARD_W-bw-20}" y="{py+13}" width="{bw}" height="32" rx="16" fill="{v["badge_bg"]}"/>')
        els.append(f'<text x="{px+CARD_W-bw/2-20}" y="{py+34}" font-size="13.5" font-weight="800" fill="#ffffff" text-anchor="middle">{esc(v["badge"])}</text>')

        # Elevation viewport
        clip_id = f'clip_w_{v["py"]}'
        els.append(f'<clipPath id="{clip_id}"><rect x="{px+18}" y="{py+66}" width="{CARD_W-36}" height="848" rx="8"/></clipPath>')
        els.append(f'<rect x="{px+18}" y="{py+66}" width="{CARD_W-36}" height="848" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.2"/>')

        # Y = 0 (ground) sits at py + 826 -> -985 * 0.76? Let's fit Z in [-985..+95] = 1080 cm into 835 px -> scale = 0.77!
        sc = 0.77
        ox_row = px + 260 + 260 * sc  # centers [-260..1430] (width 1690*0.77=1301 px) inside 1932 px!
        # Even better: use scale = 0.80 so it fills card width cleanly (1690*0.80 = 1352 px) and height (1070*0.80 = 856 px -> tight, use 0.77!)
        ox_row = px + (CARD_W - 1690 * sc) / 2.0 + 260 * sc
        oy_row = py + 66 + 985 * sc + 8

        d = ElevDraw(ox=0, oy=0, scale=1.0)
        draw_west_variant(d, v)
        els.append(f'<g clip-path="url(#{clip_id})"><g transform="translate({ox_row:.1f}, {oy_row:.1f}) scale({sc:.4f})">')
        els.extend(d.els)
        els.append('</g></g>')

        # Footer note bar
        els.append(f'<rect x="{px+18}" y="{py+924}" width="{CARD_W-36}" height="44" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.2"/>')
        els.append(f'<text x="{px+34}" y="{py+952}" font-size="14.5" font-weight="800" fill="{v["note_col"]}">{esc(v["note"])}</text>')

    # Subtle vertical dashed alignment guide across all 3 rows at Y = 920 (SV window left edge) & Y = 720 (Chimney north edge)
    # Using exact ox_row & sc!
    sc = 0.77
    ox_row = 36 + (CARD_W - 1690 * sc) / 2.0 + 260 * sc
    for x_plan, lbl, col in [(0, "Nordgavl", "#94a3b8"), (920, "SV-vindu (Y=9,20)", "#dc2626"), (1166, "Sørgavl", "#94a3b8")]:
        xg = ox_row + x_plan * sc
        els.append(f'<line x1="{xg:.1f}" y1="146" x2="{xg:.1f}" y2="3130" stroke="{col}" stroke-width="1.3" stroke-dasharray="6,6" opacity="0.45"/>')

    els.append("</svg>")
    svg_path = os.path.join(OUT_DIR, "sammenligning_fasade_vest_ac.svg")
    png_path = os.path.join(OUT_DIR, "sammenligning_fasade_vest_ac.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(els))
    print(f"Wrote {svg_path}")

    subprocess.run(
        ["inkscape", "--export-type=png", "--export-width=2040", f"--export-filename={png_path}", svg_path],
        check=True,
    )
    print(f"Wrote {png_path}")


if __name__ == "__main__":
    build_west_facade_comparison()
