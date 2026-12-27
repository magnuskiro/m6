#!/usr/bin/env python3
"""
Masterplan NØ (oppdatert etter Magnus' skisse!):
  - M6 Garasje 6,90 × 9,90 m (1. etg +26,30 / Kjeller +23,70 NN2000)
  - 3,00 × 2,15 m kjellerport på NORDGAVLEN (NØ-hjørnet) -> hele 9,9 m østvegg forblir rolig og halvt skjult i gresskråning!
  - BLÅ skrå NØ-utkjøring (+3,8 %!) rett ut fra M6 nordgavl-port mellom kotene til FELLES AVKJØRSEL NØ (+24,21 m)!
  - RØD delvis nedsenket sokkelgarasje i nordenden av ny sokkelbolig på NØ-tomten (~650-700 m²):
      * Sokkel/garasje på +23,70 m -> rett på blå felles avkjørsel + trinnfri utgang til lav østplen (+23,4 -> +22,7 m)!
      * 1. etg på +26,40 m -> perfekt i nivå med M6-garasjen (+26,30 m) + maksimal uforstyrret sørhage!

Utdata:
  - assets/images/drawings/studie_garasje_felles_utkjoring_no.svg
  - assets/images/drawings/studie_garasje_felles_utkjoring_no.png
"""

import base64
import io
import json
import math
import os
import subprocess
import sys
from PIL import Image

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_3d_konsolidering as m3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
BASE_PNG = os.path.join(OUT_DIR, "vestfoldkart_base_1_500.png")
CACHE_DTM_NE = "/tmp/m6_dtm1_ne_garage_v1.json"

with open(CACHE_DTM_NE) as f:
    grid_z = json.load(f)

BASE_PPM = 23.62205
ANG = 17.9
RAD = math.radians(ANG)
C, S = math.cos(RAD), math.sin(RAD)
HCX, HCY = 883.39, 976.00
RCX = HCX * C - HCY * S
RCY = HCX * S + HCY * C

CROP_X0, CROP_Y0 = 190, 20
CROP_X1, CROP_Y1 = 1650, 1340
CROP_W, CROP_H = CROP_X1 - CROP_X0, CROP_Y1 - CROP_Y0

W, H = 2400, 1520
MAP_OX, MAP_OY = 36, 114
MAP_W, MAP_H = 1360, 1230
SCALE = MAP_W / float(CROP_W)
PPM = BASE_PPM * SCALE

RX, RW = 1424, 940


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def house_to_base_px(xm, ym):
    rx = RCX + xm * BASE_PPM
    ry = RCY + ym * BASE_PPM
    return (rx * C + ry * S, -rx * S + ry * C)


def hpt(xm, ym):
    bx, by = house_to_base_px(xm, ym)
    return (MAP_OX + (bx - CROP_X0) * SCALE, MAP_OY + (by - CROP_Y0) * SCALE)


def poly_pts(pts):
    return " ".join(f"{hpt(x, y)[0]:.1f},{hpt(x, y)[1]:.1f}" for x, y in pts)


def path_pts(pts):
    p0 = hpt(*pts[0])
    out = [f"M {p0[0]:.1f} {p0[1]:.1f}"]
    for x, y in pts[1:]:
        px, py = hpt(x, y)
        out.append(f"L {px:.1f} {py:.1f}")
    return " ".join(out)


def rect_m(x1, y1, x2, y2):
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def pill(els, xm, ym, text, bg="#ffffff", fg="#0f172a", stroke="#334155", dx=0, dy=0, sz=10.5):
    px, py = hpt(xm, ym)
    px += dx
    py += dy
    bw = max(62, len(text) * (sz * 0.62) + 16)
    els.append(f'<rect x="{px-bw/2:.1f}" y="{py-11:.1f}" width="{bw:.1f}" height="22" rx="5" fill="{bg}" fill-opacity="0.96" stroke="{stroke}" stroke-width="1.5"/>')
    els.append(f'<text x="{px:.1f}" y="{py+3.5:.1f}" text-anchor="middle" font-size="{sz}" font-weight="800" fill="{fg}">{esc(text)}</text>')


# ==============================================================================
# PANEL 2 (TOP-RIGHT): 3D MODEL FROM NØ SHOWING M6 GARAGE + BLUE SHARED ROAD + RED NØ SOKKELBOLIG!
# ==============================================================================
Z_REF = 25.70
XS = list(range(200, 3201, 200))
YS = list(range(600, 4201, 200))
GX1, GX2 = 866.0, 1556.0     # M6 Garage 6.9 x 9.9 m
GY1, GY2 = 1900.0, 2890.0
GMX = 0.5 * (GX1 + GX2)
Z_KJ = -200.0   # +23.70 NN2000
Z_1F = 60.0     # +26.30 NN2000
Z_EAV = Z_1F + 345.0
Z_RID = Z_EAV + 345.0 * math.tan(math.radians(32.7))

# NØ Sokkelbolig + integrated north basement garage (in House CAD coords cm):
# M6 garage east wall GX2 = 1556 -> Parcel boundary (+1.0 m) = 1656 -> NØ house west wall (+4.0 m) = 2056!
# Total building-to-building clearance = 5.0 m (EI30 on M6 garage east wall; 0 disp for NØ house!).
NX1, NX2 = 2056.0, 2856.0
NY1, NY2 = 1350.0, 2820.0   # north end (2250..2820) = integrated double sokkelgarasje; south end (1350..2250) = living + south garden!
NMX = 0.5 * (NX1 + NX2)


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


def blue_center_x(Y):
    """Centerline of Magnus' BLUE diagonal shared NE road: M6 north-gable port (1380, 2890) -> Myrteveien (2340, 3860)."""
    t = max(0.0, min(1.0, (Y - 2890.0) / 970.0))
    return 1380.0 * (1.0 - t) + 2340.0 * t


