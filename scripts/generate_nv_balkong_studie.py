#!/usr/bin/env python3
"""
Separat arkitekturstudie: NV-BALKONG (3,00 × 1,59 m, fritthengende, 0 søyler)
Sammenligning av:
  A) GLASSREKKVERK (rammeløst laminert glass + slank mørk dekkekant/håndløper)
  B) HVITT SPILEREKKVERK (klassiske hvite vertikale trespiler — 100 % lik Syd-veranda!)

Genererer to separate sammenligningsplansjer (rører IKKE låste byggesøknadstegninger):
  - assets/images/drawings/studie_nv_balkong_3d.png       (2×2: 3D Nord-Vest + 3D Adkomst Nord)
  - assets/images/drawings/studie_nv_balkong_fasader.png  (2×2: 1:100 Fasade Vest + 1:100 Fasade Nord)
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_3d_konsolidering as m3
import generate_fasader_konsolidering as fk

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

BALC_Y_S = m3.WY2_3D       # 821,0 cm (north wall of west wing)
BALC_Y_N = 980.0           # 980,0 cm (1,59 m cantilevered north — aligns with 2F stair window center mullion!)
BALC_X1 = -m3.WEST_D       # -300,0 cm (flush with west wing west facade)
BALC_X2 = 0.0              # 0,0 cm (flush with main house west wall)
BALC_Z = m3.Z_FLOOR2       # 320,0 cm (2. etg floor deck)
BALC_SLAB_H = 20.0         # 20 cm slim cantilevered slab (Z = 300..320)


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render_png(svg_path, png_path, width):
    subprocess.run(
        ["inkscape", svg_path, "--export-type=png", f"--export-filename={png_path}", f"--export-width={width}"],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


# =============================================================================
# DEL 1: 3D-SAMMENLIGNING (NV + RETT NORD — GLASS VS. SPILER!)
# =============================================================================
def add_nv_balcony_3d(sc, view, style="glass"):
    """
    Legger til fritthengende NV-balkong (3,00 × 1,59 m, 0 søyler) + M10×23 balkongdør i 2F Hagestue nord.
    - I NV: vestfløy nordvegg er layer=4, dør=5, balkongdekke=5.5, rekkverk=6.2 (under vestfløy gavl=8 og tak=9!).
    - I N:  vestfløy nordvegg er layer=1.0, dør=1.2, balkongdekke=1.45, rekkverk=1.65 (bak hovedhus nordgavl=2.0!).
    """
    is_nv = (view == "nv")
    l_door = 5.0 if is_nv else 1.25
    l_slab = 5.5 if is_nv else 1.45
    l_rail = 6.2 if is_nv else 1.65

    # 1) 2F Hagestue nord: M10×23 balkongdør ('+' overglass + nederfelt, X=-198..-102, Z=322..550)
    m3.add_kors_north(sc, BALC_Y_S, -198.0, -102.0, 322.0, 550.0, single=False, is_door=True, layer=l_door)

    # 2) Fritthengende balkongdekke (Z = 300..320, 0 søyler!)
    z0, z1 = BALC_Z - BALC_SLAB_H, BALC_Z
    slab_front = "#334155" if style == "glass" else "#ffffff"
    slab_side = "#1e293b" if style == "glass" else "#f1f5f9"
    slab_stroke = "#0f172a" if style == "glass" else "#334155"
    slab_under = "#475569" if style == "glass" else "#cbd5e1"

    # Underside (synlig fra øyehøyde NORD hvor Z_cam=200 < 300!)
    if view == "n":
        sc.add_poly([(BALC_X1, BALC_Y_S, z0), (BALC_X2, BALC_Y_S, z0),
                     (BALC_X2, BALC_Y_N, z0), (BALC_X1, BALC_Y_N, z0)],
                    slab_under, stroke=slab_stroke, sw=1.2, layer=l_slab, auto_shade=False)
    # Overside (tredekke/skifer, synlig fra NV hvor Z_cam=960 > 320!)
    if is_nv:
        sc.add_poly([(BALC_X1, BALC_Y_S, z1), (BALC_X2, BALC_Y_S, z1),
                     (BALC_X2, BALC_Y_N, z1), (BALC_X1, BALC_Y_N, z1)],
                    "#94a3b8", stroke="#334155", sw=1.2, layer=l_slab)
        # Vestkant av dekket (X = -300, synlig fra NV!)
        sc.add_poly([(BALC_X1, BALC_Y_S, z0), (BALC_X1, BALC_Y_N, z0),
                     (BALC_X1, BALC_Y_N, z1), (BALC_X1, BALC_Y_S, z1)],
                    slab_side, stroke=slab_stroke, sw=1.4, layer=l_slab)
    # Nordkant av dekket (Y = 980, synlig fra både NV og N!)
    sc.add_poly([(BALC_X1, BALC_Y_N, z0), (BALC_X2, BALC_Y_N, z0),
                 (BALC_X2, BALC_Y_N, z1), (BALC_X1, BALC_Y_N, z1)],
                slab_front, stroke=slab_stroke, sw=1.4, layer=l_slab)

    # 3) REKKVERK — enten GLASSREKKVERK eller HVITT SPILEREKKVERK (lik Syd-veranda!)
    if style == "glass":
        h = 104.0
        zt = z1 + h
        # Nord-glassfelt (Y = 980, X = -300..0) — 2 glassplater med diskret fuge i midten
        sc.add_poly([(BALC_X1, BALC_Y_N, z1), (BALC_X2, BALC_Y_N, z1),
                     (BALC_X2, BALC_Y_N, zt), (BALC_X1, BALC_Y_N, zt)],
                    "#7dd3fc", stroke="#0284c7", sw=1.3, layer=l_rail, auto_shade=False, opacity=0.38)
        sc.add_line((BALC_X1, BALC_Y_N, zt), (BALC_X2, BALC_Y_N, zt),
                    stroke="#0f172a", sw=2.6, layer=l_rail, depth_bias=-6.0)
        sc.add_line(((BALC_X1 + BALC_X2) / 2.0, BALC_Y_N, z1), ((BALC_X1 + BALC_X2) / 2.0, BALC_Y_N, zt),
                    stroke="#475569", sw=0.9, layer=l_rail, depth_bias=-4.0)
        # Diskret solrefleks-stripe på glass
        sc.add_poly([(BALC_X1 + 25, BALC_Y_N + 0.5, z1 + 12), (BALC_X1 + 105, BALC_Y_N + 0.5, z1 + 12),
                     (BALC_X1 + 145, BALC_Y_N + 0.5, zt - 10), (BALC_X1 + 65, BALC_Y_N + 0.5, zt - 10)],
                    "#ffffff", stroke="none", sw=0, layer=l_rail, auto_shade=False, opacity=0.22, depth_bias=-5.0)
        if is_nv:
            # Vest-glassfelt (X = -300, Y = 821..980)
            sc.add_poly([(BALC_X1, BALC_Y_S, z1), (BALC_X1, BALC_Y_N, z1),
                         (BALC_X1, BALC_Y_N, zt), (BALC_X1, BALC_Y_S, zt)],
                        "#7dd3fc", stroke="#0284c7", sw=1.3, layer=l_rail, auto_shade=False, opacity=0.36)
            sc.add_line((BALC_X1, BALC_Y_S, zt), (BALC_X1, BALC_Y_N, zt),
                        stroke="#0f172a", sw=2.6, layer=l_rail, depth_bias=-6.0)
            sc.add_line((BALC_X1, BALC_Y_N, z1), (BALC_X1, BALC_Y_N, zt),
                        stroke="#0f172a", sw=1.5, layer=l_rail, depth_bias=-7.0)
    else:
        # HVITT SPILEREKKVERK (100 % identisk m/ Syd-veranda: 102 cm høyde, hvite trespiler c/c 16 cm + hjørnestolpe!)
        h = 102.0
        # Nord-segment (Y = 980, X = -296..0)
        m3.add_picket_segment(sc, (BALC_X1 + 4, BALC_Y_N - 4), (BALC_X2, BALC_Y_N - 4),
                              z_floor=z1, h=h, step=16.0, layer=l_rail)
        if is_nv:
            # Vest-segment (X = -296, Y = 821..976)
            m3.add_picket_segment(sc, (BALC_X1 + 4, BALC_Y_S), (BALC_X1 + 4, BALC_Y_N - 4),
                                  z_floor=z1, h=h, step=16.0, layer=l_rail)
        # Klassisk hvit hjørnestolpe (10×10 cm) på NV-hjørnet av balkongdekket (kun opp til rekkverkshøyde — 0 søyler under!)
        m3.add_column(sc, BALC_X1 + 6, BALC_Y_N - 6, z1, z1 + h + 4, w=10.0, layer=l_rail + 0.05)


def build_3d_with_nv_balcony(view, style="glass", W=1400, H=900):
    """Bygger eksakt 3D-scene fra m3, bytter 2F vestfløy nordvindu med balkongdør + valgt NV-balkong (glass/spiler)!"""
    orig_west = m3.add_west_wing_and_veranda
    orig_kors_n = m3.add_kors_north

    def patched_west(sc, v):
        # Undertrykk det gamle 2F vinduet (-210..-90, Z=410..550) på WY2_3D — vi setter inn balkongdør + balkong!
        def guard_kors_n(s, y_w, x1, x2, z1, z2, *args, **kwargs):
            if abs(y_w - m3.WY2_3D) < 2.0 and z1 > 350.0:
                return
            return orig_kors_n(s, y_w, x1, x2, z1, z2, *args, **kwargs)

        m3.add_kors_north = guard_kors_n
        try:
            orig_west(sc, v)
        finally:
            m3.add_kors_north = orig_kors_n

        if v in ("nv", "n"):
            add_nv_balcony_3d(sc, v, style=style)

    m3.add_west_wing_and_veranda = patched_west
    try:
        els, title = m3.build_view(view, W, H)
    finally:
        m3.add_west_wing_and_veranda = orig_west
    return els, title


def build_3d_comparison():
    W, H = 1400, 900
    nv_glass, _ = build_3d_with_nv_balcony("nv", "glass", W, H)
    nv_spiler, _ = build_3d_with_nv_balcony("nv", "spiler", W, H)
    n_glass, _ = build_3d_with_nv_balcony("n", "glass", W, H)
    n_spiler, _ = build_3d_with_nv_balcony("n", "spiler", W, H)

    CW, CH = 2880, 1980
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="112" fill="#0f172a"/>',
        f'<rect x="0" y="106" width="{CW}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="48" font-size="34" font-weight="800" fill="#ffffff">M6 — SAMMENLIGNING NV-BALKONG (3D): GLASSREKKVERK VS. HVITT SPILEREKKVERK</text>',
        f'<text x="48" y="86" font-size="18" font-weight="500" fill="#cbd5e1">Fritthengende NV-balkong 3,00 × 1,59 m (0 søyler under) • Venstre: Rammeløst glass • Høyre: Klassiske hvite trespiler (lik Syd-veranda)</text>',
    ]

    panels = [
        ("nv_g", nv_glass, "A) GLASSREKKVERK — 3D NORD-VEST (moderne, transparent mot 2F trappevindu)", "#0284c7", 28, 132),
        ("nv_s", nv_spiler, "B) HVITT SPILEREKKVERK — 3D NORD-VEST (klassisk 1947-uttrykk, lik Syd-veranda)", "#059669", 1452, 132),
        ("n_g", n_glass, "A) GLASSREKKVERK — 3D ADKOMST NORD (øyehøyde fra gårdsplass)", "#0284c7", 28, 1056),
        ("n_s", n_spiler, "B) HVITT SPILEREKKVERK — 3D ADKOMST NORD (øyehøyde fra gårdsplass)", "#059669", 1452, 1056),
    ]

    for cid, els, title, col, tx, ty in panels:
        svg.append(f'<defs><clipPath id="c_{cid}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, {ty})">')
        svg.append(f'<g clip-path="url(#c_{cid})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="48" fill="#0f172a" opacity="0.90"/>')
        svg.append(f'<rect x="0" y="44" width="{W}" height="4" fill="{col}"/>')
        svg.append(f'<text x="20" y="31" font-size="19" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append("</g>")
        svg.append(f'<rect width="{W}" height="{H}" fill="none" stroke="{col}" stroke-width="2.5" rx="10"/>')
        svg.append("</g>")

    svg.append("</svg>")
    svg_path = os.path.join(OUT_DIR, "studie_nv_balkong_3d.svg")
    png_path = os.path.join(OUT_DIR, "studie_nv_balkong_3d.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    render_png(svg_path, png_path, 2400)
    print("WROTE:", png_path)


# =============================================================================
# DEL 2: 1:100 FASADE-SAMMENLIGNING (FASADE VEST + FASADE NORD — GLASS VS. SPILER!)
# =============================================================================
def draw_picket_balcony_cantilevered(d, x1, x2, z_floor=320.0, h=102.0):
    """Fritthengende 20 cm hvitt balkongdekke (0 søyler) + klassisk hvitt spilerekkverk (lik Syd-veranda!)."""
    # Hvitt/klassisk 20 cm utkraget balkongdekke (Z = 300..320)
    d.rect(x1, -z_floor, x2 - x1, 20, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d.line(x1 + 2, -(z_floor - 5), x2 - 2, -(z_floor - 5), stroke="#cbd5e1", sw=1.0)
    # Klassisk hvitt spilerekkverk (eksakt samme som Syd-veranda!)
    fk.draw_picket_railing(d, x1, x2, z_floor=z_floor, h=h)
    # Slanke hvite hjørnestolper i rekkverket (0 søyler under dekket!)
    d.rect(x1, -(z_floor + h + 3), 8, h + 3, fill="#ffffff", stroke="#334155", sw=1.2)
    d.rect(x2 - 8, -(z_floor + h + 3), 8, h + 3, fill="#ffffff", stroke="#334155", sw=1.2)


def draw_west_with_style(d, style="glass"):
    orig_glass = fk.draw_glass_balcony_front
    orig_text = d.text
    if style == "spiler":
        fk.draw_glass_balcony_front = draw_picket_balcony_cantilevered

        def swap_text(x, y, txt, *args, **kwargs):
            if "Fritthengende NV glassbalkong" in str(txt):
                txt = "2-etg tett vestfløy (3× 100×140 '+') • Fritthengende NV spilebalkong (1,59 m, 0 søyler — lik Syd-veranda!)"
            elif "NV glassbalkong" in str(txt):
                txt = "NV spilebalkong (0 søyler)"
                kwargs["fill"] = "#059669"
            return orig_text(x, y, txt, *args, **kwargs)

        d.text = swap_text
    try:
        fk.draw_west_konsolidering(d)
    finally:
        fk.draw_glass_balcony_front = orig_glass
        d.text = orig_text


def draw_north_with_style(d, style="glass"):
    orig_glass = fk.draw_glass_balcony_front
    orig_text = d.text
    if style == "spiler":
        fk.draw_glass_balcony_front = draw_picket_balcony_cantilevered

        def swap_text(x, y, txt, *args, **kwargs):
            if "Fritthengende NV glassbalkong" in str(txt):
                txt = "Fritthengende NV spilebalkong (3,00 m • 0 søyler)"
                kwargs["fill"] = "#059669"
            elif "NV GLASSBALKONG" in str(txt):
                txt = "FASADE NORD — NYTT TILTAK (1,5-DØR + NV SPILEBALKONG • 1:100)"
            elif "Utkraget NV glassbalkong" in str(txt):
                txt = "5,95×2,10 m nord-overbygg (møne 5,11 m) • 1,5-ytterdør M14×23 • Utkraget NV spilebalkong (lik Syd-veranda!)"
                kwargs["fill"] = "#059669"
            return orig_text(x, y, txt, *args, **kwargs)

        d.text = swap_text
    try:
        fk.draw_north_konsolidering(d)
    finally:
        fk.draw_glass_balcony_front = orig_glass
        d.text = orig_text


def build_fasader_comparison():
    W, H = 3200, 2180
    s = 0.68

    d_vg = fk.ElevDraw(ox=320, oy=980, scale=s)
    d_vs = fk.ElevDraw(ox=1900, oy=980, scale=s)
    d_ng = fk.ElevDraw(ox=280, oy=1980, scale=s)
    d_ns = fk.ElevDraw(ox=1860, oy=1980, scale=s)

    draw_west_with_style(d_vg, "glass")
    draw_west_with_style(d_vs, "spiler")
    draw_north_with_style(d_ng, "glass")
    draw_north_with_style(d_ns, "spiler")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="110" fill="#0f172a"/>',
        f'<rect x="0" y="104" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="48" font-size="33" font-weight="800" fill="#ffffff">M6 — SAMMENLIGNING NV-BALKONG (1:100 FASADER): GLASS VS. HVITT SPILEREKKVERK</text>',
        f'<text x="48" y="85" font-size="18" font-weight="500" fill="#cbd5e1">Venstre kolonne: A) Rammeløst glassrekkverk • Høyre kolonne: B) Hvitt spilerekkverk (100 % lik Syd-veranda — se helheten på Fasade Vest!)</text>',
        # Kolonne-skillelinje og topp-badges
        f'<line x1="1600" y1="125" x2="1600" y2="{H - 25}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
        f'<rect x="60" y="128" width="1480" height="44" rx="8" fill="#0284c7"/>',
        f'<text x="800" y="157" text-anchor="middle" font-size="21" font-weight="800" fill="#ffffff">A) GLASSREKKVERK (rammeløst glass • mørk slank dekkekant)</text>',
        f'<rect x="1660" y="128" width="1480" height="44" rx="8" fill="#059669"/>',
        f'<text x="2400" y="157" text-anchor="middle" font-size="21" font-weight="800" fill="#ffffff">B) HVITT SPILEREKKVERK (klassiske trespiler • lik Syd-veranda)</text>',
        *d_vg.els,
        *d_vs.els,
        *d_ng.els,
        *d_ns.els,
        "</svg>",
    ]
    svg_path = os.path.join(OUT_DIR, "studie_nv_balkong_fasader.svg")
    png_path = os.path.join(OUT_DIR, "studie_nv_balkong_fasader.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    render_png(svg_path, png_path, 2400)
    print("WROTE:", png_path)


if __name__ == "__main__":
    build_3d_comparison()
    build_fasader_comparison()
