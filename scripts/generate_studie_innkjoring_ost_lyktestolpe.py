#!/usr/bin/env python3
"""
Skalert 1:200 sammenligningsstudie på Vestfoldkart + Kartverket DTM1:
  - Panel 1 (Venstre): ALT 1 — Eksisterende innkjøring VEST for lyktestolpen + skrå henger-rampe til 3,0 m nordgavl-port
  - Panel 2 (Høyre):   ALT 2 — Flyttet innkjøring ØST for lyktestolpen (Y-splitt 3 m inne på tomt -> 0° rett henger-rampe
                               + SV-sving opp til tunet + ~120 m² ny skjermet grønn hage vest for stolpen!)

Begge har KUN 1 avkjørsel mot Myrteveien og holder fremtidig NØ-fradelingstomt (+4,0 m øst for garasje) 100 % urørt!

Utdata:
  - assets/images/drawings/studie_innkjoring_ost_for_lyktestolpe.svg
  - assets/images/drawings/studie_innkjoring_ost_for_lyktestolpe.png
"""

import base64
import io
import math
import os
import subprocess
from PIL import Image

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
BASE_PNG = os.path.join(OUT_DIR, "vestfoldkart_base_1_500.png")

# Exact Vestfoldkart calibration (matching generate_innkjoring_modell.py!)
BASE_PPM = 23.62205
ANG = 17.9
RAD = math.radians(ANG)
C, S = math.cos(RAD), math.sin(RAD)
HCX, HCY = 883.39, 976.00
RCX = HCX * C - HCY * S
RCY = HCX * S + HCY * C

# Tight north-courtyard + Myrteveien + East NØ-boundary crop
CROP_X0, CROP_Y0 = 160, 55
CROP_X1, CROP_Y1 = 1480, 1175  # 1320 x 1120 px (~55.9 m x 47.4 m)
CROP_W, CROP_H = CROP_X1 - CROP_X0, CROP_Y1 - CROP_Y0

W, H = 2400, 1420
PW, PH = 1140, 967  # exact aspect ratio of crop (1320:1120 = 1140:967)
SCALE = PW / float(CROP_W)
PPM = BASE_PPM * SCALE


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def house_to_base_px(xm, ym):
    rx = RCX + xm * BASE_PPM
    ry = RCY + ym * BASE_PPM
    return (rx * C + ry * S, -rx * S + ry * C)


def hpt(xm, ym):
    bx, by = house_to_base_px(xm, ym)
    return ((bx - CROP_X0) * SCALE, (by - CROP_Y0) * SCALE)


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


def pill(els, xm, ym, text, bg="#ffffff", fg="#0f172a", stroke="#334155", dx=0, dy=0, sz=11.0):
    px, py = hpt(xm, ym)
    px += dx
    py += dy
    bw = max(68, len(text) * (sz * 0.62) + 16)
    els.append(f'<rect x="{px-bw/2:.1f}" y="{py-11:.1f}" width="{bw:.1f}" height="22" rx="5" fill="{bg}" fill-opacity="0.96" stroke="{stroke}" stroke-width="1.5"/>')
    els.append(f'<text x="{px:.1f}" y="{py+3.5:.1f}" text-anchor="middle" font-size="{sz}" font-weight="800" fill="{fg}">{esc(text)}</text>')