def graded_z_sketch(X, Y):
    z = raw_dtm(X, Y)
    # 1. Half-buried green lawn along ENTIRE 9.9 m east wall of M6 garage (hiding basement toward NØ!)
    if 1556 <= X <= 2080 and 1850 <= Y <= 2900:
        w = max(0.0, min(1.0, (X - 1556.0) / 480.0))
        z = max(z, -85.0 * (1.0 - w) + z * w)
    # 2. Gentle +3.8 % BLUE shared diagonal exit from M6 north-gable port (1380, 2890, Z=-200) -> Myrteveien (2340, 3860, Z=-149)!
    if 2850 <= Y <= 3900:
        t = max(0.0, min(1.0, (Y - 2890.0) / 970.0))
        xc = blue_center_x(Y)
        z_blue = Z_KJ * (1.0 - t) + (-149.0) * t
        d = max(0.0, abs(X - xc) - 210.0)
        # Also widen gently at Y=2890..3150 for NØ red sokkelgarasje branch (X=2050..2550)!
        if 2820 <= Y <= 3350 and 1900 <= X <= 2600:
            d = min(d, max(0.0, abs(X - 2280.0) - 220.0))
        if d < 240.0:
            w = d / 240.0
            z = w * z + (1.0 - w) * z_blue
    return z


def add_kors_east(sc, x_w, y1, y2, z1, z2, layer=5.0):
    sc.add_poly([(x_w + 0.6, y1, z1), (x_w + 0.6, y2, z1), (x_w + 0.6, y2, z2), (x_w + 0.6, y1, z2)],
                "#ffffff", stroke="#334155", sw=1.1, layer=layer, auto_shade=False)
    sc.add_poly([(x_w + 1.0, y1 + 8, z1 + 8), (x_w + 1.0, y2 - 8, z1 + 8),
                 (x_w + 1.0, y2 - 8, z2 - 8), (x_w + 1.0, y1 + 8, z2 - 8)],
                "#64748b", stroke="#1e293b", sw=0.9, layer=layer + 0.05, auto_shade=False)
    zm = z1 + (z2 - z1) * 0.65
    ym = 0.5 * (y1 + y2)
    sc.add_line((x_w + 1.3, y1 + 8, zm), (x_w + 1.3, y2 - 8, zm), stroke="#ffffff", sw=1.6, layer=layer + 0.1)
    sc.add_line((x_w + 1.3, ym, z1 + 8), (x_w + 1.3, ym, z2 - 8), stroke="#ffffff", sw=1.6, layer=layer + 0.1)


