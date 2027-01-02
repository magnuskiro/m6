#!/usr/bin/env python3
"""
Exact, museum-grade mathematical 3D perspectives from all 4 corners (NV, NØ, SV, SØ) for:
  STOR VARIANT (ALT 4 6×3 m • 4,30 | 6,10 | 4,30 m = 14,70 × 8,66 m):
    - 14,70 × 8,66 m main house (+3,04 m south extension!) with horizontal clapboard siding on all walls
    - 6,10 × 3,00 m grand west cross-gable (36,8° maximized ridge +8,38 m = ONLY 50 cm below main ridge +8,88 m!)
    - UNMOVED existing 1947 chimney (X=135..230, Y_plan=720..775 -> Y_3d=695..750, Z_top=+9,28 m!)
    - COMPLETE watertight 6,00 × 3,30 m utv. (~3,00 m innv.) ALT 4 north addition:
        * Slate portal floor (1,80 m deep) + white corner post + header beams
        * 1,50 m enclosed glass-bislag/vindfang (1,5-ytterdør M14×23 north + M6×14 west window)
        * Inner east divider wall (X=526) + 3,40 m Groventré (120×140 north + M6×14 east + flat Z=0,00 east door)
    - 4 EQUAL SYMMETRICAL EAST WINDOW AXES (4 windows per floor + 4 basement lightwells + 3 subordinate Velux!)
    - West Velux: stacked double Velux over north stair + single Velux south (mirrored!)
    - Cantilevered NV glass balcony (3,00 × 1,84 m, 0 posts, 100 % clear of entire 2F stair window!)
    - Cantilevered South Veranda (3,90 × 2,30 m, 0 POSTS — steel beam in 2F floor!)

Outputs:
  - assets/images/drawings/perspektiv_3d_stor_variant_alle4.{svg,png}
  - /tmp/ref_3d_stor_{nv,sv}.png
"""

import math
import os
import subprocess
import sys
from PIL import Image

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D, esc
import generate_3d_konsolidering as g3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

L = 1470.0                  # Y_3d = 0 (South) .. 1470 (North)
W = 866.0                   # X = 0 (West) .. 866 (East)
RX = 433.0
WY1, WY2 = 505.0, 1045.0    # Plan Y=425..965 (flukter eksist. U.10 nord, forkortet -75 cm sør -> 5,40 m!) -> Y_3d=505..1045!
WMID = 775.0                # +7 cm NORTH of laser 1947 chimney (Y_3d=713..768)!
WD = 300.0
OV = 55.0
Z2 = 320.0
ZE = 610.0
T = math.tan(math.radians(32.7))
ZR = ZE + 433.0 * T         # 888,0 cm
ZRW = ZR - 50.0             # 838,0 cm (KUN 50 cm lavere enn hovedmøne 8,88 m!)
T_WING = (ZRW - ZE) / 270.0 # 228 / 270 = 0.84444 (40,2° maksimert 5,40 m vest-tverrgavl!)
XV = (ZRW - ZE) / T         # 355,1 cm (78 cm vest for hovedmøne 433!)
ZOV = ZE - OV * T
OV_Y = OV * (T / T_WING)    # 41,8 cm (eksakt møte i takfot-høyde ZOV!)

# EXACT LASER-VERIFIED UNMOVED 1947 CHIMNEY (X = 135..230 incl. 17 cm tilluft øst, Y_plan = 702..757 -> Y_3d = 713..768!)
# Sits 100 % ON THE SOUTH ROOF SLOPE (syd-taket) of the 5,40 m west cross-gable (+7 cm clear of ridge 775, +26,4 cm perp clear of valley!)
CH_X1, CH_X2 = 135.0, 230.0
CH_Y1, CH_Y2 = 713.0, 768.0
CH_TOP = 928.0              # +90 cm over 8,38 m tverrgavl-møne (+40 cm over 8,88 m hovedmøne!)

# ALT 4 North Addition (6,00 × 3,30 m utv. = ~3,00 m innv.: Y = 1470 .. 1800)
PX1, PX2 = 266.0, 526.0
NMX = (PX1 + W) / 2.0       # 566,0
PYN = L + 330.0             # 1800,0
BISLAG_Y = L + 150.0        # 1620,0 (1,50 m glass-bislag bak + 1,80 m åpen portal foran!)
NZE = 320.0
NZR = NZE + ((W - PX1) / 2.0) * T  # 512,6
NOV = 35.0
NOV_S = 25.0
NZOV = NZE - NOV_S * T

# 4 EQUAL SYMMETRICAL EAST WINDOW AXES (140 | 120 | 237 | 120 | 236 | 120 | 237 | 120 | 140 = 1470 cm!)
# STOR keeps 4 Velux roof windows on east roof (1-to-1 aligned over all 4 east window axes!)
EAST_4_AXES = [(140.0, 260.0), (497.0, 617.0), (853.0, 973.0), (1210.0, 1330.0)]
EAST_4_VELUX = EAST_4_AXES


