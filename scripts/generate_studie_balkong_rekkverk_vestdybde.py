#!/usr/bin/env python3
"""
Studie B — Komplett visuell sammenligning for Stor Variant (14,70 m):
  RAD 1 (Vestfasade 1:100):
    1) INGEN NV-balkong + 2-søylers Syd-veranda (Tre-rekkverk)
    2) LITEN NV-balkong (1,59 m klar av trappevindu) + GLASSREKKVERK PÅ BEGGE (NV + Syd 2 søyler!)
    3) STOR NV-balkong (4,05 m helt til nordveggen!) + GLASSREKKVERK PÅ BEGGE — viser eksakt effekt på 1F/2F trappevindu!
  RAD 2 (Sørfasade 1:100 — alltid 2 søyler!):
    - Tre-spilerekkverk vs. Glassrekkverk på 2-søylers Syd-veranda
  RAD 3 (Vestfløy-dybde i 1F Stue-plan & kostnad!):
    - 2,40 m dybde (EKSKT PÅ EKSISTERENDE 2,32 m 1947-KJELLERMUR! Sparer ~130–170 k!) vs. 3,00 m dybde (ny ringmur/fjellpigging)
"""

import os
import subprocess

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def draw_west_elev(svg, ox, oy, variant):
    """Draw scaled West elevation of STOR (14,70 m: 4,05 N | 6,10 wing | 4,55 S) with verified pipe Y=717..772 & 2-post South Veranda."""
    sc = 0.38
    W_BOX = 820
    base_y = oy + 492
    x0 = ox + 75

    def p(y_cm, z_cm):
        return x0 + y_cm * sc, base_y - z_cm * sc

    titles = {
        "none_wood": ("1. INGEN NV-BALKONG (Tre-rekkverk Sør)", "#475569", "Ingen NV-konflikt • Sparer ~150 k • 100 % klassisk!"),
        "small_glass": ("2. LITEN NV (1,59 m) + GLASS PÅ BEGGE", "#0284c7", "100 % klar av trappevindu • Helhetlig glass NV + Sør!"),
        "large_glass": ("3. STOR NV (4,05 m til nordvegg!) + GLASS", "#7c3aed", "Går helt til nordvegg! OBS: dekker topp 1F trappevindu"),
    }
    title, accent, sub = titles[variant]

    svg.append(f'<rect x="{ox}" y="{oy}" width="{W_BOX}" height="565" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="12"/>')
    svg.append(f'<rect x="{ox}" y="{oy}" width="{W_BOX}" height="52" fill="{accent}" rx="12"/>')
    svg.append(f'<rect x="{ox}" y="{oy+34}" width="{W_BOX}" height="18" fill="{accent}"/>')
    svg.append(f'<text x="{ox+20}" y="{oy+34}" font-size="18" font-weight="800" fill="#ffffff">{esc(title)}</text>')
    svg.append(f'<text x="{ox+20}" y="{oy+76}" font-size="13.5" font-weight="700" fill="{accent}">{esc(sub)}</text>')

    # Ground line
    svg.append(f'<line x1="{ox+25}" y1="{base_y}" x2="{ox+W_BOX-25}" y2="{base_y}" stroke="#64748b" stroke-width="2"/>')

    # Main house wall (Y=0..1470, Z=0..608) & main roof (Z=608..886)
    mx1, my1 = p(0, 608); mx2, my2 = p(1470, 0)
    svg.append(f'<rect x="{mx1:.1f}" y="{my1:.1f}" width="{mx2-mx1:.1f}" height="{my2-my1:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="2.0"/>')
    rx1, ry1 = p(-40, 886); rx2, ry2 = p(1510, 608)
    svg.append(f'<rect x="{rx1:.1f}" y="{ry1:.1f}" width="{rx2-rx1:.1f}" height="{ry2-ry1:.1f}" fill="#334155" stroke="#0f172a" stroke-width="1.8"/>')

    # West cross-gable wing (Y=405..1015, WMID=710, ridge Z=836!)
    gpts = [p(405, 0), p(1015, 0), p(1015, 608), p(710, 836), p(405, 608)]
    svg.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in gpts)}" fill="#f8fafc" stroke="#0f172a" stroke-width="2.2"/>')
    svg.append(f'<polyline points="{p(365,578)[0]:.1f},{p(365,578)[1]:.1f} {p(710,836)[0]:.1f},{p(710,836)[1]:.1f} {p(1055,578)[0]:.1f},{p(1055,578)[1]:.1f}" fill="none" stroke="#1e293b" stroke-width="4.5"/>')

    # Verified UNMOVED 1947 Chimney (Y=717..772 -> +7 cm CLEAR SOUTH of ridge Y=710!)
    ch1, chy1 = p(717, 926); ch2, chy2 = p(772, 790)
    svg.append(f'<rect x="{ch1:.1f}" y="{chy1:.1f}" width="{ch2-ch1:.1f}" height="{chy2-chy1:.1f}" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>')
    svg.append(f'<text x="{(ch1+ch2)/2:.1f}" y="{chy1-8:.1f}" font-size="10.5" font-weight="800" fill="#9a3412" text-anchor="middle">1947-pipe (+7cm klar møne)</text>')

    # Windows on West wing (3× 120×140 in 2F, 120 + 160 door + 120 in 1F)
    for wy in [484, 650, 816]:
        a1, b1 = p(wy, 515); a2, b2 = p(wy+120, 375)
        svg.append(f'<rect x="{a1:.1f}" y="{b1:.1f}" width="{a2-a1:.1f}" height="{b2-b1:.1f}" fill="#bae6fd" stroke="#0f172a" stroke-width="1.3"/>')
    for wy, h_bot in [(484, 90), (630, 0), (816, 90)]:
        w = 160 if h_bot == 0 else 120
        a1, b1 = p(wy, 230); a2, b2 = p(wy+w, h_bot)
        svg.append(f'<rect x="{a1:.1f}" y="{b1:.1f}" width="{a2-a1:.1f}" height="{b2-b1:.1f}" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.3"/>')

    # North flank stair windows (Y=126..246: 1F/mid-landing Z=150..290, 2F Z=375..515)
    for zt, zb in [(285, 145), (515, 375)]:
        a1, b1 = p(126, zt); a2, b2 = p(246, zb)
        svg.append(f'<rect x="{a1:.1f}" y="{b1:.1f}" width="{a2-a1:.1f}" height="{b2-b1:.1f}" fill="#bae6fd" stroke="#0284c7" stroke-width="1.4"/>')
    # South flank windows (Y=1224..1344)
    for zt, zb in [(230, 90), (515, 375)]:
        a1, b1 = p(1224, zt); a2, b2 = p(1344, zb)
        svg.append(f'<rect x="{a1:.1f}" y="{b1:.1f}" width="{a2-a1:.1f}" height="{b2-b1:.1f}" fill="#bae6fd" stroke="#0f172a" stroke-width="1.3"/>')

    # South Veranda (ALWAYS 2 POSTS! Y=1470..1700, floor Z=295, railing Z=295..400)
    sv1, svy1 = p(1470, 310); sv2, svy2 = p(1700, 285)
    svg.append(f'<rect x="{sv1:.1f}" y="{svy1:.1f}" width="{sv2-sv1:.1f}" height="{svy2-svy1:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>')
    # Post under South Veranda!
    px_s, py_st = p(1684, 285); _, py_sb = p(1684, 0)
    svg.append(f'<rect x="{px_s-5:.1f}" y="{py_st:.1f}" width="10" height="{py_sb-py_st:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>')
    # Railing on South Veranda (wood spindles vs glass matching NV!)
    rg1, rgy1 = p(1470, 405); rg2, rgy2 = p(1700, 310)
    if variant == "none_wood":
        svg.append(f'<rect x="{rg1:.1f}" y="{rgy1:.1f}" width="{rg2-rg1:.1f}" height="{rgy2-rgy1:.1f}" fill="#ffffff" fill-opacity="0.7" stroke="#0f172a" stroke-width="1.6"/>')
        for sx in range(1485, 1695, 18):
            lx, _ = p(sx, 0)
            svg.append(f'<line x1="{lx:.1f}" y1="{rgy1:.1f}" x2="{lx:.1f}" y2="{rgy2:.1f}" stroke="#475569" stroke-width="1.2"/>')
    else:
        svg.append(f'<rect x="{rg1:.1f}" y="{rgy1:.1f}" width="{rg2-rg1:.1f}" height="{rgy2-rgy1:.1f}" fill="#38bdf8" fill-opacity="0.28" stroke="#0284c7" stroke-width="1.8"/>')
        svg.append(f'<line x1="{rg1:.1f}" y1="{rgy1:.1f}" x2="{rg2:.1f}" y2="{rgy1:.1f}" stroke="#0f172a" stroke-width="2.2"/>')

    # NV Balcony according to variant
    if variant == "small_glass":
        nb1, nby1 = p(246, 310); nb2, nby2 = p(405, 285)
        svg.append(f'<rect x="{nb1:.1f}" y="{nby1:.1f}" width="{nb2-nb1:.1f}" height="{nby2-nby1:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>')
        nr1, nry1 = p(246, 405); nr2, nry2 = p(405, 310)
        svg.append(f'<rect x="{nr1:.1f}" y="{nry1:.1f}" width="{nr2-nr1:.1f}" height="{nry2-nry1:.1f}" fill="#38bdf8" fill-opacity="0.28" stroke="#0284c7" stroke-width="1.8"/>')
        svg.append(f'<line x1="{nr1:.1f}" y1="{nry1:.1f}" x2="{nr2:.1f}" y2="{nry1:.1f}" stroke="#0f172a" stroke-width="2.2"/>')
        svg.append(f'<text x="{(nb1+nb2)/2:.1f}" y="{nry1-10:.1f}" font-size="11" font-weight="800" fill="#0369a1" text-anchor="middle">1,59 m NV</text>')
    elif variant == "large_glass":
        nb1, nby1 = p(0, 310); nb2, nby2 = p(405, 285)
        svg.append(f'<rect x="{nb1:.1f}" y="{nby1:.1f}" width="{nb2-nb1:.1f}" height="{nby2-nby1:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>')
        # Outer NV post optional at Y=0 to support 4,05 m span!
        px_n, py_nt = p(16, 285); _, py_nb = p(16, 0)
        svg.append(f'<rect x="{px_n-5:.1f}" y="{py_nt:.1f}" width="10" height="{py_nb-py_nt:.1f}" fill="#ffffff" stroke="#7c3aed" stroke-width="1.8"/>')
        nr1, nry1 = p(0, 405); nr2, nry2 = p(405, 310)
        svg.append(f'<rect x="{nr1:.1f}" y="{nry1:.1f}" width="{nr2-nr1:.1f}" height="{nry2-nry1:.1f}" fill="#38bdf8" fill-opacity="0.28" stroke="#7c3aed" stroke-width="1.8"/>')
        svg.append(f'<line x1="{nr1:.1f}" y1="{nry1:.1f}" x2="{nr2:.1f}" y2="{nry1:.1f}" stroke="#0f172a" stroke-width="2.2"/>')
        svg.append(f'<text x="{(nb1+nb2)/2:.1f}" y="{nry1-10:.1f}" font-size="11" font-weight="800" fill="#6d28d9" text-anchor="middle">4,05 m helt til nordvegg (m/ 1 hjørnesøyle)</text>')
        # Red alert circle on 1F stair window overlap!
        wx_c, wy_c = p(186, 285)
        svg.append(f'<circle cx="{wx_c:.1f}" cy="{wy_c:.1f}" r="18" fill="none" stroke="#ef4444" stroke-width="2.5"/>')
        svg.append(f'<text x="{wx_c+24:.1f}" y="{wy_c+32:.1f}" font-size="10.5" font-weight="800" fill="#dc2626">OBS: Dekke kutter topp 1F trappevindu</text>')

    # Caption strip at bottom of card
    notes = {
        "none_wood": "Syd-veranda har 2 søyler + klassisk tre-rekkverk. Kan evt. kombineres med overbygd vest-veranda (1F) senere.",
        "small_glass": "Glassrekkverk på BEGGE balkonger (NV + 2-søylers Syd). 100 % helhetlig, null krasj mot trappevindu!",
        "large_glass": "Gir 12,2 m² NV-balkong + tørt tak over hele NV-platting, men krever senket 1F trappevindu + hjørnesøyle NV.",
    }
    svg.append(f'<text x="{ox+20}" y="{oy+538}" font-size="12.5" font-weight="600" fill="#334155">{esc(notes[variant])}</text>')


