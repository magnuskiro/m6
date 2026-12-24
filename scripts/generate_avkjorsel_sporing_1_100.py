#!/usr/bin/env python3
"""
Genererer detaljert Avkjørsels- og Sporingsskisse (M ≈ 1:100 på Vestfoldkart 19/12-2026)
for varetransport, byggematerialer og vedlikehold inn til Myrteveien 6 (Gnr 140 / Bnr 371, Tønsberg).

Beregner eksakte Ackermann-kjørespor for standard 3-akslet lastebil/kranbil (N100: L=10,0 m, B=2,55 m,
akselavstand 5,2 m, R_ytre=10,24 m, R_indre=5,20 m) på 4,75 m smal Myrteveien:
  - Primær øst-trompet (R=6,0 m) ned bakken langs Myrteveien (1,5–1,9 m klaring fra sporet til lyktestolpe!)
  - Sekundær vest-avrunding (R=4,0 m) mot Trollheggveien
  - Frisiktsoner (4 x 30 m), +7 cm overvannsrygg mot kommunal vei, og kort begrunnelse for Tønsberg kommune.

Utdata:
  - assets/images/drawings/skisse_avkjorsel_varetransport_1_100.svg
  - assets/images/drawings/skisse_avkjorsel_varetransport_1_100.png
  - assets/images/drawings/skisse_avkjorsel_varetransport_1_100.pdf
"""

import base64
import io
import math
import os
import subprocess
import numpy as np
from PIL import Image

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
BASE_PNG = os.path.join(OUT_DIR, "vestfoldkart_base_1_500.png")

# Exact calibration on vestfoldkart_base_1_500.png (1900 x 2300 px)
BASE_PPM = 23.62205
ANG = 17.9
RAD = math.radians(ANG)
C, S = math.cos(RAD), math.sin(RAD)
HCX, HCY = 883.39, 976.00
RCX = HCX * C - HCY * S
RCY = HCX * S + HCY * C

# Tight zoom around Myrteveien entrance, lamppost, west/east flares & upper driveway!
CROP_X0, CROP_Y0 = 180, 0
CROP_X1, CROP_Y1 = 1040, 620  # 860 x 620 px (~36.4 m x 26.2 m)
CROP_W = CROP_X1 - CROP_X0
CROP_H = CROP_Y1 - CROP_Y0

# Widescreen landscape A3-ready canvas
W, H = 2200, 1280
MAP_OX, MAP_OY = 36, 114
MAP_W = 1420
SCALE = MAP_W / float(CROP_W)  # ~1.651 -> ~39.0 px/m (~1:100 detail!)
MAP_H = int(round(CROP_H * SCALE))  # 1024 px
PPM = BASE_PPM * SCALE

RX = MAP_OX + MAP_W + 28
RW = W - RX - 36


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def house_to_base_px(xm, ym):
    rx = RCX + xm * BASE_PPM
    ry = RCY + ym * BASE_PPM
    return (rx * C + ry * S, -rx * S + ry * C)


def hpt(xm, ym):
    bx, by = house_to_base_px(xm, ym)
    return (MAP_OX + (bx - CROP_X0) * SCALE, MAP_OY + (by - CROP_Y0) * SCALE)


def poly_pts(pts_m):
    return " ".join(f"{hpt(x, y)[0]:.1f},{hpt(x, y)[1]:.1f}" for x, y in pts_m)


def path_pts(pts_m, closed=False):
    parts = [f"M {hpt(pts_m[0][0], pts_m[0][1])[0]:.1f} {hpt(pts_m[0][0], pts_m[0][1])[1]:.1f}"]
    for x, y in pts_m[1:]:
        px, py = hpt(x, y)
        parts.append(f"L {px:.1f} {py:.1f}")
    if closed:
        parts.append("Z")
    return " ".join(parts)