def add_kors_west(sc: Scene3D, x_wall, y1, y2, z1, z2, single=False, layer=4):
    xo = x_wall - 1.5
    sc.add_poly([(xo, y1 - 6, z1 - 6), (xo, y2 + 6, z1 - 6), (xo, y2 + 6, z2 + 6), (xo, y1 - 6, z2 + 6)],
                "#ffffff", stroke="#475569", sw=1.0, layer=layer, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(xo - 0.5, y1, z1), (xo - 0.5, y2, z1), (xo - 0.5, y2, z2), (xo - 0.5, y1, z2)],
                "#475569", stroke="#1e293b", sw=1.2, layer=layer, auto_shade=False, depth_bias=-6.0)
    zm = z2 - (z2 - z1) * 0.34
    sc.add_poly([(xo - 0.8, y1 + 2, zm), (xo - 0.8, y2 - 2, zm), (xo - 0.8, y2 - 2, z2 - 2), (xo - 0.8, y1 + 2, z2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.45, depth_bias=-7.0)
    sc.add_line((xo - 1.2, y1, zm), (xo - 1.2, y2, zm), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-9.0)
    if not single:
        ym = (y1 + y2) / 2.0
        sc.add_line((xo - 1.2, ym, z1), (xo - 1.2, ym, z2), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-9.0)


def add_kors_south(sc: Scene3D, y_wall, x1, x2, z1, z2, single=False, is_door=False, layer=4):
    yo = y_wall - 1.5
    sc.add_poly([(x1 - 6, yo, z1 - 6), (x2 + 6, yo, z1 - 6), (x2 + 6, yo, z2 + 6), (x1 - 6, yo, z2 + 6)],
                "#ffffff", stroke="#475569", sw=1.0, layer=layer, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(x1, yo - 0.5, z1), (x2, yo - 0.5, z1), (x2, yo - 0.5, z2), (x1, yo - 0.5, z2)],
                "#475569", stroke="#1e293b", sw=1.2, layer=layer, auto_shade=False, depth_bias=-6.0)
    if is_door:
        sc.add_poly([(x1 + 2, yo - 0.9, z1 + 2), (x2 - 2, yo - 0.9, z1 + 2), (x2 - 2, yo - 0.9, z1 + 52), (x1 + 2, yo - 0.9, z1 + 52)],
                    "#f8fafc", stroke="#64748b", sw=0.8, layer=layer, auto_shade=False, depth_bias=-8.0)
    zm = z2 - (50 if is_door else (z2 - z1) * 0.34)
    sc.add_poly([(x1 + 2, yo - 0.8, zm), (x2 - 2, yo - 0.8, zm), (x2 - 2, yo - 0.8, z2 - 2), (x1 + 2, yo - 0.8, z2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.45, depth_bias=-7.0)
    sc.add_line((x1, yo - 1.2, zm), (x2, yo - 1.2, zm), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-9.0)
    if not single:
        xm = (x1 + x2) / 2.0
        sc.add_line((xm, yo - 1.2, z1), (xm, yo - 1.2, z2), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-9.0)


def add_stor_chimney(sc: Scene3D, view: str):
    """Exact unmoved 1947 chimney (95×55 cm, X=135..230, Y_3d=680..735, Z_top=928)
    seated 100 % ON THE SOUTH ROOF SLOPE (syd-taket) of the 8,38 m west cross-gable (+52 cm clear of south valley!).
    Exact painter's layer order per camera view so gable wall & north slope cleanly occlude the base!"""
    z_s = ZRW - (WMID - CH_Y1) * T_WING   # 796,9 cm at Y_3d=680 (south face on cross-gable south slope)
    z_n = ZRW - (WMID - CH_Y2) * T_WING   # 838,0 cm at Y_3d=735 (north face flush with 8,38 m cross-gable ridge!)
    if view == "sv":
        cl = 9.0      # Rising directly out of visible south slope s_sl (layer=8.6)!
    elif view == "nv":
        cl = 7.4      # Above far south slope s_sl (7.2), BEHIND west gable wall (7.6) & north slope n_sl (8.6)!
    else:
        cl = 3.0      # In NØ/SØ: above main west slope (2.5), BEHIND main east slope (5.0)!
    sc.add_poly([(CH_X1, CH_Y1, z_s), (CH_X2, CH_Y1, z_s), (CH_X2, CH_Y1, CH_TOP), (CH_X1, CH_Y1, CH_TOP)],
                "#1e293b", stroke="#020617", sw=1.3, layer=cl)
    sc.add_poly([(CH_X1, CH_Y2, z_n), (CH_X2, CH_Y2, z_n), (CH_X2, CH_Y2, CH_TOP), (CH_X1, CH_Y2, CH_TOP)],
                "#1e293b", stroke="#020617", sw=1.3, layer=cl)
    sc.add_poly([(CH_X1, CH_Y1, z_s), (CH_X1, CH_Y2, z_n), (CH_X1, CH_Y2, CH_TOP), (CH_X1, CH_Y1, CH_TOP)],
                "#334155", stroke="#020617", sw=1.3, layer=cl)
    sc.add_poly([(CH_X2, CH_Y1, z_s), (CH_X2, CH_Y2, z_n), (CH_X2, CH_Y2, CH_TOP), (CH_X2, CH_Y1, CH_TOP)],
                "#1e293b", stroke="#020617", sw=1.3, layer=cl)
    sc.add_poly([(CH_X1 - 6, CH_Y1 - 6, CH_TOP), (CH_X2 + 6, CH_Y1 - 6, CH_TOP),
                 (CH_X2 + 6, CH_Y2 + 6, CH_TOP), (CH_X1 - 6, CH_Y2 + 6, CH_TOP)],
                "#0f172a", stroke="#020617", sw=1.2, layer=cl + 0.05)
    sc.add_poly([(CH_X1 - 8, CH_Y1 - 8, CH_TOP + 22), (CH_X2 + 8, CH_Y1 - 8, CH_TOP + 22),
                 (CH_X2 + 8, CH_Y2 + 8, CH_TOP + 22), (CH_X1 - 8, CH_Y2 + 8, CH_TOP + 22)],
                "#0f172a", stroke="#334155", sw=1.3, layer=cl + 0.1)
    for cx_p in (CH_X1, CH_X2):
        for cy_p in (CH_Y1, CH_Y2):
            sc.add_line((cx_p, cy_p, CH_TOP), (cx_p, cy_p, CH_TOP + 22), stroke="#0f172a", sw=1.6, layer=cl + 0.08)


def add_stor_house(sc: Scene3D, view: str):
    """Add complete, watertight STOR VARIANT (14,70 × 8,66 m + 6×3 m ALT 4 + 6,10 m vestfløy + 4-bay east) into sc!"""
    # 1. MAIN HOUSE SHELL
    # West wall (X=0, Y=0..L)
    if view in ("nv", "sv"):
        sc.add_poly([(0, 0, 0), (0, L, 0), (0, L, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=2.0)
        sc.add_poly([(0, 0, 40), (0, L, 40), (0, L, ZE), (0, 0, ZE)], "#ffffff", stroke="#1e293b", sw=1.8, layer=2.0)
        sc.add_siding_west(0, 0, L, 40, ZE, step=28, layer=2.0)
        for ya, yb in [(126, 246), (1224, 1344)]:
            add_kors_west(sc, 0, ya, yb, 130, 270, single=False, layer=2.4)
            add_kors_west(sc, 0, ya, yb, 410, 550, single=False, layer=2.4)
        # Master Bad 2F 90×140 west window (Y_plan=298..388 -> Y_3d=1082..1172, 100 % free north of 5,40 m wing!)
        add_kors_west(sc, 0, 1082, 1172, 410, 550, single=False, layer=2.4)

    # East wall (X=W, Y=0..L) — 4 EQUAL SYMMETRICAL WINDOW AXES + 4 BASEMENT LIGHTWELLS!
    if view in ("no", "so"):
        sc.add_poly([(W, 0, 0), (W, L, 0), (W, L, 40), (W, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=2.0)
        sc.add_poly([(W, 0, 40), (W, L, 40), (W, L, ZE), (W, 0, ZE)], "#ffffff", stroke="#1e293b", sw=1.8, layer=2.0)
        for sz in range(68, int(ZE) - 6, 28):
            sc.add_line((W + 0.5, 0, sz), (W + 0.5, L, sz), stroke="#cbd5e1", sw=0.6, layer=2.0, depth_bias=-2.0, opacity=0.65)
        for ya, yb in EAST_4_AXES:
            g3.add_kors_east(sc, W, ya, yb, 130, 270, single=False, layer=2.4)
            g3.add_kors_east(sc, W, ya, yb, 410, 550, single=False, layer=2.4)
            # 120×80 basement escape window in concrete lightwell
            sc.add_poly([(W, ya - 12, 2), (W + 62, ya - 12, 2), (W + 62, yb + 12, 2), (W, yb + 12, 2)],
                        "#94a3b8", stroke="#334155", sw=1.1, layer=2.2)
            sc.add_poly([(W + 4, ya - 4, 3), (W + 56, ya - 4, 3), (W + 56, yb + 4, 3), (W + 4, yb + 4, 3)],
                        "#334155", stroke="#1e293b", sw=0.9, layer=2.25)

    # South Gable (Y=0) + CANTILEVERED 0-POST SOUTH VERANDA!
    if view in ("sv", "so"):
        sc.add_poly([(0, 0, 0), (W, 0, 0), (W, 0, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=2.0)
        sc.add_poly([(0, 0, 40), (W, 0, 40), (W, 0, ZE), (RX, 0, ZR), (0, 0, ZE)], "#f8fafc", stroke="#1e293b", sw=1.8, layer=2.0)
        sc.add_siding_south(0, 0, W, 40, ZE, step=28, layer=2.0)
        add_kors_south(sc, 0, 85, 205, 130, 270, single=False, layer=2.4)
        add_kors_south(sc, 0, 661, 781, 130, 270, single=False, layer=2.4)
        add_kors_south(sc, 0, 353, 513, 42, 270, single=False, is_door=True, layer=2.4)
        add_kors_south(sc, 0, 85, 205, 410, 550, single=False, layer=2.4)
        add_kors_south(sc, 0, 661, 781, 410, 550, single=False, layer=2.4)
        add_kors_south(sc, 0, 353, 513, 322, 550, single=False, is_door=True, layer=2.4)
        add_kors_south(sc, 0, 373, 493, 658, 768, single=False, layer=2.4)
        # Cantilevered 0-post South Veranda (X=238..628, Y=-230..0, Z=300..320 — ZERO COLUMNS UNDER!)
        sc.add_poly([(238, 0, 300), (628, 0, 300), (628, -230, 300), (238, -230, 300)], "#94a3b8", stroke="#334155", sw=1.1, layer=3.0)
        sc.add_poly([(238, 0, 320), (628, 0, 320), (628, -230, 320), (238, -230, 320)], "#d6b084", stroke="#78350f", sw=1.1, layer=3.1)
        # LOCKED 2 WHITE 14×14 POSTS UNDER SOUTH VERANDA + GLASS RAILING (MATCHES NV GLASS BALCONY!)
        g3.add_column(sc, 248.0, -220.0, 0.0, 300.0, w=14.0, layer=3.1)
        g3.add_column(sc, 618.0, -220.0, 0.0, 300.0, w=14.0, layer=3.1)
        sc.add_poly([(238, -230, 300), (628, -230, 300), (628, -230, 320), (238, -230, 320)], "#ffffff", stroke="#1e293b", sw=1.4, layer=3.2)
        sc.add_poly([(238, 0, 300), (238, -230, 300), (238, -230, 320), (238, 0, 320)], "#f1f5f9", stroke="#1e293b", sw=1.4, layer=3.2)
        sc.add_poly([(628, 0, 300), (628, -230, 300), (628, -230, 320), (628, 0, 320)], "#f1f5f9", stroke="#1e293b", sw=1.4, layer=3.2)
        # Glass railing on South Veranda (3 sides, matching NV glass balcony!)
        sc.add_poly([(242, -226, 320), (624, -226, 320), (624, -226, 424), (242, -226, 424)], "#bae6fd", stroke="#0284c7", sw=1.2, layer=3.5, auto_shade=False, opacity=0.38)
        sc.add_poly([(242, 0, 320), (242, -226, 320), (242, -226, 424), (242, 0, 424)], "#bae6fd", stroke="#0284c7", sw=1.2, layer=3.5, auto_shade=False, opacity=0.38)
        sc.add_poly([(624, 0, 320), (624, -226, 320), (624, -226, 424), (624, 0, 424)], "#bae6fd", stroke="#0284c7", sw=1.2, layer=3.5, auto_shade=False, opacity=0.38)
        sc.add_line((242, -226, 424), (624, -226, 424), stroke="#1e293b", sw=2.3, layer=3.6)
        sc.add_line((242, 0, 424), (242, -226, 424), stroke="#1e293b", sw=2.3, layer=3.6)
        sc.add_line((624, 0, 424), (624, -226, 424), stroke="#1e293b", sw=2.3, layer=3.6)

    # 2. NORTH GABLE (Y=L) + COMPLETE WATERTIGHT 6,00 × 3,30 m ALT 4 NORTH ADDITION!
    if view in ("nv", "no"):
        sc.add_poly([(0, L, 0), (W, L, 0), (W, L, 40), (0, L, 40)], "#64748b", stroke="#334155", sw=1.2, layer=2.0)
        sc.add_poly([(0, L, 40), (W, L, 40), (W, L, ZE), (RX, L, ZR), (0, L, ZE)], "#f8fafc", stroke="#1e293b", sw=1.8, layer=2.0)
        for sz in range(68, int(ZE) - 6, 28):
            sc.add_line((0, L + 0.5, sz), (W, L + 0.5, sz), stroke="#cbd5e1", sw=0.6, layer=2.0, depth_bias=-2.0, opacity=0.65)
        g3.add_kors_north(sc, L, 373, 493, 658, 768, single=False, layer=2.4)
        g3.add_kors_north(sc, L, 110, 230, 410, 550, single=False, layer=2.4)
        g3.add_kors_north(sc, L, 120, 180, 130, 270, single=True, layer=2.4)

        # 2a) Enclosed 1,50 m warm Glass-Bislag / Vindfang (X=PX1..PX2, Y=L..BISLAG_Y) w/ 1,5-ytterdør M14×23 + M6×14 west window!
        sc.add_poly([(PX1, BISLAG_Y, 0), (PX2, BISLAG_Y, 0), (PX2, BISLAG_Y, 40), (PX1, BISLAG_Y, 40)], "#64748b", stroke="#334155", sw=1.2, layer=3.3)
        sc.add_poly([(PX1, BISLAG_Y, 40), (PX2, BISLAG_Y, 40), (PX2, BISLAG_Y, NZE), (PX1, BISLAG_Y, NZE)], "#f8fafc", stroke="#1e293b", sw=1.6, layer=3.3)
        g3.add_entry_door_north(sc, BISLAG_Y, 340.0, 382.0, 478.0, 42.0, 268.0, layer=3.6)
        if view == "nv":
            sc.add_poly([(PX1, L, 0), (PX1, BISLAG_Y, 0), (PX1, BISLAG_Y, 40), (PX1, L, 40)], "#64748b", stroke="#334155", sw=1.2, layer=3.4)
            sc.add_poly([(PX1, L, 40), (PX1, BISLAG_Y, 40), (PX1, BISLAG_Y, NZE), (PX1, L, NZE)], "#ffffff", stroke="#0f172a", sw=1.7, layer=3.4)
            sc.add_siding_west(PX1, L, BISLAG_Y, 40, NZE, step=28, layer=3.45)
            # Hel vestvegg i Vindfang (ingen vestvindu -> gjestegarderobe & sittebenk!)

        # 2b) Front 1,80 m open covered portal (X=PX1..PX2, Y=BISLAG_Y..PYN): slate floor + risers + corner column + header beams!
        sc.add_poly([(PX1, BISLAG_Y, 22), (PX2, BISLAG_Y, 22), (PX2, PYN, 22), (PX1, PYN, 22)], "#94a3b8", stroke="#334155", sw=1.3, layer=3.15)
        sc.add_poly([(PX1, PYN, 0), (PX2, PYN, 0), (PX2, PYN, 22), (PX1, PYN, 22)], "#64748b", stroke="#334155", sw=1.1, layer=3.15)
        sc.add_poly([(PX1, BISLAG_Y, 0), (PX1, PYN, 0), (PX1, PYN, 22), (PX1, BISLAG_Y, 22)], "#64748b", stroke="#334155", sw=1.1, layer=3.15)
        # Inner east divider wall of portal (X=PX2, Y=BISLAG_Y..PYN) — NO MORE HOLLOW GAP!
        if view == "nv":
            sc.add_poly([(PX2, BISLAG_Y, 0), (PX2, PYN, 0), (PX2, PYN, 40), (PX2, BISLAG_Y, 40)], "#64748b", stroke="#334155", sw=1.2, layer=3.5)
            sc.add_poly([(PX2, BISLAG_Y, 40), (PX2, PYN, 40), (PX2, PYN, NZE), (PX2, BISLAG_Y, NZE)], "#f8fafc", stroke="#1e293b", sw=1.6, layer=3.5)
            sc.add_siding_west(PX2, BISLAG_Y, PYN, 40, NZE, step=28, layer=3.52)
        g3.add_column(sc, PX1 + 9, PYN - 10, 22, NZE, w=16.0, layer=4.1)
        sc.add_poly([(PX1, PYN, NZE - 14), (PX2, PYN, NZE - 14), (PX2, PYN, NZE), (PX1, PYN, NZE)], "#ffffff", stroke="#1e293b", sw=1.3, layer=4.1)
        sc.add_poly([(PX1, BISLAG_Y, NZE - 14), (PX1, PYN, NZE - 14), (PX1, PYN, NZE), (PX1, BISLAG_Y, NZE)], "#f8fafc", stroke="#1e293b", sw=1.2, layer=4.1)

        # 2c) Enclosed 3,40 × 3,30 m East Groventré + Kjellernedgang (X=PX2..W, Y=L..PYN)
        sc.add_poly([(PX2, PYN, 0), (W, PYN, 0), (W, PYN, 40), (PX2, PYN, 40)], "#64748b", stroke="#334155", sw=1.2, layer=3.8)
        sc.add_poly([(PX2, PYN, 40), (W, PYN, 40), (W, PYN, NZE), (PX2, PYN, NZE)], "#ffffff", stroke="#0f172a", sw=1.7, layer=3.8)
        for sz in range(68, int(NZE) - 6, 28):
            sc.add_line((PX2, PYN + 0.5, sz), (W, PYN + 0.5, sz), stroke="#cbd5e1", sw=0.6, layer=3.82, depth_bias=-2.0, opacity=0.65)
        g3.add_kors_north(sc, PYN, 636, 756, 130, 270, single=False, layer=4.0)
        if view == "no":
            sc.add_poly([(W, L, 0), (W, PYN, 0), (W, PYN, 40), (W, L, 40)], "#64748b", stroke="#334155", sw=1.2, layer=3.8)
            sc.add_poly([(W, L, 40), (W, PYN, 40), (W, PYN, NZE), (W, L, NZE)], "#f8fafc", stroke="#0f172a", sw=1.7, layer=3.8)
            for sz in range(68, int(NZE) - 6, 28):
                sc.add_line((W + 0.5, L, sz), (W + 0.5, PYN, sz), stroke="#cbd5e1", sw=0.6, layer=3.82, depth_bias=-2.0, opacity=0.65)
            g3.add_kors_east(sc, W, L + 75, L + 135, 130, 270, single=True, layer=4.0)
            sc.add_poly([(W, L + 200, 4), (W + 115, L + 200, 4), (W + 115, L + 320, 4), (W, L + 320, 4)],
                        "#94a3b8", stroke="#475569", sw=1.1, layer=3.9)
            g3.add_east_door(sc, W, L + 210, L + 310, 4, 214, layer=4.0)

        # 2d) 32,7° Parallel Gable Roof over FULL 6,00 × 3,30 m ALT 4 (proper painter order!)
        e_ann = [(NMX, L, NZR), (NMX, PYN + NOV, NZR), (W + NOV_S, PYN + NOV, NZOV), (W + NOV_S, L, NZOV)]
        w_ann = [(NMX, L, NZR), (NMX, PYN + NOV, NZR), (PX1 - NOV_S, PYN + NOV, NZOV), (PX1 - NOV_S, L, NZOV)]
        far_ann, near_ann = (e_ann, w_ann) if view == "nv" else (w_ann, e_ann)
        sc.add_poly(far_ann, "#1e293b", stroke="#0f172a", sw=1.6, layer=4.2)
        sc.add_poly([(PX1, PYN, NZE), (W, PYN, NZE), (NMX, PYN, NZR)], "#ffffff", stroke="#0f172a", sw=1.7, layer=4.4)
        for sz in range(int(NZE) + 26, int(NZR) - 10, 26):
            frac = (sz - NZE) / (NZR - NZE)
            hw = ((W - PX1) / 2.0) * (1.0 - frac) - 6
            if hw > 14:
                sc.add_line((NMX - hw, PYN + 0.5, sz), (NMX + hw, PYN + 0.5, sz), stroke="#cbd5e1", sw=0.6, layer=4.42, opacity=0.65)
        sc.add_poly(near_ann, "#1e293b", stroke="#0f172a", sw=1.7, layer=4.6)
        sc.add_line((NMX, L, NZR), (NMX, PYN + NOV, NZR), stroke="#475569", sw=1.8, layer=4.65)
    elif view == "so":
        # East face of 6×3 m ALT 4 peeking behind main east wall from SØ!
        sc.add_poly([(W, L, 0), (W, PYN, 0), (W, PYN, 40), (W, L, 40)], "#64748b", stroke="#334155", sw=1.1, layer=1.0)
        sc.add_poly([(W, L, 40), (W, PYN, 40), (W, PYN, NZE), (W, L, NZE)], "#f8fafc", stroke="#1e293b", sw=1.4, layer=1.0)
        g3.add_kors_east(sc, W, L + 75, L + 135, 130, 270, single=True, layer=1.2)
        g3.add_east_door(sc, W, L + 210, L + 310, 4, 214, layer=1.2)
        sc.add_poly([(NMX, L, NZR), (NMX, PYN + NOV, NZR), (W + NOV_S, PYN + NOV, NZOV), (W + NOV_S, L, NZOV)],
                    "#1e293b", stroke="#0f172a", sw=1.4, layer=1.3)

    # 3. MAIN ROOF (32,7°) + VELUX SKYLIGHTS (West: double N + single S; East: 3 subordinate Velux!)
    l_rw = 5.0 if view in ("nv", "sv") else 2.5
    l_re = 5.0 if view in ("no", "so") else 2.5
    sc.add_poly([(RX, -OV, ZR), (RX, L + OV, ZR), (-OV, L + OV, ZOV), (-OV, -OV, ZOV)],
                "#1e293b", stroke="#0f172a", sw=1.9, layer=l_rw)
    sc.add_poly([(RX, -OV, ZR), (RX, L + OV, ZR), (W + OV, L + OV, ZOV), (W + OV, -OV, ZOV)],
                "#1e293b", stroke="#0f172a", sw=1.9, layer=l_re)
    if view in ("nv", "sv"):
        # South single Velux (Y_3d=126..246)
        xa, xb = 165.0, 330.0
        za, zb = ZE + xa * T + 3.5, ZE + xb * T + 3.5
        sc.add_poly([(xa, 126, za), (xa, 246, za), (xb, 246, zb), (xb, 126, zb)], "#7dd3fc", stroke="#0f172a", sw=1.5, layer=5.2, auto_shade=False)
        # North stacked double Velux over stair (Y_3d=1224..1344)
        for p1, p2 in [(65.0, 192.0), (200.0, 330.0)]:
            zp1, zp2 = ZE + p1 * T + 3.8, ZE + p2 * T + 3.8
            sc.add_poly([(p1, 1224, zp1), (p1, 1344, zp1), (p2, 1344, zp2), (p2, 1224, zp2)], "#7dd3fc", stroke="#0f172a", sw=1.4, layer=5.2, auto_shade=False)
    if view in ("no", "so"):
        # 4 symmetrically aligned East Velux skylights (140..260, 497..617, 853..973, 1210..1330 — 4-deling hele veien opp!)
        xa, xb = W - 330.0, W - 165.0
        za, zb = ZE + (W - xa) * T + 3.5, ZE + (W - xb) * T + 3.5
        for sy1, sy2 in EAST_4_VELUX:
            sc.add_poly([(xa - 4, sy1 - 4, za + 2), (xa - 4, sy2 + 4, za + 2), (xb + 4, sy2 + 4, zb - 2), (xb + 4, sy1 - 4, zb - 2)],
                        "#0f172a", stroke="#475569", sw=1.1, layer=5.15, auto_shade=False)
            sc.add_poly([(xa, sy1, za), (xa, sy2, za), (xb, sy2, zb), (xb, sy1, zb)],
                        "#7dd3fc", stroke="#1e293b", sw=1.4, layer=5.2, auto_shade=False)

    # 4. GRAND 6,10 × 3,00 m WEST CROSS-GABLE (36,8° maximized ridge +8,38 m!) + 1,84 m NV GLASS BALCONY!
    if view in ("nv", "sv"):
        if view == "sv":
            sc.add_poly([(-WD, WY1, 0), (0, WY1, 0), (0, WY1, 40), (-WD, WY1, 40)], "#64748b", stroke="#334155", sw=1.2, layer=6.0)
            sc.add_poly([(-WD, WY1, 40), (0, WY1, 40), (0, WY1, ZE), (-WD, WY1, ZE)], "#f8fafc", stroke="#1e293b", sw=1.7, layer=6.0)
            sc.add_siding_south(WY1, -WD, 0, 40, ZE, step=28, layer=6.02)
            add_kors_south(sc, WY1, -210, -90, 130, 270, single=False, layer=6.3)
            add_kors_south(sc, WY1, -210, -90, 410, 550, single=False, layer=6.3)
        if view == "nv":
            sc.add_poly([(-WD, WY2, 0), (0, WY2, 0), (0, WY2, 40), (-WD, WY2, 40)], "#64748b", stroke="#334155", sw=1.2, layer=6.0)
            sc.add_poly([(-WD, WY2, 40), (0, WY2, 40), (0, WY2, ZE), (-WD, WY2, ZE)], "#f8fafc", stroke="#1e293b", sw=1.7, layer=6.0)
            for sz in range(68, int(ZE) - 6, 28):
                sc.add_line((-WD, WY2 + 0.5, sz), (0, WY2 + 0.5, sz), stroke="#cbd5e1", sw=0.6, layer=6.02, opacity=0.65)
            g3.add_kors_north(sc, WY2, -210, -90, 130, 270, single=False, layer=6.3)
            g3.add_kors_north(sc, WY2, -200, -100, 322, 550, single=False, is_door=True, layer=6.3)
            by_n = 1224.0   # 1,84 m deep -> 100 % clear of entire 2F stair window (1224..1344)!
            sc.add_poly([(-WD, WY2, 320), (0, WY2, 320), (0, by_n, 320), (-WD, by_n, 320)], "#94a3b8", stroke="#334155", sw=1.1, layer=6.5)
            sc.add_poly([(-WD, by_n, 300), (0, by_n, 300), (0, by_n, 320), (-WD, by_n, 320)], "#ffffff", stroke="#334155", sw=1.3, layer=6.6)
            sc.add_poly([(-WD, WY2, 300), (-WD, by_n, 300), (-WD, by_n, 320), (-WD, WY2, 320)], "#f1f5f9", stroke="#334155", sw=1.3, layer=6.6)
            sc.add_poly([(-WD + 2, by_n - 2, 320), (0, by_n - 2, 320), (0, by_n - 2, 424), (-WD + 2, by_n - 2, 424)],
                        "#bae6fd", stroke="#0284c7", sw=1.2, layer=6.8, auto_shade=False, opacity=0.38)
            sc.add_poly([(-WD + 2, WY2, 320), (-WD + 2, by_n - 2, 320), (-WD + 2, by_n - 2, 424), (-WD + 2, WY2, 424)],
                        "#bae6fd", stroke="#0284c7", sw=1.2, layer=6.8, auto_shade=False, opacity=0.38)
            sc.add_line((-WD + 2, by_n - 2, 424), (0, by_n - 2, 424), stroke="#1e293b", sw=2.3, layer=6.9)
            sc.add_line((-WD + 2, WY2, 424), (-WD + 2, by_n - 2, 424), stroke="#1e293b", sw=2.3, layer=6.9)

        # Cross-wing West Gable Wall (X=-300, Y_3d=505..1045 = 5,40 m!)
        sc.add_poly([(-WD, WY1, 0), (-WD, WY2, 0), (-WD, WY2, 40), (-WD, WY1, 40)], "#64748b", stroke="#334155", sw=1.2, layer=7.6)
        sc.add_poly([(-WD, WY1, 40), (-WD, WY2, 40), (-WD, WY2, ZE), (-WD, WMID, ZRW), (-WD, WY1, ZE)],
                    "#ffffff", stroke="#0f172a", sw=1.8, layer=7.6)
        sc.add_siding_west(-WD, WY1, WY2, 40, ZE, step=28, layer=7.62)
        add_kors_west(sc, -WD, WY1 + 45, WY1 + 165, 130, 270, single=False, layer=8.0)
        g3.add_kors_west_door(sc, -WD, WY1 + 190, WY1 + 350, 42, 270, layer=8.0)
        add_kors_west(sc, -WD, WY1 + 375, WY1 + 495, 130, 270, single=False, layer=8.0)
        for wy in [WY1 + 45, WY1 + 210, WY1 + 375]:
            add_kors_west(sc, -WD, wy, wy + 120, 410, 550, single=False, layer=8.0)
        # Cross-wing roof slopes (40,2° maximized ridge +8,38 m = ONLY 50 cm below main ridge +8,88 m!)
        s_sl = [(-WD - OV, WMID, ZRW), (XV, WMID, ZRW), (-OV, WY1 - OV_Y, ZOV), (-WD - OV, WY1 - OV_Y, ZOV)]
        n_sl = [(-WD - OV, WMID, ZRW), (XV, WMID, ZRW), (-OV, WY2 + OV_Y, ZOV), (-WD - OV, WY2 + OV_Y, ZOV)]
        far_sl, near_sl = (n_sl, s_sl) if view == "sv" else (s_sl, n_sl)
        sc.add_poly(far_sl, "#1e293b", stroke="#0f172a", sw=1.7, layer=7.2)
        sc.add_poly(near_sl, "#1e293b", stroke="#0f172a", sw=1.8, layer=8.6)
        sc.add_line((-WD - OV, WMID, ZRW), (XV, WMID, ZRW), stroke="#475569", sw=2.0, layer=8.7)

    # 5. UNMOVED EXISTING 1947 CHIMNEY (X=135..230, Y_3d=713..768, Z_top=928)
    add_stor_chimney(sc, view)


def build_stor_3d(view: str, PW=1400, PH=900):
    configs = {
        "nv": ((-2950.0, 3950.0, 1040.0), (160.0, 880.0, 320.0), (-0.68, 0.50, 0.53),
               "NORDVEST (NV) — STOR 14,70 m • LÅST ALT 4 øst + 5,40 m vestfløy + 1,79 m NV glass"),
        "no": ((3550.0, 4050.0, 1040.0), (420.0, 840.0, 320.0), (0.72, 0.46, 0.52),
               "NORDØST (NØ) — STOR 14,70 m • 4-deling øst (4 vinduer/etg + 4 Velux) + LÅST ALT 4 øst"),
        "sv": ((-2950.0, -2450.0, 1040.0), (200.0, 560.0, 320.0), (-0.72, -0.50, 0.48),
               "SØRVEST (SV) — STOR 14,70 m • 5,40 m vestfløy + Laser-pipe (+7 cm møne / +26,4 cm renne) + 2 søyler GLASS!"),
        "so": ((3550.0, -2550.0, 1040.0), (380.0, 560.0, 320.0), (0.58, -0.62, 0.53),
               "SØRØST (SØ) — STOR 14,70 m • 2 søyler Syd-veranda m/ GLASS + 4-deling øst + 4 Velux"),
    }
    pos, tgt, sun, title = configs[view]
    cam = Camera3D(pos=pos, target=tgt, fov_deg=37.0, cx=PW / 2.0, cy=PH * 0.53, width=PW)
    sc = Scene3D(cam)
    sc.sun = sun

    # Lawn, gravel north, wrap-around slate terrace
    sc.add_poly([(-1500, -1200, 0), (2200, -1200, 0), (2200, 3000, 0), (-1500, 3000, 0)],
                "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-850, PYN, 1), (1450, PYN, 1), (1450, 2950, 1), (-850, 2950, 1)],
                "#e7e5e4", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-450, -380, 20), (W + 80, -380, 20), (W + 80, 0, 20), (-450, 0, 20)],
                "#64748b", stroke="#334155", sw=1.2, layer=0.5)
    sc.add_poly([(-450, 0, 20), (0, 0, 20), (0, L, 20), (-450, L, 20)],
                "#64748b", stroke="#334155", sw=1.2, layer=0.5)

    add_stor_house(sc, view)
    return sc.render(), title


def main():
    PW, PH = 1400, 900
    CW, CH = 2880, 1980
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="110" fill="#0f172a"/>',
        f'<rect x="0" y="104" width="{CW}" height="6" fill="#059669"/>',
        f'<text x="48" y="48" font-size="34" font-weight="800" fill="#ffffff">{esc("STOR VARIANT REV 4 (ALT 4 6×3 m) — 3D-PERSPEKTIVER ALLE 4 HJØRNER (4,25 | 5,40 | 5,05 = 14,70 m)")}</text>',
        f'<text x="48" y="88" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("LÅST ALT 4 øst • 5,40 m vestfløy (40,2°, møne 8,38 m) • Laser-pipe (2 løp + tilluft øst: +7 cm møne / +26,4 cm gradrenne!) • 2 søyler + glass Syd • 1,79 m NV glass")}</text>',
    ]
    positions = [("nv", 28, 132), ("no", 1452, 132), ("sv", 28, 1056), ("so", 1452, 1056)]
    for v, tx, ty in positions:
        els, title = build_stor_3d(v, PW, PH)
        cid = f"c3s_{v}"
        svg.append(f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{PW}" height="{PH}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, {ty})"><g clip-path="url(#{cid})">')
        svg.append(f'<rect width="{PW}" height="{PH}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{PW}" height="46" fill="#0f172a" opacity="0.88"/>')
        svg.append(f'<text x="20" y="30" font-size="17.5" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append(f'</g><rect width="{PW}" height="{PH}" fill="none" stroke="#94a3b8" stroke-width="2" rx="10"/></g>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "perspektiv_3d_stor_variant_alle4.svg")
    out_png = os.path.join(OUT_DIR, "perspektiv_3d_stor_variant_alle4.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    im = Image.open(out_png)
    w, h = im.size
    im.crop((0, int(h * 0.06), int(w * 0.50), int(h * 0.53))).save("/tmp/ref_3d_stor_nv.png")
    im.crop((0, int(h * 0.53), int(w * 0.50), h)).save("/tmp/ref_3d_stor_sv.png")
    print("Generated:", out_png)


if __name__ == "__main__":
    main()
