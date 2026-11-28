#!/usr/bin/env python3
"""
Exact 3D mathematical perspective projection from NORTHWEST for Myrteveien 6 —
ALTERNATIV 3 SYMMETRISK (4,30 | 6,00 | 4,30 m = 14,60 m total length):
  - Left Panel:  Full 3/4 Northwest view from the driveway showing the complete symmetric
                 14,60 m house, 6,00 m x 3,00 m west cross-wing (37,2°, ridge -50 cm = 8,38 m),
                 centered 1F west veranda door, 3 windows 2F, 90x94 cm west loft window,
                 original 1946 chimney dead-center on cross-wing (46,4 cm clear south / 73,1 cm north),
                 4,30 m full-depth NW slate patio + double north veranda door, AND the
                 2,10 m north extension with stately 2,30 m covered entry portal!
  - Right Panel: Closer North-Northwest perspective focusing directly into the stately
                 2,30 m x 2,10 m covered entry portal (156 cm grand entry door with symmetric
                 sidelights on the main north wall, paired white classical columns, warm wall
                 lanterns, wide granite/slate steps, and 60+ cm clearance below 2F Trapp window!).
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D, esc
from generate_3d_perspektiv_nordvest import add_kors_north, add_siding_north

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1460.0       # Y = 0 (South) .. 1460 (North)
WEST_D = 300.0         # X = -300 .. 0
Y_S, Y_N = 430.0, 1030.0   # 6,00 m cross-wing (4,30 | 6,00 | 4,30 m)
Y_MID = 730.0
NORTH_D = 210.0        # Y = 1460 .. 1670
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN   # 888.0 cm
Z_RIDGE_WING = Z_RIDGE_MAIN - 50.0        # 838.0 cm (-50 cm!)
T_WING = (Z_RIDGE_WING - Z_EAVES) / 300.0 # tan(37.23°) = 0.760
X_STOP = (Z_RIDGE_WING - Z_EAVES) / T_MAIN  # 355.1 cm


def add_west_veranda_door(sc: Scene3D, x_wall, y1, y2, z1, z2, layer=2):
    """Double French veranda door with kors-sprosse styling on west-facing wall (facing -X)."""
    x_out = x_wall - 1.5
    sc.add_poly([(x_out, y1 - 6, z1 - 4), (x_out, y2 + 6, z1 - 4), (x_out, y2 + 6, z2 + 6), (x_out, y1 - 6, z2 + 6)],
                "#ffffff", stroke="#475569", sw=1.1, layer=layer, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(x_out - 0.5, y1, z1), (x_out - 0.5, y2, z1), (x_out - 0.5, y2, z2), (x_out - 0.5, y1, z2)],
                "#475569", stroke="#1e293b", sw=1.3, layer=layer, auto_shade=False, depth_bias=-6.0)
    zb = z1 + (z2 - z1) * 0.27
    sc.add_poly([(x_out - 0.9, y1 + 2, z1 + 2), (x_out - 0.9, y2 - 2, z1 + 2), (x_out - 0.9, y2 - 2, zb), (x_out - 0.9, y1 + 2, zb)],
                "#f8fafc", stroke="#64748b", sw=1.0, layer=layer, auto_shade=False, depth_bias=-7.0)
    zm = zb + (z2 - zb) * 0.64
    sc.add_poly([(x_out - 0.8, y1 + 2, zm), (x_out - 0.8, y2 - 2, zm), (x_out - 0.8, y2 - 2, z2 - 2), (x_out - 0.8, y1 + 2, z2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.45, depth_bias=-7.0)
    sc.add_line((x_out - 1.2, y1, zb), (x_out - 1.2, y2, zb), stroke="#ffffff", sw=2.3, layer=layer, depth_bias=-9.0)
    sc.add_line((x_out - 1.2, y1, zm), (x_out - 1.2, y2, zm), stroke="#ffffff", sw=2.1, layer=layer, depth_bias=-9.0)
    ym = (y1 + y2) / 2.0
    sc.add_line((x_out - 1.2, ym, z1), (x_out - 1.2, ym, z2), stroke="#ffffff", sw=2.5, layer=layer, depth_bias=-9.0)


def add_stately_north_door(sc: Scene3D, y_wall, x_center, z1, z2, layer=8):
    """Stately 156 x 210 cm grand entry door with symmetric sidelights & warm lanterns on main north wall (+Y)."""
    y_out = y_wall + 1.5
    x1, x2 = x_center - 78.0, x_center + 78.0  # 156 cm total width (28 + 100 + 28)
    # Classical pediment header & outer white casing (kept behind door & both sidelights cleanly!)
    sc.add_poly([(x1 - 8, y_out, z1), (x2 + 8, y_out, z1), (x2 + 8, y_out, z2 + 8), (x1 - 8, y_out, z2 + 8)],
                "#ffffff", stroke="#334155", sw=1.4, layer=layer, auto_shade=False, depth_bias=60.0)
    sc.add_poly([(x1 - 14, y_out + 1.5, z2 + 6), (x2 + 14, y_out + 1.5, z2 + 6), (x2 + 14, y_out + 1.5, z2 + 15), (x1 - 14, y_out + 1.5, z2 + 15)],
                "#f1f5f9", stroke="#1e293b", sw=1.3, layer=layer, auto_shade=False, depth_bias=-60.0)
    # Center solid grand entry door (100 cm: x_center-50 .. x_center+50)
    dx1, dx2 = x_center - 50.0, x_center + 50.0
    sc.add_poly([(dx1, y_out + 0.6, z1), (dx2, y_out + 0.6, z1), (dx2, y_out + 0.6, z2), (dx1, y_out + 0.6, z2)],
                "#ffffff", stroke="#0f172a", sw=1.6, layer=layer, auto_shade=False, depth_bias=20.0)
    # Upper 4-pane window inside grand door
    sc.add_poly([(dx1 + 16, y_out + 1.0, z2 - 84), (dx2 - 16, y_out + 1.0, z2 - 84), (dx2 - 16, y_out + 1.0, z2 - 14), (dx1 + 16, y_out + 1.0, z2 - 14)],
                "#93c5fd", stroke="#334155", sw=1.1, layer=layer, auto_shade=False, depth_bias=-30.0)
    sc.add_line((x_center, y_out + 1.3, z2 - 84), (x_center, y_out + 1.3, z2 - 14), stroke="#ffffff", sw=2.2, layer=layer, depth_bias=-50.0)
    sc.add_line((dx1 + 16, y_out + 1.3, z2 - 49), (dx2 - 16, y_out + 1.3, z2 - 49), stroke="#ffffff", sw=2.2, layer=layer, depth_bias=-50.0)
    # Lower decorative recessed door panel + classic brass/steel handle
    sc.add_poly([(dx1 + 16, y_out + 0.9, z1 + 16), (dx2 - 16, y_out + 0.9, z1 + 16), (dx2 - 16, y_out + 0.9, z2 - 98), (dx1 + 16, y_out + 0.9, z2 - 98)],
                "#f8fafc", stroke="#94a3b8", sw=1.1, layer=layer, auto_shade=False, depth_bias=-25.0)
    sc.add_poly([(dx1 + 10, y_out + 1.8, z1 + 98), (dx1 + 22, y_out + 1.8, z1 + 98), (dx1 + 22, y_out + 1.8, z1 + 103), (dx1 + 10, y_out + 1.8, z1 + 103)],
                "#334155", stroke="#0f172a", sw=0.8, layer=layer, auto_shade=False, depth_bias=-60.0)
    # Left & right symmetric glass sidelights (26 cm each — guaranteed in front of white casing!)
    for (sx1, sx2) in [(x1, dx1 - 2), (dx2 + 2, x2)]:
        sc.add_poly([(sx1, y_out + 0.6, z1), (sx2, y_out + 0.6, z1), (sx2, y_out + 0.6, z2), (sx1, y_out + 0.6, z2)],
                    "#f8fafc", stroke="#334155", sw=1.2, layer=layer, auto_shade=False, depth_bias=-15.0)
        sc.add_poly([(sx1 + 4, y_out + 1.0, z1 + 65), (sx2 - 4, y_out + 1.0, z1 + 65), (sx2 - 4, y_out + 1.0, z2 - 10), (sx1 + 4, y_out + 1.0, z2 - 10)],
                    "#bae6fd", stroke="#475569", sw=1.0, layer=layer, auto_shade=False, depth_bias=-35.0)
        sc.add_line((sx1 + 4, y_out + 1.3, z1 + 112), (sx2 - 4, y_out + 1.3, z1 + 112), stroke="#ffffff", sw=1.8, layer=layer, depth_bias=-55.0)
        sc.add_line((sx1 + 4, y_out + 1.3, z1 + 156), (sx2 - 4, y_out + 1.3, z1 + 156), stroke="#ffffff", sw=1.8, layer=layer, depth_bias=-55.0)
    # Pair of classic warm exterior wall lanterns flanking the grand doorway!
    for lx in [x1 - 20, x2 + 12]:
        sc.add_poly([(lx, y_out + 2.5, z2 - 54), (lx + 9, y_out + 2.5, z2 - 54), (lx + 9, y_out + 2.5, z2 - 34), (lx, y_out + 2.5, z2 - 34)],
                    "#fbbf24", stroke="#1e293b", sw=1.2, layer=layer, auto_shade=False, depth_bias=-70.0)


def add_white_column(sc: Scene3D, x1, x2, y1, y2, z1, z2, layer=9):
    """3D classical white wooden portal column with base & capital."""
    # Front (+Y) and West (-X) faces
    sc.add_poly([(x1, y2, z1), (x2, y2, z1), (x2, y2, z2), (x1, y2, z2)], "#ffffff", stroke="#334155", sw=1.3, layer=layer)
    sc.add_poly([(x1, y1, z1), (x1, y2, z1), (x1, y2, z2), (x1, y1, z2)], "#f1f5f9", stroke="#334155", sw=1.3, layer=layer)
    # East (+X) face (visible on right column when looking from NNW!)
    sc.add_poly([(x2, y1, z1), (x2, y2, z1), (x2, y2, z2), (x2, y1, z2)], "#e2e8f0", stroke="#334155", sw=1.1, layer=layer)
    # Classical base & capital collars
    for (za, zb) in [(z1, z1 + 14), (z2 - 12, z2)]:
        sc.add_poly([(x1 - 3, y2 + 2, za), (x2 + 3, y2 + 2, za), (x2 + 3, y2 + 2, zb), (x1 - 3, y2 + 2, zb)],
                    "#f8fafc", stroke="#334155", sw=1.1, layer=layer, depth_bias=-3.0)
        sc.add_poly([(x1 - 2, y1 - 2, za), (x1 - 2, y2 + 2, za), (x1 - 2, y2 + 2, zb), (x1 - 2, y1 - 2, zb)],
                    "#e2e8f0", stroke="#334155", sw=1.1, layer=layer, depth_bias=-3.0)


def build_alt3_nw_scene(cam: Camera3D, closeup: bool = False):
    sc = Scene3D(cam)
    sc.sun = (-0.62, 0.58, 0.53)

    # Lawn + gravel driveway in north-west
    sc.add_poly([(-1000, -450, 0), (1500, -450, 0), (1500, 2750, 0), (-1000, 2750, 0)],
                "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-580, 1475, 1), (1150, 1475, 1), (1150, 2650, 1), (-580, 2650, 1)],
                "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)

    if not closeup:
        # --- 4,0 m L-SHAPED SOUTH/SW SLATE TERRACE (visible around SW corner in full view!) ---
        sc.add_poly([(-WEST_D, -400, 18), (866, -400, 18), (866, 0, 18), (-WEST_D, 0, 18)],
                    "#64748b", stroke="#334155", sw=1.2, layer=0, auto_shade=True, ambient=0.72)
        sc.add_poly([(-WEST_D, 0, 18), (0, 0, 18), (0, Y_S, 18), (-WEST_D, Y_S, 18)],
                    "#64748b", stroke="#334155", sw=1.2, layer=0, auto_shade=True, ambient=0.72)

        # --- MAIN HOUSE SOUTH FLANK (X=0, Y=0..430) — behind cross-wing from NW, keep cleanly on layer=0! ---
        sc.add_poly([(0, 0, 0), (0, Y_S, 0), (0, Y_S, 40), (0, 0, 40)], "#64748b", layer=0)
        sc.add_poly([(0, 0, 40), (0, Y_S, 40), (0, Y_S, Z_EAVES), (0, 0, Z_EAVES)], "#ffffff", stroke="#334155", sw=1.6, layer=0)
        sc.add_siding_west(0, 0, Y_S, 40, Z_EAVES, layer=0)
        for (wy1, wy2) in [(72, 196), (254, 366)]:
            sc.add_kors_window_west(0, wy1, wy2, 103, 248, layer=0)
            sc.add_kors_window_west(0, wy1, wy2, 383, 528, layer=0)

        # --- 6,00 m x 3,00 m WEST CROSS-WING (X=-300..0, Y=430..1030, ridge Z=838 = -50 cm!) ---
        sc.add_poly([(-WEST_D, Y_S, 0), (-WEST_D, Y_N, 0), (-WEST_D, Y_N, 40), (-WEST_D, Y_S, 40)], "#64748b", layer=1)
        sc.add_poly([(-WEST_D, Y_N, 0), (0, Y_N, 0), (0, Y_N, 40), (-WEST_D, Y_N, 40)], "#475569", layer=1)
        sc.add_poly([(-WEST_D, Y_S, 40), (-WEST_D, Y_N, 40), (-WEST_D, Y_N, Z_EAVES), (-WEST_D, Y_S, Z_EAVES)],
                    "#ffffff", stroke="#1e293b", sw=1.7, layer=1)
        sc.add_siding_west(-WEST_D, Y_S, Y_N, 40, Z_EAVES, layer=1)
        sc.add_poly([(-WEST_D, Y_N, 40), (0, Y_N, 40), (0, Y_N, Z_EAVES), (-WEST_D, Y_N, Z_EAVES)],
                    "#f8fafc", stroke="#1e293b", sw=1.7, layer=1)
        add_siding_north(sc, Y_N, -WEST_D, 0, 40, Z_EAVES, layer=1)

        sc.add_kors_window_west(-WEST_D, 490, 630, 100, 255, layer=2)
        add_west_veranda_door(sc, -WEST_D, 660, 800, 40, 255, layer=2)
        sc.add_kors_window_west(-WEST_D, 830, 970, 100, 255, layer=2)
        sc.add_poly([(-WEST_D - 80, 645, 16), (-WEST_D, 645, 16), (-WEST_D, 815, 16), (-WEST_D - 80, 815, 16)],
                    "#64748b", stroke="#334155", sw=1.2, layer=1, auto_shade=True)
        for (wy1, wy2) in [(490, 630), (660, 800), (830, 970)]:
            sc.add_kors_window_west(-WEST_D, wy1, wy2, 380, 530, layer=2)

        xc_n = -WEST_D / 2.0
        add_kors_north(sc, Y_N, xc_n - 75, xc_n + 75, 42, 252, is_door=True, layer=2)
        add_kors_north(sc, Y_N, xc_n - 65, xc_n + 65, 383, 528, single=False, layer=2)
        sc.add_poly([(-WEST_D, Y_N, 18), (0, Y_N, 18), (0, TOTAL_L, 18), (-WEST_D, TOTAL_L, 18)],
                    "#64748b", stroke="#334155", sw=1.4, layer=1, auto_shade=True, ambient=0.72)
        for gx in range(-240, 0, 60):
            sc.add_line((gx, Y_N, 18.6), (gx, TOTAL_L, 18.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
        for gy in range(int(Y_N) + 60, int(TOTAL_L), 60):
            sc.add_line((-WEST_D, gy, 18.6), (0, gy, 18.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
        sc.add_poly([(-WEST_D, TOTAL_L, 0), (0, TOTAL_L, 0), (0, TOTAL_L, 18), (-WEST_D, TOTAL_L, 18)], "#475569", stroke="#1e293b", sw=1.1, layer=1)
        sc.add_poly([(-WEST_D, Y_N, 0), (-WEST_D, TOTAL_L, 0), (-WEST_D, TOTAL_L, 18), (-WEST_D, Y_N, 18)], "#475569", stroke="#1e293b", sw=1.1, layer=1)

        # --- MAIN HOUSE WALLS NORTH OF CROSS-WING (X=0..866, Y=1030..1460) ---
        sc.add_poly([(0, Y_N, 0), (0, TOTAL_L, 0), (0, TOTAL_L, 40), (0, Y_N, 40)], "#64748b", layer=2)
        sc.add_poly([(0, Y_N, 40), (0, TOTAL_L, 40), (0, TOTAL_L, Z_EAVES), (0, Y_N, Z_EAVES)], "#ffffff", stroke="#334155", sw=1.7, layer=2)
        sc.add_siding_west(0, Y_N, TOTAL_L, 40, Z_EAVES, layer=2)
        for (wy1, wy2) in [(1094, 1206), (1264, 1388)]:
            sc.add_kors_window_west(0, wy1, wy2, 103, 248, layer=3)
            sc.add_kors_window_west(0, wy1, wy2, 383, 528, layer=3)

    # Main North Gable wall (Y=1460, X=0..866)
    sc.add_poly([(0, TOTAL_L, 0), (866, TOTAL_L, 0), (866, TOTAL_L, 40), (0, TOTAL_L, 40)], "#64748b", layer=2)
    sc.add_poly([(0, TOTAL_L, 40), (866, TOTAL_L, 40), (866, TOTAL_L, Z_EAVES), (433, TOTAL_L, Z_RIDGE_MAIN), (0, TOTAL_L, Z_EAVES)],
                "#ffffff", stroke="#1e293b", sw=1.8, layer=2)
    add_siding_north(sc, TOTAL_L, 0, 866, 40, Z_EAVES, layer=2)

    # Main North Gable windows (1F 62cm Trapp X=128..190, 2F 124cm Trapp X=128..252, Loft X=375..491)
    add_kors_north(sc, TOTAL_L, 128, 190, 103, 248, single=True, layer=3)
    add_kors_north(sc, TOTAL_L, 128, 252, 383, 528, single=False, layer=3)
    add_kors_north(sc, TOTAL_L, 375, 491, 655, 770, single=False, layer=3)

    # --- MAIN WEST ROOF SLOPE + CHIMNEY + CROSS-WING ROOF (full view only — zero visual clutter in portal closeup!) ---
    ov_x = -35.0
    z_ov = Z_EAVES + ov_x * T_MAIN
    if not closeup:
        sc.add_poly([(ov_x, -35, z_ov), (ov_x, TOTAL_L + 35, z_ov), (433, TOTAL_L + 35, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN)],
                    "#334155", stroke="#0f172a", sw=1.8, layer=4, ambient=0.58)
        for frac in [0.18, 0.36, 0.54, 0.72, 0.88]:
            rx = ov_x + (433 - ov_x) * frac
            rz = z_ov + (Z_RIDGE_MAIN - z_ov) * frac + 0.8
            sc.add_line((rx, 0, rz), (rx, TOTAL_L + 32, rz), stroke="#475569", sw=0.8, layer=4, depth_bias=-1.0, opacity=0.6)
        x_a, x_b = 225.0, 345.0
        z_a = Z_EAVES + x_a * T_MAIN + 3.0
        z_b = Z_EAVES + x_b * T_MAIN + 3.0
        for (sy1, sy2) in [(160, 270), (1190, 1300)]:
            sc.add_poly([(x_a, sy1, z_a), (x_a, sy2, z_a), (x_b, sy2, z_b), (x_b, sy1, z_b)],
                        "#7dd3fc", stroke="#0f172a", sw=1.8, layer=5, auto_shade=False)
    # North gable roof fascia
    sc.add_poly([(ov_x, TOTAL_L + 35, z_ov), (433, TOTAL_L + 35, Z_RIDGE_MAIN), (433, TOTAL_L + 35, Z_RIDGE_MAIN + 16), (ov_x, TOTAL_L + 35, z_ov + 16)],
                "#ffffff", stroke="#1e293b", sw=1.2, layer=5)
    sc.add_poly([(433, TOTAL_L + 35, Z_RIDGE_MAIN), (866 + 35, TOTAL_L + 35, z_ov), (866 + 35, TOTAL_L + 35, z_ov + 16), (433, TOTAL_L + 35, Z_RIDGE_MAIN + 16)],
                "#e2e8f0", stroke="#1e293b", sw=1.2, layer=5)

    if not closeup:
        ov_w = 28.0
        z_w_ov = Z_EAVES - ov_w * T_WING
        sc.add_poly([
            (-WEST_D - 28, Y_MID, Z_RIDGE_WING),
            (X_STOP, Y_MID, Z_RIDGE_WING),
            (0, Y_N + ov_w, z_w_ov),
            (-WEST_D - 28, Y_N + ov_w, z_w_ov),
        ], "#1e293b", stroke="#0f172a", sw=1.8, layer=5, ambient=0.55)
        for frac in [0.22, 0.44, 0.66, 0.85]:
            ry = Y_MID + (Y_N + ov_w - Y_MID) * frac
            rz = Z_RIDGE_WING + (z_w_ov - Z_RIDGE_WING) * frac + 0.8
            rx_end = X_STOP * (1.0 - frac)
            sc.add_line((-WEST_D - 26, ry, rz), (rx_end, ry, rz), stroke="#334155", sw=0.8, layer=5, depth_bias=-1.0, opacity=0.6)

        cx1, cx2, cy1, cy2 = 135.0, 230.0, 685.0, 740.0
        cz_base = Z_RIDGE_WING - 28.0
        cz_t = 922.0
        sc.add_poly([(cx1, cy1, cz_base), (cx1, cy2, cz_base), (cx1, cy2, cz_t), (cx1, cy1, cz_t)], "#64748b", stroke="#1e293b", sw=1.4, layer=6)
        sc.add_poly([(cx1, cy2, cz_base), (cx2, cy2, cz_base), (cx2, cy2, cz_t), (cx1, cy2, cz_t)], "#475569", stroke="#1e293b", sw=1.4, layer=6)
        sc.add_poly([(cx1 - 5, cy1 - 5, cz_t), (cx2 + 5, cy1 - 5, cz_t), (cx2 + 5, cy2 + 5, cz_t), (cx1 - 5, cy2 + 5, cz_t)], "#334155", stroke="#0f172a", sw=1.3, layer=6)

        sc.add_poly([(-WEST_D, Y_S, Z_EAVES), (-WEST_D, Y_N, Z_EAVES), (-WEST_D, Y_MID, Z_RIDGE_WING)],
                    "#ffffff", stroke="#1e293b", sw=1.7, layer=6)
        sc.add_kors_window_west(-WEST_D, Y_MID - 45, Y_MID + 45, 640, 734, layer=6)
        sc.add_poly([(-WEST_D - 28, Y_MID, Z_RIDGE_WING), (-WEST_D - 28, Y_N + ov_w, z_w_ov), (-WEST_D - 28, Y_N + ov_w, z_w_ov + 14), (-WEST_D - 28, Y_MID, Z_RIDGE_WING + 14)],
                    "#ffffff", stroke="#1e293b", sw=1.2, layer=7)
        sc.add_poly([(-WEST_D - 28, Y_MID, Z_RIDGE_WING), (-WEST_D - 28, Y_S - ov_w, z_w_ov), (-WEST_D - 28, Y_S - ov_w, z_w_ov + 14), (-WEST_D - 28, Y_MID, Z_RIDGE_WING + 14)],
                    "#e2e8f0", stroke="#1e293b", sw=1.2, layer=7)

    # --- ALT 1 2,10 m NORTH EXTENSION WITH STATELY 2,30 m COVERED ENTRY PORTAL! ---
    # Exact sync with Fasade Nord (X = 866 - x_plot):
    #   Enclosed Bod/Kjeller + Garderobe/Vindfang: X = 451 .. 866 (4,15 m wide)
    #   Stately covered entry portal:              X = 221 .. 451 (2,30 m wide x 2,10 m deep!)
    #   Grand entry door w/ symmetric sidelights:  X = 258 .. 414 (156 cm wide, center X=336) ON MAIN NORTH WALL Y=1460!
    nx_w = 221.0
    nx_enc = 451.0
    nx_e = 866.0
    nx_mid = (nx_w + nx_e) / 2.0  # 543.5
    ny_n = TOTAL_L + NORTH_D      # 1670.0
    nz_eaves = 290.0
    nz_ridge = nz_eaves + 322.5 * T_MAIN  # 497.0 cm

    # Porch slate/granite landing & wide inviting front + wrap steps!
    sc.add_poly([(nx_w, TOTAL_L, 0), (nx_e, TOTAL_L, 0), (nx_e, ny_n, 0), (nx_w, ny_n, 0)], "#64748b", layer=7)
    sc.add_poly([(nx_w, ny_n, 0), (nx_e, ny_n, 0), (nx_e, ny_n, 40), (nx_w, ny_n, 40)], "#475569", stroke="#334155", sw=1.2, layer=7)
    sc.add_poly([(nx_w, TOTAL_L, 0), (nx_w, ny_n, 0), (nx_w, ny_n, 40), (nx_w, TOTAL_L, 40)], "#475569", stroke="#334155", sw=1.2, layer=7)
    sc.add_poly([(nx_w, TOTAL_L, 40), (nx_enc, TOTAL_L, 40), (nx_enc, ny_n, 40), (nx_w, ny_n, 40)], "#94a3b8", stroke="#475569", sw=1.2, layer=7)
    # 2 wide front granite/slate steps facing north (across full 2,30 m portal opening!)
    sc.add_poly([(nx_w + 10, ny_n, 26), (nx_enc - 10, ny_n, 26), (nx_enc - 10, ny_n + 36, 26), (nx_w + 10, ny_n + 36, 26)],
                "#94a3b8", stroke="#475569", sw=1.1, layer=7)
    sc.add_poly([(nx_w + 10, ny_n + 36, 13), (nx_enc - 10, ny_n + 36, 13), (nx_enc - 10, ny_n + 36, 26), (nx_w + 10, ny_n + 36, 26)],
                "#64748b", stroke="#334155", sw=1.0, layer=7)
    sc.add_poly([(nx_w + 22, ny_n + 36, 13), (nx_enc - 22, ny_n + 36, 13), (nx_enc - 22, ny_n + 70, 13), (nx_w + 22, ny_n + 70, 13)],
                "#cbd5e1", stroke="#475569", sw=1.1, layer=7)
    sc.add_poly([(nx_w + 22, ny_n + 70, 0), (nx_enc - 22, ny_n + 70, 0), (nx_enc - 22, ny_n + 70, 13), (nx_w + 22, ny_n + 70, 13)],
                "#94a3b8", stroke="#475569", sw=1.0, layer=7)
    # Subtle side step on west edge of portal for easy access from NV slate patio
    sc.add_poly([(nx_w - 38, TOTAL_L + 22, 20), (nx_w, TOTAL_L + 22, 20), (nx_w, ny_n - 22, 20), (nx_w - 38, ny_n - 22, 20)],
                "#94a3b8", stroke="#475569", sw=1.0, layer=7)

    # Sheltered white panelled ceiling (soffit) inside the 2,30 x 2,10 m entry portal
    sc.add_poly([(nx_w, TOTAL_L, nz_eaves - 10), (nx_enc, TOTAL_L, nz_eaves - 10), (nx_enc, ny_n, nz_eaves - 10), (nx_w, ny_n, nz_eaves - 10)],
                "#e2e8f0", stroke="#94a3b8", sw=1.0, layer=8, auto_shade=False)
    for sy_s in range(int(TOTAL_L) + 30, int(ny_n), 30):
        sc.add_line((nx_w + 2, sy_s, nz_eaves - 10.4), (nx_enc - 2, sy_s, nz_eaves - 10.4), stroke="#cbd5e1", sw=0.8, layer=8, depth_bias=-2.0)

    # STATELY GRAND ENTRY DOOR (156 x 210 cm w/ symmetric sidelights & 2 lanterns) ON MAIN NORTH WALL inside portal!
    add_stately_north_door(sc, TOTAL_L, x_center=336.0, z1=40.0, z2=250.0, layer=8)

    # WEST WALL OF ENCLOSED GARDEROBE/VINDFANG (X = 451, facing into portal) with sleek narrow window
    sc.add_poly([(nx_enc, TOTAL_L, 40), (nx_enc, ny_n, 40), (nx_enc, ny_n, nz_eaves), (nx_enc, TOTAL_L, nz_eaves)],
                "#f8fafc", stroke="#1e293b", sw=1.7, layer=8)
    sc.add_siding_west(nx_enc, TOTAL_L, ny_n, 40, nz_eaves, layer=8)
    sc.add_kors_window_west(nx_enc, TOTAL_L + 78, TOTAL_L + 140, 108, 238, single=True, layer=8)

    # NORTH WALL OF ENCLOSED GARDEROBE/VINDFANG + BOD/KJELLER (X = 451..866)
    sc.add_poly([(nx_enc, ny_n, 40), (nx_e, ny_n, 40), (nx_e, ny_n, nz_eaves), (nx_enc, ny_n, nz_eaves)],
                "#ffffff", stroke="#1e293b", sw=1.8, layer=8)
    add_siding_north(sc, ny_n, nx_enc, nx_e, 40, nz_eaves, layer=8)
    add_kors_north(sc, ny_n, 519, 651, 102, 242, single=False, layer=9)  # Garderobe/Vindfang double (x_plot=215..347)
    add_kors_north(sc, ny_n, 736, 808, 108, 240, single=True, layer=9)   # Bod/Kjeller narrow (x_plot=58..130)

    # PAIR OF CLASSICAL WHITE PORTAL COLUMNS framing the 2,30 m opening + header beam!
    add_white_column(sc, nx_w, nx_w + 18, ny_n - 18, ny_n, 40, nz_eaves, layer=9)
    add_white_column(sc, nx_enc - 18, nx_enc, ny_n - 18, ny_n, 40, nz_eaves, layer=9)
    # Classical white header beam across front & west side of portal
    sc.add_poly([(nx_w, ny_n, nz_eaves - 12), (nx_enc, ny_n, nz_eaves - 12), (nx_enc, ny_n, nz_eaves + 2), (nx_w, ny_n, nz_eaves + 2)],
                "#ffffff", stroke="#1e293b", sw=1.3, layer=9)
    sc.add_poly([(nx_w, TOTAL_L, nz_eaves - 12), (nx_w, ny_n, nz_eaves - 12), (nx_w, ny_n, nz_eaves + 2), (nx_w, TOTAL_L, nz_eaves + 2)],
                "#f1f5f9", stroke="#1e293b", sw=1.3, layer=9)

    # NORTH EXTENSION PARALLEL 32,7° SALTAK GABLE TRIANGLE + WEST ROOF SLOPE
    sc.add_poly([(nx_w, ny_n, nz_eaves), (nx_e, ny_n, nz_eaves), (nx_mid, ny_n, nz_ridge)],
                "#ffffff", stroke="#1e293b", sw=1.8, layer=9)
    ov_n = 26.0
    z_n_ov = nz_eaves - ov_n * T_MAIN
    sc.add_poly([
        (nx_w - ov_n, TOTAL_L, z_n_ov),
        (nx_w - ov_n, ny_n + 26, z_n_ov),
        (nx_mid, ny_n + 26, nz_ridge),
        (nx_mid, TOTAL_L, nz_ridge),
    ], "#1e293b", stroke="#0f172a", sw=1.8, layer=10, ambient=0.52)
    sc.add_poly([(nx_w - ov_n, ny_n + 26, z_n_ov), (nx_mid, ny_n + 26, nz_ridge), (nx_mid, ny_n + 26, nz_ridge + 14), (nx_w - ov_n, ny_n + 26, z_n_ov + 14)],
                "#ffffff", stroke="#1e293b", sw=1.1, layer=10)
    sc.add_poly([(nx_mid, ny_n + 26, nz_ridge), (nx_e + ov_n, ny_n + 26, z_n_ov), (nx_e + ov_n, ny_n + 26, z_n_ov + 14), (nx_mid, ny_n + 26, nz_ridge + 14)],
                "#e2e8f0", stroke="#1e293b", sw=1.1, layer=10)

    # Clean callouts strictly in open sky/driveway
    if not closeup:
        sc.add_text_at((433, TOTAL_L, Z_RIDGE_MAIN + 45), "2,10 m nord-tilbygg (32,7°) • 2,30 m herskapelig portal", dx=-45, dy=-18, size=13, weight="800", fill="#1d4ed8", anchor="start")
        sc.add_text_at((-WEST_D, Y_MID, Z_RIDGE_WING + 55), "6,00×3,00 m (-50 cm • 90×94 loft)", dx=60, dy=-28, size=13, weight="800", fill="#0f172a", anchor="middle")
        sc.add_text_at((-WEST_D / 2, TOTAL_L, 0), "4,30 m NV skiferplatting + verandadør", dx=30, dy=40, size=13, weight="800", fill="#0369a1")
    else:
        sc.add_text_at((336, ny_n + 95, 10), "2,30 × 2,10 m herskapelig overbygd inngangsportal", dx=0, dy=40, size=15, weight="800", fill="#1d4ed8", anchor="middle")
        sc.add_text_at((336, ny_n + 95, 10), "156 × 210 cm ytterdør m/ symmetriske sideglass, søyler & utelykter", dx=0, dy=60, size=13, weight="600", fill="#334155", anchor="middle")

    return sc.render()


def main():
    W, H = 2400, 1180
    pw, ph = 1140, 910
    py = 195
    p1x, p2x = 40, 1220

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        "<defs>",
        '  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">',
        '    <stop offset="0%" stop-color="#bae6fd"/>',
        '    <stop offset="68%" stop-color="#f0f9ff"/>',
        '    <stop offset="100%" stop-color="#fef3c7"/>',
        "  </linearGradient>",
        f'  <clipPath id="clipL"><rect x="{p1x}" y="{py}" width="{pw}" height="{ph}" rx="10"/></clipPath>',
        f'  <clipPath id="clipR"><rect x="{p2x}" y="{py}" width="{pw}" height="{ph}" rx="10"/></clipPath>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="48" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Eksakt 3D-modell NORD-VEST: Alternativ 3 Symmetrisk (4,30 | 6,00 | 4,30 m)")}</text>',
        f'<text x="48" y="92" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Herskapelig 2,30 × 2,10 m overbygd inngangsportal (156 cm dør m/ sideglass på nordvegg) + 6,00 m kryssgavl (-50 cm, verandadør vest)")}</text>',

        # Left Panel Header
        f'<rect x="{p1x}" y="138" width="{pw}" height="46" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5" rx="8"/>',
        f'<text x="{p1x + pw / 2}" y="168" font-size="20" font-weight="800" fill="#1e40af" text-anchor="middle">{esc("HELHET NORD-VEST — 14,60 m symmetrisk + 6,00 m kryssgavl (-50 cm) + nord-tilbygg")}</text>',
        f'<rect x="{p1x}" y="{py}" width="{pw}" height="{ph}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',

        # Right Panel Header
        f'<rect x="{p2x}" y="138" width="{pw}" height="46" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5" rx="8"/>',
        f'<text x="{p2x + pw / 2}" y="168" font-size="20" font-weight="800" fill="#c2410c" text-anchor="middle">{esc("NÆRBILDE INNGANGSPARTI (NORD-NORDVEST) — 2,30 m herskapelig portal under 32,7° saltak")}</text>',
        f'<rect x="{p2x}" y="{py}" width="{pw}" height="{ph}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',
    ]

    # Left camera: Full 3/4 NW overview showing full 14,60 m west facade + north extension
    cam_l = Camera3D(
        pos=(-2180.0, 3450.0, 790.0),
        target=(140.0, 880.0, 390.0),
        fov_deg=35.0,
        cx=p1x + pw / 2.0 + 18,
        cy=py + ph * 0.54,
        width=pw * 0.96,
    )
    # Right camera: True eye-level arrival closeup straight on the stately 2,30 x 2,10 m entry portal (ZERO west/roof clutter!)
    cam_r = Camera3D(
        pos=(315.0, 2920.0, 200.0),
        target=(445.0, 1520.0, 232.0),
        fov_deg=35.0,
        cx=p2x + pw / 2.0,
        cy=py + ph * 0.56,
        width=pw * 0.96,
    )

    svg.append('<g clip-path="url(#clipL)">')
    svg.extend(build_alt3_nw_scene(cam_l, closeup=False))
    svg.append("</g>")

    svg.append('<g clip-path="url(#clipR)">')
    svg.extend(build_alt3_nw_scene(cam_r, closeup=True))
    svg.append("</g>")

    svg.append(
        f'<text x="{W / 2}" y="1146" font-size="16" font-weight="600" fill="#475569" text-anchor="middle">'
        f'{esc("Matematisk eksakt 1:1 3D-projeksjon (null AI-forvrengning) • 2,30 × 2,10 m overbygd portal • 60+ cm fri klaring under 2. etg trappevindu • 46,4 cm klar av pipe")}'
        f'</text>'
    )
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "perspektiv_3d_alt3_nordvest_eksakt.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
