#!/usr/bin/env python3
"""
Generate all 4 architectural facade elevations (Vest, Øst, Sør, Nord) for
Myrteveien 6 — KONSOLIDERING (1. etg Utkast 17 / 2. etg Utkast 14):
  - 100 % original 11,66 × 8,66 m main footprint (0 m north heated ext, 0 m south ext!)
  - 1-story 4,07 × 3,00 m west living room wing (Y=415..822) topped by a covered 12,2 m²
    2nd-floor West Veranda (white wooden picket railing + 2 corner columns supporting 32,7° cross-gable!)
  - Exact 32,7° main roof (ridge Z=8,88 m) & 32,7° west cross-gable (ridge Z=7,41 m, +33 cm clear of chimney!)
  - 4 identically aligned 100 cm kors-sprosse east windows (1F = 2F: Bad/Hovedsov, Sov/Bad2, Sov/Sov2, Kjøkken/Sov3!)
  - Centered 9,0 m² South Veranda (3,90 × 2,30 m, 2 columns, white picket railing) over 4,0 m south slate terrace
  - North gable: 2,30 × 1,90 m covered entrance porch roof (0 m heated ext) + open exterior basement stair (Ø→V)

Output:
  - assets/images/drawings/fasader_konsolidering_alle4.svg
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166.0     # Original 11,66 m main length (0 m north, 0 m south!)
W_MAIN = 866.0       # Original 8,66 m main width
WY1 = 345.0          # +70 cm north -> 4,77 m stamme / 4,35 m innv., 3,45|4,77|3,44 m (0,5 cm fra midtakse!)
WY2 = 822.0          # West wing south wall (reuses existing 1946 bump-out south foundation!)
WMID = (WY1 + WY2) / 2.0   # 583,5 cm (0,5 cm fra husets midtpunkt 583,0 cm!)
W_CW = WY2 - WY1           # 477,0 cm
WEST_D = 300.0       # 3,00 m west wing & west veranda depth
PORCH_X1 = 271.0     # 5,95 m nord-overbygg (68,7 % av 8,66 m gavl: 3,40 m bod/kjeller + 2,55 m portal!)
PORCH_X2 = 526.0     # Divider between 2,55 m open portal & 3,40 m enclosed bod/kjeller
NORTH_D = 210.0      # Unified 2,10 m deep 1-story north overbygg (X=286..866 = 5,80 m wide!)
Z_FLOOR2 = 320.0
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
T_NORTH = math.tan(math.radians(32.7))         # 32,7° parallelt saltak (100 % likt hovedtak & vestgavl! møne 5,11 m — 0,99 m under hovedgesims!)
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN        # 888,0 cm
Z_RIDGE_WING = Z_EAVES + (W_CW / 2.0) * T_MAIN # 740,6 cm (32,7° parallel gable!)
X_STOP = W_CW / 2.0                            # 203,5 cm (exact 45° valley!)
Z_NORTH_EAVES = 320.0
Z_NORTH_RIDGE = Z_NORTH_EAVES + ((W_MAIN - PORCH_X1) / 2.0) * T_NORTH  # 511,0 cm (32,7° parallelt saltak!)

# Exact 4 100 % MIRROR-SYMMETRIC east windows — STANDARD M12×14 (120 × 140 cm, 230 cm overkant!): 140 | 120 | 190 | 120 | 26 | 120 | 190 | 120 | 140 = 1166 cm!
EAST_WINS = [
    (140, 260, "Bad 1.etg", "Hovedsov"),
    (450, 570, "Sov #1", "Bad 2.etg"),
    (596, 716, "Sov #2", "Sov 2"),
    (906, 1026, "Kjøkken", "Soverom 3"),
]


def draw_picket_railing(d: ElevDraw, x1, x2, z_floor=320.0, h=102.0):
    """Classic Norwegian white vertical wooden picket railing on elevation (y = -z)."""
    y_bot = -z_floor
    y_top = -(z_floor + h)
    d.rect(x1, y_top, x2 - x1, 8, fill="#ffffff", stroke="#334155", sw=1.3)
    d.rect(x1, y_bot - 12, x2 - x1, 7, fill="#ffffff", stroke="#334155", sw=1.2)
    step = 15
    px = int(x1 + 9)
    while px < x2 - 8:
        d.rect(px, y_top + 8, 6, h - 20, fill="#ffffff", stroke="#475569", sw=0.85)
        px += step


def draw_west_konsolidering(d: ElevDraw):
    """FASADE VEST — 11,66 m (4,15 | 4,07 | 3,44 m) + 1.etg Stue + overbygd 2.etg Vest-veranda under 32,7° tverrgavl!"""
    d.rect(-260, -1020, 1620, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-260, 0, 1620, 42, fill="#dcfce7", opacity=0.8)
    d.line(-260, 0, 1360, 0, stroke="#15803d", sw=3)

    # Unified 1-story north overbygg peeking on NORTH (Alt 1B: 22° saltak, møne 4,02 m, +30 cm nord-utstikk!)
    d.rect(-NORTH_D, -Z_NORTH_EAVES, 16, Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#334155", sw=1.5)
    d.rect(-NORTH_D, -22, NORTH_D, 22, fill="#94a3b8", stroke="#334155", sw=1.4)
    d.poly([(-NORTH_D - 30, -Z_NORTH_EAVES), (0, -Z_NORTH_EAVES), (0, -Z_NORTH_RIDGE), (-NORTH_D - 30, -Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(int(-Z_NORTH_RIDGE) + 22, int(-Z_NORTH_EAVES), 26):
        d.line(-NORTH_D - 26, ry, -2, ry, stroke="#334155", sw=0.9)
    d.text(-NORTH_D / 2 - 15, -Z_NORTH_RIDGE - 18, "Nord-overbygg (32,7°)", size=10, weight="700", fill="#0369a1")

    # Main 11,66 m west wall (y = 0..1166)
    d.rect(0, -Z_EAVES, TOTAL_L, Z_EAVES, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -Z_EAVES, TOTAL_L, Z_EAVES - 40)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main roof (32,7°, 0,60 m overhang at gables: -60..1226) + Velux skylights:
    #   - North-west over Trapp (y=100..220): STACKED DOUBLE Velux combi-skylight (Løsning A loftstrapp -> X=0,60..3,25 -> Z=648..825!)
    #   - South-west over Spisestue/Sofastue (y=920..1040): single Velux (Z=690..825)
    d.poly([(-60, -600), (TOTAL_L + 60, -600), (TOTAL_L + 60, -Z_RIDGE_MAIN), (-60, -Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-56, ry, TOTAL_L + 56, ry, stroke="#334155", sw=1)
    # 1) Stacked DOUBLE Velux over Trapp (y=126..246 — 100 % mirrors SV Velux 920..1040 at 126 cm from both gables!)
    d.rect(122, -829, 128, 185, fill="#0f172a", stroke="#334155", sw=1.5)
    d.rect(126, -825, 120, 86, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(132, -819, 108, 34, fill="#dbeafe", stroke="none", opacity=0.45)
    d.rect(126, -733, 120, 85, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(132, -727, 108, 34, fill="#dbeafe", stroke="none", opacity=0.45)
    # 2) Single Velux over Spisestue/Sofastue (y=920..1040, top-aligned Z=690..825!)
    d.rect(916, -829, 128, 143, fill="#0f172a", stroke="#334155", sw=1.4)
    d.rect(920, -825, 120, 135, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(926, -819, 108, 54, fill="#dbeafe", stroke="none", opacity=0.45)

    # Original 2-flue chimney on west roof slope (y = 720..775 -> svart heldekkende pipebeslag + hevet svart pipehatt!)
    d.rect(720, -905, 55, 195, fill="#1e293b", stroke="#0f172a", sw=2.2)
    d.line(747.5, -905, 747.5, -710, stroke="#475569", sw=1.0)
    d.rect(714, -911, 67, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(734, -924, 27, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(721, -911, 721, -928, stroke="#0f172a", sw=1.8)
    d.line(774, -911, 774, -928, stroke="#0f172a", sw=1.8)
    d.rect(711, -933, 73, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.text(748, -946, "Orig. 2-løps pipe — svart beslag (+33 cm klar kilrenne)", size=11, weight="700", fill="#1e293b")

    # Main wall windows NORTH of west wing (y = 0..350): Trapp (M12×14: 126..246 -> 100 % MIRROR of SV 920..1040! Gard/Bod window removed!)
    d.kors_win(126, -270, 120, 140, single=False)
    d.kors_win(126, -550, 120, 140, single=False)
    d.text(186, -95, "Trapp (126 cm fra N)", size=9.6, weight="700", fill="#64748b")

    # Main wall windows SOUTH of west wing (y = 822..1166): 100 % MATCHED M12×14 (120 × 140 cm, 230 cm overkant!) in BOTH 1.etg & 2.etg!
    d.kors_win(920, -270, 120, 140, single=False)
    d.text(980, -95, "Spisestue", size=10, weight="700", fill="#64748b")
    d.kors_win(920, -550, 120, 140, single=False)
    d.text(980, -376, "Sofastue 2.etg", size=10, weight="700", fill="#64748b")

    # Subtle glimpse of South Veranda extending right (y = 1166..1396)
    d.rect(TOTAL_L, -320, 230, 20, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(TOTAL_L + 210, -300, 14, 278, fill="#ffffff", stroke="#334155", sw=1.5)
    draw_picket_railing(d, TOTAL_L, TOTAL_L + 230, 320, 102)
    d.text(TOTAL_L + 115, -438, "Syd-veranda 2,30 m", size=9.8, weight="700", fill="#047857")

    # 1-STORY WEST WING (y = 415..822, Z = 0..320) + COVERED 2.ETG WEST VERANDA (Z = 320..610) + 32,7° GABLE!
    # Cast shadow on right of projecting wing
    d.rect(WY2, -315, 20, 315, fill="#94a3b8", opacity=0.35)
    # 1.etg Stue outer wall (Z = 0..320)
    d.rect(WY1, -320, W_CW, 320, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(WY1, -320, W_CW, 280)
    d.rect(WY1, -40, W_CW, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # 100 % SYMMETRICAL 3-bay w/ CENTERED M16×23 DOUBLE VERANDA DOOR (72 | 60 | 24 | 160 | 24 | 60 | 72 = 472 cm!):
    # M6×14 (422..482) + M16×23 dobbeldør (506..666) + M6×14 (690..750), 230 cm overkant!
    d.kors_win(419.5, -270, 60, 140, single=True)
    d.french_door_kors(503.5, -270, 160, 228)
    d.kors_win(687.5, -270, 60, 140, single=True)

    # 2.etg OPEN COVERED WEST VERANDA (14,3 m², Z = 320..610): shaded recessed inner wall (X=0) w/ M16×23 160 cm veranda door!
    d.rect(WY1, -Z_EAVES, W_CW, Z_EAVES - 320, fill="#e2e8f0", opacity=0.38, stroke="#334155", sw=1.2)
    # Recessed 2.etg veranda door on main west wall (y = 506..666 — 100 % identical & aligned with 1.etg door & 32,7° gable ridge!)
    d.french_door_kors(503.5, -550, 160, 228)
    # White fascia beam at Z=320 & Z=610 + 2 slim white corner columns supporting the 32,7° cross-gable!
    d.rect(WY1 - 4, -320, W_CW + 8, 22, fill="#ffffff", stroke="#0f172a", sw=2.0)
    d.rect(WY1 + 4, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(WY2 - 22, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, WY1 + 22, WY2 - 22, 320, 102)
    d.text(WMID, -572, "Overbygd Vest-veranda 14,3 m²", size=10.5, weight="800", fill="#047857")

    # 32,7° West cross-gable triangle (peak Z = 740,6 cm — 60 cm eaves overhang!)
    z_rw = -Z_RIDGE_WING
    z_ov_w = -(Z_EAVES - 60.0 * T_MAIN)  # -571,5
    d.poly([(WY1 - 60, z_ov_w), (WMID, z_rw), (WY2 + 60, z_ov_w)], fill="#ffffff", stroke="#0f172a", sw=2.8)
    for sy in range(-615, int(z_rw) + 8, -22):
        frac = (-sy - (-z_ov_w)) / (Z_RIDGE_WING - (-z_ov_w))
        hw = (W_CW / 2.0 + 60) * (1.0 - frac) - 12
        if hw > 16:
            d.line(WMID - hw, sy, WMID + hw, sy, stroke="#e2e8f0", sw=0.9)
    # Roof verge fascia along 32,7° cross-gable
    d.poly([(WY1 - 64, z_ov_w + 2), (WMID, z_rw - 15), (WY2 + 64, z_ov_w + 2),
            (WY2 + 52, z_ov_w + 12), (WMID, z_rw + 4), (WY1 - 52, z_ov_w + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2)

    # Continuous slate terrace along ENTIRE west side (NV + 1,50 m west patio + SV + 4,0 m south)
    d.rect(0, -22, TOTAL_L + 230, 22, fill="#64748b", opacity=0.78, stroke="#334155", sw=1.4)
    d.text(WY1 / 2, -6, "Skifer NV (3,45 m)", size=9.2, weight="700", fill="#ffffff")
    d.text(WMID, -6, "Sammenhengende skifer vest (1,50 m)", size=9.2, weight="700", fill="#ffffff")
    d.text((WY2 + TOTAL_L + 160) / 2, -6, "Solkrok SV + Skiferterrasse sør", size=9.2, weight="700", fill="#ffffff")

    d.dim_h(-NORTH_D, 0, 70, "2,10 m", color="#ea580c", bold=True)
    d.dim_h(0, WY1, 70, "3,45 m (NV)", color="#059669", bold=True)
    d.dim_h(WY1, WY2, 70, "4,77 m (Stue 4,35 innv. + 14,3 m² Vest-veranda)", color="#0f172a", bold=True)
    d.dim_h(WY2, TOTAL_L, 70, "3,44 m (SV)", color="#059669", bold=True)
    d.dim_h(0, TOTAL_L, 120, "11,66 m (100 % speilsymmetrisk vindusrytme: 126 | 120 | 99 || 74,5|60|24|160|24|60|74,5 || 98 | 120 | 126 • møne 7,63 m)", color="#1d4ed8", bold=True)
    d.dim_v(-255, -Z_RIDGE_MAIN, 0, "8,88 m møne", bold=True, dx=-20)
    d.text(560, -1055, "FASADE VEST — KONSOLIDERING (+70 cm N) (11,66 m + 4,77×3,00 m vest-fløy)", size=22, weight="800", fill="#0f172a")
    d.text(560, -1024, "100 % ryddet, symmetrisk vestfasade (3,45 | 4,77 | 3,44 m) • 126 cm fra begge gavler • 14,3 m² Vest-veranda under 32,7° tverrgavl!", size=11.5, weight="600", fill="#059669")


def draw_east_konsolidering(d: ElevDraw):
    """FASADE ØST — 11,66 m ren, stram østfasade med 4 eksakt matchende 100 cm kors-sprosse vindusakser (1F = 2F)!
    x_plot = 1166 - y_plan (Sør = 0, Nord = 1166)."""
    d.rect(-260, -1020, 1680, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-260, 0, 1680, 42, fill="#dcfce7", opacity=0.8)
    d.line(-260, 0, 1420, 0, stroke="#15803d", sw=3)

    # Chimney top peeking behind main ridge (y_plan=720..775 -> x_plot=391..446, svart 2-løps pipebeslag)
    d.rect(391, -905, 55, 45, fill="#1e293b", stroke="#0f172a", sw=2)
    d.rect(386, -911, 65, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(405, -924, 27, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(392, -911, 392, -928, stroke="#0f172a", sw=1.8)
    d.line(445, -911, 445, -928, stroke="#0f172a", sw=1.8)
    d.rect(383, -933, 71, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.text(418, -946, "Orig. 2-løps pipe — svart beslag (+17 cm over møne)", size=11, weight="700", fill="#1e293b")

    # South Veranda peeking on LEFT (x_plot = -230..0)
    d.rect(-230, -320, 230, 20, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(-224, -300, 14, 278, fill="#ffffff", stroke="#334155", sw=1.5)
    draw_picket_railing(d, -230, 0, 320, 102)
    d.text(-115, -438, "Syd-veranda 2,30 m", size=9.8, weight="700", fill="#047857")

    # Enclosed 1-story NORTH OVERBYGG (3,40 × 2,10 m bod/kjeller — SENTRERT 110/210 dør + flatt 1,3×1,3 m repos + 3 utetrinn nordover!)
    d.rect(TOTAL_L, -Z_NORTH_EAVES, NORTH_D, Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(TOTAL_L, -Z_NORTH_EAVES, NORTH_D, Z_NORTH_EAVES - 40)
    d.rect(TOTAL_L, -40, NORTH_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # SENTRERT 110/210 Kjeller / Bod dør midt på 2,10 m østvegg (Y_plan=-160..-50 -> x_plot=1216..1326, 50 cm vegg på hver side!)
    d.solid_door(TOTAL_L + 50, -248, 110, 208, glass_top=True)
    d.text(TOTAL_L + 105, -262, "Bod / Kjeller (110/210)", size=9.8, weight="700", fill="#334155")
    # Flatt utvendig repos foran døra (x_plot=1206..1336, Z=0..36) + 3 utetrinn NORDOVER (x_plot=1336..1411) + lavt rekkverk!
    d.rect(TOTAL_L + 40, -36, 130, 36, fill="#94a3b8", stroke="#334155", sw=1.5)
    d.rect(TOTAL_L + 170, -27, 25, 27, fill="#cbd5e1", stroke="#334155", sw=1.3)
    d.rect(TOTAL_L + 195, -18, 25, 18, fill="#cbd5e1", stroke="#334155", sw=1.3)
    d.rect(TOTAL_L + 220, -9, 25, 9, fill="#cbd5e1", stroke="#334155", sw=1.3)
    # Slim safety handrail along outer edge of landing + sloping down 3 steps north
    d.line(TOTAL_L + 44, -36, TOTAL_L + 44, -112, stroke="#334155", sw=2.0)
    d.line(TOTAL_L + 168, -36, TOTAL_L + 168, -112, stroke="#334155", sw=2.0)
    d.line(TOTAL_L + 242, -9, TOTAL_L + 242, -85, stroke="#334155", sw=2.0)
    d.line(TOTAL_L + 44, -112, TOTAL_L + 168, -112, stroke="#334155", sw=2.2)
    d.line(TOTAL_L + 168, -112, TOTAL_L + 242, -85, stroke="#334155", sw=2.2)
    d.line(TOTAL_L + 44, -76, TOTAL_L + 168, -76, stroke="#64748b", sw=1.4)
    d.line(TOTAL_L + 168, -76, TOTAL_L + 242, -49, stroke="#64748b", sw=1.4)
    d.text(TOTAL_L + 105, -13, "Repos 1,3 m", size=8.0, weight="800", fill="#ffffff")
    # 27° subordinate saltak east roof slope (eaves 290, ridge 437,8, +30 cm north overhang!)
    d.poly([(TOTAL_L, -Z_NORTH_EAVES), (TOTAL_L + NORTH_D + 30, -Z_NORTH_EAVES),
            (TOTAL_L + NORTH_D + 30, -Z_NORTH_RIDGE), (TOTAL_L, -Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    for ry in range(int(-Z_NORTH_RIDGE) + 22, int(-Z_NORTH_EAVES), 24):
        d.line(TOTAL_L + 2, ry, TOTAL_L + NORTH_D + 26, ry, stroke="#334155", sw=1.0)

    # Main 11,66 m east wall
    d.rect(0, -Z_EAVES, TOTAL_L, Z_EAVES, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -Z_EAVES, TOTAL_L, Z_EAVES - 40)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main roof (32,7°, 0,60 m overhang at gables: -60..1226) + 4 Velux skylights aligned 100 % over all 4 east window axes!
    d.poly([(-60, -600), (TOTAL_L + 60, -600), (TOTAL_L + 60, -Z_RIDGE_MAIN), (-60, -Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-56, ry, TOTAL_L + 56, ry, stroke="#334155", sw=1)
    for y1, y2, _, _ in EAST_WINS:
        xa = TOTAL_L - y2
        wb = y2 - y1
        d.rect(xa - 4, -829, wb + 8, 143, fill="#0f172a", stroke="#334155", sw=1.4)
        d.rect(xa, -825, wb, 135, fill="#93c5fd", stroke="#1e293b", sw=1.6)
        d.rect(xa + 6, -819, wb - 12, 54, fill="#dbeafe", stroke="none", opacity=0.45)

    # 4 ALIGNED EAST WINDOW AXES (230 cm overkant, 1F = 120×140 • 2F Bad 2.etg = 60×140 halvvindu klar av dusj!)
    for y1, y2, lbl1, lbl2 in EAST_WINS:
        xa = TOTAL_L - y2
        wb = y2 - y1
        cx = xa + wb / 2.0
        d.kors_win(xa, -270, wb, 140, single=False)
        d.text(cx, -95, lbl1, size=10, weight="700", fill="#64748b")
        if lbl2 == "Bad 2.etg":
            # M6×14 (60×140) halvvindu på søndre halvdel (x_plot = 596..656 -> 34 cm klar av dusj i Bad 2.etg, flukter 100 % m/ 1F midtsprosse!)
            d.kors_win(xa, -550, 60, 140, single=True)
            d.text(xa + 30, -375, lbl2, size=10, weight="700", fill="#64748b")
        else:
            d.kors_win(xa, -550, wb, 140, single=False)
            d.text(cx, -375, lbl2, size=10, weight="700", fill="#64748b")

    d.rect(-250, -22, 250, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(-125, -6, "Skiferterrasse sør", size=9.5, weight="700", fill="#ffffff")

    d.dim_h(-230, 0, 70, "2,30 m", color="#059669", bold=True)
    d.dim_h(0, TOTAL_L, 70, "11,66 m (4 eksakt speilsymmetriske 120×140 cm vindusakser • 230 cm overkant • 1F = 2F)", bold=True)
    d.dim_h(TOTAL_L, TOTAL_L + NORTH_D, 70, "2,10 m nord", color="#ea580c", bold=True)
    d.text(583, -1055, "FASADE ØST — KONSOLIDERING (4 sentrerte østvinduer + innebygd kjellernedgang)", size=22, weight="800", fill="#0f172a")
    d.text(583, -1024, "1 vindu Kjøkken • 2 vinduer Sov 1.etg (= Bad 2.etg + Sov 2) • 1 vindu Bad 1.etg (= Hovedsov) • 100/210 kjeller-/boddør i nord-overbygg", size=12, weight="600", fill="#059669")


def draw_south_konsolidering(d: ElevDraw):
    """FASADE SØR — 8,66 m gavl m/ sentrert 9,0 m² syd-veranda + 3,00 m vest-fløy (1.etg Stue + overbygd 2.etg Vest-veranda)!"""
    d.rect(-420, -1020, 1420, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-420, 0, 1420, 42, fill="#dcfce7", opacity=0.8)
    d.line(-420, 0, 1000, 0, stroke="#15803d", sw=3)

    # 3,00 m WEST WING (left: x = -300..0): 1.etg Stue wall (0..320) + open 2.etg West Veranda (320..610) + 32,7° gable roof!
    d.rect(-WEST_D, -320, WEST_D, 320, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(-WEST_D, -320, WEST_D, 280)
    d.rect(-WEST_D, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    # 1.etg Stue south window (STANDARD M12×14 = 120 × 140 cm, 230 cm overkant, centered at x = -210..-90!)
    d.kors_win(-210, -270, 120, 140, single=False)
    d.text(-150, -95, "Stue sør", size=10, weight="700", fill="#64748b")
    # 2.etg West Veranda side elevation (open air between Z=320 and Z=610, white corner column + white picket railing!)
    d.rect(-WEST_D, -320, WEST_D, 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(-WEST_D + 6, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, -WEST_D + 24, 0, 320, 102)
    # 32,7° cross-gable roof side slope (x = -360..203,5 -> meets main roof slope cleanly!)
    d.poly([(-WEST_D - 60, -595), (-WEST_D - 60, -Z_RIDGE_WING), (X_STOP, -Z_RIDGE_WING), (0, -595)],
           fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-Z_RIDGE_WING) + 24, -595, 28):
        d.line(-WEST_D - 56, ry, 0, ry, stroke="#334155", sw=0.9)
    d.text(-WEST_D / 2, -Z_RIDGE_WING - 18, "32,7° tverrgavl (7,63 m)", size=10.5, weight="700", fill="#0369a1")

    # Original 2-flue chimney on west roof slope (x = 135..230, top Z = 905, svart pipebeslag + 2 synlige løp!)
    d.rect(135, -905, 95, 195, fill="#1e293b", stroke="#0f172a", sw=2.4)
    d.line(182.5, -905, 182.5, -710, stroke="#475569", sw=1.0)
    d.rect(129, -911, 107, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(148, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.rect(189, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(136, -911, 136, -928, stroke="#0f172a", sw=1.8)
    d.line(229, -911, 229, -928, stroke="#0f172a", sw=1.8)
    d.rect(126, -933, 113, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.text(182, -946, "Orig. 2-løps pipe 95 cm — svart beslag (+33 cm klar kilrenne)", size=11, weight="700", fill="#1e293b")

    # Main 8,66 m south gable (x = 0..866)
    d.poly([(0, 0), (W_MAIN, 0), (W_MAIN, -Z_EAVES), (433, -Z_RIDGE_MAIN), (0, -Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -Z_EAVES, W_MAIN, Z_EAVES - 40)
    d.rect(0, -40, W_MAIN, 40, fill="#64748b", stroke="#334155", sw=1.5)
    # Main gable roof verge (0,60 m overhang!)
    z_ov_m = -(Z_EAVES - 60.0 * T_MAIN)  # -571,5
    d.poly([(-60, z_ov_m), (433, -Z_RIDGE_MAIN - 16), (W_MAIN + 60, z_ov_m),
            (W_MAIN + 46, z_ov_m + 12), (433, -Z_RIDGE_MAIN + 6), (-46, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2)

    # 100 % MIRRORED SOUTH GABLE WINDOWS (M12×14 = 120×140 + M12×11 Loft = 120×110) & CENTERED M16×23 (160 cm, >=150 åpn.) DOORS — 4 LIKE DØRER!
    d.kors_win(85, -270, 120, 140, single=False)
    d.french_door_kors(353, -270, 160, 230)
    d.kors_win(661, -270, 120, 140, single=False)
    d.kors_win(85, -550, 120, 140, single=False)
    d.french_door_kors(353, -550, 160, 228)
    d.kors_win(661, -550, 120, 140, single=False)
    d.kors_win(373, -768, 120, 110, single=False)

    # Centered 9,0 m² South Veranda (3,90 × 2,30 m, x = 238..628, 2 white columns + white wooden picket railing!)
    d.rect(246, -300, 14, 278, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(606, -300, 14, 278, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(238, -320, 390, 20, fill="#ffffff", stroke="#1e293b", sw=2.0)
    draw_picket_railing(d, 238, 628, 320, 102)
    d.text(433, -570, "Syd-veranda 9,0 m² (3,90 × 2,30 m • 2 søyler)", size=10.5, weight="700", fill="#047857")

    # 4,0 m south slate terrace
    d.rect(-WEST_D, -22, WEST_D + W_MAIN, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.8)
    d.text((W_MAIN - WEST_D) / 2, -6, "Skiferterrasse sør (4,00 m dyp • ute-spisestue 10 pers SV + Grill/Utekjøkken SØ)", size=11, weight="700", fill="#ffffff")

    d.dim_h(-WEST_D, 0, 70, "3,00 m vest", color="#059669", bold=True)
    d.dim_h(0, W_MAIN, 70, "8,66 m (100 % symmetrisk sørgavl)", bold=True)
    d.text(283, -1055, "FASADE SØR — KONSOLIDERING (Sentrert 9,0 m² syd-veranda + 3,00 m vest)", size=22, weight="800", fill="#0f172a")
    d.text(283, -1024, "Speilsymmetrisk sørgavl • 1.etg Stue + overbygd 2.etg Vest-veranda under 32,7° tverrgavl • 0 m syd-tilbygg!", size=12, weight="600", fill="#059669")


def draw_north_konsolidering(d: ElevDraw):
    """FASADE NORD — 0 m nord-tilbygg! Kun overbygd inngangstak (2,30×1,90 m) + åpen utv. kjellertrapp (Ø→V) + Verandadør NV!
    x_plot = 866 - x_plan (Øst = 0, Vest = 866, Vest-fløy = 866..1166)."""
    d.rect(-100, -1020, 1440, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-100, 0, 1440, 42, fill="#dcfce7", opacity=0.8)
    d.line(-100, 0, 1340, 0, stroke="#15803d", sw=3)

    # 3,00 m WEST WING on RIGHT (x_plot = 866..1166): 1.etg Stue w/ VERANDADØR NV + open 2.etg West Veranda + 32,7° roof!
    d.rect(W_MAIN, -320, WEST_D, 320, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(W_MAIN, -320, WEST_D, 280)
    d.rect(W_MAIN, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    # Symmetric M12×14 window on north wall of west wing (x_plan = -210..-90 -> x_plot = 956..1076, mirrors south wall 100 %!)
    d.kors_win(956, -270, 120, 140, single=False)
    d.text(1016, -95, "Stue nord (120×140)", size=9.6, weight="700", fill="#047857")
    # 2.etg West Veranda side elevation (white column + white picket railing!)
    d.rect(W_MAIN, -320, WEST_D, 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(W_MAIN + WEST_D - 24, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, W_MAIN, W_MAIN + WEST_D - 24, 320, 102)
    # 32,7° cross-gable roof north slope
    d.poly([(W_MAIN - X_STOP, -Z_RIDGE_WING), (W_MAIN + WEST_D + 60, -Z_RIDGE_WING),
            (W_MAIN + WEST_D + 60, -595), (W_MAIN, -595)], fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-Z_RIDGE_WING) + 24, -595, 28):
        d.line(W_MAIN, ry, W_MAIN + WEST_D + 56, ry, stroke="#334155", sw=0.9)

    # Original 2-flue chimney behind north gable (x_plan = 135..230 -> x_plot = 636..731, svart pipebeslag + 2 synlige løp!)
    d.rect(636, -905, 95, 195, fill="#1e293b", stroke="#0f172a", sw=2.2)
    d.line(683.5, -905, 683.5, -710, stroke="#475569", sw=1.0)
    d.rect(630, -911, 107, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(649, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.rect(690, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(637, -911, 637, -928, stroke="#0f172a", sw=1.8)
    d.line(730, -911, 730, -928, stroke="#0f172a", sw=1.8)
    d.rect(627, -933, 113, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.text(683, -946, "Orig. 2-løps pipe — svart beslag (+17 cm over møne)", size=11, weight="700", fill="#1e293b")

    # Main 8,66 m NORTH GABLE (x_plot = 0..866)
    d.poly([(0, 0), (W_MAIN, 0), (W_MAIN, -Z_EAVES), (433, -Z_RIDGE_MAIN), (0, -Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -Z_EAVES, W_MAIN, Z_EAVES - 40)
    d.rect(0, -40, W_MAIN, 40, fill="#64748b", stroke="#334155", sw=1.5)
    z_ov_m = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(-60, z_ov_m), (433, -Z_RIDGE_MAIN - 16), (W_MAIN + 60, z_ov_m),
            (W_MAIN + 46, z_ov_m + 12), (433, -Z_RIDGE_MAIN + 6), (-46, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2)

    # North gable windows: 1F Trapp M6×14 (676..736) flushes 100 % under right half & center mullion of 2F Hall/Trapp M12×14 (616..736)!
    d.kors_win(676, -270, 60, 140, single=True)
    d.text(706, -95, "Trapp", size=9.5, weight="700", fill="#64748b")
    d.kors_win(616, -550, 120, 140, single=False)
    d.text(676, -568, "Hall / Trapp 2.etg", size=10, weight="700", fill="#64748b")
    d.kors_win(373, -768, 120, 110, single=False)

    # UNIFIED 1-STORY NORTH OVERBYGG (5,95 × 2,10 m = 67 % av 8,66 m gavl: 3,40 m bod/kjeller + 2,55 m portal • 27° underordnet saltak!)
    px_l, px_r = W_MAIN - PORCH_X2, W_MAIN - PORCH_X1  # 340..580 (100 % symmetric 5,80 m gable, X=286..866!)
    nx_mid = px_r / 2.0                                # 290,0 (exact center of 5,80 m symmetric gable -> X_plan = 576!)

    # Flatt utv. repos + 3 utetrinn nordover på østsiden (x_plot = -130..0, sett forfra fra nord!)
    d.rect(-130, -36, 130, 9, fill="#94a3b8", stroke="#334155", sw=1.2)
    d.rect(-130, -27, 130, 9, fill="#cbd5e1", stroke="#334155", sw=1.2)
    d.rect(-130, -18, 130, 9, fill="#e2e8f0", stroke="#334155", sw=1.2)
    d.rect(-130, -9, 130, 9, fill="#f1f5f9", stroke="#334155", sw=1.2)
    # Slim safety handrail on east edge of exterior stairs/landing
    d.line(-126, -9, -126, -112, stroke="#334155", sw=2.2)
    d.line(-126, -112, -2, -112, stroke="#334155", sw=1.6)
    d.text(-65, -122, "Repos + 3 trinn N", size=7.6, weight="800", fill="#047857")

    # Left 3,40 m (x_plot = 0..340): Enclosed Innebygd kjellernedgang + Utebod (~3,0 m²)
    d.rect(0, -Z_NORTH_EAVES, px_l, Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -Z_NORTH_EAVES, px_l, Z_NORTH_EAVES - 40)
    d.rect(0, -40, px_l, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # Ett standard helvindu M12×14 (120 × 140 cm, 230 cm overkant!) eksakt sentrert i 3,40 m vegg (x_plot = 110..230, midt = 170!)
    d.kors_win(110, -268, 120, 140, single=False)
    d.text(170, -72, "Kjeller + Bod (3,40 m)", size=9.8, weight="700", fill="#475569")

    # Right 2,55 m (x_plot = 340..595): Open covered entrance portal — UNIFIED 1,5-YTTERDØR (M14×23: 96 cm hovedblad + 42 cm sideblad i én karm!)
    d.rect(px_l, -Z_NORTH_EAVES, px_r - px_l, Z_NORTH_EAVES - 22, fill="#e2e8f0", opacity=0.30)
    # Single unified white casing for 1,5-door (x_plot = 400..538 = 138 cm, z = -268..-40)
    d.rect(394, -274, 150, 234, fill="#ffffff", stroke="#334155", sw=1.4)
    # 96 cm main leaf (east, x_plot = 400..496) + 42 cm side leaf (west, x_plot = 496..538) sharing exact glass & panel lines!
    d.rect(400, -268, 96, 228, fill="#f8fafc", stroke="#1e293b", sw=1.6)
    d.rect(496, -268, 42, 228, fill="#f8fafc", stroke="#1e293b", sw=1.5)
    # Matching upper glass (z = -252..-154) with continuous 1:2 horizontal transom (-218) + center muntin on main leaf!
    d.rect(414, -252, 68, 98, fill="#dbeafe", stroke="#475569", sw=1.2)
    d.line(414, -218, 482, -218, stroke="#ffffff", sw=2.6)
    d.line(448, -252, 448, -154, stroke="#ffffff", sw=2.6)
    d.rect(505, -252, 24, 98, fill="#dbeafe", stroke="#475569", sw=1.1)
    d.line(505, -218, 529, -218, stroke="#ffffff", sw=2.6)
    # Matching lower solid panels (z = -138..-56)
    d.rect(414, -138, 68, 82, fill="none", stroke="#94a3b8", sw=1.2)
    d.rect(505, -138, 24, 82, fill="none", stroke="#94a3b8", sw=1.1)
    # Crisp white portal columns (east at px_l=340, west at px_r=580!) + full-width level header beam + porch slab
    d.rect(px_l, -Z_NORTH_EAVES, 16, Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(px_r - 16, -Z_NORTH_EAVES, 16, Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(px_l, -Z_NORTH_EAVES, px_r - px_l, 14, fill="#ffffff", stroke="#1e293b", sw=1.6)
    d.rect(px_l, -22, px_r - px_l, 22, fill="#94a3b8", stroke="#334155", sw=1.5)
    d.text((px_l + px_r) / 2, -278, "Portal 2,55 m (dør øst • glass vest)", size=8.4, weight="800", fill="#0369a1")

    # Unified 100 % symmetric 27° subordinate saltak gable triangle (møne 5,11 m — 1,72 m under hovedgesims! 20 cm utstikk -> 76 cm fri til 1F Trapp!)
    ov_n = 20.0
    z_ov_n = -(Z_NORTH_EAVES - ov_n * T_NORTH)         # -279,8 cm (76 cm clear horizontally & 10 cm ABOVE 1F Trapp window!)
    d.poly([(0, -Z_NORTH_EAVES), (nx_mid, -Z_NORTH_RIDGE), (px_r, -Z_NORTH_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=2.4)
    for sy in range(-314, int(-Z_NORTH_RIDGE) + 12, -24):
        frac = (-sy - Z_NORTH_EAVES) / (Z_NORTH_RIDGE - Z_NORTH_EAVES)
        hw = nx_mid * (1.0 - frac) - 10
        if hw > 16:
            d.line(nx_mid - hw, sy, nx_mid + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(-ov_n, z_ov_n), (nx_mid, -Z_NORTH_RIDGE - 13), (px_r + ov_n, z_ov_n),
            (px_r + ov_n - 9, z_ov_n + 9), (nx_mid, -Z_NORTH_RIDGE + 4), (-ov_n + 9, z_ov_n + 9)],
           fill="#1e293b", stroke="#0f172a", sw=1.9)
    d.text(nx_mid, -Z_NORTH_RIDGE - 24, "32,7° parallelt saltak (5,95 × 2,10 m • møne 5,11 m • likt hovedtak!)", size=10.5, weight="700", fill="#ea580c")

    d.rect(W_MAIN, -22, WEST_D, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(W_MAIN + WEST_D / 2, -6, "Skiferplatting NV", size=9.5, weight="700", fill="#ffffff")

    d.dim_h(0, px_l, 70, "3,40 m (Kjeller+bod)", color="#ea580c", bold=True)
    d.dim_h(px_l, px_r, 70, "2,55 m (Portal+vogn)", color="#0369a1", bold=True)
    d.dim_h(px_r, W_MAIN, 70, "2,71 m (31 % fri)", color="#047857", bold=True)
    d.dim_h(W_MAIN, W_MAIN + WEST_D, 70, "3,00 m vest", color="#059669", bold=True)
    d.text(583, -1055, "FASADE NORD — KONSOLIDERING (5,95×2,10 m nord-overbygg: 3,40 + 2,55 m • 32,7° saltak)", size=21.5, weight="800", fill="#0f172a")
    d.text(583, -1024, "3,40 m bod/kjeller (+3 utetrinn øst) + 2,55 m portal (dør slår øst, glassfelt vest + barnevogn) • Møne 5,11 m • 81 cm fri vegg til trappevindu!", size=11.8, weight="600", fill="#ea580c")


def main():
    W, H = 3160, 2120
    s = 0.72
    d_vest = ElevDraw(ox=280, oy=945, scale=s)
    d_ost = ElevDraw(ox=1830, oy=945, scale=s)
    d_sor = ElevDraw(ox=410, oy=1875, scale=s)
    d_nord = ElevDraw(ox=1830, oy=1875, scale=s)

    draw_west_konsolidering(d_vest)
    draw_east_konsolidering(d_ost)
    draw_south_konsolidering(d_sor)
    draw_north_konsolidering(d_nord)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#059669"/>',
        f'<text x="58" y="54" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — FASADETEGNINGER: KONSOLIDERING (ALLE 4 FASADER)")}</text>',
        f'<text x="58" y="95" font-size="19" font-weight="500" fill="#cbd5e1">{esc("11,66 × 8,66 m hovedkropp • 5,95×2,10 m nord-overbygg (32,7°) • 4,77×3,00 m vest-fløy (14,3 m² Vest-veranda • symmetrisk vestfasade) • 4 østvinduer • 9,0 m² syd-veranda")}</text>',
        f'<line x1="1580" y1="145" x2="1580" y2="{H - 95}" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
        f'<line x1="48" y1="1085" x2="{W - 48}" y2="1085" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
    ]
    svg.extend(d_vest.els)
    svg.extend(d_ost.els)
    svg.extend(d_sor.els)
    svg.extend(d_nord.els)

    svg.append(f'<rect x="58" y="{H - 84}" width="{W - 116}" height="58" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="86" y="{H - 48}" font-size="16" font-weight="600" fill="#1e293b">{esc("• Gesims 6,10 m • Hovedmøne 8,88 m (32,7°) • Vest tverrgavl 7,63 m (+33 cm klar pipe!) • Kun 3 vindusmål (19× 120×140 • 4× 60×140 • 2× 120×110 • 230 cm overkant) + 7 takvinduer (symmetrisk vestfasade!)")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "fasader_konsolidering_alle4.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
