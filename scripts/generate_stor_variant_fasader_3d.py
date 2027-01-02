#!/usr/bin/env python3
"""
Generate complete 1:100 architectural elevations (Vest, Øst, Sør, Nord) AND
exact 3D wireframe/shaded comparison (Liten 11,66 m vs. Stor 14,70 m) for:
  STOR VARIANT (ALT 4 + SYMMETRISK 4,30 | 6,10 | 4,30 m = 14,70 m):
    - Main house: 14,70 × 8,66 m (+3,04 m south extension!)
    - West facade: 4,30 m north (100 % reuse of existing north west wall!) |
                   6,10 m × 3,00 m west cross-gable wing (32,7° ridge +8,06 m = 82 cm below main ridge +8,88 m!) |
                   4,30 m south (100 % mirrored!)
    - NV cantilevered glass balcony (0 posts): 3,00 × 1,84 m (5,52 m²) — 100 % clear of entire 2F stair window!
    - ALT 4 3,10 m north addition: 1,80 m open portal + 1,30 m vestibule w/ M6×14 west window + flush east door Z=0,00 + M6×14 east window!
    - Cantilevered South Veranda (3,90 × 2,30 m, 0 POSTS — steel beam in 2F floor!)

Outputs:
  - assets/images/drawings/fasader_stor_variant_alle4.{svg,png}
  - assets/images/drawings/sammenligning_liten_vs_stor_fasader.{svg,png}
  - /tmp/ref_cad_stor_vest.png, /tmp/ref_cad_stor_ost.png, /tmp/ref_cad_fasade_sor_0post.png
"""

import math
import os
import subprocess
import sys
from PIL import Image

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_fasader_konsolidering as fk
from generate_fasader_alle4 import ElevDraw, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# STOR VARIANT REV 4 DIMENSIONS (cm — EKSAKT LASER-PIPE Y=702..757 + 5,40 m VESTFLØY Y=425..965 • 2 SØYLER + GLASS SYD!)
S_TOTAL_L = 1470.0         # 4,25 + 5,40 + 5,05 = 14,70 m (+3,04 m south!)
S_W_MAIN = 866.0
S_WY1 = 425.0              # Flukter 100 % eksist. 1947 U.10 nordre kjellermur!
S_WY2 = 965.0              # Forkortet -75 cm i sør -> 5,40 m bredde!
S_W_CW = S_WY2 - S_WY1     # 540,0 cm
S_WMID = (S_WY1 + S_WY2) / 2.0  # 695,0 cm (+7 cm nord for laser-oppmålt 1947-pipe!)
S_WEST_D = 300.0
S_NORTH_D = 330.0          # LÅST ALT 4 mot øst: 6,00 × 3,30 m utv. (~3,00 m innv.!)
S_BALC_N = 246.0           # Starts right at south edge of 2F stair window (126..246) -> 1,79 m deep (100 % clear!)
S_Z_EAVES = 610.0
S_T = math.tan(math.radians(32.7))
S_Z_RIDGE_MAIN = S_Z_EAVES + 433.0 * S_T          # 888,0 cm
S_Z_RIDGE_WING = S_Z_RIDGE_MAIN - 50.0            # 838,0 cm (-50 cm -> 40,2° tverrgavl!)
S_T_WING = (S_Z_RIDGE_WING - S_Z_EAVES) / (S_W_CW / 2.0)
S_Z_N_EAVES = 320.0
S_Z_N_RIDGE = S_Z_N_EAVES + ((S_W_MAIN - 266.0) / 2.0) * S_T
# EXACT LASER-VERIFIED UNMOVED 1947 CHIMNEY: X=135..230 (2 løp + 17 cm tilluft øst!), Y_plan=702..757 cm (+7 cm klar møne 695, +26,4 cm perp klar gradrenne!)
S_CHIM_Y1, S_CHIM_Y2 = 702.0, 757.0
S_CHIM_Z_N = S_Z_RIDGE_WING - (S_CHIM_Y1 - S_WMID) * S_T_WING
S_CHIM_Z_S = S_Z_RIDGE_WING - (S_CHIM_Y2 - S_WMID) * S_T_WING
S_CHIM_TOP = 928.0