def build_map_panel(mode: str, b64_map: str):
    els = []
    els.append(f'<image xlink:href="data:image/png;base64,{b64_map}" href="data:image/png;base64,{b64_map}" x="0" y="0" width="{PW}" height="{PH}" opacity="0.88"/>')

    # 1. NØ Fradelingstomt zone (x >= +15.23 m = 4.0 m east of 6.9x9.9 garage -> 100 % UNTOUCHED in BOTH options!)
    no_parcel = [(15.23, -33.0), (28.0, -33.0), (28.0, -2.0), (15.23, -2.0)]
    els.append(f'<polygon points="{poly_pts(no_parcel)}" fill="#fef3c7" fill-opacity="0.34" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="10,6"/>')
    pill(els, 20.6, -24.5, "FREMTIDIG NØ-TOMT", bg="#fef2f2", fg="#991b1b", stroke="#dc2626", sz=11.5)
    pill(els, 20.6, -21.8, "100 % urørt (0 m² brukt!)", bg="#ffffff", fg="#b91c1c", stroke="#fca5a5", sz=10.2)

    # 2. Driveway & Ramp polygons
    if mode == "west":
        # ALT 1: Existing driveway WEST of lamppost (xm=-4.6..+1.8) + diagonal ramp SE to NE north-gable port (xm=8.0..11.0)!
        drive_main = [
            (-7.0, -35.8), (6.5, -34.8), (2.4, -32.2), (1.8, -28.0), (4.33, -23.0),
            (4.33, -13.0), (9.5, -13.0), (9.5, -8.93), (4.33, -8.93), (4.33, -10.6),
            (-2.2, -10.6), (-3.7, -13.5), (-3.8, -18.2), (-5.0, -18.8), (-5.4, -22.8),
            (-4.6, -31.5), (-5.4, -33.8),
        ]
        els.append(f'<polygon points="{poly_pts(drive_main)}" fill="#e2e8f0" fill-opacity="0.78" stroke="#475569" stroke-width="2.2"/>')
        # Diagonal basement ramp from east trumpet (xm=+2.2..-32.5) -> NE port (xm=7.8..11.2, ym=-22.9)
        diag_ramp = [(1.8, -32.2), (6.8, -33.2), (11.23, -22.9), (7.6, -22.9), (4.2, -29.2), (1.4, -29.8)]
        els.append(f'<polygon points="{poly_pts(diag_ramp)}" fill="#fed7aa" fill-opacity="0.72" stroke="#ea580c" stroke-width="2.2" stroke-dasharray="6,4"/>')
        # Privacy screen hedge along Myrteveien east of trumpet
        hedge = [(6.5, -31.8), (13.8, -31.8), (13.8, -30.6), (6.5, -30.6)]
        els.append(f'<polygon points="{poly_pts(hedge)}" fill="#16a34a" fill-opacity="0.80" stroke="#14532d" stroke-width="1.8"/>')
        pill(els, 11.4, -31.2, "Skjermende hekk", bg="#dcfce7", fg="#166534", stroke="#15803d", dy=-18, sz=10.0)
    else:
        # ALT 2: Moved driveway EAST of lamppost (xm=+4.0..+10.5 at boundary -> 6.0 m mouth, Y-split 3 m inside!)
        # New lush green garden where old driveway used to be!
        new_garden = [(-11.5, -32.5), (2.4, -32.5), (2.4, -23.5), (-5.6, -22.5), (-12.5, -21.5)]
        els.append(f'<polygon points="{poly_pts(new_garden)}" fill="#86efac" fill-opacity="0.52" stroke="#15803d" stroke-width="2.2" stroke-dasharray="7,5"/>')
        pill(els, -3.6, -27.2, "NY GRØNN HAGE (~120 m²!)", bg="#dcfce7", fg="#14532d", stroke="#15803d", sz=11.0)
        # Main moved driveway curving SW past garage NW corner (4.33, -22.9) -> tunet!
        drive_east = [
            (3.7, -34.8), (11.6, -34.8), (11.2, -31.5), (7.6, -29.0),
            (4.33, -22.9), (4.33, -13.0), (9.5, -13.0), (9.5, -8.93), (4.33, -8.93),
            (4.33, -10.6), (-2.2, -10.6), (-3.7, -13.5), (-3.8, -18.2), (-5.0, -18.8),
            (-5.4, -22.8), (-1.2, -23.2), (1.8, -26.2), (3.8, -31.5),
        ]
        els.append(f'<polygon points="{poly_pts(drive_east)}" fill="#e2e8f0" fill-opacity="0.80" stroke="#1d4ed8" stroke-width="2.2"/>')
        # 0° STRAIGHT basement ramp right down to 3.0 m north-gable port (xm=7.8..11.23, ym=-32.5..-22.9)!
        straight_ramp = [(7.8, -33.2), (11.3, -33.2), (11.23, -22.9), (7.8, -22.9)]
        els.append(f'<polygon points="{poly_pts(straight_ramp)}" fill="#fed7aa" fill-opacity="0.78" stroke="#ea580c" stroke-width="2.4" stroke-dasharray="6,4"/>')
        # Closed old driveway hedge
        old_hedge = [(-6.0, -32.2), (2.2, -32.2), (2.2, -31.2), (-6.0, -31.2)]
        els.append(f'<polygon points="{poly_pts(old_hedge)}" fill="#16a34a" fill-opacity="0.80" stroke="#14532d" stroke-width="1.8"/>')

    # 3. Existing Garage G1
    gar_g1 = [(-13.15, -21.31), (-5.60, -22.32), (-5.04, -18.04), (-12.59, -17.04)]
    els.append(f'<polygon points="{poly_pts(gar_g1)}" fill="#fb923c" fill-opacity="0.78" stroke="#9a3412" stroke-width="2.4"/>')
    pg1 = hpt(-9.1, -19.6)
    els.append(f'<text x="{pg1[0]:.1f}" y="{pg1[1]+4:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#431407">G1</text>')

    # 4. Future 6.9 x 9.9 m Garage (x=4.33..11.23, y=-22.9..-13.0 -> 4.07 m gap to ALT 4!)
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -22.9, 11.23, -13.0))}" fill="#e0e7ff" fill-opacity="0.90" stroke="#3730a3" stroke-width="2.8"/>')
    # West SUV doors (2x 2.75 m)
    for dy1, dy2 in [(-22.15, -19.40), (-18.90, -16.15)]:
        a, b = hpt(4.33, dy1), hpt(4.33, dy2)
        els.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#1d4ed8" stroke-width="5.2"/>')
    # 3.0 m North-gable NE basement port (x=7.9..10.9, y=-22.9)
    pa, pb = hpt(7.9, -22.9), hpt(10.9, -22.9)
    els.append(f'<line x1="{pa[0]:.1f}" y1="{pa[1]:.1f}" x2="{pb[0]:.1f}" y2="{pb[1]:.1f}" stroke="#ea580c" stroke-width="6.5"/>')
    # SW Bod door
    sa, sb = hpt(4.7, -13.0), hpt(5.7, -13.0)
    els.append(f'<line x1="{sa[0]:.1f}" y1="{sa[1]:.1f}" x2="{sb[0]:.1f}" y2="{sb[1]:.1f}" stroke="#059669" stroke-width="5.2"/>')
    # Half-buried green lawn bank along east wall (hiding basement toward NØ parcel!)
    e_bank = [(11.23, -22.9), (14.6, -22.9), (14.6, -13.0), (11.23, -13.0)]
    els.append(f'<polygon points="{poly_pts(e_bank)}" fill="#4ade80" fill-opacity="0.45" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5,4"/>')
    pfg = hpt(7.8, -18.0)
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]-4:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e1b4b">NY GARASJE</text>')
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]+11:.1f}" text-anchor="middle" font-size="9.8" font-weight="700" fill="#4338ca">6,9 × 9,9 m</text>')
    els.append(f'<text x="{pfg[0]:.1f}" y="{pfg[1]+24:.1f}" text-anchor="middle" font-size="9.2" font-weight="700" fill="#4338ca">+26,3 / +23,7</text>')

    # 5. House + North wing (2.10 m + ALT 4 3.10 m)
    els.append(f'<polygon points="{poly_pts(rect_m(-4.33, -5.83, 4.33, 4.0))}" fill="#fde68a" fill-opacity="0.72" stroke="#0f172a" stroke-width="2.6"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -7.93, 4.33, -5.83))}" fill="#ef4444" fill-opacity="0.50" stroke="#b91c1c" stroke-width="2.4"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -8.93, 4.33, -7.93))}" fill="#f59e0b" fill-opacity="0.35" stroke="#b45309" stroke-width="2.0" stroke-dasharray="5,3"/>')
    ph = hpt(0.0, -2.5)
    els.append(f'<text x="{ph[0]:.1f}" y="{ph[1]:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">MYRTEVEIEN 6</text>')

    # 6. Beech Tree (exact KB A-001: -5.22, -16.03)
    tx, ty = hpt(-5.22, -16.03)
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{6.0*PPM:.1f}" fill="#fef3c7" fill-opacity="0.22" stroke="#dc2626" stroke-width="2.0" stroke-dasharray="7,4"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{3.6*PPM:.1f}" fill="#16a34a" fill-opacity="0.38" stroke="#15803d" stroke-width="2.0"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="6.5" fill="#78350f" stroke="#ffffff" stroke-width="1.8"/>')

    # 7. Existing Lamppost (exact: +3.06, -32.36) — HUGE CLEAR HIGHLIGHT!
    lx, ly = hpt(3.06, -32.36)
    els.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="11" fill="#facc15" stroke="#0f172a" stroke-width="2.6"/>')
    els.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" fill="#0f172a"/>')
    pill(els, 3.06, -32.36, "LYKTESTOLPE", bg="#fef08a", fg="#713f12", stroke="#ca8a04", dx=0, dy=-22, sz=10.2)

    # 8. Swept-path flow arrows (Car/Truck to tun + Trailer to basement port!)
    if mode == "west":
        # Straight easy 10 m truck into tun
        truck = [(-1.5, -36.0), (-1.2, -29.0), (0.0, -21.0), (0.5, -14.5)]
        els.append(f'<path d="{path_pts(truck)}" fill="none" stroke="#059669" stroke-width="4.0" stroke-dasharray="10,5"/>')
        # Diagonal trailer path into 3.0 m NE basement port (~28°, 11-12% ramp)
        trailer = [(3.2, -35.2), (5.5, -31.8), (8.2, -27.2), (9.4, -22.9)]
        els.append(f'<path d="{path_pts(trailer)}" fill="none" stroke="#ea580c" stroke-width="4.2" stroke-dasharray="7,4"/>')
        pill(els, -1.6, -26.5, "Rett inn (10 m kranbil OK!)", bg="#dcfce7", fg="#166534", stroke="#15803d", sz=10.2)
        pill(els, 7.2, -27.5, "Skrå rampe ~28° (11–12 %)", bg="#fff7ed", fg="#9a3412", stroke="#ea580c", sz=10.2)
    else:
        # S-curve main access east of lamppost through 9.54 m diagonal between lamppost & garage NW corner!
        main_s = [(6.8, -36.0), (6.0, -31.8), (3.4, -27.5), (0.8, -22.5), (0.5, -15.0)]
        els.append(f'<path d="{path_pts(main_s)}" fill="none" stroke="#1d4ed8" stroke-width="4.0" stroke-dasharray="10,5"/>')
        # 0° STRAIGHT trailer path right into 3.0 m NE basement port (12% straight!)
        tr_str = [(9.4, -36.0), (9.4, -29.5), (9.4, -22.9)]
        els.append(f'<path d="{path_pts(tr_str)}" fill="none" stroke="#ea580c" stroke-width="4.4" stroke-dasharray="7,4"/>')
        # Show exact 9.54 m diagonal line between lamppost and garage NW corner!
        p_lp, p_nw = hpt(3.06, -32.36), hpt(4.33, -22.90)
        els.append(f'<line x1="{p_lp[0]:.1f}" y1="{p_lp[1]:.1f}" x2="{p_nw[0]:.1f}" y2="{p_nw[1]:.1f}" stroke="#dc2626" stroke-width="2.2" stroke-dasharray="4,3"/>')
        pill(els, 1.5, -28.0, "9,54 m diagonal (S-sving)", bg="#eff6ff", fg="#1e3a8a", stroke="#1d4ed8", sz=10.0)
        pill(els, 10.6, -28.2, "0° RETT inn (12 %)", bg="#fff7ed", fg="#9a3412", stroke="#ea580c", sz=10.4)

    # Kote pills along Myrteveien
    pill(els, -1.5, -34.2, "+26,3", bg="#f1f5f9", fg="#334155", stroke="#64748b", sz=9.8)
    pill(els, 7.5, -34.2, "+25,3", bg="#e0f2fe", fg="#0369a1", stroke="#0284c7", sz=9.8)
    pill(els, 11.5, -34.2, "+24,9", bg="#e0f2fe", fg="#0369a1", stroke="#0284c7", sz=9.8)

    return els


