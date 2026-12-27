#!/usr/bin/env python3
"""
Oppdatert 3D-studie fra NORDØST (NØ) for fremtidig garasje (6,90 × 9,90 m, 3 plan)
på EKTE Kartverket DTM1-terreng (NN2000) — med anbefalt 3,00 × 2,15 m NORDGAVL-PORT NØ
og terrengtilpasning som skjuler kjelleren mot øst/NØ-tomt + Myrteveien:

  - Panel 1 (Venstre): ANBEFALT — Eksisterende innkjøring VEST for lyktestolpen + skrå kjeller-arm (0 ny utkjøring,
                        lav natursteinsmur/hekk mot Myrteveien, halvt nedfylt gresskråning mot NØ-tomt!)
  - Panel 2 (Høyre):   STUDIE — Flyttet innkjøring ØST for lyktestolpen (Y-splitt 3 m inne på tomt:
                        0° rett henger-rampe ned til nordgavl-port + SV-sving opp til tunet + ny hage vest!)

Utdata:
  - assets/images/drawings/studie_garasje_3d_nordost.svg
  - assets/images/drawings/studie_garasje_3d_nordost.png
"""

import json
import math
import os
import subprocess
import sys
import numpy as np

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_3d_konsolidering as m3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
CACHE_DTM_NE = "/tmp/m6_dtm1_ne_garage_v1.json"

with open(CACHE_DTM_NE) as f:
    grid_z = json.load(f)

Z_REF = 25.70
XS = list(range(200, 3201, 200))
YS = list(range(600, 4201, 200))

# Garage exact footprint in House CAD coords (cm):
# xm = +4.33..+11.23 -> X = 866..1556 (width 690 cm)
# ym = -22.90..-13.00 -> Y = 1900..2890 (length 990 cm)
GX1, GX2 = 866.0, 1556.0
GY1, GY2 = 1900.0, 2890.0
GMX = 0.5 * (GX1 + GX2)  # 1211.0

# Lamppost exact position: xm=+3.06, ym=-32.36 -> X = 739, Y = 3836!
LP_X, LP_Y = 739.0, 3836.0

# Optimized DTM1 elevations (cm relative to Z_REF = +25.70 m NN2000):
#   1. etg = +26.30 m NN2000 -> Z_1F = +60 cm (gentle 4-5% rise from tun +25.80, still 32 cm BELOW KB Snitt C!)
#   Kjeller = +23.70 m NN2000 -> Z_KJ = -200 cm (H = 2.35 m clear + 25 cm deck = 260 cm -> ~11-12% ramp!)
#   Eaves (+55 cm knee wall) = Z_1F + 345 = +405 cm
#   Ridge (32.7° matching main house!) = +626.5 cm
Z_KJ = -200.0
Z_1F = 60.0
Z_EAV = Z_1F + 345.0
Z_RID = Z_EAV + 345.0 * math.tan(math.radians(32.7))

