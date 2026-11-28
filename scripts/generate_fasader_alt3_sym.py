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
  - NO 1-story north extension! Instead:
      * Architect's open gabled entry portico on north wall (3,00 m wide x 2,00 m deep, Z=2,90..3,86 m)
      * Covered north-wall basement stairwell (1,15 m deep along north wall east of portico, low horizontal
        12° roof Z=1,86->1,59 m on slim white posts — same clean style as Alt 2 — with upper-third clerestory
        window above on Bad 1. etg!)
      * Vaskerom inside 1. etg NW (Alt 1)
  - Clean 14,60 m East facade: 5 full-height vertical kors-sprosse axes + 5 aligned skylights!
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
PORTICO_D = 200.0    # Architect's open gabled entry portico depth (2,00 m north of main wall)
CELLAR_D = 115.0     # Covered north-wall basement stair depth (1,15 m north of main wall)
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN  # 888.0 cm
Z_RIDGE_WING = Z_RIDGE_MAIN - 50.0       # 838.0 cm (-50 cm!)
X_STOP = (Z_RIDGE_WING - Z_EAVES) / T_MAIN  # 355.1 cm


def draw_west_alt3_sym(d: ElevDraw):
    """FASADE VEST — 100% SYMMETRIC 4,30 | 6,00 | 4,30 m + Architect's open 2,00 m north portico (NO north ext!)."""
    d.rect(-250, -1030, 1810, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-250, 0, 1810, 42, fill="#dcfce7", opacity=0.8)
    d.line(-250, 0, 1560, 0, stroke="#15803d", sw=3)

    # Architect's OPEN gabled entry portico projecting 2,00 m north (left, y = -200..0) — matches fasader-1.jpg!
    # Low foundation/steps + classic balustrade on right/inner edge + slim front column + 32,7° gable roof (Z=290..386)
    d.rect(-PORTICO_D, -40, PORTICO_D, 40, fill="#94a3b8", stroke="#334155", sw=1.6)
    d.rect(-PORTICO_D - 24, -24, 24, 24, fill="#cbd5e1", stroke="#334155", sw=1.3)  # Front entry step
    d.rect(-PORTICO_D - 44, -12, 20, 12, fill="#cbd5e1", stroke="#334155", sw=1.3)
    # Open side with classic slim corner post + partial railing near wall (just like architect's drawing!)
    d.rect(-PORTICO_D + 12, -290, 16, 250, fill="#ffffff", stroke="#334155", sw=1.6)  # Front white column
    d.rect(-95, -130, 95, 8, fill="#ffffff", stroke="#334155", sw=1.2)
    d.rect(-95, -52, 95, 8, fill="#ffffff", stroke="#334155", sw=1.2)
    for rx in range(-88, -6, 16):
        d.line(rx, -122, rx, -52, stroke="#475569", sw=1.8)
    # Gable roof side slope of open portico (eaves -290, ridge -386)
    d.poly([(-PORTICO_D - 18, -285), (0, -285), (0, -386), (-PORTICO_D - 18, -386)], fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(-368, -285, 26):
        d.line(-PORTICO_D - 15, ry, -2, ry, stroke="#334155", sw=1)
    d.text(-PORTICO_D / 2, -405, "Åpen portico (2,0 m)", size=10, weight="700", fill="#ea580c")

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
    # Smaller, well-proportioned west loft gable window (90 x 94 cm)
    d.kors_win(WMID - 45, -734, 90, 94, single=False)
    d.poly([(WY1 - 36, -584), (WMID, -854), (WY2 + 36, -584), (WY2 + 20, -574), (WMID, -832), (WY1 - 20, -574)], fill="#1e293b", stroke="#0f172a", sw=2)

    # -50 cm ridge-step callout cleanly in open sky on right
    d.line(WMID, -838, TOTAL_L + 75, -838, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 35, -888, TOTAL_L + 75, -888, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 75, -888, TOTAL_L + 75, -838, stroke="#1d4ed8", sw=1.8)
    d.line(TOTAL_L + 66, -888, TOTAL_L + 84, -888, stroke="#1d4ed8", sw=1.8)
    d.line(TOTAL_L + 66, -838, TOTAL_L + 84, -838, stroke="#1d4ed8", sw=1.8)
    d.text(TOTAL_L + 94, -858, "-50 cm", size=13, weight="700", fill="#1d4ed8", anchor="start")

    # Mirrored slate terraces on ground line + neat slate step under west veranda door
    d.rect(0, -20, FLANK, 20, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(FLANK / 2, -5, "Skiferplatting NV (4,30 m til nordvegg)", size=10, weight="700", fill="#ffffff")
    d.rect(WY1 + 215, -20, 170, 20, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(WMID, -5, "Skifertrinn", size=9, weight="700", fill="#ffffff")
    d.rect(WY2, -22, FLANK + 100, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(WY2 + FLANK / 2, -6, "Skiferterrasse SV/sør (4,30 m + 4,0 m sør)", size=10, weight="700", fill="#ffffff")

    d.dim_h(-PORTICO_D, 0, 70, "2,00 m", color="#ea580c", bold=True)
    d.dim_h(0, WY1, 70, "4,30 m (nord)", color="#1d4ed8", bold=True)
    d.dim_h(WY1, WY2, 70, "6,00 m (verandadør 1.etg • 90×94 loft)", color="#0f172a", bold=True)
    d.dim_h(WY2, TOTAL_L, 70, "4,30 m (speilet syd!)", color="#1d4ed8", bold=True)
    d.dim_h(0, TOTAL_L, 120, "14,60 m hovedlengde (+2,94 m syd • UTEN nord-tilbygg — kun arkitektens åpne inngangsparti!)", color="#ea580c", bold=True)
    d.dim_v(-265, -888, 0, "8,9 m møne", bold=True, dx=-20)
    d.text(630, -1065, "FASADE VEST — ALT 3 SYMMETRISK (4,30 | 6,00 | 4,30 m)", size=23, weight="800", fill="#0f172a")
    d.text(630, -1032, "100 % speilvendt vestfasade • Verandadør midt på 1. etg • 3 vinduer 2. etg • Arkitektens åpne inngangsportico nord", size=13, weight="600", fill="#1d4ed8")


def draw_east_alt3_sym(d: ElevDraw):
    """FASADE ØST — Clean 14,60 m main wall (NO north extension!) with 5 full-height window axes + 5 skylights,
    plus side profile of covered north-wall basement stair (1,15 m, low 12° roof) and open entry portico (2,00 m) behind!
    x_plot = 1460 - y (South = 0, Main North = 1460, North projections = 1460..1660)."""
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

    # 5 clean full-height vertical kors-sprosse axes along entire 14,60 m east wall!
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

    # BACKGROUND on right (x_plot = 1460..1660): Architect's open gabled portico (2,00 m deep north, further west!)
    d.rect(TOTAL_L, -40, PORTICO_D, 40, fill="#cbd5e1", stroke="#64748b", sw=1.3)
    d.rect(TOTAL_L + PORTICO_D, -24, 22, 24, fill="#cbd5e1", stroke="#64748b", sw=1.1)
    d.rect(TOTAL_L + PORTICO_D - 28, -290, 16, 250, fill="#f8fafc", stroke="#64748b", sw=1.4)
    d.poly([(TOTAL_L, -285), (TOTAL_L + PORTICO_D + 18, -285), (TOTAL_L + PORTICO_D + 18, -386), (TOTAL_L, -386)], fill="#334155", stroke="#0f172a", sw=1.8)
    for ry in range(-368, -285, 26):
        d.line(TOTAL_L + 2, ry, TOTAL_L + PORTICO_D + 15, ry, stroke="#475569", sw=1)
    d.text(TOTAL_L + 108, -405, "Portico (bak, 2,0 m)", size=10, weight="700", fill="#64748b")

    # FOREGROUND on right (x_plot = 1460..1575): Side profile of covered north-wall basement stair (1,15 m deep, 12° north roof!)
    d.rect(TOTAL_L, -58, CELLAR_D, 58, fill="#cbd5e1", stroke="#334155", sw=1.6)
    d.rect(TOTAL_L, 0, CELLAR_D, 190, fill="#94a3b8", opacity=0.20, stroke="#64748b", sw=1.2, dash="5,4")
    d.rect(TOTAL_L + CELLAR_D - 14, -162, 12, 104, fill="#ffffff", stroke="#334155", sw=1.5)
    d.poly([(TOTAL_L, -186), (TOTAL_L + CELLAR_D + 14, -160), (TOTAL_L + CELLAR_D + 14, -150), (TOTAL_L, -176)], fill="#1e293b", stroke="#0f172a", sw=1.8)
    d.text(TOTAL_L + 60, -206, "Kjellertak", size=10, weight="700", fill="#059669")
    d.text(TOTAL_L + 60, -193, "(12° nord)", size=9, weight="600", fill="#475569")

    d.rect(-80, -22, 80, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.6)
    d.text(-40, -6, "Skifer", size=10, weight="700", fill="#ffffff")

    d.dim_h(0, 294, 70, "+2,94 m syd", color="#ea580c", bold=True)
    d.dim_h(294, TOTAL_L, 70, "11,66 m (eksisterende)", bold=True)
    d.dim_h(TOTAL_L, TOTAL_L + PORTICO_D, 70, "2,00 m portico", color="#ea580c", bold=True)
    d.dim_h(0, TOTAL_L, 120, "14,60 m hovedlengde (5 fulle vindusakser + 5 takvinduer • helt ren østfasade uten tilbygg!)", color="#1d4ed8", bold=True)
    d.text(800, -1065, "FASADE ØST — ALT 3 SYMMETRISK (uten nord-tilbygg)", size=23, weight="800", fill="#0f172a")
    d.text(800, -1032, "5 stramme kors-sprosse-akser (full høyde på alle 5!) • Kjellertak (12° nord) og åpen inngangsportico på nordveggen", size=13, weight="600", fill="#059669")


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
    """FASADE NORD — NO north extension!
      - Architect's open gabled entry portico (x = 416..716, 3,00 m wide x 2,00 m deep, Z=2,90..3,86 m)
        with main entry door + side window underneath!
      - Covered basement entrance along north wall left of portico (x = 10..410, 4,00 m long, 1,15 m deep)
        with low horizontal 12° roof (Z=1,86 -> 1,59 m) on slim white columns — exact same style as Alt 2!
      - Upper-third clerestory Bad 1. etg window (124 x 50 cm, Z=1,98..2,48 m) cleanly ABOVE the cellar roof!
      - 2F Trapp window right (x=614..738) cleanly clear of portico roof, NO north window on Hovedsov, centered loft window!
      - Tall Z=8,38 m 3,00 m west cross-wing on right with double veranda door + 4,30 m NV slate patio."""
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
    d.poly([(866 - X_STOP, -838), (866 + WEST_D + 28, -838), (866 + WEST_D + 28, -591), (866, -591)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    # Original chimney on west slope behind north gable (x_plot = 636..731)
    d.rect(636, -922, 95, 160, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(630, -932, 107, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(683, -950, "Orig. pipe (bak)", size=12, weight="700", fill="#9a3412")

    # Main north gable (x_plot = 0..866) — FULLY EXPOSED, NO 1-STORY NORTH EXTENSION!
    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)

    # 2F & Loft windows on main north gable (NO north window on Hovedsov left; Trapp right clear above portico roof!)
    d.kors_win(614, -528, 124, 145, single=False)   # 2. etg Trapp (x=614..738 -> clear above portico slope!)
    d.kors_win(375, -768, 116, 115, single=False)   # Centered loft gable window

    # 1F Bad 1. etg upper-third clerestory window (124 x 50 cm, Z=198..248) cleanly ABOVE the 12° cellar stair roof!
    d.top_third_win(146, -248, 124, 50)
    d.text(208, -264, "Bad (øvre 1/3 vindu)", size=10, weight="700", fill="#059669")

    # COVERED NORTH-WALL BASEMENT STAIR (x = 12..408, same Alt 2 low horizontal 12° roof style!)
    st_l, st_r = 12, 408
    # Below-grade descending stairwell dashed indicator
    d.poly([(st_l, 0), (st_r, 0), (st_r, 15), (st_l + 115, 195), (st_l, 195)], fill="#94a3b8", opacity=0.20, stroke="#64748b", sw=1.2, dash="5,4")
    # Low concrete curb + classic vertical safety railing (matches architect + Alt 2!)
    d.rect(st_l, -58, st_r - st_l, 58, fill="#cbd5e1", stroke="#334155", sw=1.6)
    d.rect(st_l + 6, -110, st_r - st_l - 12, 7, fill="#ffffff", stroke="#475569", sw=1.1)
    for rx in range(st_l + 20, st_r - 14, 18):
        d.line(rx, -103, rx, -58, stroke="#475569", sw=1.5)
    # 3 slim white vertical columns supporting the low horizontal 12° cellar roof (Z=159 front -> 186 against wall!)
    for cx_post in [st_l + 4, (st_l + st_r) / 2 - 6, st_r - 16]:
        d.rect(cx_post, -159, 12, 159, fill="#ffffff", stroke="#334155", sw=1.5)
    # Low horizontal 12° cellar roof (Z = 159..186, exact same style as Alt 2!)
    d.poly([(st_l - 6, -159), (st_r + 4, -159), (st_r + 4, -186), (st_l - 6, -186)], fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.line(st_l - 4, -172, st_r + 2, -172, stroke="#334155", sw=1.0)
    d.text(112, -132, "Lavt 12° kjellertak", size=10, weight="700", fill="#059669")
    d.text(306, -132, "(som Alt 2)", size=10, weight="600", fill="#059669")

    # ARCHITECT'S OPEN GABLED ENTRY PORTICO (x = 416..716, 3,00 m wide, center 566, 2,00 m deep — matches fasader_bolig_300.jpg!)
    px1, px2 = 416.0, 716.0
    pmid = (px1 + px2) / 2.0  # 566.0
    # Subtle shaded recess inside open portico
    d.rect(px1 + 14, -285, (px2 - px1) - 28, 245, fill="#f1f5f9", opacity=0.55)
    # Main entry door + side window on main north wall inside the portico (matches fasader_bolig_300.jpg!)
    d.solid_door(452, -248, 108, 208, glass_top=True)
    d.kors_win(595, -248, 72, 145, single=True)
    d.text(506, -264, "Hovedinngang", size=10, weight="700", fill="#334155")
    # Entry porch landing & front steps
    d.rect(px1, -40, px2 - px1, 40, fill="#94a3b8", stroke="#334155", sw=1.6)
    d.rect(px1 + 12, -24, (px2 - px1) - 24, 12, fill="#cbd5e1", stroke="#475569", sw=1.2)
    d.rect(px1 + 24, -12, (px2 - px1) - 48, 12, fill="#e2e8f0", stroke="#475569", sw=1.2)
    # Two crisp white portico columns (left & right front corners)
    d.rect(px1 + 4, -290, 18, 250, fill="#ffffff", stroke="#334155", sw=1.8)
    d.rect(px2 - 22, -290, 18, 250, fill="#ffffff", stroke="#334155", sw=1.8)
    # Gable pediment triangle (eaves -290, peak -386 -> 32,7° parallel to main roof!)
    d.poly([(px1, -290), (pmid, -386), (px2, -290)], fill="#ffffff", stroke="#0f172a", sw=2.4)
    for sy in [-312, -334, -356]:
        frac = (-sy - 290) / 96.0
        hw = 150.0 * (1.0 - frac) - 8
        if hw > 16:
            d.line(pmid - hw, sy, pmid + hw, sy, stroke="#e2e8f0", sw=0.9)
    # Matte black portico gable verge (vindski)
    d.poly([(px1 - 22, -276), (pmid, -400), (px2 + 22, -276), (px2 + 8, -267), (pmid, -381), (px1 - 8, -267)], fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.text(445, -424, "Arkitektens inngangsportico (3,0 × 2,0 m)", size=11, weight="700", fill="#ea580c")

    d.dim_h(0, 416, 70, "4,16 m (kjellerinngang m/ tak)", color="#059669", bold=True)
    d.dim_h(416, 716, 70, "3,00 m (portico)", color="#ea580c", bold=True)
    d.dim_h(716, 866, 70, "1,50 m", color="#475569")
    d.dim_h(866, 866 + WEST_D, 70, "3,00 m vest", color="#1d4ed8", bold=True)
    d.text(560, -1065, "FASADE NORD — ALT 3 SYMMETRISK (uten nord-tilbygg)", size=23, weight="800", fill="#0f172a")
    d.text(560, -1032, "Arkitektens åpne inngangsportico (3,0 × 2,0 m) • Lavt 12° tak over kjellertrapp (som Alt 2) • Høyt kryssgavl-tak (-50 cm)", size=12, weight="600", fill="#ea580c")


def main():
    W, H = 2860, 2040
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="135" fill="#0f172a"/>',
        f'<rect x="0" y="129" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="60" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Alle 4 fasader: ALTERNATIV 3 SYMMETRISK (4,30 | 6,00 | 4,30 m = 14,60 m)")}</text>',
        f'<text x="60" y="102" font-size="22" font-weight="500" fill="#cbd5e1">{esc("Uten nord-tilbygg • Arkitektens inngangsparti (3,0×2,0 m portico) + 12° tak over kjellertrapp nord • 6,00 m kryssgavl (-50 cm, verandadør vest)")}</text>',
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