def draw_south_railing_panel(svg, ox, oy):
    svg.append(f'<rect x="{ox}" y="{oy}" width="1220" height="440" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="12"/>')
    svg.append(f'<rect x="{ox}" y="{oy}" width="1220" height="50" fill="#0f172a" rx="12"/>')
    svg.append(f'<rect x="{ox}" y="{oy+32}" width="1220" height="18" fill="#0f172a"/>')
    svg.append(f'<text x="{ox+24}" y="{oy+33}" font-size="18.5" font-weight="800" fill="#ffffff">{esc("SØRFASADE (2 SØYLER LÅST) — HVITT TRE-SPILEREKKVERK VS. GLASSREKKVERK")}</text>')

    for idx, (label, is_glass, sub) in enumerate([
        ("A. Hvitt Tre-Spilerekkverk (begge balkonger)", False, "Mest 1947-herskapelig • Rimeligst • Krever maling"),
        ("B. Glassrekkverk m/ hvit håndløper (begge balkonger)", True, "Maks utsyn fra 2F Sørstue • Vedlikeholdsfritt • Matcher NV-glass!"),
    ]):
        bx = ox + 45 + idx * 590
        by = oy + 408
        sc = 0.29
        def sp(x, z): return bx + 110 + x * sc, by - z * sc
        svg.append(f'<text x="{bx}" y="{oy+80}" font-size="15" font-weight="800" fill="#0f172a">{esc(label)}</text>')
        svg.append(f'<text x="{bx}" y="{oy+100}" font-size="12.5" font-weight="600" fill="#475569">{esc(sub)}</text>')
        svg.append(f'<line x1="{bx}" y1="{by}" x2="{bx+540}" y2="{by}" stroke="#64748b" stroke-width="2"/>')
        # Main South gable (866 cm) + West wing (300 cm left)
        wx1, wy1 = sp(-300, 608); wx2, wy2 = sp(0, 0)
        svg.append(f'<rect x="{wx1:.1f}" y="{wy1:.1f}" width="{wx2-wx1:.1f}" height="{wy2-wy1:.1f}" fill="#f1f5f9" stroke="#334155" stroke-width="1.6"/>')
        gpts = [sp(0, 0), sp(866, 0), sp(866, 608), sp(433, 886), sp(0, 608)]
        svg.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in gpts)}" fill="#ffffff" stroke="#0f172a" stroke-width="2.0"/>')
        svg.append(f'<polyline points="{sp(-40,582)[0]:.1f},{sp(-40,582)[1]:.1f} {sp(433,886)[0]:.1f},{sp(433,886)[1]:.1f} {sp(906,582)[0]:.1f},{sp(906,582)[1]:.1f}" fill="none" stroke="#1e293b" stroke-width="4.5"/>')
        # Side windows 1F & 2F
        for xw in [85, 661]:
            for zt, zb in [(230, 90), (515, 375)]:
                a1, b1 = sp(xw, zt); a2, b2 = sp(xw+120, zb)
                svg.append(f'<rect x="{a1:.1f}" y="{b1:.1f}" width="{a2-a1:.1f}" height="{b2-b1:.1f}" fill="#bae6fd" stroke="#0f172a" stroke-width="1.2"/>')
        # Centered M20 1F + M16 2F veranda doors
        for xw, w, zt, zb in [(333, 200, 230, 0), (353, 160, 515, 295)]:
            a1, b1 = sp(xw, zt); a2, b2 = sp(xw+w, zb)
            svg.append(f'<rect x="{a1:.1f}" y="{b1:.1f}" width="{a2-a1:.1f}" height="{b2-b1:.1f}" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.3"/>')
        # 2-Post South Veranda (X=238..628, Z=295)
        v1, vy1 = sp(238, 310); v2, vy2 = sp(628, 285)
        svg.append(f'<rect x="{v1:.1f}" y="{vy1:.1f}" width="{v2-v1:.1f}" height="{vy2-vy1:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>')
        for px_c in [250, 616]:
            px_s, py_st = sp(px_c, 285); _, py_sb = sp(px_c, 0)
            svg.append(f'<rect x="{px_s-4:.1f}" y="{py_st:.1f}" width="8" height="{py_sb-py_st:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.7"/>')
        r1, ry1 = sp(238, 405); r2, ry2 = sp(628, 310)
        if not is_glass:
            svg.append(f'<rect x="{r1:.1f}" y="{ry1:.1f}" width="{r2-r1:.1f}" height="{ry2-ry1:.1f}" fill="#ffffff" fill-opacity="0.78" stroke="#0f172a" stroke-width="1.6"/>')
            for sx in range(254, 622, 20):
                lx, _ = sp(sx, 0)
                svg.append(f'<line x1="{lx:.1f}" y1="{ry1:.1f}" x2="{lx:.1f}" y2="{ry2:.1f}" stroke="#475569" stroke-width="1.2"/>')
        else:
            svg.append(f'<rect x="{r1:.1f}" y="{ry1:.1f}" width="{r2-r1:.1f}" height="{ry2-ry1:.1f}" fill="#38bdf8" fill-opacity="0.26" stroke="#0284c7" stroke-width="1.8"/>')
            svg.append(f'<line x1="{r1:.1f}" y1="{ry1:.1f}" x2="{r2:.1f}" y2="{ry1:.1f}" stroke="#0f172a" stroke-width="2.2"/>')


