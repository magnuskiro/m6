#!/usr/bin/env python3
"""
Exact 3D mathematical perspective projections for Myrteveien 6 —
ALTERNATIV 2 PANEL 3 (100% centered 3,63 | 4,40 | 3,63 m = 11,66 m, 0 m south extension!):
  - Parallelt 32,7° saltak on main roof, 4,40 x 2,80 m centered west cross-wing (-1,37 m), AND 2,50 m north ext!
  - Original 1946 chimney stands 100% FREE on main 32,7° west slope (+40 cm 3D clear SOUTH of cross-wing!)
  - 3 balanced east roof skylights (Y_3D = 176, 564, 946) + shifted 12° external east basement stair!
  - Stately 2,30 x 2,50 m covered entry portal (156 cm grand door w/ symmetric sidelights) + 7,8 m² Vaskerom!
  - Veranda door WEST ONLY on 1F cross-wing + 3 aligned windows 2F + 4,0 m L-shaped south/SW slate terrace!

Outputs:
  1. assets/images/drawings/perspektiv_3d_alt2_eksakt.svg        (Sør-Vest + Nord-Øst + 1:1 Takplan/Pipeklaring)
  2. assets/images/drawings/perspektiv_3d_alt2_nordvest_eksakt.svg (Helhet Nord-Vest + Nærbilde 2,30 m inngangsportal)
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D, esc
from generate_3d_perspektiv_nordvest import add_kors_north, add_siding_north
from generate_all4_3d_refs import add_kors_east
from generate_3d_alt3_nordvest import add_west_veranda_door, add_stately_north_door, add_white_column
from generate_3d_perspektiv_nordost_alt2 import add_top_third_east

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166.0       # Y_3D = 0 (South) .. 1166 (North)
WEST_D = 280.0
Y_S, Y_N = 363.0, 803.0   # 4,40 m centered cross-wing (3,63 | 4,40 | 3,63 m)
Y_MID = 583.0
ND = 250.0             # 2,50 m north extension (Y_3D = 1166 .. 1416)
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN   # 888.0 cm
Z_RIDGE_WING = Z_EAVES + 220.0 * T_MAIN   # 751.2 cm (-136,8 cm, parallelt 32,7°!)
T_WING = T_MAIN
X_STOP = 220.0                            # 45° valleys -> +39,8 cm 3D clear NORTH of chimney (Y_3D=391..446)!


# =============================================================================
# 1. SØR-VEST 3D (EXACT 1:1)
# =============================================================================
def build_alt2_p3_sw(cam: Camera3D):
    sc = Scene3D(cam)
    sc.sun = (-0.75, -0.45, 0.48)
    wd, y_s, y_n, y_mid, tl = WEST_D, Y_S, Y_N, Y_MID, TOTAL_L

    # Lawn, gravel driveway, 4,0 m L-shaped south/SW slate terrace (3,63 m SV-krok)
    sc.add_poly([(-900, -820, 0), (1450, -820, 0), (1450, 1950, 0), (-900, 1950, 0)], "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-700, tl + 20, 1), (1100, tl + 20, 1), (1100, 1900, 1), (-700, 1900, 1)], "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)
    sc.add_poly([(-wd, -400, 22), (866, -400, 22), (866, 0, 22), (0, 0, 22), (0, y_s, 22), (-wd, y_s, 22)],
                "#64748b", stroke="#334155", sw=1.5, layer=1, auto_shade=True, ambient=0.72)
    for gx in range(int(-wd) + 80, 866, 80):
        sc.add_line((gx, -400, 22.6), (gx, y_s if gx < 0 else 0.0, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    for gy in range(-320, int(y_s), 80):
        sc.add_line((-wd, gy, 22.6), (866.0 if gy <= 0 else 0.0, gy, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    sc.add_poly([(-wd, -400, 0), (866, -400, 0), (866, -400, 22), (-wd, -400, 22)], "#475569", stroke="#1e293b", sw=1.2, layer=1)
    sc.add_poly([(-wd, -400, 0), (-wd, y_s, 0), (-wd, y_s, 22), (-wd, -400, 22)], "#475569", stroke="#1e293b", sw=1.2, layer=1)

    # Main West & South walls (11,66 m)
    sc.add_poly([(0, 0, 0), (0, tl, 0), (0, tl, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=1)
    sc.add_poly([(0, 0, 40), (0, tl, 40), (0, tl, Z_EAVES), (0, 0, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.6, layer=1)
    sc.add_poly([(0, 0, 0), (866, 0, 0), (866, 0, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=1)
    sc.add_poly([(0, 0, 40), (866, 0, 40), (866, 0, Z_EAVES), (433, 0, Z_RIDGE_MAIN), (0, 0, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.8, layer=1)
    for sz in range(68, int(Z_EAVES) - 6, 28):
        sc.add_line((-0.5, 0, sz), (-0.5, y_s, sz), stroke="#cbd5e1", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.7)
        sc.add_line((-0.5, y_n, sz), (-0.5, tl, sz), stroke="#cbd5e1", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.7)
        sc.add_line((0, -0.5, sz), (866, -0.5, sz), stroke="#cbd5e1", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.7)

    # 100% mirrored west flank windows (Y_3D = 116..246 south & 920..1050 north!)
    for (wa, wb) in [(116, 246), (920, 1050)]:
        sc.add_kors_window_west(0, wa, wb, 103, 248, layer=2)
        sc.add_kors_window_west(0, wa, wb, 383, 528, layer=2)

    # South gable + 8,2 m² glass-railing balcony
    sc.add_kors_window_south(0, 105, 235, 105, 250, layer=2)
    sc.add_kors_window_south(0, 353, 513, 42, 252, is_door=True, layer=2)
    sc.add_kors_window_south(0, 631, 761, 105, 250, layer=2)
    sc.add_kors_window_south(0, 105, 235, 385, 530, layer=2)
    sc.add_kors_window_south(0, 353, 513, 322, 532, is_door=True, layer=2)
    sc.add_south_balcony(243.0, 623.0, depth=215.0, z_floor=322.0, layer=4, columns=True)
    sc.add_kors_window_south(0, 631, 761, 385, 530, layer=2)
    sc.add_kors_window_south(0, 375, 491, 655, 770, layer=2)

    # Main west roof slope + 2 mirrored skylights + south vindskier
    ov_x = -35.0
    z_ov = Z_EAVES + ov_x * T_MAIN
    sc.add_poly([(ov_x, -35, z_ov), (ov_x, tl + 35, z_ov), (433, tl + 35, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN)], "#334155", stroke="#0f172a", sw=2.0, layer=3, ambient=0.58)
    sc.add_poly([(ov_x, -35, z_ov), (433, -35, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN + 18), (ov_x, -35, z_ov + 18)], "#ffffff", stroke="#1e293b", sw=1.2, layer=4)
    sc.add_poly([(433, -35, Z_RIDGE_MAIN), (901, -35, z_ov), (901, -35, z_ov + 18), (433, -35, Z_RIDGE_MAIN + 18)], "#f1f5f9", stroke="#1e293b", sw=1.2, layer=4)
    xa, xb = 225.0, 345.0
    for (sy1, sy2) in [(126, 236), (930, 1040)]:
        sc.add_poly([(xa, sy1, Z_EAVES + xa * T_MAIN + 3), (xa, sy2, Z_EAVES + xa * T_MAIN + 3),
                     (xb, sy2, Z_EAVES + xb * T_MAIN + 3), (xb, sy1, Z_EAVES + xb * T_MAIN + 3)],
                    "#7dd3fc", stroke="#0f172a", sw=2.0, layer=4, auto_shade=False)

    # 4,40 x 2,80 m CENTERED WEST CROSS-WING (Y_3D = 363..803, parallel 32,7° saltak Z = 751 = -137 cm!)
    sc.add_poly([(-wd, y_s, 0), (-wd, y_n, 0), (-wd, y_n, 40), (-wd, y_s, 40)], "#64748b", stroke="#334155", sw=1.2, layer=6)
    sc.add_poly([(-wd, y_s, 0), (0, y_s, 0), (0, y_s, 40), (-wd, y_s, 40)], "#475569", stroke="#334155", sw=1.2, layer=6)
    sc.add_poly([(-wd, y_s, 40), (-wd, y_n, 40), (-wd, y_n, Z_EAVES), (-wd, y_mid, Z_RIDGE_WING), (-wd, y_s, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=2.0, layer=6)
    sc.add_poly([(-wd, y_s, 40), (0, y_s, 40), (0, y_s, Z_EAVES), (-wd, y_s, Z_EAVES)], "#f8fafc", stroke="#1e293b", sw=2.0, layer=6)
    for sz in range(68, int(Z_EAVES) - 6, 28):
        sc.add_line((-wd - 0.5, y_s, sz), (-wd - 0.5, y_n, sz), stroke="#cbd5e1", sw=0.65, layer=6, depth_bias=-2.0, opacity=0.7)
        sc.add_line((-wd, y_s - 0.5, sz), (0, y_s - 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=6, depth_bias=-2.0, opacity=0.7)

    # Cross-wing west openings: 1F 100 | 132 door | 100; 2F 100 | 132 | 100!
    sc.add_kors_window_west(-wd, 397, 497, 100, 255, layer=7)
    add_west_veranda_door(sc, -wd, 517, 649, 40, 255, layer=7)
    sc.add_kors_window_west(-wd, 669, 769, 100, 255, layer=7)
    sc.add_poly([(-wd - 80, 502, 16), (-wd, 502, 16), (-wd, 664, 16), (-wd - 80, 664, 16)], "#64748b", stroke="#334155", sw=1.2, layer=5)
    for (wy_a, wy_b) in [(397, 497), (517, 649), (669, 769)]:
        sc.add_kors_window_west(-wd, wy_a, wy_b, 380, 530, layer=7)
    sc.add_kors_window_south(y_s, -205, -75, 105, 250, layer=7)
    sc.add_kors_window_south(y_s, -205, -75, 385, 530, layer=7)

    # Parallel 32,7° cross-wing roof + bright cyan SOUTH VALLEY LINE (+40 cm 3D clear NORTH of chimney!)
    ov_w = 28.0
    z_w_ov = Z_EAVES - ov_w * T_WING
    sc.add_poly([(-wd - 30, y_s - ov_w, z_w_ov), (0, y_s - ov_w, z_w_ov), (X_STOP, y_mid, Z_RIDGE_WING), (-wd - 30, y_mid, Z_RIDGE_WING)],
                "#1e293b", stroke="#0f172a", sw=2.0, layer=8, ambient=0.52)
    sc.add_poly([(-wd - 30, y_mid, Z_RIDGE_WING), (X_STOP, y_mid, Z_RIDGE_WING), (0, y_n + ov_w, z_w_ov), (-wd - 30, y_n + ov_w, z_w_ov)],
                "#334155", stroke="#0f172a", sw=1.8, layer=5, ambient=0.60)
    sc.add_line((0, y_s, Z_EAVES + 2), (X_STOP, y_mid, Z_RIDGE_WING + 2), stroke="#38bdf8", sw=2.6, dash="6,4", layer=9)
    sc.add_poly([(-wd - 30, y_s - ov_w, z_w_ov), (-wd - 30, y_mid, Z_RIDGE_WING), (-wd - 30, y_mid, Z_RIDGE_WING + 16), (-wd - 30, y_s - ov_w, z_w_ov + 16)],
                "#ffffff", stroke="#1e293b", sw=1.2, layer=9)
    sc.add_poly([(-wd - 30, y_mid, Z_RIDGE_WING), (-wd - 30, y_n + ov_w, z_w_ov), (-wd - 30, y_n + ov_w, z_w_ov + 16), (-wd - 30, y_mid, Z_RIDGE_WING + 16)],
                "#f1f5f9", stroke="#1e293b", sw=1.2, layer=9)

    # Original 1946 chimney (X=135..230, Y_3D = 1166 - 775..720 = 391..446 -> 100% FREE on main 32,7° west slope!)
    cx1, cx2, cy1, cy2 = 135.0, 230.0, 391.0, 446.0
    cz_base = Z_EAVES + cx1 * T_MAIN - 8.0
    cz_t = 968.0
    sc.add_poly([(cx1, cy1, cz_base), (cx1, cy2, cz_base), (cx1, cy2, cz_t), (cx1, cy1, cz_t)], "#64748b", stroke="#1e293b", sw=1.6, layer=9)
    sc.add_poly([(cx1, cy1, cz_base), (cx2, cy1, cz_base), (cx2, cy1, cz_t), (cx1, cy1, cz_t)], "#475569", stroke="#1e293b", sw=1.6, layer=9)
    sc.add_poly([(cx1 - 5, cy1 - 5, cz_t), (cx2 + 5, cy1 - 5, cz_t), (cx2 + 5, cy2 + 5, cz_t), (cx1 - 5, cy2 + 5, cz_t)], "#334155", stroke="#0f172a", sw=1.4, layer=9)

    sc.add_text_at((182, 418, 995), "Orig. pipe (+40 cm 3D klar sør for tverrfløy!)", dy=-10, size=14, weight="800", fill="#9a3412")
    sc.add_text_at((-wd - 45, y_mid, 10), "4,40×2,80 m (32,7°) • verandadør vest", dy=10, size=14, weight="800", fill="#0f172a", anchor="end")
    sc.add_text_at((120, -240, 10), "4,0 m skiferterrasse (3,63 m SV-krok)", dy=26, size=14, weight="800", fill="#f8fafc")
    return sc.render()


# =============================================================================
# 2. NORD-ØST 3D (3 BALANCED SKYLIGHTS + SHIFTED 12° EAST STAIR + 2,30 m PORTAL!)
# =============================================================================
def build_alt2_p3_ne(cam: Camera3D):
    sc = Scene3D(cam)
    sc.sun = (0.68, 0.52, 0.52)
    tl, nd = TOTAL_L, ND
    t_stair = math.tan(math.radians(12.0))

    sc.add_poly([(-400, -400, 0), (1900, -400, 0), (1900, 2350, 0), (-400, 2350, 0)], "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-200, tl + 20, 1), (1550, tl + 20, 1), (1550, 2250, 1), (-200, 2250, 1)], "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)
    sc.add_poly([(0, -400, 20), (866, -400, 20), (866, 0, 20), (0, 0, 20)], "#64748b", stroke="#334155", sw=1.2, layer=1)

    nx_w, nx_enc, nx_e = 221.0, 451.0, 866.0
    nx_mid = (nx_w + nx_e) / 2.0  # 543.5
    ny_n = tl + nd                # 1416.0
    nz_eaves = 290.0
    nz_ridge = nz_eaves + 322.5 * T_MAIN  # 497.0

    # 100% FLUSH continuous east wall (Y = 0..1416)
    sc.add_poly([(866, 0, 0), (866, ny_n, 0), (866, ny_n, 40), (866, 0, 40)], "#64748b", stroke="#334155", sw=1.3, layer=1)
    sc.add_poly([(866, 0, 40), (866, ny_n, 40), (866, ny_n, nz_eaves), (866, tl, nz_eaves), (866, tl, Z_EAVES), (866, 0, Z_EAVES)],
                "#ffffff", stroke="#1e293b", sw=1.8, layer=1)
    for sz in range(68, int(Z_EAVES) - 6, 30):
        y_end = ny_n if sz < nz_eaves - 4 else tl
        sc.add_line((866.5, 0, sz), (866.5, y_end, sz), stroke="#cbd5e1", sw=0.6, layer=1, depth_bias=-2.0, opacity=0.7)

    # 4 vertical east window axes (Bad 1.etg = upper-third overlys, Bad 2.etg = narrow 62 cm)
    for cy in [176, 456, 671, 946]:
        if cy == 946:
            add_top_third_east(sc, 866, cy - 62, cy + 62, 198, 248, layer=2)
        else:
            add_kors_east(sc, 866, cy - 62, cy + 62, 103, 248, single=False, layer=2)
        if cy == 671:
            add_kors_east(sc, 866, cy - 62, cy, 383, 528, single=True, layer=2)
        else:
            add_kors_east(sc, 866, cy - 62, cy + 62, 383, 528, single=False, layer=2)

    # Main north gable
    sc.add_poly([(0, tl, 0), (866, tl, 0), (866, tl, 40), (0, tl, 40)], "#64748b", layer=2)
    sc.add_poly([(0, tl, 40), (866, tl, 40), (866, tl, Z_EAVES), (433, tl, Z_RIDGE_MAIN), (0, tl, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.8, layer=2)
    add_siding_north(sc, tl, 0, 866, 40, Z_EAVES, layer=2)
    add_kors_north(sc, tl, 128, 190, 103, 248, single=True, layer=3)
    add_kors_north(sc, tl, 128, 252, 383, 528, single=False, layer=3)
    add_kors_north(sc, tl, 375, 491, 655, 770, single=False, layer=3)

    # Main east roof + 3 BALANCED SKYLIGHTS (176, 564, 946)!
    ov_x = 35.0
    z_ov = Z_EAVES - ov_x * T_MAIN
    sc.add_poly([(433, -35, Z_RIDGE_MAIN), (433, tl + 35, Z_RIDGE_MAIN), (866 + ov_x, tl + 35, z_ov), (866 + ov_x, -35, z_ov)],
                "#334155", stroke="#0f172a", sw=1.8, layer=4, ambient=0.58)
    xa, xb = 521.0, 641.0
    za = Z_RIDGE_MAIN - (xa - 433.0) * T_MAIN + 3.0
    zb = Z_RIDGE_MAIN - (xb - 433.0) * T_MAIN + 3.0
    for cy in [176, 564, 946]:
        sc.add_poly([(xa, cy - 55, za), (xa, cy + 55, za), (xb, cy + 55, zb), (xb, cy - 55, zb)],
                    "#7dd3fc", stroke="#0f172a", sw=1.8, layer=5, auto_shade=False)
    sc.add_poly([(230, 391, 888), (230, 446, 888), (230, 446, 968), (230, 391, 968)], "#475569", stroke="#1e293b", sw=1.4, layer=3)
    sc.add_poly([(433, tl + 35, Z_RIDGE_MAIN), (866 + ov_x, tl + 35, z_ov), (866 + ov_x, tl + 35, z_ov + 16), (433, tl + 35, Z_RIDGE_MAIN + 16)],
                "#ffffff", stroke="#1e293b", sw=1.2, layer=5)
    sc.add_poly([(-ov_x, tl + 35, z_ov), (433, tl + 35, Z_RIDGE_MAIN), (433, tl + 35, Z_RIDGE_MAIN + 16), (-ov_x, tl + 35, z_ov + 16)],
                "#e2e8f0", stroke="#1e293b", sw=1.2, layer=5)

    # Shifted 12° external east basement stair (Y_3D = 1241 -> 876, 1,43 m free before Sov/Pult 609..733!)
    sy_top, sy_roof_n, sy_bot = 1241.0, 1166.0, 876.0
    sx_in, sx_out, sx_roof = 866.0, 981.0, 994.0
    z_ri = 186.0
    z_ro = z_ri - (sx_roof - sx_in) * t_stair
    z_rw_p = z_ri - (sx_out - sx_in) * t_stair
    sc.add_poly([(sx_out, sy_bot, 0), (sx_out, sy_top, 0), (sx_out, sy_top, 58), (sx_out, sy_bot, 58)], "#64748b", stroke="#334155", sw=1.3, layer=6)
    sc.add_poly([(sx_out - 12, sy_bot, 58), (sx_out, sy_bot, 58), (sx_out, sy_top, 58), (sx_out - 12, sy_top, 58)], "#cbd5e1", stroke="#475569", sw=1.0, layer=6)
    sc.add_poly([(sx_in, sy_bot, 0), (sx_out, sy_bot, 0), (sx_out, sy_bot, z_rw_p), (sx_in, sy_bot, z_ri)], "#f8fafc", stroke="#1e293b", sw=1.3, layer=6)
    for py_c in [sy_roof_n - 8, (sy_roof_n + sy_bot) / 2.0, sy_bot + 8]:
        sc.add_poly([(sx_out - 10, py_c - 5, 58), (sx_out, py_c - 5, 58), (sx_out, py_c - 5, z_rw_p), (sx_out - 10, py_c - 5, z_rw_p)], "#ffffff", stroke="#334155", sw=1.0, layer=7)
    sc.add_poly([(sx_in, sy_bot - 10, z_ri + 10), (sx_in, sy_roof_n + 10, z_ri + 10), (sx_roof, sy_roof_n + 10, z_ro + 10), (sx_roof, sy_bot - 10, z_ro + 10)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=8, ambient=0.52)

    # North wall of enclosed 7,8 m² Vaskerom + 2,30 m stately portal
    sc.add_poly([(nx_enc, ny_n, 0), (nx_e, ny_n, 0), (nx_e, ny_n, 40), (nx_enc, ny_n, 40)], "#475569", layer=7)
    sc.add_poly([(nx_enc, ny_n, 40), (nx_e, ny_n, 40), (nx_e, ny_n, nz_eaves), (nx_enc, ny_n, nz_eaves)], "#ffffff", stroke="#1e293b", sw=1.8, layer=7)
    add_siding_north(sc, ny_n, nx_enc, nx_e, 40, nz_eaves, layer=7)
    add_kors_north(sc, ny_n, 519, 651, 102, 242, single=False, layer=8)
    add_kors_north(sc, ny_n, 736, 808, 108, 240, single=True, layer=8)
    sc.add_poly([(nx_w, tl, 40), (nx_enc, tl, 40), (nx_enc, ny_n, 40), (nx_w, ny_n, 40)], "#94a3b8", stroke="#475569", sw=1.2, layer=7)
    sc.add_poly([(nx_w + 10, ny_n, 20), (nx_enc - 10, ny_n, 20), (nx_enc - 10, ny_n + 45, 20), (nx_w + 10, ny_n + 45, 20)], "#cbd5e1", stroke="#475569", sw=1.1, layer=7)
    add_stately_north_door(sc, tl, x_center=336.0, z1=40.0, z2=250.0, layer=8)
    add_white_column(sc, nx_w, nx_w + 18, ny_n - 18, ny_n, 40, nz_eaves, layer=9)
    add_white_column(sc, nx_enc - 18, nx_enc, ny_n - 18, ny_n, 40, nz_eaves, layer=9)

    # North extension parallel 32,7° gable + east roof slope
    sc.add_poly([(nx_w, ny_n, nz_eaves), (nx_e, ny_n, nz_eaves), (nx_mid, ny_n, nz_ridge)], "#ffffff", stroke="#1e293b", sw=1.8, layer=9)
    ov_n = 26.0
    z_n_ov = nz_eaves - ov_n * T_MAIN
    sc.add_poly([(nx_mid, tl, nz_ridge), (nx_mid, ny_n + 26, nz_ridge), (nx_e + ov_n, ny_n + 26, z_n_ov), (nx_e + ov_n, tl, z_n_ov)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=10, ambient=0.52)
    sc.add_poly([(nx_mid, ny_n + 26, nz_ridge), (nx_e + ov_n, ny_n + 26, z_n_ov), (nx_e + ov_n, ny_n + 26, z_n_ov + 14), (nx_mid, ny_n + 26, nz_ridge + 14)],
                "#ffffff", stroke="#1e293b", sw=1.1, layer=10)
    sc.add_poly([(nx_w - ov_n, ny_n + 26, z_n_ov), (nx_mid, ny_n + 26, nz_ridge), (nx_mid, ny_n + 26, nz_ridge + 14), (nx_w - ov_n, ny_n + 26, z_n_ov + 14)],
                "#e2e8f0", stroke="#1e293b", sw=1.1, layer=10)

    sc.add_text_at((433, 480, 920), "11,66 m fluktende østfasade (4 akser + 3 takvinduer)", dy=-4, size=13, weight="800", fill="#0f172a", anchor="middle")
    sc.add_text_at((1015, 760, 120), "12° kjellertak (1,43 m fri)", dy=0, size=12.5, weight="800", fill="#047857", anchor="end")
    return sc.render()


def draw_roof_plan_alt2_p3(ox: float, oy: float, sc: float = 0.28):
    els = []
    def pt(x_h, y_p):
        return (ox + (y_p + 250) * sc, oy + (866 - x_h) * sc)

    def poly(pts, fill, stroke="#0f172a", sw=1.6):
        pstr = " ".join(f"{pt(x, y)[0]:.1f},{pt(x, y)[1]:.1f}" for x, y in pts)
        els.append(f'<polygon points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def line(x1, y1, x2, y2, stroke="#0f172a", sw=2.0, dash=None):
        p1, p2 = pt(x1, y1), pt(x2, y2)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    poly([(0, 0), (866, 0), (866, TOTAL_L), (0, TOTAL_L)], "#334155")
    poly([(221, -ND), (866, -ND), (866, 0), (221, 0)], "#475569")
    line(543.5, -ND, 543.5, 0, stroke="#f8fafc", sw=2.0)
    poly([(-WEST_D, Y_S), (0, Y_S), (X_STOP, Y_MID), (0, Y_N), (-WEST_D, Y_N)], "#1e293b")
    line(433, 0, 433, TOTAL_L, stroke="#ffffff", sw=2.6)
    line(-WEST_D, Y_MID, X_STOP, Y_MID, stroke="#34d399", sw=2.6)
    line(0, Y_S, X_STOP, Y_MID, stroke="#38bdf8", sw=2.5, dash="5,3")
    line(0, Y_N, X_STOP, Y_MID, stroke="#38bdf8", sw=2.5, dash="5,3")
    poly([(135, 720), (230, 720), (230, 775), (135, 775)], "#ea580c", stroke="#fef3c7", sw=2.0)

    p_r = pt(390, TOTAL_L - 20)
    els.append(f'<text x="{p_r[0]:.1f}" y="{p_r[1] + 18:.1f}" font-size="11.5" font-weight="800" fill="#fbbf24" text-anchor="end">Orig. pipe (100 % fritt!)</text>')
    els.append(f'<text x="{p_r[0]:.1f}" y="{p_r[1] + 34:.1f}" font-size="11" font-weight="700" fill="#38bdf8" text-anchor="end">Kilrenne +40 cm 3D nord!</text>')
    els.append(f'<text x="{p_r[0]:.1f}" y="{p_r[1] + 49:.1f}" font-size="11" font-weight="700" fill="#34d399" text-anchor="end">Standard pipebeslag</text>')
    p_n = pt(433, -125)
    els.append(f'<text x="{p_n[0]:.1f}" y="{oy - 8:.1f}" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">2,50 m nord</text>')
    p_w = pt(-WEST_D, Y_MID)
    els.append(f'<text x="{p_w[0]:.1f}" y="{p_w[1] + 22:.1f}" font-size="12.5" font-weight="800" fill="#059669" text-anchor="middle">4,40×2,80 m (32,7° • -1,37 m)</text>')
    for (ym, lbl) in [(181, "3,63 m"), (985, "3,63 m")]:
        pf = pt(-20, ym)
        els.append(f'<text x="{pf[0]:.1f}" y="{pf[1] + 22:.1f}" font-size="11.5" font-weight="700" fill="#475569" text-anchor="middle">{lbl}</text>')
    return els


def build_alt2_p3_3d_sheet():
    W, H = 2400, 1340
    p1x, py, p1w, p1h = 40, 195, 1320, 1080
    p2x, p2w, p2h = 1390, 970, 560
    p3y, p3h = 785, 490

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        "<defs>",
        '  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">',
        '    <stop offset="0%" stop-color="#bae6fd"/><stop offset="68%" stop-color="#f0f9ff"/><stop offset="100%" stop-color="#fef3c7"/>',
        "  </linearGradient>",
        f'  <clipPath id="clipSW"><rect x="{p1x}" y="{py}" width="{p1w}" height="{p1h}" rx="10"/></clipPath>',
        f'  <clipPath id="clipNE"><rect x="{p2x}" y="{py}" width="{p2w}" height="{p2h}" rx="10"/></clipPath>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#059669"/>',
        f'<text x="48" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Eksakt 3D-modell: ALTERNATIV 2 PANEL 3 (3,63 | 4,40 | 3,63 m = 11,66 m)")}</text>',
        f'<text x="48" y="92" font-size="19" font-weight="500" fill="#cbd5e1">{esc("0 m sydutvidelse • Parallelt 32,7° saltak over hele huset • Pipa 100 % fritt (+40 cm 3D klar!) • 3 takvinduer øst • 2,30 m portal")}</text>',

        f'<rect x="{p1x}" y="138" width="{p1w}" height="46" fill="#d1fae5" stroke="#059669" stroke-width="1.5" rx="8"/>',
        f'<text x="{p1x + p1w / 2}" y="168" font-size="20" font-weight="800" fill="#047857" text-anchor="middle">{esc("EKSAKT 3D SØR-VEST — 100 % sentrert 4,40×2,80 m (32,7°) + glassbalkong + 4,0 m skiferterrasse")}</text>',
        f'<rect x="{p1x}" y="{py}" width="{p1w}" height="{p1h}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',

        f'<rect x="{p2x}" y="138" width="{p2w}" height="46" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5" rx="8"/>',
        f'<text x="{p2x + p2w / 2}" y="168" font-size="19" font-weight="800" fill="#1e40af" text-anchor="middle">{esc("EKSAKT 3D NORD-ØST — 4 akser + 3 balanserte takvinduer + 2,50 m nord-tilbygg & 12° kjellertak")}</text>',
        f'<rect x="{p2x}" y="{py}" width="{p2w}" height="{p2h}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',

        f'<rect x="{p2x}" y="{p3y}" width="{p2w}" height="{p3h}" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>',
        f'<text x="{p2x + 24}" y="{p3y + 34}" font-size="19" font-weight="800" fill="#0f172a">{esc("EKSAKT TAKPLAN & PIPEKLARING (1:1 matematisk kontroll)")}</text>',
    ]

    cam_sw = Camera3D(pos=(-2050.0, -1950.0, 770.0), target=(140.0, 480.0, 385.0), fov_deg=35.0,
                      cx=p1x + p1w / 2.0 + 20, cy=py + p1h * 0.54, width=p1w * 0.96)
    cam_ne = Camera3D(pos=(2550.0, 2950.0, 710.0), target=(520.0, 720.0, 365.0), fov_deg=33.0,
                      cx=p2x + p2w / 2.0, cy=py + p2h * 0.56, width=p2w * 0.96)

    svg.append('<g clip-path="url(#clipSW)">'); svg.extend(build_alt2_p3_sw(cam_sw)); svg.append("</g>")
    svg.append('<g clip-path="url(#clipNE)">'); svg.extend(build_alt2_p3_ne(cam_ne)); svg.append("</g>")
    svg.extend(draw_roof_plan_alt2_p3(ox=p2x + 42, oy=p3y + 72, sc=0.28))

    sx, sy = p2x + 565, p3y + 84
    specs = [
        ("Hovedlengde:", "11,66 m (3,63 | 4,40 | 3,63 • 0 m syd!)"),
        ("Økonomi / Skatt:", "~1,2–1,5 mill. spart + maks 22 % fradrag"),
        ("Tverrfløy vest:", "4,40 × 2,80 m • parallelt 32,7° (-1,37 m)"),
        ("Pipeklaring:", "+40 cm 3D fritt sør for kilrenne!"),
        ("Takvinduer øst:", "3 stk balansert på østloftet"),
        ("Inngangsportal:", "2,30 × 2,50 m • 156 cm dør m/ sideglass"),
        ("Nord-tilbygg:", "4,15 × 2,50 m (7,8 m² Vaskerom)"),
        ("Soverom totalt:", "4 stk (3 i 2.etg + 1 i 1.etg)"),
        ("Stue / Kjøkken:", "21,8 m² stue • 14,5 m² kjøkken"),
    ]
    for idx, (k, v) in enumerate(specs):
        yy = sy + idx * 41
        svg.append(f'<text x="{sx}" y="{yy}" font-size="13" font-weight="800" fill="#1e293b">{esc(k)}</text>')
        svg.append(f'<text x="{sx}" y="{yy + 16}" font-size="12.5" font-weight="600" fill="#047857">{esc(v)}</text>')

    svg.append(
        f'<text x="{W / 2}" y="{H - 22}" font-size="16" font-weight="600" fill="#475569" text-anchor="middle">'
        f'{esc("Matematisk eksakt 1:1 3D-projeksjon (klassisk hvitt hus) • Kompletterer perspektiv_3d_alt2_nordvest_eksakt.png")}'
        f'</text>'
    )
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "perspektiv_3d_alt2_eksakt.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


# =============================================================================
# 3. NORD-VEST 3D + EYE-LEVEL PORTAL CLOSEUP -> perspektiv_3d_alt2_nordvest_eksakt.svg
# =============================================================================
def build_alt2_p3_nw_scene(cam: Camera3D, closeup: bool = False):
    sc = Scene3D(cam)
    sc.sun = (-0.62, 0.58, 0.53)
    wd, y_s, y_n, y_mid, tl, nd = WEST_D, Y_S, Y_N, Y_MID, TOTAL_L, ND

    sc.add_poly([(-1000, -450, 0), (1500, -450, 0), (1500, 2550, 0), (-1000, 2550, 0)], "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-580, tl + 60, 1), (1150, tl + 60, 1), (1150, 2450, 1), (-580, 2450, 1)], "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)

    if not closeup:
        sc.add_poly([(-wd, -400, 18), (866, -400, 18), (866, 0, 18), (-wd, 0, 18)], "#64748b", stroke="#334155", sw=1.2, layer=0, auto_shade=True, ambient=0.72)
        sc.add_poly([(-wd, 0, 18), (0, 0, 18), (0, y_s, 18), (-wd, y_s, 18)], "#64748b", stroke="#334155", sw=1.2, layer=0, auto_shade=True, ambient=0.72)

        # South flank (behind cross-wing)
        sc.add_poly([(0, 0, 0), (0, y_s, 0), (0, y_s, 40), (0, 0, 40)], "#64748b", layer=0)
        sc.add_poly([(0, 0, 40), (0, y_s, 40), (0, y_s, Z_EAVES), (0, 0, Z_EAVES)], "#ffffff", stroke="#334155", sw=1.6, layer=0)
        sc.add_siding_west(0, 0, y_s, 40, Z_EAVES, layer=0)
        sc.add_kors_window_west(0, 116, 246, 103, 248, layer=0)
        sc.add_kors_window_west(0, 116, 246, 383, 528, layer=0)

        # 4,40 x 2,80 m West Cross-Wing (parallel 32,7°)
        sc.add_poly([(-wd, y_s, 0), (-wd, y_n, 0), (-wd, y_n, 40), (-wd, y_s, 40)], "#64748b", layer=1)
        sc.add_poly([(-wd, y_n, 0), (0, y_n, 0), (0, y_n, 40), (-wd, y_n, 40)], "#475569", layer=1)
        sc.add_poly([(-wd, y_s, 40), (-wd, y_n, 40), (-wd, y_n, Z_EAVES), (-wd, y_s, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.7, layer=1)
        sc.add_siding_west(-wd, y_s, y_n, 40, Z_EAVES, layer=1)
        sc.add_poly([(-wd, y_n, 40), (0, y_n, 40), (0, y_n, Z_EAVES), (-wd, y_n, Z_EAVES)], "#f8fafc", stroke="#1e293b", sw=1.7, layer=1)
        add_siding_north(sc, y_n, -wd, 0, 40, Z_EAVES, layer=1)

        sc.add_kors_window_west(-wd, 397, 497, 100, 255, layer=2)
        add_west_veranda_door(sc, -wd, 517, 649, 40, 255, layer=2)
        sc.add_kors_window_west(-wd, 669, 769, 100, 255, layer=2)
        sc.add_poly([(-wd - 80, 502, 16), (-wd, 502, 16), (-wd, 664, 16), (-wd - 80, 664, 16)], "#64748b", stroke="#334155", sw=1.2, layer=1)
        for (wy_a, wy_b) in [(397, 497), (517, 649), (669, 769)]:
            sc.add_kors_window_west(-wd, wy_a, wy_b, 380, 530, layer=2)
        xc_n = -wd / 2.0
        add_kors_north(sc, y_n, xc_n - 65, xc_n + 65, 103, 248, single=False, layer=2)
        add_kors_north(sc, y_n, xc_n - 65, xc_n + 65, 383, 528, single=False, layer=2)

        # North flank (Y = 803..1166)
        sc.add_poly([(0, y_n, 0), (0, tl, 0), (0, tl, 40), (0, y_n, 40)], "#64748b", layer=2)
        sc.add_poly([(0, y_n, 40), (0, tl, 40), (0, tl, Z_EAVES), (0, y_n, Z_EAVES)], "#ffffff", stroke="#334155", sw=1.7, layer=2)
        sc.add_siding_west(0, y_n, tl, 40, Z_EAVES, layer=2)
        sc.add_kors_window_west(0, 920, 1050, 103, 248, layer=3)
        sc.add_kors_window_west(0, 920, 1050, 383, 528, layer=3)

    # Main north gable
    sc.add_poly([(0, tl, 0), (866, tl, 0), (866, tl, 40), (0, tl, 40)], "#64748b", layer=2)
    sc.add_poly([(0, tl, 40), (866, tl, 40), (866, tl, Z_EAVES), (433, tl, Z_RIDGE_MAIN), (0, tl, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.8, layer=2)
    add_siding_north(sc, tl, 0, 866, 40, Z_EAVES, layer=2)
    add_kors_north(sc, tl, 128, 190, 103, 248, single=True, layer=3)
    add_kors_north(sc, tl, 128, 252, 383, 528, single=False, layer=3)
    add_kors_north(sc, tl, 375, 491, 655, 770, single=False, layer=3)

    ov_x = -35.0
    z_ov = Z_EAVES + ov_x * T_MAIN
    if not closeup:
        sc.add_poly([(ov_x, -35, z_ov), (ov_x, tl + 35, z_ov), (433, tl + 35, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN)],
                    "#334155", stroke="#0f172a", sw=1.8, layer=4, ambient=0.58)
        xa, xb = 225.0, 345.0
        za, zb = Z_EAVES + xa * T_MAIN + 3.0, Z_EAVES + xb * T_MAIN + 3.0
        for (sy1, sy2) in [(126, 236), (930, 1040)]:
            sc.add_poly([(xa, sy1, za), (xa, sy2, za), (xb, sy2, zb), (xb, sy1, zb)], "#7dd3fc", stroke="#0f172a", sw=1.8, layer=5, auto_shade=False)
    sc.add_poly([(ov_x, tl + 35, z_ov), (433, tl + 35, Z_RIDGE_MAIN), (433, tl + 35, Z_RIDGE_MAIN + 16), (ov_x, tl + 35, z_ov + 16)], "#ffffff", stroke="#1e293b", sw=1.2, layer=5)
    sc.add_poly([(433, tl + 35, Z_RIDGE_MAIN), (901, tl + 35, z_ov), (901, tl + 35, z_ov + 16), (433, tl + 35, Z_RIDGE_MAIN + 16)], "#e2e8f0", stroke="#1e293b", sw=1.2, layer=5)

    if not closeup:
        ov_w = 28.0
        z_w_ov = Z_EAVES - ov_w * T_WING
        sc.add_poly([(-wd - 28, y_mid, Z_RIDGE_WING), (X_STOP, y_mid, Z_RIDGE_WING), (0, y_n + ov_w, z_w_ov), (-wd - 28, y_n + ov_w, z_w_ov)],
                    "#1e293b", stroke="#0f172a", sw=1.8, layer=5, ambient=0.55)
        cx1, cx2, cy1, cy2 = 135.0, 230.0, 391.0, 446.0
        cz_base = Z_EAVES + cx1 * T_MAIN - 8.0
        cz_t = 968.0
        sc.add_poly([(cx1, cy1, cz_base), (cx1, cy2, cz_base), (cx1, cy2, cz_t), (cx1, cy1, cz_t)], "#64748b", stroke="#1e293b", sw=1.4, layer=6)
        sc.add_poly([(cx1, cy2, cz_base), (cx2, cy2, cz_base), (cx2, cy2, cz_t), (cx1, cy2, cz_t)], "#475569", stroke="#1e293b", sw=1.4, layer=6)
        sc.add_poly([(cx1 - 5, cy1 - 5, cz_t), (cx2 + 5, cy1 - 5, cz_t), (cx2 + 5, cy2 + 5, cz_t), (cx1 - 5, cy2 + 5, cz_t)], "#334155", stroke="#0f172a", sw=1.3, layer=6)

        sc.add_poly([(-wd, y_s, Z_EAVES), (-wd, y_n, Z_EAVES), (-wd, y_mid, Z_RIDGE_WING)], "#ffffff", stroke="#1e293b", sw=1.7, layer=6)
        sc.add_poly([(-wd - 28, y_mid, Z_RIDGE_WING), (-wd - 28, y_n + ov_w, z_w_ov), (-wd - 28, y_n + ov_w, z_w_ov + 14), (-wd - 28, y_mid, Z_RIDGE_WING + 14)], "#ffffff", stroke="#1e293b", sw=1.2, layer=7)
        sc.add_poly([(-wd - 28, y_mid, Z_RIDGE_WING), (-wd - 28, y_s - ov_w, z_w_ov), (-wd - 28, y_s - ov_w, z_w_ov + 14), (-wd - 28, y_mid, Z_RIDGE_WING + 14)], "#e2e8f0", stroke="#1e293b", sw=1.2, layer=7)

    # Stately 2,30 x 2,50 m covered entry portal + 4,15 m enclosed Vaskerom
    nx_w, nx_enc, nx_e = 221.0, 451.0, 866.0
    nx_mid = (nx_w + nx_e) / 2.0
    ny_n = tl + nd
    nz_eaves = 290.0
    nz_ridge = nz_eaves + 322.5 * T_MAIN

    sc.add_poly([(nx_w, tl, 0), (nx_e, tl, 0), (nx_e, ny_n, 0), (nx_w, ny_n, 0)], "#64748b", layer=7)
    sc.add_poly([(nx_w, ny_n, 0), (nx_e, ny_n, 0), (nx_e, ny_n, 40), (nx_w, ny_n, 40)], "#475569", stroke="#334155", sw=1.2, layer=7)
    sc.add_poly([(nx_w, tl, 0), (nx_w, ny_n, 0), (nx_w, ny_n, 40), (nx_w, tl, 40)], "#475569", stroke="#334155", sw=1.2, layer=7)
    sc.add_poly([(nx_w, tl, 40), (nx_enc, tl, 40), (nx_enc, ny_n, 40), (nx_w, ny_n, 40)], "#94a3b8", stroke="#475569", sw=1.2, layer=7)
    sc.add_poly([(nx_w + 10, ny_n, 26), (nx_enc - 10, ny_n, 26), (nx_enc - 10, ny_n + 36, 26), (nx_w + 10, ny_n + 36, 26)], "#94a3b8", stroke="#475569", sw=1.1, layer=7)
    sc.add_poly([(nx_w + 10, ny_n + 36, 13), (nx_enc - 10, ny_n + 36, 13), (nx_enc - 10, ny_n + 36, 26), (nx_w + 10, ny_n + 36, 26)], "#64748b", stroke="#334155", sw=1.0, layer=7)
    sc.add_poly([(nx_w + 22, ny_n + 36, 13), (nx_enc - 22, ny_n + 36, 13), (nx_enc - 22, ny_n + 70, 13), (nx_w + 22, ny_n + 70, 13)], "#cbd5e1", stroke="#475569", sw=1.1, layer=7)
    sc.add_poly([(nx_w + 22, ny_n + 70, 0), (nx_enc - 22, ny_n + 70, 0), (nx_enc - 22, ny_n + 70, 13), (nx_w + 22, ny_n + 70, 13)], "#94a3b8", stroke="#475569", sw=1.0, layer=7)
    sc.add_poly([(nx_w - 38, tl + 28, 20), (nx_w, tl + 28, 20), (nx_w, ny_n - 28, 20), (nx_w - 38, ny_n - 28, 20)], "#94a3b8", stroke="#475569", sw=1.0, layer=7)

    sc.add_poly([(nx_w, tl, nz_eaves - 10), (nx_enc, tl, nz_eaves - 10), (nx_enc, ny_n, nz_eaves - 10), (nx_w, ny_n, nz_eaves - 10)],
                "#e2e8f0", stroke="#94a3b8", sw=1.0, layer=8, auto_shade=False)
    add_stately_north_door(sc, tl, x_center=336.0, z1=40.0, z2=250.0, layer=8)

    sc.add_poly([(nx_enc, tl, 40), (nx_enc, ny_n, 40), (nx_enc, ny_n, nz_eaves), (nx_enc, tl, nz_eaves)], "#f8fafc", stroke="#1e293b", sw=1.7, layer=8)
    sc.add_siding_west(nx_enc, tl, ny_n, 40, nz_eaves, layer=8)
    sc.add_poly([(nx_enc, ny_n, 40), (nx_e, ny_n, 40), (nx_e, ny_n, nz_eaves), (nx_enc, ny_n, nz_eaves)], "#ffffff", stroke="#1e293b", sw=1.8, layer=8)
    add_siding_north(sc, ny_n, nx_enc, nx_e, 40, nz_eaves, layer=8)
    add_kors_north(sc, ny_n, 519, 651, 102, 242, single=False, layer=9)
    add_kors_north(sc, ny_n, 736, 808, 108, 240, single=True, layer=9)

    add_white_column(sc, nx_w, nx_w + 18, ny_n - 18, ny_n, 40, nz_eaves, layer=9)
    add_white_column(sc, nx_enc - 18, nx_enc, ny_n - 18, ny_n, 40, nz_eaves, layer=9)
    sc.add_poly([(nx_w, ny_n, nz_eaves - 12), (nx_enc, ny_n, nz_eaves - 12), (nx_enc, ny_n, nz_eaves + 2), (nx_w, ny_n, nz_eaves + 2)], "#ffffff", stroke="#1e293b", sw=1.3, layer=9)
    sc.add_poly([(nx_w, tl, nz_eaves - 12), (nx_w, ny_n, nz_eaves - 12), (nx_w, ny_n, nz_eaves + 2), (nx_w, tl, nz_eaves + 2)], "#f1f5f9", stroke="#1e293b", sw=1.3, layer=9)

    sc.add_poly([(nx_w, ny_n, nz_eaves), (nx_e, ny_n, nz_eaves), (nx_mid, ny_n, nz_ridge)], "#ffffff", stroke="#1e293b", sw=1.8, layer=9)
    ov_n = 26.0
    z_n_ov = nz_eaves - ov_n * T_MAIN
    sc.add_poly([(nx_w - ov_n, tl, z_n_ov), (nx_w - ov_n, ny_n + 26, z_n_ov), (nx_mid, ny_n + 26, nz_ridge), (nx_mid, tl, nz_ridge)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=10, ambient=0.52)
    sc.add_poly([(nx_w - ov_n, ny_n + 26, z_n_ov), (nx_mid, ny_n + 26, nz_ridge), (nx_mid, ny_n + 26, nz_ridge + 14), (nx_w - ov_n, ny_n + 26, z_n_ov + 14)], "#ffffff", stroke="#1e293b", sw=1.1, layer=10)
    sc.add_poly([(nx_mid, ny_n + 26, nz_ridge), (nx_e + ov_n, ny_n + 26, z_n_ov), (nx_e + ov_n, ny_n + 26, z_n_ov + 14), (nx_mid, ny_n + 26, nz_ridge + 14)], "#e2e8f0", stroke="#1e293b", sw=1.1, layer=10)

    if not closeup:
        sc.add_text_at((433, tl, Z_RIDGE_MAIN + 45), "2,50 m nord-tilbygg (32,7°) • 2,30 m portal", dx=-40, dy=-18, size=13, weight="800", fill="#059669", anchor="start")
        sc.add_text_at((-wd, y_mid, Z_RIDGE_WING + 55), "4,40×2,80 m (32,7° • -1,37 m)", dx=45, dy=-22, size=13, weight="800", fill="#0f172a", anchor="middle")
        sc.add_text_at((-wd - 45, y_mid, 10), "Verandadør kun mot vest", dx=-15, dy=36, size=13, weight="800", fill="#0369a1")
    else:
        sc.add_text_at((336, ny_n + 95, 10), "2,30 × 2,50 m herskapelig overbygd inngangsportal", dx=0, dy=40, size=15, weight="800", fill="#059669", anchor="middle")
        sc.add_text_at((336, ny_n + 95, 10), "156 × 210 cm ytterdør m/ symmetriske sideglass, søyler & utelykter", dx=0, dy=60, size=13, weight="600", fill="#334155", anchor="middle")
    return sc.render()


def build_alt2_p3_nw_sheet():
    W, H = 2400, 1180
    pw, ph, py = 1140, 910, 195
    p1x, p2x = 40, 1220
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        "<defs>",
        '  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">',
        '    <stop offset="0%" stop-color="#bae6fd"/><stop offset="68%" stop-color="#f0f9ff"/><stop offset="100%" stop-color="#fef3c7"/>',
        "  </linearGradient>",
        f'  <clipPath id="clipL"><rect x="{p1x}" y="{py}" width="{pw}" height="{ph}" rx="10"/></clipPath>',
        f'  <clipPath id="clipR"><rect x="{p2x}" y="{py}" width="{pw}" height="{ph}" rx="10"/></clipPath>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#059669"/>',
        f'<text x="48" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Eksakt 3D NORD-VEST: ALTERNATIV 2 PANEL 3 (3,63 | 4,40 | 3,63 m = 11,66 m)")}</text>',
        f'<text x="48" y="92" font-size="19" font-weight="500" fill="#cbd5e1">{esc("0 m sydutvidelse • Parallelt 32,7° saltak (+40 cm 3D klar av pipe!) • 2,30×2,50 m herskapelig portal + 7,8 m² Vaskerom")}</text>',

        f'<rect x="{p1x}" y="138" width="{pw}" height="46" fill="#d1fae5" stroke="#059669" stroke-width="1.5" rx="8"/>',
        f'<text x="{p1x + pw / 2}" y="168" font-size="20" font-weight="800" fill="#047857" text-anchor="middle">{esc("HELHET NORD-VEST — 11,66 m sentrert + 4,40×2,80 m (32,7°) + 2,50 m nord-tilbygg")}</text>',
        f'<rect x="{p1x}" y="{py}" width="{pw}" height="{ph}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',

        f'<rect x="{p2x}" y="138" width="{pw}" height="46" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5" rx="8"/>',
        f'<text x="{p2x + pw / 2}" y="168" font-size="20" font-weight="800" fill="#c2410c" text-anchor="middle">{esc("NÆRBILDE INNGANGSPARTI (NORD-NORDVEST) — 2,30 × 2,50 m herskapelig portal")}</text>',
        f'<rect x="{p2x}" y="{py}" width="{pw}" height="{ph}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',
    ]

    cam_l = Camera3D(pos=(-2020.0, 3120.0, 740.0), target=(140.0, 720.0, 380.0), fov_deg=35.0,
                     cx=p1x + pw / 2.0 + 18, cy=py + ph * 0.54, width=pw * 0.96)
    cam_r = Camera3D(pos=(315.0, 2660.0, 200.0), target=(445.0, 1240.0, 232.0), fov_deg=35.0,
                     cx=p2x + pw / 2.0, cy=py + ph * 0.56, width=pw * 0.96)

    svg.append('<g clip-path="url(#clipL)">'); svg.extend(build_alt2_p3_nw_scene(cam_l, closeup=False)); svg.append("</g>")
    svg.append('<g clip-path="url(#clipR)">'); svg.extend(build_alt2_p3_nw_scene(cam_r, closeup=True)); svg.append("</g>")

    svg.append(
        f'<text x="{W / 2}" y="1146" font-size="16" font-weight="600" fill="#475569" text-anchor="middle">'
        f'{esc("Matematisk eksakt 1:1 3D-projeksjon • 100 % sentrert 11,66 m (0 m sydutvidelse) • Parallelt 32,7° saltak • Pipa fritt på hovedtaket (+40 cm 3D klar!)")}'
        f'</text>'
    )
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "perspektiv_3d_alt2_nordvest_eksakt.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def main():
    build_alt2_p3_3d_sheet()
    build_alt2_p3_nw_sheet()


if __name__ == "__main__":
    main()
