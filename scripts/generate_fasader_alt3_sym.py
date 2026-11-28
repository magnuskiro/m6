#!/usr/bin/env python3
"""
Generate all 4 architectural facade elevations (Vest, Øst, Sør, Nord) for
Myrteveien 6 — ALTERNATIV 3 (SYMMETRIC 4,30 | 6,00 | 4,30 m = 14,60 m total length,
based on ALTERNATIV 1's north end: 2,10 m north extension w/ internal basement stair +
utebod + 1 centered east door, and Vaskerom inside 1. etg NW!):
  - Mirrors the 4,30 m north flank onto the south side (+2,94 m south extension beyond 11,66 m)
  - 6,00 m wide x 3,00 m deep west cross-wing (y = 4,30 .. 10,30 m, mid = 7,30 m)
  - Cross-wing ridge at Z = 8,38 m (EXACTLY 50 cm below main ridge 8,88 m -> 37,2° pitch)
  - Exact 3D chimney clearance (original chimney x=135..230, y=720..775):
      * South valley clears chimney by +46,4 cm perpendicular (61 cm along Y)!
      * North valley clears chimney by +73,1 cm perpendicular!
      * Chimney penetrates cleanly near cross-wing ridge (Z = 8,25 m)
  - 100% SYMMETRIC West facade: mirrored flanking windows (Trapp + Vaskerom NW mirrored SE/SW),
    mirrored west roof skylights, centered west loft window
  - Alt 1 North End: 2,10 m 1-story north extension (Bod + Vindfang + Portico), 1 centered
    110/210 east door for Kjeller/Bod (NO external east-wall basement stair!), full-height
    124x145 Bad 1. etg east window
  - 5 clean vertical kors-sprosse axes + 5 aligned skylights on East facade (14,60 m + 2,10 m north ext)
  - Full flush NW slate patio (4,30 m) & 4,0 m wrap-around L-shaped south/SW slate terrace (4,30 m alcove!)
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1460.0     # 4,30 + 6,00 + 4,30 m = 14,60 m!
FLANK = 430.0        # Symmetric north & south flanks
WY1 = 430.0
WY2 = 1030.0         # 6,00 m cross-wing
WMID = 730.0
WEST_D = 300.0
ND = 210.0           # Alt 1: 2,10 m 1-story north extension (Vindfang + Utebod + intern kjellernedgang)
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN  # 888.0 cm
Z_RIDGE_WING = Z_RIDGE_MAIN - 50.0       # 838.0 cm (-50 cm!)
X_STOP = (Z_RIDGE_WING - Z_EAVES) / T_MAIN  # 355.1 cm


def draw_west_alt3_sym(d: ElevDraw):
    """FASADE VEST — 100% SYMMETRIC 4,30 | 6,00 | 4,30 m (14,60 m total length) + Alt 1 2,10 m north ext."""
    d.rect(-250, -1030, 1810, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-250, 0, 1810, 42, fill="#dcfce7", opacity=0.8)
    d.line(-250, 0, 1560, 0, stroke="#15803d", sw=3)

    # Alt 1: 2,10 m 1-story north extension (left, y = -210..0)
    d.rect(-ND, -290, ND, 290, fill="#f8fafc", stroke="#334155", sw=2)
    d.siding(-ND, -290, ND, 250)
    d.rect(-ND, -40, ND, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.rect(-ND + 12, -285, 16, 245, fill="#ffffff", stroke="#334155", sw=1.6)
    d.solid_door(-ND + 68, -248, 105, 208, glass_top=True)
    d.poly([(-ND - 18, -285), (0, -285), (0, -494), (-ND - 18, -494)], fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(-470, -285, 30):
        d.line(-ND - 15, ry, -2, ry, stroke="#334155", sw=1)
    d.text(-ND / 2 + 12, -262, "Inngang 140/210", size=11, weight="700", fill="#475569")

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

    # Original chimney (y=720..775 -> virtually dead-center on 6,00 m cross-wing mid=730!)
    d.rect(720, -922, 55, 145, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(714, -932, 67, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(748, -950, "Orig. pipe (midt på tverrfløy • 46 cm klar sør / 73 cm klar nord!)", size=12, weight="700", fill="#9a3412")

    # 100% MIRRORED FLANK WINDOWS across both 4,30 m flanks!
    # North flank (0..430): Trapp (72..196) + Alt 1 Vaskerom/Gard (254..366) -> mirrored identically on South flank!
    for (ya, wb, lbl_n1, lbl_s1) in [
        (72, 124, "Trapp", "Spisestue"),
        (254, 112, "Vask (Alt 1)", "Spisestue"),
    ]:
        d.kors_win(ya, -248, wb, 145, single=False)
        d.kors_win(ya, -528, wb, 145, single=False)
        d.text(ya + wb / 2, -75, lbl_n1, size=10, weight="700", fill="#64748b")
        ym = TOTAL_L - ya - wb
        d.kors_win(ym, -248, wb, 145, single=False)
        d.kors_win(ym, -528, wb, 145, single=False)
        d.text(ym + wb / 2, -75, lbl_s1, size=10, weight="700", fill="#64748b")

    # 6,00 m WEST CROSS-WING (y = 430..1030, mid = 730, ridge = -838 = EXACTLY 50 cm below main ridge!)
    d.rect(WY2, -605, 22, 605, fill="#94a3b8", opacity=0.35)
    d.rect(WY1, -610, 600, 610, fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(WY1, -610, 600, 570)
    d.rect(WY1, -40, 600, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # 6,00 m cross-wing openings:
    # 1F: flanking kors-sprosse windows + CENTERED double French veranda door (flush w/ 2F center window!)
    d.kors_win(WY1 + 60, -255, 140, 155, single=False)
    d.french_door_kors(WY1 + 230, -255, 140, 215)
    d.kors_win(WY1 + 400, -255, 140, 155, single=False)
    # 2F: keep all 3 crisp symmetrical kors-sprosse windows!
    for wx in [WY1 + 60, WY1 + 230, WY1 + 400]:
        d.kors_win(wx, -530, 140, 150, single=False)

    # Tall 37,2° gable triangle (peak at -838 = -50 cm below main ridge -888!)
    d.poly([(WY1 - 25, -591), (WMID, -838), (WY2 + 25, -591)], fill="#ffffff", stroke="#0f172a", sw=3)
    for sy in range(-620, -830, -24):
        frac = (-sy - 591) / 247.0
        hw = 325 * (1.0 - frac) - 10
        if hw > 20:
            d.line(WMID - hw, sy, WMID + hw, sy, stroke="#e2e8f0", sw=0.9)
    # Smaller, well-proportioned west loft gable window (90 x 94 cm) centered in 6,00 m gable
    d.kors_win(WMID - 45, -734, 90, 94, single=False)
    d.poly([(WY1 - 36, -584), (WMID, -854), (WY2 + 36, -584), (WY2 + 20, -574), (WMID, -832), (WY1 - 20, -574)], fill="#1e293b", stroke="#0f172a", sw=2)

    # -50 cm ridge-step callout cleanly in open sky on right
    d.line(WMID, -838, TOTAL_L + 75, -838, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 35, -888, TOTAL_L + 75, -888, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 75, -888, TOTAL_L + 75, -838, stroke="#1d4ed8", sw=1.8)
    d.line(TOTAL_L + 66, -888, TOTAL_L + 84, -888, stroke="#1d4ed8", sw=1.8)
    d.line(TOTAL_L + 66, -838, TOTAL_L + 84, -838, stroke="#1d4ed8", sw=1.8)
    d.text(TOTAL_L + 94, -858, "-50 cm", size=13, weight="700", fill="#1d4ed8", anchor="start")

    # Mirrored slate terraces on ground line + neat slate entry step under west veranda door
    d.rect(0, -20, FLANK, 20, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(FLANK / 2, -5, "Skiferplatting NV (4,30 m til nordvegg)", size=10, weight="700", fill="#ffffff")
    d.rect(WY1 + 215, -20, 170, 20, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(WMID, -5, "Skifertrinn", size=9, weight="700", fill="#ffffff")
    d.rect(WY2, -22, FLANK + 100, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(WY2 + FLANK / 2, -6, "Skiferterrasse SV/sør (4,30 m + 4,0 m sør)", size=10, weight="700", fill="#ffffff")

    d.dim_h(-ND, 0, 70, "2,10 m", color="#ea580c", bold=True)
    d.dim_h(0, WY1, 70, "4,30 m (nord)", color="#1d4ed8", bold=True)
    d.dim_h(WY1, WY2, 70, "6,00 m (verandadør 1.etg • 90×94 loft)", color="#0f172a", bold=True)
    d.dim_h(WY2, TOTAL_L, 70, "4,30 m (speilet syd!)", color="#1d4ed8", bold=True)
    d.dim_h(0, TOTAL_L, 120, "14,60 m hovedlengde (+2,94 m syd-forlengelse • 2,10 m Alt 1 nord-tilbygg)", color="#ea580c", bold=True)
    d.dim_v(-265, -888, 0, "8,9 m møne", bold=True, dx=-20)
    d.text(630, -1065, "FASADE VEST — ALT 3 SYMMETRISK (4,30 | 6,00 | 4,30 m)", size=23, weight="800", fill="#0f172a")
    d.text(630, -1032, "100 % speilvendt vestfasade • Vaskerom inne i 1. etg NV (Alt 1) • Møne 50 cm under hovedmøne (Z=8,38 m)", size=13, weight="600", fill="#1d4ed8")


def draw_east_alt3_sym(d: ElevDraw):
    """FASADE ØST — Alt 3 Symmetric with ALT 1 NORTH END (2,10 m north ext, 1 centered east door,
    NO external east-wall basement stair, full-height 124x145 Bad 1. etg window!).
    x_plot = 1460 - y (South = 0, Main North = 1460, North ext = 1460..1670)."""
    d.rect(-80, -1030, 1830, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-80, 0, 1830, 42, fill="#dcfce7", opacity=0.8)
    d.line(-80, 0, 1750, 0, stroke="#15803d", sw=3)

    # Chimney top peeking behind ridge (x_plot = 1460 - 775..720 = 685..740)
    d.rect(685, -922, 55, 36, fill="#7c2d12", stroke="#431407", sw=2)
    d.rect(680, -932, 65, 10, fill="#475569", stroke="#0f172a", sw=1.3)
    d.text(712, -948, "Pipetopp (bak mønet)", size=12, weight="700", fill="#9a3412")

    # Main wall (0..1460) + orange dashed line at existing south wall (x_plot = 294)
    d.rect(0, -610, TOTAL_L, 610, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -610, TOTAL_L, 570)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.line(294, -610, 294, 0, stroke="#ea580c", sw=1.8, dash="8,6", opacity=0.75)

    # Main roof (32,7°) + 5 aligned skylights directly over the 5 vertical east window axes!
    d.poly([(-35, -600), (TOTAL_L + 35, -600), (TOTAL_L + 35, -888), (-35, -888)], fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-32, ry, TOTAL_L + 32, ry, stroke="#334155", sw=1)

    # 5 clean vertical window axes along 14,60 m east wall — ALL 5 1F windows FULL HEIGHT (Alt 1 north end!)
    axes = [
        (170, "Kjøkken sør", "Sov 3"),
        (455, "Kjøkken nord", "Sov 2"),
        (740, "Sov (1.etg)", "Sov/Kontor"),
        (965, "Sov/Pult", "Bad 2.etg"),
        (1240, "Bad 1.etg", "Hovedsov"),
    ]
    for cx, lbl1, lbl2 in axes:
        d.rect(cx - 55, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)
        d.kors_win(cx - 62, -248, 124, 145, single=False)
        d.text(cx, -75, lbl1, size=10, weight="700", fill="#64748b")
        if cx == 965:
            d.kors_win(cx - 62, -528, 62, 145, single=True)
            d.text(cx - 31, -355, lbl2, size=10, weight="700", fill="#64748b")
        else:
            d.kors_win(cx - 62, -528, 124, 145, single=False)
            d.text(cx, -355, lbl2, size=10, weight="700", fill="#64748b")

    # ALT 1: 2,10 m 1-story north extension flush on right (x_plot = 1460..1670) with 1 centered external door (Kjeller / Bod)!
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

    d.dim_h(0, 294, 70, "+2,94 m syd", color="#ea580c", bold=True)
    d.dim_h(294, TOTAL_L, 70, "11,66 m (eksisterende)", bold=True)
    d.dim_h(TOTAL_L, TOTAL_L + ND, 70, "2,10 m nord (Alt 1)", color="#ea580c", bold=True)
    d.dim_h(0, TOTAL_L, 120, "14,60 m hovedlengde (5 fulle vindusakser + 5 takvinduer • ren østfasade uten utv. kjellertrapp!)", color="#1d4ed8", bold=True)
    d.text(800, -1065, "FASADE ØST — ALT 3 SYMMETRISK (Alt 1-nordende: 14,60 m + 2,10 m)", size=23, weight="800", fill="#0f172a")
    d.text(800, -1032, "5 stramme kors-sprosse-akser (full høyde på Bad 1.etg!) • 1 sentrert kjeller-/boddør i 2,10 m nord-tilbygg", size=13, weight="600", fill="#059669")


def draw_south_alt3_sym(d: ElevDraw):
    """FASADE SØR — Alt 3 Symmetric (8,66 m + 3,00 m west wing, Z=8,38 m ridge, white picket balcony, 4 m slate)."""
    d.rect(-400, -1020, 1380, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-400, 0, 1380, 42, fill="#dcfce7", opacity=0.8)
    d.line(-400, 0, 980, 0, stroke="#15803d", sw=3)

    d.rect(-WEST_D, -610, WEST_D, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(-WEST_D, -610, WEST_D, 570)
    d.rect(-WEST_D, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.kors_win(-215, -248, 130, 145, single=False)
    d.kors_win(-215, -528, 130, 145, single=False)
    d.poly([(-WEST_D - 28, -591), (-WEST_D - 28, -838), (X_STOP, -838), (0, -591)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    d.rect(135, -922, 95, 160, fill="#7c2d12", stroke="#431407", sw=2.5)
    d.rect(128, -932, 109, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(182, -950, "Orig. pipe 95 cm (46 cm klar av sør-gradrenne!)", size=12, weight="700", fill="#9a3412")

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

    d.dim_h(-WEST_D, 0, 70, "3,00 m vest", color="#1d4ed8", bold=True)
    d.dim_h(0, 866, 70, "8,66 m (hovedbredde)", bold=True)
    d.text(275, -1065, "FASADE SØR — ALT 3 SYMMETRISK (+2,94 m syd-forlengelse)", size=23, weight="800", fill="#0f172a")
    d.text(275, -1032, "Tverrfløy-møne 50 cm under hovedmøne • 4,30 m lun SV-krok på skiferterrassen (speiler 4,30 m NV!)", size=13, weight="600", fill="#1d4ed8")


def draw_north_alt3_sym(d: ElevDraw):
    """FASADE NORD — Alt 3 Symmetric with ALT 1 NORTH END (Bod + Vindfang + Portico, NO external east stair roof,
    2,10 m north extension, plus tall Z=8,38 m 3,00 m west cross-wing with double veranda door & 4,30 m NV slate patio)."""
    d.rect(-100, -1020, 1400, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-100, 0, 1400, 42, fill="#dcfce7", opacity=0.8)
    d.line(-100, 0, 1300, 0, stroke="#15803d", sw=3)

    # Tall Z=8,38 m 3,00 m west cross-wing on RIGHT (x_plot = 866..1166) with double veranda door + 4,30 m NV slate patio
    d.rect(866, -610, WEST_D, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(866, -610, WEST_D, 570)
    d.rect(866, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    dc = 866 + WEST_D / 2.0
    d.french_door_kors(dc - 75, -250, 150, 210)
    d.kors_win(dc - 65, -528, 130, 145, single=False)
    d.rect(866, -22, WEST_D, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(dc, -6, "Skiferplatting NV (4,30 m)", size=10, weight="700", fill="#ffffff")
    # Tall Z = -838 (-50 cm below main ridge) north roof slope of 6,00 m cross-wing!
    d.poly([(866 - X_STOP, -838), (866 + WEST_D + 28, -838), (866 + WEST_D + 28, -591), (866, -591)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    # Original chimney on west slope behind north gable (x_plot = 866 - 230..135 = 636..731)
    d.rect(636, -922, 95, 160, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(630, -932, 107, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(683, -950, "Orig. pipe (bak)", size=12, weight="700", fill="#9a3412")

    # Main north gable (x_plot = 0..866)
    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)

    # Main north gable windows (identical to Alt 1: Trapp 62/124 flush west, NO north window on Hovedsov, centered loft window)
    d.kors_win(676, -248, 62, 145, single=True)
    d.kors_win(614, -528, 124, 145, single=False)
    d.kors_win(375, -768, 116, 115, single=False)

    # ALT 1: 1-STORY NORTH EXTENSION (2,10 m deep: Utebod/kjellernedgang + Vindfang + Portico, NO external east stair roof!)
    d.rect(0, -290, 485, 290, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -290, 485, 250)
    d.rect(0, -40, 485, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.kors_win(85, -238, 72, 132, single=True)      # Narrow single window (Utebod / kjellerlys)
    d.kors_win(240, -242, 135, 140, single=False)   # Double kors-sprosse window (Vindfang)
    d.text(121, -72, "Bod / Kjeller", size=12, weight="700", fill="#64748b")
    d.text(308, -72, "Vindfang", size=12, weight="700", fill="#475569")

    # Covered entry porch / portico (x_plot = 485..635)
    d.rect(485, -40, 150, 40, fill="#94a3b8", stroke="#334155", sw=1.5)
    d.rect(618, -285, 16, 245, fill="#ffffff", stroke="#334155", sw=1.8)
    d.rect(485, -135, 136, 10, fill="#ffffff", stroke="#334155", sw=1.4)
    d.rect(485, -52, 136, 10, fill="#ffffff", stroke="#334155", sw=1.4)
    for rx in range(500, 616, 18):
        d.line(rx, -125, rx, -52, stroke="#475569", sw=2.2)

    # PARALLEL 32,7° SALTAK GABLE TRIANGLE (x=0..635, peak Z=494)
    d.poly([(0, -290), (317.5, -494), (635, -290)], fill="#ffffff", stroke="#0f172a", sw=2.6)
    for sy in [-318, -346, -374, -402, -430, -458]:
        frac = (-sy - 290) / 204.0
        hw = 317.5 * (1.0 - frac) - 10
        if hw > 20:
            d.line(317.5 - hw, sy, 317.5 + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(-28, -272), (317.5, -508), (663, -272), (648, -262), (317.5, -488), (-13, -262)], fill="#1e293b", stroke="#0f172a", sw=2)
    d.text(317.5, -524, "32,7° parallelt saltak (Alt 1 • 2,10 m nord)", size=12, weight="700", fill="#ea580c")

    d.dim_h(0, 485, 70, "4,85 m (Bod/Kjeller + Vindfang)", color="#ea580c", bold=True)
    d.dim_h(485, 635, 70, "1,50 m", color="#475569")
    d.dim_h(635, 866, 70, "2,31 m", color="#475569")
    d.dim_h(866, 866 + WEST_D, 70, "3,00 m vest", color="#1d4ed8", bold=True)
    d.text(560, -1065, "FASADE NORD — ALT 3 SYMMETRISK (Alt 1-nordende)", size=23, weight="800", fill="#0f172a")
    d.text(560, -1032, "2,10 m nord-tilbygg (Bod/intern kjellernedgang + Vindfang) • Høyt kryssgavl-tak (-50 cm) • 4,30 m skiferplatting NV", size=12, weight="600", fill="#ea580c")


def main():
    W, H = 2860, 2040
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="135" fill="#0f172a"/>',
        f'<rect x="0" y="129" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="60" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Alle 4 fasader: ALTERNATIV 3 SYMMETRISK (4,30 | 6,00 | 4,30 m = 14,60 m)")}</text>',
        f'<text x="60" y="102" font-size="22" font-weight="500" fill="#cbd5e1">{esc("Alt 1-nordende (2,10 m nord m/ intern kjellernedgang/utebod + vaskerom i 1. etg NV) • 6,00 m kryssgavl (-50 cm, 37,2°) • +2,94 m syd")}</text>',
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