def compute_swept_envelope(dir_east=True, x_drive=-1.4, road_tilt_deg=4.2):
    """
    Compute exact Ackermann swept-path polygon (outer + inner boundaries) for a
    standard Norwegian 3-axle delivery/crane truck (N100: L=10.0m, B=2.55m, WB=5.2m, FO=1.5m, RO=3.3m).
    Returns (swept_polygon_pts_m, truck_mid_outline_m, min_dist_to_lamppost_m).
    """
    WB, FO, RO, TW = 5.2, 1.5, 3.3, 2.55
    R_c = 6.475  # rear-axle center turning radius (R_inner=5.2m, R_outer_front=10.24m)
    sign = 1.0 if dir_east else -1.0

    # Myrteveien north asphalt edge near entrance is at y ≈ -40.15 + 0.075*x
    # Circle center y_c chosen so outer front bumper clears north asphalt edge!
    y_c = -29.65 if dir_east else -30.15
    x_c = x_drive + sign * R_c

    # Road heading angle (eastward along Myrteveien is slightly south of +x in house coords: ~+4.2 deg)
    end_deg = road_tilt_deg if dir_east else (-180.0 + road_tilt_deg)
    steps = 90

    outer_pts = []
    inner_pts = []
    # Straight approach inside driveway (y = y_c + 4.5 -> y_c)
    for ym in np.linspace(y_c + 5.0, y_c, 15):
        if dir_east:
            outer_pts.append((x_drive - TW / 2, ym))
            inner_pts.append((x_drive + TW / 2, ym))
        else:
            outer_pts.append((x_drive + TW / 2, ym))
            inner_pts.append((x_drive - TW / 2, ym))

    lp = np.array([3.06, -32.36])
    min_d = 999.0
    mid_truck = None

    for i, deg in enumerate(np.linspace(-90.0, end_deg, steps)):
        th = math.radians(deg)
        if dir_east:
            a = math.radians(deg + 90.0)
            xr = x_c - R_c * math.cos(a)
            yr = y_c - R_c * math.sin(a)
        else:
            a = math.radians(-90.0 - deg)
            xr = x_c + R_c * math.cos(a)
            yr = y_c - R_c * math.sin(a)
        ct, st = math.cos(th), math.sin(th)
        nx, ny = -st, ct  # right-hand normal (+x when heading north!)

        # Exact outer front corner & inner rear axle side
        if dir_east:
            p_out = (xr + (WB + FO) * ct - (TW / 2) * nx, yr + (WB + FO) * st - (TW / 2) * ny)
            p_in = (xr + (TW / 2) * nx, yr + (TW / 2) * ny)
        else:
            p_out = (xr + (WB + FO) * ct + (TW / 2) * nx, yr + (WB + FO) * st + (TW / 2) * ny)
            p_in = (xr - (TW / 2) * nx, yr - (TW / 2) * ny)
        outer_pts.append(p_out)
        inner_pts.append(p_in)

        # Check lamppost clearance
        for s in np.linspace(-RO, WB + FO, 30):
            for side in (-TW / 2, TW / 2):
                d = float(np.linalg.norm(np.array([xr + s * ct + side * nx, yr + s * st + side * ny]) - lp))
                if d < min_d:
                    min_d = d

        if i == 56:
            # Save mid-turn truck body silhouette cleanly inside the eastward trumpet curve!
            mid_truck = [
                (xr - RO * ct - (TW / 2) * nx, yr - RO * st - (TW / 2) * ny),
                (xr + (WB + FO) * ct - (TW / 2) * nx, yr + (WB + FO) * st - (TW / 2) * ny),
                (xr + (WB + FO) * ct + (TW / 2) * nx, yr + (WB + FO) * st + (TW / 2) * ny),
                (xr - RO * ct + (TW / 2) * nx, yr - RO * st + (TW / 2) * ny),
            ]

    # Straight exit along Myrteveien (6 m)
    th_end = math.radians(end_deg)
    ct, st = math.cos(th_end), math.sin(th_end)
    nx, ny = -st, ct
    if dir_east:
        a = math.radians(end_deg + 90.0)
        xr0, yr0 = x_c - R_c * math.cos(a), y_c - R_c * math.sin(a)
        for dist in np.linspace(0.5, 6.5, 12):
            xr, yr = xr0 + dist * ct, yr0 + dist * st
            outer_pts.append((xr + (WB + FO) * ct - (TW / 2) * nx, yr + (WB + FO) * st - (TW / 2) * ny))
            inner_pts.append((xr + (TW / 2) * nx, yr + (TW / 2) * ny))
    else:
        a = math.radians(-90.0 - end_deg)
        xr0, yr0 = x_c + R_c * math.cos(a), y_c - R_c * math.sin(a)
        for dist in np.linspace(0.5, 6.0, 12):
            xr, yr = xr0 + dist * ct, yr0 + dist * st
            outer_pts.append((xr + (WB + FO) * ct + (TW / 2) * nx, yr + (WB + FO) * st + (TW / 2) * ny))
            inner_pts.append((xr - (TW / 2) * nx, yr - (TW / 2) * ny))

    swept_poly = outer_pts + list(reversed(inner_pts))
    return swept_poly, mid_truck, min_d


