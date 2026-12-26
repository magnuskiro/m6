#!/usr/bin/env python3
"""
Genererer skalert ingeniørmodell for Innkjøring, Tun, Bilflyt, Koter & Vannhåndtering
på nordsiden av Myrteveien 6 (Gnr 140 / Bnr 371, 3152 Tolvsrød, Tønsberg kommune).

Bygger direkte på kalibrert Vestfoldkart 1:500 (19/12-2026), KB Arkitekter A-001 tre-posisjoner,
Kartverket DTM1 (NN2000) og godkjent Konsolidering-geometri (A-001/A-201/A-301):
  - Panel 1 (Venstre): Skalert plan (~1:200) med eksisterende garasje, treet (rotsone R=2,5 m),
    lyktestolpe, nytt nord-overbygg (5,95×2,10 m), senket øst-kjellertrapp (-0,54 m),
    3 p-plasser + garasjeplass, snusone (Ø 10 m), vare-/betongbil-trasé og overvannspiler.
  - Panel 2 (Øverst høyre): Lengdesnitt A-A (Nord -> Sør: Myrteveien -> Tun -> Nord-portal -> Kjeller).
  - Panel 3 (Midt høyre): Tverrsnitt B-B (Vest -> Øst: Trollheggveien -> Garasje -> Treet -> Tun -> Østplen LOD).
  - Panel 4 (Nederst høyre): Nøkkeltall, kapasitetssjekk og 4-punkts vannsikring.

Utdata:
  - assets/images/drawings/modell_innkjoring_nord.svg
  - assets/images/drawings/modell_innkjoring_nord.png
  - assets/images/drawings/modell_innkjoring_nord.pdf
"""

import base64
import io
import math
import os
import subprocess
from PIL import Image

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
BASE_PNG = os.path.join(OUT_DIR, "vestfoldkart_base_1_500.png")

# Exact calibration on vestfoldkart_base_1_500.png (1900 x 2300 px)
BASE_PPM = 23.62205  # px/m at 1:500
ANG = 17.9           # deg
RAD = math.radians(ANG)
C, S = math.cos(RAD), math.sin(RAD)
HCX, HCY = 883.39, 976.00
RCX = HCX * C - HCY * S
RCY = HCX * S + HCY * C

# Tight crop around Myrteveien + Garage + Tree + Courtyard + North half of house + East lawn
CROP_X0, CROP_Y0 = 140, 55
CROP_X1, CROP_Y1 = 1360, 1275  # 1220 x 1220 px (~51.6 m x 51.6 m)
CROP_W = CROP_X1 - CROP_X0
CROP_H = CROP_Y1 - CROP_Y0

# Final SVG canvas (widescreen 2400 x 1540)
W, H = 2400, 1540
MAP_OX, MAP_OY = 36, 118
MAP_W, MAP_H = 1360, 1360  # scale factor = 1360 / 1220 = 1.11475 -> 26.333 px/m!
SCALE = MAP_W / float(CROP_W)
PPM = BASE_PPM * SCALE

# Right column panels
RX = 1424
RW = 940


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def house_to_base_px(xm, ym):
    rx = RCX + xm * BASE_PPM
    ry = RCY + ym * BASE_PPM
    return (rx * C + ry * S, -rx * S + ry * C)


def hpt(xm, ym):
    """Convert local house coords in meters -> SVG coords inside left map panel."""
    bx, by = house_to_base_px(xm, ym)
    return (MAP_OX + (bx - CROP_X0) * SCALE, MAP_OY + (by - CROP_Y0) * SCALE)


def poly_pts(corners_m):
    return " ".join(f"{hpt(x, y)[0]:.1f},{hpt(x, y)[1]:.1f}" for x, y in corners_m)


def path_pts(pts_m, closed=False):
    parts = [f"M {hpt(pts_m[0][0], pts_m[0][1])[0]:.1f} {hpt(pts_m[0][0], pts_m[0][1])[1]:.1f}"]
    for x, y in pts_m[1:]:
        px, py = hpt(x, y)
        parts.append(f"L {px:.1f} {py:.1f}")
    if closed:
        parts.append("Z")
    return " ".join(parts)


def rect_m(x1, y1, x2, y2):
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def draw_car(els, cx, cy, length=4.7, width=1.85, angle_deg=0.0, fill="#1e293b", stroke="#ffffff", label=None):
    """Draw a sleek top-down car silhouette in local house meter coords (angle_deg: 0 = facing +x east, 90 = facing +y south)."""
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)

    def loc(u, v):
        return hpt(cx + u * ca - v * sa, cy + u * sa + v * ca)

    hl, hw = length / 2.0, width / 2.0
    body = [loc(-hl, -hw), loc(hl, -hw), loc(hl, hw), loc(-hl, hw)]
    pts_str = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in body)
    els.append(f'<polygon points="{pts_str}" fill="{fill}" fill-opacity="0.82" stroke="{stroke}" stroke-width="1.8" stroke-linejoin="round"/>')
    # Windshield & rear glass
    ws = [loc(hl * 0.18, -hw * 0.78), loc(hl * 0.56, -hw * 0.72), loc(hl * 0.56, hw * 0.72), loc(hl * 0.18, hw * 0.78)]
    els.append(f'<polygon points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in ws)}" fill="#bae6fd" fill-opacity="0.85"/>')
    rw = [loc(-hl * 0.65, -hw * 0.72), loc(-hl * 0.35, -hw * 0.76), loc(-hl * 0.35, hw * 0.76), loc(-hl * 0.65, hw * 0.72)]
    els.append(f'<polygon points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in rw)}" fill="#bae6fd" fill-opacity="0.65"/>')
    if label:
        pc = hpt(cx, cy)
        els.append(f'<text x="{pc[0]:.1f}" y="{pc[1]+4:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="#ffffff">{esc(label)}</text>')


def draw_dim(els, p1_m, p2_m, label, color="#dc2626", offset_px=(0, -14)):
    x1, y1 = hpt(*p1_m)
    x2, y2 = hpt(*p2_m)
    mx, my = (x1 + x2) / 2.0 + offset_px[0], (y1 + y2) / 2.0 + offset_px[1]
    els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="2.4" stroke-dasharray="7,4"/>')
    els.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="4.2" fill="{color}"/>')
    els.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.2" fill="{color}"/>')
    bw = max(64, len(label) * 8.2 + 16)
    els.append(f'<rect x="{mx - bw/2:.1f}" y="{my - 13:.1f}" width="{bw:.1f}" height="23" rx="5" fill="#ffffff" fill-opacity="0.95" stroke="{color}" stroke-width="1.6"/>')
    els.append(f'<text x="{mx:.1f}" y="{my + 3.5:.1f}" text-anchor="middle" font-size="13.5" font-weight="800" fill="{color}">{esc(label)}</text>')


def draw_kote_pill(els, pos_m, text, bg="#ffffff", fg="#0f172a", stroke="#334155", offset_px=(0, 0)):
    px, py = hpt(*pos_m)
    px += offset_px[0]
    py += offset_px[1]
    bw = max(56, len(text) * 7.5 + 14)
    els.append(f'<rect x="{px - bw/2:.1f}" y="{py - 11:.1f}" width="{bw:.1f}" height="21" rx="4" fill="{bg}" fill-opacity="0.96" stroke="{stroke}" stroke-width="1.4"/>')
    els.append(f'<text x="{px:.1f}" y="{py + 3.5:.1f}" text-anchor="middle" font-size="12.2" font-weight="800" fill="{fg}">{esc(text)}</text>')


def draw_water_arrow(els, p1_m, p2_m, label=None, offset_px=(0, -8)):
    x1, y1 = hpt(*p1_m)
    x2, y2 = hpt(*p2_m)
    els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#0284c7" stroke-width="3.2" marker-end="url(#arrowBlue)"/>')
    if label:
        mx, my = (x1 + x2) / 2.0 + offset_px[0], (y1 + y2) / 2.0 + offset_px[1]
        bw = len(label) * 7.2 + 12
        els.append(f'<rect x="{mx - bw/2:.1f}" y="{my - 10:.1f}" width="{bw:.1f}" height="19" rx="4" fill="#e0f2fe" fill-opacity="0.95" stroke="#0284c7" stroke-width="1.1"/>')
        els.append(f'<text x="{mx:.1f}" y="{my + 3.5:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0369a1">{esc(label)}</text>')


