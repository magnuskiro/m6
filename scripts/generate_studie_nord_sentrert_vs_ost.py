#!/usr/bin/env python3
"""
Studie A — Sammenligning Nord-tilbygg (6,00 × 3,30 m) i Stor Variant:
  VENSTRE: ALT A — Mot Øst (X=2,66..8,66 • dagens ALT 4 • flukter østvegg • maks portrom & bøk-margin!)
  HØYRE:   ALT B — Sentrert på hovedmønet (X=1,33..7,33 • møne X=4,33 • kottdør rett fra Hall 2F!)

Viser både:
  1. Portrom / Ankomst ute (Bøk R=6,0 m, ny 6,9×9,9 garasje med 4,0 m gap) + 1F/2F kottdør-tilgang
  2. Skalerte Nordfasader (møne X=5,66 vs. sentrert X=4,33) + ærlig fordel/ulempe-vurdering
"""

import math
import os
import subprocess

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def draw_panel(svg, ox, oy, mode):
    # mode = "east" (X=266..866, ridge=566) or "center" (X=133..733, ridge=433)
    sc = 0.62  # cm -> px
    def p(x, y):
        return ox + (x + 380) * sc, oy + (y + 760) * sc

    is_east = (mode == "east")
    nx1, nx2 = (266, 866) if is_east else (133, 733)
    nridge = 566 if is_east else 433
    title = "ALT A: MOT ØST (X=2,66..8,66 — DAGENS ALT 4)" if is_east else "ALT B: SENTRERT (X=1,33..7,33 — MØNE X=4,33)"
    accent = "#0284c7" if is_east else "#059669"

    # Panel box
    svg.append(f'<rect x="{ox}" y="{oy}" width="1140" height="1480" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.2" rx="14"/>')
    svg.append(f'<rect x="{ox}" y="{oy}" width="1140" height="62" fill="{accent}" rx="14"/>')
    svg.append(f'<rect x="{ox}" y="{oy+42}" width="1140" height="20" fill="{accent}"/>')
    svg.append(f'<text x="{ox+28}" y="{oy+41}" font-size="23" font-weight="800" fill="#ffffff">{esc(title)}</text>')

    # ---- TOP HALF: SITE / PORTROM / 1F & 2F KOTT OVERLAY ----
    svg.append(f'<text x="{ox+28}" y="{oy+94}" font-size="16" font-weight="800" fill="#0f172a">1. Portrom ute, Bøk (R=6,0 m), Ny Garasje (4,0 m gap) &amp; 2F Kottdør</text>')

    # Piazza / gravel court background (compact vertical window so Elevation below has zero overlap!)
    sc_top = 0.50
    def pt(x, y):
        return ox + 170 + (x + 260) * sc_top, oy + 112 + (y + 730) * sc_top

    px0, py0 = ox + 28, oy + 108
    px1, py1 = ox + 1112, oy + 685
    svg.append(f'<rect x="{px0:.1f}" y="{py0:.1f}" width="{px1-px0:.1f}" height="{py1-py0:.1f}" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5" rx="8"/>')

    clip_id = f"clip_{mode}"
    svg.append(f'<defs><clipPath id="{clip_id}"><rect x="{px0:.1f}" y="{py0:.1f}" width="{px1-px0:.1f}" height="{py1-py0:.1f}" rx="8"/></clipPath></defs>')
    svg.append(f'<g clip-path="url(#{clip_id})">')

    # Rebind p -> pt & sc -> sc_top for top half
    p = pt
    sc = sc_top

    # Beech tree R=6,0 m root protection zone (exact real offset: center X=-430, Y=-710 -> dist to (266,-330)=793 -> 1,93m, center (-510,-750) -> dist to (266,-330)=882 -> 2,82m, dist to (133,-330)=768 -> 1,68m!)
    tcx, tcy = p(-510, -750)
    tr = 600 * sc
    svg.append(f'<circle cx="{tcx:.1f}" cy="{tcy:.1f}" r="{tr:.1f}" fill="#dcfce7" fill-opacity="0.55" stroke="#16a34a" stroke-width="2.2" stroke-dasharray="8,5"/>')
    # Label inside visible portion of circle
    lx, ly = p(-180, -490)
    svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="13" font-weight="800" fill="#15803d" text-anchor="middle">BØK R=6,0 m</text>')
    svg.append(f'<text x="{lx:.1f}" y="{ly+16:.1f}" font-size="11.5" font-weight="700" fill="#166534" text-anchor="middle">(gravefri rotsone)</text>')

    # New Garage (6,9 × 9,9 m, south wall at Y = -330 - 400 = -730! X = 433..1123)
    gx1, gy1 = p(433, -730 - 180)
    gx2, gy2 = p(1123, -730)
    svg.append(f'<rect x="{gx1:.1f}" y="{gy1:.1f}" width="{gx2-gx1:.1f}" height="{gy2-gy1:.1f}" fill="#e2e8f0" stroke="#334155" stroke-width="2.4"/>')
    svg.append(f'<text x="{(gx1+gx2)/2:.1f}" y="{gy2-22:.1f}" font-size="14" font-weight="800" fill="#1e293b" text-anchor="middle">NY GARASJE 6,9 × 9,9 m (boddør sør)</text>')

    # Portrom / Piazza highlight between Beech, Garage & North Portal
    prx1, pry1 = p(nx1 - 220, -680)
    prx2, pry2 = p(nx1 + 260, -345)
    svg.append(f'<rect x="{prx1:.1f}" y="{pry1:.1f}" width="{prx2-prx1:.1f}" height="{pry2-pry1:.1f}" fill="#fef3c7" fill-opacity="0.45" stroke="#d97706" stroke-width="1.6" stroke-dasharray="6,4" rx="8"/>')
    svg.append(f'<text x="{(prx1+prx2)/2:.1f}" y="{(pry1+pry2)/2 - 4:.1f}" font-size="13.5" font-weight="800" fill="#92400e" text-anchor="middle">PORTROM / PIAZZA</text>')
    piazza_note = "Bredt, lunt ankomsttun!" if is_east else "1,33 m smalere mot vest/bøk"
    svg.append(f'<text x="{(prx1+prx2)/2:.1f}" y="{(pry1+pry2)/2 + 14:.1f}" font-size="11.5" font-weight="700" fill="#b45309" text-anchor="middle">{esc(piazza_note)}</text>')

    # 4,00 m gap arrow between Garage and ALT 4
    ax, ay1 = p(600, -730)
    _, ay2 = p(600, -330)
    svg.append(f'<line x1="{ax:.1f}" y1="{ay1:.1f}" x2="{ax:.1f}" y2="{ay2:.1f}" stroke="#dc2626" stroke-width="2.0" stroke-dasharray="5,3"/>')
    svg.append(f'<text x="{ax+8:.1f}" y="{(ay1+ay2)/2 + 5:.1f}" font-size="12.5" font-weight="800" fill="#dc2626">4,00 m gap</text>')

    # Main House North part (X=0..866, Y=0..435) showing Trapp, Hall 2F, Hovedsoverom 2F!
    hx1, hy1 = p(0, 0)
    hx2, hy2 = p(866, 420)
    svg.append(f'<rect x="{hx1:.1f}" y="{hy1:.1f}" width="{hx2-hx1:.1f}" height="{hy2-hy1:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="2.8"/>')
    # Internal 2F zones: Trapp (0..239), Hall 2F (239..470), Hovedsoverom (470..866)
    tx1, ty1 = p(0, 0); tx2, ty2 = p(239, 258)
    svg.append(f'<rect x="{tx1:.1f}" y="{ty1:.1f}" width="{tx2-tx1:.1f}" height="{ty2-ty1:.1f}" fill="#e2e8f0" stroke="#334155" stroke-width="1.6"/>')
    svg.append(f'<text x="{(tx1+tx2)/2:.1f}" y="{(ty1+ty2)/2 + 5:.1f}" font-size="13" font-weight="800" fill="#334155" text-anchor="middle">Trapp</text>')

    hlx1, hly1 = p(239, 0); hlx2, hly2 = p(470, 258)
    svg.append(f'<rect x="{hlx1:.1f}" y="{hly1:.1f}" width="{hlx2-hlx1:.1f}" height="{hly2-hly1:.1f}" fill="#dbeafe" stroke="#0284c7" stroke-width="1.8"/>')
    svg.append(f'<text x="{(hlx1+hlx2)/2:.1f}" y="{(hly1+hly2)/2 + 5:.1f}" font-size="13.5" font-weight="800" fill="#0369a1" text-anchor="middle">HALL 2F</text>')

    hsx1, hsy1 = p(470, 0); hsx2, hsy2 = p(866, 420)
    svg.append(f'<rect x="{hsx1:.1f}" y="{hsy1:.1f}" width="{hsx2-hsx1:.1f}" height="{hsy2-hsy1:.1f}" fill="#f0fdf4" stroke="#15803d" stroke-width="1.6"/>')
    svg.append(f'<text x="{(hsx1+hsx2)/2:.1f}" y="{(hsy1+hsy2)/2:.1f}" font-size="14" font-weight="800" fill="#166534" text-anchor="middle">HOVEDSOVEROM</text>')
    svg.append(f'<text x="{(hsx1+hsx2)/2:.1f}" y="{(hsy1+hsy2)/2 + 18:.1f}" font-size="12" font-weight="700" fill="#15803d" text-anchor="middle">15,4 m²</text>')

    # Main ridge line X=433
    rx_p, ry_t = p(433, -380)
    _, ry_b = p(433, 420)
    svg.append(f'<line x1="{rx_p:.1f}" y1="{ry_t:.1f}" x2="{rx_p:.1f}" y2="{ry_b:.1f}" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="10,5" opacity="0.6"/>')

    # North Addition 6,00 × 3,30 m (nx1..nx2, Y=-330..0)
    ax1, ay1 = p(nx1, -330)
    ax2, ay2 = p(nx2, 0)
    svg.append(f'<rect x="{ax1:.1f}" y="{ay1:.1f}" width="{ax2-ax1:.1f}" height="{ay2-ay1:.1f}" fill="#fefce8" stroke="#0f172a" stroke-width="2.6"/>')
    # Portal zone (left half) + Groventré/Kott zone
    nmid = nx1 + 260
    pmx, _ = p(nmid, 0)
    svg.append(f'<line x1="{pmx:.1f}" y1="{ay1:.1f}" x2="{pmx:.1f}" y2="{ay2:.1f}" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5,4"/>')
    svg.append(f'<text x="{(ax1+pmx)/2:.1f}" y="{ay1+32:.1f}" font-size="12" font-weight="800" fill="#0369a1" text-anchor="middle">PORTAL</text>')
    svg.append(f'<text x="{(ax1+pmx)/2:.1f}" y="{ay2-28:.1f}" font-size="12" font-weight="800" fill="#c2410c" text-anchor="middle">VINDFANG</text>')
    svg.append(f'<text x="{(pmx+ax2)/2:.1f}" y="{(ay1+ay2)/2:.1f}" font-size="12.5" font-weight="800" fill="#047857" text-anchor="middle">GROVENTRÉ</text>')
    svg.append(f'<text x="{(pmx+ax2)/2:.1f}" y="{(ay1+ay2)/2 + 16:.1f}" font-size="11" font-weight="700" fill="#059669" text-anchor="middle">17 m² Kott over</text>')

    # Addition ridge line
    nrx, _ = p(nridge, 0)
    svg.append(f'<line x1="{nrx:.1f}" y1="{ay1-15:.1f}" x2="{nrx:.1f}" y2="{ay2:.1f}" stroke="{accent}" stroke-width="2.8" stroke-dasharray="8,4"/>')
    svg.append(f'<text x="{nrx:.1f}" y="{ay1-22:.1f}" font-size="12" font-weight="800" fill="{accent}" text-anchor="middle">Møne X={nridge/100:.2f} m</text>')

    # Kott door indicator on Y=0
    if is_east:
        # Ridge at 566 -> natural door in Hovedsov (535..605) OR low side-door from Hall (405..465, height ~1,15m!)
        kd1, kdy = p(535, 0)
        svg.append(f'<rect x="{kd1:.1f}" y="{kdy-6:.1f}" width="{70*sc:.1f}" height="12" fill="#f43f5e" stroke="#9f1239" stroke-width="1.5"/>')
        svg.append(f'<text x="{kd1+22:.1f}" y="{kdy+24:.1f}" font-size="11.5" font-weight="800" fill="#be123c" text-anchor="middle">Full høyde (1,68 m) i Sov!</text>')
        kd2, _ = p(395, 0)
        svg.append(f'<rect x="{kd2:.1f}" y="{kdy-6:.1f}" width="{68*sc:.1f}" height="12" fill="#f59e0b" stroke="#92400e" stroke-width="1.5"/>')
        svg.append(f'<text x="{kd2+20:.1f}" y="{kdy-14:.1f}" font-size="11" font-weight="800" fill="#b45309" text-anchor="middle">Lav luke Hall (~1,05 m)</text>')
    else:
        kd1, kdy = p(395, 0)
        svg.append(f'<rect x="{kd1:.1f}" y="{kdy-6:.1f}" width="{75*sc:.1f}" height="12" fill="#10b981" stroke="#065f46" stroke-width="1.5"/>')
        svg.append(f'<text x="{kd1+22:.1f}" y="{kdy-14:.1f}" font-size="11.5" font-weight="900" fill="#047857" text-anchor="middle">FULL Kottdør (1,68 m) rett fra Hall!</text>')

    # Beech distance callout
    bdist = "2,82 m klar av R=6 m!" if is_east else "1,68 m klar av R=6 m (strammere!)"
    bcol = "#15803d" if is_east else "#d97706"
    cx_b, cy_b = p(nx1 - 85, -330)
    svg.append(f'<rect x="{cx_b-92:.1f}" y="{cy_b-14:.1f}" width="184" height="24" fill="#ffffff" stroke="{bcol}" stroke-width="1.4" rx="4"/>')
    svg.append(f'<text x="{cx_b:.1f}" y="{cy_b+2:.1f}" font-size="11" font-weight="800" fill="{bcol}" text-anchor="middle">{esc(bdist)}</text>')

    svg.append('</g>')

    # ---- MIDDLE: SCALED NORTH ELEVATION (ZERO OVERLAP!) ----
    ey = oy + 1110
    ex = ox + 310
    esc_e = 0.39
    svg.append(f'<text x="{ox+28}" y="{oy+720}" font-size="16" font-weight="800" fill="#0f172a">2. Nordfasade (sett rett fra innkjøringen / gårdsplassen)</text>')
    # Ground line
    svg.append(f'<line x1="{ox+40}" y1="{ey}" x2="{ox+1100}" y2="{ey}" stroke="#64748b" stroke-width="2.0"/>')
    # Main house gable (width 866 -> mirrored for North view! Looking South: East is LEFT, West is RIGHT!)
    # Let's map x_plan (0=West, 866=East) -> North elevation screen X = ex + (866 - x_plan) * esc_e!
    def ep(x_plan, z_cm):
        return ex + (866 - x_plan) * esc_e, ey - z_cm * esc_e

    # West wing peaking right (x_plan = -300..0, z_eave=608, z_ridge=836)
    wx1, wy1 = ep(0, 0); wx2, wy2 = ep(-300, 608)
    svg.append(f'<polygon points="{ep(0,0)[0]:.1f},{ep(0,0)[1]:.1f} {ep(-300,0)[0]:.1f},{ep(-300,0)[1]:.1f} {ep(-300,608)[0]:.1f},{ep(-300,608)[1]:.1f} {ep(-300,836)[0]:.1f},{ep(-300,836)[1]:.1f} {ep(0,836)[0]:.1f},{ep(0,836)[1]:.1f}" fill="#f1f5f9" stroke="#334155" stroke-width="2.0"/>')
    # Main house body (0..866, eave 608, ridge 886 at X=433)
    mpts = [ep(866, 0), ep(0, 0), ep(0, 608), ep(433, 886), ep(866, 608)]
    svg.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in mpts)}" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>')
    # Main roof eaves/fascia dark
    svg.append(f'<polyline points="{ep(866+50, 576)[0]:.1f},{ep(866+50, 576)[1]:.1f} {ep(433, 886)[0]:.1f},{ep(433, 886)[1]:.1f} {ep(-50, 576)[0]:.1f},{ep(-50, 576)[1]:.1f}" fill="none" stroke="#1e293b" stroke-width="5.5"/>')
    # Loft gable window (centered X=433)
    lx1, ly1 = ep(493, 745); lx2, ly2 = ep(373, 635)
    svg.append(f'<rect x="{lx1:.1f}" y="{ly1:.1f}" width="{lx2-lx1:.1f}" height="{ly2-ly1:.1f}" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6"/>')
    # 2F windows (Hovedsov east X=600..720 + Hall/Trapp X=110..230 if east)
    for wx_a, wx_b in [(600, 720), (110, 230)]:
        a1, b1 = ep(wx_b, 530); a2, b2 = ep(wx_a, 390)
        svg.append(f'<rect x="{a1:.1f}" y="{b1:.1f}" width="{a2-a1:.1f}" height="{b2-b1:.1f}" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.5"/>')

    # North Addition gable (nx1..nx2, eave Z=310, ridge Z=502 at nridge!)
    apts = [ep(nx2, 0), ep(nx1, 0), ep(nx1, 310), ep(nridge, 502), ep(nx2, 310)]
    svg.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in apts)}" fill="#fefce8" stroke="#0f172a" stroke-width="2.4"/>')
    svg.append(f'<polyline points="{ep(nx2+25, 294)[0]:.1f},{ep(nx2+25, 294)[1]:.1f} {ep(nridge, 502)[0]:.1f},{ep(nridge, 502)[1]:.1f} {ep(nx1-25, 294)[0]:.1f},{ep(nx1-25, 294)[1]:.1f}" fill="none" stroke="{accent}" stroke-width="5.0"/>')
    # Portal opening (west half of addition: nx1..nx1+260)
    po1, poy1 = ep(nx1+250, 260); po2, poy2 = ep(nx1+18, 0)
    svg.append(f'<rect x="{po1:.1f}" y="{poy1:.1f}" width="{po2-po1:.1f}" height="{poy2-poy1:.1f}" fill="#e2e8f0" stroke="#334155" stroke-width="1.8"/>')
    svg.append(f'<text x="{(po1+po2)/2:.1f}" y="{(poy1+poy2)/2 + 4:.1f}" font-size="11.5" font-weight="800" fill="#0369a1" text-anchor="middle">PORTAL</text>')
    # Ridge alignment dashed guide
    mx, my_top = ep(433, 910); _, my_bot = ep(433, 0)
    svg.append(f'<line x1="{mx:.1f}" y1="{my_top:.1f}" x2="{mx:.1f}" y2="{my_bot:.1f}" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="6,4" opacity="0.7"/>')
    nrx_e, nry_e = ep(nridge, 502)
    svg.append(f'<circle cx="{nrx_e:.1f}" cy="{nry_e:.1f}" r="6" fill="{accent}"/>')
    rnote = "Møne forskjøvet 1,33 m øst (flukter østvegg!)" if is_east else "Møne 100 % på hovedmøne X=4,33 (symmetri!)"
    svg.append(f'<text x="{ox+570}" y="{ey+32}" font-size="13.5" font-weight="800" fill="{accent}" text-anchor="middle">{esc(rnote)}</text>')

    # ---- BOTTOM: PROS & CONS BOX (clean ASCII badges, no missing emoji glyphs!) ----
    by0 = ey + 52
    svg.append(f'<rect x="{ox+28}" y="{by0}" width="1084" height="300" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6" rx="10"/>')
    if is_east:
        bullets = [
            ("+", "#059669", "BEST PORTROM & ANKOMST UTE:", "1,33 m bredere, mer åpent gårdsrom mot vest og bøk (2,82 m klar av R=6 m!)."),
            ("+", "#059669", "FLUKTER ØSTVEGGEN (X=8,66):", "Ren, ubrutt østfasade uten innrykk; 100 % rett linje inn i Privat Hall 1F."),
            ("+", "#059669", "BEHOLDER NORDVINDU I TRAPP:", "2F trappevindu nord forblir 100 % fritt og lyst."),
            ("!", "#d97706", "ULEMPE — KOTTDØR I 2. ETG:", "Full høyde (1,68 m) treffer Hovedsoverom. Dør fra Hall 2F gir bare ~1,05 m lav luke — med mindre portalen utvides +65 cm vestover!"),
        ]
    else:
        bullets = [
            ("+", "#059669", "FULL KOTTDØR RETT FRA HALL 2F:", "Mønehøyde 1,68 m rett ut fra Hall 2F → Hovedsoverom får 100 % hel nordvegg!"),
            ("+", "#059669", "100 % SYMMETRISK NORDFASADE:", "Tilbyggets møne sitter rett under hovedmønet (X=4,33) — svært klassisk!"),
            ("+", "#059669", "ØST-BIINNGANG 1,33 m LENGER FRA NABO:", "Mer skjermet Z=0,00 biinngang mot øst."),
            ("!", "#d97706", "ULEMPE — PORTROM & BØK:", "Skyver NV-hjørnet 1,33 m nærmere bøkens rotsone (1,68 m klar av R=6 m), smalere portrom vest, og avtrapping mot østvegg."),
        ]
    y_cur = by0 + 36
    for sym, scol, head, body in bullets:
        svg.append(f'<circle cx="{ox+54}" cy="{y_cur-5}" r="11" fill="{scol}"/>')
        svg.append(f'<text x="{ox+54}" y="{y_cur}" font-size="14" font-weight="900" fill="#ffffff" text-anchor="middle">{sym}</text>')
        svg.append(f'<text x="{ox+74}" y="{y_cur}" font-size="14" font-weight="800" fill="#0f172a">{esc(head)}</text>')
        svg.append(f'<text x="{ox+74}" y="{y_cur+21}" font-size="12.6" font-weight="500" fill="#475569">{esc(body)}</text>')
        y_cur += 68


