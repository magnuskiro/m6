#!/usr/bin/env python3
"""
Generate all 4 architectural facade elevations (Vest, Øst, Sør, Nord) for
Myrteveien 6 — ALTERNATIV 3 SYMMETRISK (4,30 | 6,00 | 4,30 m = 14,60 m total length):
  - Mirrors the 4,30 m north flank onto the south side (+2,94 m south extension beyond 11,66 m)
  - 6,00 m wide x 3,00 m deep west cross-wing (y = 4,30 .. 10,30 m, mid = 7,30 m)
  - Cross-wing ridge at Z = 8,38 m (EXACTLY 50 cm below main ridge 8,88 m -> 37,2° pitch)
  - Centered double French veranda door on 1F west cross-wing, 3 windows on 2F, smaller 90x94 cm west loft window
  - Exact 3D chimney clearance (original chimney x=135..230, y=720..775):
      * South valley clears chimney by +46,4 cm perpendicular (61 cm along Y)!
      * North valley clears chimney by +73,1 cm perpendicular!
  - Alt 1 1-story 2,10 m NORTH EXTENSION RESTORED (parallel 32,7° saltak, 4,85 m enclosed Bod/Kjeller + Vindfang
    + 1,50 m covered portico on right = 6,35 m total, 1 centered 110/210 east door for Kjeller/Bod, NO external
    east-wall basement stair, full-height Bad 1. etg east window, Vaskerom inside 1. etg NW!)
  - MAIN ENTRY DOOR MOVED TO MAIN NORTH WALL inside the 1,50 m covered portico to the right of the enclosed
    north extension (under the north extension's roof, facing north — matching render_4hjorner_nordvest.jpg!)
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1400.0     # 4,30 + 5,40 + 4,30 m = 14,00 m! (+2,34 m syd • 100 % gjenbruk av 4,30 m norddel!)
FLANK = 430.0        # Existing 4,30 m north flank untouched & mirrored south!
WY1 = 430.0
WY2 = 970.0          # 5,40 m cross-wing -> ridge WMID = 700 cm = +20,0 cm NORTH of chimney (y=720..775)!
WMID = 700.0
WEST_D = 280.0
ND = 210.0           # Alt 1: 2,10 m 1-story north extension (Bod/Kjeller + Vindfang + 2,30 m stately portal)
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN  # 888.0 cm
Z_RIDGE_WING = Z_RIDGE_MAIN - 45.0       # 843.0 cm (-45 cm -> 40,8° -> +14,2 cm fri klaring på BEGGE sider av pipa!)
X_STOP = (Z_RIDGE_WING - Z_EAVES) / T_MAIN  # 362.9 cm


def draw_west_alt3_sym(d: ElevDraw):
    """FASADE VEST — 100% SYMMETRIC 4,30 | 6,00 | 4,30 m + restored 2,10 m Alt 1 north ext (door on north wall under roof!)."""
    d.rect(-250, -1030, 1810, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-250, 0, 1810, 42, fill="#dcfce7", opacity=0.8)
    d.line(-250, 0, 1560, 0, stroke="#15803d", sw=3)

    # Restored Alt 1 2,10 m 1-story north extension (left, y = -210..0):
    # Viewed from West we look INTO the open 1,50 m covered portico toward the west wall of Vindfang (recessed),
    # with front corner column, steps up from west/north, and the main entry door tucked on the MAIN NORTH WALL under roof!
    d.rect(-ND, -290, ND, 290, fill="#f1f5f9", stroke="#334155", sw=2)
    d.siding(-ND, -290, ND, 250)
    # Recessed shaded portico depth indicator (clean blank west wall on north extension — no west window!)
    d.rect(-ND + 18, -285, ND - 18, 245, fill="#cbd5e1", opacity=0.22)
    # Porch slab + 2 entry steps on west side
    d.rect(-ND, -40, ND, 40, fill="#94a3b8", stroke="#334155", sw=1.5)
    d.rect(-155, -24, 140, 12, fill="#cbd5e1", stroke="#475569", sw=1.2)
    d.rect(-140, -12, 110, 12, fill="#e2e8f0", stroke="#475569", sw=1.2)
    # Front-west corner white column supporting the parallel 32,7° saltak
    d.rect(-ND + 12, -285, 16, 245, fill="#ffffff", stroke="#334155", sw=1.6)
    d.poly([(-ND - 18, -285), (0, -285), (0, -494), (-ND - 18, -494)], fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(-470, -285, 30):
        d.line(-ND - 15, ry, -2, ry, stroke="#334155", sw=1)
    d.text(-ND / 2, -512, "Inngang på nordvegg", size=10, weight="700", fill="#ea580c")

    # Main wall (0..1460) + subtle orange dashed line showing existing 11,66 m south wall!
    d.rect(0, -610, TOTAL_L, 610, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -610, TOTAL_L, 570)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.line(1166, -610, 1166, 0, stroke="#ea580c", sw=1.8, dash="8,6", opacity=0.75)
    d.text(1166, -15, "Eksist. 11,66", size=10, weight="700", fill="#ea580c")

    # Main roof (32,7°, ridge -888) with 2 100% SYMMETRIC skylights centered over the two 4,30 m flanks!
    d.poly([(-35, -600), (TOTAL_L + 35, -600), (TOTAL_L + 35, -888), (-35, -888)], fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-32, ry, TOTAL_L + 32, ry, stroke="#334155", sw=1)
    d.rect(160, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)
    d.rect(TOTAL_L - 270, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)

    # Original chimney (y=720..775 -> cleanly SOUTH of cross-wing ridge WMID=700 (+20 cm north) & +19,2 cm perp clear of south valley!)
    d.rect(720, -922, 55, 165, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(714, -932, 67, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(748, -950, "Orig. pipe (møne +20 cm nord • sør-gradrenne +19,2 cm klar sør • +14,2 cm bjelkeklaring begge sider!)", size=11.5, weight="700", fill="#9a3412")

    # 100% MIRRORED FLANK WINDOWS across both 4,30 m flanks (reuses existing 4,30 m north wing untouched!)
    for (ya, wb, lbl_n1, lbl_s1) in [
        (70, 120, "Trapp", "Spisestue"),
        (250, 116, "Vask (Alt 1)", "Spisestue"),
    ]:
        d.kors_win(ya, -248, wb, 145, single=False)
        d.kors_win(ya, -528, wb, 145, single=False)
        d.text(ya + wb / 2, -75, lbl_n1, size=10, weight="700", fill="#64748b")
        ym = TOTAL_L - ya - wb
        d.kors_win(ym, -248, wb, 145, single=False)
        d.kors_win(ym, -528, wb, 145, single=False)
        d.text(ym + wb / 2, -75, lbl_s1, size=10, weight="700", fill="#64748b")

    # 5,40 m WEST CROSS-WING (y = 430..970, mid = 700, ridge = -843 = -45 cm below main ridge, 40,8°!)
    w_cw = WY2 - WY1  # 540 cm
    d.rect(WY2, -605, 22, 605, fill="#94a3b8", opacity=0.35)
    d.rect(WY1, -610, w_cw, 610, fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(WY1, -610, w_cw, 570)
    d.rect(WY1, -40, w_cw, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # 1F: flanking 130 cm kors-sprosse windows + CENTERED 130 cm double French veranda door (flush w/ 2F center window!)
    d.kors_win(WY1 + 51, -255, 130, 155, single=False)
    d.french_door_kors(WY1 + 205, -255, 130, 215)
    d.kors_win(WY1 + 359, -255, 130, 155, single=False)
    # 2F: keep all 3 crisp symmetrical 130 cm kors-sprosse windows!
    for wx in [WY1 + 51, WY1 + 205, WY1 + 359]:
        d.kors_win(wx, -530, 130, 150, single=False)

    # Tall 40,8° gable triangle (peak at -843 = -45 cm below main ridge -888!)
    z_rw = -Z_RIDGE_WING
    d.poly([(WY1 - 24, -590), (WMID, z_rw), (WY2 + 24, -590)], fill="#ffffff", stroke="#0f172a", sw=3)
    for sy in range(-620, int(z_rw) + 8, -24):
        frac = (-sy - 590) / (Z_RIDGE_WING - 590.0)
        hw = (w_cw / 2.0 + 24) * (1.0 - frac) - 10
        if hw > 20:
            d.line(WMID - hw, sy, WMID + hw, sy, stroke="#e2e8f0", sw=0.9)
    # Smaller, well-proportioned west loft gable window (90 x 94 cm)
    d.kors_win(WMID - 45, -736, 90, 94, single=False)
    d.poly([(WY1 - 35, -583), (WMID, z_rw - 16), (WY2 + 35, -583), (WY2 + 20, -573), (WMID, z_rw + 6), (WY1 - 20, -573)], fill="#1e293b", stroke="#0f172a", sw=2)

    # -45 cm ridge-step callout cleanly in open sky on right
    d.line(WMID, z_rw, TOTAL_L + 75, z_rw, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 35, -888, TOTAL_L + 75, -888, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 75, -888, TOTAL_L + 75, z_rw, stroke="#1d4ed8", sw=1.8)
    d.line(TOTAL_L + 66, -888, TOTAL_L + 84, -888, stroke="#1d4ed8", sw=1.8)
    d.line(TOTAL_L + 66, z_rw, TOTAL_L + 84, z_rw, stroke="#1d4ed8", sw=1.8)
    d.text(TOTAL_L + 94, -860, "-45 cm", size=13, weight="700", fill="#1d4ed8", anchor="start")

    # Slate terraces on ground line (4,30 m SW/south slate terrace + neat slate step under centered west veranda door; lawn on NW!)
    d.rect(WY1 + 190, -20, 160, 20, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(WMID, -5, "Skifertrinn", size=9, weight="700", fill="#ffffff")
    d.rect(WY2, -22, FLANK + 100, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(WY2 + FLANK / 2, -6, "Skiferterrasse SV/sør (4,30 m + 4,0 m sør)", size=10, weight="700", fill="#ffffff")

    d.dim_h(-ND, 0, 70, "2,10 m", color="#ea580c", bold=True)
    d.dim_h(0, WY1, 70, "4,30 m (eksist. nord!)", color="#059669", bold=True)
    d.dim_h(WY1, WY2, 70, "5,40 m (tilpasset pipe • 90×94 loft)", color="#0f172a", bold=True)
    d.dim_h(WY2, TOTAL_L, 70, "4,30 m (speilet syd!)", color="#1d4ed8", bold=True)
    d.dim_h(0, TOTAL_L, 120, "14,00 m hovedlengde (+2,34 m syd • 100 % gjenbruk av 4,30 m nord • +14,2 cm bjelkeklaring på begge sider av pipa!)", color="#ea580c", bold=True)
    d.dim_v(-265, -888, 0, "8,9 m møne", bold=True, dx=-20)
    d.text(630, -1065, "FASADE VEST — ALT 3 SYMMETRISK (4,30 | 5,40 | 4,30 m = 14,00 m)", size=23, weight="800", fill="#0f172a")
    d.text(630, -1032, "100 % gjenbruk av eksist. 4,30 m norddel • 5,40 m tverrfløy (40,8° / -45 cm) • Møne +20 cm N & gradrenne +19,2 cm S for pipe!", size=11.5, weight="600", fill="#1d4ed8")


def draw_east_alt3_sym(d: ElevDraw):
    """FASADE ØST — Alt 3 Symmetric with restored ALT 1 NORTH END (2,10 m north ext, 1 centered east door,
    NO external east-wall basement stair, full-height 124x145 Bad 1. etg window!).
    x_plot = 1460 - y (South = 0, Main North = 1460, North ext = 1460..1670)."""
    d.rect(-80, -1030, 1830, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-80, 0, 1830, 42, fill="#dcfce7", opacity=0.8)
    d.line(-80, 0, 1750, 0, stroke="#15803d", sw=3)

    # Chimney top peeking behind ridge (x_plot = 1400 - 775..720 = 625..680)
    d.rect(625, -922, 55, 36, fill="#7c2d12", stroke="#431407", sw=2)
    d.rect(620, -932, 65, 10, fill="#475569", stroke="#0f172a", sw=1.3)
    d.text(652, -948, "Pipetopp (bak mønet)", size=12, weight="700", fill="#9a3412")

    # Main wall (0..1400) + orange dashed line at existing south wall (x_plot = 234)
    d.rect(0, -610, TOTAL_L, 610, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -610, TOTAL_L, 570)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.line(234, -610, 234, 0, stroke="#ea580c", sw=1.8, dash="8,6", opacity=0.75)

    # Main roof (32,7°) + 5 aligned skylights directly over the 5 vertical east window axes!
    d.poly([(-35, -600), (TOTAL_L + 35, -600), (TOTAL_L + 35, -888), (-35, -888)], fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-32, ry, TOTAL_L + 32, ry, stroke="#334155", sw=1)

    # 5 clean vertical window axes along 14,00 m east wall — ALL 5 1F windows FULL HEIGHT!
    axes = [
        (160, "Kjøkken sør", "Sov 4"),
        (430, "Kjøkken nord", "Sov 3"),
        (695, "Sov (1.etg)", "Sov 2"),
        (920, "Sov/Pult", "Bad 2.etg"),
        (1180, "Bad 1.etg", "Hovedsov"),
    ]
    for cx, lbl1, lbl2 in axes:
        d.rect(cx - 55, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)
        d.kors_win(cx - 62, -248, 124, 145, single=False)
        d.text(cx, -75, lbl1, size=10, weight="700", fill="#64748b")
        if cx == 920:
            d.kors_win(cx - 62, -528, 62, 145, single=True)
            d.text(cx - 31, -355, lbl2, size=10, weight="700", fill="#64748b")
        else:
            d.kors_win(cx - 62, -528, 124, 145, single=False)
            d.text(cx, -355, lbl2, size=10, weight="700", fill="#64748b")

    # RESTORED ALT 1: 2,10 m 1-story north extension flush on right (x_plot = 1400..1610) with 1 centered external door!
    d.rect(TOTAL_L, -290, ND, 290, fill="#ffffff", stroke="#0f172a", sw=2.5)
    d.siding(TOTAL_L, -290, ND, 250)
    d.rect(TOTAL_L, -40, ND, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.solid_door(TOTAL_L + 58, -245, 96, 205, glass_top=True)
    d.text(TOTAL_L + 106, -260, "Kjeller / Bod (110/210)", size=11, weight="700", fill="#475569")
    d.poly([(TOTAL_L, -285), (TOTAL_L + ND + 19, -285), (TOTAL_L + ND + 19, -494), (TOTAL_L, -494)], fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(-470, -285, 30):
        d.line(TOTAL_L + 2, ry, TOTAL_L + ND + 16, ry, stroke="#334155", sw=1)

    d.rect(-80, -22, 80, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.6)
    d.text(-40, -6, "Skifer", size=10, weight="700", fill="#ffffff")

    d.dim_h(0, 234, 70, "+2,34 m syd", color="#ea580c", bold=True)
    d.dim_h(234, TOTAL_L, 70, "11,66 m (eksisterende)", bold=True)
    d.dim_h(TOTAL_L, TOTAL_L + ND, 70, "2,10 m nord (Alt 1)", color="#ea580c", bold=True)
    d.dim_h(0, TOTAL_L, 120, "14,00 m hovedlengde (5 fulle vindusakser + 5 takvinduer • ren østfasade uten utv. kjellertrapp!)", color="#1d4ed8", bold=True)
    d.text(770, -1065, "FASADE ØST — ALT 3 SYMMETRISK (Alt 1-nordende: 14,00 m + 2,10 m)", size=23, weight="800", fill="#0f172a")
    d.text(800, -1032, "5 stramme kors-sprosse-akser (full høyde på Bad 1.etg!) • 1 sentrert kjeller-/boddør i 2,10 m nord-tilbygg", size=13, weight="600", fill="#059669")


def draw_south_alt3_sym(d: ElevDraw):
    """FASADE SØR — Alt 3 Symmetric (8,66 m + 3,00 m west wing, Z=8,38 m ridge, white picket balcony, 4 m slate)."""
    d.rect(-400, -1020, 1380, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-400, 0, 1380, 42, fill="#dcfce7", opacity=0.8)
    d.line(-400, 0, 980, 0, stroke="#15803d", sw=3)

    d.rect(-WEST_D, -610, WEST_D, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(-WEST_D, -610, WEST_D, 570)
    d.rect(-WEST_D, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.kors_win(-205, -248, 130, 145, single=False)
    d.kors_win(-205, -528, 130, 145, single=False)
    d.poly([(-WEST_D - 28, -590), (-WEST_D - 28, -Z_RIDGE_WING), (X_STOP, -Z_RIDGE_WING), (0, -590)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    d.rect(135, -922, 95, 160, fill="#7c2d12", stroke="#431407", sw=2.5)
    d.rect(128, -932, 109, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(182, -950, "Orig. pipe 95 cm (møne +20 cm nord • gradrenne +19,2 cm sør!)", size=12, weight="700", fill="#9a3412")

    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)

    d.kors_win(105, -248, 130, 145, single=False)
    d.french_door_kors(353, -250, 160, 210)
    d.kors_win(631, -248, 130, 145, single=False)
    d.kors_win(105, -528, 130, 145, single=False)
    d.french_door_kors(353, -530, 160, 208)
    d.rect(249, -302, 14, 280, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(603, -302, 14, 280, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(243, -322, 380, 20, fill="#ffffff", stroke="#1e293b", sw=2.0)
    d.rect(243, -424, 380, 8, fill="#ffffff", stroke="#334155", sw=1.3)
    d.rect(243, -334, 380, 7, fill="#ffffff", stroke="#334155", sw=1.3)
    for px in range(252, 620, 15):
        d.rect(px, -416, 6, 82, fill="#ffffff", stroke="#475569", sw=0.9)
    d.text(433, -545, "Sydbalkong 8,2 m² (3,80 × 2,15 m • hvitt tre-spilerekkverk)", size=10, weight="700", fill="#1d4ed8")
    d.kors_win(631, -528, 130, 145, single=False)
    d.kors_win(375, -768, 116, 115, single=False)

    d.rect(-WEST_D, -22, WEST_D + 866, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.8)
    d.text((866 - WEST_D) / 2, -6, "Skiferterrasse sør — 4,0 m dyp (går 4,30 m rundt SV-hjørnet til tverrfløy!)", size=12, weight="700", fill="#ffffff")

    d.dim_h(-WEST_D, 0, 70, "2,80 m vest", color="#1d4ed8", bold=True)
    d.dim_h(0, 866, 70, "8,66 m (hovedbredde)", bold=True)
    d.text(275, -1065, "FASADE SØR — ALT 3 SYMMETRISK (+2,34 m syd-forlengelse)", size=23, weight="800", fill="#0f172a")
    d.text(275, -1032, "5,40 m tverrfløy (møne -45 cm / 40,8° • +20 cm nord for pipe) • 4,30 m lun SV-krok på skiferterrassen!", size=12.5, weight="600", fill="#1d4ed8")


def draw_north_alt3_sym(d: ElevDraw):
    """FASADE NORD — Restored Alt 1 2,10 m north extension (Bod/Kjeller + Vindfang + 1,50 m covered portico)
    WITH MAIN ENTRY DOOR MOVED ONTO THE MAIN NORTH WALL inside the covered portico (right of the enclosed extension,
    still 100% under the extension's parallel 32,7° gable roof — matching render_4hjorner_nordvest.jpg!)."""
    d.rect(-100, -1020, 1400, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-100, 0, 1400, 42, fill="#dcfce7", opacity=0.8)
    d.line(-100, 0, 1300, 0, stroke="#15803d", sw=3)

    # Tall Z=8,38 m 2,80 m west cross-wing on RIGHT (x_plot = 866..1146) — symmetric kors-sprosse windows 1F & 2F (veranda door is WEST only!)
    d.rect(866, -610, WEST_D, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(866, -610, WEST_D, 570)
    d.rect(866, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    dc = 866 + WEST_D / 2.0
    d.kors_win(dc - 65, -248, 130, 145, single=False)
    d.kors_win(dc - 65, -528, 130, 145, single=False)
    d.poly([(866 - X_STOP, -Z_RIDGE_WING), (866 + WEST_D + 28, -Z_RIDGE_WING), (866 + WEST_D + 28, -590), (866, -590)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    # Original chimney on west slope behind north gable (x_plot = 636..731)
    d.rect(636, -922, 95, 160, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(630, -932, 107, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(683, -950, "Orig. pipe (bak)", size=12, weight="700", fill="#9a3412")

    # Main north gable (x_plot = 0..866)
    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)

    # Main north gable windows (Trapp 62/124 flush west, NO north window on Hovedsov, centered loft window)
    d.kors_win(676, -248, 62, 145, single=True)
    d.kors_win(614, -528, 124, 145, single=False)
    d.kors_win(375, -768, 116, 115, single=False)

    # RESTORED ALT 1: 2,10 m 1-STORY NORTH EXTENSION (4,15 m enclosed Bod/Kjeller + Garderobe/Vindfang
    # + GENEROUS 2,30 m STATELY COVERED ENTRY PORTAL on right = 6,45 m total under parallel 32,7° saltak!)
    d.rect(0, -290, 415, 290, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -290, 415, 250)
    d.rect(0, -40, 415, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.kors_win(58, -238, 72, 132, single=True)      # Narrow single window (Bod / kjellerlys)
    d.kors_win(215, -242, 132, 140, single=False)   # Double kors-sprosse window (Vindfang/Garderobe)
    d.text(94, -72, "Bod / Kjeller", size=11, weight="700", fill="#64748b")
    d.text(281, -72, "Garderobe / Vindfang", size=11, weight="700", fill="#475569")

    # STATELY 2,30 m WIDE COVERED ENTRY PORTAL (x_plot = 415..645, center = 530) — 2,10 m deep under the gable roof!
    # Subtle recess shading showing deep sheltered entrance vestibule
    d.rect(415, -285, 230, 245, fill="#e2e8f0", opacity=0.35)
    # STATELY GRAND ENTRY DOOR WITH SYMMETRIC SIDELIGHTS (156 x 210 cm total: 28 + 100 + 28 cm, x = 452..608!)
    # Classical outer pediment casing + drip cap
    d.rect(444, -256, 172, 216, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(438, -264, 184, 9, fill="#f1f5f9", stroke="#1e293b", sw=1.4)
    # Left & right sidelights (26 cm each, 3 vertical glass panes matching kors-sprosse style)
    for sx in [452, 582]:
        d.rect(sx, -248, 26, 208, fill="#f8fafc", stroke="#334155", sw=1.3)
        d.rect(sx + 4, -238, 18, 125, fill="#dbeafe", stroke="#475569", sw=1.1)
        d.line(sx + 4, -196, sx + 22, -196, stroke="#ffffff", sw=2.6)
        d.line(sx + 4, -156, sx + 22, -156, stroke="#ffffff", sw=2.6)
        d.rect(sx + 4, -104, 18, 56, fill="none", stroke="#94a3b8", sw=1.0)
    # Center solid grand entry door (100 x 208 cm, x = 480..580)
    d.rect(480, -248, 100, 208, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(496, -234, 68, 72, fill="#dbeafe", stroke="#475569", sw=1.3)
    d.line(530, -234, 530, -162, stroke="#ffffff", sw=3.2)
    d.line(496, -198, 564, -198, stroke="#ffffff", sw=3.2)
    d.rect(496, -148, 68, 92, fill="none", stroke="#94a3b8", sw=1.3)
    # Pair of classic warm wall lanterns flanking the grand doorway!
    for lx in [436, 616]:
        d.rect(lx, -214, 8, 16, fill="#fbbf24", stroke="#1e293b", sw=1.2)
        d.rect(lx - 2, -218, 12, 4, fill="#1e293b")
    d.text(530, -270, "Inngang 156/210 (m/ sideglass)", size=8.5, weight="700", fill="#1d4ed8")

    # Wide stately granite/slate steps across full 2,30 m portal opening
    d.rect(415, -40, 230, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.rect(425, -26, 210, 13, fill="#94a3b8", stroke="#334155", sw=1.2)
    d.rect(438, -13, 184, 13, fill="#cbd5e1", stroke="#475569", sw=1.2)
    # Pair of classical white wooden portal columns (base + shaft + capital) framing the 2,30 m opening!
    for cx_col in [415, 627]:
        d.rect(cx_col, -285, 18, 245, fill="#ffffff", stroke="#334155", sw=1.8)
        d.rect(cx_col - 3, -54, 24, 14, fill="#f8fafc", stroke="#334155", sw=1.3)
        d.rect(cx_col - 3, -290, 24, 12, fill="#f8fafc", stroke="#334155", sw=1.3)
    # Classical header beam across portal
    d.rect(415, -294, 230, 14, fill="#ffffff", stroke="#1e293b", sw=1.6)

    # PARALLEL 32,7° SALTAK GABLE TRIANGLE (x=0..645, center 322,5, peak Z=497 — 60+ cm clear below 2F Trapp window!)
    d.poly([(0, -290), (322.5, -497), (645, -290)], fill="#ffffff", stroke="#0f172a", sw=2.6)
    for sy in [-318, -346, -374, -402, -430, -458]:
        frac = (-sy - 290) / 207.0
        hw = 322.5 * (1.0 - frac) - 10
        if hw > 20:
            d.line(322.5 - hw, sy, 322.5 + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(-28, -272), (322.5, -511), (673, -272), (658, -262), (322.5, -491), (-13, -262)], fill="#1e293b", stroke="#0f172a", sw=2)
    d.text(322.5, -527, "32,7° parallelt saltak (2,10 m nord • 2,30 m herskapelig portal!)", size=12, weight="700", fill="#ea580c")

    d.dim_h(0, 415, 70, "4,15 m (Bod + Garderobe)", color="#ea580c", bold=True)
    d.dim_h(415, 645, 70, "2,30 m (inngangsportal)", color="#1d4ed8", bold=True)
    d.dim_h(645, 866, 70, "2,21 m", color="#475569")
    d.dim_h(866, 866 + WEST_D, 70, "2,80 m vest", color="#1d4ed8", bold=True)
    d.text(560, -1065, "FASADE NORD — ALT 3 SYMMETRISK (2,30 m herskapelig inngangsportal)", size=23, weight="800", fill="#0f172a")
    d.text(560, -1032, "Romslig 2,30 × 2,10 m overbygd portal m/ 156 cm herskapelig dør + sideglass & søyler • 5,40 m kryssgavl (-45 cm)", size=12, weight="600", fill="#ea580c")


def main():
    W, H = 2860, 2040
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="135" fill="#0f172a"/>',
        f'<rect x="0" y="129" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="60" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Alle 4 fasader: ALTERNATIV 3 SYMMETRISK (4,30 | 5,40 | 4,30 m = 14,00 m)")}</text>',
        f'<text x="60" y="102" font-size="22" font-weight="500" fill="#cbd5e1">{esc("100 % gjenbruk av eksist. 4,30 m nord • 5,40×2,80 m tverrfløy (40,8° / -45 cm) • Møne +20 cm N & gradrenne +19,2 cm S for pipa")}</text>',
    ]
    d1 = ElevDraw(ox=265, oy=935, scale=0.62); draw_west_alt3_sym(d1); svg.extend(d1.els)
    d2 = ElevDraw(ox=1565, oy=935, scale=0.62); draw_east_alt3_sym(d2); svg.extend(d2.els)
    d3 = ElevDraw(ox=375, oy=1910, scale=0.68); draw_south_alt3_sym(d3); svg.extend(d3.els)
    d4 = ElevDraw(ox=1620, oy=1910, scale=0.68); draw_north_alt3_sym(d4); svg.extend(d4.els)
    svg.append("</svg>")
    out = os.path.join(OUT_DIR, "fasader_alt3_alle4.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
