#!/usr/bin/env python3
"""
Generate building-permit-ready Situasjonsplan A-001 (M = 1:500, SAK10 § 5-4)
for Myrteveien 6, 3152 Tolvsrød (Gnr 140 / Bnr 371, Tønsberg kommune)
directly overlaid on the official 19/12-2026 Vestfoldkart / Tønsberg kommune base map!

Exact calibration on assets/images/drawings/vestfoldkart_base_1_500.png (1900 x 2300 px):
  - Scale: 23.62205 px/m (exact 1:500 at 300 DPI!)
  - House orientation: +17.9 deg (east = +x_loc, south = +y_loc)
  - Existing main body center (11.66 x 8.66 m): (883.39, 976.00) px

Outputs:
  - assets/images/drawings/situasjonsplan_konsolidering_1_500.svg
  - assets/images/drawings/situasjonsplan_konsolidering_1_500.png
  - assets/images/drawings/byggesak_situasjonsplan_1_500.pdf
"""

import base64
import math
import os
import subprocess

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
BASE_PNG = os.path.join(OUT_DIR, "vestfoldkart_base_1_500.png")

PPM = 23.62205   # exact px per meter at 1:500 (300 DPI)
ANG = 17.9       # deg
RAD = math.radians(ANG)
C, S = math.cos(RAD), math.sin(RAD)

# Map crop frame inside final SVG canvas
MAP_W, MAP_H = 1900, 2300
MAP_OX, MAP_OY = 55, 130
W, H = 2010, 2740

# Calibrated house center inside base PNG
HCX, HCY = 883.39, 976.00
# Rotated origin of house center
RCX = HCX * C - HCY * S
RCY = HCX * S + HCY * C


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def house_pt(xm, ym):
    """Convert local house coords in meters (x: west=-4.33..east=+4.33, y: north=-5.83..south=+5.83) to SVG px."""
    rx = RCX + xm * PPM
    ry = RCY + ym * PPM
    ix = rx * C + ry * S
    iy = -rx * S + ry * C
    return (MAP_OX + ix, MAP_OY + iy)


def poly_pts(corners_m):
    return " ".join(f"{house_pt(x, y)[0]:.1f},{house_pt(x, y)[1]:.1f}" for x, y in corners_m)


def rect_m(x1, y1, x2, y2):
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def draw_dim_line(els, p1, p2, label, color="#dc2626", offset_lbl=(0, -10)):
    x1, y1 = p1
    x2, y2 = p2
    mx, my = (x1 + x2) / 2.0 + offset_lbl[0], (y1 + y2) / 2.0 + offset_lbl[1]
    els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="3.2" stroke-dasharray="10,6"/>')
    els.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="5" fill="{color}"/>')
    els.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="5" fill="{color}"/>')
    # White pill behind label for crisp legibility over map
    bw = max(84, len(label) * 11.5 + 18)
    els.append(f'<rect x="{mx - bw/2:.1f}" y="{my - 17:.1f}" width="{bw:.1f}" height="28" rx="6" fill="#ffffff" fill-opacity="0.94" stroke="{color}" stroke-width="1.8"/>')
    els.append(f'<text x="{mx:.1f}" y="{my + 3:.1f}" text-anchor="middle" font-size="18" font-weight="800" fill="{color}">{esc(label)}</text>')


