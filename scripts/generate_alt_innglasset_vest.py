#!/usr/bin/env python3
"""ALT B — 2-ETASJES INNEBYGD VEST-FLØY (3 × 100×140 over 80 + 160 dør + 80 • 352 cm • 62,5 cm hjørner)
Komplett tegningspakke uten å endre låste hovedtegninger:
  1. assets/images/drawings/alt_innglasset_plan_1etg_2etg.{svg,png}  (Komplett 1. + 2. etg planløsning)
  2. assets/images/drawings/alt_innglasset_fasader_alle4.{svg,png}   (Alle 4 fasader: Vest, Øst, Sør, Nord)
  3. assets/images/drawings/alt_innglasset_3d_nv_sv.{svg,png}        (3D-modeller NV & SV)
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
import generate_konsolidering as gk
import generate_fasader_konsolidering as gf
import generate_3d_konsolidering as g3
from generate_fasader_alle4 import ElevDraw
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# ALT B West wing windows (Y_plan = 345..822, W = 477 cm):
# 2.etg: 62,5 | 100 | 26 | 100 | 26 | 100 | 62,5 = 477 cm (352 cm span)
WEST_WINS_2F_PLAN = [
    (407.5, 507.5, False),
    (533.5, 633.5, False),
    (659.5, 759.5, False),
]
WEST_WINS_2F_3D = [(1166.0 - y2, 1166.0 - y1, single) for (y1, y2, single) in reversed(WEST_WINS_2F_PLAN)]

# 1.etg: 62,5 | 80 | 16 | 160 dør | 16 | 80 | 62,5 = 477 cm (352 cm span — 100 % flush w/ 2.etg!)
WEST_WINS_1F_PLAN = [
    (407.5, 487.5, True),
    (679.5, 759.5, True),
]
WEST_DOOR_1F_PLAN = (503.5, 663.5)
WEST_WINS_1F_3D = [(1166.0 - y2, 1166.0 - y1, single) for (y1, y2, single) in reversed(WEST_WINS_1F_PLAN)]
WEST_DOOR_1F_3D = (1166.0 - WEST_DOOR_1F_PLAN[1], 1166.0 - WEST_DOOR_1F_PLAN[0])  # 502.5 .. 662.5

# Side walls (South & North, X = -300..0): 1 centered M12×14 (120×140) in both 1F & 2F
SIDE_WINS_X = [(-210.0, -90.0)]


# =============================================================================
# 1. KOMPLETT PLANLØSNING (1. ETG + 2. ETG — ALT B)
# =============================================================================
def build_plan_1etg_2etg():
    W, H = 3360, 2380
    pb1 = PlanBuilder(ox=555, oy=560)
    pb2 = PlanBuilder(ox=2180, oy=560)
    gk.draw_konsolidering_floor1(pb1)
    gk.draw_konsolidering_floor2(pb2)

    wy1, wy2, wd, wo = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D, gk.WALL_OUT  # 345, 822, 300, 21
    wmid = (wy1 + wy2) / 2.0

    # --- 1. ETG OVERLAY: Update west wing outer wall windows to ALT B (80 + 160 door + 80) ---
    pb1.rect(-wd, wy1 + wo, wo, (wy2 - wy1) - 2 * wo, fill="#334155", stroke="#0f172a", sw=2.2)
    for y1, y2, _ in WEST_WINS_1F_PLAN:
        pb1.window_v(-wd + wo / 2, y1, y2, wo)
    # 160 cm double French door opening & swing arcs
    dy1, dy2 = WEST_DOOR_1F_PLAN
    pb1.rect(-wd - 2, dy1, wo + 4, dy2 - dy1, fill="#fffbeb", stroke="none", sw=0)
    pb1.line(-wd + wo / 2, dy1, -wd + wo / 2, dy2, stroke="#0284c7", sw=3.2)
    pb1.text(-wd - 24, wmid, "ALT B: 80 + 160 dør + 80 (352 cm)", size=9.0, weight="800", fill="#059669", rotate=-90)

    # --- 2. ETG OVERLAY: Enclose 2F west wing with solid 21 cm walls + 3 × 100×140 west + 1×120 N/S ---
    outer_v = [(-wd, wy1), (0, wy1), (0, wy2), (-wd, wy2)]
    inner_v = [(-wd + wo, wy1 + wo), (0, wy1 + wo), (0, wy2 - wo), (-wd + wo, wy2 - wo)]
    pb2.poly(outer_v, fill="#334155", stroke="#0f172a", sw=2.8)
    pb2.poly(inner_v, fill="#fffbeb", stroke="#334155", sw=1.8)

    # Cozy sunroom furniture inside 4,35 × 2,79 m (12,1 m² innv. / 14,3 m² BTA)
    pb2.rect(-wd + 42, wy1 + 36, 178, 66, fill="#ffffff", stroke="#475569", sw=1.5, rx=6)
    pb2.rect(-wd + 42, wy1 + 36, 178, 18, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=3)
    pb2.rect(-wd + 76, wy1 + 122, 110, 48, fill="#ffffff", stroke="#475569", sw=1.4, rx=4)
    pb2.rect(-wd + 46, wy2 - 104, 64, 64, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)
    pb2.rect(-wd + 148, wy2 - 104, 64, 64, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)

    for y1, y2, _ in WEST_WINS_2F_PLAN:
        pb2.window_v(-wd + wo / 2, y1, y2, wo)
    for x1, x2 in SIDE_WINS_X:
        pb2.window_h(x1, x2, wy1 + wo / 2, wo)
        pb2.window_h(x1, x2, wy2 - wo / 2, wo)

    pb2.text(-wd - 20, wmid, "ALT B: 3 × 100×140 (352 cm)", size=9.2, weight="800", fill="#059669", rotate=-90)
    pb2.text(-wd / 2, wy1 - 14, "1 × 120×140 (likt 1. etg)", size=8.8, weight="800", fill="#0369a1")
    pb2.text(-wd / 2, wy2 + 20, "1 × 120×140 (likt 1. etg)", size=8.8, weight="800", fill="#0369a1")

    pb2.rect(-wd + 28, wmid - 44, wd - 56, 84, fill="#ffffff", stroke="#059669", sw=1.9, rx=8, opacity=0.95)
    pb2.text(-wd / 2, wmid - 19, "INNEBYGD STUE / VERANDA", size=12.0, weight="800", fill="#047857")
    pb2.text(-wd / 2, wmid - 1, "12,1 m² innv. (14,3 m² BTA • 4,77×3,00 m)", size=10.0, weight="700", fill="#0f172a")
    pb2.text(-wd / 2, wmid + 16, "ALT B: 3×100 vest • 1×120 nord • 1×120 sør", size=8.4, weight="700", fill="#059669")
    pb2.text(-wd / 2, wmid + 31, "(hel ubrutt vestgavl • 62,5 cm hjørner)", size=8.2, weight="600", fill="#475569")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="142" fill="#0f172a"/>',
        f'<rect x="0" y="136" width="{W}" height="6" fill="#059669"/>',
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — ALT B: KOMPLETT PLANLØSNING (1. + 2. ETASJE)")}</text>',
        f'<text x="64" y="106" font-size="21" font-weight="500" fill="#a7f3d0">{esc("2-etg innebygd vest-fløy (12,1 m² innv.) • 2.etg: 3×100 vest + 1×120 N/S • 1.etg: 80 + 160 dør + 80 (flukter 100 %!) • Kott/Loft Nord m/ kottdør")}</text>',
        f'<g transform="translate({W - 115}, 71)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 10,14 0,6 -10,14" fill="#ffffff"/>'
        '<text x="0" y="29" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="860" y="198" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE — Rett 27,5 m² Stue (80 + 160 dør + 80 vest) • 210×80 Hall-skap + Bøttekott • 2,55 m portal</text>',
        f'<text x="2550" y="198" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — Innebygd 2-etg vest-fløy (3×100 vest) • 3 soverom • Kott / Loft Nord (70×140 kottdør)</text>',
        f'<line x1="1685" y1="168" x2="1685" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="64" y="{H - 118}" width="{W - 128}" height="88" fill="#ffffff" stroke="#a7f3d0" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="96" y="{H - 80}" font-size="16" font-weight="800" fill="#047857">{esc("• ALT B (352 cm fluktende bredde • 62,5 cm hjørner): 2.etg 3 × 100×140 (M10×14) rett over 1.etg 80 + 160 verandadør + 80 (M8/M16) • 1 × 120×140 mot nord og sør i begge etg.")}</text>')
    svg.append(f'<text x="96" y="{H - 46}" font-size="15.5" font-weight="600" fill="#1e293b">{esc("• 1.etg: Rett 27,5 m² stue m/ plass til 180×100 bord + 210×80 skap mot Privat Hall + skjult bøttekott • 2.etg: 12,1 m² utsiktsstue/vinterhage + 10,5 m² Kott/Loft Nord under 32,7° saltak")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_plan_1etg_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


# =============================================================================
# 2. FULL FASADEOVERSIKT (ALLE 4 FASADER — VEST, ØST, SØR, NORD — ALT B)
# =============================================================================
def build_fasader_alle4():
    W, H = 3160, 2120
    s = 0.72
    d_vest = ElevDraw(ox=280, oy=945, scale=s)
    d_ost = ElevDraw(ox=1830, oy=945, scale=s)
    d_sor = ElevDraw(ox=410, oy=1875, scale=s)
    d_nord = ElevDraw(ox=1830, oy=1875, scale=s)

    orig_picket = gf.draw_picket_railing
    def picket_south_only(ed, x1, x2, z_floor=320.0, h=102.0):
        # Keep ONLY south veranda railing (on Vest x1>=1000, on Sør 200<=x1<300)
        if x1 >= 1000 or (200 <= x1 < 300):
            orig_picket(ed, x1, x2, z_floor, h)
    gf.draw_picket_railing = picket_south_only
    try:
        gf.draw_west_konsolidering(d_vest)
        gf.draw_east_konsolidering(d_ost)
        gf.draw_south_konsolidering(d_sor)
        gf.draw_north_konsolidering(d_nord)
    finally:
        gf.draw_picket_railing = orig_picket

    # --- VEST: Seamless continuous white gable pentagon + ALT B windows (3×100 over 80+160+80) ---
    z_rw = -gf.Z_RIDGE_WING
    z_ov_w = -(gf.Z_EAVES - 60.0 * gf.T_MAIN)
    d_vest.poly([
        (gf.WY1, -40), (gf.WY2, -40), (gf.WY2, -gf.Z_EAVES),
        (gf.WMID, z_rw), (gf.WY1, -gf.Z_EAVES),
    ], fill="#ffffff", stroke="#0f172a", sw=2.6)
    d_vest.siding(gf.WY1, -gf.Z_EAVES, gf.W_CW, gf.Z_EAVES - 40)
    for sy in range(-628, int(z_rw) + 8, -22):
        frac = (-sy - gf.Z_EAVES) / (gf.Z_RIDGE_WING - gf.Z_EAVES)
        hw = (gf.W_CW / 2.0) * (1.0 - frac) - 4
        if hw > 14:
            d_vest.line(gf.WMID - hw, sy, gf.WMID + hw, sy, stroke="#e2e8f0", sw=0.9)
    for y1, y2, single in WEST_WINS_1F_PLAN:
        d_vest.kors_win(y1, -270, y2 - y1, 140, single=single)
    d_vest.french_door_kors(WEST_DOOR_1F_PLAN[0], -270, WEST_DOOR_1F_PLAN[1] - WEST_DOOR_1F_PLAN[0], 228)
    for y1, y2, single in WEST_WINS_2F_PLAN:
        d_vest.kors_win(y1, -550, y2 - y1, 140, single=single)
    d_vest.poly([
        (gf.WY1 - 60, z_ov_w), (gf.WMID, z_rw - 15), (gf.WY2 + 60, z_ov_w),
        (gf.WY2 + 48, z_ov_w + 11), (gf.WMID, z_rw + 4), (gf.WY1 - 48, z_ov_w + 11),
    ], fill="#1e293b", stroke="#0f172a", sw=2)
    d_vest.text(gf.WMID, -365, "ALT B: 3×100 over 80 + 160 dør + 80 (flukter 100 %!)", size=9.4, weight="800", fill="#047857")

    # --- SØR: Seamless continuous 2-story west wing side wall (X = -300..0) + 1×120 in 1F & 2F ---
    d_sor.rect(-gf.WEST_D, -gf.Z_EAVES, gf.WEST_D, gf.Z_EAVES - 40, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d_sor.siding(-gf.WEST_D, -gf.Z_EAVES, gf.WEST_D, gf.Z_EAVES - 40)
    d_sor.kors_win(-210, -270, 120, 140, single=False)
    d_sor.kors_win(-210, -550, 120, 140, single=False)
    d_sor.poly([(-gf.WEST_D - 60, -595), (-gf.WEST_D - 60, -gf.Z_RIDGE_WING), (gf.X_STOP, -gf.Z_RIDGE_WING), (0, -595)],
               fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-gf.Z_RIDGE_WING) + 24, -595, 28):
        d_sor.line(-gf.WEST_D - 56, ry, 0, ry, stroke="#334155", sw=0.9)
    d_sor.text(-gf.WEST_D / 2, -365, "1 × 120×140 (likt 1.etg)", size=9.6, weight="800", fill="#047857")

    # --- NORD: Seamless continuous 2-story west wing side wall on right (x_plot = 866..1166) + 1×120 in 1F & 2F ---
    d_nord.rect(gf.W_MAIN, -gf.Z_EAVES, gf.WEST_D, gf.Z_EAVES - 40, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d_nord.siding(gf.W_MAIN, -gf.Z_EAVES, gf.WEST_D, gf.Z_EAVES - 40)
    d_nord.kors_win(956, -270, 120, 140, single=False)
    d_nord.kors_win(956, -550, 120, 140, single=False)
    d_nord.poly([(gf.W_MAIN - gf.X_STOP, -gf.Z_RIDGE_WING), (gf.W_MAIN + gf.WEST_D + 60, -gf.Z_RIDGE_WING),
                 (gf.W_MAIN + gf.WEST_D + 60, -595), (gf.W_MAIN, -595)], fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-gf.Z_RIDGE_WING) + 24, -595, 28):
        d_nord.line(gf.W_MAIN, ry, gf.W_MAIN + gf.WEST_D + 56, ry, stroke="#334155", sw=0.9)
    d_nord.text(1016, -365, "1 × 120×140 (likt 1.etg)", size=9.6, weight="800", fill="#047857")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#059669"/>',
        f'<text x="58" y="54" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — ALT B: ALLE 4 FASADER (2-ETG INNEBYGD VEST-FLØY)")}</text>',
        f'<text x="58" y="95" font-size="19" font-weight="500" fill="#a7f3d0">{esc("Vest: 3 × 100×140 over 80 + 160 dør + 80 (352 cm • 62,5 cm hjørner) • Hel ubrutt vestgavl • 1 × 120×140 nord/sør • Nord-overbygg 32,7° uten loftsvindu")}</text>',
        f'<line x1="1580" y1="145" x2="1580" y2="{H - 95}" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
        f'<line x1="48" y1="1085" x2="{W - 48}" y2="1085" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
    ]
    svg.extend(d_vest.els)
    svg.extend(d_ost.els)
    svg.extend(d_sor.els)
    svg.extend(d_nord.els)

    svg.append(f'<rect x="58" y="{H - 84}" width="{W - 116}" height="58" fill="#ffffff" stroke="#a7f3d0" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="86" y="{H - 48}" font-size="16" font-weight="600" fill="#1e293b">{esc("• Alle 3 tak i eksakt parallell 32,7° (hovedtak 8,88 m • vestgavl 7,63 m m/ +33 cm pipeklaring • nord-overbygg 5,11 m) • ALT B: 62,5 | 100 | 26 | 100 | 26 | 100 | 62,5 over 62,5 | 80 | 16 | 160 | 16 | 80 | 62,5")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_fasader_alle4.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


# =============================================================================
# 3. 3D-MODELL: NORDVEST (NV) & SØRVEST (SV) — ALT B!
# =============================================================================
def build_3d_alt_b_view(view: str, W=1400, H=900):
    configs = {
        "nv": {
            "pos": (-2580.0, 3380.0, 960.0),
            "target": (200.0, 740.0, 310.0),
            "sun": (-0.68, 0.50, 0.53),
            "title": "NORDVEST (NV) — ALT B (3 × 100×140 over 80 + 160 dør + 80 • 1×120 nord • hel vestgavl)",
        },
        "sv": {
            "pos": (-2620.0, -2140.0, 960.0),
            "target": (240.0, 420.0, 310.0),
            "sun": (-0.72, -0.50, 0.48),
            "title": "SØRVEST (SV) — ALT B (3 × 100×140 over 80 + 160 dør + 80 • 1×120 sør • hel vestgavl)",
        },
    }
    cfg = configs[view]
    cam = Camera3D(pos=cfg["pos"], target=cfg["target"], fov_deg=36.0, cx=W / 2.0, cy=H * 0.54, width=W)
    sc = Scene3D(cam)
    sc.sun = cfg["sun"]

    g3.add_ground_and_terraces(sc)
    g3.add_main_house_shell(sc, view)
    g3.add_main_roof(sc, view)

    orig_picket = g3.add_picket_segment
    g3.add_picket_segment = lambda *a, **kw: None
    try:
        g3.add_west_wing_and_veranda(sc, view)
    finally:
        g3.add_picket_segment = orig_picket

    wd = g3.WEST_D
    wy1, wy2 = g3.WY1_3D, g3.WY2_3D
    z_bot, z2 = 40.0, g3.Z_EAVES

    # Seamless continuous 2-story + gable pentagon West wall (ZERO seam at Z=320 or Z=610!)
    sc.add_poly([
        (-wd, wy1, z_bot), (-wd, wy2, z_bot), (-wd, wy2, z2),
        (-wd, g3.WMID_3D, g3.Z_RIDGE_WING), (-wd, wy1, z2),
    ], "#ffffff", stroke="#1e293b", sw=1.9, layer=8.2)
    sc.add_siding_west(-wd, wy1, wy2, z_bot, z2, step=28, layer=8.2)

    # 1.etg: ALT B (80 + 160 door + 80)
    for y1, y2, single in WEST_WINS_1F_3D:
        sc.add_kors_window_west(-wd, y1, y2, 130, 270, single=single, layer=8.4)
    g3.add_kors_west_door(sc, -wd, WEST_DOOR_1F_3D[0], WEST_DOOR_1F_3D[1], 42, 270, layer=8.4)
    # 2.etg: ALT B (3 × 100×140)
    for y1, y2, single in WEST_WINS_2F_3D:
        sc.add_kors_window_west(-wd, y1, y2, 410, 550, single=single, layer=8.4)

    if view == "sv":
        sc.add_poly([(-wd, wy1, z_bot), (0, wy1, z_bot), (0, wy1, z2), (-wd, wy1, z2)],
                    "#f8fafc", stroke="#1e293b", sw=1.8, layer=5.6)
        sc.add_siding_south(wy1, -wd, 0, z_bot, z2, step=28, layer=5.6)
        sc.add_kors_window_south(wy1, -210, -90, 130, 270, layer=6.2)
        for x1, x2 in SIDE_WINS_X:
            sc.add_kors_window_south(wy1, x1, x2, 410, 550, layer=6.2)
    else:
        sc.add_poly([(-wd, wy2, z_bot), (0, wy2, z_bot), (0, wy2, z2), (-wd, wy2, z2)],
                    "#f8fafc", stroke="#1e293b", sw=1.8, layer=5.6)
        for sz in range(int(z_bot) + 28, int(z2) - 6, 28):
            sc.add_line((-wd, wy2 + 0.5, sz), (0, wy2 + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=5.6, depth_bias=-2.0, opacity=0.65)
        g3.add_kors_north(sc, wy2, -210, -90, 130, 270, single=False, is_door=False, layer=6.2)
        for x1, x2 in SIDE_WINS_X:
            g3.add_kors_north(sc, wy2, x1, x2, 410, 550, single=False, is_door=False, layer=6.2)

    chim_layer = 10 if view == "sv" else 8
    g3.add_chimney(sc, view, layer=chim_layer)
    return sc.render(), cfg["title"]


def build_3d_sheet():
    W, H = 1400, 900
    els_nv, title_nv = build_3d_alt_b_view("nv", W, H)
    els_sv, title_sv = build_3d_alt_b_view("sv", W, H)

    CW, CH = 2880, 1060
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="106" fill="#0f172a"/>',
        f'<rect x="0" y="100" width="{CW}" height="6" fill="#059669"/>',
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("M6 (#50) — ALT B: 3D-MODELL (NORDVEST & SØRVEST)")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#a7f3d0">{esc("2.etg: 3 × 100×140 vest • 1.etg: 80 + 160 dør + 80 (352 cm • 62,5 cm hjørner • flukter 100 %!) • 1 × 120×140 nord/sør • Hel ubrutt vestgavl")}</text>',
    ]
    for view, els, title, tx in [("nv", els_nv, title_nv, 28), ("sv", els_sv, title_sv, 1452)]:
        clip_id = f"clip_gl_{view}"
        svg.append(f'<defs><clipPath id="{clip_id}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, 128)">')
        svg.append(f'<g clip-path="url(#{clip_id})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="46" fill="#0f172a" opacity="0.88"/>')
        svg.append(f'<text x="20" y="30" font-size="18" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append("</g>")
        svg.append(f'<rect width="{W}" height="{H}" fill="none" stroke="#94a3b8" stroke-width="2" rx="10"/>')
        svg.append("</g>")
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_3d_nv_sv.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


def main():
    svgs = [
        (build_plan_1etg_2etg(), 2800),
        (build_fasader_alle4(), 2800),
        (build_3d_sheet(), 2600),
    ]
    for svg_path, width in svgs:
        png_path = svg_path.replace(".svg", ".png")
        subprocess.run(
            ["/usr/bin/inkscape", "--export-type=png", f"--export-width={width}", f"--export-filename={png_path}", svg_path],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        print(f"Exported {png_path}")


if __name__ == "__main__":
    main()
