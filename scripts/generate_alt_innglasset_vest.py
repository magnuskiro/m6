#!/usr/bin/env python3
"""Option study: KLASSISK GLASSVERANDA / VINTERHAGE I 2. ETG MOT VEST (14,3 m², 4,77 × 3,00 m)
Same traditional white horizontal clapboard style & korspost windows as 1. etg and the rest of the house,
packed with 7 large standard M12×14 (120 × 140 cm) korspost windows (Z = 410..550 cm — 100 % aligned w/ 2F!):
  - West wall (4,77 m): 3 × 120×140 korspost windows (42,5 | 120 | 16 | 120 | 16 | 120 | 42,5 = 477 cm — 82 % glass!)
  - South wall (3,00 m): 2 × 120×140 korspost windows (23 | 120 | 14 | 120 | 23 = 300 cm — 85 % glass!)
  - North wall (3,00 m): 2 × 120×140 korspost windows (23 | 120 | 14 | 120 | 23 = 300 cm — 85 % glass!)
  - 90 cm traditional white clapboard parapet (Z = 320..410 cm) + white upper band (Z = 550..610 cm)
  - Keeps 160 cm double glass door (M16×23) into 2F Spisestue (can be built as unheated glassveranda OR fully insulated!)

Does NOT modify any locked Konsolidering master drawings.

Outputs:
  - assets/images/drawings/alt_innglasset_2etg_plan.{svg,png}
  - assets/images/drawings/alt_innglasset_fasade_vest.{svg,png}
  - assets/images/drawings/alt_innglasset_3d_nv_sv.{svg,png}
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

# West wing 2F windows (4,77 × 3,00 m):
# West wall (Y_plan = 345..822, W = 477 cm): 3 × standard M12×14 (120×140): 42,5 | 120 | 16 | 120 | 16 | 120 | 42,5
WEST_WINS_PLAN = [
    (387.5, 507.5, False),   # M12×14 (120×140)
    (523.5, 643.5, False),   # M12×14 (120×140, sentrert!)
    (659.5, 779.5, False),   # M12×14 (120×140)
]
# In 3D (Y_3d = 1166 - Y_plan):
WEST_WINS_3D = [(1166.0 - y2, 1166.0 - y1, single) for (y1, y2, single) in reversed(WEST_WINS_PLAN)]
# South & North side walls (X = -300..0, D = 300 cm): ONLY 1 centered M12×14 (120×140) matching 1F!
SIDE_WINS_X = [(-210.0, -90.0)]


# =============================================================================
# 1. PLANTEGNING 2. ETG (klassisk glassveranda med hvit trevegg + 7 × 120×140 vinduer)
# =============================================================================
def build_plan_2etg():
    W, H = 1920, 2320
    pb = PlanBuilder(ox=530, oy=555)
    gk.draw_konsolidering_floor2(pb)

    wy1, wy2, wd, wo = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D, gk.WALL_OUT  # 345, 822, 300, 21
    wmid = (wy1 + wy2) / 2.0

    # Replace veranda railing with solid timber outer walls matching 1. etg (21 cm outer walls!)
    outer_v = [(-wd, wy1), (0, wy1), (0, wy2), (-wd, wy2)]
    inner_v = [(-wd + wo, wy1 + wo), (0, wy1 + wo), (0, wy2 - wo), (-wd + wo, wy2 - wo)]
    pb.poly(outer_v, fill="#334155", stroke="#0f172a", sw=2.8)
    pb.poly(inner_v, fill="#fffbeb", stroke="#334155", sw=1.8)

    # Cozy sunroom furniture inside 4,35 × 2,79 m (~12,1 m² innv. / 14,3 m² BTA) glassveranda!
    pb.rect(-wd + 42, wy1 + 36, 178, 66, fill="#ffffff", stroke="#475569", sw=1.5, rx=6)
    pb.rect(-wd + 42, wy1 + 36, 178, 18, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=3)
    pb.rect(-wd + 76, wy1 + 122, 110, 48, fill="#ffffff", stroke="#475569", sw=1.4, rx=4)
    pb.rect(-wd + 46, wy2 - 104, 64, 64, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)
    pb.rect(-wd + 148, wy2 - 104, 64, 64, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)

    # 100 % vertically aligned 1F = 2F windows (60 + 160 + 60 west + 1 × 120×140 north + 1 × 120×140 south!)
    for y1, y2, _ in WEST_WINS_PLAN:
        pb.window_v(-wd + wo / 2, y1, y2, wo)
    for x1, x2 in SIDE_WINS_X:
        pb.window_h(x1, x2, wy1 + wo / 2, wo)
        pb.window_h(x1, x2, wy2 - wo / 2, wo)

    # Labels
    pb.text(-wd - 20, wmid, "3 × 120×140 standard vinduer", size=9.2, weight="800", fill="#0369a1", rotate=-90)
    pb.text(-wd / 2, wy1 - 14, "1 × 120×140 (likt 1. etg)", size=8.8, weight="800", fill="#0369a1")
    pb.text(-wd / 2, wy2 + 20, "1 × 120×140 (likt 1. etg)", size=8.8, weight="800", fill="#0369a1")

    pb.rect(-wd + 30, wmid - 44, wd - 60, 82, fill="#ffffff", stroke="#0284c7", sw=1.8, rx=8, opacity=0.94)
    pb.text(-wd / 2, wmid - 19, "INNEBYGD STUE / VERANDA", size=12.2, weight="800", fill="#0369a1")
    pb.text(-wd / 2, wmid - 1, "12,1 m² innv. (14,3 m² BTA • 4,77×3,00 m)", size=10.2, weight="700", fill="#0f172a")
    pb.text(-wd / 2, wmid + 16, "3 × 120×140 vest • 1×120 nord • 1×120 sør", size=8.4, weight="700", fill="#047857")
    pb.text(-wd / 2, wmid + 30, "(glatt, ubrutt trekledning uten etasjeskille!)", size=8.2, weight="600", fill="#475569")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="136" fill="#0f172a"/>',
        f'<rect x="0" y="130" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — 2-ETG VEST-FLØY (3 STANDARD VINDUER MOT VEST)")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#bae6fd">{esc("3 × 120×140 standard korspost mot vest + 1 × 120×140 mot nord & sør • Ubrutt hvit kledning uten utvendig etasjeskille • 12,1 m² innv.")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="22.5" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — Innebygd 2. etg vest-fløy (12,1 m² innv.) • 3 × 120×140 vest + 1×120 nord + 1×120 sør</text>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 116}" width="{W - 116}" height="86" fill="#ffffff" stroke="#bae6fd" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 80}" font-size="15.5" font-weight="800" fill="#0369a1">{esc("• 100 % helhetlig kystvilla-stil: hvit liggende kledning (90 cm brystning) + 7 standard 120×140 korspost-vinduer i eksakt 230 cm overkant som resten av 2. etg!")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Kan bygges uoppvarmet (kaldsone m/ isolert 160 cm dør i X=0) ELLER fullisolert som ekstra utsiktsstue/vinterhage • Samme 32,7° tverrgavl & +33 cm pipeklaring!")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_2etg_plan.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


# =============================================================================
# 2. FASADE VEST & SØR (klassisk hvit liggende kledning + 7 × 120×140 korspost!)
# =============================================================================
def build_facade_vest_sor():
    W, H = 2960, 1280
    s = 0.80
    d_vest = ElevDraw(ox=270, oy=1075, scale=s)
    d_sor = ElevDraw(ox=1990, oy=1075, scale=s)

    orig_picket_f = gf.draw_picket_railing
    def picket_south_only(d, x1, x2, z_floor=320.0, h=102.0):
        if x1 >= 1000 or (x1 >= 200 and x1 < 300):
            orig_picket_f(d, x1, x2, z_floor, h)
    gf.draw_picket_railing = picket_south_only
    try:
        gf.draw_west_konsolidering(d_vest)
        gf.draw_south_konsolidering(d_sor)
    finally:
        gf.draw_picket_railing = orig_picket_f

    # --- WEST ELEVATION: ONE seamless continuous gable pentagon (Z=40 -> eaves -> 32,7° ridge, NO line at Z=320 or Z=610! Same as South gable!) ---
    z_rw = -gf.Z_RIDGE_WING
    z_ov_w = -(gf.Z_EAVES - 60.0 * gf.T_MAIN)
    # 1) Single continuous white gable pentagon from plinth (-40) straight up to ridge peak (z_rw) — ZERO seam between 1F/2F/Loft!
    d_vest.poly([
        (gf.WY1, -40), (gf.WY2, -40), (gf.WY2, -gf.Z_EAVES),
        (gf.WMID, z_rw), (gf.WY1, -gf.Z_EAVES),
    ], fill="#ffffff", stroke="#0f172a", sw=2.6)
    # Continuous horizontal clapboard siding from plinth (-40) to eaves (-610) AND up into the gable triangle!
    d_vest.siding(gf.WY1, -gf.Z_EAVES, gf.W_CW, gf.Z_EAVES - 40)
    for sy in range(-628, int(z_rw) + 8, -22):
        frac = (-sy - gf.Z_EAVES) / (gf.Z_RIDGE_WING - gf.Z_EAVES)
        hw = (gf.W_CW / 2.0) * (1.0 - frac) - 4
        if hw > 14:
            d_vest.line(gf.WMID - hw, sy, gf.WMID + hw, sy, stroke="#e2e8f0", sw=0.9)
    # 1.etg Stue: FULL-WIDTH 392 × 228 cm 4-panel veranda door (foldedør / 4-felts terrassedør, 100 % flush w/ 2.etg 3×120!)
    x0, y0, w0, h0 = 387.5, -270, 392.0, 228.0
    d_vest.rect(x0 - 7, y0 - 7, w0 + 14, h0 + 7, fill="#ffffff", stroke="#475569", sw=1.4)
    d_vest.rect(x0 - 11, y0 - 12, w0 + 22, 6, fill="#f1f5f9", stroke="#334155", sw=1.2)
    d_vest.rect(x0, y0, w0, h0, fill="#dbeafe", stroke="#1e293b", sw=2.0)
    # Matching solid bottom door panel (53 cm)
    d_vest.rect(x0 + 2, y0 + h0 - 55, w0 - 4, 53, fill="#f8fafc", stroke="#475569", sw=1.4)
    # 4 equal 98 cm panels (3 vertical stiles) + matching upper korspost transom line (50 cm from top)
    for k in (1, 2, 3):
        vx = x0 + k * (w0 / 4.0)
        d_vest.line(vx, y0, vx, y0 + h0, stroke="#ffffff", sw=4.5)
        d_vest.line(vx, y0, vx, y0 + h0, stroke="#334155", sw=1.3)
    hy = y0 + 50
    d_vest.line(x0, hy, x0 + w0, hy, stroke="#ffffff", sw=4.0)
    d_vest.line(x0, hy, x0 + w0, hy, stroke="#475569", sw=1.1)
    for y1, y2, single in WEST_WINS_PLAN:
        d_vest.kors_win(y1, -550, y2 - y1, 140, single=single)
    # Dark 32,7° gable roof verge (60 cm eaves overhang — identical to South gable!)
    d_vest.poly([
        (gf.WY1 - 60, z_ov_w), (gf.WMID, z_rw - 15), (gf.WY2 + 60, z_ov_w),
        (gf.WY2 + 48, z_ov_w + 11), (gf.WMID, z_rw + 4), (gf.WY1 - 48, z_ov_w + 11),
    ], fill="#1e293b", stroke="#0f172a", sw=2)
    d_vest.text(gf.WMID, -365, "2.etg: 3×120 | 1.etg: hel 392 cm 4-felts verandadør (flukter 100 %!)", size=9.4, weight="800", fill="#0369a1")

    # --- SOUTH ELEVATION: Seamless continuous 2-story white clapboard side wall (Z=40..610, NO belt trim!) ---
    d_sor.rect(-gf.WEST_D, -gf.Z_EAVES, gf.WEST_D, gf.Z_EAVES - 40, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d_sor.siding(-gf.WEST_D, -gf.Z_EAVES, gf.WEST_D, gf.Z_EAVES - 40)
    # 1.etg & 2.etg matching centered 120×140 korspost windows
    d_sor.kors_win(-210, -270, 120, 140, single=False)
    for x1, x2 in SIDE_WINS_X:
        d_sor.kors_win(x1, -550, 120, 140, single=False)
    # Re-draw dark roof side slope cleanly on top
    d_sor.poly([(-gf.WEST_D - 60, -595), (-gf.WEST_D - 60, -gf.Z_RIDGE_WING), (gf.X_STOP, -gf.Z_RIDGE_WING), (0, -595)],
               fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-gf.Z_RIDGE_WING) + 24, -595, 28):
        d_sor.line(-gf.WEST_D - 56, ry, 0, ry, stroke="#334155", sw=0.9)
    d_sor.text(-gf.WEST_D / 2, -365, "1 × 120×140 (likt 1.etg)", size=9.8, weight="800", fill="#0369a1")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="118" fill="#0f172a"/>',
        f'<rect x="0" y="112" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="54" y="52" font-size="33" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — FASADE VEST & SØR: 2-ETG VEST-FLØY (3 STANDARD VINDUER VEST)")}</text>',
        f'<text x="54" y="92" font-size="18.5" font-weight="500" fill="#bae6fd">{esc("2.etg: 3 × 120×140 (392 cm) • 1.etg: hel 392 × 228 cm 4-felts verandadør/foldedør (flukter 100 % på begge sider!) • Ubrutt gavlvegg")}</text>',
        f'<line x1="1585" y1="140" x2="1585" y2="{H - 36}" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
    ]
    svg.extend(d_vest.els)
    svg.extend(d_sor.els)
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_fasade_vest.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


# =============================================================================
# 3. 3D-MODELL: NORDVEST (NV) & SØRVEST (SV) — KLASSISK HVIT GLASSVERANDA 2. ETG!
# =============================================================================
def build_3d_classic_sunroom_view(view: str, W=1400, H=900):
    configs = {
        "nv": {
            "pos": (-2580.0, 3380.0, 960.0),
            "target": (200.0, 740.0, 310.0),
            "sun": (-0.68, 0.50, 0.53),
            "title": "NORDVEST (NV) — 2-etg vest-fløy (3 × 120×140 vest • 1×120 nord • ubrutt kledning)",
        },
        "sv": {
            "pos": (-2620.0, -2140.0, 960.0),
            "target": (240.0, 420.0, 310.0),
            "sun": (-0.72, -0.50, 0.48),
            "title": "SØRVEST (SV) — 2-etg vest-fløy (3 × 120×140 vest • 1×120 sør • ubrutt kledning)",
        },
    }
    cfg = configs[view]
    cam = Camera3D(pos=cfg["pos"], target=cfg["target"], fov_deg=36.0, cx=W / 2.0, cy=H * 0.54, width=W)
    sc = Scene3D(cam)
    sc.sun = cfg["sun"]

    g3.add_ground_and_terraces(sc)
    g3.add_main_house_shell(sc, view)
    g3.add_main_roof(sc, view)

    # Suppress open veranda railing & columns on 2F west wing, then enclose 2F in matching white clapboard + 7 korspost windows!
    orig_picket = g3.add_picket_segment
    g3.add_picket_segment = lambda *a, **kw: None
    try:
        g3.add_west_wing_and_veranda(sc, view)
    finally:
        g3.add_picket_segment = orig_picket

    wd = g3.WEST_D
    wy1, wy2 = g3.WY1_3D, g3.WY2_3D
    z_bot, z2 = 40.0, g3.Z_EAVES

    # Seamless continuous 2-story + gable pentagon West wall (X = -300, Z = 40..610..763 — ZERO seam at Z=320 or Z=610!)
    # Draw on layer=8.2 (above base gable triangle=8, below near roof slope=9!)
    sc.add_poly([
        (-wd, wy1, z_bot), (-wd, wy2, z_bot), (-wd, wy2, z2),
        (-wd, g3.WMID_3D, g3.Z_RIDGE_WING), (-wd, wy1, z2),
    ], "#ffffff", stroke="#1e293b", sw=1.9, layer=8.2)
    sc.add_siding_west(-wd, wy1, wy2, z_bot, z2, step=28, layer=8.2)
    # 1.etg: FULL-WIDTH 392 × 228 cm 4-panel veranda door (386,5..778,5 — 100 % flush w/ 2.etg 3×120!)
    xo, dy1, dy2, dz1, dz2 = -wd - 1.5, 386.5, 778.5, 42.0, 270.0
    sc.add_poly([(xo, dy1 - 6, dz1 - 6), (xo, dy2 + 6, dz1 - 6), (xo, dy2 + 6, dz2 + 6), (xo, dy1 - 6, dz2 + 6)],
                "#ffffff", stroke="#475569", sw=1.0, layer=8.4, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(xo - 0.5, dy1, dz1), (xo - 0.5, dy2, dz1), (xo - 0.5, dy2, dz2), (xo - 0.5, dy1, dz2)],
                "#475569", stroke="#1e293b", sw=1.3, layer=8.4, auto_shade=False, depth_bias=-6.0)
    sc.add_poly([(xo - 0.9, dy1 + 2, dz1 + 2), (xo - 0.9, dy2 - 2, dz1 + 2), (xo - 0.9, dy2 - 2, dz1 + 52), (xo - 0.9, dy1 + 2, dz1 + 52)],
                "#f8fafc", stroke="#64748b", sw=0.8, layer=8.4, auto_shade=False, depth_bias=-8.0)
    zm = dz2 - 50.0
    sc.add_poly([(xo - 0.8, dy1 + 2, zm), (xo - 0.8, dy2 - 2, zm), (xo - 0.8, dy2 - 2, dz2 - 2), (xo - 0.8, dy1 + 2, dz2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=8.4, auto_shade=False, opacity=0.45, depth_bias=-7.0)
    sc.add_line((xo - 1.2, dy1, zm), (xo - 1.2, dy2, zm), stroke="#ffffff", sw=2.4, layer=8.4, depth_bias=-9.0)
    for k in (1, 2, 3):
        yk = dy1 + k * ((dy2 - dy1) / 4.0)
        sc.add_line((xo - 1.2, yk, dz1), (xo - 1.2, yk, dz2), stroke="#ffffff", sw=2.4, layer=8.4, depth_bias=-9.0)
    # 2.etg: 3 × standard 120×140 korspost windows!
    for y1, y2, single in WEST_WINS_3D:
        sc.add_kors_window_west(-wd, y1, y2, 410, 550, single=single, layer=8.4)

    if view == "sv":
        # Seamless continuous 2-story South side wall (Y_3d = wy1, Z = 40..610 — ZERO belt trim!) + 1F & 2F 120×140 windows!
        sc.add_poly([(-wd, wy1, z_bot), (0, wy1, z_bot), (0, wy1, z2), (-wd, wy1, z2)],
                    "#f8fafc", stroke="#1e293b", sw=1.8, layer=5.6)
        sc.add_siding_south(wy1, -wd, 0, z_bot, z2, step=28, layer=5.6)
        sc.add_kors_window_south(wy1, -210, -90, 130, 270, layer=6.2)
        for x1, x2 in SIDE_WINS_X:
            sc.add_kors_window_south(wy1, x1, x2, 410, 550, layer=6.2)
    else:
        # Seamless continuous 2-story North side wall (Y_3d = wy2, Z = 40..610 — ZERO belt trim!) + 1F & 2F 120×140 windows!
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
    els_nv, title_nv = build_3d_classic_sunroom_view("nv", W, H)
    els_sv, title_sv = build_3d_classic_sunroom_view("sv", W, H)

    CW, CH = 2880, 1060
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="106" fill="#0f172a"/>',
        f'<rect x="0" y="100" width="{CW}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — 3D (NV & SV): 2-ETG VEST-FLØY (3 STANDARD VINDUER VEST • UBRUTT KLEDNING)")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#bae6fd">{esc("2.etg: 3 × 120×140 vest • 1.etg: hel 392 cm 4-felts verandadør/foldedør (flukter 100 %!) • 1 × 120×140 nord/sør • Hel ubrutt vestgavl")}</text>',
    ]
    for view, els, title, tx in [("nv", els_nv, title_nv, 28), ("sv", els_sv, title_sv, 1452)]:
        clip_id = f"clip_gl_{view}"
        svg.append(f'<defs><clipPath id="{clip_id}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, 128)">')
        svg.append(f'<g clip-path="url(#{clip_id})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="46" fill="#0f172a" opacity="0.88"/>')
        svg.append(f'<text x="20" y="30" font-size="18.5" font-weight="800" fill="#ffffff">{esc(title)}</text>')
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
        (build_plan_2etg(), 2400),
        (build_facade_vest_sor(), 2960),
        (build_3d_sheet(), 2880),
    ]
    for svg_path, width in svgs:
        png_path = svg_path.replace(".svg", ".png")
        subprocess.run(
            ["inkscape", "--export-type=png", f"--export-width={width}", f"--export-filename={png_path}", svg_path],
            check=True,
        )
        print(f"Exported {png_path}")


if __name__ == "__main__":
    main()