def main():
    with open(BASE_PNG, "rb") as f:
        b64_map = base64.b64encode(f.read()).decode("ascii")

    els = []
    # Base Vestfoldkart 19/12-2026 map clipped cleanly inside border
    els.append(f'<defs><clipPath id="mapClip"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="4"/></clipPath></defs>')
    els.append(f'<image xlink:href="data:image/png;base64,{b64_map}" href="data:image/png;base64,{b64_map}" x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" clip-path="url(#mapClip)"/>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" fill="none" stroke="#0f172a" stroke-width="3" rx="4"/>')

    # --- NEW FOOTPRINT OVERLAY (EXACT METERS RELATIVE TO HOUSE CENTER) ---
    # Local coords:
    #   Main body: x in [-4.33, +4.33] (8.66 m), y in [-5.83, +5.83] (11.66 m)
    #   North extension (5.95 x 2.10 m, east side): x in [4.33 - 5.95 = -1.62, +4.33], y in [-7.93, -5.83]
    #   Sunken exterior basement stair east of north ext (1.30 x 2.10 m): x in [+4.33, +5.63], y in [-7.93, -5.83]
    #   West wing 2-story ALT B (4.77 x 3.00 m): y_plan 3.45..8.22 -> y in [-5.83+3.45 = -2.38, -5.83+8.22 = +2.39], x in [-7.33, -4.33]
    #   Cantilevered NV glass balcony (3.00 x 1.59 m, 0 posts): x in [-7.33, -4.33], y in [-3.97, -2.38]
    #   South veranda (3.90 x 2.30 m, centered): x in [-1.95, +1.95], y in [+5.83, +8.13]
    #   South slate terrace (4.00 m deep on ground, non-BYA): x in [-7.33, +4.33], y in [+5.83, +9.83]
    #   3 east basement lightwells (0.75 m deep x 1.20 m): y_plan 1.40..2.60, 4.50..5.70, 9.06..10.26

    # 1) South slate terrace (subtle gray ground slab, not BYA)
    els.append(f'<polygon points="{poly_pts(rect_m(-7.33, 5.83, 4.33, 9.83))}" fill="#64748b" fill-opacity="0.22" stroke="#475569" stroke-width="1.6" stroke-dasharray="6,4"/>')

    # 2) Existing main body outline (clean dark border)
    els.append(f'<polygon points="{poly_pts(rect_m(-4.33, -5.83, 4.33, 5.83))}" fill="#f59e0b" fill-opacity="0.20" stroke="#0f172a" stroke-width="3.0"/>')

    # 3) NEW North extension m/ full kjeller (5.95 x 2.10 m) — RED BUILDING PERMIT FILL!
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -7.93, 4.33, -5.83))}" fill="#ef4444" fill-opacity="0.45" stroke="#b91c1c" stroke-width="3.2"/>')
    # Sunken exterior basement stair east of north ext
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -7.93, 5.63, -5.83))}" fill="#f97316" fill-opacity="0.45" stroke="#c2410c" stroke-width="2.2" stroke-dasharray="5,3"/>')

    # 4) NEW 2-story West Wing ALT B (4.77 x 3.00 m) — RED BUILDING PERMIT FILL!
    els.append(f'<polygon points="{poly_pts(rect_m(-7.33, -2.38, -4.33, 2.39))}" fill="#ef4444" fill-opacity="0.45" stroke="#b91c1c" stroke-width="3.2"/>')

    # 5) NEW Cantilevered NV glass balcony (3.00 x 1.59 m, 0 posts) — BLUE DASHED CANTILEVER!
    els.append(f'<polygon points="{poly_pts(rect_m(-7.33, -3.97, -4.33, -2.38))}" fill="#0284c7" fill-opacity="0.35" stroke="#0369a1" stroke-width="2.8" stroke-dasharray="7,4"/>')

    # 6) NEW Centered South Veranda (3.90 x 2.30 m) — RED/EMERALD!
    els.append(f'<polygon points="{poly_pts(rect_m(-1.95, 5.83, 1.95, 8.13))}" fill="#ef4444" fill-opacity="0.38" stroke="#b91c1c" stroke-width="2.8"/>')

    # 7) 3 NEW East Basement Lightwells (0.75 x 1.20 m)
    for y1_p, y2_p in [(1.40, 2.60), (4.50, 5.70), (9.06, 10.26)]:
        els.append(f'<polygon points="{poly_pts(rect_m(4.33, -5.83 + y1_p, 5.08, -5.83 + y2_p))}" fill="#0284c7" fill-opacity="0.48" stroke="#0369a1" stroke-width="2.0"/>')

    # 8) 2 Parking Spaces (2 x 2.5 x 5.0 m = 36 m² BYA) + Turning Circle on own lot NORTH of house!
    els.append(f'<polygon points="{poly_pts(rect_m(-5.0, -17.5, -2.5, -12.5))}" fill="#10b981" fill-opacity="0.28" stroke="#047857" stroke-width="2.4"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-2.3, -17.5, 0.2, -12.5))}" fill="#10b981" fill-opacity="0.28" stroke="#047857" stroke-width="2.4"/>')
    p_lbl = house_pt(-2.4, -15.0)
    els.append(f'<rect x="{p_lbl[0]-82:.1f}" y="{p_lbl[1]-14:.1f}" width="164" height="26" rx="5" fill="#ffffff" fill-opacity="0.95" stroke="#047857" stroke-width="1.5"/>')
    els.append(f'<text x="{p_lbl[0]:.1f}" y="{p_lbl[1]+5:.1f}" text-anchor="middle" font-size="15" font-weight="800" fill="#047857">2 P-plasser (36 m²)</text>')
    # Turning circle (Ø 8.0 m)
    tc = house_pt(-1.5, -21.5)
    els.append(f'<circle cx="{tc[0]:.1f}" cy="{tc[1]:.1f}" r="{4.0 * PPM:.1f}" fill="none" stroke="#047857" stroke-width="2.2" stroke-dasharray="9,6"/>')
    els.append(f'<text x="{tc[0]:.1f}" y="{tc[1]+5:.1f}" text-anchor="middle" font-size="14" font-weight="800" fill="#047857">Snuplass egen grunn</text>')

    # 9) SETBACK DIMENSION ARROWS TO ALL 4 BOUNDARIES!
    # North: new north wall (y=-7.93) to Myrteveien boundary (y=-33.26 -> 25.3 m)
    draw_dim_line(els, house_pt(2.8, -7.93), house_pt(2.8, -33.26), "25,3 m til vei (N)", color="#b91c1c", offset_lbl=(112, 0))
    # West: new west wing (x=-7.33) to Trollheggveien boundary (x=-19.96 -> 12.6 m)
    draw_dim_line(els, house_pt(-7.33, 0.0), house_pt(-19.96, 0.0), "12,6 m (V)", color="#b91c1c", offset_lbl=(0, -24))
    # East: east lightwells (x=+5.08) to east neighbor boundary (x=+29.18 -> 24.1 m)
    draw_dim_line(els, house_pt(5.08, 0.0), house_pt(29.18, 0.0), "24,1 m til grense (Ø)", color="#b91c1c", offset_lbl=(0, -24))
    # South: south veranda (y=+8.13) to south boundary 140/1247 (y=+43.05 -> 34.9 m)
    draw_dim_line(els, house_pt(0.0, 8.13), house_pt(0.0, 43.05), "34,9 m til grense (S)", color="#b91c1c", offset_lbl=(0, 0))

    # --- CALLOUT BOXES ON MAP (CLEAN TOP-RIGHT LEGEND & %BYA SUMMARY) ---
    # Legend + %BYA overlay box in bottom-right of map (empty green lawn area)
    bx, by, bw, bh = MAP_OX + MAP_W - 600, MAP_OY + MAP_H - 420, 575, 395
    els.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="#ffffff" fill-opacity="0.95" stroke="#0f172a" stroke-width="2.2"/>')
    els.append(f'<text x="{bx+20}" y="{by+34}" font-size="20" font-weight="800" fill="#0f172a">AREALREGNSKAP (%BYA) — 140/371</text>')
    rows = [
        ("Tomteareal (matrikkel, verifisert 2007):", "3 752 m²"),
        ("Eksisterende hovedkropp (11,66×8,66 m):", "101,0 m²"),
        ("Nytt nord-overbygg m/ kjeller (5,95×2,10):", "+12,5 m²"),
        ("Ny 2-etg vestfløy ALT B (4,77×3,00 m):", "+14,3 m²"),
        ("Ny utkraget NV glassbalkong (3,00×1,59):", "+4,8 m²"),
        ("Ny overbygd syd-veranda (3,90×2,30 m):", "+9,0 m²"),
        ("Eksisterende tre-garasje NV (uendret):", "~28,0 m²"),
        ("2 biloppstillingsplasser på terreng:", "36,0 m²"),
    ]
    yy = by + 68
    for k, v in rows:
        els.append(f'<text x="{bx+20}" y="{yy}" font-size="16" font-weight="600" fill="#334155">{esc(k)}</text>')
        els.append(f'<text x="{bx+bw-20}" y="{yy}" text-anchor="end" font-size="16" font-weight="800" fill="#0f172a">{esc(v)}</text>')
        yy += 29
    els.append(f'<line x1="{bx+20}" y1="{yy-10}" x2="{bx+bw-20}" y2="{yy-10}" stroke="#0f172a" stroke-width="1.8"/>')
    els.append(f'<text x="{bx+20}" y="{yy+18}" font-size="18" font-weight="800" fill="#059669">SUM BEBYGD AREAL (BYA):</text>')
    els.append(f'<text x="{bx+bw-20}" y="{yy+18}" text-anchor="end" font-size="18" font-weight="800" fill="#059669">~206 m² = 5,5 % BYA</text>')
    els.append(f'<text x="{bx+20}" y="{yy+44}" font-size="14" font-weight="700" fill="#475569">Tillatt i KPA (25 % BYA = 938 m²) → over 700 m² margin!</text>')
    # Legend swatches
    ly = yy + 66
    els.append(f'<rect x="{bx+20}" y="{ly}" width="18" height="14" fill="#ef4444" fill-opacity="0.55" stroke="#b91c1c" stroke-width="1.5"/>')
    els.append(f'<text x="{bx+46}" y="{ly+12}" font-size="14" font-weight="700" fill="#1e293b">Nytt tilbygg / veranda</text>')
    els.append(f'<rect x="{bx+225}" y="{ly}" width="18" height="14" fill="#0284c7" fill-opacity="0.45" stroke="#0369a1" stroke-width="1.5"/>')
    els.append(f'<text x="{bx+251}" y="{ly+12}" font-size="14" font-weight="700" fill="#1e293b">NV balkong / 3 lysgraver</text>')
    els.append(f'<rect x="{bx+438}" y="{ly}" width="18" height="14" fill="#10b981" fill-opacity="0.35" stroke="#047857" stroke-width="1.5"/>')
    els.append(f'<text x="{bx+464}" y="{ly+12}" font-size="14" font-weight="700" fill="#1e293b">Parkering</text>')

    # North Arrow (top-left of map)
    nx, ny = MAP_OX + 72, MAP_OY + 92
    els.append(f'<circle cx="{nx}" cy="{ny}" r="42" fill="#ffffff" fill-opacity="0.92" stroke="#0f172a" stroke-width="2"/>')
    els.append(f'<polygon points="{nx},{ny-32} {nx+15},{ny+16} {nx},{ny+6} {nx-15},{ny+16}" fill="#0f172a"/>')
    els.append(f'<text x="{nx}" y="{ny+34}" text-anchor="middle" font-size="16" font-weight="800" fill="#0f172a">N</text>')

    # Graphic 1:500 Scale Bar (0 - 25 m -> 5 m = 118.11 px)
    sb_x, sb_y, sb_5m = 1320, H - 115, 5.0 * PPM
    scale_bar = [
        f'<text x="{sb_x}" y="{sb_y - 14}" font-size="18" font-weight="800" fill="#0f172a">MÅLESTOKK 1:500 (A4 / A3)</text>',
    ]
    for i in range(5):
        fill = "#0f172a" if i % 2 == 0 else "#ffffff"
        scale_bar.append(f'<rect x="{sb_x + i * sb_5m:.1f}" y="{sb_y}" width="{sb_5m:.1f}" height="14" fill="{fill}" stroke="#0f172a" stroke-width="1.5"/>')
        scale_bar.append(f'<text x="{sb_x + i * sb_5m:.1f}" y="{sb_y + 34}" font-size="15" font-weight="700" fill="#334155">{i*5} m</text>')
    scale_bar.append(f'<text x="{sb_x + 5 * sb_5m:.1f}" y="{sb_y + 34}" font-size="15" font-weight="700" fill="#334155">25 m</text>')

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="112" fill="#0f172a"/>',
        f'<rect x="0" y="106" width="{W}" height="6" fill="#059669"/>',
        f'<text x="55" y="50" font-size="34" font-weight="800" fill="#ffffff">{esc("BYGGESAKSTEGNING: SITUASJONSPLAN (A-001) — M = 1:500")}</text>',
        f'<text x="55" y="88" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • Kartgrunnlag: Vestfoldkart / Tønsberg kommune (19/12-2026)")}</text>',
    ]
    svg.extend(els)

    # Formal SAK10 § 5-4 Title Block
    svg.append(f'<rect x="55" y="{H - 255}" width="{W - 110}" height="215" fill="#ffffff" stroke="#0f172a" stroke-width="2.5" rx="6"/>')
    svg.append(f'<text x="82" y="{H - 210}" font-size="22" font-weight="800" fill="#0f172a">{esc("TITTELFELT (SAK10 § 5-4): A-001 SITUASJONSPLAN (NYTT TILTAK)")}</text>')
    svg.append(f'<text x="82" y="{H - 172}" font-size="17" font-weight="700" fill="#1e293b">{esc("Eiendom: Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • Tomteareal: 3 752 m²")}</text>')
    svg.append(f'<text x="82" y="{H - 138}" font-size="16" font-weight="600" fill="#334155">{esc("Utnytting: ~206 m² = 5,5 % BYA (tillatt 25 % BYA = 938 m²) • 2 p-plasser + snumulighet på egen grunn")}</text>')
    svg.append(f'<text x="82" y="{H - 106}" font-size="16" font-weight="600" fill="#334155">{esc("Minste avstander: 12,6 m vest (Trollheggveien) • 24,1 m øst • 25,3 m nord (Myrteveien) • 34,9 m sør")}</text>')
    svg.append(f'<text x="82" y="{H - 72}" font-size="15" font-weight="600" fill="#64748b">{esc("Dato kartgrunnlag: 19/12-2026 (Tønsberg kommune / Vestfoldkart) • Målestokk: 1:500 • Grenser verifisert 2007")}</text>')
    svg.extend(scale_bar)
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "situasjonsplan_konsolidering_1_500.svg")
    out_png = os.path.join(OUT_DIR, "situasjonsplan_konsolidering_1_500.png")
    out_pdf = os.path.join(OUT_DIR, "byggesak_situasjonsplan_1_500.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=1800"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Wrote {out_svg}, {out_png}, and {out_pdf}")


if __name__ == "__main__":
    main()
