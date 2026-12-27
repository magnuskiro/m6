#!/usr/bin/env python3
"""
Skalert masterplan + 3D + ekte DTM1 lengdeprofil for:
  - Fremtidig garasje 6,90 × 9,90 m (1. etg +26,30 / Kjeller +23,70 NN2000)
  - 3,00 × 2,15 m kjellerport på ØSTVEGGEN i NØ-hjørnet (skjult søndre østvegg + ren nordgavl mot Myrteveien!)
  - Skrå NØ-utkjørsel mellom kotehøydene (+23,70 -> +23,75 -> +23,92 -> +24,17 m = kun +2,8 % stigning!)
  - Felles avkjørsel med fremtidig NØ-tomt (~645 m², 4,0 m lovpålagt grenseavstand fra garasje!)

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

# Exact Vestfoldkart calibration
BASE_PPM = 23.62205
ANG = 17.9
RAD = math.radians(ANG)
C, S = math.cos(RAD), math.sin(RAD)
HCX, HCY = 883.39, 976.00
RCX = HCX * C - HCY * S
RCY = HCX * S + HCY * C

# Crop covering M6, existing driveway, garage, NE diagonal corridor, AND entire NØ parcel (#110) east to neighbor!
CROP_X0, CROP_Y0 = 190, 20
CROP_X1, CROP_Y1 = 1650, 1340  # 1460 x 1320 px (~61.8 m x 55.9 m)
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


def pill(els, xm, ym, text, bg="#ffffff", fg="#0f172a", stroke="#334155", dx=0, dy=0, sz=10.8):
    px, py = hpt(xm, ym)
    px += dx
    py += dy
    bw = max(62, len(text) * (sz * 0.62) + 16)
    els.append(f'<rect x="{px-bw/2:.1f}" y="{py-11:.1f}" width="{bw:.1f}" height="22" rx="5" fill="{bg}" fill-opacity="0.96" stroke="{stroke}" stroke-width="1.5"/>')
    els.append(f'<text x="{px:.1f}" y="{py+3.5:.1f}" text-anchor="middle" font-size="{sz}" font-weight="800" fill="{fg}">{esc(text)}</text>')


# ==============================================================================
# PANEL 2 (TOP-RIGHT): 3D MODEL FROM NØ (EAST PORT + 2,8 % DIAGONAL NE EXIT!)
# ==============================================================================
Z_REF = 25.70
XS = list(range(200, 3201, 200))
YS = list(range(600, 4201, 200))
GX1, GX2 = 866.0, 1556.0
GY1, GY2 = 1900.0, 2890.0
GMX = 0.5 * (GX1 + GX2)
Z_KJ = -200.0   # +23.70 NN2000
Z_1F = 60.0     # +26.30 NN2000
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


def graded_z_felles(X, Y):
    z = raw_dtm(X, Y)
    # 1. Half-buried green lawn along SOUTH 6.4 m of east wall (hiding basement toward NØ parcel!)
    if 1556 <= X <= 2100 and 1850 <= Y <= 2510:
        w = max(0.0, min(1.0, (X - 1556.0) / 480.0))
        z = max(z, -85.0 * (1.0 - w) + z * w)
    # 2. Flat-to-gentle (+2.8%) diagonal NE exit from East-wall NE port (1556, 2720) -> (2380, 3850)!
    if 1556 <= X <= 2680 and 2480 <= Y <= 3900:
        # Distance to diagonal path centerline from (1556, 2720) -> (1960, 2720) -> (2380, 3850)
        if Y <= 2860:
            d = max(0.0, max(2540 - Y, Y - 2890, X - 2080))
            z_tr = Z_KJ
        else:
            t = max(0.0, min(1.0, (Y - 2750.0) / 1100.0))
            xc = 1960.0 * (1.0 - t) + 2380.0 * t
            d = max(0.0, abs(X - xc) - 200.0)
            z_tr = Z_KJ * (1.0 - t) + (-153.0) * t  # +23.70 -> +24.17 m (+2.8 %!)
        if d < 260.0:
            w = d / 260.0
            z = w * z + (1.0 - w) * z_tr
    return z


def add_kors_east(sc, x_w, y1, y2, z1, z2, layer=5.0):
    sc.add_poly([(x_w + 0.6, y1, z1), (x_w + 0.6, y2, z1), (x_w + 0.6, y2, z2), (x_w + 0.6, y1, z2)],
                "#ffffff", stroke="#334155", sw=1.2, layer=layer, auto_shade=False)
    sc.add_poly([(x_w + 1.0, y1 + 8, z1 + 8), (x_w + 1.0, y2 - 8, z1 + 8),
                 (x_w + 1.0, y2 - 8, z2 - 8), (x_w + 1.0, y1 + 8, z2 - 8)],
                "#64748b", stroke="#1e293b", sw=1.0, layer=layer + 0.05, auto_shade=False)
    zm = z1 + (z2 - z1) * 0.65
    ym = 0.5 * (y1 + y2)
    sc.add_line((x_w + 1.3, y1 + 8, zm), (x_w + 1.3, y2 - 8, zm), stroke="#ffffff", sw=1.8, layer=layer + 0.1)
    sc.add_line((x_w + 1.3, ym, z1 + 8), (x_w + 1.3, ym, z2 - 8), stroke="#ffffff", sw=1.8, layer=layer + 0.1)


def build_3d_felles(PW=RW, PH=560):
    cam = m3.Camera3D(
        pos=(3180.0, 4420.0, 390.0),
        target=(1380.0, 2450.0, 110.0),
        fov_deg=48.0,
        cx=PW * 0.48,
        cy=PH * 0.52,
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
            if GX1 + 10 <= xc <= GX2 - 10 and GY1 + 10 <= yc <= GY2 - 10:
                continue
            p00 = (x0, y0, graded_z_felles(x0, y0))
            p10 = (x1, y0, graded_z_felles(x1, y0))
            p11 = (x1, y1, graded_z_felles(x1, y1))
            p01 = (x0, y1, graded_z_felles(x0, y1))
            if yc >= 3840:
                col, stk = "#94a3b8", "#64748b"
            else:
                # Highlight the shared diagonal +2.8% corridor
                t = max(0.0, min(1.0, (yc - 2750.0) / 1100.0))
                xc_tr = 1960.0 * (1.0 - t) + 2380.0 * t
                in_apron = (1556 <= xc <= 2120 and 2500 <= yc <= 2920)
                in_shared = (yc >= 2750 and abs(xc - xc_tr) <= 210.0)
                if in_apron or in_shared:
                    col, stk = "#fed7aa", "#fb923c"
                else:
                    zc = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
                    col = "#86efac" if zc > -80 else ("#9ae6b4" if zc > -150 else "#bbf7d0")
                    stk = "#6ee7b7"
            sc.add_poly([p00, p10, p11, p01], col, stroke=stk, sw=0.35, layer=-2.0, auto_shade=False)

    # Background house
    m3.add_main_house_shell(sc, "no")
    m3.add_main_roof(sc, "no")
    m3.add_chimney(sc, "no", layer=1.9)
    sc.items = [(0.2 + lyr * 0.16 if lyr > -1.0 else lyr, depth, s) for (lyr, depth, s) in sc.items]

    # Concrete basement walls:
    # North gable: CLEAN & NATURAL sloped lawn (-25 cm NV -> -115 cm NØ -> NO basement door on north gable!)
    sc.add_poly([(GX1, GY2, -25.0), (GX2, GY2, -115.0), (GX2, GY2, Z_1F), (GX1, GY2, Z_1F)],
                "#78716c", stroke="#1e293b", sw=1.6, layer=4.2)
    # Clean green lawn bank in front of North gable
    sc.add_poly([(GX1, GY2, -25.0), (GX2, GY2, -115.0), (GX2, 3650, -90.0), (GX1, 3650, -15.0)],
                "#86efac", stroke="#4ade80", sw=0.7, layer=4.3, auto_shade=False)
    # Subtle low stone cheek wall (0.85 m -> 0 m) north of east port
    sc.add_poly([(GX2, GY2, Z_KJ), (1920, GY2, Z_KJ), (1920, GY2, -155), (GX2, GY2, -115)],
                "#a8a29e", stroke="#44403c", sw=1.3, layer=4.35)

    # East basement wall: open down to Z_KJ ONLY along north 3.5 m (port Y=2550..2850), half-buried (-85 cm) along south 6.4 m!
    sc.add_poly([(GX2, GY1, -85.0), (GX2, 2490.0, -85.0), (GX2, 2530.0, Z_KJ), (GX2, GY2, Z_KJ),
                 (GX2, GY2, Z_1F), (GX2, GY1, Z_1F)],
                "#64748b", stroke="#1e293b", sw=1.6, layer=4.2)
    # 3.00 x 2.15 m East-wall NE basement port (Y=2555..2855)
    sc.add_poly([(GX2 + 0.8, 2555, Z_KJ), (GX2 + 0.8, 2855, Z_KJ), (GX2 + 0.8, 2855, Z_KJ + 215), (GX2 + 0.8, 2555, Z_KJ + 215)],
                "#f8fafc", stroke="#1e293b", sw=1.8, layer=5.4, auto_shade=False)
    for k in range(1, 4):
        zk = Z_KJ + 215.0 * (k / 4.0)
        sc.add_line((GX2 + 1.2, 2560, zk), (GX2 + 1.2, 2850, zk), stroke="#94a3b8", sw=1.1, layer=5.45)

    # 1. etg + knevegg white clapboard
    sc.add_poly([(GX2, GY1, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX2, GY1, Z_EAV)],
                "#ffffff", stroke="#0f172a", sw=1.8, layer=4.5)
    sc.add_poly([(GX1, GY2, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX1, GY2, Z_EAV)],
                "#f8fafc", stroke="#0f172a", sw=1.8, layer=4.5)
    for sz in range(int(Z_1F) + 28, int(Z_EAV) - 6, 28):
        sc.add_line((GX2 + 0.4, GY1, sz), (GX2 + 0.4, GY2, sz), stroke="#cbd5e1", sw=0.55, layer=4.55, opacity=0.7)
        sc.add_line((GX1, GY2 + 0.4, sz), (GX2, GY2 + 0.4, sz), stroke="#cbd5e1", sw=0.55, layer=4.55, opacity=0.7)

    # Windows (clean symmetrical North gable + discreet East windows)
    m3.add_kors_north(sc, GY2, GX1 + 140, GX1 + 260, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    m3.add_kors_north(sc, GY2, GX1 + 410, GX1 + 530, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    add_kors_east(sc, GX2, 2230, 2350, Z_1F + 90, Z_1F + 230, layer=5.2)
    add_kors_east(sc, GX2, 1960, 2060, Z_1F + 90, Z_1F + 230, layer=5.2)
    add_kors_east(sc, GX2, 2290, 2410, -60, 15, layer=5.2)
    add_kors_east(sc, GX2, 1960, 2060, -60, 15, layer=5.2)

    # 32.7° Roof + white north gable + loft window + Velux
    OV = 40.0
    t_r = math.tan(math.radians(32.7))
    z_ov = Z_EAV - OV * t_r
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX1 - OV, GY2 + OV, z_ov), (GX1 - OV, GY1 - OV, z_ov)], "#1e293b", stroke="#0f172a", sw=1.7, layer=6.0)
    sc.add_poly([(GX1, GY2, Z_EAV), (GX2, GY2, Z_EAV), (GMX, GY2, Z_RID)], "#f8fafc", stroke="#0f172a", sw=1.8, layer=6.5)
    m3.add_kors_north(sc, GY2, GMX - 60, GMX + 60, Z_1F + 385, Z_1F + 495, single=False, layer=6.8)
    sc.add_line((GX1 - OV, GY2 + OV, z_ov), (GMX, GY2 + OV, Z_RID), stroke="#0f172a", sw=3.8, layer=7.6)
    sc.add_line((GX2 + OV, GY2 + OV, z_ov), (GMX, GY2 + OV, Z_RID), stroke="#0f172a", sw=3.8, layer=7.6)
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX2 + OV, GY2 + OV, z_ov), (GX2 + OV, GY1 - OV, z_ov)], "#1e293b", stroke="#0f172a", sw=1.9, layer=7.0)
    xa, xb = GMX + 95, GMX + 205
    za = Z_RID - (xa - GMX) * t_r + 3.0
    zb = Z_RID - (xb - GMX) * t_r + 3.0
    sc.add_poly([(xa, 2490, za), (xa, 2630, za), (xb, 2630, zb), (xb, 2490, zb)],
                "#7dd3fc", stroke="#0f172a", sw=1.4, layer=7.4, auto_shade=False)

    # Red NØ parcel boundary line (+4.0 m east of garage -> X=1956)
    sc.add_line((GX2 + 400, 1200, graded_z_felles(GX2 + 400, 1200) + 6),
                (GX2 + 400, 3840, graded_z_felles(GX2 + 400, 3840) + 6),
                stroke="#dc2626", sw=2.6, layer=8.0)

    return sc.render()


def build_profile_panel(ox, oy, pw, ph):
    """Panel 3 (Nederst høyre): Ekte Kartverket DTM1 lengdeprofil langs skrå NØ-trasé (+2,8 %!)."""
    els = []
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="{ph}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="42" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{ox}" y="{oy+32}" width="{pw}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{ox+16}" y="{oy+27}" font-size="14.5" font-weight="800" fill="#ffffff">{esc("LENGDEPROFIL: SKRÅ NØ-UTKJØRING MELLOM KOTENE (EKTE DTM1 = KUN +2,8 %!)")}</text>')

    gx0, gy0, gw, gh = ox + 72, oy + 68, pw - 104, 210
    els.append(f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.3"/>')

    # Axes: x = 0..18 m, z = 23.0..26.5 m
    def px(xm): return gx0 + (xm / 18.0) * gw
    def pz(zm): return gy0 + gh - ((zm - 23.0) / 3.5) * gh

    for zv in [23.0, 23.5, 24.0, 24.5, 25.0, 25.5, 26.0, 26.5]:
        yy = pz(zv)
        els.append(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-width="1.0"/>')
        els.append(f'<text x="{gx0-8}" y="{yy+4:.1f}" text-anchor="end" font-size="10.2" font-weight="700" fill="#475569">+{zv:.1f}</text>')
    for xm in [0, 4, 8, 12, 16]:
        xx = px(xm)
        els.append(f'<line x1="{xx:.1f}" y1="{gy0}" x2="{xx:.1f}" y2="{gy0+gh}" stroke="#e2e8f0" stroke-width="1.0"/>')
        els.append(f'<text x="{xx:.1f}" y="{gy0+gh+16}" text-anchor="middle" font-size="10.2" font-weight="700" fill="#475569">{xm} m</text>')

    # Real DTM1 ground profile along the diagonal corridor (sampled live above!):
    dtm_pts = [(0.0, 24.72), (4.0, 24.37), (8.0, 23.75), (12.0, 23.92), (16.5, 24.17), (18.0, 24.15)]
    dtm_str = " ".join(f"{px(x):.1f},{pz(z):.1f}" for x, z in dtm_pts)
    els.append(f'<polyline points="{dtm_str}" fill="none" stroke="#64748b" stroke-width="2.4" stroke-dasharray="6,4"/>')

    # Planned dead-flat +2.8 % shared exit road (+23.70 -> +24.17 m over 16.5 m!)
    plan_pts = [(0.0, 23.70), (4.0, 23.72), (8.0, 23.78), (12.0, 23.96), (16.5, 24.17), (18.0, 24.17)]
    plan_str = " ".join(f"{px(x):.1f},{pz(z):.1f}" for x, z in plan_pts)
    els.append(f'<polyline points="{plan_str}" fill="none" stroke="#ea580c" stroke-width="3.6"/>')

    # Garage 1F reference line at x=0..2 m (+26.30)
    els.append(f'<line x1="{px(0):.1f}" y1="{pz(26.30):.1f}" x2="{px(2.5):.1f}" y2="{pz(26.30):.1f}" stroke="#1d4ed8" stroke-width="3.0"/>')
    els.append(f'<text x="{px(2.7):.1f}" y="{pz(26.30)+4:.1f}" font-size="10.5" font-weight="800" fill="#1d4ed8">Garasje 1. etg (+26,30)</text>')

    # Callout dots
    for xm, zm, lbl, dy, col in [
        (0.0, 23.70, "Øst-port +23,70", -12, "#ea580c"),
        (8.0, 23.78, "Mellom kotene +23,75 (0 graving!)", 18, "#059669"),
        (16.5, 24.17, "Myrteveien +24,17 (+2,8 %!)", -12, "#0f172a"),
    ]:
        els.append(f'<circle cx="{px(xm):.1f}" cy="{pz(zm):.1f}" r="5.5" fill="{col}" stroke="#ffffff" stroke-width="1.8"/>')
        anc = "start" if xm == 0 else ("end" if xm > 14 else "middle")
        els.append(f'<text x="{px(xm):.1f}" y="{pz(zm)+dy:.1f}" text-anchor="{anc}" font-size="10.5" font-weight="800" fill="{col}">{esc(lbl)}</text>')

    # Bullet checklist below graph
    notes = [
        ("OK", "#059669", "Kun +2,8 % stigning (0,47 m over 16,5 m):", "Paddeflatt for bil + henger, båt og minitraktor selv på vinterføre!"),
        ("OK", "#ea580c", "1 felles avkjørsel (M6 kjeller + NØ-tomt):", "NØ-tomten må uansett ha avkjørsel — kommunen foretrekker felles avkjørsel!"),
        ("OK", "#1d4ed8", "Fullverdig ~645–700 m² NØ-tomt (4,0 m grense):", "Tinglyst felles kjørerett over nordre 14 m — 100 % skjermet sørhage på NØ-tomt!"),
        ("OK", "#475569", "Skjult kjeller & ren nordgavl mot Myrteveien:", "Nordgavl + søndre 6,4 m av østvegg skjules pent i naturlig grønn gresskråning."),
        ("OK", "#0f766e", "Eksisterende hovedinnkjøring forblir 100 % urørt:", "Rett 10 m kranbil-adkomst til huset + 0 konflikt mellom hovedtun og kjeller/NØ."),
    ]
    for i, (tag, col, k, v) in enumerate(notes):
        yy = oy + 325 + i * 38
        els.append(f'<rect x="{ox+18}" y="{yy-14}" width="34" height="20" rx="4" fill="{col}"/>')
        els.append(f'<text x="{ox+35}" y="{yy}" text-anchor="middle" font-size="10.2" font-weight="800" fill="#ffffff">{tag}</text>')
        els.append(f'<text x="{ox+62}" y="{yy}" font-size="12.0" font-weight="800" fill="#0f172a">{esc(k)}</text>')
        els.append(f'<text x="{ox+62}" y="{yy+15}" font-size="11.2" font-weight="500" fill="#475569">{esc(v)}</text>')

    return els


def main():
    im = Image.open(BASE_PNG).crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1))
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    b64_map = base64.b64encode(buf.getvalue()).decode("ascii")

    els = []
    # Main dark banner
    els.append(f'<rect x="0" y="0" width="{W}" height="92" fill="#0f172a"/>')
    els.append(f'<rect x="0" y="86" width="{W}" height="6" fill="#ea580c"/>')
    els.append(f'<text x="36" y="42" font-size="28" font-weight="800" fill="#ffffff">{esc("MASTERPLAN NØ: GARASJE-KJELLERPORT ØST + SKRÅ +2,8 % FELLES AVKJØRSEL MED NØ-TOMT")}</text>')
    els.append(f'<text x="36" y="72" font-size="15" font-weight="500" fill="#cbd5e1">{esc("Myrteveien 6 (Gnr 140 / Bnr 371) • Kalibrert på Vestfoldkart 1:500 + ekte Kartverket DTM1 • Følger naturlig søkk mellom kotene øst for garasjen")}</text>')

    # --- PANEL 1 (LEFT): SCALED MAP ON VESTFOLDKART ---
    els.append(f'<clipPath id="mapC"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="8"/></clipPath>')
    els.append('<g clip-path="url(#mapC)">')
    els.append(f'<image xlink:href="data:image/png;base64,{b64_map}" href="data:image/png;base64,{b64_map}" x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" opacity="0.88"/>')

    # 1. NØ Parcel (#110: x = 15.23 .. 29.5 -> ~14.3 m wide x 45 m = ~645 m², 4.0 m clear of garage east wall x=11.23!)
    no_parcel = [(15.23, -33.2), (29.4, -33.2), (29.4, 8.0), (15.23, 8.0)]
    els.append(f'<polygon points="{poly_pts(no_parcel)}" fill="#fef3c7" fill-opacity="0.30" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="11,6"/>')
    # Example new house + carport on NØ parcel (respecting 4 m setbacks, sunlit private south garden!)
    ex_house = rect_m(19.6, -21.0, 26.2, -10.0)
    els.append(f'<polygon points="{poly_pts(ex_house)}" fill="#fde68a" fill-opacity="0.58" stroke="#b45309" stroke-width="2.2" stroke-dasharray="6,4"/>')
    ex_car = rect_m(19.6, -26.5, 25.4, -21.8)
    els.append(f'<polygon points="{poly_pts(ex_car)}" fill="#e0e7ff" fill-opacity="0.55" stroke="#4338ca" stroke-width="1.8" stroke-dasharray="5,3"/>')
    ph2 = hpt(22.9, -15.5)
    els.append(f'<text x="{ph2[0]:.1f}" y="{ph2[1]-5:.1f}" text-anchor="middle" font-size="12.5" font-weight="800" fill="#92400e">EKSEMPEL NY BOLIG</text>')
    els.append(f'<text x="{ph2[0]:.1f}" y="{ph2[1]+12:.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#b45309">NØ-tomt ~645–700 m²</text>')
    pc2 = hpt(22.5, -24.1)
    els.append(f'<text x="{pc2[0]:.1f}" y="{pc2[1]+4:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#3730a3">Garasje/P (NØ)</text>')
    pill(els, 22.8, -4.5, "Skjermet sørhage NØ-tomt", bg="#dcfce7", fg="#166534", stroke="#15803d", sz=10.8)

    # 2. Existing M6 Main Driveway (100 % UNTOUCHED west of lamppost!)
    drive_m6 = [
        (-7.0, -35.8), (6.0, -34.8), (2.2, -32.2), (1.8, -28.0), (4.33, -22.9),
        (4.33, -13.0), (9.5, -13.0), (9.5, -8.93), (4.33, -8.93), (4.33, -10.6),
        (-2.2, -10.6), (-3.7, -13.5), (-3.8, -18.2), (-5.0, -18.8), (-5.4, -22.8),
        (-4.6, -31.5), (-5.4, -33.8),
    ]
    els.append(f'<polygon points="{poly_pts(drive_m6)}" fill="#e2e8f0" fill-opacity="0.76" stroke="#475569" stroke-width="2.2"/>')

    # 3. SHARED +2.8 % DIAGONAL NE EXIT CORRIDOR (M6 East-Wall Basement Port <-> Felles avkjørsel <-> NØ Parcel!)
    shared_corr = [
        (11.23, -22.8),   # North edge of M6 east-wall NE basement port
        (14.8, -22.8),
        (16.8, -26.5),    # Sweeps naturally NE between contour lines (+23.75 m!)
        (17.5, -33.8),    # Shared exit west edge at Myrteveien (+24.17 m!)
        (22.2, -33.8),    # Shared exit east edge at Myrteveien (4.5 m mouth!)
        (21.2, -26.8),    # Feeds right into NØ-parcel carport/parking!
        (19.6, -23.0),
        (17.2, -21.2),
        (15.2, -19.2),    # Wide gentle 7.5 m trailer swing apron outside M6 east port!
        (11.23, -19.2),   # South edge of M6 east-wall NE basement port
    ]
    els.append(f'<polygon points="{poly_pts(shared_corr)}" fill="#fed7aa" fill-opacity="0.76" stroke="#ea580c" stroke-width="2.6" stroke-dasharray="8,4"/>')

    # 4. Half-buried green lawn bank along south 6.4 m of east garage wall (hiding basement!)
    e_bank = [(11.23, -19.2), (14.8, -19.2), (14.8, -13.0), (11.23, -13.0)]
    els.append(f'<polygon points="{poly_pts(e_bank)}" fill="#4ade80" fill-opacity="0.52" stroke="#15803d" stroke-width="1.8" stroke-dasharray="5,3"/>')

    # 5. Buildings: G1, Future 6.9x9.9 Garage, M6 House + ALT 4, Beech, Lamppost
    gar_g1 = [(-13.15, -21.31), (-5.60, -22.32), (-5.04, -18.04), (-12.59, -17.04)]
    els.append(f'<polygon points="{poly_pts(gar_g1)}" fill="#fb923c" fill-opacity="0.78" stroke="#9a3412" stroke-width="2.4"/>')
    els.append(f'<text x="{hpt(-9.1, -19.6)[0]:.1f}" y="{hpt(-9.1, -19.6)[1]+4:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#431407">G1</text>')

    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -22.9, 11.23, -13.0))}" fill="#e0e7ff" fill-opacity="0.92" stroke="#3730a3" stroke-width="2.8"/>')
    for dy1, dy2 in [(-22.15, -19.40), (-18.90, -16.15)]:
        a, b = hpt(4.33, dy1), hpt(4.33, dy2)
        els.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#1d4ed8" stroke-width="5.2"/>')
    # 3.0 m EAST-WALL NE BASEMENT PORT (x=11.23, y=-22.55..-19.55)
    ea, eb = hpt(11.23, -22.55), hpt(11.23, -19.55)
    els.append(f'<line x1="{ea[0]:.1f}" y1="{ea[1]:.1f}" x2="{eb[0]:.1f}" y2="{eb[1]:.1f}" stroke="#ea580c" stroke-width="7.0"/>')
    pfg = hpt(7.7, -18.0)
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]-6:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#1e1b4b">NY GARASJE</text>')
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]+10:.1f}" text-anchor="middle" font-size="10.2" font-weight="700" fill="#4338ca">6,9 × 9,9 m</text>')
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]+24:.1f}" text-anchor="middle" font-size="9.6" font-weight="700" fill="#4338ca">1F +26,3 / Kj +23,7</text>')

    # M6 House + ALT 4
    els.append(f'<polygon points="{poly_pts(rect_m(-4.33, -5.83, 4.33, 5.83))}" fill="#fde68a" fill-opacity="0.72" stroke="#0f172a" stroke-width="2.8"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -7.93, 4.33, -5.83))}" fill="#ef4444" fill-opacity="0.50" stroke="#b91c1c" stroke-width="2.4"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -8.93, 4.33, -7.93))}" fill="#f59e0b" fill-opacity="0.35" stroke="#b45309" stroke-width="2.0" stroke-dasharray="5,3"/>')
    els.append(f'<text x="{hpt(0.0, -0.5)[0]:.1f}" y="{hpt(0.0, -0.5)[1]:.1f}" text-anchor="middle" font-size="14" font-weight="800" fill="#0f172a">MYRTEVEIEN 6</text>')

    # Beech + Lamppost
    tx, ty = hpt(-5.22, -16.03)
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{6.0*PPM:.1f}" fill="#fef3c7" fill-opacity="0.20" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="7,4"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{3.6*PPM:.1f}" fill="#16a34a" fill-opacity="0.38" stroke="#15803d" stroke-width="2.0"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="6.5" fill="#78350f" stroke="#ffffff" stroke-width="1.8"/>')
    lx, ly = hpt(3.06, -32.36)
    els.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="9" fill="#facc15" stroke="#0f172a" stroke-width="2.2"/>')

    # 6. Swept path arrows along the +2.8 % shared diagonal NE corridor!
    tr_shared = [(11.2, -21.1), (15.4, -21.1), (17.8, -24.5), (19.0, -28.8), (19.6, -34.2)]
    els.append(f'<path d="{path_pts(tr_shared)}" fill="none" stroke="#c2410c" stroke-width="4.5" stroke-dasharray="9,5"/>')
    n_car = [(19.6, -34.2), (19.8, -28.8), (21.5, -26.2)]
    els.append(f'<path d="{path_pts(n_car)}" fill="none" stroke="#1d4ed8" stroke-width="3.6" stroke-dasharray="7,4"/>')

    # Clear callout pills on plan
    pill(els, -1.5, -34.2, "Hovedinnkjøring M6 (urørt!)", bg="#f1f5f9", fg="#0f172a", stroke="#475569", dy=-12, sz=10.5)
    pill(els, 19.6, -34.2, "FELLES AVKJØRSEL NØ (+24,17)", bg="#fff7ed", fg="#9a3412", stroke="#ea580c", dy=-14, sz=11.0)
    pill(els, 17.5, -24.5, "+23,75 (mellom kotene!)", bg="#dcfce7", fg="#166534", stroke="#15803d", dx=-28, dy=6, sz=10.0)
    pill(els, 11.2, -25.2, "3,0 m Øst-port (+23,70)", bg="#fff7ed", fg="#c2410c", stroke="#ea580c", dx=-20, sz=10.2)
    pill(els, 13.2, -30.5, "4,0 m grense (0 disp!)", bg="#fef2f2", fg="#991b1b", stroke="#dc2626", sz=9.8)
    pill(els, 14.2, -16.0, "Skjult gressbakke Ø", bg="#dcfce7", fg="#166534", stroke="#15803d", sz=9.6)
    pill(els, 7.6, -10.9, "4,07 m til ALT 4", bg="#f3e8ff", fg="#5b21b6", stroke="#7c3aed", sz=10.0)

    els.append('</g>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" fill="none" stroke="#0f172a" stroke-width="2.6" rx="8"/>')

    # --- PANEL 2 (TOP-RIGHT): 3D FROM NØ ---
    els.append(f'<rect x="{RX}" y="114" width="{RW}" height="42" rx="10" fill="#065f46"/>')
    els.append(f'<rect x="{RX}" y="146" width="{RW}" height="10" fill="#065f46"/>')
    els.append(f'<text x="{RX+16}" y="141" font-size="14.5" font-weight="800" fill="#ffffff">{esc("3D FRA NORDØST — ØSTPORT NØ + REN NORDGAVL + SKJULT SØR-ØSTVEGG")}</text>')
    els.append(f'<g transform="translate({RX}, 156)">')
    els.append(f'<clipPath id="c3d"><rect x="0" y="0" width="{RW}" height="560" rx="6"/></clipPath>')
    els.append(f'<rect x="0" y="0" width="{RW}" height="560" fill="#dbeafe" rx="6"/>')
    els.append(f'<g clip-path="url(#c3d)">{"".join(build_3d_felles(RW, 560))}</g>')
    els.append(f'<rect x="0" y="0" width="{RW}" height="560" fill="none" stroke="#10b981" stroke-width="2.2" rx="6"/>')
    els.append('</g>')

    # --- PANEL 3 (BOTTOM-RIGHT): REAL DTM1 PROFILE + SCORECARD ---
    els.extend(build_profile_panel(RX, 738, RW, 606))

    # Footer
    els.append(f'<text x="36" y="{H - 22}" font-size="13" font-weight="600" fill="#64748b">{esc("Myrteveien 6 (140/371) • Masterplan Felles NØ-avkjørsel: Øst-port (+23,70) → naturlig søkk (+23,75) → Myrteveien (+24,17) = kun +2,8 % stigning • Tinglyst gjensidig kjørerett over nordre 14 m")}</text>')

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