def draw_profile_panel(els, ox, oy, pw, ph, title, subtitle, x_range, y_range, curves, markers, zones, notes):
    """Draw a clean engineering elevation profile with dual NN2000 (left) and KB C-kote (right) axes."""
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="{ph}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="52" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{ox}" y="{oy+42}" width="{pw}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{ox+18}" y="{oy+24}" font-size="16" font-weight="800" fill="#ffffff">{esc(title)}</text>')
    els.append(f'<text x="{ox+18}" y="{oy+43}" font-size="12" font-weight="500" fill="#94a3b8">{esc(subtitle)}</text>')

    gx0, gy0 = ox + 66, oy + 72
    gx1, gy1 = ox + pw - 74, oy + ph - 58
    gw, gh = gx1 - gx0, gy1 - gy0
    xmin, xmax = x_range
    ymin, ymax = y_range

    def px(xm):
        return gx0 + (xm - xmin) / (xmax - xmin) * gw

    def py(zm):
        return gy1 - (zm - ymin) / (ymax - ymin) * gh

    # Background plot area
    els.append(f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>')

    # Highlighted vertical zones (e.g., Garage, Tree Root Zone, Courtyard, East Lawn LOD)
    for zx1, zx2, zfill, zlbl, zcol in zones:
        x_a, x_b = px(zx1), px(zx2)
        els.append(f'<rect x="{x_a:.1f}" y="{gy0}" width="{x_b - x_a:.1f}" height="{gh}" fill="{zfill}" fill-opacity="0.32"/>')
        els.append(f'<text x="{(x_a+x_b)/2:.1f}" y="{gy0+15}" text-anchor="middle" font-size="11" font-weight="800" fill="{zcol}">{esc(zlbl)}</text>')

    # Horizontal gridlines (every 0.5 m)
    z = math.ceil(ymin * 2) / 2.0
    while z <= ymax + 1e-6:
        y = py(z)
        major = abs(z - round(z)) < 1e-6
        els.append(f'<line x1="{gx0}" y1="{y:.1f}" x2="{gx1}" y2="{y:.1f}" stroke="{"#cbd5e1" if major else "#e2e8f0"}" stroke-width="{"1.2" if major else "0.8"}" stroke-dasharray="{"" if major else "3,3"}"/>')
        if major:
            els.append(f'<text x="{gx0-8}" y="{y+4:.1f}" text-anchor="end" font-size="11.5" font-weight="700" fill="#334155">+{z:.0f},0</text>')
            els.append(f'<text x="{gx1+8}" y="{y+4:.1f}" text-anchor="start" font-size="11.2" font-weight="700" fill="#0369a1">C+{z+0.7:.1f}</text>')
        z += 0.5

    # Axis titles
    els.append(f'<text x="{gx0-46}" y="{(gy0+gy1)/2:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="#334155" transform="rotate(-90 {gx0-46} {(gy0+gy1)/2:.1f})">DTM1 (NN2000)</text>')
    els.append(f'<text x="{gx1+58}" y="{(gy0+gy1)/2:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="#0369a1" transform="rotate(90 {gx1+58} {(gy0+gy1)/2:.1f})">Byggesak C-kote</text>')

    # Vertical gridlines (every 5 m)
    step = 5
    xv = math.ceil(xmin / step) * step
    while xv <= xmax + 1e-6:
        x = px(xv)
        els.append(f'<line x1="{x:.1f}" y1="{gy0}" x2="{x:.1f}" y2="{gy1}" stroke="#e2e8f0" stroke-width="0.9"/>')
        els.append(f'<text x="{x:.1f}" y="{gy1+16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#475569">{xv:.0f} m</text>')
        xv += step

    # Curves (filled ground or line)
    for curve in curves:
        pts = [(px(x), py(z)) for x, z in curve["pts"]]
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        if curve.get("fill"):
            dfill = d + f" L {pts[-1][0]:.1f} {gy1:.1f} L {pts[0][0]:.1f} {gy1:.1f} Z"
            els.append(f'<path d="{dfill}" fill="{curve["fill"]}" fill-opacity="{curve.get("fill_opacity", 0.2)}"/>')
        dash = f' stroke-dasharray="{curve["dash"]}"' if curve.get("dash") else ""
        els.append(f'<path d="{d}" fill="none" stroke="{curve["stroke"]}" stroke-width="{curve.get("width", 2.8)}"{dash} stroke-linejoin="round"/>')

    # Markers & callouts
    for m in markers:
        mx, my = px(m["x"]), py(m["z"])
        els.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4.5" fill="{m["color"]}" stroke="#ffffff" stroke-width="1.5"/>')
        tx, ty = mx + m.get("dx", 0), my + m.get("dy", -12)
        anchor = m.get("anchor", "middle")
        els.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="11.5" font-weight="800" fill="{m["color"]}">{esc(m["label"])}</text>')

    # Footer note strip
    els.append(f'<rect x="{ox+14}" y="{oy+ph-34}" width="{pw-28}" height="24" rx="5" fill="#f1f5f9"/>')
    els.append(f'<text x="{ox+24}" y="{oy+ph-18}" font-size="11.8" font-weight="700" fill="#1e293b">{esc(notes)}</text>')


def main():
    # Prepare tightly cropped base map image as embedded PNG
    im = Image.open(BASE_PNG).convert("RGB")
    crop = im.crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1))
    buf = io.BytesIO()
    crop.save(buf, format="PNG", optimize=True)
    b64_map = base64.b64encode(buf.getvalue()).decode("ascii")

    els = []

    # --- DEFS ---
    els.append(f'''<defs>
      <clipPath id="mapClip"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="8"/></clipPath>
      <pattern id="lodHatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
        <line x1="0" y1="0" x2="0" y2="12" stroke="#0d9488" stroke-width="2.2" stroke-opacity="0.35"/>
      </pattern>
      <marker id="arrowBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284c7"/>
      </marker>
      <marker id="arrowGreen" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
      </marker>
      <marker id="arrowOrange" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
      </marker>
    </defs>''')

    # =========================================================================
    # PANEL 1 (LEFT): SCALED PLAN (~1:200) ON VESTFOLDKART 19/12-2026
    # =========================================================================
    els.append(f'<g clip-path="url(#mapClip)">')
    els.append(f'<image xlink:href="data:image/png;base64,{b64_map}" href="data:image/png;base64,{b64_map}" x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" opacity="0.88"/>')

    # 1) EAST LAWN LOD INFILTRATION ZONE (east of courtyard, sloping +25.0 -> +23.5!)
    lod_poly = [
        (9.2, -25.0), (15.5, -24.0), (16.5, -14.5), (12.5, -7.5), (7.5, -7.5), (9.2, -12.0)
    ]
    els.append(f'<polygon points="{poly_pts(lod_poly)}" fill="url(#lodHatch)" stroke="#0d9488" stroke-width="2.0" stroke-dasharray="8,5"/>')

    # 2) PLANNED COURTYARD / PIAZZA DRIVING & WELCOME SURFACE (~265 m²)
    #    - Synced 100 % with skisse_avkjorsel_varetransport_1_100.png:
    #      * 6.0 m driveway neck at property line (x=-4.6..+1.6)
    #      * PRIMARY EASTWARD TRUMPET R=6.0 m DOWN THE SLOPE along Myrteveien shoulder (x=+1.6 -> +6.8 at asphalt, 1.8 m clear of lamppost from swept path!)
    #      * Secondary WEST fillet R=4.0 m (x=-4.6 -> -7.5 at asphalt, reinforced grass-grid)
    #    - Opens into the framed "PORTROM / PIAZZA" + flat 4-5 m east trailer backing pocket in the 4.1 m gap!
    # Eastward delivery trumpet down the slope (amber/green highlight in road shoulder north of lamppost!)
    east_trumpet = [(1.6, -31.5), (2.4, -33.2), (4.2, -34.2), (6.8, -34.9), (1.4, -35.3)]
    els.append(f'<polygon points="{poly_pts(east_trumpet)}" fill="#fed7aa" fill-opacity="0.62" stroke="#ea580c" stroke-width="2.2" stroke-dasharray="6,4"/>')

    driveway_poly = [
        (-7.4, -36.0),   # Secondary west fillet R=4.0 m at Myrteveien asphalt
        (6.8, -34.9),    # PRIMARY EASTWARD TRUMPET R=6.0 m down the slope!
        (4.2, -34.2),    # Curves cleanly NORTH of lamppost (1.8 m clear of swept path, >=0.5 m clear of foundation!)
        (2.4, -33.2),
        (1.6, -31.5),
        (2.4, -28.0),
        (4.8, -24.5),    # Smooth NE sweep
        (10.0, -22.5),   # Future 6.9x9.9 garage footprint at y=-22.9..-13.0!
        (10.0, -13.0),
        (9.5, -13.0),    # Flat graded 5 m trailer backing pocket in the 4.07 m gap (clear of ALT 4 at y=-8.93)!
        (9.5, -8.93),
        (4.33, -8.93),
        (4.33, -10.6),
        (-2.2, -10.6),   # Framed piazza south edge (north of welcome strip!)
        (-3.7, -13.5),   # Drives cleanly ~1.0 m east of beech trunk bark (existing driven zone -> permeable no-dig paving -> 8.1-9.65 m apron!)
        (-3.8, -18.2),
        (-5.0, -18.8),   # Apron to existing garage G1 today
        (-5.4, -22.8),
        (-4.6, -31.5),
        (-5.4, -33.8),
    ]
    els.append(f'<polygon points="{poly_pts(driveway_poly)}" fill="#e2e8f0" fill-opacity="0.74" stroke="#475569" stroke-width="2.4"/>')

    # Flat graded trailer backing pocket highlight in the 4.07 m gap (between ALT 4 y=-8.93 and garage south wall y=-13.00!)
    pocket_poly = [(4.33, -13.0), (9.5, -13.0), (9.5, -8.93), (4.33, -8.93)]
    els.append(f'<polygon points="{poly_pts(pocket_poly)}" fill="#f3e8ff" fill-opacity="0.65" stroke="#7c3aed" stroke-width="2.0" stroke-dasharray="6,4"/>')

    # Subtle warm stone-piazza highlight inside the framed portrom between beech tree (-3.7), house portal & west garage doors (+4.33)!
    piazza_poly = [(-3.7, -22.5), (4.2, -22.5), (4.2, -10.6), (-3.5, -10.6)]
    els.append(f'<polygon points="{poly_pts(piazza_poly)}" fill="#fde68a" fill-opacity="0.24" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6,4"/>')

    # 3) PEDESTRIAN WELCOME PLAZA & STEP-FREE PATH TO TROLLHEGGVEIEN (separated from cars!)
    ped_plaza = [
        (-4.8, -10.6), (4.5, -10.6), (4.5, -7.93), (-1.62, -7.93), (-1.62, -5.83), (-4.8, -5.83)
    ]
    els.append(f'<polygon points="{poly_pts(ped_plaza)}" fill="#fef3c7" fill-opacity="0.82" stroke="#b45309" stroke-width="2.0"/>')
    # Step-free west garden path to Trollheggveien (bins/mailbox, C+26,4)
    west_path = [(-4.8, -8.8), (-9.5, -8.5), (-14.5, -9.8), (-19.2, -11.0)]
    els.append(f'<path d="{path_pts(west_path)}" fill="none" stroke="#d97706" stroke-width="{1.3 * PPM:.1f}" stroke-opacity="0.35" stroke-linecap="round"/>')
    els.append(f'<path d="{path_pts(west_path)}" fill="none" stroke="#b45309" stroke-width="2.4" stroke-dasharray="8,5" stroke-linecap="round"/>')

    # 4) EXISTING GARAGE (NV, 7.6 x 4.3 m, exact calibrated Vestfoldkart corners!)
    gar_poly = [(-13.15, -21.31), (-5.60, -22.32), (-5.04, -18.04), (-12.59, -17.04)]
    els.append(f'<polygon points="{poly_pts(gar_poly)}" fill="#fb923c" fill-opacity="0.78" stroke="#9a3412" stroke-width="2.8"/>')
    # Garage east door highlight
    els.append(f'<line x1="{hpt(-5.45, -21.2)[0]:.1f}" y1="{hpt(-5.45, -21.2)[1]:.1f}" x2="{hpt(-5.18, -19.1)[0]:.1f}" y2="{hpt(-5.18, -19.1)[1]:.1f}" stroke="#0f172a" stroke-width="5.5"/>')
    # Garage label pill cleanly NORTH of garage (zero overlap with G1 car silhouette!)
    gc = hpt(-9.6, -24.4)
    els.append(f'<rect x="{gc[0]-92:.1f}" y="{gc[1]-21:.1f}" width="184" height="39" rx="6" fill="#fff7ed" fill-opacity="0.96" stroke="#9a3412" stroke-width="1.8"/>')
    els.append(f'<text x="{gc[0]:.1f}" y="{gc[1]-4:.1f}" text-anchor="middle" font-size="12.5" font-weight="800" fill="#431407">EKSIST. GARASJE (G1)</text>')
    els.append(f'<text x="{gc[0]:.1f}" y="{gc[1]+12:.1f}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#9a3412">7,6 × 4,3 m (~28 m²) • Port mot Ø</text>')

    # 5) HOUSE + NEW NORTH EXTENSION + SUNKEN BASEMENT STAIRWELL + WEST WING + NV BALCONY
    # Existing main house
    els.append(f'<polygon points="{poly_pts(rect_m(-4.33, -5.83, 4.33, 5.83))}" fill="#fde68a" fill-opacity="0.65" stroke="#0f172a" stroke-width="3.0"/>')
    # New North Extension (5.95 x 2.10 m) + optional ALT 4 (+1.00 m -> y=-8.93 m, dashed!)
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -7.93, 4.33, -5.83))}" fill="#ef4444" fill-opacity="0.48" stroke="#b91c1c" stroke-width="3.0"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -8.93, 4.33, -7.93))}" fill="#f59e0b" fill-opacity="0.28" stroke="#b45309" stroke-width="2.2" stroke-dasharray="6,4"/>')
    els.append(f'<line x1="{hpt(0.93, -8.93)[0]:.1f}" y1="{hpt(0.93, -8.93)[1]:.1f}" x2="{hpt(0.93, -5.83)[0]:.1f}" y2="{hpt(0.93, -5.83)[1]:.1f}" stroke="#991b1b" stroke-width="2.0" stroke-dasharray="4,3"/>')
    # Entrance door marker on north portal + FLAT Z=0.00 east groventré/bod door (no concrete pit!)
    els.append(f'<line x1="{hpt(-0.95, -7.93)[0]:.1f}" y1="{hpt(-0.95, -7.93)[1]:.1f}" x2="{hpt(0.35, -7.93)[0]:.1f}" y2="{hpt(0.35, -7.93)[1]:.1f}" stroke="#0f172a" stroke-width="5.5"/>')
    els.append(f'<line x1="{hpt(4.33, -7.65)[0]:.1f}" y1="{hpt(4.33, -7.65)[1]:.1f}" x2="{hpt(4.33, -6.55)[0]:.1f}" y2="{hpt(4.33, -6.55)[1]:.1f}" stroke="#059669" stroke-width="5.5"/>')
    # West wing 2-story + NV cantilevered glass balcony
    els.append(f'<polygon points="{poly_pts(rect_m(-7.33, -2.38, -4.33, 2.39))}" fill="#ef4444" fill-opacity="0.42" stroke="#b91c1c" stroke-width="2.6"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-7.33, -3.97, -4.33, -2.38))}" fill="#38bdf8" fill-opacity="0.42" stroke="#0369a1" stroke-width="2.2" stroke-dasharray="6,3"/>')
    # 3 east basement lightwells
    for y1_p, y2_p in [(1.40, 2.60), (4.50, 5.70)]:
        els.append(f'<polygon points="{poly_pts(rect_m(4.33, -5.83 + y1_p, 5.08, -5.83 + y2_p))}" fill="#38bdf8" fill-opacity="0.55" stroke="#0369a1" stroke-width="1.8"/>')

    hc = hpt(0.0, -1.2)
    els.append(f'<text x="{hc[0]:.1f}" y="{hc[1]-10:.1f}" text-anchor="middle" font-size="16" font-weight="800" fill="#0f172a">MYRTEVEIEN 6</text>')
    els.append(f'<text x="{hc[0]:.1f}" y="{hc[1]+9:.1f}" text-anchor="middle" font-size="11.8" font-weight="700" fill="#1e293b">1. etg: +26,1 (C+26,8)</text>')
    els.append(f'<text x="{hc[0]:.1f}" y="{hc[1]+26:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#475569">Planert: +25,7 (C+26,4)</text>')

    # 6) 2 FULL-SIZE 5.0x2.0 m SUV BAYS (P1, P2) INSIDE FUTURE 6.9x9.9 m GARAGE + WORKBENCH + SOUTH SYKKELBOD + G1!
    #    Garage footprint shifted 1.0 m north (y=-22.90..-13.00) -> EXACT 4.07 m gap to ALT 4 (-8.93), ~10.3 m to Myrteveien!
    #    - 1.01 Garasje (y=-22.90..-16.00 = 6.9 m wide -> 2x 2.75 m insulated SUV doors H=2.4 m, full door swing + 0.65 m east workbench!)
    #    - 1.02 Sykkelbod (y=-16.00..-13.00 = 3.0 m -> ~17 m² bod, door FAR WEST on SOUTH wall x=+4.7..+5.6 -> 4 m straight walk to Groventré!)
    bay_ys = [(-22.40, -19.20, "P1 (5m)"), (-19.20, -16.00, "P2 (5m)")]
    for y1, y2, plbl in bay_ys:
        els.append(f'<polygon points="{poly_pts(rect_m(4.55, y1, 10.10, y2))}" fill="#10b981" fill-opacity="0.22" stroke="#047857" stroke-width="1.8" stroke-dasharray="5,3"/>')
        draw_car(els, 7.25, (y1 + y2) / 2.0, length=5.0, width=2.00, angle_deg=180, fill="#0f766e", stroke="#ecfdf5", label=plbl)
    # 0.65 m deep workbench along east inner wall of garage bay (x=10.35..11.00, y=-22.5..-16.2)
    els.append(f'<polygon points="{poly_pts(rect_m(10.35, -22.5, 11.00, -16.2))}" fill="#f59e0b" fill-opacity="0.55" stroke="#b45309" stroke-width="1.6"/>')
    # South Sykkelbod (y=-16.0..-13.0, x=4.33..11.23)
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -16.0, 11.23, -13.0))}" fill="#dbeafe" fill-opacity="0.45" stroke="#1d4ed8" stroke-width="1.8" stroke-dasharray="5,3"/>')
    bc_lbl = hpt(7.9, -14.5)
    els.append(f'<text x="{bc_lbl[0]:.1f}" y="{bc_lbl[1]+4:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a8a">BOD / SYKLER (~17 m²)</text>')
    # 5.0x2.0 m car parked inside G1
    draw_car(els, -8.8, -19.8, length=5.0, width=2.00, angle_deg=-8, fill="#7c2d12", stroke="#ffedd5", label="G1 (5m)")

    # 6b) FUTURE 6.9 x 9.9 m GARAGE (x=+4.33..+11.23, y=-22.90..-13.00 -> EXACT 4.07 m GAP TO ALT 4, ~10.3 m TO MYRTEVEIEN!)
    ne_ramp_poly = [
        (7.8, -22.9),    # North-gable NE port west edge
        (11.23, -22.9),  # Garage NE corner
        (11.23, -19.3),  # East-wall NE port south edge
        (15.2, -19.8),   # Smooth curve onto lower east lawn (+23.3-+23.7)
        (17.5, -24.8),   # Sloping gently NE toward lower Myrteveien (+24.0-+24.3)
        (15.2, -31.8),   # Optional NE ramp mouth toward lower Myrteveien (+24.3, 6-7.5 %)
        (11.2, -31.8),
        (11.8, -26.5),
        (7.8, -25.5),
    ]
    els.append(f'<polygon points="{poly_pts(ne_ramp_poly)}" fill="#fed7aa" fill-opacity="0.48" stroke="#ea580c" stroke-width="2.0" stroke-dasharray="8,5"/>')

    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -22.9, 11.23, -13.0))}" fill="#6366f1" fill-opacity="0.12" stroke="#4f46e5" stroke-width="3.0" stroke-dasharray="11,6"/>')
    # Dashed alignment line showing east wall of house aligned with west wall of future garage!
    ax1, ax2 = hpt(4.33, -23.5), hpt(4.33, -5.83)
    els.append(f'<line x1="{ax1[0]:.1f}" y1="{ax1[1]:.1f}" x2="{ax2[0]:.1f}" y2="{ax2[1]:.1f}" stroke="#4f46e5" stroke-width="1.6" stroke-dasharray="4,4" stroke-opacity="0.7"/>')
    # 2x WIDE insulated SUV garage doors (2.75 m wide x 2.40 m high) on west wall (BOTH cleanly north of beech trunk y=-16.03!)
    for dy1, dy2 in [(-22.15, -19.40), (-18.90, -16.15)]:
        p_d1, p_d2 = hpt(4.33, dy1), hpt(4.33, dy2)
        els.append(f'<line x1="{p_d1[0]:.1f}" y1="{p_d1[1]:.1f}" x2="{p_d2[0]:.1f}" y2="{p_d2[1]:.1f}" stroke="#4f46e5" stroke-width="5.6"/>')
    # Bod side door FAR WEST on SOUTH wall (x=+4.70..+5.65, y=-13.00) + short straight walk arrow to Groventré!
    sd1, sd2 = hpt(4.70, -13.0), hpt(5.65, -13.0)
    els.append(f'<line x1="{sd1[0]:.1f}" y1="{sd1[1]:.1f}" x2="{sd2[0]:.1f}" y2="{sd2[1]:.1f}" stroke="#059669" stroke-width="6.0"/>')
    walk_bod = [(5.15, -12.9), (5.0, -10.5), (4.5, -7.4)]
    els.append(f'<path d="{path_pts(walk_bod)}" fill="none" stroke="#059669" stroke-width="2.6" stroke-dasharray="5,4"/>')
    # Basement port markers in NE corner (Primary: north gable NE x=8.2..10.9; Alt: east wall NE y=-22.4..-19.7)
    pn1, pn2 = hpt(8.2, -22.9), hpt(10.9, -22.9)
    els.append(f'<line x1="{pn1[0]:.1f}" y1="{pn1[1]:.1f}" x2="{pn2[0]:.1f}" y2="{pn2[1]:.1f}" stroke="#ea580c" stroke-width="6.0"/>')
    pe1, pe2 = hpt(11.23, -22.4), hpt(11.23, -19.7)
    els.append(f'<line x1="{pe1[0]:.1f}" y1="{pe1[1]:.1f}" x2="{pe2[0]:.1f}" y2="{pe2[1]:.1f}" stroke="#ea580c" stroke-width="4.5" stroke-dasharray="5,3"/>')
    # Curved flow arrows out of NE basement port
    ne_flow_road = [(9.6, -22.7), (11.5, -25.4), (13.4, -30.2)]
    els.append(f'<path d="{path_pts(ne_flow_road)}" fill="none" stroke="#ea580c" stroke-width="3.0" stroke-dasharray="6,4" marker-end="url(#arrowOrange)"/>')
    ne_flow_lawn = [(11.4, -21.0), (14.8, -21.0)]
    els.append(f'<path d="{path_pts(ne_flow_lawn)}" fill="none" stroke="#ea580c" stroke-width="2.6" stroke-dasharray="5,4" marker-end="url(#arrowOrange)"/>')

    # Label pill placed cleanly north of future garage
    fg_lbl = hpt(7.2, -25.0)
    els.append(f'<rect x="{fg_lbl[0]-124:.1f}" y="{fg_lbl[1]-22:.1f}" width="248" height="42" rx="6" fill="#eef2ff" fill-opacity="0.96" stroke="#4f46e5" stroke-width="1.8"/>')
    els.append(f'<text x="{fg_lbl[0]:.1f}" y="{fg_lbl[1]-4:.1f}" text-anchor="middle" font-size="11.6" font-weight="800" fill="#312e81">FREMTIDIG GARASJE (6,9 × 9,9 m)</text>')
    els.append(f'<text x="{fg_lbl[0]:.1f}" y="{fg_lbl[1]+12:.1f}" text-anchor="middle" font-size="10.0" font-weight="700" fill="#4338ca">2× 2,75×2,4 m SUV-porter • Benk Ø • Bod-dør SV</text>')

    # NE basement port callout pill (placed cleanly in NE open area)
    ne_lbl = hpt(14.8, -27.8)
    els.append(f'<rect x="{ne_lbl[0]-92:.1f}" y="{ne_lbl[1]-21:.1f}" width="184" height="40" rx="6" fill="#fff7ed" fill-opacity="0.96" stroke="#ea580c" stroke-width="1.7"/>')
    els.append(f'<text x="{ne_lbl[0]:.1f}" y="{ne_lbl[1]-4:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#9a3412">Kjellerport NØ (+23,25)</text>')
    els.append(f'<text x="{ne_lbl[0]:.1f}" y="{ne_lbl[1]+12:.1f}" text-anchor="middle" font-size="10.2" font-weight="700" fill="#c2410c">6–7,5 % rampe NØ / rett på plen</text>')

    # Ø110 conduit stub from house/north ext to SW corner of future garage (x=4.33, y=-13.0)
    conduit_pts = [(2.6, -8.93), (3.4, -11.0), (4.33, -13.0)]
    els.append(f'<path d="{path_pts(conduit_pts)}" fill="none" stroke="#dc2626" stroke-width="3.0" stroke-dasharray="5,4"/>')
    c_end = hpt(4.33, -13.0)
    els.append(f'<circle cx="{c_end[0]:.1f}" cy="{c_end[1]:.1f}" r="5.5" fill="#dc2626" stroke="#ffffff" stroke-width="1.6"/>')

    # 7) 5+5 m CAR + TRAILER MANEUVER & BACKING POCKET IN 4.07 m GAP!
    draw_car(els, 7.0, -11.0, length=4.2, width=2.0, angle_deg=0, fill="#7c3aed", stroke="#f3e8ff", label="5m HENGER")
    th1, th2 = hpt(4.9, -11.0), hpt(3.8, -11.3)
    els.append(f'<line x1="{th1[0]:.1f}" y1="{th1[1]:.1f}" x2="{th2[0]:.1f}" y2="{th2[1]:.1f}" stroke="#5b21b6" stroke-width="3.2"/>')
    tr_swing = [(-1.8, -35.8), (-1.2, -26.0), (-0.8, -14.5), (-3.8, -11.8)]
    els.append(f'<path d="{path_pts(tr_swing)}" fill="none" stroke="#7c3aed" stroke-width="2.6" stroke-dasharray="6,4"/>')
    tr_rev = [(-3.8, -11.8), (1.2, -11.4), (5.0, -11.0)]
    els.append(f'<path d="{path_pts(tr_rev)}" fill="none" stroke="#7c3aed" stroke-width="2.8" stroke-dasharray="3,4"/>')
    # Turning circle inside Piazza
    tc = hpt(0.6, -17.5)
    els.append(f'<circle cx="{tc[0]:.1f}" cy="{tc[1]:.1f}" r="{4.5 * PPM:.1f}" fill="#10b981" fill-opacity="0.08" stroke="#059669" stroke-width="2.0" stroke-dasharray="10,6"/>')

    # 8) VEHICLE FLOW ARROWS (DELIVERY 10 m TRUCK EASTWARD TRUMPET + PASSENGER CAR!)
    delivery_out = [(0.6, -15.5), (0.2, -23.0), (-1.2, -29.8), (0.6, -34.2), (7.2, -37.2)]
    els.append(f'<path d="{path_pts(delivery_out)}" fill="none" stroke="#ea580c" stroke-width="4.0" stroke-opacity="0.85" stroke-dasharray="12,6" marker-end="url(#arrowOrange)"/>')
    car_in = [(-2.2, -36.5), (-1.4, -29.0), (0.2, -23.0), (1.2, -18.0), (3.8, -17.5)]
    els.append(f'<path d="{path_pts(car_in)}" fill="none" stroke="#059669" stroke-width="3.2" marker-end="url(#arrowGreen)"/>')
    draw_car(els, 1.5, -12.3, length=4.8, width=1.95, angle_deg=140, fill="#5b21b6", stroke="#f3e8ff", label="5m BIL")

    # 9) THE BEECH TREE (BØK — exact KB A-001 position: x=-5.22, y=-16.03) + R=6.0 m NO-DIG ROOT ZONE!
    tx, ty = hpt(-5.22, -16.03)
    # 6.0 m REALISTIC BØK root protection zone (NO DEEP EXCAVATION! Existing driven east strip = permeable no-dig paving!)
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{6.0 * PPM:.1f}" fill="#fef3c7" fill-opacity="0.28" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="9,5"/>')
    # Crown (Ø 8.0 m translucent green for mature tall beech tree framing the piazza!)
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{4.0 * PPM:.1f}" fill="#16a34a" fill-opacity="0.36" stroke="#15803d" stroke-width="2.4"/>')
    # Trunk center
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="7.5" fill="#78350f" stroke="#ffffff" stroke-width="2.2"/>')
    # Tree label pill (placed cleanly west over open lawn south of garage)
    tl = hpt(-13.6, -15.2)
    els.append(f'<line x1="{tl[0]+78:.1f}" y1="{tl[1]-2:.1f}" x2="{tx-12:.1f}" y2="{ty:.1f}" stroke="#b91c1c" stroke-width="1.8"/>')
    els.append(f'<rect x="{tl[0]-98:.1f}" y="{tl[1]-24:.1f}" width="196" height="46" rx="6" fill="#ffffff" fill-opacity="0.97" stroke="#dc2626" stroke-width="2.0"/>')
    els.append(f'<text x="{tl[0]:.1f}" y="{tl[1]-5:.1f}" text-anchor="middle" font-size="12.5" font-weight="800" fill="#991b1b">GAMMEL BØK (beholdes!)</text>')
    els.append(f'<text x="{tl[0]:.1f}" y="{tl[1]+13:.1f}" text-anchor="middle" font-size="10.4" font-weight="700" fill="#b45309">R=6 m gravefri • No-dig stein Ø</text>')

    # Big east tree (x=+13.66, y=-11.56)
    etx, ety = hpt(13.66, -11.56)
    els.append(f'<circle cx="{etx:.1f}" cy="{ety:.1f}" r="{3.6 * PPM:.1f}" fill="#16a34a" fill-opacity="0.32" stroke="#15803d" stroke-width="2.0"/>')
    els.append(f'<circle cx="{etx:.1f}" cy="{ety:.1f}" r="5.5" fill="#78350f" stroke="#ffffff" stroke-width="1.6"/>')
    els.append(f'<text x="{etx:.1f}" y="{ety+4:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#14532d">Stort tre Ø</text>')

    # Lamppost on Myrteveien (x=+3.06, y=-32.36 — 1.8 m clear of delivery truck swept path, >=0.5 m from curb!)
    lpx, lpy = hpt(3.06, -32.36)
    els.append(f'<circle cx="{lpx:.1f}" cy="{lpy:.1f}" r="9" fill="#facc15" stroke="#0f172a" stroke-width="2.4"/>')
    els.append(f'<rect x="{lpx+14:.1f}" y="{lpy-16:.1f}" width="176" height="34" rx="5" fill="#ffffff" fill-opacity="0.96" stroke="#0f172a" stroke-width="1.5"/>')
    els.append(f'<text x="{lpx+102:.1f}" y="{lpy-1:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">Lyktestolpe (beholdes)</text>')
    els.append(f'<text x="{lpx+102:.1f}" y="{lpy+13:.1f}" text-anchor="middle" font-size="10.0" font-weight="700" fill="#15803d">1,8 m fra spor • ≥0,5 m kant</text>')

    # Eastward delivery trumpet callout (cleanly above Myrteveien east!)
    fl_lbl = hpt(8.2, -34.8)
    els.append(f'<rect x="{fl_lbl[0]-86:.1f}" y="{fl_lbl[1]-36:.1f}" width="172" height="34" rx="5" fill="#fff7ed" fill-opacity="0.96" stroke="#ea580c" stroke-width="1.6"/>')
    els.append(f'<text x="{fl_lbl[0]:.1f}" y="{fl_lbl[1]-21:.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#9a3412">Øst-trompet R=6,0 m</text>')
    els.append(f'<text x="{fl_lbl[0]:.1f}" y="{fl_lbl[1]-7:.1f}" text-anchor="middle" font-size="9.8" font-weight="700" fill="#c2410c">Ned bakken (varelevering 10 m)</text>')

    # 10) STORMWATER & DRAINAGE OVERLAY (BLUE ARROWS + FUTURE GARAGE DRAIN LINE + SUMP!)
    # Cutoff crown/slot at Myrteveien entrance (prevents road water from entering!)
    p_c1, p_c2 = hpt(-4.6, -32.8), hpt(1.6, -32.8)
    els.append(f'<line x1="{p_c1[0]:.1f}" y1="{p_c1[1]:.1f}" x2="{p_c2[0]:.1f}" y2="{p_c2[1]:.1f}" stroke="#0284c7" stroke-width="4.5" stroke-dasharray="6,4"/>')
    # Surface runoff arrows
    draw_water_arrow(els, (-2.0, -29.6), (3.8, -28.6), "2,5 % fall NØ → plen", offset_px=(6, -15))
    draw_water_arrow(els, (-1.8, -23.0), (3.2, -22.2), "2,5 % fall Ø", offset_px=(-6, -13))
    draw_water_arrow(els, (10.5, -19.2), (14.2, -18.8))
    draw_water_arrow(els, (-0.2, -8.5), (2.5, -10.4), "≥2 % vekk fra hus", offset_px=(-16, -15))

    # SEPARATE SYSTEM 1 (DRENS — DARK NAVY): Foundation drain -> lowered Drenskum (-15 cm, KUN rent drensvann!) -> gravity outlet east!
    drens_pts = [(4.33, -7.2), (8.2, -6.2), (12.6, -5.8)]
    els.append(f'<path d="{path_pts(drens_pts)}" fill="none" stroke="#1e3a8a" stroke-width="3.2" stroke-dasharray="3,4"/>')
    dk = hpt(8.2, -6.2)
    els.append(f'<circle cx="{dk[0]:.1f}" cy="{dk[1]:.1f}" r="8.5" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.0"/>')
    els.append(f'<rect x="{dk[0]+14:.1f}" y="{dk[1]-17:.1f}" width="212" height="36" rx="5" fill="#eff6ff" fill-opacity="0.96" stroke="#1e3a8a" stroke-width="1.6"/>')
    els.append(f'<text x="{dk[0]+120:.1f}" y="{dk[1]-2:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a8a">1) Senket drenskum (-15 cm)</text>')
    els.append(f'<text x="{dk[0]+120:.1f}" y="{dk[1]+13:.1f}" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1d4ed8">KUN grunnmursdren (TEK17 § 13-14)</text>')

    # SEPARATE SYSTEM 2 (OVERVANN — CYAN): Tight Ø110 pipe from port-drensrenne + trappesluk + roof downspouts -> OWN steinkiste/LOD east!
    ov_port = [(3.7, -21.2), (3.7, -12.2), (5.0, -9.2), (12.8, -8.5)]
    els.append(f'<path d="{path_pts(ov_port)}" fill="none" stroke="#0891b2" stroke-width="3.4" stroke-dasharray="8,4"/>')
    ov_stair = [(5.0, -7.2), (5.8, -8.8), (12.8, -8.5)]
    els.append(f'<path d="{path_pts(ov_stair)}" fill="none" stroke="#0891b2" stroke-width="3.0" stroke-dasharray="8,4"/>')
    st_k = hpt(12.8, -8.5)
    els.append(f'<rect x="{st_k[0]-9:.1f}" y="{st_k[1]-9:.1f}" width="18" height="18" rx="3" fill="#06b6d4" stroke="#ffffff" stroke-width="2.0"/>')
    els.append(f'<rect x="{st_k[0]+14:.1f}" y="{st_k[1]-17:.1f}" width="198" height="36" rx="5" fill="#ecfeff" fill-opacity="0.96" stroke="#0891b2" stroke-width="1.6"/>')
    els.append(f'<text x="{st_k[0]+113:.1f}" y="{st_k[1]-2:.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#155e75">2) Egen OV-steinkiste (LOD)</text>')
    els.append(f'<text x="{st_k[0]+113:.1f}" y="{st_k[1]+13:.1f}" text-anchor="middle" font-size="10.0" font-weight="700" fill="#0e7490">Tett Ø110: sluk, tak &amp; portrenne</text>')

    # 10b) APPROXIMATE GEOTHERMAL BOREHOLES (2018 — BH2 CALIBRATED FROM DRIVEWAY PHOTO!)
    #      BH1: ~2-3 m N of north wall (y≈-8.33), ~3-3.5 m E of west wall line (x≈-1.08) -> RIGHT AT NW CORNER OF NORTH EXT!
    #      BH2: From photo -> right edge of driveway by stones (~7-9 m E of garage SE -> x≈+4.0, y≈-18.8) -> AT/WEST OF GARAGE WEST WALL!
    bh1 = hpt(-1.08, -8.33)
    bh2 = hpt(4.0, -18.8)
    # Approximate collector trench line between BH2 -> BH1 -> into basement
    coll_pts = [(4.0, -18.8), (-1.08, -8.33), (-1.08, -5.83)]
    els.append(f'<path d="{path_pts(coll_pts)}" fill="none" stroke="#be123c" stroke-width="2.6" stroke-dasharray="3,5"/>')
    for pt, tag in [(bh1, "BH1?"), (bh2, "BH2?")]:
        els.append(f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="{1.5 * PPM:.1f}" fill="#ffe4e6" fill-opacity="0.38" stroke="#be123c" stroke-width="2.0" stroke-dasharray="5,4"/>')
        els.append(f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="8.5" fill="#be123c" stroke="#ffffff" stroke-width="2.0"/>')
        els.append(f'<text x="{pt[0]:.1f}" y="{pt[1]+3.5:.1f}" text-anchor="middle" font-size="8.2" font-weight="800" fill="#ffffff">{tag}</text>')
    # Callout pill for BH2 (cleanly in empty east lawn east of +24,4!)
    bh2_lbl = hpt(19.6, -15.6)
    els.append(f'<line x1="{bh2_lbl[0]-82:.1f}" y1="{bh2_lbl[1]-4:.1f}" x2="{bh2[0]+10:.1f}" y2="{bh2[1]:.1f}" stroke="#be123c" stroke-width="1.4" stroke-dasharray="4,3"/>')
    els.append(f'<rect x="{bh2_lbl[0]-86:.1f}" y="{bh2_lbl[1]-18:.1f}" width="172" height="36" rx="5" fill="#fff1f2" fill-opacity="0.97" stroke="#be123c" stroke-width="1.6"/>')
    els.append(f'<text x="{bh2_lbl[0]:.1f}" y="{bh2_lbl[1]-2:.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#9f1239">BH2? (foto: v/ stein Ø)</text>')
    els.append(f'<text x="{bh2_lbl[0]:.1f}" y="{bh2_lbl[1]+12:.1f}" text-anchor="middle" font-size="9.8" font-weight="700" fill="#be123c">Kjøresterkt lokk i piazza!</text>')

    # 11) EXACT MEASURED DIMENSIONS (6.0 m NECK + EAST R=6.0 m TRUMPET, 8.1 m PIAZZA TO TREE, 4.07 m ALT4 -> GARAGE!)
    draw_dim(els, (-4.6, -34.8), (1.6, -34.8), "6,0 m hals (Ø-trompet R=6 m)", color="#dc2626", offset_px=(-32, -22))
    draw_dim(els, (-3.7, -17.5), (4.33, -17.5), "8,0–9,6 m portrom (5m bil OK!)", color="#b45309", offset_px=(8, -22))
    draw_dim(els, (-5.2, -16.0), (-1.62, -8.93), "7,9 m (klar av bøk)", color="#b91c1c", offset_px=(-12, 26))
    draw_dim(els, (4.8, -13.0), (4.8, -8.93), "4,07 m ALT 4 → garasje", color="#7c3aed", offset_px=(108, 22))

    # 12) SECTION CUT LINES A-A (N-S) & B-B (V-Ø)
    a1, a2 = hpt(-0.8, -37.2), hpt(-0.8, -4.8)
    els.append(f'<line x1="{a1[0]:.1f}" y1="{a1[1]:.1f}" x2="{a2[0]:.1f}" y2="{a2[1]:.1f}" stroke="#7c3aed" stroke-width="2.2" stroke-dasharray="14,6,3,6"/>')
    for pt, tag in [(a1, "A"), (a2, "A")]:
        els.append(f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="13" fill="#7c3aed" stroke="#ffffff" stroke-width="2"/>')
        els.append(f'<text x="{pt[0]:.1f}" y="{pt[1]+5:.1f}" text-anchor="middle" font-size="14" font-weight="800" fill="#ffffff">{tag}</text>')

    b1, b2 = hpt(-15.5, -16.8), hpt(15.5, -16.8)
    els.append(f'<line x1="{b1[0]:.1f}" y1="{b1[1]:.1f}" x2="{b2[0]:.1f}" y2="{b2[1]:.1f}" stroke="#db2777" stroke-width="2.2" stroke-dasharray="14,6,3,6"/>')
    for pt, tag in [(b1, "B"), (b2, "B")]:
        els.append(f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="13" fill="#db2777" stroke="#ffffff" stroke-width="2"/>')
        els.append(f'<text x="{pt[0]:.1f}" y="{pt[1]+5:.1f}" text-anchor="middle" font-size="14" font-weight="800" fill="#ffffff">{tag}</text>')

    # 13) DTM1 (NN2000) SPOT ELEVATIONS ON PLAN
    draw_kote_pill(els, (-4.5, -32.2), "+25,8 (vei V)", bg="#f1f5f9", stroke="#334155", offset_px=(-36, 0))
    draw_kote_pill(els, (1.0, -32.0), "+25,5 (rygg)", bg="#e0f2fe", fg="#0369a1", stroke="#0284c7", offset_px=(0, 14))
    draw_kote_pill(els, (10.5, -31.8), "+24,4 (vei Ø)", bg="#f1f5f9", stroke="#64748b")
    draw_kote_pill(els, (-13.5, -24.5), "+26,2 (vest)", bg="#f1f5f9", stroke="#64748b")
    draw_kote_pill(els, (-0.5, -25.0), "+25,5 (tun)", bg="#ffffff", stroke="#0f172a")
    draw_kote_pill(els, (11.8, -16.0), "+24,4 (østvegg)", bg="#eef2ff", fg="#3730a3", stroke="#4f46e5", offset_px=(20, 0))
    draw_kote_pill(els, (15.5, -19.2), "+23,5 (plen Ø)", bg="#ccfbf1", fg="#0f766e", stroke="#0d9488")
    draw_kote_pill(els, (-0.3, -8.9), "+25,7 / C+26,4", bg="#fef3c7", fg="#92400e", stroke="#b45309", offset_px=(-42, -8))
    draw_kote_pill(els, (5.0, -5.0), "Flat østdør +25,7", bg="#dcfce7", fg="#166534", stroke="#15803d", offset_px=(34, 8))

    # Label for Trollheggveien path & LOD zone
    pl_lbl = hpt(-12.5, -9.8)
    els.append(f'<rect x="{pl_lbl[0]-92:.1f}" y="{pl_lbl[1]-26:.1f}" width="184" height="23" rx="5" fill="#fef3c7" fill-opacity="0.96" stroke="#b45309" stroke-width="1.4"/>')
    els.append(f'<text x="{pl_lbl[0]:.1f}" y="{pl_lbl[1]-10:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400e">Trinnfri sti → Trollheggvn.</text>')

    lod_lbl = hpt(16.6, -22.8)
    els.append(f'<rect x="{lod_lbl[0]-76:.1f}" y="{lod_lbl[1]-14:.1f}" width="152" height="34" rx="5" fill="#ffffff" fill-opacity="0.94" stroke="#0d9488" stroke-width="1.5"/>')
    els.append(f'<text x="{lod_lbl[0]:.1f}" y="{lod_lbl[1]+1:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f766e">ØSTPLEN (LOD)</text>')
    els.append(f'<text x="{lod_lbl[0]:.1f}" y="{lod_lbl[1]+15:.1f}" text-anchor="middle" font-size="10.4" font-weight="700" fill="#0d9488">Fall &lt;+23,0 (null pumpe)</text>')

    # North Arrow & Scale Bar inside bottom-left of map
    nx, ny = MAP_OX + 52, MAP_OY + 54
    els.append(f'<circle cx="{nx}" cy="{ny}" r="30" fill="#ffffff" fill-opacity="0.94" stroke="#0f172a" stroke-width="2"/>')
    els.append(f'<polygon points="{nx},{ny-22} {nx+10},{ny+10} {nx},{ny+3} {nx-10},{ny+10}" fill="#0f172a"/>')
    els.append(f'<text x="{nx}" y="{ny+23}" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">N</text>')

    # Graphic scale bar (0 - 15 m) bottom-left of map
    sbx, sby = MAP_OX + 22, MAP_OY + MAP_H - 58
    els.append(f'<rect x="{sbx-10}" y="{sby-24}" width="{15*PPM+38:.1f}" height="68" rx="7" fill="#ffffff" fill-opacity="0.95" stroke="#0f172a" stroke-width="1.6"/>')
    els.append(f'<text x="{sbx}" y="{sby-7}" font-size="12.5" font-weight="800" fill="#0f172a">MÅLESTOKK (PLAN ~1:200 PÅ VESTFOLDKART)</text>')
    for i in range(3):
        fill = "#0f172a" if i % 2 == 0 else "#ffffff"
        els.append(f'<rect x="{sbx + i*5*PPM:.1f}" y="{sby+3}" width="{5*PPM:.1f}" height="11" fill="{fill}" stroke="#0f172a" stroke-width="1.4"/>')
        els.append(f'<text x="{sbx + i*5*PPM:.1f}" y="{sby+31}" font-size="12" font-weight="700" fill="#334155">{i*5} m</text>')
    els.append(f'<text x="{sbx + 15*PPM:.1f}" y="{sby+31}" font-size="12" font-weight="700" fill="#334155">15 m</text>')

    # Legend box bottom-right of map
    lx, ly, lw, lh = MAP_OX + MAP_W - 446, MAP_OY + MAP_H - 208, 428, 190
    els.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="8" fill="#ffffff" fill-opacity="0.96" stroke="#0f172a" stroke-width="1.8"/>')
    els.append(f'<text x="{lx+14}" y="{ly+22}" font-size="13" font-weight="800" fill="#0f172a">TEGNFORKLARING (PLAN)</text>')
    leg_items = [
        ("#e2e8f0", "#475569", "Kjøretun / pukk / belegning (~235 m²)"),
        ("#eef2ff", "#4f46e5", "Fremtidig garasje 7×10 m (1. etg +25,8 / kjeller +23,25)"),
        ("#fed7aa", "#ea580c", "Kjellerport NØ + slak adkomst (6–7,5 % NØ / østplen)"),
        ("#fef3c7", "#b45309", "Skjermet gangplass & trinnfri sti vest"),
        ("#059669", "#059669", "Personbil flyt & Ø 10 m snusone (ut forlengs)"),
        ("#d97706", "#d97706", "Varebil (6,5 m) / Betongbil (10 m) ankomst"),
        ("#0891b2", "#0891b2", "2 separate vannløp: Drenskum (dren) vs. tett OV → steinkiste"),
    ]
    for idx, (fcol, scol, txt) in enumerate(leg_items):
        yy = ly + 34 + idx * 21.2
        els.append(f'<rect x="{lx+14}" y="{yy}" width="18" height="12" rx="2" fill="{fcol}" stroke="{scol}" stroke-width="1.5"/>')
        els.append(f'<text x="{lx+40}" y="{yy+10.5}" font-size="11.3" font-weight="700" fill="#1e293b">{esc(txt)}</text>')

    els.append('</g>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" fill="none" stroke="#0f172a" stroke-width="2.6" rx="8"/>')

    # =========================================================================
    # PANEL 2 (TOP-RIGHT): LENGDESNITT A-A (NORD -> SØR)
    # =========================================================================
    draw_profile_panel(
        els, RX, 118, RW, 428,
        title="SNITT A–A: LENGDEPROFIL (MYRTEVEIEN → TUN → NORD-PORTAL → KJELLER)",
        subtitle="Viser hvorfor tunet blir flatt og vintertrygt (1–3 %) — og hvorfor vann MÅ ledes sideveis østover, ikke ut i Myrteveien!",
        x_range=(0, 32), y_range=(22.8, 27.0),
        zones=[
            (0, 3.0, "#cbd5e1", "Myrteveien", "#334155"),
            (3.0, 23.8, "#e2e8f0", "Innkjøring & Snutun (21 m)", "#475569"),
            (23.8, 26.2, "#fef3c7", "Gangplass", "#92400e"),
            (26.2, 32.0, "#fee2e2", "Nord-overbygg / Hus", "#991b1b"),
        ],
        curves=[
            # Existing terrain (dashed gray)
            {"pts": [(0, 25.65), (2.5, 25.60), (8, 25.40), (15, 25.35), (21, 25.55), (26.2, 25.70), (32, 25.75)],
             "stroke": "#64748b", "width": 2.0, "dash": "6,4"},
            # Planned finished driveway & courtyard grade (solid slate/blue)
            {"pts": [(0, 25.65), (2.2, 25.65), (3.5, 25.72), (10, 25.50), (17, 25.45), (23.8, 25.60), (26.2, 25.70)],
             "stroke": "#0f172a", "width": 3.4, "fill": "#cbd5e1", "fill_opacity": 0.25},
            # House 1F floor & basement floor (red)
            {"pts": [(26.2, 26.10), (32.0, 26.10)], "stroke": "#dc2626", "width": 3.4},
            {"pts": [(26.2, 23.70), (32.0, 23.70)], "stroke": "#991b1b", "width": 2.6, "dash": "5,3"},
            # Separate foundation drain (dark blue) to lowered Drenskum + separate tight OV pipe (cyan) from trappesluk to own steinkiste!
            {"pts": [(26.2, 25.70), (27.4, 25.16), (29.2, 25.16)], "stroke": "#ea580c", "width": 2.8},
            {"pts": [(27.8, 24.85), (23.2, 24.15)], "stroke": "#0891b2", "width": 2.6, "dash": "7,4"},
            {"pts": [(26.4, 23.55), (24.5, 23.35)], "stroke": "#1e3a8a", "width": 2.6, "dash": "3,3"},
        ],
        markers=[
            {"x": 1.2, "z": 25.65, "color": "#334155", "label": "Vei +25,65", "dx": -2, "dy": 19, "anchor": "start"},
            {"x": 3.5, "z": 25.72, "color": "#0284c7", "label": "Avskjæringsrygg (+7 cm)", "dx": 42, "dy": -14},
            {"x": 15.0, "z": 25.45, "color": "#0f172a", "label": "Tun +25,45 (tverrfall 2,5–3 % Ø →)", "dy": -16},
            {"x": 26.2, "z": 25.70, "color": "#b45309", "label": "Planert +25,7 (C+26,4)", "dx": -34, "dy": -14},
            {"x": 29.0, "z": 26.10, "color": "#dc2626", "label": "1. etg +26,1 (C+26,8)", "dy": -10},
            {"x": 28.4, "z": 25.16, "color": "#ea580c", "label": "Repos +25,16", "dx": 6, "dy": -10},
            {"x": 29.0, "z": 23.70, "color": "#991b1b", "label": "Kjeller +23,7 (C+24,4)", "dy": 16},
            {"x": 23.2, "z": 24.15, "color": "#0891b2", "label": "Tett OV-rør → egen steinkiste", "dx": -56, "dy": -10},
            {"x": 24.5, "z": 23.35, "color": "#1e3a8a", "label": "Senket drenskum +23,3 (KUN dren!)", "dx": -36, "dy": 16},
        ],
        notes="KONKLUSJON A–A: Svak helling (~1,5–2 %) gir trinnfri adkomst og null bratte knekker. Vann ledes IKKE mot Myrteveien — det ledes østover (se B–B)!"
    )

    # =========================================================================
    # PANEL 3 (MIDDLE-RIGHT): TVERRSNITT B-B (BØK R=6 m -> NO-DIG PIAZZA -> 7×10 GARASJE M/ KJELLER)
    # =========================================================================
    draw_profile_panel(
        els, RX, 572, RW, 428,
        title="SNITT B–B: PORTROM / PIAZZA (GAMMEL BØK R=6 m → NO-DIG BROSTEIN → 7×10 GARASJE)",
        subtitle="Ingen dyp graving innenfor R=6 m! Kjørt sone øst for bøka bygges med permeabel «no-dig» brostein → 6,7–9,5 m portrom til vestporter!",
        x_range=(-16, 16), y_range=(22.4, 27.2),
        zones=[
            (-16.0, -5.2, "#ffedd5", "Garasje / Rot V", "#9a3412"),
            (-5.2, 0.8, "#fef3c7", "BØK R=6 m (NO-DIG / PERM. STEIN)", "#b45309"),
            (0.8, 4.3, "#e2e8f0", "Piazza Ø", "#334155"),
            (4.3, 11.3, "#e0e7ff", "Fremt. 7×10 garasje m/ kjeller", "#3730a3"),
            (11.3, 16.0, "#ffedd5", "NØ-port / Plen", "#c2410c"),
        ],
        curves=[
            # Existing terrain sloping W -> E
            {"pts": [(-16, 26.4), (-12.5, 26.1), (-5.2, 25.8), (0.8, 25.45), (4.3, 25.30), (8.0, 24.95), (12.0, 24.4), (16.0, 23.6)],
             "stroke": "#64748b", "width": 2.0, "dash": "6,4"},
            # No-dig permeable paving layer over outer eastern beech root zone (-2.4..+0.8) + engineered piazza (+0.8..+4.3)
            {"pts": [(-2.4, 25.64), (0.8, 25.50), (3.7, 25.44), (4.3, 25.80)],
             "stroke": "#b45309", "width": 3.4, "fill": "#fde68a", "fill_opacity": 0.28},
            # Future 7x10 m garage 1. etg deck (+25.80, 25 cm thick) + basement walls down to +23.25!
            {"pts": [(4.3, 25.80), (11.3, 25.80), (11.3, 25.55), (4.3, 25.55), (4.3, 25.80)],
             "stroke": "#4f46e5", "width": 2.4, "fill": "#6366f1", "fill_opacity": 0.35},
            {"pts": [(4.3, 25.55), (4.3, 23.25), (11.3, 23.25), (11.3, 25.55)],
             "stroke": "#4f46e5", "width": 2.6, "dash": "7,4", "fill": "#6366f1", "fill_opacity": 0.10},
            # Lower NE port apron & gravity drainage out to east lawn (<+23.0!)
            {"pts": [(11.3, 23.25), (13.8, 23.15), (16.0, 23.00)],
             "stroke": "#ea580c", "width": 3.0},
            {"pts": [(11.3, 23.00), (16.0, 22.75)],
             "stroke": "#0284c7", "width": 2.4, "dash": "4,3"},
        ],
        markers=[
            {"x": -5.2, "z": 25.80, "color": "#b91c1c", "label": "Gammel bøk (gravefri R=6 m)", "dx": -10, "dy": -16},
            {"x": -0.8, "z": 25.56, "color": "#b45309", "label": "Permeabel no-dig brostein", "dx": -8, "dy": 22},
            {"x": 3.7, "z": 25.44, "color": "#0284c7", "label": "Port-drensrenne", "dx": -22, "dy": -14},
            {"x": 7.8, "z": 25.80, "color": "#4f46e5", "label": "1. etg garasje +25,8 (dekke 25 cm)", "dy": -14},
            {"x": 7.8, "z": 24.45, "color": "#312e81", "label": "Fri takhøyde 2,30–2,35 m", "dy": 16},
            {"x": 7.8, "z": 23.25, "color": "#4f46e5", "label": "Kjellergulv +23,25", "dy": 16},
            {"x": 11.3, "z": 24.30, "color": "#ea580c", "label": "Port NØ (H=2,1 m)", "dx": 8, "dy": -12, "anchor": "start"},
            {"x": 14.5, "z": 22.82, "color": "#0284c7", "label": "Gravitasjonsdren (<+23,0)", "dx": 4, "dy": 14, "anchor": "end"},
        ],
        notes="KONKLUSJON B–B: Portrommet (6,7–9,5 m) gir lun italiensk piazza mellom bøk, hus & vestporter! Ingen graving i R=6 m — luftig no-dig stein!"
    )

    # =========================================================================
    # PANEL 4 (BOTTOM-RIGHT): ENGINEERING SCORECARD & 4-POINT WATER CHECKLIST
    # =========================================================================
    py4, ph4 = 1026, 452
    els.append(f'<rect x="{RX}" y="{py4}" width="{RW}" height="{ph4}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{RX}" y="{py4}" width="{RW}" height="46" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{RX}" y="{py4+36}" width="{RW}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{RX+18}" y="{py4+29}" font-size="16" font-weight="800" fill="#ffffff">INGENIØRVURDERING: PIAZZA-PORTROM, GAMMEL BØK &amp; VANNSIKRING</text>')

    # Left sub-column: Piazza, Beech & Future Garage scorecard
    c1x, c2x = RX + 18, RX + 482
    els.append(f'<text x="{c1x}" y="{py4+72}" font-size="13.5" font-weight="800" fill="#0f172a">1. PORTROM / PIAZZA, BØK &amp; 7×10 GARASJE</text>')
    items_l = [
        ("OK", "#059669", "Varelevering 10 m kranbil:", "6,0 m hals + ØST-trompet R=6 m ned bakken (Vest R=4 m)!"),
        ("OK", "#7c3aed", "5+5 m bil + henger (ALT 4):", "4,07 m gap (ALT 4 → garasje) + flat ryggelomme Ø!"),
        ("OK", "#059669", "Alle 3 garasjeplasser (5 m):", "8,1–9,65 m fri dybde • 2× 2,75×2,4 m isol. SUV-porter!"),
        ("OK", "#b45309", "Innv. 6,9×9,9 m + Bod SV:", "6,4 m dybde (5m+benk) • Full døråpning • Bod-dør mot grovinng.!"),
        ("OK", "#ea580c", "Garasjekjeller + port NØ:", "1. etg +25,8 / kjeller +23,25 (H=2,35 m) • 6–7,5 % NØ"),
        ("OK", "#15803d", "Gammel bøk (no-dig Ø):", "Kjører helt inntil treet i dag (0 graving) • ~10,3 m til vei!"),
    ]
    for i, (badge, col, k, v) in enumerate(items_l):
        yy = py4 + 92 + i * 54
        els.append(f'<rect x="{c1x}" y="{yy}" width="444" height="46" rx="6" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.2"/>')
        els.append(f'<rect x="{c1x+8}" y="{yy+11}" width="38" height="22" rx="4" fill="{col}"/>')
        els.append(f'<text x="{c1x+27}" y="{yy+26}" text-anchor="middle" font-size="11" font-weight="800" fill="#ffffff">{badge}</text>')
        els.append(f'<text x="{c1x+56}" y="{yy+19}" font-size="12.2" font-weight="800" fill="#0f172a">{esc(k)}</text>')
        els.append(f'<text x="{c1x+56}" y="{yy+37}" font-size="11.3" font-weight="600" fill="#475569">{esc(v)}</text>')

    # Right sub-column: Grades, Conduit & 4-point Water defense
    els.append(f'<text x="{c2x}" y="{py4+72}" font-size="13.5" font-weight="800" fill="#0369a1">2. FREMTIDSSIKRET VANNHÅNDTERING &amp; DP02</text>')
    items_r = [
        ("1", "#0284c7", "Vei-avskjæring (Myrteveien):", "Vei (+25,65) > tun (+25,45) → lag +7 cm rygg/renne!"),
        ("2", "#0284c7", "Nord-øst fall (forbi ny garasje):", "Nord-tunet renner NØ ut på plen (+24,0) — alltid åpent!"),
        ("3", "#0891b2", "Separat overvann (TEK17 § 13-14):", "Trappesluk, tak & portrenne → tette Ø110 til egen steinkiste!"),
        ("4", "#1e3a8a", "Separat drenskum (-15 cm):", "Tar KUN rent grunnmursdren (null tilbakeslag fra tak/tun!)."),
        ("⚡", "#be123c", "OBS 2× Bergvarme-borehull (2018):", "BH1? v/ nord-kjeller NV & BH2? v/ fremt. garasje — sjekk e-post!"),
        ("i", "#475569", "Kotesystem (referanse):", "Byggesak C-kote ≈ DTM1 (NN2000) + 0,70 m."),
    ]
    for i, (badge, col, k, v) in enumerate(items_r):
        yy = py4 + 92 + i * 54
        els.append(f'<rect x="{c2x}" y="{yy}" width="440" height="46" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>')
        els.append(f'<circle cx="{c2x+22}" cy="{yy+23}" r="12" fill="{col}"/>')
        els.append(f'<text x="{c2x+22}" y="{yy+27.5}" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">{badge}</text>')
        els.append(f'<text x="{c2x+42}" y="{yy+19}" font-size="12.0" font-weight="800" fill="#0f172a">{esc(k)}</text>')
        els.append(f'<text x="{c2x+42}" y="{yy+37}" font-size="11.0" font-weight="600" fill="#334155">{esc(v)}</text>')

    # Assemble full SVG
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#f1f5f9"/>',
        f'<rect x="0" y="0" width="{W}" height="96" fill="#0f172a"/>',
        f'<rect x="0" y="90" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="36" y="44" font-size="30" font-weight="800" fill="#ffffff">{esc("INNKJØRING, TUN, BILFLYT, KOTER & VANNHÅNDTERING — MYRTEVEIEN 6 (NORD)")}</text>',
        f'<text x="36" y="75" font-size="16.5" font-weight="500" fill="#cbd5e1">{esc("Kalibrert modell på Vestfoldkart (19/12-2026) + Kartverket DTM1 (NN2000) + KB Arkitekter A-001 • Eksist. garasje, treet, nytt nord-overbygg & LOD-overvann")}</text>',
    ]
    svg.extend(els)

    # Bottom footer strip
    svg.append(f'<text x="36" y="{H - 18}" font-size="13" font-weight="600" fill="#64748b">{esc("Myrteveien 6 (Gnr 140 / Bnr 371, Tønsberg) • Modellgrunnlag: Vestfoldkart 1:500 (19/12-2026), DTM1 NN2000, Konsolidering A-001/A-201/A-301 • Koordineres ved befaring DP02 (grunnarbeid)")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "modell_innkjoring_nord.svg")
    out_png = os.path.join(OUT_DIR, "modell_innkjoring_nord.png")
    out_pdf = os.path.join(OUT_DIR, "modell_innkjoring_nord.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Generated:\n  {out_svg}\n  {out_png}\n  {out_pdf}")


if __name__ == "__main__":
    main()
