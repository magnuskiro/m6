#!/usr/bin/env python3
"""
Genererer skalert 3D-modell fra NORDØST (NØ) for fremtidig garasje (6,90 × 9,90 m, 3 plan)
på EKTE Kartverket DTM1-terreng (NN2000) — med direkte sammenligning av kjellerport-plassering:
  - Panel 1 (Venstre): ALT A — Kjellerport på ØSTVEGGEN i NØ-hjørnet (rett mot lav østplen + ren klassisk nordgavl!)
  - Panel 2 (Høyre):   ALT B — Kjellerport på NORDGAVLEN i NØ-hjørnet (rett mot Myrteveien m/ nedskåret rampe)

Inkluderer hovedhuset (Myrteveien 6) i eksakt målestokk og avstand (4,07 m sør) i bakgrunnen.

Utdata:
  - assets/images/drawings/studie_garasje_3d_nordost.svg
  - assets/images/drawings/studie_garasje_3d_nordost.png
"""

import json
import math
import os
import subprocess
import sys
import urllib.parse
import urllib.request
import numpy as np

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_3d_konsolidering as m3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
CACHE_DTM_NE = "/tmp/m6_dtm1_ne_garage_v1.json"

# 1. Exact Geonorge parcel calibration (house center = (22.38, 33.32) in plot meters)
with open("/tmp/m6_parcels_wgs84.json") as f:
    parcels = json.load(f)

lat0, lon0 = 59.2666356, 10.4757783
lon_s = 111320.0 * math.cos(math.radians(lat0))
lat_s = 111320.0

def lonlat_to_m(lon, lat):
    return np.array([(lon - lon0) * lon_s, (lat - lat0) * lat_s])

def m_to_lonlat(v):
    return (lon0 + v[0] / lon_s, lat0 + v[1] / lat_s)

m371 = [lonlat_to_m(lon, lat) for lon, lat in parcels["140/371"][:-1]]
NW_M = min(m371, key=lambda v: v[0] - v[1])
NE_M = max(m371, key=lambda v: v[0] + v[1])
u_e = (NE_M - NW_M) / np.linalg.norm(NE_M - NW_M)
u_s = np.array([u_e[1], -u_e[0]])
if u_s[1] > 0:
    u_s = -u_s

def cad_to_lonlat(X, Y):
    # House CAD coords (cm): X=0..866 (west..east), Y=0..1200 (south..north)
    xm = (X - 433.0) / 100.0
    ym = (600.0 - Y) / 100.0
    v = NW_M + (22.38 + xm) * u_e + (33.32 + ym) * u_s
    return m_to_lonlat(v)

# Reference Z=0 cm = House ground C+26.4 = +25.70 m NN2000
Z_REF = 25.70
XS = list(range(200, 3201, 200))   # 16 cols (X=+2m .. +32m east!)
YS = list(range(600, 4201, 200))   # 19 rows (Y=+6m .. +42m north!)

if os.path.exists(CACHE_DTM_NE):
    with open(CACHE_DTM_NE) as f:
        grid_z = json.load(f)