def main():
    im = Image.open(BASE_PNG).crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1))
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    b64_map = base64.b64encode(buf.getvalue()).decode("ascii")

    els_w = build_map_panel("west", b64_map)
    els_e = build_map_panel("east", b64_map)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#0f172a"/>',
        # Header
        f'<rect x="0" y="0" width="{W}" height="86" fill="#0f172a"/>',
        f'<rect x="0" y="80" width="{W}" height="6" fill="#3b82f6"/>',
        f'<text x="36" y="40" font-size="27" font-weight="800" fill="#ffffff">STUDIE: EKSISTERENDE INNKJØRING (VEST) VS. FLYTTET INNKJØRING ØST FOR LYKTESTOLPEN</text>',
        f'<text x="36" y="69" font-size="14.5" font-weight="500" fill="#cbd5e1">Skalert 1:200 på Vestfoldkart + Kartverket DTM1 • Begge har KUN 1 avkjørsel, 3,0 m nordgavl-kjellerport NØ &amp; 100 % urørt fremtidig NØ-tomt</text>',
        # Left map panel
        '<g transform="translate(36, 106)">',
        f'<rect x="0" y="0" width="{PW}" height="44" rx="6" fill="#065f46"/>',
        f'<text x="16" y="28" font-size="15.5" font-weight="800" fill="#ffffff">ALT 1: BEHOLD INNKJØRING VEST FOR LYKTESTOLPEN (+ skrå 28° rampe til kjellerport NØ)</text>',
        '<g transform="translate(0, 46)">',
        f'<clipPath id="cW"><rect x="0" y="0" width="{PW}" height="{PH}" rx="4"/></clipPath>',
        f'<g clip-path="url(#cW)">{"".join(els_w)}</g>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="none" stroke="#10b981" stroke-width="2.5" rx="4"/>',
        '</g></g>',
        # Right map panel
        f'<g transform="translate({36 + PW + 48}, 106)">',
        f'<rect x="0" y="0" width="{PW}" height="44" rx="6" fill="#1d4ed8"/>',
        f'<text x="16" y="28" font-size="15.5" font-weight="800" fill="#ffffff">ALT 2: FLYTT INNKJØRING ØST FOR LYKTESTOLPEN (0° rett henger-rampe + 120 m² ny hage vest!)</text>',
        '<g transform="translate(0, 46)">',
        f'<clipPath id="cE"><rect x="0" y="0" width="{PW}" height="{PH}" rx="4"/></clipPath>',
        f'<g clip-path="url(#cE)">{"".join(els_e)}</g>',
        f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="none" stroke="#3b82f6" stroke-width="2.5" rx="4"/>',
        '</g></g>',
        # Bottom Comparison Table Card
        f'<rect x="36" y="1140" width="{W - 72}" height="248" rx="10" fill="#ffffff"/>',
        f'<rect x="36" y="1140" width="{W - 72}" height="38" rx="10" fill="#1e293b"/>',
        f'<rect x="36" y="1168" width="{W - 72}" height="10" fill="#1e293b"/>',
        f'<text x="56" y="1164" font-size="14.5" font-weight="800" fill="#ffffff">SAMMENLIGNING AV FORDELER &amp; ULEMPER (BEGGE GIR KUN 1 AVKJØRSEL &amp; 100 % FRI NØ-TOMT!)</text>',
    ]

    # Two columns inside bottom summary card
    c1, c2 = 58, 1235
    l_rows = [
        ("+", "#059669", "Rett innkjøring for 10 m kranbil / betongbil:", "Ingen S-sving forbi garasjehjørnet — suverent både i byggefasen og for vareleveringer."),
        ("+", "#059669", "0 kr / 0 søknad for flytting av avkjørsel:", "Eksisterende godkjent avkjørsel beholdes; kun intern skrå-rampe ned til kjellerporten."),
        ("+", "#059669", "Best skjult kjellerport fra Myrteveien:", "Skjermende hekk står rett foran nordgavl-porten langs hele øst-partiet mot gaten."),
        ("-", "#dc2626", "Vannhåndtering & skrå henger-rygging:", "Myrteveien (+26,3) er høyere enn tunet (+25,8) -> krever 7 cm avskjæringsrygg; ~28° skrå-rygging til kjeller."),
    ]
    r_rows = [
        ("+", "#1d4ed8", "0° RETT inn/ut av 3,0 m kjellerport med henger:", "10,1 m helt rett ned til kjellerporten (12 %) — enklest mulig med båt-/varehenger!"),
        ("+", "#1d4ed8", "100 % selvdrenerende (null vann fra vei!):", "Myrteveien (+25,3) ligger 50 cm LAVERE enn tunet (+25,8) -> vann kan aldri renne inn på tunet!"),
        ("+", "#1d4ed8", "+120 m² ny, skjermet grønn hage mot NV:", "Hele gamle innkjørselen vest for lyktestolpen blir frodig hage/frukthage mot Trollheggveien."),
        ("-", "#dc2626", "S-sving for 10 m lastebil + søknad om flytting:", "9,54 m diagonal mellom lyktestolpe og garasje NV-hjørne gir S-sving for stor bil; krever kommunal tillatelse å flytte avkjørsel (1 for 1)."),
    ]
    for i, (sgn, col, title, desc) in enumerate(l_rows):
        yy = 1206 + i * 44
        svg.append(f'<circle cx="{c1+10}" cy="{yy-4}" r="10" fill="{col}"/>')
        svg.append(f'<text x="{c1+10}" y="{yy+1}" text-anchor="middle" font-size="14" font-weight="800" fill="#ffffff">{sgn}</text>')
        svg.append(f'<text x="{c1+30}" y="{yy-4}" font-size="12.5" font-weight="800" fill="#0f172a">{esc(title)}</text>')
        svg.append(f'<text x="{c1+30}" y="{yy+13}" font-size="11.5" font-weight="500" fill="#475569">{esc(desc)}</text>')
    for i, (sgn, col, title, desc) in enumerate(r_rows):
        yy = 1206 + i * 44
        svg.append(f'<circle cx="{c2+10}" cy="{yy-4}" r="10" fill="{col}"/>')
        svg.append(f'<text x="{c2+10}" y="{yy+1}" text-anchor="middle" font-size="14" font-weight="800" fill="#ffffff">{sgn}</text>')
        svg.append(f'<text x="{c2+30}" y="{yy-4}" font-size="12.5" font-weight="800" fill="#0f172a">{esc(title)}</text>')
        svg.append(f'<text x="{c2+30}" y="{yy+13}" font-size="11.5" font-weight="500" fill="#475569">{esc(desc)}</text>')

    svg.append('</svg>')

    svg_path = os.path.join(OUT_DIR, "studie_innkjoring_ost_for_lyktestolpe.svg")
    png_path = os.path.join(OUT_DIR, "studie_innkjoring_ost_for_lyktestolpe.png")
    with open(svg_path, "w") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", svg_path, "--export-type=png", f"--export-filename={png_path}", f"--export-width={W}"], check=True)
    print("Generated:", png_path)


if __name__ == "__main__":
    main()