def draw_west_stor(d: ElevDraw):
    """FASADE VEST — STOR VARIANT (4,30 | 6,10 | 4,30 m = 14,70 m • ALT 4 3,10 m nord • 0-stolper Syd-veranda!)."""
    d.rect(-380, -1040, S_TOTAL_L + 720, 1040, fill="#f0f9ff", opacity=0.40)
    fk.draw_terrain_lines(d, -380, S_TOTAL_L + 330)

    # Main 14,70 m west wall
    d.rect(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES - 40)
    d.rect(0, -40, S_TOTAL_L, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # ALT 4 6,00 × 3,30 m utv. (~3,00 m innv.) North Addition on LEFT (-330..0): 1,80 m open portal + 1,50 m glass-bislag w/ M6×14!
    d.rect(-S_NORTH_D, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES, fill="#e2e8f0", stroke="#0f172a", sw=2.0)
    d.siding(-S_NORTH_D, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES - 40)
    d.rect(-150, -S_Z_N_EAVES, 150, S_Z_N_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(-150, -S_Z_N_EAVES, 150, S_Z_N_EAVES - 40)
    d.rect(-150, -40, 150, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # Hel vestvegg i Vindfang (uten vestvindu -> gjestegarderobe & sittebenk!)
    d.rect(-S_NORTH_D + 4, -S_Z_N_EAVES, 14, S_Z_N_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.6)
    d.rect(-S_NORTH_D, -22, S_NORTH_D - 150, 22, fill="#64748b", stroke="#334155", sw=1.4)
    # 32,7° north roof over full 3,10 m
    z_ov_n = S_Z_N_EAVES - 30.0 * S_T
    d.poly([(-S_NORTH_D - 30, -z_ov_n), (0, -z_ov_n), (0, -S_Z_N_RIDGE), (-S_NORTH_D - 30, -S_Z_N_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    for ry in range(int(-S_Z_N_RIDGE) + 22, int(-z_ov_n), 26):
        d.line(-S_NORTH_D - 26, ry, -4, ry, stroke="#334155", sw=0.9)

    # Main 14,70 m black roof + Velux (2 stacked left over stair, 1 right over loft) + chimney
    z_ov_m = S_Z_EAVES - 45.0 * S_T
    d.poly([(-45, -z_ov_m), (S_TOTAL_L + 45, -z_ov_m), (S_TOTAL_L + 45, -S_Z_RIDGE_MAIN), (-45, -S_Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.4)
    for ry in range(int(-S_Z_RIDGE_MAIN) + 22, int(-z_ov_m), 26):
        d.line(-40, ry, S_TOTAL_L + 40, ry, stroke="#334155", sw=0.9)
    # Velux windows on main west slope
    for vx, vy, vh in [(140, -830, 108), (140, -714, 108), (1234, -830, 108)]:
        d.rect(vx, vy, 94, vh, fill="#93c5fd", stroke="#0f172a", sw=2.0)
        d.rect(vx + 5, vy + 5, 84, vh - 10, fill="#bfdbfe", opacity=0.85, stroke="#1e293b", sw=1.1)
    # UNMOVED LASER 1947 CHIMNEY (Y_plan = 702..757 -> sits 100 % on SOUTH roof slope of 5,40 m cross-gable!)
    d.poly([(S_CHIM_Y1, -S_CHIM_TOP), (S_CHIM_Y2, -S_CHIM_TOP), (S_CHIM_Y2, -S_CHIM_Z_S), (S_CHIM_Y1, -S_CHIM_Z_N)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.rect(S_CHIM_Y1 - 6, -S_CHIM_TOP - 7, (S_CHIM_Y2 - S_CHIM_Y1) + 12, 8, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(S_CHIM_Y1 - 8, -S_CHIM_TOP - 28, (S_CHIM_Y2 - S_CHIM_Y1) + 16, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.line(S_CHIM_Y1 - 2, -S_CHIM_TOP - 7, S_CHIM_Y1 - 2, -S_CHIM_TOP - 22, stroke="#0f172a", sw=1.8)
    d.line(S_CHIM_Y2 + 2, -S_CHIM_TOP - 7, S_CHIM_Y2 + 2, -S_CHIM_TOP - 22, stroke="#0f172a", sw=1.8)
    d.text((S_CHIM_Y1 + S_CHIM_Y2) / 2.0, -S_CHIM_TOP - 40, "Laser-pipe 1947 (Y=7,02..7,57 • +7 cm møne / +26,4 cm gradrenne!)", size=8.6, weight="800", fill="#0f172a")

    # North (0..425) and South (965..1470) flank windows (120×140 in 1F + 2F + Bad 2F 90×140!)
    for wx, lbl1, lbl2 in [(126, "Trapp (fastkarm)", "Trapp 2.etg"), (1224, "Spisestue sør", "TV-stue 2.etg")]:
        fk.draw_kors_win_12(d, wx, -270, 120, 140, single=False)
        fk.draw_kors_win_12(d, wx, -550, 120, 140, single=False)
        d.text(wx + 60, -95, lbl1, size=9.2, weight="700", fill="#64748b")
        d.text(wx + 60, -378, lbl2, size=9.2, weight="700", fill="#64748b")
    fk.draw_kors_win_12(d, 298, -550, 90, 140, single=False)
    d.text(343, -378, "Bad 2F", size=8.4, weight="700", fill="#0369a1")

    # Cantilevered NV GLASS BALCONY (1,79 m deep, y=246..425 -> 100 % CLEAR of 2F stair window!)
    fk.draw_glass_balcony_front(d, S_BALC_N, S_WY1, 320, 104)
    d.text((S_BALC_N + S_WY1) / 2.0, -440, "NV glass 1,79 m (opsjon)", size=8.4, weight="800", fill="#0284c7")

    # 2-POST South Veranda on RIGHT (ALLTID 2 søyler + GLASSREKKVERK som matcher NV!)
    d.rect(S_TOTAL_L + 214, -298, 14, 298, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.rect(S_TOTAL_L, -320, 230, 22, fill="#ffffff", stroke="#334155", sw=1.8)
    fk.draw_glass_balcony_front(d, S_TOTAL_L, S_TOTAL_L + 230, 320, 104)
    d.text(S_TOTAL_L + 115, -438, "Syd-veranda 2,30 m (2 søyler + glass!)", size=8.4, weight="800", fill="#0284c7")

    # 5,40 m × 3,00 m WEST CROSS-GABLE WING (y = 425..965, Z = 0..610..838, 40,2°!)
    d.rect(S_WY2, -605, 18, 605, fill="#94a3b8", opacity=0.28)
    d.rect(S_WY1, -S_Z_EAVES, S_W_CW, S_Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(S_WY1, -S_Z_EAVES, S_W_CW, S_Z_EAVES - 40)
    d.rect(S_WY1, -40, S_W_CW, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # 1. etg: 45 | 120 | 25 | 160 | 25 | 120 | 45 = 540 cm!
    fk.draw_kors_win_12(d, S_WY1 + 45, -270, 120, 140, single=False)
    fk.draw_french_door_12(d, S_WY1 + 190, -270, 160, 228)
    fk.draw_kors_win_12(d, S_WY1 + 375, -270, 120, 140, single=False)
    # 2. etg: 45 | 120 | 45 | 120 | 45 | 120 | 45 = 540 cm!
    for wx2 in [S_WY1 + 45, S_WY1 + 210, S_WY1 + 375]:
        fk.draw_kors_win_12(d, wx2, -550, 120, 140, single=False)
    d.text(S_WMID, -378, "Veststue / Bibliotek 2.etg (5,40 m • 3× 120×140)", size=9.6, weight="800", fill="#047857")

    # 40,2° Cross-gable triangle (seamless white cladding!)
    d.poly([(S_WY1, -S_Z_EAVES), (S_WY2, -S_Z_EAVES), (S_WMID, -S_Z_RIDGE_WING)],
           fill="#ffffff", stroke="#0f172a", sw=2.6)
    for y_s in range(int(-S_Z_RIDGE_WING) + 28, int(-S_Z_EAVES), 28):
        frac = (y_s - (-S_Z_RIDGE_WING)) / ((-S_Z_EAVES) - (-S_Z_RIDGE_WING))
        dx = frac * (S_W_CW / 2.0)
        d.line(S_WMID - dx + 4, y_s, S_WMID + dx - 4, y_s, stroke="#cbd5e1", sw=0.8)
    z_ov_w = S_Z_EAVES - 45.0 * S_T_WING
    d.poly([(S_WY1 - 45, -z_ov_w), (S_WMID, -S_Z_RIDGE_WING - 22), (S_WY2 + 45, -z_ov_w),
            (S_WY2 + 45, -z_ov_w + 18), (S_WMID, -S_Z_RIDGE_WING - 2), (S_WY1 - 45, -z_ov_w + 18)],
           fill="#0f172a", stroke="#0f172a", sw=1.5)

    # Dimensions
    d.dim_h(-S_NORTH_D, 0, 58, "3,30 m (~3m innv.)", color="#dc2626", bold=True)
    d.dim_h(0, S_WY1, 58, "4,25 m nord (U.10)", color="#0284c7", bold=True)
    d.dim_h(S_WY1, S_WY2, 58, "5,40 m tverrfløy vest (40,2°)", color="#059669", bold=True)
    d.dim_h(S_WY2, S_TOTAL_L, 58, "5,05 m sør", color="#0284c7", bold=True)
    d.dim_h(S_TOTAL_L, S_TOTAL_L + 230, 58, "2,30 m", color="#047857", bold=True)
    d.dim_h(0, S_TOTAL_L, 108, "14,70 m hovedkropp (+3,04 m sør) • 5,40 m vestfløy (møne 8,38 m) • Laser-pipe +7 cm møne / +26,4 cm gradrenne!", bold=True)
    d.text(S_TOTAL_L / 2.0, -1060, "STOR VARIANT REV 4 — FASADE VEST (4,25 | 5,40 | 5,05 = 14,70 m • 1:100)", size=20.5, weight="800", fill="#0f172a")
    d.text(S_TOTAL_L / 2.0, -1028, "5,40 m vest-tverrgavl (40,2°, møne 8,38 m) • Laser-pipe (2 løp + tilluft øst) • 1,79 m NV glass • 2 søyler + glass Syd", size=11.0, weight="600", fill="#059669")


def draw_east_stor(d: ElevDraw):
    """FASADE ØST — STOR VARIANT (14,70 m • 5 vindusakser • 4 lysgraver • 0-stolper Syd-veranda • ALT 4 3,10 m nord)."""
    d.rect(-340, -1040, S_TOTAL_L + 740, 1040, fill="#f0f9ff", opacity=0.40)
    fk.draw_terrain_lines(d, -340, S_TOTAL_L + 380)

    # 2-POST South Veranda on LEFT (2 søyler + GLASSREKKVERK!)
    d.rect(-228, -298, 14, 298, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.rect(-230, -320, 230, 22, fill="#ffffff", stroke="#334155", sw=1.8)
    fk.draw_glass_balcony_front(d, -230, 0, 320, 104)
    d.text(-115, -438, "Syd-veranda 2,30 m (2 søyler + glass)", size=8.4, weight="800", fill="#0284c7")

    # Main 14,70 m east wall
    d.rect(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES - 40)
    d.rect(0, -40, S_TOTAL_L, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # ALT 4 3,10 m North Addition on RIGHT (M6×14 window + flush east door Z=0,00!)
    d.rect(S_TOTAL_L, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(S_TOTAL_L, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES - 40)
    d.rect(S_TOTAL_L, -40, S_NORTH_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    fk.draw_kors_win_12(d, S_TOTAL_L + 68, -270, 60, 140, single=True)
    dx = S_TOTAL_L + 195
    d.rect(dx, -214, 100, 210, fill="#f8fafc", stroke="#1e293b", sw=1.8)
    d.rect(dx + 14, -200, 72, 86, fill="#dbeafe", stroke="#475569", sw=1.0)
    d.line(dx + 14, -170, dx + 86, -170, stroke="#ffffff", sw=2.4)
    d.line(dx + 50, -200, dx + 50, -114, stroke="#ffffff", sw=2.4)
    d.rect(dx + 14, -102, 72, 84, fill="none", stroke="#94a3b8", sw=1.0)
    z_ov_n = S_Z_N_EAVES - 30.0 * S_T
    d.poly([(S_TOTAL_L, -z_ov_n), (S_TOTAL_L + S_NORTH_D + 30, -z_ov_n),
            (S_TOTAL_L + S_NORTH_D + 30, -S_Z_N_RIDGE), (S_TOTAL_L, -S_Z_N_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    for ry in range(int(-S_Z_N_RIDGE) + 22, int(-z_ov_n), 26):
        d.line(S_TOTAL_L + 4, ry, S_TOTAL_L + S_NORTH_D + 26, ry, stroke="#334155", sw=0.9)

    # Main 14,70 m east roof + 4 symmetrically aligned Velux roof windows (4-deling hele veien opp!) + unmoved chimney
    z_ov_m = S_Z_EAVES - 45.0 * S_T
    d.poly([(-45, -z_ov_m), (S_TOTAL_L + 45, -z_ov_m), (S_TOTAL_L + 45, -S_Z_RIDGE_MAIN), (-45, -S_Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.4)
    for ry in range(int(-S_Z_RIDGE_MAIN) + 22, int(-z_ov_m), 26):
        d.line(-40, ry, S_TOTAL_L + 40, ry, stroke="#334155", sw=0.9)
    for vx in [140, 497, 853, 1210]:
        d.rect(vx, -815, 120, 134, fill="#93c5fd", stroke="#0f172a", sw=2.0)
        d.rect(vx + 6, -809, 108, 122, fill="#bfdbfe", opacity=0.85, stroke="#1e293b", sw=1.1)
    # UNMOVED LASER 1947 CHIMNEY peeking cleanly above East roof ridge: East elevation X = S_TOTAL_L - Y_plan -> 1470-757..1470-702 = 713..768!
    d.rect(713, -S_CHIM_TOP, 55, S_CHIM_TOP - S_Z_RIDGE_MAIN + 8, fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.rect(707, -S_CHIM_TOP - 7, 67, 8, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(705, -S_CHIM_TOP - 28, 71, 6, fill="#0f172a", stroke="#334155", sw=1.3)

    # 4 EQUAL SYMMETRICAL EAST WINDOW AXES (4 vinduer i hver etasje -> større rom inne!):
    # 140 | 120 | 237 | 120 | 236 | 120 | 237 | 120 | 140 = 1470 cm!
    for wx in [140, 497, 853, 1210]:
        fk.draw_kors_win_12(d, wx, -270, 120, 140, single=False)
        fk.draw_kors_win_12(d, wx, -550, 120, 140, single=False)

    # 4 identical 120×80 basement escape windows in lightwells aligned under the 4 axes!
    for bx in [140, 497, 853, 1210]:
        d.rect(bx - 16, -24, 152, 82, fill="#cbd5e1", opacity=0.55, stroke="#475569", sw=1.4, dash="4,3")
        d.rect(bx, -22, 120, 72, fill="#ffffff", stroke="#0f172a", sw=2.0)
        d.rect(bx + 8, -14, 104, 56, fill="#bae6fd", stroke="#334155", sw=1.0)
        d.line(bx + 60, -14, bx + 60, 42, stroke="#ffffff", sw=2.4)

    d.dim_h(-230, 0, 108, "2,30 m", color="#047857", bold=True)
    d.dim_h(0, S_TOTAL_L, 108, "14,70 m østfasade (4-deling: 4 vinduer per etasje + 4 lysgraver + 4 Velux)", bold=True)
    d.dim_h(S_TOTAL_L, S_TOTAL_L + S_NORTH_D, 108, "3,30 m ALT 4", color="#dc2626", bold=True)
    d.text(S_TOTAL_L / 2.0, -1060, "STOR VARIANT — FASADE ØST (4-DELING • 4 VINDUER PER ETG + 4 VELUX • 1:100)", size=19.5, weight="800", fill="#0f172a")
    d.text(S_TOTAL_L / 2.0, -1028, "4 helt symmetriske vindusakser (større rom inne!) • 4 takvinduer på loftet • 4 like 120×80 lysgraver • 6×3 m ALT 4 flat øst-inngang", size=11.0, weight="600", fill="#059669")


def draw_south_stor(d: ElevDraw):
    """FASADE SØR — STOR VARIANT (8,66 m sørgavl + 3,00 m vestfløy m/ maksimert 8,38 m møne + uflyttet pipe + 0-stolper Syd-veranda!)."""
    d.rect(-440, -1040, 1480, 1040, fill="#f0f9ff", opacity=0.40)
    fk.draw_terrain_lines(d, -440, 1040)

    # 2-story West Wing on LEFT (x = -300..0, Z = 0..610) + MAXIMIZED 8,38 m (36,8°) cross-gable roof!
    d.rect(-S_WEST_D, -S_Z_EAVES, S_WEST_D, S_Z_EAVES, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(-S_WEST_D, -S_Z_EAVES, S_WEST_D, S_Z_EAVES - 40)
    d.rect(-S_WEST_D, -40, S_WEST_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    fk.draw_kors_win_12(d, -210, -270, 120, 140, single=False)
    fk.draw_kors_win_12(d, -210, -550, 120, 140, single=False)
    d.text(-150, -95, "Veststue sør", size=9.4, weight="700", fill="#64748b")
    d.text(-150, -378, "Vestfløy 2F", size=9.4, weight="700", fill="#047857")
    x_val = (S_Z_RIDGE_WING - S_Z_EAVES) / S_T  # 355,1 cm
    d.poly([(-S_WEST_D - 55, -S_Z_RIDGE_WING), (x_val, -S_Z_RIDGE_WING), (0, -595), (-S_WEST_D - 55, -595)],
           fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-S_Z_RIDGE_WING) + 22, -595, 26):
        d.line(-S_WEST_D - 50, ry, 0, ry, stroke="#334155", sw=0.9)
    d.text(-150, -S_Z_RIDGE_WING - 16, "40,2° vestfløy 5,40 m (+8,38 m • -50 cm!)", size=9.2, weight="800", fill="#059669")

    # UNMOVED EXISTING 1947 CHIMNEY rising DIRECTLY OUT OF THE SOUTH ROOF SLOPE of the west cross-gable (X=135..230, Z=797..928)!
    d.rect(135, -S_CHIM_TOP, 95, S_CHIM_TOP - S_CHIM_Z_S, fill="#1e293b", stroke="#0f172a", sw=2.2)
    d.line(135, -S_CHIM_Z_S, 230, -S_CHIM_Z_S, stroke="#94a3b8", sw=2.2)   # Pipebeslag mot syd-taket (+7,97 m)
    d.rect(129, -S_CHIM_TOP - 7, 107, 8, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(127, -S_CHIM_TOP - 28, 111, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.line(133, -S_CHIM_TOP - 7, 133, -S_CHIM_TOP - 22, stroke="#0f172a", sw=1.8)
    d.line(232, -S_CHIM_TOP - 7, 232, -S_CHIM_TOP - 22, stroke="#0f172a", sw=1.8)

    # Main 8,66 m South Gable
    d.poly([(0, 0), (S_W_MAIN, 0), (S_W_MAIN, -S_Z_EAVES), (433, -S_Z_RIDGE_MAIN), (0, -S_Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -S_Z_EAVES, S_W_MAIN, S_Z_EAVES - 40)
    d.rect(0, -40, S_W_MAIN, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    z_ov_m = -(S_Z_EAVES - 55.0 * S_T)
    d.poly([(-55, z_ov_m), (433, -S_Z_RIDGE_MAIN - 16), (S_W_MAIN + 55, z_ov_m),
            (S_W_MAIN + 42, z_ov_m + 12), (433, -S_Z_RIDGE_MAIN + 6), (-42, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)

    # 100 % symmetric South Gable windows + centered 160 cm double veranda doors + 0-POST South Veranda!
    fk.draw_kors_win_12(d, 85, -270, 120, 140, single=False)
    fk.draw_french_door_12(d, 353, -270, 160, 228)
    fk.draw_kors_win_12(d, 661, -270, 120, 140, single=False)
    fk.draw_kors_win_12(d, 85, -550, 120, 140, single=False)
    fk.draw_french_door_12(d, 353, -550, 160, 228)
    fk.draw_kors_win_12(d, 661, -550, 120, 140, single=False)
    fk.draw_kors_win_12(d, 373, -768, 120, 110, single=False)
    # 2-POST South Veranda (X=238..628, Z=320 — ALLTID 2 søyler + GLASSREKKVERK!)
    d.rect(244, -298, 14, 298, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.rect(608, -298, 14, 298, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.rect(238, -320, 390, 22, fill="#ffffff", stroke="#334155", sw=2.0)
    fk.draw_glass_balcony_front(d, 238, 628, 320, 104)
    d.text(433, -438, "Syd-veranda 9,0 m² (ALLTID 2 søyler + glassrekkverk!)", size=9.0, weight="800", fill="#0284c7")

    d.dim_h(-S_WEST_D, 0, 75, "3,00 m vest", color="#059669", bold=True)
    d.dim_h(0, S_W_MAIN, 75, "8,66 m (100 % symmetrisk sørgavl • 2 søyler + glass)", bold=True)
    d.text(283, -1060, "STOR VARIANT — FASADE SØR (2 SØYLER + GLASSREKKVERK • 1:100)", size=20.0, weight="800", fill="#0f172a")
    d.text(283, -1028, "Maksimert vestfløy (+8,38 m = -50 cm) • Uflyttet 1947-pipe (+7 cm klar møne!) • 9,0 m² Syd-veranda (2 søyler + glass)", size=11.0, weight="600", fill="#059669")


def draw_north_stor(d: ElevDraw):
    """FASADE NORD — STOR VARIANT (6,00×3,30 m ALT 4 + 3,00 m vestfløy m/ 8,38 m møne + 1,84 m NV glassbalkong!)."""
    d.rect(-140, -1040, 1500, 1040, fill="#f0f9ff", opacity=0.40)
    fk.draw_terrain_lines(d, -140, 1360)

    # 2-story West Wing on RIGHT (x = 866..1166, Z = 0..610) + MAXIMIZED 8,38 m (36,8°) cross-gable roof!
    d.rect(S_W_MAIN, -S_Z_EAVES, S_WEST_D, S_Z_EAVES, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(S_W_MAIN, -S_Z_EAVES, S_WEST_D, S_Z_EAVES - 40)
    d.rect(S_W_MAIN, -40, S_WEST_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    fk.draw_kors_win_12(d, 956, -270, 120, 140, single=False)
    d.rect(968, -550, 96, 228, fill="#f8fafc", stroke="#1e293b", sw=1.6)
    d.rect(978, -540, 76, 148, fill="#dbeafe", stroke="#475569", sw=1.0)
    d.line(978, -490, 1054, -490, stroke="#ffffff", sw=2.8)
    d.line(1016, -540, 1016, -392, stroke="#ffffff", sw=2.8)
    d.rect(978, -382, 76, 50, fill="#ffffff", stroke="#94a3b8", sw=1.0)
    fk.draw_glass_balcony_front(d, S_W_MAIN, S_W_MAIN + S_WEST_D, 320, 104)
    d.text(S_W_MAIN + S_WEST_D / 2.0, -438, "NV glassbalkong 3,00×1,79 m (opsjon)", size=8.4, weight="800", fill="#0284c7")
    x_val = (S_Z_RIDGE_WING - S_Z_EAVES) / S_T  # 355,1 cm
    d.poly([(S_W_MAIN - x_val, -S_Z_RIDGE_WING), (S_W_MAIN + S_WEST_D + 55, -S_Z_RIDGE_WING),
            (S_W_MAIN + S_WEST_D + 55, -595), (S_W_MAIN, -595)], fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-S_Z_RIDGE_WING) + 22, -595, 26):
        d.line(S_W_MAIN, ry, S_W_MAIN + S_WEST_D + 50, ry, stroke="#334155", sw=0.9)

    # UNMOVED EXISTING 1947 CHIMNEY behind north gable (from north, X_plot = 866 - 230 .. 866 - 135 = 636..731, Z_top = +9,28 m!)
    d.rect(636, -S_CHIM_TOP, 95, S_CHIM_TOP - S_Z_RIDGE_WING + 20, fill="#1e293b", stroke="#0f172a", sw=2.2)
    d.rect(630, -S_CHIM_TOP - 7, 107, 8, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(628, -S_CHIM_TOP - 28, 111, 6, fill="#0f172a", stroke="#334155", sw=1.3)

    # Main 8,66 m North Gable
    d.poly([(0, 0), (S_W_MAIN, 0), (S_W_MAIN, -S_Z_EAVES), (433, -S_Z_RIDGE_MAIN), (0, -S_Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -S_Z_EAVES, S_W_MAIN, S_Z_EAVES - 40)
    d.rect(0, -40, S_W_MAIN, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    z_ov_m = -(S_Z_EAVES - 55.0 * S_T)
    d.poly([(-55, z_ov_m), (433, -S_Z_RIDGE_MAIN - 16), (S_W_MAIN + 55, z_ov_m),
            (S_W_MAIN + 42, z_ov_m + 12), (433, -S_Z_RIDGE_MAIN + 6), (-42, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)

    fk.draw_kors_win_12(d, 686, -270, 60, 140, single=True)
    fk.draw_kors_win_12(d, 636, -550, 120, 140, single=False)
    fk.draw_kors_win_12(d, 373, -768, 120, 110, single=False)

    # ALT 4 6,00 × 3,30 m utv. (~3,00 m innv.) North Addition (3,40 m Groventré + 2,60 m Portal/Bislag)
    px_l, px_r = 340.0, 600.0
    nx_mid = px_r / 2.0
    d.rect(0, -S_Z_N_EAVES, px_l, S_Z_N_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -S_Z_N_EAVES, px_l, S_Z_N_EAVES - 40)
    d.rect(0, -40, px_l, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    fk.draw_kors_win_12(d, 110, -268, 120, 140, single=False)
    d.rect(px_l, -S_Z_N_EAVES, px_r - px_l, S_Z_N_EAVES - 22, fill="#e2e8f0", opacity=0.30)
    d.rect(396, -274, 150, 234, fill="#ffffff", stroke="#334155", sw=1.4)
    d.rect(402, -268, 96, 228, fill="#f8fafc", stroke="#1e293b", sw=1.6)
    d.rect(498, -268, 42, 228, fill="#f8fafc", stroke="#1e293b", sw=1.5)
    d.rect(416, -252, 68, 98, fill="#dbeafe", stroke="#475569", sw=1.2)
    d.line(416, -218, 484, -218, stroke="#ffffff", sw=2.6)
    d.line(450, -252, 450, -154, stroke="#ffffff", sw=2.6)
    d.rect(507, -252, 24, 98, fill="#dbeafe", stroke="#475569", sw=1.1)
    d.line(507, -218, 531, -218, stroke="#ffffff", sw=2.6)
    d.rect(px_l, -S_Z_N_EAVES, 16, S_Z_N_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(px_r - 16, -S_Z_N_EAVES, 16, S_Z_N_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(px_l, -S_Z_N_EAVES, px_r - px_l, 14, fill="#ffffff", stroke="#1e293b", sw=1.6)
    d.rect(px_l, -22, px_r - px_l, 22, fill="#94a3b8", stroke="#334155", sw=1.5)
    # 32,7° north addition gable
    ov_n = 20.0
    z_ov_n = -(S_Z_N_EAVES - ov_n * S_T)
    d.poly([(0, -S_Z_N_EAVES), (nx_mid, -S_Z_N_RIDGE), (px_r, -S_Z_N_EAVES)], fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.poly([(-ov_n, z_ov_n), (nx_mid, -S_Z_N_RIDGE - 13), (px_r + ov_n, z_ov_n),
            (px_r + ov_n - 9, z_ov_n + 9), (nx_mid, -S_Z_N_RIDGE + 4), (-ov_n + 9, z_ov_n + 9)],
           fill="#1e293b", stroke="#0f172a", sw=1.9)

    d.dim_h(0, px_l, 75, "3,40 m (Groventré/kj.)", color="#dc2626", bold=True)
    d.dim_h(px_l, px_r, 75, "2,60 m (Portal+bislag)", color="#0369a1", bold=True)
    d.dim_h(px_r, S_W_MAIN, 75, "2,66 m fri", color="#047857", bold=True)
    d.dim_h(S_W_MAIN, S_W_MAIN + S_WEST_D, 75, "3,00 m vestfløy + NV glass", color="#0284c7", bold=True)
    d.text(583, -1060, "STOR VARIANT REV 4 — FASADE NORD (LÅST ALT 4 ØST + 5,40 m VESTFLØY • 1:100)", size=19.0, weight="800", fill="#0f172a")
    d.text(583, -1028, "LÅST ALT 4 mot øst (6,00×3,30 m, møne 5,13 m) • 1,79 m NV glass • 5,40 m vestfløy (+8,38 m, 40,2°)", size=11.0, weight="600", fill="#059669")


def main():
    # 1. Regenerate Liten (11,66 m) elevations with 6×3 m ALT 4 & 2-post South Veranda!
    fk.main()
    im_s = Image.open(os.path.join(OUT_DIR, "fasader_konsolidering_alle4.png"))
    ws, hs = im_s.size
    im_s.crop((0, int(hs * 0.50), int(ws * 0.49), int(hs * 0.94))).save("/tmp/ref_cad_fasade_sor_0post.png")

    # 2. Build COMPLETE STOR VARIANT (14,70 m) 4-ELEVATION 1:100 A3 SHEET (Vest, Øst, Sør, Nord!)
    W, H = 3360, 2240
    s = 0.68
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="96" fill="#0f172a"/>',
        f'<rect x="0" y="90" width="{W}" height="6" fill="#059669"/>',
        f'<text x="48" y="44" font-size="30" font-weight="800" fill="#ffffff">{esc("BYGGESAKSTEGNING: STOR VARIANT REV 4 — ALLE 4 FASADER (4,25 | 5,40 | 5,05 = 14,70 m • 1:100)")}</text>',
        f'<text x="48" y="75" font-size="16" font-weight="500" fill="#cbd5e1">{esc("5,40 m vest-tverrgavl (40,2°, møne 8,38 m) • Laser-pipe Y=7,02..7,57 (2 løp + tilluft øst: +7 cm møne / +26,4 cm gradrenne!) • LÅST ALT 4 øst • 2 søyler + glass Syd")}</text>',
        f'<line x1="{W/2}" y1="110" x2="{W/2}" y2="{H-40}" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="8,6"/>',
        f'<line x1="40" y1="1125" x2="{W-40}" y2="1125" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="8,6"/>',
    ]
    d_w = ElevDraw(ox=320, oy=965, scale=s)
    draw_west_stor(d_w)
    svg.extend(d_w.els)

    d_e = ElevDraw(ox=1970, oy=965, scale=s)
    draw_east_stor(d_e)
    svg.extend(d_e.els)

    d_s = ElevDraw(ox=530, oy=1985, scale=s)
    draw_south_stor(d_s)
    svg.extend(d_s.els)

    d_n = ElevDraw(ox=2020, oy=1985, scale=s)
    draw_north_stor(d_n)
    svg.extend(d_n.els)

    svg.append("</svg>")
    out_svg = os.path.join(OUT_DIR, "fasader_stor_variant_alle4.svg")
    out_png = os.path.join(OUT_DIR, "fasader_stor_variant_alle4.png")
    out_pdf = os.path.join(OUT_DIR, "byggesak_stor_fasader_1_100.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2800"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)

    # Crop exact CAD refs for Stor Vest & Stor Øst
    im_st = Image.open(out_png)
    wst, hst = im_st.size
    im_st.crop((20, int(hst * 0.05), int(wst * 0.49), int(hst * 0.50))).save("/tmp/ref_cad_stor_vest.png")
    im_st.crop((int(wst * 0.51), int(hst * 0.05), wst - 20, int(hst * 0.50))).save("/tmp/ref_cad_stor_ost.png")

    # 3. Build 1:100 exact-scale LITEN (11,66 m) vs. STOR (14,70 m) west-elevation comparison!
    W2, H2 = 2600, 2060
    t_cmp = "SAMMENLIGNING 1:100 — LITEN (11,66 m) VS. STOR VARIANT REV 4 (4,25 | 5,40 | 5,05 = 14,70 m)"
    s_cmp = "Begge vist i eksakt lik skala (1:100) fra samme nordvegg-linje • 5,40 m vestfløy (+7 cm møne / +26,4 cm gradrenne) • 2 søyler + glass Syd!"
    svg2 = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W2}" height="{H2}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W2}" height="96" fill="#0f172a"/>',
        f'<rect x="0" y="90" width="{W2}" height="6" fill="#2563eb"/>',
        f'<text x="48" y="44" font-size="28" font-weight="800" fill="#ffffff">{esc(t_cmp)}</text>',
        f'<text x="48" y="75" font-size="15.5" font-weight="500" fill="#cbd5e1">{esc(s_cmp)}</text>',
    ]
    d1 = ElevDraw(ox=480, oy=940, scale=0.76)
    fk.draw_west_konsolidering(d1)
    svg2.extend(d1.els)
    d2 = ElevDraw(ox=480, oy=1920, scale=0.76)
    draw_west_stor(d2)
    svg2.extend(d2.els)
    svg2.append("</svg>")
    cmp_svg = os.path.join(OUT_DIR, "sammenligning_liten_vs_stor_fasader.svg")
    cmp_png = os.path.join(OUT_DIR, "sammenligning_liten_vs_stor_fasader.png")
    with open(cmp_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg2))
    subprocess.run(["inkscape", cmp_svg, "--export-type=png", f"--export-filename={cmp_png}", f"--export-width={W2}"], check=True)
    print("Generated:", out_png, "and", cmp_png)


if __name__ == "__main__":
    main()
