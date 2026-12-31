#!/usr/bin/env python3
"""
Generate exact mathematical 3D architectural perspectives (ArchiCAD/BIMx style — NOT photorealistic yet)
from ALL 4 CORNERS (Sørvest, Nordvest, Nordøst, Sørøst) for Myrteveien 6 — KONSOLIDERING
(1. etg Utkast 17 / 2. etg Utkast 14).

Coordinate system (cm, right-handed):
  X: West -> East  (0 = main west wall, 866 = main east wall, -300..0 = west wing!)
  Y: South -> North (0 = main south wall, 1166 = main north wall, Y_3d = 1166 - Y_plan!)
  Z: Up from ground (0 = lawn, 22 = slate terraces, 40 = plinth, 320 = 2F floor/veranda,
                     610 = eaves, 740.6 = west cross-gable ridge, 888 = main ridge, 905 = chimney top!)

Outputs:
  - assets/images/drawings/perspektiv_3d_konsolidering_sv.svg
  - assets/images/drawings/perspektiv_3d_konsolidering_nv.svg
  - assets/images/drawings/perspektiv_3d_konsolidering_no.svg
  - assets/images/drawings/perspektiv_3d_konsolidering_so.svg
  - assets/images/drawings/perspektiv_3d_konsolidering_alle4.svg (combined 2×2 presentation sheet!)
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# Exact Konsolidering dimensions (cm)
L_MAIN = 1166.0
W_MAIN = 866.0
RIDGE_X = 433.0
WY1_3D = 344.0       # Y_plan = 822 -> Y_3d = 344 (west wing south wall)
WY2_3D = 821.0       # Y_plan = 345 -> Y_3d = 821 (west wing north wall, +70 cm nordover!)
WMID_3D = 582.5      # Center of 4,77 m west wing (kun 0,5 cm fra husets midtakse 583!)
WEST_D = 300.0       # 3,00 m west wing & 12,2 m² covered west veranda
OV = 60.0            # 0,60 m roof overhang
Z_FLOOR2 = 320.0
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN            # 888,0 cm
Z_RIDGE_WING = Z_EAVES + 238.5 * T_MAIN            # 763,1 cm (4,77 m bred tverrgavl, 32,7°)
X_VALLEY_TOP = 238.5                               # Exact 45° valley meeting main slope (+33 cm clear chimney!)
Z_OV = Z_EAVES - OV * T_MAIN                       # 571,5 cm

# ALT 4 6,00 × 3,30 m utv. (~3,00 m innv.) north addition: 3,40 m east Groventré/kjeller + 2,60 m west portal/bislag!
PX1_REPO = 266.0                                   # 6,00 m bredde utvendig (X=266..866)
PX1, PX2 = 266.0, 526.0                            # Full 6,00 m symmetric gable west edge (266) | Divider wall (526)
NM_X = (PX1 + W_MAIN) / 2.0                        # 566,0 (exact center of 6,00 m symmetric gable!)
PY_N = L_MAIN + 330.0                              # 1496,0 (3,30 m utv. = ~3,00 m innv. nordover + kledning!)
BISLAG_Y = L_MAIN + 150.0                          # 1316,0 (1,50 m lukket glass-bislag bak + 1,80 m åpen portal foran!)
T_NORTH = math.tan(math.radians(32.7))             # 32,7° parallel gable roof (100 % matches main roof & west cross-gable!)
NZ_EAVES = 320.0                                   # Flushes 100 % with 2. etg floor deck Z=320 cm!
NZ_RIDGE = NZ_EAVES + ((W_MAIN - PX1) / 2.0) * T_NORTH  # 511,0 cm (0,99 m below main eaves!)
N_OV = 30.0                                        # 30 cm north gable overhang
N_OV_S = 20.0                                      # 20 cm symmetric east/west eaves overhang (76 cm clear of 1F Trapp window!)
NZ_OV = NZ_EAVES - N_OV_S * T_NORTH                # 279,8 cm (symmetric east & west eaves overhang!)

# Exact 4 100 % MIRROR-SYMMETRIC east windows — STANDARD M12×13 (120 × 130 cm): 140 | 120 | 190 | 120 | 26 | 120 | 190 | 120 | 140 = 1166 cm!
EAST_WINS_3D = [
    (140.0, 260.0),   # Kjøkken / Soverom 3 (140 cm fra sør!)
    (450.0, 570.0),   # Sov #2 / Sov 2 (speilet om midt!)
    (596.0, 716.0),   # Sov #1 / Bad 2.etg (speilet om midt!)
    (906.0, 1026.0),  # Bad 1.etg / Hovedsov (140 cm fra nord!)
]


def add_east_door(sc: Scene3D, x_wall, y1, y2, z1, z2, layer=5):
    """Clean 100/210 white paneled Kjeller/Bod external door with 6-pane upper glass on east wall (mal: render_4hjorner_nordost.jpg)."""
    xo = x_wall + 1.5
    sc.add_poly([(xo, y1 - 6, z1 - 2), (xo, y2 + 6, z1 - 2), (xo, y2 + 6, z2 + 7), (xo, y1 - 6, z2 + 7)],
                "#ffffff", stroke="#334155", sw=1.1, layer=layer)
    sc.add_poly([(xo + 0.6, y1, z1), (xo + 0.6, y2, z1), (xo + 0.6, y2, z2), (xo + 0.6, y1, z2)],
                "#f8fafc", stroke="#1e293b", sw=1.3, layer=layer, depth_bias=-3.0)
    # 6-pane upper glass window
    gy1, gy2 = y1 + 16, y2 - 16
    gz1, gz2 = z2 - 96, z2 - 16
    sc.add_poly([(xo + 1.0, gy1, gz1), (xo + 1.0, gy2, gz1), (xo + 1.0, gy2, gz2), (xo + 1.0, gy1, gz2)],
                "#64748b", stroke="#1e293b", sw=1.0, layer=layer, depth_bias=-5.0)
    ym = (gy1 + gy2) / 2.0
    sc.add_line((xo + 1.2, ym, gz1), (xo + 1.2, ym, gz2), stroke="#ffffff", sw=1.7, layer=layer, depth_bias=-6.0)
    sc.add_line((xo + 1.2, gy1, gz1 + (gz2 - gz1) * 0.67), (xo + 1.2, gy2, gz1 + (gz2 - gz1) * 0.67), stroke="#ffffff", sw=1.5, layer=layer, depth_bias=-6.0)
    # Handle
    sc.add_line((xo + 1.4, y2 - 10, z1 + 98), (xo + 1.4, y2 - 10, z1 + 110), stroke="#334155", sw=2.0, layer=layer, depth_bias=-7.0)


def add_kors_east(sc: Scene3D, x_wall, y1, y2, z1, z2, single=False, layer=4):
    xo = x_wall + 1.5
    sc.add_poly([(xo, y1 - 6, z1 - 6), (xo, y2 + 6, z1 - 6), (xo, y2 + 6, z2 + 6), (xo, y1 - 6, z2 + 6)],
                "#ffffff", stroke="#475569", sw=1.0, layer=layer, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(xo + 0.5, y1, z1), (xo + 0.5, y2, z1), (xo + 0.5, y2, z2), (xo + 0.5, y1, z2)],
                "#475569", stroke="#1e293b", sw=1.3, layer=layer, auto_shade=False, depth_bias=-6.0)
    zm = z1 + (z2 - z1) * 0.66
    sc.add_poly([(xo + 0.8, y1 + 2, zm), (xo + 0.8, y2 - 2, zm), (xo + 0.8, y2 - 2, z2 - 2), (xo + 0.8, y1 + 2, z2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.45, depth_bias=-7.0)
    sc.add_line((xo + 1.2, y1, zm), (xo + 1.2, y2, zm), stroke="#ffffff", sw=2.4, layer=layer, depth_bias=-9.0)
    if not single:
        ym = (y1 + y2) / 2.0
        sc.add_line((xo + 1.2, ym, z1), (xo + 1.2, ym, z2), stroke="#ffffff", sw=2.4, layer=layer, depth_bias=-9.0)


def add_kors_north(sc: Scene3D, y_wall, x1, x2, z1, z2, single=False, is_door=False, layer=4):
    yo = y_wall + 1.5
    sc.add_poly([(x1 - 6, yo, z1 - 6), (x2 + 6, yo, z1 - 6), (x2 + 6, yo, z2 + 6), (x1 - 6, yo, z2 + 6)],
                "#ffffff", stroke="#475569", sw=1.0, layer=layer, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(x1, yo + 0.5, z1), (x2, yo + 0.5, z1), (x2, yo + 0.5, z2), (x1, yo + 0.5, z2)],
                "#475569", stroke="#1e293b", sw=1.3, layer=layer, auto_shade=False, depth_bias=-6.0)
    if is_door:
        sc.add_poly([(x1 + 2, yo + 0.9, z1 + 2), (x2 - 2, yo + 0.9, z1 + 2), (x2 - 2, yo + 0.9, z1 + 52), (x1 + 2, yo + 0.9, z1 + 52)],
                    "#f8fafc", stroke="#64748b", sw=0.8, layer=layer, auto_shade=False, depth_bias=-8.0)
        zm = z2 - 50
    else:
        zm = z1 + (z2 - z1) * 0.66
    sc.add_poly([(x1 + 2, yo + 0.8, zm), (x2 - 2, yo + 0.8, zm), (x2 - 2, yo + 0.8, z2 - 2), (x1 + 2, yo + 0.8, z2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.45, depth_bias=-7.0)
    sc.add_line((x1, yo + 1.2, zm), (x2, yo + 1.2, zm), stroke="#ffffff", sw=2.4, layer=layer, depth_bias=-9.0)
    if not single:
        xm = (x1 + x2) / 2.0
        sc.add_line((xm, yo + 1.2, z1), (xm, yo + 1.2, z2), stroke="#ffffff", sw=2.4, layer=layer, depth_bias=-9.0)


def add_entry_door_north(sc: Scene3D, y_wall, x_s1=328.0, x_d1=370.0, x_d2=466.0, z1=42.0, z2=268.0, layer=3):
    """Unified Norwegian 1,5-ytterdør (M14×23 = 138×228 cm: 42 cm openable side leaf WEST + 96 cm main leaf EAST in ONE frame!).
    Both leaves share identical upper glass height (1:2 transom line!) and identical lower solid panel height."""
    yo = y_wall + 1.5
    # Single unified white outer casing & drip cap
    sc.add_poly([(x_s1 - 7, yo, z1 - 2), (x_d2 + 7, yo, z1 - 2), (x_d2 + 7, yo, z2 + 8), (x_s1 - 7, yo, z2 + 8)],
                "#ffffff", stroke="#334155", sw=1.1, layer=layer, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(x_s1 - 11, yo + 0.4, z2 + 8), (x_d2 + 11, yo + 0.4, z2 + 8), (x_d2 + 11, yo + 0.4, z2 + 14), (x_s1 - 11, yo + 0.4, z2 + 14)],
                "#f1f5f9", stroke="#1e293b", sw=1.1, layer=layer, auto_shade=False, depth_bias=-5.0)

    # Shared glass band & lower panel elevations across BOTH leaves of the 1,5-door!
    gz1, gz2 = z1 + 112.0, z2 - 16.0          # Matching 98 cm upper glass on BOTH leaves
    zm = gz2 - 34.0                           # Matching 1:2 horizontal transom line across BOTH leaves
    pz1, pz2 = z1 + 16.0, z1 + 96.0           # Matching lower recessed white panel on BOTH leaves

    # 1) 42 cm side leaf on WEST (x_s1 .. x_d1 - 2) — single 1:2 horizontal transom (2 panes!)
    sx2 = x_d1 - 2.0
    sc.add_poly([(x_s1, yo + 0.6, z1), (sx2, yo + 0.6, z1), (sx2, yo + 0.6, z2), (x_s1, yo + 0.6, z2)],
                "#f8fafc", stroke="#1e293b", sw=1.3, layer=layer, auto_shade=False, depth_bias=-6.0)
    sc.add_poly([(x_s1 + 9, yo + 1.0, gz1), (sx2 - 9, yo + 1.0, gz1), (sx2 - 9, yo + 1.0, gz2), (x_s1 + 9, yo + 1.0, gz2)],
                "#64748b", stroke="#334155", sw=0.9, layer=layer, auto_shade=False, depth_bias=-7.0)
    sc.add_poly([(x_s1 + 10, yo + 1.2, zm), (sx2 - 10, yo + 1.2, zm), (sx2 - 10, yo + 1.2, gz2 - 2), (x_s1 + 10, yo + 1.2, gz2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.55, depth_bias=-7.5)
    sc.add_line((x_s1 + 9, yo + 1.5, zm), (sx2 - 9, yo + 1.5, zm), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-8.5)
    sc.add_poly([(x_s1 + 9, yo + 1.0, pz1), (sx2 - 9, yo + 1.0, pz1), (sx2 - 9, yo + 1.0, pz2), (x_s1 + 9, yo + 1.0, pz2)],
                "#f1f5f9", stroke="#94a3b8", sw=0.9, layer=layer, auto_shade=False, depth_bias=-7.0)

    # 2) 96 cm main leaf on EAST (x_d1 .. x_d2, hinged east -> handle on west!) — clean korspost (+)
    sc.add_poly([(x_d1, yo + 0.6, z1), (x_d2, yo + 0.6, z1), (x_d2, yo + 0.6, z2), (x_d1, yo + 0.6, z2)],
                "#f8fafc", stroke="#1e293b", sw=1.4, layer=layer, auto_shade=False, depth_bias=-6.0)
    gx1, gx2 = x_d1 + 14.0, x_d2 - 14.0
    sc.add_poly([(gx1, yo + 1.0, gz1), (gx2, yo + 1.0, gz1), (gx2, yo + 1.0, gz2), (gx1, yo + 1.0, gz2)],
                "#64748b", stroke="#334155", sw=1.0, layer=layer, auto_shade=False, depth_bias=-7.0)
    sc.add_poly([(gx1 + 2, yo + 1.2, zm), (gx2 - 2, yo + 1.2, zm), (gx2 - 2, yo + 1.2, gz2 - 2), (gx1 + 2, yo + 1.2, gz2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.55, depth_bias=-7.5)
    sc.add_line((gx1, yo + 1.5, zm), (gx2, yo + 1.5, zm), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-8.5)
    sc.add_line(((gx1 + gx2) / 2.0, yo + 1.5, gz1), ((gx1 + gx2) / 2.0, yo + 1.5, gz2), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-8.5)
    sc.add_poly([(x_d1 + 14, yo + 1.0, pz1), (x_d2 - 14, yo + 1.0, pz1), (x_d2 - 14, yo + 1.0, pz2), (x_d1 + 14, yo + 1.0, pz2)],
                "#f1f5f9", stroke="#94a3b8", sw=1.0, layer=layer, auto_shade=False, depth_bias=-7.0)
    sc.add_line((x_d1 + 6, yo + 1.8, z1 + 102), (x_d1 + 14, yo + 1.8, z1 + 102), stroke="#1e293b", sw=2.4, layer=layer, depth_bias=-9.0)


def add_kors_west_door(sc: Scene3D, x_wall, y1, y2, z1, z2, layer=4):
    xo = x_wall - 1.5
    sc.add_poly([(xo, y1 - 6, z1 - 6), (xo, y2 + 6, z1 - 6), (xo, y2 + 6, z2 + 6), (xo, y1 - 6, z2 + 6)],
                "#ffffff", stroke="#475569", sw=1.0, layer=layer, auto_shade=False, depth_bias=-4.0)
    sc.add_poly([(xo - 0.5, y1, z1), (xo - 0.5, y2, z1), (xo - 0.5, y2, z2), (xo - 0.5, y1, z2)],
                "#475569", stroke="#1e293b", sw=1.3, layer=layer, auto_shade=False, depth_bias=-6.0)
    sc.add_poly([(xo - 0.9, y1 + 2, z1 + 2), (xo - 0.9, y2 - 2, z1 + 2), (xo - 0.9, y2 - 2, z1 + 52), (xo - 0.9, y1 + 2, z1 + 52)],
                "#f8fafc", stroke="#64748b", sw=0.8, layer=layer, auto_shade=False, depth_bias=-8.0)
    zm = z2 - 50
    sc.add_poly([(xo - 0.8, y1 + 2, zm), (xo - 0.8, y2 - 2, zm), (xo - 0.8, y2 - 2, z2 - 2), (xo - 0.8, y1 + 2, z2 - 2)],
                "#bae6fd", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.45, depth_bias=-7.0)
    sc.add_line((xo - 1.2, y1, zm), (xo - 1.2, y2, zm), stroke="#ffffff", sw=2.4, layer=layer, depth_bias=-9.0)
    ym = (y1 + y2) / 2.0
    sc.add_line((xo - 1.2, ym, z1), (xo - 1.2, ym, z2), stroke="#ffffff", sw=2.4, layer=layer, depth_bias=-9.0)


def add_picket_segment(sc: Scene3D, p1, p2, z_floor=320.0, h=102.0, step=18.0, layer=5):
    x1, y1 = p1
    x2, y2 = p2
    zr = z_floor + h
    # Top & bottom horizontal rails
    for zb, swb in [(zr, 3.0), (z_floor + 10.0, 2.2)]:
        sc.add_line((x1, y1, zb), (x2, y2, zb), stroke="#334155", sw=swb + 1.4, layer=layer)
        sc.add_line((x1, y1, zb), (x2, y2, zb), stroke="#ffffff", sw=swb, layer=layer, depth_bias=-6.0)
    dist = math.hypot(x2 - x1, y2 - y1)
    n = max(2, int(dist / step))
    for i in range(1, n):
        t = i / n
        px = x1 + (x2 - x1) * t
        py = y1 + (y2 - y1) * t
        sc.add_line((px, py, z_floor + 10.0), (px, py, zr), stroke="#475569", sw=2.2, layer=layer)
        sc.add_line((px, py, z_floor + 10.0), (px, py, zr), stroke="#ffffff", sw=1.4, layer=layer, depth_bias=-5.0)


def add_column(sc: Scene3D, cx, cy, z1, z2, w=16.0, layer=5):
    hw = w / 2.0
    xa, xb = cx - hw, cx + hw
    ya, yb = cy - hw, cy + hw
    sc.add_poly([(xa, ya, z1), (xb, ya, z1), (xb, ya, z2), (xa, ya, z2)], "#ffffff", stroke="#334155", sw=1.1, layer=layer)
    sc.add_poly([(xa, yb, z1), (xb, yb, z1), (xb, yb, z2), (xa, yb, z2)], "#f1f5f9", stroke="#334155", sw=1.1, layer=layer)
    sc.add_poly([(xa, ya, z1), (xa, yb, z1), (xa, yb, z2), (xa, ya, z2)], "#f8fafc", stroke="#334155", sw=1.1, layer=layer)
    sc.add_poly([(xb, ya, z1), (xb, yb, z1), (xb, yb, z2), (xb, ya, z2)], "#e2e8f0", stroke="#334155", sw=1.1, layer=layer)


def add_ground_and_terraces(sc: Scene3D):
    """Generous lawn + wrap-around south/SW slate terrace + NW slate patio + paved path + gravel north."""
    sc.add_poly([(-1300, -1100, 0), (1950, -1100, 0), (1950, 2400, 0), (-1300, 2400, 0)],
                "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    # Gravel driveway / entry court north (starts flush with north edge of entrance porch PY_N=1356)
    sc.add_poly([(-750, PY_N, 1), (1350, PY_N, 1), (1350, 2350, 1), (-750, 2350, 1)],
                "#e7e5e4", stroke="none", sw=0, layer=0, auto_shade=False)
    # Paved accessible path west of porch (Belagt trinnfri sti vestover langs innkjøring -> meets extended repo PX1_REPO=194!)
    sc.add_poly([(-340, 1216, 4), (PX1_REPO, 1216, 4), (PX1_REPO, PY_N, 4), (-340, PY_N, 4)],
                "#cbd5e1", stroke="#64748b", sw=1.0, layer=0, auto_shade=False)

    # Continuous Wrap-Around Slate Terrace: NW (X=-450..0, Y=751..1166) + 1,50 m West Patio (X=-450..-300, Y=344..751) + SV & South (X=-450..866, Y=-400..344)!
    WEST_SLATE = 150.0
    xs_w = -WEST_D - WEST_SLATE   # -450
    # 1) NW + West patio strip (X=-450..0 north of WY2_3D, and X=-450..-300 along west wing)
    sc.add_poly([(xs_w, WY2_3D, 22), (0, WY2_3D, 22), (0, L_MAIN, 22), (xs_w, L_MAIN, 22)],
                "#64748b", stroke="#334155", sw=1.3, layer=1, auto_shade=True, ambient=0.72)
    sc.add_poly([(xs_w, WY1_3D, 22), (-WEST_D, WY1_3D, 22), (-WEST_D, WY2_3D, 22), (xs_w, WY2_3D, 22)],
                "#64748b", stroke="#334155", sw=1.3, layer=1, auto_shade=True, ambient=0.72)
    for gy in range(int(WY1_3D) + 65, int(L_MAIN), 68):
        x_end = 0 if gy >= WY2_3D else -WEST_D
        sc.add_line((xs_w, gy, 22.6), (x_end, gy, 22.6), stroke="#334155", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.5)
    for gx in range(-375, 0, 75):
        y_start = WY1_3D if gx < -WEST_D else WY2_3D
        sc.add_line((gx, y_start, 22.6), (gx, L_MAIN, 22.6), stroke="#334155", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.5)
    sc.add_poly([(xs_w, WY1_3D, 0), (xs_w, L_MAIN, 0), (xs_w, L_MAIN, 22), (xs_w, WY1_3D, 22)], "#475569", stroke="#1e293b", sw=1.0, layer=1)
    sc.add_poly([(xs_w, L_MAIN, 0), (0, L_MAIN, 0), (0, L_MAIN, 22), (xs_w, L_MAIN, 22)], "#475569", stroke="#1e293b", sw=1.0, layer=1)

    # 2) South + SW Solkrok Slate Terrace (Y=-400..0 full width -450..866 + SW -450..0, Y=0..344!)
    sc.add_poly([(xs_w, -400, 22), (W_MAIN, -400, 22), (W_MAIN, 0, 22),
                 (0, 0, 22), (0, WY1_3D, 22), (xs_w, WY1_3D, 22)],
                "#64748b", stroke="#334155", sw=1.4, layer=1, auto_shade=True, ambient=0.72)
    for gx in range(-375, 866, 80):
        y_end = WY1_3D if gx < 0 else 0.0
        sc.add_line((gx, -400, 22.6), (gx, y_end, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.55)
    for gy in range(-320, int(WY1_3D), 80):
        x_end = W_MAIN if gy <= 0 else 0.0
        sc.add_line((xs_w, gy, 22.6), (x_end, gy, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.55)
    # Subtle architectural outline on south slate terrace marking prepared +3,04 m south basement foundation (Y_3d=0..-304, X=8..858)!
    sc.add_line((8, -304, 23.2), (858, -304, 23.2), stroke="#dc2626", sw=2.0, layer=1.1, opacity=0.78)
    sc.add_line((8, 0, 23.2), (8, -304, 23.2), stroke="#dc2626", sw=1.8, layer=1.1, opacity=0.72)
    sc.add_line((858, 0, 23.2), (858, -304, 23.2), stroke="#dc2626", sw=1.8, layer=1.1, opacity=0.72)
    # Terrace vertical riser edges
    sc.add_poly([(xs_w, -400, 0), (W_MAIN, -400, 0), (W_MAIN, -400, 22), (xs_w, -400, 22)], "#475569", stroke="#1e293b", sw=1.0, layer=1)
    sc.add_poly([(xs_w, -400, 0), (xs_w, WY1_3D, 0), (xs_w, WY1_3D, 22), (xs_w, -400, 22)], "#475569", stroke="#1e293b", sw=1.0, layer=1)
    sc.add_poly([(W_MAIN, -400, 0), (W_MAIN, 0, 0), (W_MAIN, 0, 22), (W_MAIN, -400, 22)], "#475569", stroke="#1e293b", sw=1.0, layer=1)


def add_chimney(sc: Scene3D, view: str, layer=10):
    """Exact original 95 × 55 cm chimney w/ matte black powder-coated sheet-metal cladding (svart pipebeslag + svart pipehatt) seated FLUSH on 32,7° west roof slope (X=135..230, Y_3d=391..446, Z_top=905)!"""
    x1, x2, y1, y2, zt = 135.0, 230.0, 391.0, 446.0, 905.0
    xm, ym = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    # Exact 3D intersection heights with main west roof slope Z_roof(X) = 610 + X * tan(32.7°):
    z1 = Z_EAVES + x1 * T_MAIN   # 696,7 cm (west face bottom on roof!)
    z2 = Z_EAVES + x2 * T_MAIN   # 757,7 cm (east face bottom on roof!)
    zm = (z1 + z2) / 2.0
    # Only draw visible front-facing faces per camera angle (zero back-face bleed!)
    if view in ("sv", "so"):
        # South face — matte black sheet-metal cladding w/ subtle vertical standing seam
        sc.add_poly([(x1, y1, z1), (x2, y1, z2), (x2, y1, zt), (x1, y1, zt)], "#1e293b", stroke="#0f172a", sw=1.5, layer=layer)
        sc.add_line((xm, y1, zm), (xm, y1, zt), stroke="#475569", sw=1.0, layer=layer, depth_bias=-4.0)
        sc.add_line((x1, y1, z1), (x2, y1, z2), stroke="#020617", sw=3.0, layer=layer, depth_bias=-8.0)
    if view in ("nv", "no", "n"):
        # North face — matte black sheet-metal cladding w/ subtle vertical standing seam
        sc.add_poly([(x1, y2, z1), (x2, y2, z2), (x2, y2, zt), (x1, y2, zt)], "#1e293b", stroke="#0f172a", sw=1.5, layer=layer)
        sc.add_line((xm, y2, zm), (xm, y2, zt), stroke="#475569", sw=1.0, layer=layer, depth_bias=-4.0)
        sc.add_line((x1, y2, z1), (x2, y2, z2), stroke="#020617", sw=3.0, layer=layer, depth_bias=-8.0)
    if view in ("sv", "nv"):
        # West face — slightly lighter dark charcoal sheen for 3D depth
        sc.add_poly([(x1, y1, z1), (x1, y2, z1), (x1, y2, zt), (x1, y1, zt)], "#273449", stroke="#0f172a", sw=1.5, layer=layer)
        sc.add_line((x1, ym, z1), (x1, ym, zt), stroke="#475569", sw=1.0, layer=layer, depth_bias=-4.0)
        sc.add_line((x1, y1, z1), (x1, y2, z1), stroke="#020617", sw=3.0, layer=layer, depth_bias=-8.0)
    if view in ("no", "so"):
        # East face (peeking above main ridge from east views!)
        sc.add_poly([(x2, y1, z2), (x2, y2, z2), (x2, y2, zt), (x2, y1, zt)], "#1e293b", stroke="#0f172a", sw=1.5, layer=layer)
    # Matching black powder-coated top flashing plate (svart toppbeslag)
    sc.add_poly([(x1 - 5, y1 - 5, zt), (x2 + 5, y1 - 5, zt), (x2 + 5, y2 + 5, zt), (x1 - 5, y2 + 5, zt)],
                "#0f172a", stroke="#475569", sw=1.3, layer=layer, depth_bias=-6.0)
    # TWO FLUES (2 løp side om side øst-vest: X=148..176 & X=189..217, Y=405..432, Z=905..921) under raised black rain cap!
    for fx1, fx2 in ((148.0, 176.0), (189.0, 217.0)):
        fy1, fy2, zf = 405.0, 432.0, zt + 16.0
        if view in ("sv", "so"):
            sc.add_poly([(fx1, fy1, zt), (fx2, fy1, zt), (fx2, fy1, zf), (fx1, fy1, zf)], "#334155", stroke="#020617", sw=1.1, layer=layer, depth_bias=-7.5)
        if view in ("nv", "no", "n"):
            sc.add_poly([(fx1, fy2, zt), (fx2, fy2, zt), (fx2, fy2, zf), (fx1, fy2, zf)], "#334155", stroke="#020617", sw=1.1, layer=layer, depth_bias=-7.5)
        if view in ("sv", "nv"):
            sc.add_poly([(fx1, fy1, zt), (fx1, fy2, zt), (fx1, fy2, zf), (fx1, fy1, zf)], "#475569", stroke="#020617", sw=1.1, layer=layer, depth_bias=-7.5)
        if view in ("no", "so"):
            sc.add_poly([(fx2, fy1, zt), (fx2, fy2, zt), (fx2, fy2, zf), (fx2, fy1, zf)], "#334155", stroke="#020617", sw=1.1, layer=layer, depth_bias=-7.5)
    # 4 slim corner brackets supporting the raised black sheet-metal rain cap (hevet svart pipehatt, Z=926)
    z_cap = zt + 21.0
    for cx, cy in ((x1, y1), (x2, y1), (x2, y2), (x1, y2)):
        sc.add_line((cx, cy, zt), (cx, cy, z_cap), stroke="#0f172a", sw=1.8, layer=layer, depth_bias=-8.5)
    sc.add_poly([(x1 - 8, y1 - 8, z_cap), (x2 + 8, y1 - 8, z_cap), (x2 + 8, y2 + 8, z_cap), (x1 - 8, y2 + 8, z_cap)],
                "#0f172a", stroke="#475569", sw=1.4, layer=layer, depth_bias=-10.0)


def add_main_house_shell(sc: Scene3D, view: str):
    """Main 11,66 × 8,66 m shell + windows + main 32,7° gable roof (with 0,60 m overhang)."""
    # Plinths & walls (use clean layer order per view so painter's algorithm has zero z-fighting!)
    # WEST WALL (X=0, Y=0..1166)
    if view in ("sv", "nv"):
        sc.add_poly([(0, 0, 0), (0, L_MAIN, 0), (0, L_MAIN, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.3, layer=2)
        sc.add_poly([(0, 0, 40), (0, L_MAIN, 40), (0, L_MAIN, Z_EAVES), (0, 0, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.8, layer=2)
        sc.add_siding_west(0, 0, L_MAIN, 40, Z_EAVES, step=28, layer=2)
        # Main west windows north & south of west wing (STANDARD M12×14 = 120×140 & M6×14 = 60×140, 230 cm overkant!) + 2F veranda door!
        sc.add_kors_window_west(0, 126, 246, 130, 270, layer=3)            # Spisestue 1F (M12×14 = 120×140)
        sc.add_kors_window_west(0, 126, 246, 410, 550, layer=3)            # Sofastue 2F (KUN 1 vindu M12×14 — 100 % linjert m/ 1F!)
        add_kors_west_door(sc, 0, 502.5, 662.5, 322, 550, layer=3)             # 2F Vest-veranda M16×23 double door (160 cm, >=150 åpn. — lik 1F & Syd!)
        sc.add_kors_window_west(0, 920, 1040, 130, 270, layer=3)           # Trapp 1F (M12×14, 126 cm fra nord = speiler Spisestue!)
        sc.add_kors_window_west(0, 920, 1040, 410, 550, layer=3)           # Trapp 2F (M12×14, 126 cm fra nord = speiler Sofastue!)

    # EAST WALL (X=866, Y=0..1166)
    if view in ("no", "so"):
        sc.add_poly([(W_MAIN, 0, 0), (W_MAIN, L_MAIN, 0), (W_MAIN, L_MAIN, 40), (W_MAIN, 0, 40)], "#64748b", stroke="#334155", sw=1.3, layer=2)
        sc.add_poly([(W_MAIN, 0, 40), (W_MAIN, L_MAIN, 40), (W_MAIN, L_MAIN, Z_EAVES), (W_MAIN, 0, Z_EAVES)], "#f8fafc", stroke="#1e293b", sw=1.8, layer=2)
        for sz in range(68, int(Z_EAVES) - 6, 28):
            sc.add_line((W_MAIN + 0.4, 0, sz), (W_MAIN + 0.4, L_MAIN, sz), stroke="#cbd5e1", sw=0.65, layer=2, depth_bias=-2.0, opacity=0.65)
        for y1, y2 in EAST_WINS_3D:
            add_kors_east(sc, W_MAIN, y1, y2, 130, 270, layer=3)
            if y1 == 596.0:
                # Bad 2.etg: M6×14 (60×140) halvvindu på søndre halvdel (Y_3d=596..656 -> 34 cm klar av dusj, flukter 100 % m/ 1F!)
                add_kors_east(sc, W_MAIN, 596.0, 656.0, 410, 550, single=True, layer=3)
            else:
                add_kors_east(sc, W_MAIN, y1, y2, 410, 550, layer=3)
        # 3 + 1 (test U.13!) HELT LIKE kjellervinduer på ØSTVEGGEN (120×80 cm TEK17 rømningsvinduer + 75 cm lysgrav!)
        # U.13 (Y_plan=1210..1330 -> Y_3d = -164..-44) ligger rett langs østkanten av 4,0 m skiferterrasse, 100 % linjert m/ fremtidig Stor #4!
        for ky1, ky2, l_d in [(-164.0, -44.0, 75.0), (140.0, 260.0, 75.0), (501.0, 621.0, 75.0), (906.0, 1026.0, 75.0)]:
            # Lysgrav (betongkant på bakkenivå X=866..866+l_d, dyp mørk åpning)
            sc.add_poly([(W_MAIN, ky1 - 10, 2), (W_MAIN + l_d, ky1 - 10, 2), (W_MAIN + l_d, ky2 + 10, 2), (W_MAIN, ky2 + 10, 2)],
                        "#94a3b8", stroke="#334155", sw=1.1, layer=1, auto_shade=False)
            sc.add_poly([(W_MAIN + 6, ky1 - 2, 2.8), (W_MAIN + l_d - 8, ky1 - 2, 2.8), (W_MAIN + l_d - 8, ky2 + 2, 2.8), (W_MAIN + 6, ky2 + 2, 2.8)],
                        "#1e293b", stroke="#334155", sw=0.9, layer=1, auto_shade=False)
            # Rømningsvindu i grunnmur (hvit karm + glass synlig i grunnmur + ned i lysgrav)
            if ky1 >= 0:
                sc.add_poly([(W_MAIN + 1.0, ky1 - 4, 2), (W_MAIN + 1.0, ky2 + 4, 2), (W_MAIN + 1.0, ky2 + 4, 36), (W_MAIN + 1.0, ky1 - 4, 36)],
                            "#ffffff", stroke="#334155", sw=1.0, layer=3, auto_shade=False, depth_bias=-4.0)
                sc.add_poly([(W_MAIN + 1.4, ky1, 5), (W_MAIN + 1.4, ky2, 5), (W_MAIN + 1.4, ky2, 33), (W_MAIN + 1.4, ky1, 33)],
                            "#475569", stroke="#1e293b", sw=1.1, layer=3, auto_shade=False, depth_bias=-6.0)
            else:
                # U.13 under terrace edge (foundation wall visible at terrace rim Z=0..22 + down into lightwell)
                sc.add_poly([(W_MAIN + 1.0, ky1 - 4, 2), (W_MAIN + 1.0, ky2 + 4, 2), (W_MAIN + 1.0, ky2 + 4, 20), (W_MAIN + 1.0, ky1 - 4, 20)],
                            "#ffffff", stroke="#334155", sw=1.0, layer=3, auto_shade=False, depth_bias=-4.0)
                sc.add_poly([(W_MAIN + 1.4, ky1, 4), (W_MAIN + 1.4, ky2, 4), (W_MAIN + 1.4, ky2, 18), (W_MAIN + 1.4, ky1, 18)],
                            "#475569", stroke="#1e293b", sw=1.1, layer=3, auto_shade=False, depth_bias=-6.0)

    # SOUTH GABLE (Y=0, X=0..866)
    if view in ("sv", "so"):
        sc.add_poly([(0, 0, 0), (W_MAIN, 0, 0), (W_MAIN, 0, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.3, layer=2)
        sc.add_poly([(0, 0, 40), (W_MAIN, 0, 40), (W_MAIN, 0, Z_EAVES), (RIDGE_X, 0, Z_RIDGE_MAIN), (0, 0, Z_EAVES)],
                    "#ffffff", stroke="#1e293b", sw=1.9, layer=2)
        sc.add_siding_south(0, 0, W_MAIN, 40, Z_EAVES, step=28, layer=2)
        sc.add_kors_window_south(0, 85, 205, 130, 270, layer=3)
        sc.add_kors_window_south(0, 353, 513, 42, 270, is_door=True, layer=3)
        sc.add_kors_window_south(0, 661, 781, 130, 270, layer=3)
        sc.add_kors_window_south(0, 85, 205, 410, 550, layer=3)
        sc.add_kors_window_south(0, 353, 513, 322, 550, is_door=True, layer=3)
        sc.add_kors_window_south(0, 661, 781, 410, 550, layer=3)
        sc.add_kors_window_south(0, 373, 493, 658, 768, layer=3)
        # Centered 11,9 m² South Veranda (3,90 × 3,04 m, white picket railing, 2 COLUMNS landing directly on prepared +3,04 m south foundation!)
        sc.add_south_balcony(238.0, 628.0, depth=304.0, z_floor=320.0, layer=5, columns=True, rail_style="picket_white")

    # NORTH GABLE (Y=1166, X=0..866) + ALT 4 6,00 × 3,30 m utv. (~3,00 m innv.) NORTH ADDITION!
    if view in ("nv", "no", "n"):
        sc.add_poly([(0, L_MAIN, 0), (W_MAIN, L_MAIN, 0), (W_MAIN, L_MAIN, 40), (0, L_MAIN, 40)], "#64748b", stroke="#334155", sw=1.3, layer=2)
        sc.add_poly([(0, L_MAIN, 40), (W_MAIN, L_MAIN, 40), (W_MAIN, L_MAIN, Z_EAVES), (RIDGE_X, L_MAIN, Z_RIDGE_MAIN), (0, L_MAIN, Z_EAVES)],
                    "#ffffff", stroke="#1e293b", sw=1.9, layer=2)
        for sz in range(68, int(Z_EAVES) - 6, 28):
            sc.add_line((0, L_MAIN + 0.5, sz), (W_MAIN, L_MAIN + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=2, depth_bias=-2.0, opacity=0.65)
        add_kors_north(sc, L_MAIN, 130, 190, 130, 270, single=True, layer=3)
        add_kors_north(sc, L_MAIN, 130, 250, 410, 550, single=False, layer=3)
        add_kors_north(sc, L_MAIN, 373, 493, 658, 768, single=False, layer=3)

        # 1a) Enclosed 1,50 m warm Glass-Bislag / Vindfang (X=266..526, Y=L_MAIN..BISLAG_Y) w/ M14×23 1,5-ytterdør north + M6×14 west window!
        sc.add_poly([(PX1, BISLAG_Y, 0), (PX2, BISLAG_Y, 0), (PX2, BISLAG_Y, 40), (PX1, BISLAG_Y, 40)], "#64748b", stroke="#334155", sw=1.2, layer=3.4)
        sc.add_poly([(PX1, BISLAG_Y, 40), (PX2, BISLAG_Y, 40), (PX2, BISLAG_Y, NZ_EAVES), (PX1, BISLAG_Y, NZ_EAVES)],
                    "#f8fafc", stroke="#1e293b", sw=1.6, layer=3.4)
        add_entry_door_north(sc, BISLAG_Y, 340.0, 382.0, 478.0, 42.0, 268.0, layer=3.8)
        if view in ("nv", "n"):
            sc.add_poly([(PX1, L_MAIN, 0), (PX1, BISLAG_Y, 0), (PX1, BISLAG_Y, 40), (PX1, L_MAIN, 40)], "#64748b", stroke="#334155", sw=1.2, layer=3.6)
            sc.add_poly([(PX1, L_MAIN, 40), (PX1, BISLAG_Y, 40), (PX1, BISLAG_Y, NZ_EAVES), (PX1, L_MAIN, NZ_EAVES)],
                        "#ffffff", stroke="#1e293b", sw=1.7, layer=3.6)
            sc.add_siding_west(PX1, L_MAIN, BISLAG_Y, 40, NZ_EAVES, step=28, layer=3.65)
            # M6×14 slim west window on glass-bislag
            sc.add_poly([(PX1 - 1.5, L_MAIN + 45, 130), (PX1 - 1.5, L_MAIN + 105, 130),
                         (PX1 - 1.5, L_MAIN + 105, 270), (PX1 - 1.5, L_MAIN + 45, 270)],
                        "#475569", stroke="#ffffff", sw=2.4, layer=3.9, auto_shade=False)
            sc.add_line((PX1 - 2.0, L_MAIN + 45, 222), (PX1 - 2.0, L_MAIN + 105, 222), stroke="#ffffff", sw=2.0, layer=3.95)

        # 1b) Front 1,80 m open covered portal (X=266..526, Y=BISLAG_Y..PY_N)
        sc.add_poly([(PX1_REPO, BISLAG_Y, 22), (PX2, BISLAG_Y, 22), (PX2, PY_N, 22), (PX1_REPO, PY_N, 22)],
                    "#94a3b8", stroke="#334155", sw=1.3, layer=3.2)
        sc.add_poly([(PX1_REPO, PY_N, 0), (PX2, PY_N, 0), (PX2, PY_N, 22), (PX1_REPO, PY_N, 22)], "#64748b", stroke="#334155", sw=1.1, layer=3.2)
        sc.add_poly([(PX1_REPO, BISLAG_Y, 0), (PX1_REPO, PY_N, 0), (PX1_REPO, PY_N, 22), (PX1_REPO, BISLAG_Y, 22)], "#64748b", stroke="#334155", sw=1.1, layer=3.2)
        add_column(sc, PX1 + 9, PY_N - 10, 22, NZ_EAVES, w=16.0, layer=5)
        sc.add_poly([(PX1, PY_N, NZ_EAVES - 14), (PX2, PY_N, NZ_EAVES - 14), (PX2, PY_N, NZ_EAVES), (PX1, PY_N, NZ_EAVES)],
                    "#ffffff", stroke="#1e293b", sw=1.3, layer=5)
        sc.add_poly([(PX1, BISLAG_Y, NZ_EAVES - 14), (PX1, PY_N, NZ_EAVES - 14), (PX1, PY_N, NZ_EAVES), (PX1, BISLAG_Y, NZ_EAVES)],
                    "#f8fafc", stroke="#1e293b", sw=1.2, layer=5)

        # 2) Enclosed Groventré + Kjellernedgang (X=526..866, Y=L_MAIN..PY_N = 3,40 × 3,30 m utv.)
        if view in ("nv", "n"):
            sc.add_poly([(PX2, BISLAG_Y, 0), (PX2, PY_N, 0), (PX2, PY_N, 40), (PX2, BISLAG_Y, 40)], "#64748b", stroke="#334155", sw=1.2, layer=4)
            sc.add_poly([(PX2, BISLAG_Y, 40), (PX2, PY_N, 40), (PX2, PY_N, NZ_EAVES), (PX2, BISLAG_Y, NZ_EAVES)],
                        "#f8fafc", stroke="#1e293b", sw=1.6, layer=4)
            sc.add_siding_west(PX2, BISLAG_Y, PY_N, 40, NZ_EAVES, step=28, layer=4)
        if view == "no":
            sc.add_poly([(W_MAIN, L_MAIN, 0), (W_MAIN, PY_N, 0), (W_MAIN, PY_N, 40), (W_MAIN, L_MAIN, 40)], "#64748b", stroke="#334155", sw=1.3, layer=4)
            sc.add_poly([(W_MAIN, L_MAIN, 40), (W_MAIN, PY_N, 40), (W_MAIN, PY_N, NZ_EAVES), (W_MAIN, L_MAIN, NZ_EAVES)],
                        "#f8fafc", stroke="#1e293b", sw=1.8, layer=4)
            for sz in range(68, int(NZ_EAVES) - 6, 28):
                sc.add_line((W_MAIN + 0.4, L_MAIN, sz), (W_MAIN + 0.4, PY_N, sz), stroke="#cbd5e1", sw=0.65, layer=4, depth_bias=-2.0, opacity=0.65)
            add_kors_east(sc, W_MAIN, L_MAIN + 75, L_MAIN + 135, 130, 270, single=True, layer=5)
            sc.add_poly([(W_MAIN, L_MAIN + 200.0, 4), (W_MAIN + 115.0, L_MAIN + 200.0, 4), (W_MAIN + 115.0, L_MAIN + 320.0, 4), (W_MAIN, L_MAIN + 320.0, 4)],
                        "#94a3b8", stroke="#475569", sw=1.1, layer=4.4)
            add_east_door(sc, W_MAIN, L_MAIN + 210, L_MAIN + 310, 4.0, 214.0, layer=5)
        # North wall of enclosed Kjellernedgang + Utebod (Y=1376, X=526..866 = 3,40 m) + centered M12×14 kors-sprosse window (X=636..756)!
        sc.add_poly([(PX2, PY_N, 0), (W_MAIN, PY_N, 0), (W_MAIN, PY_N, 40), (PX2, PY_N, 40)], "#64748b", stroke="#334155", sw=1.3, layer=4)
        sc.add_poly([(PX2, PY_N, 40), (W_MAIN, PY_N, 40), (W_MAIN, PY_N, NZ_EAVES), (PX2, PY_N, NZ_EAVES)],
                    "#ffffff", stroke="#1e293b", sw=1.8, layer=4)
        for sz in range(68, int(NZ_EAVES) - 6, 28):
            sc.add_line((PX2, PY_N + 0.5, sz), (W_MAIN, PY_N + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=4, depth_bias=-2.0, opacity=0.65)
        add_kors_north(sc, PY_N, 636, 756, 128, 268, single=False, layer=5)

        # 3) Unified 100 % symmetric 32,7° parallel gable roof over FULL 6,72 × 2,10 m north overbygg (+25 cm E/W verge, +40 cm N overhang!)
        east_ann_slope = [
            (NM_X, L_MAIN, NZ_RIDGE), (NM_X, PY_N + N_OV, NZ_RIDGE),
            (W_MAIN + N_OV_S, PY_N + N_OV, NZ_OV), (W_MAIN + N_OV_S, L_MAIN, NZ_OV),
        ]
        west_ann_slope = [
            (NM_X, L_MAIN, NZ_RIDGE), (NM_X, PY_N + N_OV, NZ_RIDGE),
            (PX1 - N_OV_S, PY_N + N_OV, NZ_OV), (PX1 - N_OV_S, L_MAIN, NZ_OV),
        ]
        if view == "n":
            sc.add_poly(east_ann_slope, "#1e293b", stroke="#0f172a", sw=1.7, layer=6)
            sc.add_poly(west_ann_slope, "#1e293b", stroke="#0f172a", sw=1.7, layer=6)
            sc.add_poly([(PX1, PY_N, NZ_EAVES), (W_MAIN, PY_N, NZ_EAVES), (NM_X, PY_N, NZ_RIDGE)],
                        "#ffffff", stroke="#1e293b", sw=1.8, layer=7)
            for sz in range(int(NZ_EAVES) + 26, int(NZ_RIDGE) - 10, 26):
                frac = (sz - NZ_EAVES) / (NZ_RIDGE - NZ_EAVES)
                hw = ((W_MAIN - PX1) / 2.0) * (1.0 - frac) - 6
                if hw > 14:
                    sc.add_line((NM_X - hw, PY_N + 0.5, sz), (NM_X + hw, PY_N + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=7, depth_bias=-2.0, opacity=0.65)
            # Crisp dark gable verge bargeboards on front of north overbygg
            sc.add_line((PX1 - N_OV_S, PY_N + N_OV, NZ_OV), (NM_X, PY_N + N_OV, NZ_RIDGE), stroke="#0f172a", sw=4.2, layer=8)
            sc.add_line((W_MAIN + N_OV_S, PY_N + N_OV, NZ_OV), (NM_X, PY_N + N_OV, NZ_RIDGE), stroke="#0f172a", sw=4.2, layer=8)
        else:
            far_ann = east_ann_slope if view == "nv" else west_ann_slope
            near_ann = west_ann_slope if view == "nv" else east_ann_slope
            sc.add_poly(far_ann, "#1e293b", stroke="#0f172a", sw=1.7, layer=6)
            sc.add_poly([(PX1, PY_N, NZ_EAVES), (W_MAIN, PY_N, NZ_EAVES), (NM_X, PY_N, NZ_RIDGE)],
                        "#ffffff", stroke="#1e293b", sw=1.8, layer=7)
            for sz in range(int(NZ_EAVES) + 26, int(NZ_RIDGE) - 10, 26):
                frac = (sz - NZ_EAVES) / (NZ_RIDGE - NZ_EAVES)
                hw = ((W_MAIN - PX1) / 2.0) * (1.0 - frac) - 6
                if hw > 14:
                    sc.add_line((NM_X - hw, PY_N + 0.5, sz), (NM_X + hw, PY_N + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=7, depth_bias=-2.0, opacity=0.65)
            sc.add_poly(near_ann, "#1e293b", stroke="#0f172a", sw=1.8, layer=8)
            sc.add_line((NM_X, L_MAIN, NZ_RIDGE), (NM_X, PY_N + N_OV, NZ_RIDGE), stroke="#475569", sw=1.8, layer=8, depth_bias=-6.0)
    elif view == "so":
        # Clean east face of north overbygg + centered FLAT 110/210 door + slate pad peeking behind main east wall (layer < 2)!
        sc.add_poly([(W_MAIN, L_MAIN, 0), (W_MAIN, PY_N, 0), (W_MAIN, PY_N, 40), (W_MAIN, L_MAIN, 40)], "#64748b", stroke="#334155", sw=1.1, layer=1.0)
        sc.add_poly([(W_MAIN, L_MAIN, 40), (W_MAIN, PY_N, 40), (W_MAIN, PY_N, NZ_EAVES), (W_MAIN, L_MAIN, NZ_EAVES)], "#f8fafc", stroke="#1e293b", sw=1.4, layer=1.0)
        for sz in range(68, int(NZ_EAVES) - 6, 28):
            sc.add_line((W_MAIN + 0.4, L_MAIN, sz), (W_MAIN + 0.4, PY_N, sz), stroke="#cbd5e1", sw=0.6, layer=1.0, depth_bias=-2.0, opacity=0.65)
        # FLAT KJELLER-/BODINNGANG ØST (Z=0,00 — 0 betonggrop, 0 rekkverk!)
        sc.add_poly([(W_MAIN, L_MAIN + 40.0, 4), (W_MAIN + 115.0, L_MAIN + 40.0, 4), (W_MAIN + 115.0, L_MAIN + 170.0, 4), (W_MAIN, L_MAIN + 170.0, 4)],
                    "#94a3b8", stroke="#475569", sw=1.0, layer=1.2)
        add_east_door(sc, W_MAIN, L_MAIN + 50, L_MAIN + 160, 4.0, 214.0, layer=1.3)
        # East roof slope of north annex
        sc.add_poly([(NM_X, L_MAIN, NZ_RIDGE), (NM_X, PY_N + N_OV, NZ_RIDGE), (W_MAIN + N_OV_S, PY_N + N_OV, NZ_OV), (W_MAIN + N_OV_S, L_MAIN, NZ_OV)],
                    "#1e293b", stroke="#0f172a", sw=1.5, layer=1.8)


def add_west_wing_and_veranda(sc: Scene3D, view: str):
    """ALT B: 2-story enclosed 4,77×3,00 m West Wing (seamless continuous gable + 3×100 over 80+160+80 + 1×120 N/S) + 32,7° roof."""
    # CRITICAL: When viewed from East (no/so), ENTIRE west wing stays on layer=1 BEHIND main house (layer=2)!
    is_west_view = view in ("sv", "nv")
    l_wing = 4 if is_west_view else 1.0
    l_det = 5 if is_west_view else 1.2

    # Plinth (Z = 0..40) + seamless 2-story side walls (Z = 40..Z_EAVES = 610, ZERO belt trim!)
    if view in ("sv", "so"):
        sc.add_poly([(-WEST_D, WY1_3D, 0), (0, WY1_3D, 0), (0, WY1_3D, 40), (-WEST_D, WY1_3D, 40)], "#64748b", stroke="#334155", sw=1.3, layer=l_wing)
        sc.add_poly([(-WEST_D, WY1_3D, 40), (0, WY1_3D, 40), (0, WY1_3D, Z_EAVES), (-WEST_D, WY1_3D, Z_EAVES)],
                    "#f8fafc", stroke="#1e293b", sw=1.8, layer=l_wing)
        sc.add_siding_south(WY1_3D, -WEST_D, 0, 40, Z_EAVES, step=28, layer=l_wing)
        sc.add_kors_window_south(WY1_3D, -210, -90, 130, 270, layer=l_det)
        sc.add_kors_window_south(WY1_3D, -210, -90, 410, 550, layer=l_det)

    if view in ("nv", "no", "n"):
        sc.add_poly([(-WEST_D, WY2_3D, 0), (0, WY2_3D, 0), (0, WY2_3D, 40), (-WEST_D, WY2_3D, 40)], "#64748b", stroke="#334155", sw=1.3, layer=l_wing)
        sc.add_poly([(-WEST_D, WY2_3D, 40), (0, WY2_3D, 40), (0, WY2_3D, Z_EAVES), (-WEST_D, WY2_3D, Z_EAVES)],
                    "#f8fafc", stroke="#1e293b", sw=1.8, layer=l_wing)
        for sz in range(68, int(Z_EAVES) - 6, 28):
            sc.add_line((-WEST_D, WY2_3D + 0.5, sz), (0, WY2_3D + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=l_wing, depth_bias=-2.0, opacity=0.65)
        add_kors_north(sc, WY2_3D, -210, -90, 130, 270, single=False, is_door=False, layer=l_det)
        # Locked cantilevered 3,00 × 1,59 m NV glassbalkong (0 posts, frameless clear laminated glass) + 120×228 balcony door!
        if view in ("nv", "n"):
            l_bd = 5.0 if view == "nv" else 1.25
            l_bs = 5.5 if view == "nv" else 1.45
            l_br = 6.2 if view == "nv" else 1.65
            add_kors_north(sc, WY2_3D, -198.0, -102.0, 322.0, 550.0, single=False, is_door=True, layer=l_bd)
            by_n = 980.0
            z0, z1 = 300.0, 320.0
            rh_g = 104.0
            if view == "n":
                sc.add_poly([(-WEST_D, WY2_3D, z0), (0.0, WY2_3D, z0), (0.0, by_n, z0), (-WEST_D, by_n, z0)],
                            "#cbd5e1", stroke="#334155", sw=1.2, layer=l_bs, auto_shade=False)
            if view == "nv":
                sc.add_poly([(-WEST_D, WY2_3D, z1), (0.0, WY2_3D, z1), (0.0, by_n, z1), (-WEST_D, by_n, z1)],
                            "#94a3b8", stroke="#334155", sw=1.2, layer=l_bs)
                sc.add_poly([(-WEST_D, WY2_3D, z0), (-WEST_D, by_n, z0), (-WEST_D, by_n, z1), (-WEST_D, WY2_3D, z1)],
                            "#f1f5f9", stroke="#334155", sw=1.4, layer=l_bs)
            sc.add_poly([(-WEST_D, by_n, z0), (0.0, by_n, z0), (0.0, by_n, z1), (-WEST_D, by_n, z1)],
                        "#ffffff", stroke="#334155", sw=1.4, layer=l_bs)
            # Frameless clear laminated glass railing (North face + West face on NV) with slim dark rail cap!
            sc.add_poly([(-WEST_D + 2.0, by_n - 2.0, z1), (0.0, by_n - 2.0, z1),
                         (0.0, by_n - 2.0, z1 + rh_g), (-WEST_D + 2.0, by_n - 2.0, z1 + rh_g)],
                        "#bae6fd", stroke="#0284c7", sw=1.2, layer=l_br, auto_shade=False, opacity=0.38)
            sc.add_line((-WEST_D + 2.0, by_n - 2.0, z1 + rh_g), (0.0, by_n - 2.0, z1 + rh_g),
                        stroke="#1e293b", sw=2.4, layer=l_br + 0.05)
            sc.add_line((-WEST_D + 2.0, by_n - 2.0, z1), (0.0, by_n - 2.0, z1),
                        stroke="#334155", sw=2.0, layer=l_br + 0.05)
            sc.add_line((-WEST_D / 2.0, by_n - 2.0, z1), (-WEST_D / 2.0, by_n - 2.0, z1 + rh_g),
                        stroke="#0284c7", sw=0.8, layer=l_br + 0.03, opacity=0.55)
            if view == "nv":
                sc.add_poly([(-WEST_D + 2.0, WY2_3D, z1), (-WEST_D + 2.0, by_n - 2.0, z1),
                             (-WEST_D + 2.0, by_n - 2.0, z1 + rh_g), (-WEST_D + 2.0, WY2_3D, z1 + rh_g)],
                            "#bae6fd", stroke="#0284c7", sw=1.2, layer=l_br, auto_shade=False, opacity=0.38)
                sc.add_line((-WEST_D + 2.0, WY2_3D, z1 + rh_g), (-WEST_D + 2.0, by_n - 2.0, z1 + rh_g),
                            stroke="#1e293b", sw=2.4, layer=l_br + 0.05)
                sc.add_line((-WEST_D + 2.0, WY2_3D, z1), (-WEST_D + 2.0, by_n - 2.0, z1),
                            stroke="#334155", sw=2.0, layer=l_br + 0.05)
        else:
            add_kors_north(sc, WY2_3D, -210, -90, 410, 550, single=False, is_door=False, layer=l_det)

    # 32,7° WEST CROSS-GABLE + SEAMLESS FULL-HEIGHT WEST WALL (Z=40..610..763, ZERO horizontal seam!)
    if is_west_view:
        l_far = 7
        l_gable = 8
        l_near = 9
        south_slope = [
            (-WEST_D - OV, WMID_3D, Z_RIDGE_WING),
            (X_VALLEY_TOP, WMID_3D, Z_RIDGE_WING),
            (-OV, WY1_3D - OV, Z_OV),
            (-WEST_D - OV, WY1_3D - OV, Z_OV),
        ]
        north_slope = [
            (-WEST_D - OV, WMID_3D, Z_RIDGE_WING),
            (X_VALLEY_TOP, WMID_3D, Z_RIDGE_WING),
            (-OV, WY2_3D + OV, Z_OV),
            (-WEST_D - OV, WY2_3D + OV, Z_OV),
        ]
        far_pts = north_slope if view == "sv" else south_slope
        near_pts = south_slope if view == "sv" else north_slope
        sc.add_poly(far_pts, "#1e293b", stroke="#0f172a", sw=1.8, layer=l_far)
        # West plinth + SINGLE seamless white gable pentagon from Z=40 straight to ridge Z_RIDGE_WING!
        sc.add_poly([(-WEST_D, WY1_3D, 0), (-WEST_D, WY2_3D, 0), (-WEST_D, WY2_3D, 40), (-WEST_D, WY1_3D, 40)], "#64748b", stroke="#334155", sw=1.3, layer=l_gable)
        sc.add_poly([
            (-WEST_D, WY1_3D, 40), (-WEST_D, WY2_3D, 40), (-WEST_D, WY2_3D, Z_EAVES),
            (-WEST_D, WMID_3D, Z_RIDGE_WING), (-WEST_D, WY1_3D, Z_EAVES),
        ], "#ffffff", stroke="#1e293b", sw=1.9, layer=l_gable)
        sc.add_siding_west(-WEST_D, WY1_3D, WY2_3D, 40, Z_EAVES, step=28, layer=l_gable)
        # ALT B 1.etg (80 + 160 door + 80 = 352 cm, 62,5 cm corners)
        sc.add_kors_window_west(-WEST_D, 406.5, 486.5, 130, 270, single=True, layer=l_gable + 0.3)
        add_kors_west_door(sc, -WEST_D, 502.5, 662.5, 42, 270, layer=l_gable + 0.3)
        sc.add_kors_window_west(-WEST_D, 678.5, 758.5, 130, 270, single=True, layer=l_gable + 0.3)
        # ALT B 2.etg (3 × 100×140 = 352 cm, 62,5 cm corners — 100 % flush w/ 1.etg!)
        for wy_a, wy_b in [(406.5, 506.5), (532.5, 632.5), (658.5, 758.5)]:
            sc.add_kors_window_west(-WEST_D, wy_a, wy_b, 410, 550, single=False, layer=l_gable + 0.3)
        # Near roof slope on top (layer 9) + crisp ridge & valley flashing highlight lines!
        sc.add_poly(near_pts, "#1e293b", stroke="#0f172a", sw=1.9, layer=l_near)
        sc.add_line((-WEST_D - OV, WMID_3D, Z_RIDGE_WING), (X_VALLEY_TOP, WMID_3D, Z_RIDGE_WING),
                    stroke="#475569", sw=2.0, layer=l_near, depth_bias=-8.0)
        v_end = (-OV, WY1_3D - OV, Z_OV) if view == "sv" else (-OV, WY2_3D + OV, Z_OV)
        sc.add_line((X_VALLEY_TOP, WMID_3D, Z_RIDGE_WING), v_end,
                    stroke="#64748b", sw=1.8, layer=l_near, depth_bias=-8.0)
    else:
        # From East views, west cross-gable stays cleanly on layer=1 behind main house
        sc.add_poly([(-WEST_D - OV, WMID_3D, Z_RIDGE_WING), (X_VALLEY_TOP, WMID_3D, Z_RIDGE_WING),
                     (-OV, WY1_3D - OV, Z_OV), (-WEST_D - OV, WY1_3D - OV, Z_OV)], "#1e293b", stroke="#0f172a", sw=1.6, layer=1)
        sc.add_poly([(-WEST_D - OV, WMID_3D, Z_RIDGE_WING), (X_VALLEY_TOP, WMID_3D, Z_RIDGE_WING),
                     (-OV, WY2_3D + OV, Z_OV), (-WEST_D - OV, WY2_3D + OV, Z_OV)], "#1e293b", stroke="#0f172a", sw=1.6, layer=1)


def add_main_roof(sc: Scene3D, view: str):
    """Main 32,7° gable roof (0,60 m overhang on all 4 sides) + flush skylights aligned with west (2) & east (4) window axes!"""
    # West slope
    l_west = 6 if view in ("sv", "nv") else (1.5 if view == "n" else 2)
    sc.add_poly([
        (RIDGE_X, -OV, Z_RIDGE_MAIN),
        (RIDGE_X, L_MAIN + OV, Z_RIDGE_MAIN),
        (-OV, L_MAIN + OV, Z_OV),
        (-OV, -OV, Z_OV),
    ], "#1e293b", stroke="#0f172a", sw=2.0, layer=l_west)
    # West roof skylights (layer=6.5 always above roof=6 & below wing=7..9!):
    #   1) South-west over Spisestue/Sofastue (Y_3d=126..246): single 120 cm Velux (X=165..330)
    #   2) North-west over Trapp (Y_3d=920..1040): STACKED DOUBLE Velux combi-skylight (Løsning A loftstrapp: X=65..192 + X=198..330!)
    if view in ("sv", "nv"):
        l_sky_w = 6.5
        # 1) South-west single skylight
        xa, xb = 165.0, 330.0
        za = Z_EAVES + xa * T_MAIN + 3.5
        zb = Z_EAVES + xb * T_MAIN + 3.5
        sy1, sy2 = 126.0, 246.0
        sc.add_poly([(xa - 5, sy1 - 5, za - 2.5), (xa - 5, sy2 + 5, za - 2.5),
                     (xb + 5, sy2 + 5, zb + 2.5), (xb + 5, sy1 - 5, zb + 2.5)],
                    "#0f172a", stroke="#475569", sw=1.2, layer=l_sky_w, auto_shade=False, depth_bias=-5.0)
        sc.add_poly([(xa, sy1, za), (xa, sy2, za), (xb, sy2, zb), (xb, sy1, zb)],
                    "#7dd3fc", stroke="#1e293b", sw=1.5, layer=l_sky_w, auto_shade=False, depth_bias=-7.0)
        xm = (xa + xb) / 2.0
        zm = (za + zb) / 2.0 + 0.5
        sc.add_poly([(xm, sy1 + 3, zm), (xm, sy2 - 3, zm), (xb - 3, sy2 - 3, zb + 0.5), (xb - 3, sy1 + 3, zb + 0.5)],
                    "#dbeafe", stroke="none", sw=0, layer=l_sky_w, auto_shade=False, opacity=0.45, depth_bias=-8.0)

        # 2) North-west STACKED DOUBLE Velux over Trapp (Løsning A: X=65..330 — flashing on layer=6.4, panes on layer=6.6 so both panes always render cleanly above flashing!)
        sy1, sy2 = 920.0, 1040.0
        xa0, xb0 = 65.0, 330.0
        za0 = Z_EAVES + xa0 * T_MAIN + 3.5
        zb0 = Z_EAVES + xb0 * T_MAIN + 3.5
        sc.add_poly([(xa0 - 5, sy1 - 5, za0 - 2.5), (xa0 - 5, sy2 + 5, za0 - 2.5),
                     (xb0 + 5, sy2 + 5, zb0 + 2.5), (xb0 + 5, sy1 - 5, zb0 + 2.5)],
                    "#0f172a", stroke="#475569", sw=1.3, layer=6.4, auto_shade=False, depth_bias=-5.0)
        for p1, p2 in [(65.0, 192.0), (200.0, 330.0)]:
            zp1 = Z_EAVES + p1 * T_MAIN + 3.8
            zp2 = Z_EAVES + p2 * T_MAIN + 3.8
            sc.add_poly([(p1, sy1, zp1), (p1, sy2, zp1), (p2, sy2, zp2), (p2, sy1, zp2)],
                        "#7dd3fc", stroke="#1e293b", sw=1.4, layer=6.6, auto_shade=False, depth_bias=-7.0)
            pm = (p1 + p2) / 2.0
            zm_p = (zp1 + zp2) / 2.0 + 0.4
            sc.add_poly([(pm, sy1 + 3, zm_p), (pm, sy2 - 3, zm_p), (p2 - 3, sy2 - 3, zp2 + 0.4), (p2 - 3, sy1 + 3, zp2 + 0.4)],
                        "#dbeafe", stroke="none", sw=0, layer=6.65, auto_shade=False, opacity=0.45, depth_bias=-8.0)

    # East slope
    l_east = 6 if view in ("no", "so") else (1.5 if view == "n" else 2)
    sc.add_poly([
        (RIDGE_X, -OV, Z_RIDGE_MAIN),
        (RIDGE_X, L_MAIN + OV, Z_RIDGE_MAIN),
        (W_MAIN + OV, L_MAIN + OV, Z_OV),
        (W_MAIN + OV, -OV, Z_OV),
    ], "#1e293b", stroke="#0f172a", sw=2.0, layer=l_east)
    # 3 subordinate symmetrically balanced skylights on east roof slope (underordnet 4 vindusakser i 1F/2F & mer likt 3 lysgraver!)
    if view in ("no", "so"):
        l_sky_e = 6.5
        xa, xb = W_MAIN - 330.0, W_MAIN - 165.0  # 536..701 (mirrored w/ west skylights 165..330!)
        za = Z_EAVES + (W_MAIN - xa) * T_MAIN + 3.5
        zb = Z_EAVES + (W_MAIN - xb) * T_MAIN + 3.5
        for sy1, sy2 in [(140.0, 260.0), (523.0, 643.0), (906.0, 1026.0)]:
            sc.add_poly([(xa - 5, sy1 - 5, za + 2.5), (xa - 5, sy2 + 5, za + 2.5),
                         (xb + 5, sy2 + 5, zb - 2.5), (xb + 5, sy1 - 5, zb - 2.5)],
                        "#0f172a", stroke="#475569", sw=1.2, layer=l_sky_e, auto_shade=False, depth_bias=-5.0)
            sc.add_poly([(xa, sy1, za), (xa, sy2, za), (xb, sy2, zb), (xb, sy1, zb)],
                        "#7dd3fc", stroke="#1e293b", sw=1.5, layer=l_sky_e, auto_shade=False, depth_bias=-7.0)
            xm = (xa + xb) / 2.0
            zm = (za + zb) / 2.0 + 0.5
            sc.add_poly([(xa + 3, sy1 + 3, za + 0.5), (xa + 3, sy2 - 3, za + 0.5), (xm, sy2 - 3, zm), (xm, sy1 + 3, zm)],
                        "#dbeafe", stroke="none", sw=0, layer=l_sky_e, auto_shade=False, opacity=0.45, depth_bias=-8.0)


def build_view(view: str, W=1400, H=900):
    # Zoomed-out cameras (~30 % wider) so ALL slate terraces, paths, and exterior stairs fit completely in frame!
    configs = {
        "sv": {
            "pos": (-2620.0, -2140.0, 960.0),
            "target": (240.0, 420.0, 310.0),
            "sun": (-0.72, -0.50, 0.48),
            "title": "SØRVEST (SV) — 11,9 m² Syd-veranda (3,90×3,04 m • 2 søyler på ny grunnmur!)",
        },
        "nv": {
            "pos": (-2580.0, 3380.0, 960.0),
            "target": (200.0, 740.0, 310.0),
            "sun": (-0.68, 0.50, 0.53),
            "title": "NORDVEST (NV) — 6×3 m ALT 4 + NV glassbalkong (0 søyler) + 32,7° Vestgavl",
        },
        "no": {
            "pos": (3240.0, 3420.0, 940.0),
            "target": (420.0, 700.0, 315.0),
            "sun": (0.72, 0.46, 0.52),
            "title": "NORDØST (NØ) — 3 Velux (underordnet 4 vinduer) + 6×3 m ALT 4 flat øst-inngang",
        },
        "so": {
            "pos": (3260.0, -2260.0, 960.0),
            "target": (360.0, 420.0, 310.0),
            "sun": (0.58, -0.62, 0.53),
            "title": "SØRØST (SØ) — 11,9 m² Syd-veranda (3,04 m • 2 søyler på grunnmur) + 3 Velux øst",
        },
        "n": {
            "pos": (420.0, 4150.0, 200.0),
            "target": (370.0, 1166.0, 390.0),
            "sun": (-0.52, 0.65, 0.55),
            "title": "ADKOMST NORD (N) — Ankomstperspektiv i øyehøyde mot nordfasade, portal & vest-fløy",
        },
    }
    cfg = configs[view]
    cam = Camera3D(pos=cfg["pos"], target=cfg["target"], fov_deg=36.0, cx=W / 2.0, cy=H * 0.54, width=W)
    sc = Scene3D(cam)
    sc.sun = cfg["sun"]

    add_ground_and_terraces(sc)
    add_main_house_shell(sc, view)
    add_main_roof(sc, view)
    add_west_wing_and_veranda(sc, view)
    if view == "n":
        sc.add_line((-OV, L_MAIN + OV, Z_OV), (RIDGE_X, L_MAIN + OV, Z_RIDGE_MAIN), stroke="#0f172a", sw=5.0, layer=2.6)
        sc.add_line((W_MAIN + OV, L_MAIN + OV, Z_OV), (RIDGE_X, L_MAIN + OV, Z_RIDGE_MAIN), stroke="#0f172a", sw=5.0, layer=2.6)
    # CRITICAL 3D OCCLUSION: In SV, chimney is SOUTH of cross-gable (in front -> layer=10).
    # In NV, chimney sits BEHIND the cross-gable's north roof slope (layer=9) -> chimney MUST be layer=8 so roof occludes its base cleanly!
    chim_layer = 10 if view == "sv" else (8 if view == "nv" else 1)
    add_chimney(sc, view, layer=chim_layer)

    return sc.render(), cfg["title"]


def save_single(path, W, H, els, title):
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>',
        *els,
        f'<rect x="0" y="0" width="{W}" height="52" fill="#0f172a" opacity="0.90"/>',
        f'<rect x="0" y="48" width="{W}" height="4" fill="#059669"/>',
        f'<text x="26" y="34" font-size="20" font-weight="800" fill="#ffffff">{esc("M6 KONSOLIDERING (3D) — " + title)}</text>',
        "</svg>",
    ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {path}")


def main():
    W, H = 1400, 900
    panels = {}
    for view in ("sv", "nv", "no", "so"):
        els, title = build_view(view, W, H)
        panels[view] = (els, title)
        save_single(os.path.join(OUT_DIR, f"perspektiv_3d_konsolidering_{view}.svg"), W, H, els, title)

    els_n, title_n = build_view("n", W, H)
    save_single(os.path.join(OUT_DIR, "perspektiv_3d_konsolidering_nord.svg"), W, H, els_n, title_n)

    # Combined 2×2 sheet (2880 × 1980)
    CW, CH = 2880, 1980
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="110" fill="#0f172a"/>',
        f'<rect x="0" y="104" width="{CW}" height="6" fill="#059669"/>',
        f'<text x="48" y="48" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING: 3D-PERSPEKTIVER FRA ALLE 4 HJØRNER")}</text>',
        f'<text x="48" y="86" font-size="18" font-weight="500" fill="#cbd5e1">{esc("Eksakt matematisk 3D-projeksjon • ALT 4 6×3 m nord • 2-etg vest-fløy (NV glass) • 11,9 m² (3,90×3,04 m) Syd-veranda m/ 2 søyler på forberedt +3,04 m sør-grunnmur")}</text>',
    ]
    positions = [("sv", 28, 130), ("nv", 1452, 130), ("no", 28, 1054), ("so", 1452, 1054)]
    for view, tx, ty in positions:
        els, title = panels[view]
        clip_id = f"clip_{view}"
        svg.append(f'<defs><clipPath id="{clip_id}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, {ty})">')
        svg.append(f'<g clip-path="url(#{clip_id})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="46" fill="#0f172a" opacity="0.88"/>')
        svg.append(f'<text x="20" y="30" font-size="19" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append("</g>")
        svg.append(f'<rect width="{W}" height="{H}" fill="none" stroke="#94a3b8" stroke-width="2" rx="10"/>')
        svg.append("</g>")
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "perspektiv_3d_konsolidering_alle4.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