def build_3d_neighborhood(PW=RW, PH=560):
    # Elevated NE overview showing Myrteveien + BLUE shared diagonal road (foreground), RED NØ sokkelbolig (left), M6 garage (right), M6 house (back-right)!
    cam = m3.Camera3D(
        pos=(3150.0, 5750.0, 1320.0),
        target=(1820.0, 2760.0, -10.0),
        fov_deg=48.0,
        cx=PW * 0.50,
        cy=PH * 0.50,
        width=PW,
    )
    sc = m3.Scene3D(cam)
    sc.sun = (0.65, 0.52, 0.56)

    STEP = 160.0
    gx_vals = list(range(200, 3081, int(STEP)))
    gy_vals = list(range(600, 4121, int(STEP)))
    for iy in range(len(gy_vals) - 1):
        for ix in range(len(gx_vals) - 1):
            x0, x1 = gx_vals[ix], gx_vals[ix + 1]
            y0, y1 = gy_vals[iy], gy_vals[iy + 1]
            xc, yc = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            if (GX1 + 10 <= xc <= GX2 - 10 and GY1 + 10 <= yc <= GY2 - 10) or (NX1 + 10 <= xc <= NX2 - 10 and NY1 + 10 <= yc <= NY2 - 10):
                continue
            p00 = (x0, y0, graded_z_sketch(x0, y0))
            p10 = (x1, y0, graded_z_sketch(x1, y0))
            p11 = (x1, y1, graded_z_sketch(x1, y1))
            p01 = (x0, y1, graded_z_sketch(x0, y1))
            if yc >= 3840:
                col, stk = "#94a3b8", "#64748b"
            else:
                in_blue = (2880 <= yc < 3840 and abs(xc - blue_center_x(yc)) <= 215.0)
                in_red_apron = (2820 <= yc <= 3380 and 1950 <= xc <= 2580)
                if in_blue or in_red_apron:
                    col, stk = "#bfdbfe", "#3b82f6"
                else:
                    zc = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
                    col = "#86efac" if zc > -80 else ("#9ae6b4" if zc > -150 else "#bbf7d0")
                    stk = "#6ee7b7"
            sc.add_poly([p00, p10, p11, p01], col, stroke=stk, sw=0.35, layer=-2.0, auto_shade=False)

    # 1. Background M6 House
    m3.add_main_house_shell(sc, "no")
    m3.add_main_roof(sc, "no")
    m3.add_chimney(sc, "no", layer=1.9)
    sc.items = [(0.2 + lyr * 0.14 if lyr > -1.0 else lyr, depth, s) for (lyr, depth, s) in sc.items]

    # 2. M6 GARAGE (6.9 x 9.9 m, layers 4..6.9):
    #    - 3.00 x 2.15 m NORTH-GABLE NE PORT (X=1221..1521, Y=2890)
    #    - ENTIRE 9.9 m EAST WALL HALF-BURIED IN GREEN SLOPE (-85 cm) -> completely hidden toward NØ parcel!
    sc.add_poly([(GX2, GY1, -85.0), (GX2, GY2, -85.0), (GX2, GY2, Z_1F), (GX2, GY1, Z_1F)],
                "#64748b", stroke="#1e293b", sw=1.5, layer=4.2)
    sc.add_poly([(GX1, GY2, -25.0), (1195.0, GY2, -25.0), (1200.0, GY2, Z_KJ), (GX2, GY2, Z_KJ),
                 (GX2, GY2, Z_1F), (GX1, GY2, Z_1F)], "#78716c", stroke="#1e293b", sw=1.5, layer=4.2)
    # 3.0 m North-gable port
    sc.add_poly([(1221, GY2 + 0.8, Z_KJ), (1521, GY2 + 0.8, Z_KJ), (1521, GY2 + 0.8, Z_KJ + 215), (1221, GY2 + 0.8, Z_KJ + 215)],
                "#f8fafc", stroke="#1e293b", sw=1.6, layer=4.7, auto_shade=False)
    for k in range(1, 4):
        zk = Z_KJ + 215.0 * (k / 4.0)
        sc.add_line((1226, GY2 + 1.2, zk), (1516, GY2 + 1.2, zk), stroke="#94a3b8", sw=1.0, layer=4.75)
    # Low natural stone cheek west of diagonal ramp
    sc.add_poly([(1200, GY2, Z_KJ), (1950, 3760, -145), (1950, 3760, -90), (1200, GY2, -25)],
                "#a8a29e", stroke="#44403c", sw=1.2, layer=4.3)
    # White 1F walls + windows
    sc.add_poly([(GX2, GY1, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX2, GY1, Z_EAV)],
                "#ffffff", stroke="#0f172a", sw=1.7, layer=4.5)
    sc.add_poly([(GX1, GY2, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX1, GY2, Z_EAV)],
                "#f8fafc", stroke="#0f172a", sw=1.7, layer=4.5)
    m3.add_kors_north(sc, GY2, GX1 + 140, GX1 + 260, Z_1F + 90, Z_1F + 230, single=False, layer=5.0)
    m3.add_kors_north(sc, GY2, GX1 + 410, GX1 + 530, Z_1F + 90, Z_1F + 230, single=False, layer=5.0)
    add_kors_east(sc, GX2, 2230, 2350, Z_1F + 90, Z_1F + 230, layer=5.0)
    add_kors_east(sc, GX2, 1960, 2060, Z_1F + 90, Z_1F + 230, layer=5.0)
    add_kors_east(sc, GX2, 2290, 2410, -60, 15, layer=5.0)
    # Roof M6 Garage
    OV = 38.0
    t_r = math.tan(math.radians(32.7))
    z_ov = Z_EAV - OV * t_r
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX1 - OV, GY2 + OV, z_ov), (GX1 - OV, GY1 - OV, z_ov)], "#1e293b", stroke="#0f172a", sw=1.5, layer=5.5)
    sc.add_poly([(GX1, GY2, Z_EAV), (GX2, GY2, Z_EAV), (GMX, GY2, Z_RID)], "#f8fafc", stroke="#0f172a", sw=1.7, layer=5.8)
    m3.add_kors_north(sc, GY2, GMX - 55, GMX + 55, Z_1F + 385, Z_1F + 490, single=False, layer=6.0)
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX2 + OV, GY2 + OV, z_ov), (GX2 + OV, GY1 - OV, z_ov)], "#1e293b", stroke="#0f172a", sw=1.8, layer=6.3)

    # 3. NEW NØ SOKKELBOLIG WITH INTEGRATED SEMI-SUNKEN GARAGE IN NORTH END (RED MASSING, layers 7..9!):
    #    - Sokkel/garage floor = Z_KJ (-200 cm -> +23.70 NN2000), exposed fully on EAST toward low east lawn (+23.4..+22.7)!
    #    - 1. etg = Z_1F + 10 (+70 cm -> +26.40 NN2000 — level with M6 garage 1. etg +26.30!!), eaves +360, ridge +565!
    NZ_1F = 70.0
    NZ_EAV = NZ_1F + 290.0
    NZ_RID = NZ_EAV + 310.0 * t_r
    # Sokkel walls (west facing M6 + north facing shared road + east facing low east lawn!)
    sc.add_poly([(NX1, NY1, -135.0), (NX1, NY2, Z_KJ), (NX1, NY2, NZ_1F), (NX1, NY1, NZ_1F)],
                "#94a3b8", stroke="#7f1d1d", sw=1.4, layer=7.1)
    sc.add_poly([(NX1, NY2, Z_KJ), (NX2, NY2, Z_KJ), (NX2, NY2, NZ_1F), (NX1, NY2, NZ_1F)],
                "#cbd5e1", stroke="#991b1b", sw=1.6, layer=7.2)
    sc.add_poly([(NX2, NY1, -240.0), (NX2, NY2, Z_KJ), (NX2, NY2, NZ_1F), (NX2, NY1, NZ_1F)],
                "#cbd5e1", stroke="#991b1b", sw=1.6, layer=7.2)
    # Integrated double garage door on NORTH face of NØ sokkelbolig (opening right onto BLUE shared road!)
    sc.add_poly([(NX1 + 55, NY2 + 1.0, Z_KJ), (NX2 - 55, NY2 + 1.0, Z_KJ),
                 (NX2 - 55, NY2 + 1.0, Z_KJ + 215), (NX1 + 55, NY2 + 1.0, Z_KJ + 215)],
                "#fee2e2", stroke="#dc2626", sw=2.0, layer=7.4, auto_shade=False)
    # Walk-out patio door & windows on EAST sokkel face toward low east lawn (+22.7 m!)
    add_kors_east(sc, NX2, 1650, 1850, Z_KJ + 5, Z_KJ + 215, layer=7.4)
    add_kors_east(sc, NX2, 2000, 2140, Z_KJ + 90, Z_KJ + 215, layer=7.4)
    # 1. etg upper living volume (soft warm cream/red-outline ghosting so it clearly reads as future neighbor concept!)
    sc.add_poly([(NX1, NY1, NZ_1F), (NX1, NY2, NZ_1F), (NX1, NY2, NZ_EAV), (NX1, NY1, NZ_EAV)],
                "#fef3c7", stroke="#b91c1c", sw=1.6, layer=7.5)
    sc.add_poly([(NX1, NY2, NZ_1F), (NX2, NY2, NZ_1F), (NX2, NY2, NZ_EAV), (NX1, NY2, NZ_EAV)],
                "#fffbeb", stroke="#b91c1c", sw=1.6, layer=7.5)
    sc.add_poly([(NX2, NY1, NZ_1F), (NX2, NY2, NZ_1F), (NX2, NY2, NZ_EAV), (NX2, NY1, NZ_EAV)],
                "#fffbeb", stroke="#b91c1c", sw=1.6, layer=7.5)
    # 1F windows on NØ sokkelbolig
    m3.add_kors_north(sc, NY2, NX1 + 110, NX1 + 240, NZ_1F + 90, NZ_1F + 220, single=False, layer=7.7)
    m3.add_kors_north(sc, NY2, NX2 - 240, NX2 - 110, NZ_1F + 90, NZ_1F + 220, single=False, layer=7.7)
    add_kors_east(sc, NX2, 1650, 1850, NZ_1F + 90, NZ_1F + 225, layer=7.7)
    add_kors_east(sc, NX2, 2000, 2140, NZ_1F + 90, NZ_1F + 225, layer=7.7)
    # Roof on NØ sokkelbolig
    nz_ov = NZ_EAV - 35.0 * t_r
    sc.add_poly([(NMX, NY1 - 35, NZ_RID), (NMX, NY2 + 35, NZ_RID),
                 (NX1 - 35, NY2 + 35, nz_ov), (NX1 - 35, NY1 - 35, nz_ov)], "#475569", stroke="#1e293b", sw=1.5, layer=8.0)
    sc.add_poly([(NX1, NY2, NZ_EAV), (NX2, NY2, NZ_EAV), (NMX, NY2, NZ_RID)], "#fffbeb", stroke="#b91c1c", sw=1.6, layer=8.2)
    sc.add_poly([(NMX, NY1 - 35, NZ_RID), (NMX, NY2 + 35, NZ_RID),
                 (NX2 + 35, NY2 + 35, nz_ov), (NX2 + 35, NY1 - 35, nz_ov)], "#334155", stroke="#0f172a", sw=1.6, layer=8.4)

    # Red parcel boundary line (+1.0 m east of M6 garage -> X=1656; +4.0 m west of NØ house -> X=2056!), draped cleanly on terrain BELOW buildings!
    for y_seg in range(1200, 3800, 200):
        sc.add_line((GX2 + 100, y_seg, graded_z_sketch(GX2 + 100, y_seg) + 5),
                    (GX2 + 100, y_seg + 200, graded_z_sketch(GX2 + 100, y_seg + 200) + 5),
                    stroke="#dc2626", sw=2.6, layer=-1.4)

    out = sc.render()
    # Crisp 3D callout pills projected onto key elements
    def pill3d(pt3, text, bg, fg, stroke, dx=0, dy=0):
        pr = cam.project(pt3)
        if not pr:
            return
        px, py = pr[0] + dx, pr[1] + dy
        bw = max(84, len(text) * 6.5 + 16)
        out.append(f'<rect x="{px-bw/2:.1f}" y="{py-10:.1f}" width="{bw:.1f}" height="20" rx="5" fill="{bg}" fill-opacity="0.95" stroke="{stroke}" stroke-width="1.4"/>')
        out.append(f'<text x="{px:.1f}" y="{py+3.5:.1f}" text-anchor="middle" font-size="10.2" font-weight="800" fill="{fg}">{esc(text)}</text>')

    pill3d((2450, 2050, NZ_RID + 95), "RØD NØ-SOKKELBOLIG (4,0 m fra grense)", "#fef2f2", "#991b1b", "#dc2626", dx=-10, dy=-8)
    pill3d((1210, 2400, Z_RID + 95), "M6 GARASJE (1,0 m fra grense)", "#eef2ff", "#1e1b4b", "#3730a3", dx=86, dy=26)
    pill3d((1950, 3550, -160), "BLÅ FELLESVEI (+3,8 %)", "#dbeafe", "#1e3a8a", "#2563eb", dx=-10, dy=0)
    pill3d((2080, 3920, -149), "MYRTEVEIEN (+24,21)", "#f1f5f9", "#334155", "#64748b", dx=24, dy=-16)
    return out