def draw_west_depth_panel(svg, ox, oy):
    """Compare West Wing depth: 2,40 m (EXACT on existing 2,32 m cellar wall!) vs. 3,00 m (new foundation/rock chipping)."""
    svg.append(f'<rect x="{ox}" y="{oy}" width="1260" height="440" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="12"/>')
    svg.append(f'<rect x="{ox}" y="{oy}" width="1260" height="50" fill="#059669" rx="12"/>')
    svg.append(f'<rect x="{ox}" y="{oy+32}" width="1260" height="18" fill="#059669"/>')
    svg.append(f'<text x="{ox+24}" y="{oy+33}" font-size="18.5" font-weight="800" fill="#ffffff">{esc("VESTFLØY-DYBDE: 2,40 m (PÅ EKSIST. 2,32 m KJELLERMUR!) VS. 3,00 m (NY RINGMUR)")}</text>')

    sc = 0.29
    for idx, (depth_cm, label, color, bullets) in enumerate([
        (240, "A. 2,40 m DYBDE (På eksist. 2,32 m mur!)", "#059669", [
            "Innv. stuebredde: 6,39 m (god plass til hjørnesofa + peis!)",
            "0 ny graving/fjellpigging langs nordre 3,94 m vest!",
            "Kun ~2,15 m sør-forlengelse (over gl. vest-kjellertrapp)",
            "BESPARELSE: ~130–170 000 kr (DP02 + DP03A)!",
        ]),
        (300, "B. 3,00 m DYBDE (Ny ringmur +68 cm ut)", "#0284c7", [
            "Innv. stuebredde: 6,99 m (+60 cm ekstra luft i stue/2F)",
            "Ny såle/ringmur & fjellpigging langs hele 6,10 m vest",
            "Større NV/SV-plattinger og dypere NV-balkong (3,00 m)",
            "MERKOSTNAD: +130–170 000 kr vs. 2,40 m!",
        ]),
    ]):
        bx = ox + 36 + idx * 615
        by = oy + 106
        svg.append(f'<text x="{bx}" y="{oy+82}" font-size="15" font-weight="800" fill="{color}">{esc(label)}</text>')

        # Mini plan of 1F Veststue (X = -depth .. 427, Y = 405..1015)
        def mp(x, y): return bx + (x + 320) * sc, by + (y - 405) * sc
        ex1, ey1 = mp(-240, 405); ex2, ey2 = mp(0, 815)
        svg.append(f'<rect x="{ex1:.1f}" y="{ey1:.1f}" width="{ex2-ex1:.1f}" height="{ey2-ey1:.1f}" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8" stroke-dasharray="6,3"/>')
        wx1, wy1 = mp(-depth_cm, 405); wx2, wy2 = mp(427, 1015)
        svg.append(f'<rect x="{wx1:.1f}" y="{wy1:.1f}" width="{wx2-wx1:.1f}" height="{wy2-wy1:.1f}" fill="#fffbeb" fill-opacity="0.55" stroke="#0f172a" stroke-width="2.0"/>')
        if depth_cm > 240:
            nx1, ny1 = mp(-300, 405); nx2, ny2 = mp(-240, 1015)
            svg.append(f'<rect x="{nx1:.1f}" y="{ny1:.1f}" width="{nx2-nx1:.1f}" height="{ny2-ny1:.1f}" fill="#fee2e2" fill-opacity="0.7" stroke="#dc2626" stroke-width="1.5"/>')
        cx1, cy1 = mp(135, 717); cx2, cy2 = mp(230, 772)
        svg.append(f'<rect x="{cx1:.1f}" y="{cy1:.1f}" width="{cx2-cx1:.1f}" height="{cy2-cy1:.1f}" fill="#b45309" stroke="#78350f" stroke-width="1.5"/>')
        sx1, sy1 = mp(-depth_cm + 25, 560); sx2, sy2 = mp(-depth_cm + 235, 635)
        svg.append(f'<rect x="{sx1:.1f}" y="{sy1:.1f}" width="{sx2-sx1:.1f}" height="{sy2-sy1:.1f}" fill="#ffffff" stroke="#475569" stroke-width="1.5" rx="3"/>')
        sx3, sy3 = mp(-depth_cm + 25, 480); sx4, sy4 = mp(-depth_cm + 95, 635)
        svg.append(f'<rect x="{sx3:.1f}" y="{sy3:.1f}" width="{sx4-sx3:.1f}" height="{sy4-sy3:.1f}" fill="#ffffff" stroke="#475569" stroke-width="1.5" rx="3"/>')
        svg.append(f'<text x="{(wx1+wx2)/2:.1f}" y="{wy2+18:.1f}" font-size="11.5" font-weight="800" fill="#0f172a" text-anchor="middle">Innv. bredde: {(depth_cm+427-28)/100:.2f} m</text>')

        # Clean bullets BELOW mini plan (zero horizontal overflow!)
        ty = wy2 + 44
        for b in bullets:
            svg.append(f'<text x="{bx}" y="{ty}" font-size="12.5" font-weight="600" fill="#334155">• {esc(b)}</text>')
            ty += 24