else:
    pts_all = [(X, Y) for Y in YS for X in XS]
    z_vals = []
    for i in range(0, len(pts_all), 45):
        batch = pts_all[i:i+45]
        coords = [[round(lon, 7), round(lat, 7)] for lon, lat in (cad_to_lonlat(x, y) for x, y in batch)]
        q = urllib.parse.urlencode({"koordsys": 4326, "punkter": json.dumps(coords)})
        req = urllib.request.Request(f"https://ws.geonorge.no/hoydedata/v1/punkt?{q}", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            res = json.loads(r.read().decode())
        for pt in res["punkter"]:
            z_vals.append(round((pt["z"] - Z_REF) * 100.0, 1))
    grid_z = {f"{X},{Y}": zv for (X, Y), zv in zip(pts_all, z_vals)}
    with open(CACHE_DTM_NE, "w") as f:
        json.dump(grid_z, f)

# Garage exact footprint in House CAD coords (cm):
# xm = +4.33..+11.23 -> X = 866..1556 (width 690 cm)
# ym = -22.90..-13.00 -> Y = 1900..2890 (length 990 cm)
GX1, GX2 = 866.0, 1556.0
GY1, GY2 = 1900.0, 2890.0
GMX = 0.5 * (GX1 + GX2)  # 1211.0

# Optimized DTM1 elevations (cm relative to Z_REF = +25.70 m NN2000):
#   1. etg floor = +26.15 m NN2000 -> Z_1F = +45 cm (gentle +35 cm rise from tun +25.80, matches house 1F +26.10!)
#   Kjeller floor = +23.55 m NN2000 -> Z_KJ = -215 cm (H = 2.35 m clear + 25 cm concrete slab = 260 cm!)
#   Loft floor = Z_1F + 290 = +335 cm
#   Eaves (+55 cm knee wall) = Z_1F + 345 = +390 cm
#   Ridge (32.7° matching main house!) = Z_EAVES + 345 * tan(32.7°) = +611.5 cm (+5.66 m over 1F!)
Z_KJ = -215.0
Z_1F = 45.0
Z_EAV = Z_1F + 345.0
Z_RID = Z_EAV + 345.0 * math.tan(math.radians(32.7))  # 611.5 cm

def raw_dtm(X, Y):
    fx = max(XS[0], min(XS[-1] - 0.001, X))
    fy = max(YS[0], min(YS[-1] - 0.001, Y))
    ix = int((fx - XS[0]) // 200)
    iy = int((fy - YS[0]) // 200)
    x0, x1 = XS[ix], XS[ix + 1]
    y0, y1 = YS[iy], YS[iy + 1]
    tx, ty = (fx - x0) / 200.0, (fy - y0) / 200.0
    z00 = grid_z[f"{x0},{y0}"]
    z10 = grid_z[f"{x1},{y0}"]
    z01 = grid_z[f"{x0},{y1}"]
    z11 = grid_z[f"{x1},{y1}"]
    return (1 - tx) * (1 - ty) * z00 + tx * (1 - ty) * z10 + (1 - tx) * ty * z01 + tx * ty * z11

def graded_z(X, Y, mode):
    """Real DTM1 terrain smoothly excavated ONLY at the NE basement apron/ramp for each port option."""
    z = raw_dtm(X, Y)
    if mode == "east":
        # ALT A: Port on EAST wall NE (X=1556, Y=2550..2810):
        # Excavated flat apron right outside East wall (X=1556..1960, Y=2380..2940) at Z_KJ (-215 cm),
        # sloping smoothly eastward onto low east lawn (where raw DTM is already -195..-210 cm!)
        if 1520 <= X <= 2450 and 1850 <= Y <= 3250:
            # Distance from flat apron box [1556..1980, 2400..2920]
            dx = max(0.0, max(1556 - X, X - 1980))
            dy = max(0.0, max(2400 - Y, Y - 2920))
            d = math.hypot(dx, dy)
            if d < 380.0:
                w = max(0.0, min(1.0, (d - 40.0) / 340.0))
                z_apr = Z_KJ - 4.0 + max(0.0, X - 1980) * 0.02
                z = w * z + (1.0 - w) * z_apr
    else:
        # ALT B: Port on NORTH gable NE (Y=2890, X=1251..1511):
        # Excavated ramp cutting north from Y=2890..3750 (X=1180..1620), rising ~8-9% toward Myrteveien!
        if 1000 <= X <= 2250 and 2750 <= Y <= 3950:
            if 1180 <= X <= 1650 and 2890 <= Y <= 3750:
                t_ramp = (Y - 2890.0) / 860.0
                z_ramp = Z_KJ * (1.0 - t_ramp) + (-65.0) * t_ramp
                return min(z, z_ramp)
            dx = max(0.0, max(1180 - X, X - 1650))
            dy = max(0.0, max(2890 - Y, Y - 3750))
            d = math.hypot(dx, dy)
            if d < 280.0:
                w = max(0.0, min(1.0, d / 280.0))
                t_ramp = max(0.0, min(1.0, (Y - 2890.0) / 860.0))
                z_ramp = Z_KJ * (1.0 - t_ramp) + (-65.0) * t_ramp
                z = w * z + (1.0 - w) * min(z, z_ramp)
    # Keep east side of garage exposed down to basement level along east wall
    if 1556 <= X <= 1780 and 1880 <= Y <= 2900:
        w = max(0.0, min(1.0, (X - 1580.0) / 200.0))
        z_e = Z_KJ + (2890 - Y) / 990.0 * 35.0
        z = min(z, w * z + (1.0 - w) * z_e)
    return z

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
    # 4 horizontal insulated sectional panels
    for k in range(1, 4):
        zk = z1 + (z2 - z1) * (k / 4.0)
        sc.add_line((x1 + 4, y_w + 1.2, zk), (x2 - 4, y_w + 1.2, zk), stroke="#94a3b8", sw=1.2, layer=layer + 0.05)

def add_garage_door_east(sc, x_w, y1, y2, z1, z2, layer=5.0):
    sc.add_poly([(x_w + 0.8, y1, z1), (x_w + 0.8, y2, z1), (x_w + 0.8, y2, z2), (x_w + 0.8, y1, z2)],
                "#f8fafc", stroke="#1e293b", sw=1.8, layer=layer, auto_shade=False)
    for k in range(1, 4):
        zk = z1 + (z2 - z1) * (k / 4.0)
        sc.add_line((x_w + 1.2, y1 + 4, zk), (x_w + 1.2, y2 - 4, zk), stroke="#94a3b8", sw=1.2, layer=layer + 0.05)

def build_panel(mode: str, PW=1160, PH=840):
    # Camera standing in NE lower lawn / Myrteveien NE looking SW toward garage NE corner + house behind!
    cam = m3.Camera3D(
        pos=(2950.0, 4280.0, 330.0),
        target=(1150.0, 2220.0, 150.0),
        fov_deg=45.0,
        cx=PW * 0.50,
        cy=PH * 0.53,
        width=PW,
    )
    sc = m3.Scene3D(cam)
    sc.sun = (0.65, 0.52, 0.56)

    # 1. Real DTM1 terrain mesh (layer = -2.0)
    STEP = 160.0
    gx_vals = list(range(200, 3081, int(STEP)))
    gy_vals = list(range(600, 4121, int(STEP)))
    for iy in range(len(gy_vals) - 1):
        for ix in range(len(gx_vals) - 1):
            x0, x1 = gx_vals[ix], gx_vals[ix + 1]
            y0, y1 = gy_vals[iy], gy_vals[iy + 1]
            xc, yc = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            # Skip inside garage footprint
            if GX1 + 10 <= xc <= GX2 - 10 and GY1 + 10 <= yc <= GY2 - 10:
                continue
            p00 = (x0, y0, graded_z(x0, y0, mode))
            p10 = (x1, y0, graded_z(x1, y0, mode))
            p11 = (x1, y1, graded_z(x1, y1, mode))
            p01 = (x0, y1, graded_z(x0, y1, mode))
            # Gravel apron/ramp highlight
            is_apron = False
            if mode == "east" and 1556 <= xc <= 2120 and 2380 <= yc <= 3020:
                is_apron = True
            elif mode == "north" and 1180 <= xc <= 1640 and 2890 <= yc <= 3760:
                is_apron = True
            elif yc >= 3840:  # Myrteveien road
                sc.add_poly([p00, p10, p11, p01], "#94a3b8", stroke="#64748b", sw=0.35, layer=-2.0, auto_shade=False)
                continue
            if is_apron:
                col, stk = "#e7e5e4", "#a8a29e"
            else:
                zc = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
                col = "#86efac" if zc > -80 else ("#9ae6b4" if zc > -150 else "#bbf7d0")
                stk = "#6ee7b7"
            sc.add_poly([p00, p10, p11, p01], col, stroke=stk, sw=0.35, layer=-2.0, auto_shade=False)

    # 2. Main house Myrteveien 6 in background (simplified crisp scale massing at Y=0..1166, X=0..866, layer=0.5..1.5!)
    # Gives instant real-world scale & 4.07 m gap context behind the garage!
    m3.add_main_house_shell(sc, "no")
    m3.add_main_roof(sc, "no")
    m3.add_chimney(sc, "no", layer=1.9)
    # Push all main house elements cleanly behind garage (remap layer > -1 -> 0.2..1.9)
    sc.items = [
        (0.2 + lyr * 0.16 if lyr > -1.0 else lyr, depth, s)
        for (lyr, depth, s) in sc.items
    ]

    # 3. Concrete basement walls (Z = Z_KJ .. Z_1F) — clipped cleanly to REAL DTM1 terrain line on North & East faces!
    # East wall ground line (Y = GY1..GY2): in ALT A apron is flat at Z_KJ along port (Y=2500..2890), rising gently south to -110 cm at SØ!
    # In ALT B east wall terrain slopes gently from Z_KJ at NØ (-215 cm) up to -105 cm at SØ!
    e_pts_bot = []
    for y_s in [GY1, 2150, 2400, 2550, GY2]:
        zg = Z_KJ if (mode == "east" and y_s >= 2480) else (Z_KJ if (mode == "north" and y_s >= 2850) else min(Z_1F - 35, graded_z(GX2 + 25, y_s, mode)))
        e_pts_bot.append((GX2, y_s, zg))
    sc.add_poly(e_pts_bot + [(GX2, GY2, Z_1F), (GX2, GY1, Z_1F)], "#64748b", stroke="#1e293b", sw=1.7, layer=4.2)

    # North wall ground line (X = GX1..GX2):
    # In ALT A (East port): real DTM1 lawn slopes smoothly across the north gable from NV (-24 cm, only 70 cm plinth!) down to NØ (-110 cm / -215 cm cheek)!
    # In ALT B (North port): cut flat at Z_KJ across the port (X=1180..1556), with a retaining cheek wall stepping up to real DTM1 (-24 cm) on the west half!
    n_pts_bot = []
    for x_s in [GX1, 1020, 1180, 1250, GX2]:
        if mode == "north" and x_s >= 1180:
            zg = Z_KJ
        elif mode == "east":
            # Smooth natural slope across north gable from NV (-25 cm) down to NØ (-135 cm at corner, low retaining cheek east of corner!)
            t_x = (x_s - GX1) / (GX2 - GX1)
            zg = -25.0 * (1.0 - t_x) + (-135.0) * t_x
        else:
            zg = -25.0
        n_pts_bot.append((x_s, GY2, zg))
    sc.add_poly(n_pts_bot + [(GX2, GY2, Z_1F), (GX1, GY2, Z_1F)], "#78716c", stroke="#1e293b", sw=1.7, layer=4.2)

    # Retaining walls & foreground sloped lawn wedge matching exact north-wall ground line (layer=4.35 so earth cleanly hides buried concrete!)
    if mode == "north":
        # Concrete retaining wall along west edge of cut north ramp (X=1180, Y=2890..3650)
        sc.add_poly([(1180, GY2, Z_KJ), (1180, 3650, -65), (1180, 3650, -20), (1180, GY2, -25)],
                    "#94a3b8", stroke="#334155", sw=1.5, layer=4.35)
        # Sloped lawn banking west of retaining wall
        sc.add_poly([(GX1, GY2, -25), (1180, GY2, -25), (1180, 3650, -20), (GX1, 3650, -10)],
                    "#86efac", stroke="#4ade80", sw=0.7, layer=4.3, auto_shade=False)
    else:
        # Clean natural green lawn banking smoothly across the north gable in ALT A (ZERO cut trench on north facade!)
        sc.add_poly([(GX1, GY2, -25), (GX2, GY2, -135), (GX2, 3550, -110), (GX1, 3550, -20)],
                    "#86efac", stroke="#4ade80", sw=0.7, layer=4.3, auto_shade=False)
        # Subtle low cheek retaining wall (0.8 m -> 0 m) north of the east apron (Y=2890, X=1556..1960)
        sc.add_poly([(GX2, GY2, Z_KJ), (1960, GY2, Z_KJ), (1960, GY2, -175), (GX2, GY2, -135)],
                    "#94a3b8", stroke="#334155", sw=1.4, layer=4.35)

    # 1. etg + knevegg white horizontal clapboard siding (Z = Z_1F .. Z_EAV)
    # East wall (X = GX2, Y = GY1..GY2)
    sc.add_poly([(GX2, GY1, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX2, GY1, Z_EAV)],
                "#ffffff", stroke="#0f172a", sw=1.9, layer=4.5)
    for sz in range(int(Z_1F) + 28, int(Z_EAV) - 6, 28):
        sc.add_line((GX2 + 0.4, GY1, sz), (GX2 + 0.4, GY2, sz), stroke="#cbd5e1", sw=0.6, layer=4.55, opacity=0.7)

    # North wall lower rectangle (Z_1F..Z_EAV, layer=4.5) + Gable triangle ABOVE west roof slope (layer=6.5!)
    sc.add_poly([(GX1, GY2, Z_1F), (GX2, GY2, Z_1F), (GX2, GY2, Z_EAV), (GX1, GY2, Z_EAV)],
                "#f8fafc", stroke="#0f172a", sw=1.9, layer=4.5)
    for sz in range(int(Z_1F) + 28, int(Z_EAV) - 6, 28):
        sc.add_line((GX1, GY2 + 0.4, sz), (GX2, GY2 + 0.4, sz), stroke="#cbd5e1", sw=0.6, layer=4.55, opacity=0.7)

    # 1. etg windows on North wall & East wall
    m3.add_kors_north(sc, GY2, GX1 + 140, GX1 + 260, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    m3.add_kors_north(sc, GY2, GX1 + 410, GX1 + 530, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    add_kors_east(sc, GX2, 2230, 2350, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)
    add_kors_east(sc, GX2, 1960, 2060, Z_1F + 90, Z_1F + 230, single=False, layer=5.2)

    # East wall basement windows (120x80 over east lawn!)
    add_kors_east(sc, GX2, 2310, 2430, Z_KJ + 125, Z_KJ + 205, single=False, layer=5.2)
    add_kors_east(sc, GX2, 1945, 2045, Z_KJ + 125, Z_KJ + 205, single=False, layer=5.2)

    # BASEMENT PORT (2.60 x 2.15 m) — ALT A (East wall NE) vs ALT B (North gable NE)!
    if mode == "east":
        add_garage_door_east(sc, GX2, 2585, 2845, Z_KJ, Z_KJ + 215, layer=5.4)
    else:
        add_garage_door_north(sc, GY2, 1251, 1511, Z_KJ, Z_KJ + 215, layer=5.4)

    # 32.7° Roof (+40 cm overhangs) — West slope BEHIND gable (layer=6.0), White North gable + Loft window (layer=6.5..6.8), East slope FRONT (layer=7.0)!
    OV = 40.0
    t_r = math.tan(math.radians(32.7))
    z_ov = Z_EAV - OV * t_r
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX1 - OV, GY2 + OV, z_ov), (GX1 - OV, GY1 - OV, z_ov)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=6.0)
    # White North gable triangle (ABOVE west slope!) + Loft gable window 120x110 + dark verge bargeboard
    sc.add_poly([(GX1, GY2, Z_EAV), (GX2, GY2, Z_EAV), (GMX, GY2, Z_RID)],
                "#f8fafc", stroke="#0f172a", sw=1.9, layer=6.5)
    for sz in range(int(Z_EAV) + 24, int(Z_RID) - 10, 26):
        frac = (sz - Z_EAV) / (Z_RID - Z_EAV)
        hw = 345.0 * (1.0 - frac) - 8.0
        if hw > 14:
            sc.add_line((GMX - hw, GY2 + 0.4, sz), (GMX + hw, GY2 + 0.4, sz), stroke="#cbd5e1", sw=0.6, layer=6.55, opacity=0.7)
    m3.add_kors_north(sc, GY2, GMX - 60, GMX + 60, Z_1F + 385, Z_1F + 495, single=False, layer=6.8)
    # Crisp dark bargeboard / vindski on north gable
    sc.add_line((GX1 - OV, GY2 + OV, z_ov), (GMX, GY2 + OV, Z_RID), stroke="#0f172a", sw=4.2, layer=7.6)
    sc.add_line((GX2 + OV, GY2 + OV, z_ov), (GMX, GY2 + OV, Z_RID), stroke="#0f172a", sw=4.2, layer=7.6)

    # East roof slope (front!)
    sc.add_poly([(GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID),
                 (GX2 + OV, GY2 + OV, z_ov), (GX2 + OV, GY1 - OV, z_ov)],
                "#1e293b", stroke="#0f172a", sw=2.0, layer=7.0)
    # East Velux skylight on garage roof
    xa, xb = GMX + 95, GMX + 205
    za = Z_RID - (xa - GMX) * t_r + 3.0
    zb = Z_RID - (xb - GMX) * t_r + 3.0
    sc.add_poly([(xa, 2490, za), (xa, 2630, za), (xb, 2630, zb), (xb, 2490, zb)],
                "#7dd3fc", stroke="#0f172a", sw=1.5, layer=7.4, auto_shade=False)
    sc.add_line((GMX, GY1 - OV, Z_RID), (GMX, GY2 + OV, Z_RID), stroke="#64748b", sw=2.0, layer=7.5)

    return sc.render()


def main():
    W, H = 2400, 1060
    PW, PH = 1160, 840
    els_a = build_panel("east", PW, PH)
    els_b = build_panel("north", PW, PH)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#0f172a"/>',
        # Main Title Banner
        f'<rect x="0" y="0" width="{W}" height="82" fill="#0f172a"/>',
        f'<rect x="0" y="78" width="{W}" height="4" fill="#10b981"/>',
        f'<text x="32" y="38" font-size="25" font-weight="800" fill="#ffffff">3D-STUDIE GARASJE FRA NORDØST (NØ) — EKTE KARTVERKET DTM1-TERRENG (6,90 × 9,90 m)</text>',
        f'<text x="32" y="65" font-size="14" font-weight="500" fill="#cbd5e1">Sammenligning av kjellerport (2,60×2,15 m) i NØ-hjørnet • 1. etg +26,15 / Kjeller +23,55 • 32,7° tak lik hovedhuset i bakgrunnen</text>',
        # Left Panel (ALT A: East Wall NE Port)
        '<g transform="translate(28, 102)">',
        f'<rect x="0" y="0" width="{PW}" height="46" rx="6" fill="#065f46"/>',
        f'<text x="18" y="29" font-size="16" font-weight="800" fill="#ffffff">ALT A (ANBEFALT): KJELLERPORT PÅ ØSTVEGGEN (NØ) — Rett mot lav østplen + ren klassisk nordgavl!</text>',
        '<g transform="translate(0, 48)">',
        f'<clipPath id="clipA"><rect x="0" y="0" width="{PW}" height="{PH}" rx="4"/></clipPath>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="#dbeafe" rx="4"/>',
        f'<g clip-path="url(#clipA)">{"".join(els_a)}</g>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="none" stroke="#10b981" stroke-width="2.5" rx="4"/>',
        '</g></g>',
        # Right Panel (ALT B: North Gable NE Port)
        f'<g transform="translate({28 + PW + 24}, 102)">',
        f'<rect x="0" y="0" width="{PW}" height="46" rx="6" fill="#9a3412"/>',
        f'<text x="18" y="29" font-size="16" font-weight="800" fill="#ffffff">ALT B: KJELLERPORT PÅ NORDGAVLEN (NØ) — Rett mot Myrteveien (krever nedskåret rampe/støttemur)</text>',
        '<g transform="translate(0, 48)">',
        f'<clipPath id="clipB"><rect x="0" y="0" width="{PW}" height="{PH}" rx="4"/></clipPath>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="#dbeafe" rx="4"/>',
        f'<g clip-path="url(#clipB)">{"".join(els_b)}</g>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="none" stroke="#f97316" stroke-width="2.5" rx="4"/>',
        '</g></g>',
        # Footer note
        f'<text x="32" y="{H - 24}" font-size="13.5" font-weight="600" fill="#94a3b8">DTM1-terrengsjekk: Terrenget ved garasje NØ er +24,61 m og faller østover til +23,74 m (8 m øst) — mens Myrteveien rett nord stiger til +25,12 m! Derfor gir ALT A (østport) minst graving og renest fasade.</text>',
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