def draw_dim(els, p1_m, p2_m, label, color="#dc2626", offset_px=(0, -14)):
    x1, y1 = hpt(*p1_m)
    x2, y2 = hpt(*p2_m)
    mx, my = (x1 + x2) / 2.0 + offset_px[0], (y1 + y2) / 2.0 + offset_px[1]
    els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="2.6" stroke-dasharray="7,4"/>')
    els.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="4.5" fill="{color}"/>')
    els.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.5" fill="{color}"/>')
    bw = max(70, len(label) * 8.4 + 18)
    els.append(f'<rect x="{mx - bw/2:.1f}" y="{my - 13:.1f}" width="{bw:.1f}" height="24" rx="5" fill="#ffffff" fill-opacity="0.96" stroke="{color}" stroke-width="1.6"/>')
    els.append(f'<text x="{mx:.1f}" y="{my + 4:.1f}" text-anchor="middle" font-size="13.5" font-weight="800" fill="{color}">{esc(label)}</text>')


def main():
    im = Image.open(BASE_PNG).convert("RGB")
    crop = im.crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1))
    buf = io.BytesIO()
    crop.save(buf, format="PNG", optimize=True)
    b64_map = base64.b64encode(buf.getvalue()).decode("ascii")

    swept_east, truck_east, dist_lp_east = compute_swept_envelope(dir_east=True, x_drive=-1.4)
    swept_west, _, dist_lp_west = compute_swept_envelope(dir_east=False, x_drive=-1.4)
    print(f"Exact swept-path lamppost clearance: East turn = {dist_lp_east:.2f} m, West turn = {dist_lp_west:.2f} m")

    els = []
    els.append(f'''<defs>
      <clipPath id="mapClip"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="8"/></clipPath>
      <marker id="arrowOrange" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ea580c"/>
      </marker>
      <marker id="arrowBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284c7"/>
      </marker>
    </defs>''')

    # =========================================================================
    # LEFT PANEL: ZOOMED ~1:100 AVKJØRSELS- & SPORINGSPLAN PÅ VESTFOLDKART
    # =========================================================================
    els.append('<g clip-path="url(#mapClip)">')
    els.append(f'<image xlink:href="data:image/png;base64,{b64_map}" href="data:image/png;base64,{b64_map}" x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" opacity="0.88"/>')

    # 1) FRISIKTSONER (4 x 30 m mot begge retninger i Myrteveien — grønne sikttrekanter!)
    sight_obs = (-1.4, -31.4)  # 4 m inn fra veikant (-35.4)
    sight_east = [sight_obs, (16.0, -34.2), (16.0, -36.5)]
    sight_west = [sight_obs, (-18.0, -36.8), (-18.0, -39.2)]
    els.append(f'<polygon points="{poly_pts(sight_east)}" fill="#22c55e" fill-opacity="0.16" stroke="#15803d" stroke-width="1.8" stroke-dasharray="6,4"/>')
    els.append(f'<polygon points="{poly_pts(sight_west)}" fill="#22c55e" fill-opacity="0.16" stroke="#15803d" stroke-width="1.8" stroke-dasharray="6,4"/>')

    # 2) UTFORMET AVKJØRSEL MED PRIMÆR ØST-TROMPET (R=6,0 m NED BAKKEN!) + VEST-AVRUNDING (R=4,0 m)
    #    - Hals ved tomtegrense: 5,6–6,0 m (x=-4.6..+1.4, god klaring til lyktestolpe på x=+3.06, y=-32.36!)
    #    - Øst-trompet (R=6,0 m): svinger østover ned bakken i vegskulderen foran lyktestolpen til x=+6.8 ved asfaltkant!
    #    - Vest-avrunding (R=4,0 m, evt. gressarmert skulder): fra x=-4.6 til x=-7.8 ved asfaltkant!
    avkj_poly = [
        (-7.8, -36.0),   # Vest-avrunding ved asfaltkant (R=4,0 m)
        (6.8, -34.9),    # ØST-TROMPET ved asfaltkant (R=6,0 m ned bakken!)
        (4.2, -34.2),    # Kurver rent NORD for lyktestolpen (1,5+ m klar av sporet / 0,8 m klar av stolpefot!)
        (2.4, -33.2),
        (1.6, -31.5),
        (1.6, -21.0),
        (-4.6, -21.0),
        (-4.6, -31.5),
        (-5.4, -33.8),
    ]
    els.append(f'<polygon points="{poly_pts(avkj_poly)}" fill="#e2e8f0" fill-opacity="0.76" stroke="#334155" stroke-width="2.6"/>')

    # Highlight the EASTWARD TRUMPET (R=6,0 m down the slope!) with warm amber border
    east_trumpet = [(1.6, -31.5), (2.4, -33.2), (4.2, -34.2), (6.8, -34.9), (1.4, -35.3)]
    els.append(f'<polygon points="{poly_pts(east_trumpet)}" fill="#fed7aa" fill-opacity="0.55" stroke="#ea580c" stroke-width="2.2" stroke-dasharray="7,4"/>')

    # 3) EXACT ACKERMANN SWEPT-PATH ENVELOPES (10,0 x 2,55 m VARELEVERING / KRANBIL!)
    #    (b) Secondary west turn (blue dashed)
    els.append(f'<polygon points="{poly_pts(swept_west)}" fill="#38bdf8" fill-opacity="0.16" stroke="#0284c7" stroke-width="2.2" stroke-dasharray="8,5"/>')
    #    (a) PRIMARY EAST TURN DOWN THE SLOPE (orange solid/translucent!)
    els.append(f'<polygon points="{poly_pts(swept_east)}" fill="#fb923c" fill-opacity="0.28" stroke="#ea580c" stroke-width="3.0"/>')
    #    Truck mid-turn silhouette on the east trumpet!
    els.append(f'<polygon points="{poly_pts(truck_east)}" fill="#ea580c" fill-opacity="0.72" stroke="#ffffff" stroke-width="2.4"/>')
    tc_pt = hpt(
        sum(p[0] for p in truck_east) / 4.0,
        sum(p[1] for p in truck_east) / 4.0,
    )
    els.append(f'<text x="{tc_pt[0]:.1f}" y="{tc_pt[1]+4:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="#ffffff">LASTEBIL 10 m</text>')

    # 4) EXISTING GARAGE (NV) FOR ORIENTATION
    gar_poly = [(-13.15, -21.31), (-5.60, -22.32), (-5.04, -18.04), (-12.59, -17.04)]
    els.append(f'<polygon points="{poly_pts(gar_poly)}" fill="#fb923c" fill-opacity="0.65" stroke="#9a3412" stroke-width="2.4"/>')
    gc = hpt(-9.2, -20.5)
    els.append(f'<text x="{gc[0]:.1f}" y="{gc[1]+4:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="#431407">EKSIST. GARASJE</text>')

    # 5) LAMPPOST (BEHOLDES URØRT!) + EXACT CLEARANCE LINE TO SWEPT PATH!
    lpx, lpy = hpt(3.06, -32.36)
    # 0.6 m foundation protection ring around lamppost
    els.append(f'<circle cx="{lpx:.1f}" cy="{lpy:.1f}" r="{0.65 * PPM:.1f}" fill="#fef08a" fill-opacity="0.45" stroke="#ca8a04" stroke-width="1.8" stroke-dasharray="4,3"/>')
    els.append(f'<circle cx="{lpx:.1f}" cy="{lpy:.1f}" r="9.5" fill="#facc15" stroke="#0f172a" stroke-width="2.6"/>')
    els.append(f'<rect x="{lpx+18:.1f}" y="{lpy-18:.1f}" width="224" height="40" rx="6" fill="#ffffff" fill-opacity="0.97" stroke="#0f172a" stroke-width="1.8"/>')
    els.append(f'<text x="{lpx+130:.1f}" y="{lpy-2:.1f}" text-anchor="middle" font-size="12.2" font-weight="800" fill="#0f172a">Lyktestolpe (beholdes urørt)</text>')
    els.append(f'<text x="{lpx+130:.1f}" y="{lpy+14:.1f}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#15803d">{dist_lp_east:.1f} m fra kjørespor • ≥0,5 m kant</text>')

    # 6) STORMWATER PROTECTION AGAINST MUNICIPAL ROAD (+7 cm crest + NE slope to own lawn!)
    c1, c2 = hpt(-4.6, -32.8), hpt(1.6, -32.8)
    els.append(f'<line x1="{c1[0]:.1f}" y1="{c1[1]:.1f}" x2="{c2[0]:.1f}" y2="{c2[1]:.1f}" stroke="#0284c7" stroke-width="5.0" stroke-dasharray="7,4"/>')
    # Blue runoff arrows draining EAST onto own lawn (ZERO water to Myrteveien!)
    w1, w2 = hpt(-1.5, -28.5), hpt(4.5, -27.5)
    els.append(f'<line x1="{w1[0]:.1f}" y1="{w1[1]:.1f}" x2="{w2[0]:.1f}" y2="{w2[1]:.1f}" stroke="#0284c7" stroke-width="3.4" marker-end="url(#arrowBlue)"/>')
    wp = hpt(4.2, -26.5)
    els.append(f'<rect x="{wp[0]-104:.1f}" y="{wp[1]-12:.1f}" width="208" height="24" rx="5" fill="#e0f2fe" fill-opacity="0.96" stroke="#0284c7" stroke-width="1.4"/>')
    els.append(f'<text x="{wp[0]:.1f}" y="{wp[1]+4:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0369a1">2,5 % fall Ø → egen plen (LOD)</text>')

    # 7) EXACT DIMENSIONS & CALLOUTS
    draw_dim(els, (-12.5, -40.8), (-12.5, -36.0), "Myrteveien 4,75 m", color="#0f172a", offset_px=(-96, 0))
    draw_dim(els, (-4.6, -31.2), (1.6, -31.2), "6,0 m hals (grense)", color="#dc2626", offset_px=(-16, 22))
    draw_dim(els, (-7.8, -36.2), (6.8, -35.1), "Øst-trompet R=6,0 m (ned bakken) + Vest R=4,0 m", color="#ea580c", offset_px=(-120, -44))

    # Slope arrow along Myrteveien showing EASTWARD downhill slope (+25,8 -> +24,4)!
    s1, s2 = hpt(-6.0, -41.5), hpt(10.0, -40.2)
    els.append(f'<line x1="{s1[0]:.1f}" y1="{s1[1]:.1f}" x2="{s2[0]:.1f}" y2="{s2[1]:.1f}" stroke="#0f172a" stroke-width="2.6" marker-end="url(#arrowOrange)"/>')
    sm = hpt(2.0, -41.4)
    els.append(f'<rect x="{sm[0]-154:.1f}" y="{sm[1]-14:.1f}" width="308" height="24" rx="5" fill="#ffffff" fill-opacity="0.95" stroke="#0f172a" stroke-width="1.4"/>')
    els.append(f'<text x="{sm[0]:.1f}" y="{sm[1]+2:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">Myrteveien faller østover: +25,8 → +24,4 NN2000</text>')

    # Sight triangle badges
    se_lbl = hpt(11.5, -35.6)
    els.append(f'<rect x="{se_lbl[0]-68:.1f}" y="{se_lbl[1]-11:.1f}" width="136" height="22" rx="4" fill="#dcfce7" fill-opacity="0.95" stroke="#15803d" stroke-width="1.3"/>')
    els.append(f'<text x="{se_lbl[0]:.1f}" y="{se_lbl[1]+4:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">Frisikt 4 × 30 m Ø</text>')

    sw_lbl = hpt(-13.2, -37.2)
    els.append(f'<rect x="{sw_lbl[0]-68:.1f}" y="{sw_lbl[1]-11:.1f}" width="136" height="22" rx="4" fill="#dcfce7" fill-opacity="0.95" stroke="#15803d" stroke-width="1.3"/>')
    els.append(f'<text x="{sw_lbl[0]:.1f}" y="{sw_lbl[1]+4:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">Frisikt 4 × 30 m V</text>')

    # +7 cm crest label
    cr_lbl = hpt(-8.2, -31.8)
    els.append(f'<rect x="{cr_lbl[0]-82:.1f}" y="{cr_lbl[1]-12:.1f}" width="164" height="24" rx="5" fill="#e0f2fe" fill-opacity="0.96" stroke="#0284c7" stroke-width="1.4"/>')
    els.append(f'<text x="{cr_lbl[0]:.1f}" y="{cr_lbl[1]+4:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">+7 cm rygg (0 vann til vei)</text>')

    # North Arrow & Scale Bar (0 - 10 m at ~1:100!)
    nx, ny = MAP_OX + 52, MAP_OY + 54
    els.append(f'<circle cx="{nx}" cy="{ny}" r="30" fill="#ffffff" fill-opacity="0.95" stroke="#0f172a" stroke-width="2"/>')
    els.append(f'<polygon points="{nx},{ny-22} {nx+10},{ny+10} {nx},{ny+3} {nx-10},{ny+10}" fill="#0f172a"/>')
    els.append(f'<text x="{nx}" y="{ny+23}" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">N</text>')

    sbx, sby = MAP_OX + 22, MAP_OY + MAP_H - 58
    els.append(f'<rect x="{sbx-10}" y="{sby-24}" width="{10*PPM+36:.1f}" height="68" rx="7" fill="#ffffff" fill-opacity="0.95" stroke="#0f172a" stroke-width="1.6"/>')
    els.append(f'<text x="{sbx}" y="{sby-7}" font-size="12.5" font-weight="800" fill="#0f172a">MÅLESTOKK (~1:100 PÅ VESTFOLDKART)</text>')
    for i in range(5):
        fill = "#0f172a" if i % 2 == 0 else "#ffffff"
        els.append(f'<rect x="{sbx + i*2*PPM:.1f}" y="{sby+3}" width="{2*PPM:.1f}" height="11" fill="{fill}" stroke="#0f172a" stroke-width="1.4"/>')
        els.append(f'<text x="{sbx + i*2*PPM:.1f}" y="{sby+31}" font-size="12" font-weight="700" fill="#334155">{i*2} m</text>')
    els.append(f'<text x="{sbx + 10*PPM:.1f}" y="{sby+31}" font-size="12" font-weight="700" fill="#334155">10 m</text>')

    # Legend bottom-right of map
    lx, ly, lw, lh = MAP_OX + MAP_W - 436, MAP_OY + MAP_H - 150, 418, 134
    els.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="8" fill="#ffffff" fill-opacity="0.96" stroke="#0f172a" stroke-width="1.8"/>')
    els.append(f'<text x="{lx+14}" y="{ly+22}" font-size="13" font-weight="800" fill="#0f172a">TEGNFORKLARING (SPORINGSANALYSE)</text>')
    legs = [
        ("#fb923c", "#ea580c", "Primær øst-trompet R=6,0 m + kjørespor 10 m kranbil"),
        ("#38bdf8", "#0284c7", "Sekundært kjørespor vest (mot Trollheggveien, R=4 m)"),
        ("#22c55e", "#15803d", "Frisiktsoner 4 × 30 m langs Myrteveien (begge retninger)"),
        ("#0284c7", "#0284c7", "+7 cm avskjæringsrygg + 2,5 % fall Ø til egen plen (LOD)"),
    ]
    for i, (fc, sc, txt) in enumerate(legs):
        yy = ly + 35 + i * 22
        els.append(f'<rect x="{lx+14}" y="{yy}" width="18" height="12" rx="2" fill="{fc}" fill-opacity="0.65" stroke="{sc}" stroke-width="1.5"/>')
        els.append(f'<text x="{lx+40}" y="{yy+10.5}" font-size="11.5" font-weight="700" fill="#1e293b">{esc(txt)}</text>')

    els.append('</g>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" fill="none" stroke="#0f172a" stroke-width="2.6" rx="8"/>')

    # =========================================================================
    # RIGHT COLUMN: TECHNICAL BASIS & MUNICIPAL JUSTIFICATION (TØNSBERG KOMMUNE)
    # =========================================================================
    # Card 1: Dimensjonerende kjøretøy & geometri (Håndbok N100)
    c1y, c1h = MAP_OY, 340
    els.append(f'<rect x="{RX}" y="{c1y}" width="{RW}" height="{c1h}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{RX}" y="{c1y}" width="{RW}" height="46" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{RX}" y="{c1y+36}" width="{RW}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{RX+18}" y="{c1y+29}" font-size="15.5" font-weight="800" fill="#ffffff">1. DIMENSJONERING (STATENS VEGVESEN N100)</text>')

    specs = [
        ("Dimensjonerende kjøretøy:", "3-akslet lastebil / kranbil (L = 10,0 m, B = 2,55 m)"),
        ("Svingradier kjøretøy:", "R_ytre = 10,24 m • R_indre = 5,20 m (5,04 m sveipebredde)"),
        ("Målt asfaltbredde Myrteveien:", "4,55 – 4,75 m (smal boligvei — krever avrundet trompet!)"),
        ("Avkjørselsbredde ved grense:", "5,5 – 6,0 m (eksisterende avkjørsel beholdes)"),
        ("Øst-trompet (ned bakken):", "R = 6,0 m i vegskulder foran lyktestolpe (+25,5 → +24,8)"),
        ("Vest-avrunding (mot kryss):", "R = 4,0 m (evt. kjøresterk gressarmering på ytterkant)"),
        ("Klaring til lyktestolpe:", f"{dist_lp_east:.1f} m fra kjørespor • ≥ 0,5 m fra kant / fundament"),
        ("Snuplass & kjøreretning:", "Full snuing på egen tomt — utkjøring alltid FORLENGS!"),
    ]
    for i, (k, v) in enumerate(specs):
        yy = c1y + 68 + i * 33
        els.append(f'<text x="{RX+18}" y="{yy}" font-size="12.2" font-weight="800" fill="#0f172a">{esc(k)}</text>')
        els.append(f'<text x="{RX+248}" y="{yy}" font-size="12.0" font-weight="600" fill="#334155">{esc(v)}</text>')
        if i < len(specs) - 1:
            els.append(f'<line x1="{RX+18}" y1="{yy+10}" x2="{RX+RW-18}" y2="{yy+10}" stroke="#f1f5f9" stroke-width="1"/>')

    # Card 2: Trafikksikkerhet & begrunnelse overfor Tønsberg kommune
    c2y, c2h = c1y + c1h + 22, 372
    els.append(f'<rect x="{RX}" y="{c2y}" width="{RW}" height="{c2h}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{RX}" y="{c2y}" width="{RW}" height="46" rx="10" fill="#0f766e"/>')
    els.append(f'<rect x="{RX}" y="{c2y+36}" width="{RW}" height="10" fill="#0f766e"/>')
    els.append(f'<text x="{RX+18}" y="{c2y+29}" font-size="15.5" font-weight="800" fill="#ffffff">2. HVORFOR LØSNINGEN ØKER TRAFIKKSIKKERHETEN</text>')

    reasons = [
        ("Hindrer sperring av Myrteveien:",
         "Med 4,75 m smal asfalt må dagens kran-/varebiler ofte stå og losse midt i veibanen",
         "fordi innkjøringen er for skarp. Øst-trompet R=6 m lar bilene kjøre helt inn på tomta!"),
        ("Ingen rygging ut i kommunal vei:",
         "Lastebil, varebil og 5+5 m bil+henger snur på eget tun og kjører forlengs ut i",
         "Myrteveien med full frisikt (4 × 30 m) i begge retninger."),
        ("Eksisterende avkjørsel & stolpe beholdes:",
         "Ingen ny avkjørsel nr. 2. Lyktestolpen blir stående helt urørt med 1,8 m klaring",
         "til selve kjøresporet og min. 0,5–0,8 m gravefri sone rundt mastefundamentet."),
        ("0 overvann ut i kommunal vei (LOD):",
         "Avskjæringsrygg (+7 cm) rett innenfor veikant + 2,5 % fall østover leder alt",
         "overflatevann inn på egen 3 752 m² tomt (naturlig infiltrasjon i østplen)."),
    ]
    for i, (head, l1, l2) in enumerate(reasons):
        yy = c2y + 66 + i * 74
        els.append(f'<rect x="{RX+16}" y="{yy-12}" width="{RW-32}" height="64" rx="7" fill="#f0fdfa" stroke="#99f6e4" stroke-width="1.2"/>')
        els.append(f'<text x="{RX+28}" y="{yy+6}" font-size="12.8" font-weight="800" fill="#134e4a">✓ {esc(head)}</text>')
        els.append(f'<text x="{RX+28}" y="{yy+24}" font-size="11.5" font-weight="600" fill="#334155">{esc(l1)}</text>')
        els.append(f'<text x="{RX+28}" y="{yy+40}" font-size="11.5" font-weight="600" fill="#334155">{esc(l2)}</text>')

    # Card 3: Praktisk utførelse (graver DP02)
    c3y, c3h = c2y + c2h + 22, MAP_OY + MAP_H - (c2y + c2h + 22)
    els.append(f'<rect x="{RX}" y="{c3y}" width="{RW}" height="{c3h}" rx="10" fill="#fffbeb" stroke="#fcd34d" stroke-width="1.8"/>')
    els.append(f'<text x="{RX+18}" y="{c3y+28}" font-size="14.5" font-weight="800" fill="#92400e">3. PRAKTISK UTFØRELSE FOR GRAVER (DP02)</text>')
    tips = [
        "• Bygg øst-trompeten (R=6 m) med fiberduk N3 + 35–40 cm pukk 0–63 mm",
        "  slik at den bærer 26–32 tonns kran-/betongbiler uten å synke i leira.",
        "• Legg gjerne kjøresterk gressarmering på ytterste 2 m av trompeten —",
        "  ser ut som pen, normal villa-avkjørsel, men tåler full lastebilsving!",
        "• Siste 4 m inn fra asfaltkant: maks 1:20 (5 %) fall, +7 cm rygg mot vei.",
        "• Påvis veilyskabel før graving; hold ≥0,5–0,8 m unna stolpefundamentet.",
        "• Avklar avrundingsradie over kommunal vegskulder med Tønsberg kommune",
        "  (Vei/trafikk) før utvidelse ut mot eksisterende asfaltkant.",
    ]
    for i, t in enumerate(tips):
        els.append(f'<text x="{RX+18}" y="{c3y+54 + i*26}" font-size="12.2" font-weight="700" fill="#78350f">{esc(t)}</text>')

    # Assemble SVG
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#f1f5f9"/>',
        f'<rect x="0" y="0" width="{W}" height="94" fill="#0f172a"/>',
        f'<rect x="0" y="88" width="{W}" height="6" fill="#ea580c"/>',
        f'<text x="36" y="44" font-size="30" font-weight="800" fill="#ffffff">{esc("AVKJØRSELS- & SPORINGSSKISSE (VARETRANSPORT / BYGGEMATERIALER) — M ≈ 1:100")}</text>',
        f'<text x="36" y="74" font-size="16" font-weight="500" fill="#cbd5e1">{esc("Myrteveien 6 (Gnr 140 / Bnr 371, Tønsberg) • Eksakt kjørespor 10 m kranbil (N100) på 4,75 m smal Myrteveien • Øst-trompet R=6,0 m ned bakken")}</text>',
    ]
    svg.extend(els)
    svg.append(f'<text x="36" y="{H - 22}" font-size="13" font-weight="600" fill="#64748b">{esc("Kartgrunnlag: Vestfoldkart 1:500 (19/12-2026) • Statens vegvesen Håndbok N100 (Lastebil L=10,0 m, B=2,55 m) • Til bruk ved dialog med Tønsberg kommune (Vei) og entreprenør DP02")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "skisse_avkjorsel_varetransport_1_100.svg")
    out_png = os.path.join(OUT_DIR, "skisse_avkjorsel_varetransport_1_100.png")
    out_pdf = os.path.join(OUT_DIR, "skisse_avkjorsel_varetransport_1_100.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2200"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Generated:\n  {out_svg}\n  {out_png}\n  {out_pdf}")


if __name__ == "__main__":
    main()