def main():
    W, H = 2600, 1210
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#f1f5f9"/>',
        f'<rect x="0" y="0" width="{W}" height="114" fill="#0f172a"/>',
        f'<rect x="0" y="107" width="{W}" height="7" fill="#059669"/>',
        f'<text x="48" y="50" font-size="33" font-weight="800" fill="#ffffff">{esc("STUDIE B — REKKVERK (GLASS VS. TRE), NV-BALKONG (INGEN / LITEN / STOR) & VESTFLØY-DYBDE (2,40 VS. 3,00 m)")}</text>',
        f'<text x="48" y="88" font-size="18" font-weight="500" fill="#cbd5e1">{esc("Alltid 2 søyler under Syd-veranda • Verifisert uflyttet 1947-pipe (+7 cm klar møne Y=7,10) • Konkrete kostnads- og fasadekonsekvenser")}</text>',
    ]
    draw_west_elev(svg, 48, 138, "none_wood")
    draw_west_elev(svg, 890, 138, "small_glass")
    draw_west_elev(svg, 1732, 138, "large_glass")
    draw_south_railing_panel(svg, 48, 728)
    draw_west_depth_panel(svg, 1292, 728)
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "studie_stor_balkong_rekkverk_vestdybde.svg")
    out_png = os.path.join(OUT_DIR, "studie_stor_balkong_rekkverk_vestdybde.png")
    out_pdf = os.path.join(OUT_DIR, "studie_stor_balkong_rekkverk_vestdybde.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2600"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print("Generated:", out_svg, out_png, out_pdf)


if __name__ == "__main__":
    main()
