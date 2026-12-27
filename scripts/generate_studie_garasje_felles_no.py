#!/usr/bin/env python3
"""
Masterplan NØ — SPLITTET 49 m² GARASJE (1,0 m) + FRITTLIGGENDE 2-MANNSBOLIG (4,0 m):
  - M6 Garasje 6,90 × 9,90 m (1. etg +26,30 / Kjeller +23,70 NN2000), 1,0 m til ny grense
  - 3,00 × 2,15 m kjellerport på M6 NORDGAVLEN -> kompakt BLÅ felles NØ-vei (+3,9 %, spart ~35 m² vei!)
  - Frittliggende 49 m² dobbelgarasje (7,0 × 7,0 m, +23,80) på NØ-tomt -> 1,0 m fra grense (PBL § 29-4 3. ledd b, 0 disp!)
      * 1 garasjeplass inne per boenhet + 2 utvendige plasser = 4 P-plasser for 2-mannsbolig!
      * 2,0 m mellom garasjene (EI30 møtende vegger + snøfangere), 3,0 m tun til 2-mannsbolig (0 brannvegg mot hus!)
  - Frittliggende 2-mannsbolig (8,8 × 12,0 m = 105,6 m² BYA, ~200 m² BRA):
      * 4,0 m fra ny vestgrense og 4,4 m fra østgrense (0 disp på begge sider!)
      * Sokkel (Boenhet 1, +23,40) med trinnfri utgang til lav østplen (+22,87) & sørhage!
      * 1. etg (Boenhet 2, +26,20) på nivå med M6-garasjen (+26,30)!
      * 27,0 % BYA på ~707 m² tomt (< 30 % krav i Tønsberg KPA!) + > 215 m² solrik MUA!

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
# PANEL 2 (TOP-RIGHT): 3D MODEL FROM NØ — M6 GARASJE + 49 m² GARASJE (1m) + 2-MANNSBOLIG (4m)!
# ==============================================================================
Z_REF = 25.70
XS = list(range(200, 3201, 200))
YS = list(range(600, 4201, 200))

# M6 Garage (6.9 x 9.9 m): xm=4.33..11.23 -> X=866..1556, ym=-22.9..-13.0 -> Y=1900..2890
GX1, GX2 = 866.0, 1556.0
GY1, GY2 = 1900.0, 2890.0
GMX = 0.5 * (GX1 + GX2)
Z_KJ = -200.0   # +23.70 NN2000
Z_1F = 60.0     # +26.30 NN2000
Z_EAV = Z_1F + 345.0
Z_RID = Z_EAV + 345.0 * math.tan(math.radians(32.7))

# New parcel boundary: 1.0 m east of M6 garage -> X = 1656 cm (xm = 12.23 m)
BX_LINE = GX2 + 100.0

# Detached 49 m² double garage on NØ parcel (7.0 x 7.0 m = 49.0 m² BYA, 1.0 m east of boundary!):
# xm = 13.23..20.23 -> X = 1756..2456; ym = -23.0..-16.0 -> Y = 2200..2900
RGX1, RGX2 = 1756.0, 2456.0
RGY1, RGY2 = 2200.0, 2900.0
RGMX = 0.5 * (RGX1 + RGX2)
RG_Z0 = -190.0          # +23.80 NN2000 (semi-sunken ~50-100 cm on SW, flush NE!)
RG_EAV = RG_Z0 + 270.0  # +26.50 eaves
RG_RID = RG_EAV + 350.0 * math.tan(math.radians(24.0))  # low neat 24° roof (+28.06 m ridge — stays low & unobtrusive!)

# Detached 2-mannsbolig on NØ parcel (8.8 x 12.0 m = 105.6 m² BYA, 4.0 m east of boundary, 3.0 m south of 49 m² garage!):
# xm = 16.23..25.03 -> X = 2056..2936; ym = -13.0..-1.0 -> Y = 700..1900
NX1, NX2 = 2056.0, 2936.0
NY1, NY2 = 700.0, 1900.0
NMX = 0.5 * (NX1 + NX2)
NZ_SOK = -230.0         # +23.40 NN2000 (walk-out directly to east lawn +22.87..23.35!)
NZ_1F = 50.0            # +26.20 NN2000 (level with M6 garage 1. etg +26.30!)
NZ_EAV = NZ_1F + 290.0
NZ_RID = NZ_EAV + 440.0 * math.tan(math.radians(28.0))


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
    """Tighter compact BLUE diagonal shared NE road: M6 north-gable port (1380, 2890) -> Myrteveien (2170, 3920)."""
    t = max(0.0, min(1.0, (Y - 2890.0) / 1030.0))
    return 1380.0 * (1.0 - t) + 2170.0 * t


def graded_z_split(X, Y):
    z = raw_dtm(X, Y)
    # 1. Half-buried green slope along M6 garage east wall (between M6 garage and 49m2 garage/2-mannsbolig)
    if 1556 <= X <= 1850 and 1850 <= Y <= 2890:
        w = max(0.0, min(1.0, (X - 1556.0) / 294.0))
        z = max(z, -110.0 * (1.0 - w) + z * w)
    # 2. Compact BLUE shared exit + apron in front of 49 m² garage (Y=2880..3920)
    if 2860 <= Y <= 3940:
        t = max(0.0, min(1.0, (Y - 2890.0) / 1030.0))
        xc = blue_center_x(Y)
        z_blue = Z_KJ * (1.0 - t) + (-148.0) * t
        d = max(0.0, abs(X - xc) - 200.0)
        # Straight apron in front of 49 m² garage (X=1756..2456, Y=2900..3920)
        if 2880 <= Y <= 3920 and 1700 <= X <= 2520:
            d = min(d, max(0.0, abs(X - 2106.0) - 340.0))
        if d < 220.0:
            w = d / 220.0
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
    sc.add_line((x_w + 1.3, y1 + 8, zm), (x_w + 1.3, y2 - 8, zm), stroke="#ffffff", sw=1.5, layer=layer + 0.1)
    sc.add_line((x_w + 1.3, ym, z1 + 8), (x_w + 1.3, ym, z2 - 8), stroke="#ffffff", sw=1.5, layer=layer + 0.1)


def build_3d_neighborhood(PW=RW, PH=560):
    # Elevated NE overview showing Myrteveien + compact BLUE apron (foreground), RED 49m² garage (mid-left, 1m from line),
    # YELLOW 2-mannsbolig behind it (4m from line, walk-out east), M6 garage (mid-right, 1m from line), M6 house (back-right)!
    cam = m3.Camera3D(
        pos=(3320.0, 5650.0, 1420.0),
        target=(1920.0, 2450.0, -30.0),
        fov_deg=49.0,
        cx=PW * 0.50,
        cy=PH * 0.51,
        width=PW,
    )
    sc = m3.Scene3D(cam)
    sc.sun = (0.65, 0.52, 0.56)

    STEP = 160.0
    gx_vals = list(range(200, 3241, int(STEP)))
    gy_vals = list(range(500, 4121, int(STEP)))
    for iy in range(len(gy_vals) - 1):
        for ix in range(len(gx_vals) - 1):
            x0, x1 = gx_vals[ix], gx_vals[ix + 1]
            y0, y1 = gy_vals[iy], gy_vals[iy + 1]
            xc, yc = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            in_m6g = (GX1 + 10 <= xc <= GX2 - 10 and GY1 + 10 <= yc <= GY2 - 10)
            in_49g = (RGX1 + 10 <= xc <= RGX2 - 10 and RGY1 + 10 <= yc <= RGY2 - 10)
            in_2mb = (NX1 + 10 <= xc <= NX2 - 10 and NY1 + 10 <= yc <= NY2 - 10)
            if in_m6g or in_49g or in_2mb:
                continue
            p00 = (x0, y0, graded_z_split(x0, y0))
            p10 = (x1, y0, graded_z_split(x1, y0))
            p11 = (x1, y1, graded_z_split(x1, y1))
            p01 = (x0, y1, graded_z_split(x0, y1))
            if yc >= 3840:
                col, stk = "#94a3b8", "#64748b"
            else:
                in_blue_diag = (2880 <= yc < 3840 and abs(xc - blue_center_x(yc)) <= 205.0)
                in_49_apron = (2890 <= yc < 3840 and 1720 <= xc <= 2480)
                if in_blue_diag or in_49_apron:
                    col, stk = "#bfdbfe", "#3b82f6"
                else:
                    zc = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
                    col = "#86efac" if zc > -80 else ("#9ae6b4" if zc > -150 else "#bbf7d0")
                    stk = "#6ee7b7"
            sc.add_poly([p00, p10, p11, p01], col, stroke=stk, sw=0.35, layer=-2.0, auto_shade=False)

    # Red parcel boundary line (+1.0 m east of M6 garage -> X=1656), draped cleanly on terrain BELOW buildings!
    for y_seg in range(600, 3840, 200):
        sc.add_line((BX_LINE, y_seg, graded_z_split(BX_LINE, y_seg) + 5),
                    (BX_LINE, y_seg + 200, graded_z_split(BX_LINE, y_seg + 200) + 5),
                    stroke="#dc2626", sw=2.6, layer=-1.4)

    # 1. Background M6 House (layers 0.2..1.6)
    m3.add_main_house_shell(sc, "no")
    m3.add_main_roof(sc, "no")
    m3.add_chimney(sc, "no", layer=1.9)
    sc.items = [(0.2 + lyr * 0.14 if lyr > -1.0 else lyr, depth, s) for (lyr, depth, s) in sc.items]

    # 2. DETACHED 2-MANNSBOLIG ON NØ PARCEL (south of 49 m² garage -> layers 2.2..3.8, behind 49m² garage from NE camera!)
    t_2mb = math.tan(math.radians(28.0))
    # Sokkel walls (walk-out east onto +22.87 lawn!)
    sc.add_poly([(NX1, NY1, -130.0), (NX1, NY2, -160.0), (NX1, NY2, NZ_1F), (NX1, NY1, NZ_1F)],
                "#94a3b8", stroke="#92400e", sw=1.3, layer=2.2)
    sc.add_poly([(NX1, NY2, -160.0), (NX2, NY2, NZ_SOK), (NX2, NY2, NZ_1F), (NX1, NY2, NZ_1F)],
                "#cbd5e1", stroke="#92400e", sw=1.4, layer=2.3)
    sc.add_poly([(NX2, NY1, NZ_SOK - 30), (NX2, NY2, NZ_SOK), (NX2, NY2, NZ_1F), (NX2, NY1, NZ_1F)],
                "#cbd5e1", stroke="#92400e", sw=1.5, layer=2.3)
    # East sokkel walk-out doors & windows (Boenhet 1)
    add_kors_east(sc, NX2, 920, 1140, NZ_SOK + 5, NZ_SOK + 215, layer=2.5)
    add_kors_east(sc, NX2, 1340, 1540, NZ_SOK + 80, NZ_SOK + 210, layer=2.5)
    # 1. etg upper living volume (Boenhet 2, +26.20 — level with M6 garage!)
    sc.add_poly([(NX1, NY1, NZ_1F), (NX1, NY2, NZ_1F), (NX1, NY2, NZ_EAV), (NX1, NY1, NZ_EAV)],
                "#fef3c7", stroke="#b45309", sw=1.5, layer=2.6)
    sc.add_poly([(NX1, NY2, NZ_1F), (NX2, NY2, NZ_1F), (NX2, NY2, NZ_EAV), (NX1, NY2, NZ_EAV)],
                "#fffbeb", stroke="#b45309", sw=1.6, layer=2.7)
    sc.add_poly([(NX2, NY1, NZ_1F), (NX2, NY2, NZ_1F), (NX2, NY2, NZ_EAV), (NX2, NY1, NZ_EAV)],
                "#fffbeb", stroke="#b45309", sw=1.6, layer=2.7)
    m3.add_kors_north(sc, NY2, NX1 + 140, NX1 + 310, NZ_1F + 90, NZ_1F + 220, single=False, layer=2.9)
    m3.add_kors_north(sc, NY2, NX2 - 310, NX2 - 140, NZ_1F + 90, NZ_1F + 220, single=False, layer=2.9)
    add_kors_east(sc, NX2, 920, 1140, NZ_1F + 90, NZ_1F + 220, layer=2.9)
    add_kors_east(sc, NX2, 1340, 1560, NZ_1F + 90, NZ_1F + 220, layer=2.9)
    # Roof 2-mannsbolig
    nz_ov = NZ_EAV - 35.0 * t_2mb
    sc.add_poly([(NMX, NY1 - 35, NZ_RID), (NMX, NY2 + 35, NZ_RID),
                 (NX1 - 35, NY2 + 35, nz_ov), (NX1 - 35, NY1 - 35, nz_ov)], "#475569", stroke="#1e293b", sw=1.5, layer=3.1)
    sc.add_poly([(NX1, NY2, NZ_EAV), (NX2, NY2, NZ_EAV), (NMX, NY2, NZ_RID)], "#fffbeb", stroke="#b45309", sw=1.6, layer=3.3)
    sc.add_poly([(NMX, NY1 - 35, NZ_RID), (NMX, NY2 + 35, NZ_RID),
                 (NX2 + 35, NY2 + 35, nz_ov), (NX2 + 35, NY1 - 35, nz_ov)], "#334155", stroke="#0f172a", sw=1.6, layer=3.5)

    # 3. M6 GARAGE (6.9 x 9.9 m, 1.0 m from boundary, layers 4.2..6.3)
    sc.add_poly([(GX2, GY1, -110.0), (GX2, GY2, -110.0), (GX2, GY2, Z_1F), (GX2, GY1, Z_1F)],
                "#64748b", stroke="#1e293b", sw=1.5, layer=4.2)
    sc.add_poly([(GX1, GY2, -25.0), (1195.0, GY2, -25.0), (1200.0, GY2, Z_KJ), (GX2, GY2, Z_KJ),
                 (GX2, GY2, Z_1F), (GX1, GY2, Z_1F)], "#78716c", stroke="#1e293b", sw=1.5, layer=4.2)
    sc.add_poly([(1221, GY2 + 0.8, Z_KJ), (1521, GY2 + 0.8, Z_KJ), (1521, GY2 + 0.8, Z_KJ + 215), (1221, GY2 + 0.8, Z_KJ + 215)],
                "#f8fafc", stroke="#1e293b", sw=1.6, layer=4.7, auto_shade=False)
    for k in range(1, 4):
        zk = Z_KJ + 215.0 * (k / 4.0)
        sc.add_line((1226, GY2 + 1.2, zk), (1516, GY2 + 1.2, zk), stroke="#94a3b8", sw=1.0, layer=4.75)
    sc.add_poly([(GX2, GY1, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX2, GY1, Z_EAV)],
                "#ffffff", stroke="#0f172a", sw=1.7, layer=4.5)
    sc.add_poly([(GX1, GY2, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX1, GY2, Z_EAV)],
                "#f8fafc", stroke="#0f172a", sw=1.7, layer=4.5)
    m3.add_kors_north(sc, GY2, GX1 + 140, GX1 + 260, Z_1F + 90, Z_1F + 230, single=False, layer=5.0)
    m3.add_kors_north(sc, GY2, GX1 + 410, GX1 + 530, Z_1F + 90, Z_1F + 230, single=False, layer=5.0)
    add_kors_east(sc, GX2, 2230, 2350, Z_1F + 90, Z_1F + 230, layer=5.0)
    add_kors_east(sc, GX2, 1960, 2060, Z_1F + 90, Z_1F + 230, layer=5.0)
    OV = 38.0
    t_r = math.tan(math.radians(32.7))
    z_ov = Z_EAV - OV * t_r
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX1 - OV, GY2 + OV, z_ov), (GX1 - OV, GY1 - OV, z_ov)], "#1e293b", stroke="#0f172a", sw=1.5, layer=5.5)
    sc.add_poly([(GX1, GY2, Z_EAV), (GX2, GY2, Z_EAV), (GMX, GY2, Z_RID)], "#f8fafc", stroke="#0f172a", sw=1.7, layer=5.8)
    m3.add_kors_north(sc, GY2, GMX - 55, GMX + 55, Z_1F + 385, Z_1F + 490, single=False, layer=6.0)
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX2 + OV, GY2 + OV, z_ov), (GX2 + OV, GY1 - OV, z_ov)], "#1e293b", stroke="#0f172a", sw=1.8, layer=6.3)

    # 4. FOREGROUND RED DETACHED 49 m² DOUBLE GARAGE (7.0 x 7.0 m, 1.0 m from boundary, 2 north ports, layers 7.2..8.4!)
    t_rg = math.tan(math.radians(24.0))
    sc.add_poly([(RGX1, RGY1, RG_Z0), (RGX1, RGY2, RG_Z0), (RGX1, RGY2, RG_EAV), (RGX1, RGY1, RG_EAV)],
                "#fecaca", stroke="#991b1b", sw=1.5, layer=7.2)
    sc.add_poly([(RGX1, RGY2, RG_Z0), (RGX2, RGY2, RG_Z0), (RGX2, RGY2, RG_EAV), (RGX1, RGY2, RG_EAV)],
                "#fee2e2", stroke="#dc2626", sw=1.8, layer=7.3)
    sc.add_poly([(RGX2, RGY1, RG_Z0), (RGX2, RGY2, RG_Z0), (RGX2, RGY2, RG_EAV), (RGX2, RGY1, RG_EAV)],
                "#fee2e2", stroke="#dc2626", sw=1.8, layer=7.3)
    # 2 double garage doors on north face (1 per unit in 2-mannsbolig!)
    for dx1, dx2 in [(RGX1 + 55, RGX1 + 325), (RGX1 + 375, RGX1 + 645)]:
        sc.add_poly([(dx1, RGY2 + 1.0, RG_Z0), (dx2, RGY2 + 1.0, RG_Z0),
                     (dx2, RGY2 + 1.0, RG_Z0 + 215), (dx1, RGY2 + 1.0, RG_Z0 + 215)],
                    "#ffffff", stroke="#991b1b", sw=1.7, layer=7.5, auto_shade=False)
        for k in range(1, 4):
            zk = RG_Z0 + 215.0 * (k / 4.0)
            sc.add_line((dx1 + 5, RGY2 + 1.3, zk), (dx2 - 5, RGY2 + 1.3, zk), stroke="#fca5a5", sw=0.9, layer=7.55)
    # Low gable roof on 49 m² garage (stays below 2-mannsbolig & M6 garage!)
    rg_ov = RG_EAV - 30.0 * t_rg
    sc.add_poly([(RGMX, RGY1 - 30, RG_RID), (RGMX, RGY2 + 30, RG_RID),
                 (RGX1 - 30, RGY2 + 30, rg_ov), (RGX1 - 30, RGY1 - 30, rg_ov)], "#7f1d1d", stroke="#450a0a", sw=1.4, layer=8.0)
    sc.add_poly([(RGX1, RGY2, RG_EAV), (RGX2, RGY2, RG_EAV), (RGMX, RGY2, RG_RID)], "#fee2e2", stroke="#dc2626", sw=1.7, layer=8.2)
    sc.add_poly([(RGMX, RGY1 - 30, RG_RID), (RGMX, RGY2 + 30, RG_RID),
                 (RGX2 + 30, RGY2 + 30, rg_ov), (RGX2 + 30, RGY1 - 30, rg_ov)], "#991b1b", stroke="#450a0a", sw=1.6, layer=8.4)

    out = sc.render()
    def pill3d(pt3, text, bg, fg, stroke, dx=0, dy=0):
        pr = cam.project(pt3)
        if not pr:
            return
        px, py = pr[0] + dx, pr[1] + dy
        bw = max(84, len(text) * 6.4 + 16)
        out.append(f'<rect x="{px-bw/2:.1f}" y="{py-10:.1f}" width="{bw:.1f}" height="20" rx="5" fill="{bg}" fill-opacity="0.95" stroke="{stroke}" stroke-width="1.4"/>')
        out.append(f'<text x="{px:.1f}" y="{py+3.5:.1f}" text-anchor="middle" font-size="10.0" font-weight="800" fill="{fg}">{esc(text)}</text>')

    pill3d((2496, 1300, NZ_RID + 95), "2-MANNSBOLIG (4,0 m fra grense)", "#fffbeb", "#92400e", "#b45309", dx=-28, dy=-12)
    pill3d((2106, 2550, RG_RID + 65), "49 m² GARASJE (1,0 m • 2 pl.)", "#fef2f2", "#991b1b", "#dc2626", dx=-44, dy=16)
    pill3d((1210, 2400, Z_RID + 95), "M6 GARASJE (1,0 m fra grense)", "#eef2ff", "#1e1b4b", "#3730a3", dx=86, dy=20)
    pill3d((1920, 3520, -160), "KOMPAKT BLÅ FELLESVEI (+3,9 %)", "#dbeafe", "#1e3a8a", "#2563eb", dx=10, dy=6)
    pill3d((2100, 3920, -148), "MYRTEVEIEN (+24,22)", "#f1f5f9", "#334155", "#64748b", dx=20, dy=-14)
    return out


def build_profile_panel(ox, oy, pw, ph):
    """Panel 3 (Nederst høyre): Ekte DTM1 tverrsnitt V -> Ø (M6 1m + Grense + 49m² 1m + 2-mannsbolig 4m) + BYA/PBL-sjekk."""
    els = []
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="{ph}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="42" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{ox}" y="{oy+32}" width="{pw}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{ox+16}" y="{oy+27}" font-size="13.8" font-weight="800" fill="#ffffff">{esc("TVERRSNITT V → Ø: M6 (1 m) + 49 m² GARASJE (1 m) + 2-MANNSBOLIG (4 m) • EKTE DTM1")}</text>')

    gx0, gy0, gw, gh = ox + 66, oy + 62, pw - 92, 224
    els.append(f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>')

    # Cross-section X_plot from 25 m -> 52.5 m, Z from 22.0 -> 32.5 m
    def px(xp): return gx0 + ((xp - 25.0) / 27.5) * gw
    def pz(zm): return gy0 + gh - ((zm - 22.0) / 10.5) * gh

    for zv in [22.0, 24.0, 26.0, 28.0, 30.0, 32.0]:
        yy = pz(zv)
        els.append(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-width="1.0"/>')
        els.append(f'<text x="{gx0-8}" y="{yy+4:.1f}" text-anchor="end" font-size="10.0" font-weight="700" fill="#475569">+{zv:.0f}</text>')

    # Real DTM1 terrain sloping W -> E across M6 -> boundary -> 49m² -> 2-mannsbolig -> east lawn (+22.87 m!)
    dtm_pts = [(25.0, 25.8), (26.7, 25.4), (33.6, 24.7), (34.6, 24.6), (38.6, 24.49), (47.4, 23.20), (50.0, 22.87), (52.5, 22.65)]
    t_poly = [(25.0, 22.0)] + dtm_pts + [(52.5, 22.0)]
    els.append(f'<polygon points="{" ".join(f"{px(x):.1f},{pz(z):.1f}" for x, z in t_poly)}" fill="#dcfce7" fill-opacity="0.72" stroke="none"/>')
    els.append(f'<polyline points="{" ".join(f"{px(x):.1f},{pz(z):.1f}" for x, z in dtm_pts)}" fill="none" stroke="#15803d" stroke-width="2.2" stroke-dasharray="6,4"/>')

    # 1. M6 Garage (xp = 26.7..33.6, kjeller +23.70, 1F +26.30, ridge +31.96)
    els.append(f'<rect x="{px(26.7):.1f}" y="{pz(26.3):.1f}" width="{px(33.6)-px(26.7):.1f}" height="{pz(23.7)-pz(26.3):.1f}" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>')
    els.append(f'<polygon points="{px(26.7):.1f},{pz(26.3):.1f} {px(33.6):.1f},{pz(26.3):.1f} {px(33.6):.1f},{pz(29.75):.1f} {px(30.15):.1f},{pz(31.96):.1f} {px(26.7):.1f},{pz(29.75):.1f}" fill="#e0e7ff" stroke="#3730a3" stroke-width="1.8"/>')
    els.append(f'<text x="{px(30.15):.1f}" y="{pz(28.0):.1f}" text-anchor="middle" font-size="9.8" font-weight="800" fill="#1e1b4b">M6 GARASJE</text>')
    els.append(f'<text x="{px(30.15):.1f}" y="{pz(26.7):.1f}" text-anchor="middle" font-size="8.8" font-weight="700" fill="#3730a3">1F +26,30</text>')
    els.append(f'<text x="{px(30.15):.1f}" y="{pz(24.7):.1f}" text-anchor="middle" font-size="8.8" font-weight="700" fill="#334155">Kj +23,70</text>')

    # 2. Detached 2-mannsbolig (behind in south: xp = 38.6..47.4 -> 4.0 m from boundary, 4.4 m to east boundary!)
    els.append(f'<rect x="{px(38.6):.1f}" y="{pz(26.2):.1f}" width="{px(47.4)-px(38.6):.1f}" height="{pz(23.4)-pz(26.2):.1f}" fill="#e2e8f0" stroke="#92400e" stroke-width="1.5"/>')
    els.append(f'<polygon points="{px(38.6):.1f},{pz(26.2):.1f} {px(47.4):.1f},{pz(26.2):.1f} {px(47.4):.1f},{pz(29.1):.1f} {px(43.0):.1f},{pz(31.5):.1f} {px(38.6):.1f},{pz(29.1):.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>')
    els.append(f'<text x="{px(43.0):.1f}" y="{pz(28.3):.1f}" text-anchor="middle" font-size="9.8" font-weight="800" fill="#92400e">2-MANNSBOLIG (bak)</text>')
    els.append(f'<text x="{px(43.0):.1f}" y="{pz(26.9):.1f}" text-anchor="middle" font-size="8.8" font-weight="700" fill="#b45309">Boenh. 2: +26,20</text>')
    els.append(f'<text x="{px(45.0):.1f}" y="{pz(24.9):.1f}" text-anchor="middle" font-size="8.4" font-weight="800" fill="#475569">Sokkel (Boenh. 1)</text>')
    els.append(f'<text x="{px(45.0):.1f}" y="{pz(24.0):.1f}" text-anchor="middle" font-size="8.4" font-weight="700" fill="#475569">+23,40</text>')

    # 3. Foreground 49 m² detached garage (xp = 35.6..42.6 -> 1.0 m from boundary! Drawn dashed/translucent red in foreground!)
    els.append(f'<polygon points="{px(35.6):.1f},{pz(23.8):.1f} {px(42.6):.1f},{pz(23.8):.1f} {px(42.6):.1f},{pz(26.5):.1f} {px(39.1):.1f},{pz(28.06):.1f} {px(35.6):.1f},{pz(26.5):.1f}" fill="#fecaca" fill-opacity="0.58" stroke="#dc2626" stroke-width="2.0" stroke-dasharray="5,3"/>')
    els.append(f'<text x="{px(38.4):.1f}" y="{pz(25.2):.1f}" text-anchor="middle" font-size="8.6" font-weight="800" fill="#991b1b">49 m² gar. (+23,8)</text>')

    # 4. Red boundary line at xp=34.6 (+1.0 m east of M6 garage; +1.0 m west of 49m²; +4.0 m west of 2-mannsbolig!)
    els.append(f'<line x1="{px(34.6):.1f}" y1="{gy0}" x2="{px(34.6):.1f}" y2="{gy0+gh}" stroke="#dc2626" stroke-width="2.0" stroke-dasharray="6,4"/>')
    els.append(f'<rect x="{px(34.6)-32:.1f}" y="{gy0+3}" width="64" height="16" rx="4" fill="#ffffff" stroke="#dc2626" stroke-width="1.2"/>')
    els.append(f'<text x="{px(34.6):.1f}" y="{gy0+14.5}" text-anchor="middle" font-size="8.8" font-weight="800" fill="#dc2626">Ny grense</text>')

    # Dimension lines: 1m (M6->grense), 1m (grense->49m²), 4,0m (grense->2-mannsbolig)
    yd1 = pz(30.7)
    els.append(f'<line x1="{px(33.6):.1f}" y1="{yd1:.1f}" x2="{px(34.6):.1f}" y2="{yd1:.1f}" stroke="#1e293b" stroke-width="1.4"/>')
    els.append(f'<text x="{px(34.1):.1f}" y="{yd1-4:.1f}" text-anchor="middle" font-size="8.2" font-weight="800" fill="#1e293b">1m</text>')
    els.append(f'<line x1="{px(34.6):.1f}" y1="{yd1:.1f}" x2="{px(38.6):.1f}" y2="{yd1:.1f}" stroke="#b45309" stroke-width="1.5"/>')
    els.append(f'<text x="{px(36.8):.1f}" y="{yd1-4:.1f}" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b45309">4,0 m (hus)</text>')
    yd2 = pz(29.2)
    els.append(f'<line x1="{px(34.6):.1f}" y1="{yd2:.1f}" x2="{px(35.6):.1f}" y2="{yd2:.1f}" stroke="#dc2626" stroke-width="1.6"/>')
    els.append(f'<text x="{px(35.1):.1f}" y="{yd2-4:.1f}" text-anchor="middle" font-size="8.2" font-weight="800" fill="#dc2626">1m</text>')

    # East lawn walkout callout
    els.append(f'<text x="{px(49.8):.1f}" y="{pz(24.6):.1f}" text-anchor="middle" font-size="9.0" font-weight="800" fill="#15803d">Trinnfri øst</text>')
    els.append(f'<text x="{px(49.8):.1f}" y="{pz(23.7):.1f}" text-anchor="middle" font-size="8.6" font-weight="700" fill="#15803d">+22,9 (4,4m)</text>')

    # Key advantages below section
    notes = [
        ("SPART", "#2563eb", "Kompakt blå NØ-vei (+3,9 % • spart ~35 m² dekke!):", "49 m²-garasjen trukket 3 m vestover → rett inn fra Myrteveien (+24,22), 3,0 m klaring forbi NV-hjørnet fra M6!"),
        ("49 m²", "#dc2626", "Frittliggende 49 m² garasje (1,0 m fra grense • 0 disp!):", "7,0 × 7,0 m = 49,0 m² BYA (PBL § 29-4): 1 plass inne per boenhet + 2 ute foran = 4 P-plasser for 2-mannsbolig!"),
        ("2-MB", "#b45309", "Frittliggende 2-mannsbolig (8,8 × 12,0 m • ~200 m² BRA):", "4,0 m fra vestgrense + 4,4 m fra østgrense + 3,0 m skjermet tun fra garasjen (0 disp og 0 brannvegg mot garasje!)."),
        ("BYA", "#059669", "27,0 % BYA (< 30 % krav!) + > 215 m² solrik MUA:", "105,6 (hus) + 49,0 (garasje) + 36,0 (2 ute-P) = 190,6 m² på ~707 m² tomt → ~21 m² BYA-margin + 10 m dyp sørhage!"),
        ("JUSS", "#475569", "Brann & tinglysing ved fradeling:", "2,0 m mellom M6-garasjen og 49 m²-garasjen → EI30 på møtende sidevegger + snøfangere + tinglyst 1 m/veirett!"),
    ]
    for i, (tag, col, k, v) in enumerate(notes):
        yy = oy + 324 + i * 52
        els.append(f'<rect x="{ox+18}" y="{yy-14}" width="54" height="22" rx="4" fill="{col}"/>')
        els.append(f'<text x="{ox+45}" y="{yy+1}" text-anchor="middle" font-size="9.6" font-weight="800" fill="#ffffff">{tag}</text>')
        els.append(f'<text x="{ox+84}" y="{yy}" font-size="11.8" font-weight="800" fill="#0f172a">{esc(k)}</text>')
        els.append(f'<text x="{ox+84}" y="{yy+16}" font-size="11.0" font-weight="500" fill="#475569">{esc(v)}</text>')

    return els


def main():
    im = Image.open(BASE_PNG).crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1))
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    b64_map = base64.b64encode(buf.getvalue()).decode("ascii")

    els = []
    els.append(f'<rect x="0" y="0" width="{W}" height="92" fill="#0f172a"/>')
    els.append(f'<rect x="0" y="86" width="{W}" height="6" fill="#2563eb"/>')
    els.append(f'<text x="36" y="42" font-size="25.5" font-weight="800" fill="#ffffff">{esc("MASTERPLAN NØ — SPLITTET 49 m² GARASJE (1,0 m) + FRITTLIGGENDE 2-MANNSBOLIG (4,0 m)")}</text>')
    els.append(f'<text x="36" y="72" font-size="14.5" font-weight="500" fill="#cbd5e1">{esc("Kompakt blå NØ-avkjørsel (+3,9 %) • 49 m² dobbelgarasje (1 pl./boenhet + 2 ute) • 2-mannsbolig 4,0 m fra begge grenser • 27,0 % BYA!")}</text>')

    # --- PANEL 1 (LEFT): SCALED MAP ON VESTFOLDKART ---
    els.append(f'<clipPath id="mapC"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="8"/></clipPath>')
    els.append('<g clip-path="url(#mapC)">')
    els.append(f'<image xlink:href="data:image/png;base64,{b64_map}" href="data:image/png;base64,{b64_map}" x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" opacity="0.88"/>')

    # 1. NØ Parcel: x = 12.23 .. 29.4 (1.0 m east of M6 garage wall x=11.23 -> 17.17 m wide, ~707 m²!)
    no_parcel = [(12.23, -33.2), (29.4, -33.2), (29.4, 8.0), (12.23, 8.0)]
    els.append(f'<polygon points="{poly_pts(no_parcel)}" fill="#fef3c7" fill-opacity="0.28" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="11,6"/>')

    # 2. Existing M6 Main Driveway (100 % UNTOUCHED west of lamppost!)
    drive_m6 = [
        (-7.0, -35.8), (6.0, -34.8), (2.2, -32.2), (1.8, -28.0), (4.33, -22.9),
        (4.33, -13.0), (9.5, -13.0), (9.5, -8.93), (4.33, -8.93), (4.33, -10.6),
        (-2.2, -10.6), (-3.7, -13.5), (-3.8, -18.2), (-5.0, -18.8), (-5.4, -22.8),
        (-4.6, -31.5), (-5.4, -33.8),
    ]
    els.append(f'<polygon points="{poly_pts(drive_m6)}" fill="#e2e8f0" fill-opacity="0.76" stroke="#475569" stroke-width="2.2"/>')

    # 3. COMPACT BLUE SHARED NE DRIVEWAY (+3.9 %!) — shifted ~2 m west, saving ~35 m² of road!
    #    Serves M6 north-gable port (7.9..10.9, -22.9) diagonally past 49m² NW corner + straight into 49m² garage (13.23..20.23, -23.0)!
    blue_road = [
        (7.7, -22.9),    # West edge of M6 3.0 m north-gable port
        (8.6, -26.2),    # Gentle diagonal NE curve!
        (12.6, -30.2),
        (15.2, -33.9),   # Shared exit west edge at Myrteveien (+24.22 m)
        (20.2, -33.9),   # Shared exit east edge at Myrteveien (5.0 m mouth!)
        (20.6, -28.0),   # Compact straight apron into 49 m² garage + 2 outdoor P spaces!
        (22.8, -28.0),   # Extra side guest/unit outdoor parking pocket (P4) clear of M6 lane!
        (22.8, -23.0),
        (13.23, -23.0),  # North face of 49 m² garage
        (11.3, -22.9),   # East edge of M6 north-gable port
    ]
    els.append(f'<polygon points="{poly_pts(blue_road)}" fill="#93c5fd" fill-opacity="0.62" stroke="#1d4ed8" stroke-width="3.0"/>')

    # Draw 2 crisp outdoor parking bays (P3 & P4, 2.5 x 5.0 m each) completely clear of M6 diagonal lane!
    for px1, lbl in [(17.6, "P3"), (20.2, "P4")]:
        bay = rect_m(px1, -28.0, px1 + 2.4, -23.2)
        els.append(f'<polygon points="{poly_pts(bay)}" fill="#dbeafe" fill-opacity="0.80" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="4,3"/>')
        pb = hpt(px1 + 1.2, -25.6)
        els.append(f'<text x="{pb[0]:.1f}" y="{pb[1]+4:.1f}" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1e3a8a">{lbl}</text>')

    # 4. Quiet green corridor between M6 garage (11.23) & 49m²/2-mannsbolig + FULL GREEN EAST LAWN!
    e_bank = [(11.23, -22.9), (13.23, -22.9), (13.23, -13.0), (11.23, -13.0)]
    els.append(f'<polygon points="{poly_pts(e_bank)}" fill="#4ade80" fill-opacity="0.48" stroke="#15803d" stroke-width="1.5" stroke-dasharray="4,3"/>')
    # Re-draw red dashed parcel boundary cleanly at xm = 12.23!
    b1, b2 = hpt(12.23, -33.2), hpt(12.23, 8.0)
    els.append(f'<line x1="{b1[0]:.1f}" y1="{b1[1]:.1f}" x2="{b2[0]:.1f}" y2="{b2[1]:.1f}" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="10,6"/>')

    # 5. DETACHED RED 49 m² DOUBLE GARAGE (7.0 x 7.0 m = 49.0 m² BYA, 1.0 m east of boundary!)
    red_gar = rect_m(13.23, -23.0, 20.23, -16.0)
    els.append(f'<polygon points="{poly_pts(red_gar)}" fill="#fecaca" fill-opacity="0.86" stroke="#dc2626" stroke-width="3.2"/>')
    for gx1, gx2 in [(13.78, 16.48), (16.98, 19.68)]:
        p1, p2 = hpt(gx1, -23.0), hpt(gx2, -23.0)
        els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#dc2626" stroke-width="6.0"/>')
    prg = hpt(16.73, -19.5)
    els.append(f'<text x="{prg[0]:.1f}" y="{prg[1]-10:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#991b1b">49 m² GARASJE</text>')
    els.append(f'<text x="{prg[0]:.1f}" y="{prg[1]+4:.1f}" text-anchor="middle" font-size="9.4" font-weight="700" fill="#b91c1c">7,0 × 7,0 m (+23,8)</text>')
    els.append(f'<text x="{prg[0]:.1f}" y="{prg[1]+18:.1f}" text-anchor="middle" font-size="9.0" font-weight="700" fill="#991b1b">P1 + P2 (1 m grense)</text>')

    # 6. SHELTERED 3.0 m ENTRY COURTYARD between 49 m² garage (ym=-16.0) & 2-mannsbolig (ym=-13.0)
    entry_yard = rect_m(16.23, -16.0, 20.23, -13.0)
    els.append(f'<polygon points="{poly_pts(entry_yard)}" fill="#e2e8f0" fill-opacity="0.65" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4,3"/>')

    # 7. DETACHED 2-MANNSBOLIG (8.8 x 12.0 m = 105.6 m² BYA, 4.0 m from west boundary & 4.37 m from east boundary!)
    house_2mb = rect_m(16.23, -13.0, 25.03, -1.0)
    els.append(f'<polygon points="{poly_pts(house_2mb)}" fill="#fde68a" fill-opacity="0.72" stroke="#b45309" stroke-width="2.8"/>')
    # Subtle dashed unit-split cue (sokkel + 1F or 2 units)
    prh = hpt(20.63, -7.0)
    els.append(f'<text x="{prh[0]:.1f}" y="{prh[1]-14:.1f}" text-anchor="middle" font-size="12.4" font-weight="800" fill="#92400e">2-MANNSBOLIG</text>')
    els.append(f'<text x="{prh[0]:.1f}" y="{prh[1]+1:.1f}" text-anchor="middle" font-size="10.0" font-weight="700" fill="#b45309">8,8 × 12,0 m (105,6 m² BYA)</text>')
    els.append(f'<text x="{prh[0]:.1f}" y="{prh[1]+15:.1f}" text-anchor="middle" font-size="9.6" font-weight="700" fill="#92400e">1F +26,2 • Sokkel +23,4</text>')
    els.append(f'<text x="{prh[0]:.1f}" y="{prh[1]+29:.1f}" text-anchor="middle" font-size="9.4" font-weight="700" fill="#15803d">Utgang øst (+22,9) &amp; sør</text>')

    # Dimension markers around 2-mannsbolig (4,0 m W and 4,4 m E)
    for x_a, x_b, y_d, txt, col in [
        (12.23, 16.23, -7.0, "4,0 m", "#dc2626"),
        (25.03, 29.40, -7.0, "4,4 m", "#15803d"),
    ]:
        pa, pb = hpt(x_a, y_d), hpt(x_b, y_d)
        els.append(f'<line x1="{pa[0]:.1f}" y1="{pa[1]:.1f}" x2="{pb[0]:.1f}" y2="{pb[1]:.1f}" stroke="{col}" stroke-width="2.0"/>')
        pm = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
        els.append(f'<rect x="{pm[0]-20:.1f}" y="{pm[1]-9:.1f}" width="40" height="16" rx="4" fill="#ffffff" stroke="{col}" stroke-width="1.2"/>')
        els.append(f'<text x="{pm[0]:.1f}" y="{pm[1]+3:.1f}" text-anchor="middle" font-size="9.0" font-weight="800" fill="{col}">{txt}</text>')

    # Sunny private south garden + BYA summary pill
    pill(els, 20.6, 3.6, "NØ-TOMT ~707 m² • 27,0 % BYA • SOLRIK SØRHAGE (~10 m dyp)", bg="#dcfce7", fg="#166534", stroke="#15803d", sz=10.2)

    # 8. M6 Buildings: G1, Future 6.9x9.9 Garage, M6 House + ALT 4, Beech, Lamppost
    gar_g1 = [(-13.15, -21.31), (-5.60, -22.32), (-5.04, -18.04), (-12.59, -17.04)]
    els.append(f'<polygon points="{poly_pts(gar_g1)}" fill="#fb923c" fill-opacity="0.78" stroke="#9a3412" stroke-width="2.4"/>')
    els.append(f'<text x="{hpt(-9.1, -19.6)[0]:.1f}" y="{hpt(-9.1, -19.6)[1]+4:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#431407">G1</text>')

    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -22.9, 11.23, -13.0))}" fill="#e0e7ff" fill-opacity="0.92" stroke="#3730a3" stroke-width="2.8"/>')
    for dy1, dy2 in [(-22.15, -19.40), (-18.90, -16.15)]:
        a, b = hpt(4.33, dy1), hpt(4.33, dy2)
        els.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#1d4ed8" stroke-width="5.2"/>')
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

    # 9. Clean flow lines along COMPACT BLUE shared exit!
    flow_m6 = [(9.4, -22.9), (10.3, -26.0), (14.2, -30.0), (17.4, -34.0)]
    els.append(f'<path d="{path_pts(flow_m6)}" fill="none" stroke="#1e40af" stroke-width="4.2" stroke-dasharray="9,5"/>')
    flow_no = [(17.8, -34.0), (17.6, -28.0), (16.7, -23.0)]
    els.append(f'<path d="{path_pts(flow_no)}" fill="none" stroke="#dc2626" stroke-width="3.6" stroke-dasharray="7,4"/>')

    # Crisp pills (drawn LAST so zero clipping!)
    pill(els, -1.5, -34.2, "Hovedinnkjøring M6 (urørt!)", bg="#f1f5f9", fg="#0f172a", stroke="#475569", dy=-12, sz=10.5)
    pill(els, 17.6, -34.2, "FELLES AVKJØRSEL NØ (+24,22)", bg="#eff6ff", fg="#1e3a8a", stroke="#1d4ed8", dy=-14, sz=10.8)
    pill(els, 11.4, -28.5, "BLÅ skrå vei: +3,9 % (3,0 m klaring!)", bg="#dbeafe", fg="#1e40af", stroke="#2563eb", dx=-16, sz=10.0)
    pill(els, 8.2, -24.2, "3,0 m Nordgavl-port (+23,70)", bg="#fff7ed", fg="#c2410c", stroke="#ea580c", dx=-28, dy=-6, sz=9.6)
    pill(els, 12.23, -17.8, "1m + 1m = 2m (EI30)", bg="#fef2f2", fg="#991b1b", stroke="#dc2626", dx=-4, sz=8.8)
    pill(els, 18.6, -14.5, "3,0 m tun (0 brannkrav)", bg="#f8fafc", fg="#334155", stroke="#64748b", sz=9.0)
    pill(els, 7.6, -10.9, "4,07 m til ALT 4", bg="#f3e8ff", fg="#5b21b6", stroke="#7c3aed", sz=10.0)

    els.append('</g>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" fill="none" stroke="#0f172a" stroke-width="2.6" rx="8"/>')

    # --- PANEL 2 (TOP-RIGHT): 3D NEIGHBORHOOD VIEW ---
    els.append(f'<rect x="{RX}" y="114" width="{RW}" height="42" rx="10" fill="#1d4ed8"/>')
    els.append(f'<rect x="{RX}" y="146" width="{RW}" height="10" fill="#1d4ed8"/>')
    els.append(f'<text x="{RX+16}" y="141" font-size="13.8" font-weight="800" fill="#ffffff">{esc("3D FRA NORDØST — M6 GARASJE + 49 m² GARASJE (1 m) + 2-MANNSBOLIG (4 m)")}</text>')
    els.append(f'<g transform="translate({RX}, 156)">')
    els.append(f'<clipPath id="c3d"><rect x="0" y="0" width="{RW}" height="560" rx="6"/></clipPath>')
    els.append(f'<rect x="0" y="0" width="{RW}" height="560" fill="#dbeafe" rx="6"/>')
    els.append(f'<g clip-path="url(#c3d)">{"".join(build_3d_neighborhood(RW, 560))}</g>')
    els.append(f'<rect x="0" y="0" width="{RW}" height="560" fill="none" stroke="#2563eb" stroke-width="2.2" rx="6"/>')
    els.append('</g>')

    # --- PANEL 3 (BOTTOM-RIGHT): CROSS-SECTION + KEY BENEFITS ---
    els.extend(build_profile_panel(RX, 738, RW, 606))

    els.append(f'<text x="36" y="{H - 22}" font-size="12.8" font-weight="600" fill="#64748b">{esc("Myrteveien 6 (140/371) • Masterplan NØ: Kompakt blå fellesvei (+3,9 %) + frittliggende 49 m² garasje (1 m grense, 2 inne + 2 ute) + 2-mannsbolig (4 m grense, 27,0 % BYA)")}</text>')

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