def raw_dtm(X, Y):
    fx = max(XS[0], min(XS[-1] - 0.001, X))
    fy = max(YS[0], min(YS[-1] - 0.001, Y))
    ix = int((fx - XS[0]) // 200)
    iy = int((fy - YS[0]) // 200)
    x0, x1 = XS[ix], XS[ix + 1]
    y0, y1 = YS[iy], YS[iy + 1]
    tx, ty = (fx - x0) / 200.0, (fy - y0) / 200.0
    z00, z10 = grid_z[f"{x0},{y0}"], grid_z[f"{x1},{y0}"]
    z01, z11 = grid_z[f"{x0},{y1}"], grid_z[f"{x1},{y1}"]
    return (1 - tx) * (1 - ty) * z00 + tx * (1 - ty) * z10 + (1 - tx) * ty * z01 + tx * ty * z11

def graded_z(X, Y, mode):
    """Real DTM1 terrain with half-buried east lawn (hiding basement toward NØ parcel!) and clean north ramp."""
    z = raw_dtm(X, Y)
    # 1. Half-buried green lawn bank along the EAST wall (hides bottom 1.2 m of basement toward future NØ parcel!)
    if 1556 <= X <= 2200 and 1850 <= Y <= 2920:
        w = max(0.0, min(1.0, (X - 1556.0) / 550.0))
        z_bank = -85.0 * (1.0 - w) + z * w
        z = max(z, z_bank)
    # 2. Excavated ramp north of 3.00 m NE basement port (X=1221..1521, Y=2890..3850)
    if mode == "west_drive":
        # Diagonal ramp sweeping NW toward east-trumpet of existing driveway (X=850..1200 at Y=3750)
        if 2890 <= Y <= 3850:
            t = (Y - 2890.0) / 960.0
            xc_ramp = 1370.0 * (1.0 - t) + 920.0 * t
            hw_ramp = 185.0
            if abs(X - xc_ramp) <= hw_ramp:
                return Z_KJ * (1.0 - t) + (-45.0) * t
            elif abs(X - xc_ramp) <= hw_ramp + 180.0:
                w = (abs(X - xc_ramp) - hw_ramp) / 180.0
                zr = Z_KJ * (1.0 - t) + (-45.0) * t
                return w * z + (1.0 - w) * zr
    else:
        # Moved driveway EAST of lamppost: 0° straight ramp from Myrteveien (X=1200..1540, Y=2890..3850)!
        if 2890 <= Y <= 3850:
            t = (Y - 2890.0) / 960.0
            if 1200 <= X <= 1550:
                return Z_KJ * (1.0 - t) + (-72.0) * t
            elif 1020 <= X < 1200:
                w = (1200.0 - X) / 180.0
                zr = Z_KJ * (1.0 - t) + (-72.0) * t
                return w * z + (1.0 - w) * zr
            elif 1550 < X <= 1750:
                w = (X - 1550.0) / 200.0
                zr = Z_KJ * (1.0 - t) + (-72.0) * t
                return w * z + (1.0 - w) * zr
    return z

def is_gravel_surface(X, Y, mode):
    if Y >= 3840:
        return "road"
    if mode == "west_drive":
        # Existing driveway west of lamppost (X=200..700, Y=2890..3840) + diagonal ramp to NE port!
        if 200 <= X <= 720 and 2400 <= Y < 3840:
            return "drive"
        if 2890 <= Y < 3840:
            t = (Y - 2890.0) / 960.0
            xc_ramp = 1370.0 * (1.0 - t) + 920.0 * t
            if abs(X - xc_ramp) <= 185.0:
                return "ramp"
    else:
        # Moved driveway EAST of lamppost (X=780..1540 at Y=3550..3840, splitting Y-shape 3 m inside!):
        # Straight east branch -> NE basement port (X=1200..1540, Y=2890..3840)
        if 1200 <= X <= 1545 and 2890 <= Y < 3840:
            return "ramp"
        # West branch curving SW past garage NW corner (866, 2890) up to tunet!
        if 2500 <= Y < 3840:
            t = max(0.0, min(1.0, (Y - 2500.0) / 1340.0))
            xc_w = 450.0 * (1.0 - t) + 1060.0 * t
            if abs(X - xc_w) <= 210.0 and not (X < 760 and Y > 3200):
                return "drive"
    return "grass"

def add_kors_east(sc, x_w, y1, y2, z1, z2, single=False, layer=5.0):
    sc.add_poly([(x_w + 0.6, y1, z1), (x_w + 0.6, y2, z1), (x_w + 0.6, y2, z2), (x_w + 0.6, y1, z2)],
                "#ffffff", stroke="#334155", sw=1.3, layer=layer, auto_shade=False)
    sc.add_poly([(x_w + 1.0, y1 + 8, z1 + 8), (x_w + 1.0, y2 - 8, z1 + 8),
                 (x_w + 1.0, y2 - 8, z2 - 8), (x_w + 1.0, y1 + 8, z2 - 8)],
                "#64748b", stroke="#1e293b", sw=1.1, layer=layer + 0.05, auto_shade=False)
    zm = z1 + (z2 - z1) * 0.65
    sc.add_line((x_w + 1.3, y1 + 8, zm), (x_w + 1.3, y2 - 8, zm), stroke="#ffffff", sw=2.0, layer=layer + 0.1)
    if not single:
        ym = 0.5 * (y1 + y2)
        sc.add_line((x_w + 1.3, ym, z1 + 8), (x_w + 1.3, ym, z2 - 8), stroke="#ffffff", sw=2.0, layer=layer + 0.1)

def add_garage_door_north(sc, y_w, x1, x2, z1, z2, layer=5.0):
    sc.add_poly([(x1, y_w + 0.8, z1), (x2, y_w + 0.8, z1), (x2, y_w + 0.8, z2), (x1, y_w + 0.8, z2)],
                "#f8fafc", stroke="#1e293b", sw=1.8, layer=layer, auto_shade=False)
    for k in range(1, 4):
        zk = z1 + (z2 - z1) * (k / 4.0)
        sc.add_line((x1 + 4, y_w + 1.2, zk), (x2 - 4, y_w + 1.2, zk), stroke="#94a3b8", sw=1.2, layer=layer + 0.05)

def add_hedge_box(sc, x1, x2, y1, y2, z_bot, h, layer=5.8):
    """Low lush green privacy hedge screening the cut north ramp from Myrteveien!"""
    z_top = z_bot + h
    sc.add_poly([(x1, y2, z_bot), (x2, y2, z_bot), (x2, y2, z_top), (x1, y2, z_top)], "#15803d", stroke="#14532d", sw=1.1, layer=layer)
    sc.add_poly([(x2, y1, z_bot), (x2, y2, z_bot), (x2, y2, z_top), (x2, y1, z_top)], "#166534", stroke="#14532d", sw=1.1, layer=layer)
    sc.add_poly([(x1, y1, z_top), (x2, y1, z_top), (x2, y2, z_top), (x1, y2, z_top)], "#22c55e", stroke="#15803d", sw=1.1, layer=layer + 0.05)

def add_lamppost(sc, x, y, z_ground, layer=8.2):
    """Existing wooden/metal lamppost along Myrteveien (kept untouched!)."""
    sc.add_line((x, y, z_ground), (x, y, z_ground + 520), stroke="#334155", sw=4.2, layer=layer)
    sc.add_line((x, y, z_ground + 515), (x, y + 60, z_ground + 545), stroke="#334155", sw=3.0, layer=layer)
    sc.add_poly([(x - 16, y + 50, z_ground + 540), (x + 16, y + 50, z_ground + 540),
                 (x + 16, y + 75, z_ground + 550), (x - 16, y + 75, z_ground + 550)],
                "#facc15", stroke="#854d0e", sw=1.2, layer=layer + 0.1, auto_shade=False)

def build_panel(mode: str, PW=1160, PH=840):
    # Slightly wider NE angle so we see Myrteveien, lamppost, ramp, garage north+east, east-bank hiding basement, AND house behind!
    cam = m3.Camera3D(
        pos=(2880.0, 4460.0, 430.0),
        target=(1060.0, 2320.0, 140.0),
        fov_deg=48.0,
        cx=PW * 0.50,
        cy=PH * 0.52,
        width=PW,
    )
    sc = m3.Scene3D(cam)
    sc.sun = (0.65, 0.52, 0.56)

    # 1. Real DTM1 terrain mesh
    STEP = 160.0
    gx_vals = list(range(200, 3081, int(STEP)))
    gy_vals = list(range(600, 4121, int(STEP)))
    for iy in range(len(gy_vals) - 1):
        for ix in range(len(gx_vals) - 1):
            x0, x1 = gx_vals[ix], gx_vals[ix + 1]
            y0, y1 = gy_vals[iy], gy_vals[iy + 1]
            xc, yc = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            if GX1 + 10 <= xc <= GX2 - 10 and GY1 + 10 <= yc <= GY2 - 10:
                continue
            p00 = (x0, y0, graded_z(x0, y0, mode))
            p10 = (x1, y0, graded_z(x1, y0, mode))
            p11 = (x1, y1, graded_z(x1, y1, mode))
            p01 = (x0, y1, graded_z(x0, y1, mode))
            kind = is_gravel_surface(xc, yc, mode)
            if kind == "road":
                col, stk = "#94a3b8", "#64748b"
            elif kind == "ramp":
                col, stk = "#fed7aa", "#fb923c"
            elif kind == "drive":
                col, stk = "#e7e5e4", "#a8a29e"
            else:
                zc = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
                col = "#86efac" if zc > -80 else ("#9ae6b4" if zc > -150 else "#bbf7d0")
                stk = "#6ee7b7"
            sc.add_poly([p00, p10, p11, p01], col, stroke=stk, sw=0.35, layer=-2.0, auto_shade=False)

    # 2. Main house Myrteveien 6 in background (exact 4.07 m gap south!)
    m3.add_main_house_shell(sc, "no")
    m3.add_main_roof(sc, "no")
    m3.add_chimney(sc, "no", layer=1.9)
    sc.items = [
        (0.2 + lyr * 0.16 if lyr > -1.0 else lyr, depth, s)
        for (lyr, depth, s) in sc.items
    ]

    # 3. Half-buried East wall & North wall basement concrete (clipped to real graded terrain!)
    # East wall: earth banked up to Z = -85 cm along entire east facade (hides bottom 1.15 m of basement toward future NØ parcel!)
    e_bot = [(GX2, GY1, -85.0), (GX2, GY2, -85.0)]
    sc.add_poly(e_bot + [(GX2, GY2, Z_1F), (GX2, GY1, Z_1F)], "#64748b", stroke="#1e293b", sw=1.7, layer=4.2)

    # North wall: open down to Z_KJ (-200 cm) across 3.00 m NE port (X=1200..1556), earth-banked up to -25 cm on west half (X=866..1200)!
    n_bot = [(GX1, GY2, -25.0), (1195.0, GY2, -25.0), (1200.0, GY2, Z_KJ), (GX2, GY2, Z_KJ)]
    sc.add_poly(n_bot + [(GX2, GY2, Z_1F), (GX1, GY2, Z_1F)], "#78716c", stroke="#1e293b", sw=1.7, layer=4.2)

    # Natural stone retaining cheek walls flanking the cut north ramp
    if mode == "west_drive":
        # West stone cheek wall curving NW from X=1200 -> X=780
        sc.add_poly([(1200, GY2, Z_KJ), (840, 3680, -55), (840, 3680, -20), (1200, GY2, -25)],
                    "#a8a29e", stroke="#44403c", sw=1.4, layer=4.35)
        # East low stone cheek wall sloping from NØ corner (1556, 2890) -> north
        sc.add_poly([(1556, GY2, Z_KJ), (1556, 3360, -135), (1556, 3360, -90), (1556, GY2, -85)],
                    "#a8a29e", stroke="#44403c", sw=1.4, layer=4.35)
        # Green privacy hedge along Myrteveien hiding the ramp & basement port from the street!
        add_hedge_box(sc, 1180, 1780, 3660, 3760, -70, 125, layer=7.9)
    else:
        # Straight east-of-lamppost ramp cheeks (0° straight trailer run!)
        sc.add_poly([(1200, GY2, Z_KJ), (1200, 3720, -72), (1200, 3720, -45), (1200, GY2, -25)],
                    "#a8a29e", stroke="#44403c", sw=1.4, layer=4.35)
        sc.add_poly([(1556, GY2, Z_KJ), (1556, 3620, -90), (1556, 3620, -75), (1556, GY2, -85)],
                    "#a8a29e", stroke="#44403c", sw=1.4, layer=4.35)
        # Lush new garden hedge where old driveway west of lamppost used to be!
        add_hedge_box(sc, 220, 680, 3660, 3760, -15, 130, layer=7.9)

    # 4. Garage 1. etg + knevegg white clapboard siding (Z_1F..Z_EAV)
    sc.add_poly([(GX2, GY1, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX2, GY1, Z_EAV)],
                "#ffffff", stroke="#0f172a", sw=1.9, layer=4.5)
    for sz in range(int(Z_1F) + 28, int(Z_EAV) - 6, 28):
        sc.add_line((GX2 + 0.4, GY1, sz), (GX2 + 0.4, GY2, sz), stroke="#cbd5e1", sw=0.6, layer=4.55, opacity=0.7)

    sc.add_poly([(GX1, GY2, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX1, GY2, Z_EAV)],
                "#f8fafc", stroke="#0f172a", sw=1.9, layer=4.5)
    for sz in range(int(Z_1F) + 28, int(Z_EAV) - 6, 28):
        sc.add_line((GX1, GY2 + 0.4, sz), (GX2, GY2 + 0.4, sz), stroke="#cbd5e1", sw=0.6, layer=4.55, opacity=0.7)

    # Windows (1F + high-set discreet basement windows above the half-buried east lawn bank!)
    m3.add_kors_north(sc, GY2, GX1 + 140, GX1 + 260, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    m3.add_kors_north(sc, GY2, GX1 + 410, GX1 + 530, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    add_kors_east(sc, GX2, 2230, 2350, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    add_kors_east(sc, GX2, 1960, 2060, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    # Discreet high-set basement windows above the -85 cm green lawn bank (Z = -60..+15 = 75 cm tall!)
    add_kors_east(sc, GX2, 2310, 2430, -60, 15, single=False, layer=5.2)
    add_kors_east(sc, GX2, 1960, 2060, -60, 15, single=False, layer=5.2)

    # RECOMMENDED 3.00 x 2.15 m WIDE TRAILER BASEMENT PORT ON NORTH GABLE NE (X=1221..1521, Z=Z_KJ..Z_KJ+215)!
    add_garage_door_north(sc, GY2, 1221, 1521, Z_KJ, Z_KJ + 215, layer=5.4)

    # 32.7° Roof + white north gable + loft window + Velux
    OV = 40.0
    t_r = math.tan(math.radians(32.7))
    z_ov = Z_EAV - OV * t_r
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX1 - OV, GY2 + OV, z_ov), (GX1 - OV, GY1 - OV, z_ov)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=6.0)
    sc.add_poly([(GX1, GY2, Z_EAV), (GX2, GY2, Z_EAV), (GMX, GY2, Z_RID)],
                "#f8fafc", stroke="#0f172a", sw=1.9, layer=6.5)
    for sz in range(int(Z_EAV) + 24, int(Z_RID) - 10, 26):
        frac = (sz - Z_EAV) / (Z_RID - Z_EAV)
        hw = 345.0 * (1.0 - frac) - 8.0
        if hw > 14:
            sc.add_line((GMX - hw, GY2 + 0.4, sz), (GMX + hw, GY2 + 0.4, sz), stroke="#cbd5e1", sw=0.6, layer=6.55, opacity=0.7)
    m3.add_kors_north(sc, GY2, GMX - 60, GMX + 60, Z_1F + 385, Z_1F + 495, single=False, layer=6.8)
    sc.add_line((GX1 - OV, GY2 + OV, z_ov), (GMX, GY2 + OV, Z_RID), stroke="#0f172a", sw=4.2, layer=7.6)
    sc.add_line((GX2 + OV, GY2 + OV, z_ov), (GMX, GY2 + OV, Z_RID), stroke="#0f172a", sw=4.2, layer=7.6)
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX2 + OV, GY2 + OV, z_ov), (GX2 + OV, GY1 - OV, z_ov)],
                "#1e293b", stroke="#0f172a", sw=2.0, layer=7.0)
    xa, xb = GMX + 95, GMX + 205
    za = Z_RID - (xa - GMX) * t_r + 3.0
    zb = Z_RID - (xb - GMX) * t_r + 3.0
    sc.add_poly([(xa, 2490, za), (xa, 2630, za), (xb, 2630, zb), (xb, 2490, zb)],
                "#7dd3fc", stroke="#0f172a", sw=1.5, layer=7.4, auto_shade=False)
    sc.add_line((GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID), stroke="#64748b", sw=2.0, layer=7.5)

    # Existing lamppost (reference point for West vs East driveway!)
    add_lamppost(sc, LP_X, LP_Y, raw_dtm(LP_X, LP_Y), layer=8.2)

    # Dashed red NØ parcel boundary line (+4.0 m east of garage -> X=1956!)
    sc.add_line((GX2 + 400, 1200, graded_z(GX2 + 400, 1200, mode) + 5),
                (GX2 + 400, 3840, graded_z(GX2 + 400, 3840, mode) + 5),
                stroke="#dc2626", sw=2.6, layer=8.0)

    return sc.render()


def main():
    W, H = 2400, 1080
    PW, PH = 1160, 840
    els_a = build_panel("west_drive", PW, PH)
    els_b = build_panel("east_drive", PW, PH)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#0f172a"/>',
        f'<rect x="0" y="0" width="{W}" height="82" fill="#0f172a"/>',
        f'<rect x="0" y="78" width="{W}" height="4" fill="#10b981"/>',
        f'<text x="32" y="38" font-size="24.5" font-weight="800" fill="#ffffff">3D GARASJE NORDØST (NØ) — ANBEFALT 3,0 m NORDGAVL-PORT &amp; SKJULT KJELLER (EKTE DTM1)</text>',
        f'<text x="32" y="65" font-size="14" font-weight="500" fill="#cbd5e1">1. etg +26,30 / Kjeller +23,70 • Halvt nedfylt østvegg mot rød NØ-fradelingsgrense (+4 m) • Gul stolpe = eksisterende lyktestolpe</text>',
        # Left panel: West of lamppost (recommended existing exit + diagonal ramp + screen hedge)
        '<g transform="translate(28, 102)">',
        f'<rect x="0" y="0" width="{PW}" height="46" rx="6" fill="#065f46"/>',
        f'<text x="18" y="29" font-size="15.5" font-weight="800" fill="#ffffff">ALT 1 (BEHOLD AVKJØRSEL VEST FOR STOLPE): Skrå 11–12 % henger-rampe + skjermende hekk mot vei</text>',
        '<g transform="translate(0, 48)">',
        f'<clipPath id="clipA"><rect x="0" y="0" width="{PW}" height="{PH}" rx="4"/></clipPath>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="#dbeafe" rx="4"/>',
        f'<g clip-path="url(#clipA)">{"".join(els_a)}</g>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="none" stroke="#10b981" stroke-width="2.5" rx="4"/>',
        '</g></g>',
        # Right panel: East of lamppost (moved driveway -> 0° straight trailer ramp + SW swing to tun + new west garden!)
        f'<g transform="translate({28 + PW + 24}, 102)">',
        f'<rect x="0" y="0" width="{PW}" height="46" rx="6" fill="#1d4ed8"/>',
        f'<text x="18" y="29" font-size="15.5" font-weight="800" fill="#ffffff">ALT 2 (FLYTT INNKJØRING ØST FOR STOLPE): 0° rett henger-rampe + SV-bue til tun + ny hage vest!</text>',
        '<g transform="translate(0, 48)">',
        f'<clipPath id="clipB"><rect x="0" y="0" width="{PW}" height="{PH}" rx="4"/></clipPath>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="#dbeafe" rx="4"/>',
        f'<g clip-path="url(#clipB)">{"".join(els_b)}</g>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="none" stroke="#3b82f6" stroke-width="2.5" rx="4"/>',
        '</g></g>',
        # Footer
        f'<text x="32" y="{H - 28}" font-size="13.5" font-weight="600" fill="#94a3b8">Rød linje = fremtidig NØ-tomtegrense (+4,0 m øst for garasje -> 0 m² berørt på NØ-tomt!). Begge løsninger gir kun 1 avkjørsel mot Myrteveien og skjuler kjelleren pent mot øst.</text>',
        '</svg>',
    ]

    svg_path = os.path.join(OUT_DIR, "studie_garasje_3d_nordost.svg")
    png_path = os.path.join(OUT_DIR, "studie_garasje_3d_nordost.png")
    with open(svg_path, "w") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", svg_path, "--export-type=png", f"--export-filename={png_path}", f"--export-width={W}"], check=True)
    print("Generated:", png_path)


if __name__ == "__main__":
    main()
