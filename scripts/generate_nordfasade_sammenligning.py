#!/usr/bin/env python3
"""
Generate a crisp 2-option comparison sheet for FASADE NORD (Myrteveien 6 — Konsolidering):
  - Keeps 1F & 2F north stair windows at their exact stair-aligned positions
    (1F Trapp: X=130..190 -> x_plot=676..736; 2F Hall/Trapp: X=130..250 -> x_plot=616..736)!
  - Keeps full covered entrance portal (door + sidefelt + stroller space) and 22° gable roof!

  ALT 1A — 22° saltak, 2,20 m portal + 3,92 m innebygd kjeller/utebod (= 6,12 m totalt)
  ALT 1B — 22° saltak, øvre 4 trinn av kjellertrappa 90 cm ute på østsiden
           -> 3,02 m bod + 2,50 m romslig portal m/ 90 cm barnevogn-nisje (= 5,52 m = 63,7 % gylne snitt!)

Each row displays:
  1) Large FASADE NORD elevation
  2) Synchronized 1. ETG PLANUTSNITT (showing stair, windows, door, sidefelt, stroller & basement stair)
  3) Compact SIDEPROFIL ØST (showing roof height vs 2F window + exterior basement steps in Alt 1B)

Output:
  - assets/images/drawings/sammenligning_nordfasade.svg
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc
from generate_fasader_konsolidering import (
    W_MAIN, WEST_D, NORTH_D, Z_EAVES, Z_RIDGE_MAIN, Z_RIDGE_WING,
    X_STOP, T_MAIN, draw_picket_railing,
)
from generate_vest_alternativer import PlanBuilder

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_north_base_stair_aligned(d: ElevDraw):
    """Main 8,66 m north gable + 3,00 m west wing + STAIR-ALIGNED 1F/2F Trapp windows (X=130..190 & 130..250)."""
    d.rect(-80, -960, 1340, 960, fill="#f0f9ff", opacity=0.45)
    d.rect(-80, 0, 1340, 38, fill="#dcfce7", opacity=0.8)
    d.line(-80, 0, 1260, 0, stroke="#15803d", sw=3)

    # 3,00 m WEST WING on RIGHT (x_plot = 866..1166)
    d.rect(W_MAIN, -320, WEST_D, 320, fill="#f8fafc", stroke="#1e293b", sw=2.4)
    d.siding(W_MAIN, -320, WEST_D, 280)
    d.rect(W_MAIN, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.solid_door(951, -270, 100, 230, glass_top=True)
    d.rect(961, -254, 80, 146, fill="#dbeafe", stroke="#475569", sw=1.2)
    d.line(961, -198, 1041, -198, stroke="#ffffff", sw=3.0)
    d.text(1001, -284, "Verandadør NV", size=9.2, weight="800", fill="#0369a1")
    d.rect(W_MAIN, -320, WEST_D, 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(W_MAIN + WEST_D - 24, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, W_MAIN, W_MAIN + WEST_D - 24, 320, 102)
    d.poly([(W_MAIN - X_STOP, -Z_RIDGE_WING), (W_MAIN + WEST_D + 60, -Z_RIDGE_WING),
            (W_MAIN + WEST_D + 60, -595), (W_MAIN, -595)], fill="#1e293b", stroke="#0f172a", sw=2.1)
    for ry in range(int(-Z_RIDGE_WING) + 24, -595, 28):
        d.line(W_MAIN, ry, W_MAIN + WEST_D + 56, ry, stroke="#334155", sw=0.9)

    # Original chimney behind north gable
    d.rect(636, -905, 95, 195, fill="#7c2d12", stroke="#431407", sw=2.1)
    d.rect(630, -915, 107, 11, fill="#475569", stroke="#0f172a", sw=1.4)

    # Main 8,66 m NORTH GABLE (x_plot = 0..866)
    d.poly([(0, 0), (W_MAIN, 0), (W_MAIN, -Z_EAVES), (433, -Z_RIDGE_MAIN), (0, -Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -Z_EAVES, W_MAIN, Z_EAVES - 40)
    d.rect(0, -40, W_MAIN, 40, fill="#64748b", stroke="#334155", sw=1.5)
    z_ov_m = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(-60, z_ov_m), (433, -Z_RIDGE_MAIN - 16), (W_MAIN + 60, z_ov_m),
            (W_MAIN + 46, z_ov_m + 12), (433, -Z_RIDGE_MAIN + 6), (-46, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=1.9)

    # EXACT STAIR-ALIGNED NORTH WINDOWS (unchanged from Konsolidering!)
    # 1F Trapp M6×14:       X_plan = 130..190 -> x_plot = 676..736 (right on east stair landing!)
    # 2F Hall/Trapp M12×14: X_plan = 130..250 -> x_plot = 616..736 (flushes 100 % over 1F Trapp!)
    d.kors_win(676, -270, 60, 140, single=True)
    d.text(706, -95, "Trapp (uendret)", size=8.6, weight="700", fill="#047857")
    d.kors_win(616, -550, 120, 140, single=False)
    d.text(676, -568, "Hall / Trapp 2.etg", size=9.2, weight="700", fill="#047857")
    d.kors_win(373, -768, 120, 110, single=False)

    # Dashed golden-ratio guide on 8,66 m main gable (61,8 % = 535 cm)
    d.line(535, -605, 535, 18, stroke="#d97706", sw=1.4, dash="7,5")
    d.text(535, -616, "φ = 61,8 % (5,35 m)", size=8.6, weight="800", fill="#d97706")

    # Slate patio NV
    d.rect(W_MAIN, -22, WEST_D, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(W_MAIN + WEST_D / 2, -6, "Skiferplatting NV", size=8.8, weight="700", fill="#ffffff")


def draw_plan_snippet(ox: float, oy: float, scale: float, variant: str):
    """Synchronized 1. etg north plan snippet (X=0..970, Y=-250..260) showing stair, sluse, portal, stroller & basement stair."""
    pb = PlanBuilder(ox=0, oy=0)
    wo = 21
    ann_t = 18

    if variant == "1A":
        px1, px2 = 254, 474       # 2,20 m portal + 3,92 m enclosed bod = 6,12 m
        door_x1, door_x2 = 328, 428
        sf_x1, sf_x2 = 428, 462   # 34 cm sidefelt east of door
        vogn_x, vogn_w = 266, 56
        ext_steps = False
    else:
        px1, px2 = 314, 564       # 2,50 m portal + 3,02 m enclosed bod = 5,52 m (63,7 % gylne snitt!)
        door_x1, door_x2 = 334, 434
        sf_x1, sf_x2 = 434, 468   # 34 cm sidefelt east of door (inside Felles sluse 252..470!)
        vogn_x, vogn_w = 486, 62  # 90 cm wide stroller bay EAST of door in front of solid WC wall!
        ext_steps = True

    py1 = -210

    # Background frame
    pb.rect(-35, -265, 1020, 540, fill="#ffffff", stroke="#cbd5e1", sw=1.8, rx=8)

    # 1) Open covered entrance portal
    pb.rect(px1, py1, px2 - px1, -py1, fill="#f1f5f9", stroke="#334155", sw=2.2)
    pb.rect(px1 + 5, py1 + 5, 15, 15, fill="#ffffff", stroke="#0f172a", sw=1.6)
    pb.rect(vogn_x, -176, vogn_w, 98, fill="#e0f2fe", stroke="#0284c7", sw=1.5, rx=8)
    pb.text(vogn_x + vogn_w / 2, -124, "Barnevogn", size=7.6, weight="800", fill="#0369a1", rotate=-90)
    # Ø 1,50 m circle in front of door
    cx_c, cy_c = (door_x1 + door_x2) / 2, -110
    sx, sy = pb.p(cx_c, cy_c)
    pb.els.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="72" fill="none" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="5,4"/>')
    pb.text((px1 + px2) / 2, py1 - 14, f"Portal {(px2 - px1)/100:.2f} × 2,10 m", size=9.2, weight="800", fill="#0369a1")

    # 2) Enclosed Kjeller + Utebod (px2..866)
    pb.rect(px2, py1, 866 - px2, -py1, fill="#334155", stroke="#0f172a", sw=2.4)
    pb.rect(px2 + ann_t, py1 + ann_t, 866 - px2 - 2 * ann_t, -py1 - ann_t, fill="#f8fafc", stroke="#334155", sw=1.5)
    pb.rect(px2 + ann_t, py1 + ann_t, 866 - px2 - 2 * ann_t, 92, fill="#fefce8", opacity=0.84)
    pb.line(px2 + ann_t, -100, 764 if not ext_steps else 848, -100, stroke="#475569", sw=2.0)

    if not ext_steps:
        pb.text((px2 + 866) / 2, -146, "Utebod (~3,4 m²)", size=8.8, weight="800", fill="#854d0e")
        pb.basement_stairs_h(546, -98, 218, 94)
        pb.text(655, -24, "Kjellertrapp inne (Ø→V)", size=8.0, weight="800", fill="#334155")
        pb.door(866 - ann_t / 2, -70, 100, "v_up_right", wall_t=ann_t)
        pb.window_h(610, 730, py1 + ann_t / 2, ann_t)
        pb.text((px2 + 866) / 2, py1 - 14, "Bod + kjeller 3,92 m", size=9.2, weight="800", fill="#ea580c")
    else:
        pb.text((px2 + 866) / 2, -146, "Utebod (~2,7 m²)", size=8.8, weight="800", fill="#854d0e")
        # 7 lower steps inside (X=586..764) + door at X=866 leading from 4 upper exterior steps (X=866..956)!
        pb.basement_stairs_h(586, -98, 178, 94)
        pb.text(675, -24, "Nedre løp inne", size=7.8, weight="800", fill="#334155")
        pb.door(866 - ann_t / 2, -100, 90, "v_up_right", wall_t=ann_t)
        # Exterior 4 steps (90 cm outside east wall -> 6,0 m left to east boundary!)
        pb.rect(866, -96, 90, 96, fill="#e2e8f0", stroke="#475569", sw=1.8)
        for sx_st in [888, 910, 932]:
            pb.line(sx_st, -96, sx_st, 0, stroke="#64748b", sw=1.3)
        pb.text(911, -24, "4 utetrinn", size=7.8, weight="800", fill="#047857")
        pb.text(911, -12, "(90 cm øst)", size=7.2, weight="700", fill="#047857")
        # Centered 120 cm window in 3,02 m bod north wall (X=655..775)
        pb.window_h(655, 775, py1 + ann_t / 2, ann_t)
        pb.text((px2 + 866) / 2, py1 - 14, "Bod + kjeller 3,02 m", size=9.2, weight="800", fill="#ea580c")

    # 3) Main house north strip (1. etg: Trapp, Felles sluse, WC, Bad 1.etg — 100 % UNCHANGED!)
    pb.rect(0, 0, 866, 252, fill="#ffffff", stroke="#0f172a", sw=2.6)
    pb.rect(wo, wo, 252 - wo, 252 - wo, fill="#f8fafc", opacity=0.9)
    pb.rect(252, wo, 470 - 252, 140 - wo, fill="#ffedd5", opacity=0.75)
    pb.rect(470, wo, 604 - 470, 140 - wo, fill="#eff6ff", opacity=0.92)
    pb.rect(604, wo, 866 - wo - 604, 252 - wo, fill="#eff6ff", opacity=0.88)

    pb.wall_v(252, wo, 252, 12)
    pb.wall_v(470, wo, 140, 14, fill="#c2410c")
    pb.wall_h(252, 604, 140, 14, fill="#c2410c")
    pb.wall_v(604, wo, 252, 12)

    pb.stairs_u(27, 27, 212, 212, floor=1)
    # Exact unchanged 1F Trapp window X=130..190 (plus dashed marker for 2F Hall/Trapp 130..250!)
    pb.window_h(130, 190, wo / 2, wo)
    pb.line(130, -14, 250, -14, stroke="#059669", sw=2.4, dash="5,3")
    pb.text(190, -24, "2F (130–250) / 1F (130–190)", size=7.4, weight="800", fill="#047857")

    # Entrance door (outward!) + sidefelt
    pb.door(door_x1, wo / 2, 100, "h_right_up", wall_t=wo)
    pb.window_h(sf_x1, sf_x2, wo / 2, wo)
    pb.door(470, 120, 80, "v_up_left", wall_t=14)
    pb.door(416, 140, 90, "h_left_down", wall_t=14)

    # Dashed 22° roof outline (+20 cm E/W, +30 cm N)
    mid_x = (px1 + 866) / 2.0
    pb.rect(px1 - 20, py1 - 30, (866 + 20) - (px1 - 20), -py1 + 30, fill="none", stroke="#0284c7", sw=1.7, dash="8,5")
    pb.line(mid_x, py1 - 30, mid_x, 0, stroke="#0284c7", sw=1.7, dash="8,5")

    pb.text(98, 134, "Trapp", size=9.5, weight="800", fill="#0f172a")
    pb.text(355, 76, "SLUSE", size=9.2, weight="800", fill="#c2410c")
    pb.text(536, 76, "WC", size=9.5, weight="800", fill="#0f172a")
    pb.text(730, 134, "Bad 1.etg", size=10.5, weight="800", fill="#0f172a")
    pb.text(460, -244, f"1. ETG PLANUTSNITT — {variant} (innvendige vegger 100 % uendret!)", size=10.0, weight="800", fill="#0f172a")
    return [f'<g transform="translate({ox:.1f}, {oy:.1f}) scale({scale:.3f})">', *pb.els, "</g>"]


def draw_side_profile_east(d: ElevDraw, z_eaves: float, z_top: float, ext_steps: bool, accent: str):
    """East side-elevation snippet showing 22° roof height vs 2F window (+ 4 exterior steps in Alt 1B)."""
    d.rect(-30, -660, 560, 660, fill="#f0f9ff", opacity=0.40)
    d.rect(-30, 0, 560, 32, fill="#dcfce7", opacity=0.8)
    d.line(-30, 0, 530, 0, stroke="#15803d", sw=2.6)

    # North end of main house east facade (x = 0..210)
    d.rect(0, -Z_EAVES, 210, Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(0, -Z_EAVES, 210, Z_EAVES - 40)
    d.rect(0, -40, 210, 40, fill="#64748b", stroke="#334155", sw=1.4)
    d.kors_win(18, -270, 120, 140, single=False)
    d.kors_win(18, -550, 120, 140, single=False)
    d.rect(-18, -640, 240, 50, fill="#1e293b", stroke="#0f172a", sw=1.8)

    # 2,10 m north annex east wall (x = 210..420)
    d.rect(210, -z_eaves, NORTH_D, z_eaves, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(210, -z_eaves, NORTH_D, z_eaves - 40)
    d.rect(210, -40, NORTH_D, 40, fill="#475569", stroke="#1e293b", sw=1.4)
    d.solid_door(280, -252, 100, 212, glass_top=True)

    if ext_steps:
        # Low concrete cheek wall + 4 neat sunken steps in front of east door
        d.rect(272, -32, 118, 32, fill="#94a3b8", stroke="#334155", sw=1.5)
        d.text(331, -12, "Nedtrapping 4 trinn", size=7.8, weight="800", fill="#ffffff")

    # 22° gable roof seen from east
    ov_n = 30.0
    d.rect(210, -z_top, NORTH_D + ov_n, z_top - z_eaves + 10, fill="#1e293b", stroke="#0f172a", sw=2.0)
    for ry in range(int(-z_top) + 22, int(-z_eaves) + 4, 24):
        d.line(214, ry, 210 + NORTH_D + ov_n - 4, ry, stroke="#334155", sw=0.9)

    d.line(142, -410, 470, -410, stroke="#059669", sw=1.2, dash="5,4")
    d.text(350, -418, "Underkant 2.etg vindu (4,10 m)", size=8.0, weight="700", fill="#047857")

    d.line(476, 0, 476, -z_top, stroke=accent, sw=1.6)
    d.line(469, 0, 483, 0, stroke=accent, sw=1.6)
    d.line(469, -z_top, 483, -z_top, stroke=accent, sw=1.6)
    d.text(486, -z_top / 2, f"{z_top/100:.2f} m", size=9.5, weight="800", fill=accent, anchor="start")
    d.text(245, -645, "SIDEPROFIL ØST (22°)", size=11.0, weight="800", fill="#0f172a")


def draw_row(svg_els, oy: float, badge: str, title: str, subtitle: str,
             variant: str, px_l: float, px_r: float, accent: str, bullets: list):
    s = 0.64
    d_n = ElevDraw(ox=110, oy=oy, scale=s)
    draw_north_base_stair_aligned(d_n)

    z_eaves = 290.0
    pitch = 22.0
    t_p = math.tan(math.radians(pitch))
    nx_mid = px_r / 2.0
    z_top = z_eaves + nx_mid * t_p
    ov = 20.0
    z_ov = -(z_eaves - ov * t_p)

    # Enclosed bod/kjeller (x_plot = 0..px_l)
    d_n.rect(0, -z_eaves, px_l, z_eaves, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d_n.siding(0, -z_eaves, px_l, z_eaves - 40)
    d_n.rect(0, -40, px_l, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    win_x = (px_l - 120.0) / 2.0
    d_n.kors_win(win_x, -264, 120, 140, single=False)
    d_n.text(px_l / 2.0, -72, f"Kjeller + Bod ({px_l/100:.2f} m)", size=9.2, weight="700", fill="#475569")

    # Open covered portal (px_l..px_r)
    d_n.rect(px_l, -z_eaves, px_r - px_l, z_eaves - 22, fill="#e2e8f0", opacity=0.30)
    if variant == "1A":
        # 2,20 m portal (392..612): sidefelt 404..438 + door 438..538 + stroller 544..596 (58 cm netto)
        d_n.rect(404, -264, 34, 224, fill="#f8fafc", stroke="#334155", sw=1.3)
        d_n.rect(409, -252, 24, 144, fill="#dbeafe", stroke="#475569", sw=1.0)
        d_n.line(409, -204, 433, -204, stroke="#ffffff", sw=2.2)
        d_n.line(409, -158, 433, -158, stroke="#ffffff", sw=2.2)
        d_n.solid_door(438, -264, 100, 224, glass_top=True)
        d_n.rect(546, -128, 48, 86, fill="#e0f2fe", stroke="#0284c7", sw=1.2)
        d_n.text(570, -84, "Vogn", size=7.8, weight="800", fill="#0369a1")
    else:
        # 2,50 m portal (302..552): stroller bay 318..388 (EAST of door, in front of solid WC wall!) + sidefelt 398..432 + door 432..532!
        d_n.rect(322, -128, 60, 86, fill="#e0f2fe", stroke="#0284c7", sw=1.4)
        d_n.text(352, -84, "Vogn", size=8.0, weight="800", fill="#0369a1")
        d_n.rect(398, -264, 34, 224, fill="#f8fafc", stroke="#334155", sw=1.3)
        d_n.rect(403, -252, 24, 144, fill="#dbeafe", stroke="#475569", sw=1.0)
        d_n.line(403, -204, 427, -204, stroke="#ffffff", sw=2.2)
        d_n.line(403, -158, 427, -158, stroke="#ffffff", sw=2.2)
        d_n.solid_door(432, -264, 100, 224, glass_top=True)
        # Subtle exterior 4-step indicator sticking east of bod (x_plot = -90..0)
        d_n.rect(-72, -34, 72, 34, fill="#94a3b8", stroke="#334155", sw=1.4)
        d_n.text(-36, -42, "4 trinn øst", size=7.6, weight="800", fill="#047857")

    # Portal columns, level header beam & slab
    d_n.rect(px_l, -z_eaves, 15, z_eaves - 22, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d_n.rect(px_r - 15, -z_eaves, 15, z_eaves - 22, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d_n.rect(px_l, -z_eaves, px_r - px_l, 14, fill="#ffffff", stroke="#1e293b", sw=1.5)
    d_n.rect(px_l, -22, px_r - px_l, 22, fill="#94a3b8", stroke="#334155", sw=1.5)
    d_n.text((px_l + px_r) / 2.0, -278, f"Portal {(px_r - px_l)/100:.2f} m", size=8.6, weight="800", fill="#0369a1")

    # 22° symmetric gable roof
    d_n.poly([(0, -z_eaves), (nx_mid, -z_top), (px_r, -z_eaves)], fill="#ffffff", stroke="#0f172a", sw=2.2)
    for sy in range(int(-z_eaves) - 24, int(-z_top) + 10, -24):
        frac = (-sy - z_eaves) / (z_top - z_eaves)
        hw = nx_mid * (1.0 - frac) - 8
        if hw > 14:
            d_n.line(nx_mid - hw, sy, nx_mid + hw, sy, stroke="#e2e8f0", sw=0.85)
    d_n.poly([(-ov, z_ov), (nx_mid, -z_top - 13), (px_r + ov, z_ov),
              (px_r + ov - 9, z_ov + 9), (nx_mid, -z_top + 4), (-ov + 9, z_ov + 9)],
             fill="#1e293b", stroke="#0f172a", sw=1.8)
    d_n.text(nx_mid - 20, -z_top - 24, f"22° saltak — møne {z_top/100:.2f} m", size=9.8, weight="800", fill=accent)

    # Clear window gap arrow between west column (px_r) and unchanged 1F Trapp window (x = 676)!
    gap_wall = 676 - px_r
    gap_roof = 676 - (px_r + ov)
    d_n.line(px_r + 4, -180, 672, -180, stroke="#059669", sw=1.8)
    d_n.line(px_r + 4, -188, px_r + 4, -172, stroke="#059669", sw=1.8)
    d_n.line(672, -188, 672, -172, stroke="#059669", sw=1.8)
    d_n.text((px_r + 676) / 2.0, -193, f"{gap_wall:.0f} cm", size=8.4, weight="800", fill="#047857")
    d_n.text((px_r + 676) / 2.0, -162, f"({gap_roof:.0f} fri tak)", size=7.2, weight="700", fill="#047857")

    # Bottom dimensions + Golden Ratio %
    pct_ann = 100.0 * px_r / W_MAIN
    pct_free = 100.0 - pct_ann
    pct_bod = 100.0 * px_l / px_r
    pct_port = 100.0 - pct_bod
    d_n.dim_h(0, px_l, 54, f"{px_l/100:.2f} m ({pct_bod:.0f}%)", color="#ea580c", bold=True)
    d_n.dim_h(px_l, px_r, 54, f"{(px_r-px_l)/100:.2f} m ({pct_port:.0f}%)", color="#0369a1", bold=True)
    d_n.dim_h(px_r, W_MAIN, 54, f"{(W_MAIN-px_r)/100:.2f} m ({pct_free:.0f}%)", color="#047857", bold=True)
    d_n.dim_h(W_MAIN, W_MAIN + WEST_D, 54, "3,00 m vest", color="#475569")
    d_n.dim_h(0, px_r, 94, f"Tilbygg: {px_r/100:.2f} m = {pct_ann:.1f} % av 8,66 m gavl", color=accent, bold=True)

    # Row header banner
    top_y = oy - 680
    svg_els.append(f'<rect x="44" y="{top_y}" width="2112" height="60" fill="#ffffff" stroke="{accent}" stroke-width="2.5" rx="10"/>')
    svg_els.append(f'<rect x="44" y="{top_y}" width="132" height="60" fill="{accent}" rx="10"/>')
    svg_els.append(f'<text x="110" y="{top_y + 38}" font-size="22" font-weight="800" fill="#ffffff" text-anchor="middle">{esc(badge)}</text>')
    svg_els.append(f'<text x="196" y="{top_y + 27}" font-size="21" font-weight="800" fill="#0f172a">{esc(title)}</text>')
    svg_els.append(f'<text x="196" y="{top_y + 50}" font-size="14" font-weight="600" fill="#475569">{esc(subtitle)}</text>')

    svg_els.extend(d_n.els)

    # Plan snippet (upper right) + East side profile (mid right) + compact bullet box (bottom right)
    plan_els = draw_plan_snippet(ox=1020, oy=oy - 380, scale=0.72, variant=variant)
    svg_els.extend(plan_els)

    d_e = ElevDraw(ox=1790, oy=oy - 205, scale=0.58)
    draw_side_profile_east(d_e, z_eaves, z_top, ext_steps=(variant == "1B"), accent=accent)
    svg_els.extend(d_e.els)

    # Bottom-right bullet card
    bx, by = 995, oy - 165
    svg_els.append(f'<rect x="{bx}" y="{by}" width="1160" height="240" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    py = by + 34
    for lbl, desc in bullets:
        svg_els.append(f'<text x="{bx + 20}" y="{py}" font-size="14.5" font-weight="800" fill="{accent}">{esc("• " + lbl)}</text>')
        svg_els.append(f'<text x="{bx + 36}" y="{py + 20}" font-size="13.2" font-weight="500" fill="#334155">{esc(desc)}</text>')
        py += 50


def main():
    W, H = 2200, 1790
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="126" fill="#0f172a"/>',
        f'<rect x="0" y="120" width="{W}" height="6" fill="#059669"/>',
        f'<text x="48" y="54" font-size="33" font-weight="800" fill="#ffffff">{esc("M6 (#50) — NORDFASADE: ALT 1A vs. ALT 1B (22° SALTAK • UENDREDE TRAPPEVINDUER)")}</text>',
        f'<text x="48" y="95" font-size="18" font-weight="500" fill="#cbd5e1">{esc("Begge beholder trappevinduene eksakt over trappa (1F: X=1,30–1,90 • 2F: X=1,30–2,50), full portal (dør + sidefelt + barnevogn) og 22° saltak")}</text>',
    ]

    draw_row(
        svg, oy=860,
        badge="ALT 1A",
        title="22° saltak — 2,20 m portal + 3,92 m innebygd kjeller/utebod (= 6,12 m totalt)",
        subtitle="All kjellertrapp inne i boden • 64 % / 36 % gylne snitt i tilbygget • Møne 4,14 m (92 cm lavere enn før)",
        variant="1A", px_l=392.0, px_r=612.0, accent="#0369a1",
        bullets=[
            ("Vinduer 100 % på plass ved trappa — null kollisjon:", "64 cm fri vegg (44 cm fra vestre takkant) til uendret 1F trappevindu. 2F-vinduet går helt klart over skråtaket."),
            ("2,20 m portal med sidefelt + kompakt barnevognplass:", "100 cm ytterdør + 34 cm sidefelt øst i portalen gir ca. 58–60 cm netto nisje vest for døra (plass til smal barnevogn)."),
            ("Innebygd kjellertrapp (3,92 m) urørt:", "Hele kjellertrappa ligger under tak inne i 3,92 m-boden (utebod ~3,4 m²), 0 m utstikk på østsiden."),
            ("Proporsjon mot gylne snitt:", "Tilbygget er 6,12 m (70,7 % av 8,66 m gavl), og bod/portal deler tilbygget i 64 % / 36 % (nær φ = 61,8 / 38,2 %)."),
        ],
    )

    draw_row(
        svg, oy=1680,
        badge="ALT 1B",
        title="22° saltak + 4 utetrinn på kjellertrappa øst — 2,50 m portal & 5,52 m tilbygg (63,7 % gylne snitt!)",
        subtitle="ANBEFALT BALANSE: 30 cm BREDERE portal (90 cm barnevogn-nisje!) + 60 cm SMALERE tilbygg + 1,04 m lavere tak (møne 4,02 m)!",
        variant="1B", px_l=302.0, px_r=552.0, accent="#047857",
        bullets=[
            ("Nærmest eksakt gylne snitt på 8,66 m hovedgavl (63,7 % / 36,3 %):", "Tilbygget krymper til 5,52 m (møne 4,02 m — under 2F vindu!) med hele 124 cm fri vegg (104 cm fra takkant) til uendret 1F trappevindu!"),
            ("30 cm BREDERE portal (2,50 m) med 90 cm lun barnevogn-nisje:", "Når skilleveggen flyttes 90 cm østover, frigjøres den tette WC-veggen (X=4,70–5,64) til en romslig 90 cm tørr barnevogn-nisje i le øst for døra!"),
            ("Kun 4 øvre trinn (~90 cm) utenfor østveggen:", "Fortsatt 6,0 m til ny østgrense (min. 4,0 m), hele kjellerdøra + nedre løp + ~2,7 m² utebod forblir tørt innebygd under tak!"),
            ("Innvendige vegger i 1. etg & 2. etg 100 % uendret:", "Både trapp, trappevinduer, Felles sluse, WC, Bad 1.etg og bærekonstruksjon forblir akkurat som i dag."),
        ],
    )

    svg.append("</svg>")
    out = os.path.join(OUT_DIR, "sammenligning_nordfasade.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