def main():
    W, H = 2420, 1740
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#f1f5f9"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="115" width="{W}" height="7" fill="#0284c7"/>',
        f'<text x="54" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("STUDIE A — NORD-TILBYGG (6,00 × 3,30 m): MOT ØST (ALT 4) VS. SENTRERT (X=4,33)")}</text>',
        f'<text x="54" y="94" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Avveiing mellom Portrom/Ankomst ute + Bøk-margin (R=6,0 m) vs. Kottdør fra Hall 2. etg & symmetrisk nordfasade")}</text>',
    ]
    draw_panel(svg, 54, 152, "east")
    draw_panel(svg, 1226, 152, "center")
    # Footer tip: Hybrid compromise X=1,90..8,66!
    svg.append(f'<rect x="54" y="{H-82}" width="{W-108}" height="56" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" rx="10"/>')
    svg.append(f'<text x="{W/2}" y="{H-47}" font-size="16" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("TIPS / KOMPROMISS: Hvis portrom & fluktende østvegg (ALT A) er viktigst, gir en +65 cm bredere portal mot vest (X=2,00..8,66 = 6,66 m) ca. 1,35 m kottdør-høyde fra Hall 2F + fortsatt >2,2 m klar av Bøk R=6 m!")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "studie_stor_nord_sentrert_vs_ost.svg")
    out_png = os.path.join(OUT_DIR, "studie_stor_nord_sentrert_vs_ost.png")
    out_pdf = os.path.join(OUT_DIR, "studie_stor_nord_sentrert_vs_ost.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print("Generated:", out_svg, out_png, out_pdf)


if __name__ == "__main__":
    main()