def build_profile_panel(ox, oy, pw, ph):
    """Panel 3 (Nederst høyre): Ekte DTM1 tverr- & lengdeharmoni (M6 Garasje + Blå +3,8% vei + NØ Sokkelbolig!)."""
    els = []
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="{ph}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="42" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{ox}" y="{oy+32}" width="{pw}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{ox+16}" y="{oy+27}" font-size="14.2" font-weight="800" fill="#ffffff">{esc("TVERRSNITT VEST → ØST: M6 GARASJE + NØ SOKKELBOLIG I SKRÅNINGEN (EKTE DTM1)")}</text>')

    gx0, gy0, gw, gh = ox + 66, oy + 62, pw - 92, 224
    els.append(f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>')

    # Cross-section X_plot from 25 m (tun) -> 52 m (east boundary), Z from 22.0 -> 32.0 m
    def px(xp): return gx0 + ((xp - 25.0) / 27.0) * gw
    def pz(zm): return gy0 + gh - ((zm - 22.0) / 10.0) * gh

    for zv in [22.0, 24.0, 26.0, 28.0, 30.0, 32.0]:
        yy = pz(zv)
        els.append(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-width="1.0"/>')
        els.append(f'<text x="{gx0-8}" y="{yy+4:.1f}" text-anchor="end" font-size="10.0" font-weight="700" fill="#475569">+{zv:.0f}</text>')

    # Real DTM1 terrain sloping W -> E across M6 garage -> boundary -> NØ sokkelbolig -> east lawn (+22.72 m!)
    dtm_pts = [(25.0, 25.8), (26.7, 25.4), (33.6, 24.7), (37.6, 24.3), (41.0, 24.19), (48.0, 23.43), (50.5, 22.72), (52.0, 22.50)]
    t_poly = [(25.0, 22.0)] + dtm_pts + [(52.0, 22.0)]
    els.append(f'<polygon points="{" ".join(f"{px(x):.1f},{pz(z):.1f}" for x, z in t_poly)}" fill="#dcfce7" fill-opacity="0.72" stroke="none"/>')
    els.append(f'<polyline points="{" ".join(f"{px(x):.1f},{pz(z):.1f}" for x, z in dtm_pts)}" fill="none" stroke="#15803d" stroke-width="2.2" stroke-dasharray="6,4"/>')

    # M6 Garage (xp = 26.7..33.6, kjeller +23.70, 1F +26.30, ridge +31.96)
    els.append(f'<rect x="{px(26.7):.1f}" y="{pz(26.3):.1f}" width="{px(33.6)-px(26.7):.1f}" height="{pz(23.7)-pz(26.3):.1f}" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>')
    els.append(f'<polygon points="{px(26.7):.1f},{pz(26.3):.1f} {px(33.6):.1f},{pz(26.3):.1f} {px(33.6):.1f},{pz(29.75):.1f} {px(30.15):.1f},{pz(31.96):.1f} {px(26.7):.1f},{pz(29.75):.1f}" fill="#e0e7ff" stroke="#3730a3" stroke-width="1.8"/>')
    els.append(f'<text x="{px(30.15):.1f}" y="{pz(28.0):.1f}" text-anchor="middle" font-size="10.0" font-weight="800" fill="#1e1b4b">M6 GARASJE</text>')
    els.append(f'<text x="{px(30.15):.1f}" y="{pz(26.7):.1f}" text-anchor="middle" font-size="9.0" font-weight="700" fill="#3730a3">1F +26,30</text>')
    els.append(f'<text x="{px(30.15):.1f}" y="{pz(24.7):.1f}" text-anchor="middle" font-size="9.0" font-weight="700" fill="#334155">Kj +23,70</text>')

    # Red boundary line at xp=34.6 (+1.0 m east of M6 garage 33.6; +4.0 m west of NØ house 38.6 -> 5.0 m total!)
    els.append(f'<line x1="{px(34.6):.1f}" y1="{gy0}" x2="{px(34.6):.1f}" y2="{gy0+gh}" stroke="#dc2626" stroke-width="2.0" stroke-dasharray="6,4"/>')
    els.append(f'<rect x="{px(34.6)-32:.1f}" y="{gy0+4}" width="64" height="16" rx="4" fill="#ffffff" stroke="#dc2626" stroke-width="1.2"/>')
    els.append(f'<text x="{px(34.6):.1f}" y="{gy0+15.5}" text-anchor="middle" font-size="9.0" font-weight="800" fill="#dc2626">Ny grense</text>')

    # Dimension arrows: 1,0 m (M6 garage -> boundary) + 4,0 m (boundary -> NØ house) = 5,0 m!
    y_dim = pz(30.4)
    els.append(f'<line x1="{px(33.6):.1f}" y1="{y_dim:.1f}" x2="{px(34.6):.1f}" y2="{y_dim:.1f}" stroke="#1e293b" stroke-width="1.4"/>')
    els.append(f'<text x="{px(34.1):.1f}" y="{y_dim-5:.1f}" text-anchor="middle" font-size="8.6" font-weight="800" fill="#1e293b">1m</text>')
    els.append(f'<line x1="{px(34.6):.1f}" y1="{y_dim:.1f}" x2="{px(38.6):.1f}" y2="{y_dim:.1f}" stroke="#dc2626" stroke-width="1.5"/>')
    els.append(f'<text x="{px(36.6):.1f}" y="{y_dim-5:.1f}" text-anchor="middle" font-size="9.0" font-weight="800" fill="#dc2626">4,0 m</text>')

    # NØ Sokkelbolig (xp = 38.6..46.6 -> 4.0 m from west boundary + ~4.8 m from east boundary; sokkel +23.70, 1F +26.40!)
    els.append(f'<rect x="{px(38.6):.1f}" y="{pz(26.4):.1f}" width="{px(46.6)-px(38.6):.1f}" height="{pz(23.7)-pz(26.4):.1f}" fill="#fee2e2" stroke="#dc2626" stroke-width="1.6"/>')
    els.append(f'<polygon points="{px(38.6):.1f},{pz(26.4):.1f} {px(46.6):.1f},{pz(26.4):.1f} {px(46.6):.1f},{pz(29.3):.1f} {px(42.6):.1f},{pz(31.6):.1f} {px(38.6):.1f},{pz(29.3):.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>')
    els.append(f'<text x="{px(42.6):.1f}" y="{pz(28.0):.1f}" text-anchor="middle" font-size="10.0" font-weight="800" fill="#92400e">NY SOKKELBOLIG (NØ)</text>')
    els.append(f'<text x="{px(42.6):.1f}" y="{pz(26.8):.1f}" text-anchor="middle" font-size="9.0" font-weight="700" fill="#b45309">1F +26,40 (lik M6!)</text>')
    els.append(f'<text x="{px(42.6):.1f}" y="{pz(24.7):.1f}" text-anchor="middle" font-size="9.0" font-weight="800" fill="#b91c1c">Sokkel/gar. +23,70</text>')

    # Horizontal dashed alignment line showing M6 garage 1F (+26.30) aligns seamlessly with NØ house 1F (+26.40)!
    els.append(f'<line x1="{px(26.7):.1f}" y1="{pz(26.35):.1f}" x2="{px(46.6):.1f}" y2="{pz(26.35):.1f}" stroke="#2563eb" stroke-width="1.4" stroke-dasharray="4,3"/>')
    # East lawn walkout callout
    els.append(f'<text x="{px(49.4):.1f}" y="{pz(24.4):.1f}" text-anchor="middle" font-size="9.2" font-weight="800" fill="#15803d">Trinnfri utgang</text>')
    els.append(f'<text x="{px(49.4):.1f}" y="{pz(23.5):.1f}" text-anchor="middle" font-size="9.0" font-weight="700" fill="#15803d">øst (+22,7–23,4)</text>')

    # Key advantages below section
    notes = [
        ("BLÅ", "#2563eb", "Felles diagonal NØ-vei (+3,8 %!):", "Rett skrått ut fra M6 nordgavl-port (+23,70) til Myrteveien (+24,21) over 13,5 m — paddeflatt m/ henger!"),
        ("RØD", "#dc2626", "Delvis nedsenket sokkelgarasje på NØ-tomt:", "Integrert i nordenden av ny sokkelbolig (+23,70) → 0 arealsløsing + maks solrik sørhage (~20 m dyp)!"),
        ("GRENSE", "#059669", "Riktig PBL § 29-4 (1,0 m garasje / 4,0 m hus = 5,0 m!):", "1,0 m fra M6-garasje (nabosamtykke + EI30 østvegg) + 4,0 m til NØ-hus (og >4 m øst) → NØ-tomt ~707 m²!"),
        ("HØYDE", "#475569", "Perfekt høydeharmoni + skjult M6-kjeller mot øst:", "Ny 1. etg (+26,40) flukter med M6 (+26,30), sokkel åpner mot østplenen, og M6 østvegg får rolig gressbakke!"),
        ("1 VEI", "#ea580c", "Kun 1 felles avkjørsel i NØ (tinglyst veirett):", "M6 hovedinnkjøring forblir urørt vest for lyktestolpen; blå NØ-vei ligger på NØ-tomten m/ veirett for M6!"),
    ]
    for i, (tag, col, k, v) in enumerate(notes):
        yy = oy + 324 + i * 52
        els.append(f'<rect x="{ox+18}" y="{yy-14}" width="54" height="22" rx="4" fill="{col}"/>')
        els.append(f'<text x="{ox+45}" y="{yy+1}" text-anchor="middle" font-size="9.6" font-weight="800" fill="#ffffff">{tag}</text>')
        els.append(f'<text x="{ox+84}" y="{yy}" font-size="12.0" font-weight="800" fill="#0f172a">{esc(k)}</text>')
        els.append(f'<text x="{ox+84}" y="{yy+16}" font-size="11.2" font-weight="500" fill="#475569">{esc(v)}</text>')

    return els


def main():
    im = Image.open(BASE_PNG).crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1))
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    b64_map = base64.b64encode(buf.getvalue()).decode("ascii")

    els = []
    els.append(f'<rect x="0" y="0" width="{W}" height="92" fill="#0f172a"/>')
    els.append(f'<rect x="0" y="86" width="{W}" height="6" fill="#2563eb"/>')
    els.append(f'<text x="36" y="42" font-size="27" font-weight="800" fill="#ffffff">{esc("MASTERPLAN NØ (MAGNUS-SKISSE): BLÅ FELLES NØ-UTKJØRING + RØD SOKKELBOLIG I SKRÅNINGEN")}</text>')
    els.append(f'<text x="36" y="72" font-size="14.8" font-weight="500" fill="#cbd5e1">{esc("M6 Nordgavl-port (+23,70) → +3,8 % blå felles avkjørsel (+24,21) • Rød nedsenket sokkelgarasje i nordenden av NØ-bolig • 1F på nivå med M6!")}</text>')

    # --- PANEL 1 (LEFT): SCALED MAP ON VESTFOLDKART ---
    els.append(f'<clipPath id="mapC"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="8"/></clipPath>')
    els.append('<g clip-path="url(#mapC)">')
    els.append(f'<image xlink:href="data:image/png;base64,{b64_map}" href="data:image/png;base64,{b64_map}" x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" opacity="0.88"/>')

    # 1. NØ Parcel: x = 12.23 .. 29.4 (1.0 m east of M6 garage wall x=11.23 -> 17.17 m wide, ~707 m²!)
    no_parcel = [(12.23, -33.2), (29.4, -33.2), (29.4, 8.0), (12.23, 8.0)]
    els.append(f'<polygon points="{poly_pts(no_parcel)}" fill="#fef3c7" fill-opacity="0.30" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="11,6"/>')

    # 2. Existing M6 Main Driveway (100 % UNTOUCHED west of lamppost!)
    drive_m6 = [
        (-7.0, -35.8), (6.0, -34.8), (2.2, -32.2), (1.8, -28.0), (4.33, -22.9),
        (4.33, -13.0), (9.5, -13.0), (9.5, -8.93), (4.33, -8.93), (4.33, -10.6),
        (-2.2, -10.6), (-3.7, -13.5), (-3.8, -18.2), (-5.0, -18.8), (-5.4, -22.8),
        (-4.6, -31.5), (-5.4, -33.8),
    ]
    els.append(f'<polygon points="{poly_pts(drive_m6)}" fill="#e2e8f0" fill-opacity="0.76" stroke="#475569" stroke-width="2.2"/>')

    # 3. MAGNUS' BLUE DIAGONAL SHARED NE CORRIDOR (+3.8 %!) from M6 North-Gable NE Port -> Myrteveien + Branch into RED NØ Sokkelgarasje!
    blue_road = [
        (7.7, -22.9),    # West edge of M6 3.0 m north-gable port
        (8.6, -26.2),    # Gentle diagonal NE curve!
        (13.2, -29.8),
        (17.0, -34.0),   # Shared exit west edge at Myrteveien (+24.21 m)
        (21.6, -34.0),   # Shared exit east edge at Myrteveien (4.5 m mouth!)
        (21.2, -28.2),   # Straight south branch into RED NØ sokkelgarasje!
        (21.8, -22.5),
        (16.23, -22.5),  # West edge of RED NØ sokkelgarasje (4.0 m from boundary!)
        (15.8, -25.8),
        (11.3, -22.9),   # East edge of M6 north-gable port
    ]
    els.append(f'<polygon points="{poly_pts(blue_road)}" fill="#93c5fd" fill-opacity="0.62" stroke="#1d4ed8" stroke-width="3.0"/>')

    # 4. ENTIRE 9.9 m EAST WALL OF M6 GARAGE -> QUIET HALF-BURIED GREEN LAWN BANK (1.0 m M6 + 4.0 m NØ = 5.0 m green corridor!)
    e_bank = [(11.23, -22.9), (16.1, -22.9), (16.1, -13.0), (11.23, -13.0)]
    els.append(f'<polygon points="{poly_pts(e_bank)}" fill="#4ade80" fill-opacity="0.46" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5,3"/>')
    # Re-draw red dashed boundary cleanly on top of green corridor at x=12.23!
    b1, b2 = hpt(12.23, -33.2), hpt(12.23, 8.0)
    els.append(f'<line x1="{b1[0]:.1f}" y1="{b1[1]:.1f}" x2="{b2[0]:.1f}" y2="{b2[1]:.1f}" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="10,6"/>')

    # 5. RED INTEGRATED SOKKELGARASJE (NORTH END) + SOKKELBOLIG ON NØ PARCEL (4.0 m from west boundary -> xm=16.23; ~4.8 m from east boundary!)
    red_gar = rect_m(16.23, -22.5, 22.63, -16.2)
    red_house = rect_m(16.23, -16.2, 24.63, -7.5)
    els.append(f'<polygon points="{poly_pts(red_house)}" fill="#fde68a" fill-opacity="0.68" stroke="#b45309" stroke-width="2.4"/>')
    els.append(f'<polygon points="{poly_pts(red_gar)}" fill="#fecaca" fill-opacity="0.82" stroke="#dc2626" stroke-width="3.2"/>')
    # Garage door on north face of RED sokkelgarasje!
    rg1, rg2 = hpt(16.9, -22.5), hpt(22.0, -22.5)
    els.append(f'<line x1="{rg1[0]:.1f}" y1="{rg1[1]:.1f}" x2="{rg2[0]:.1f}" y2="{rg2[1]:.1f}" stroke="#dc2626" stroke-width="6.5"/>')
    # Labels inside RED garage & NØ house
    prg = hpt(19.4, -19.4)
    els.append(f'<text x="{prg[0]:.1f}" y="{prg[1]-4:.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#991b1b">SOKKELGARASJE</text>')
    els.append(f'<text x="{prg[0]:.1f}" y="{prg[1]+10:.1f}" text-anchor="middle" font-size="9.6" font-weight="700" fill="#b91c1c">Nedsenket +23,70</text>')
    prh = hpt(20.4, -11.8)
    els.append(f'<text x="{prh[0]:.1f}" y="{prh[1]-6:.1f}" text-anchor="middle" font-size="12.0" font-weight="800" fill="#92400e">NY SOKKELBOLIG</text>')
    els.append(f'<text x="{prh[0]:.1f}" y="{prh[1]+9:.1f}" text-anchor="middle" font-size="10.0" font-weight="700" fill="#b45309">1F +26,4 (lik M6!)</text>')
    els.append(f'<text x="{prh[0]:.1f}" y="{prh[1]+23:.1f}" text-anchor="middle" font-size="9.6" font-weight="700" fill="#15803d">Utgang øst (+22,7)</text>')
    # Huge sunny private south garden on NØ parcel (~707 m² total parcel, ~20 m deep south garden!)
    pill(els, 20.6, -1.5, "NØ-TOMT ~707 m² • SOLRIK SØRHAGE (~20 m dyp!)", bg="#dcfce7", fg="#166534", stroke="#15803d", sz=10.5)

    # 6. M6 Buildings: G1, Future 6.9x9.9 Garage, M6 House + ALT 4, Beech, Lamppost
    gar_g1 = [(-13.15, -21.31), (-5.60, -22.32), (-5.04, -18.04), (-12.59, -17.04)]
    els.append(f'<polygon points="{poly_pts(gar_g1)}" fill="#fb923c" fill-opacity="0.78" stroke="#9a3412" stroke-width="2.4"/>')
    els.append(f'<text x="{hpt(-9.1, -19.6)[0]:.1f}" y="{hpt(-9.1, -19.6)[1]+4:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#431407">G1</text>')

    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -22.9, 11.23, -13.0))}" fill="#e0e7ff" fill-opacity="0.92" stroke="#3730a3" stroke-width="2.8"/>')
    for dy1, dy2 in [(-22.15, -19.40), (-18.90, -16.15)]:
        a, b = hpt(4.33, dy1), hpt(4.33, dy2)
        els.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#1d4ed8" stroke-width="5.2"/>')
    # 3.0 m NORTH-GABLE NE BASEMENT PORT (x=7.9..10.9, y=-22.9) — opens directly onto BLUE diagonal road!
    na, nb = hpt(7.9, -22.9), hpt(10.9, -22.9)
    els.append(f'<line x1="{na[0]:.1f}" y1="{na[1]:.1f}" x2="{nb[0]:.1f}" y2="{nb[1]:.1f}" stroke="#ea580c" stroke-width="7.0"/>')
    pfg = hpt(7.7, -18.0)
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]-6:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#1e1b4b">M6 GARASJE</text>')
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]+10:.1f}" text-anchor="middle" font-size="10.2" font-weight="700" fill="#4338ca">6,9 × 9,9 m</text>')
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]+24:.1f}" text-anchor="middle" font-size="9.6" font-weight="700" fill="#4338ca">1F +26,3 / Kj +23,7</text>')

    els.append(f'<polygon points="{poly_pts(rect_m(-4.33, -5.83, 4.33, 5.83))}" fill="#fde68a" fill-opacity="0.72" stroke="#0f172a" stroke-width="2.8"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -7.93, 4.33, -5.83))}" fill="#ef4444" fill-opacity="0.50" stroke="#b91c1c" stroke-width="2.4"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -8.93, 4.33, -7.93))}" fill="#f59e0b" fill-opacity="0.35" stroke="#b45309" stroke-width="2.0" stroke-dasharray="5,3"/>')
    els.append(f'<text x="{hpt(0.0, -0.5)[0]:.1f}" y="{hpt(0.0, -0.5)[1]:.1f}" text-anchor="middle" font-size="14" font-weight="800" fill="#0f172a">MYRTEVEIEN 6</text>')

    tx, ty = hpt(-5.22, -16.03)
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{6.0*PPM:.1f}" fill="#fef3c7" fill-opacity="0.20" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="7,4"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{3.6*PPM:.1f}" fill="#16a34a" fill-opacity="0.38" stroke="#15803d" stroke-width="2.0"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="6.5" fill="#78350f" stroke="#ffffff" stroke-width="1.8"/>')
    lx, ly = hpt(3.06, -32.36)
    els.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="9" fill="#facc15" stroke="#0f172a" stroke-width="2.2"/>')

    # 7. Clean flow lines along BLUE shared exit!
    flow_m6 = [(9.4, -22.9), (10.5, -26.2), (14.8, -29.8), (19.0, -34.2)]
    els.append(f'<path d="{path_pts(flow_m6)}" fill="none" stroke="#1e40af" stroke-width="4.4" stroke-dasharray="9,5"/>')
    flow_no = [(19.4, -34.2), (19.6, -28.0), (19.6, -22.5)]
    els.append(f'<path d="{path_pts(flow_no)}" fill="none" stroke="#dc2626" stroke-width="3.8" stroke-dasharray="7,4"/>')

    # Crisp pills (drawn LAST so zero clipping!)
    pill(els, -1.5, -34.2, "Hovedinnkjøring M6 (urørt!)", bg="#f1f5f9", fg="#0f172a", stroke="#475569", dy=-12, sz=10.5)
    pill(els, 19.2, -34.2, "FELLES AVKJØRSEL NØ (+24,21)", bg="#eff6ff", fg="#1e3a8a", stroke="#1d4ed8", dy=-14, sz=11.0)
    pill(els, 12.2, -28.2, "BLÅ skrå vei: +3,8 % (henger OK!)", bg="#dbeafe", fg="#1e40af", stroke="#2563eb", dx=-12, sz=10.2)
    pill(els, 8.8, -24.2, "3,0 m Nordgavl-port (+23,70)", bg="#fff7ed", fg="#c2410c", stroke="#ea580c", dx=-28, dy=-6, sz=9.8)
    pill(els, 13.7, -16.8, "1 m gar. + 4 m hus = 5 m!", bg="#fef2f2", fg="#991b1b", stroke="#dc2626", sz=9.4)
    pill(els, 13.7, -14.2, "Hele østvegg skjult!", bg="#dcfce7", fg="#166534", stroke="#15803d", sz=9.0)
    pill(els, 7.6, -10.9, "4,07 m til ALT 4", bg="#f3e8ff", fg="#5b21b6", stroke="#7c3aed", sz=10.0)

    els.append('</g>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" fill="none" stroke="#0f172a" stroke-width="2.6" rx="8"/>')

    # --- PANEL 2 (TOP-RIGHT): 3D NEIGHBORHOOD VIEW ---
    els.append(f'<rect x="{RX}" y="114" width="{RW}" height="42" rx="10" fill="#1d4ed8"/>')
    els.append(f'<rect x="{RX}" y="146" width="{RW}" height="10" fill="#1d4ed8"/>')
    els.append(f'<text x="{RX+16}" y="141" font-size="14.2" font-weight="800" fill="#ffffff">{esc("3D FRA NORDØST — M6 GARASJE + BLÅ FELLESVEI + RØD SOKKELBOLIG I SKRÅNINGEN")}</text>')
    els.append(f'<g transform="translate({RX}, 156)">')
    els.append(f'<clipPath id="c3d"><rect x="0" y="0" width="{RW}" height="560" rx="6"/></clipPath>')
    els.append(f'<rect x="0" y="0" width="{RW}" height="560" fill="#dbeafe" rx="6"/>')
    els.append(f'<g clip-path="url(#c3d)">{"".join(build_3d_neighborhood(RW, 560))}</g>')
    els.append(f'<rect x="0" y="0" width="{RW}" height="560" fill="none" stroke="#2563eb" stroke-width="2.2" rx="6"/>')
    els.append('</g>')

    # --- PANEL 3 (BOTTOM-RIGHT): CROSS-SECTION + KEY BENEFITS ---
    els.extend(build_profile_panel(RX, 738, RW, 606))

    els.append(f'<text x="36" y="{H - 22}" font-size="13" font-weight="600" fill="#64748b">{esc("Myrteveien 6 (140/371) • Masterplan NØ etter Magnus-skisse: Blå felles NØ-utkjøring (+3,8 %) fra M6 nordgavl-port + rød sokkelgarasje i nordenden av NØ-sokkelbolig (1F +26,4 lik M6!)")}</text>')

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">\n'
        f'  <rect width="{W}" height="{H}" fill="#f8fafc"/>\n'
        + "\n".join("  " + e for e in els)
        + "\n</svg>\n"
    )

    svg_path = os.path.join(OUT_DIR, "studie_garasje_felles_utkjoring_no.svg")
    png_path = os.path.join(OUT_DIR, "studie_garasje_felles_utkjoring_no.png")
    with open(svg_path, "w") as f:
        f.write(svg)
    subprocess.run(["inkscape", svg_path, "--export-type=png", f"--export-filename={png_path}", f"--export-width={W}"], check=True)
    print("Generated:", png_path)


if __name__ == "__main__":
    main()
