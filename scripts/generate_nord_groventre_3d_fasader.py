#!/usr/bin/env python3
"""
Genererer direkte sammenligningsstudier av FASADER (1:100) og 3D-PERSPEKTIVER (Før 2,10 m vs. Ny 3,10 m Rev 3)
for utvidet nord-tilbygg (5,95 x 3,10 m) med flatt biinngang øst (Z=0,00 m), varm Barne-Groventré og utvidet vindfang.

Rører IKKE eksisterende låste byggesakstegninger!
Utdata:
  - assets/images/drawings/studie_nord_groventre_fasader.{svg,png}
  - assets/images/drawings/studie_nord_groventre_3d.{svg,png}
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_fasader_konsolidering as fk
import generate_3d_konsolidering as m3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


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
# DEL 1: FASADER 1:100 (ØST, VEST, NORD) MED 5,95 x 3,10 m REV 3
# =============================================================================
def draw_west_rev3(d):
    """FASADE VEST — identisk hovedhus, men med 3,10 m nord-tilbygg (1,30 m vindfang + 1,80 m åpen portal)!"""
    OLD_D = 210.0
    NEW_D = 310.0
    VIND_D = 130.0
    fk.draw_west_konsolidering(d)
    # Overpaint north extension area on left (x = -360..0) cleanly
    d.rect(-370, -560, 370, 560, fill="#f0f9ff", opacity=1.0)
    d.rect(-370, -560, 370, 560, fill="#ffffff", opacity=0.60)
    fk.draw_terrain_lines(d, -370, 0)

    # 1) Enclosed extended Vindfang wall closest to main house (x = -130..0, Z = 0..320)
    d.rect(-VIND_D, -fk.Z_NORTH_EAVES, VIND_D, fk.Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.2)
    d.siding(-VIND_D, -fk.Z_NORTH_EAVES, VIND_D, fk.Z_NORTH_EAVES - 40)
    d.rect(-VIND_D, -40, VIND_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.text(-VIND_D / 2, -165, "Vindfang", size=8.6, weight="800", fill="#c2410c")
    d.text(-VIND_D / 2, -152, "(1,30 m)", size=8.0, weight="700", fill="#9a3412")

    # 2) Open covered portal in front (x = -310..-130 = 1,80 m deep, column at NV corner!)
    d.rect(-NEW_D, -fk.Z_NORTH_EAVES, 16, fk.Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d.rect(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D - VIND_D, 14, fill="#ffffff", stroke="#1e293b", sw=1.5)
    d.rect(-NEW_D, -22, NEW_D - VIND_D, 22, fill="#94a3b8", stroke="#334155", sw=1.4)
    d.text(-(NEW_D + VIND_D) / 2, -155, "Portal 1,80 m", size=8.4, weight="800", fill="#0369a1")

    # 3) Unified 32,7° parallel roof over full 3,10 m (+30 cm north overhang -> x = -340..0)
    d.poly([(-NEW_D - 30, -fk.Z_NORTH_EAVES), (0, -fk.Z_NORTH_EAVES), (0, -fk.Z_NORTH_RIDGE), (-NEW_D - 30, -fk.Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.1)
    for ry in range(int(-fk.Z_NORTH_RIDGE) + 22, int(-fk.Z_NORTH_EAVES), 26):
        d.line(-NEW_D - 26, ry, -2, ry, stroke="#334155", sw=0.9)
    d.text(-NEW_D / 2 - 10, -fk.Z_NORTH_RIDGE - 18, "NYTT 3,10 m nord-tilbygg (møne 5,11 m)", size=9.6, weight="800", fill="#dc2626")

    # Cleanly wipe old 2,10 m dimension under west facade before drawing 3,10 m!
    d.rect(-260, 48, 262, 44, fill="#faf9f6", stroke="none")
    d.line(-OLD_D, -fk.Z_NORTH_RIDGE - 8, -OLD_D, 45, stroke="#dc2626", sw=1.8, dash="6,4")
    d.text(-OLD_D, 55, "Gl. 2,10 m", size=8.0, weight="800", fill="#dc2626")
    d.dim_h(-NEW_D, 0, 82, "3,10 m (+1,00 m)", color="#dc2626", bold=True)


def draw_east_rev3(d):
    """FASADE ØST — 3,10 m nord-tilbygg med FLATT bakkenivå Z=0,00 (0 betonggrop!), biinngangsdør + baldakin + groventré-vindu!"""
    OLD_D = 210.0
    NEW_D = 310.0
    fk.draw_east_konsolidering(d)
    # Overpaint old 2,10 m north extension + old sunken pit cleanly on right (x = TOTAL_L..TOTAL_L+380)
    x0 = fk.TOTAL_L
    d.rect(x0 + 2, -560, 410, 680, fill="#f0f9ff", opacity=1.0)
    d.rect(x0 + 2, -560, 410, 680, fill="#ffffff", opacity=0.60)
    fk.draw_terrain_lines(d, x0, x0 + 410)

    # 1) Full 3,10 m enclosed east wall (Z=0..320)
    d.rect(x0, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.5)
    d.siding(x0, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES - 40)
    d.rect(x0, -40, NEW_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # 2) NEW Groventré east window (80 x 140 cm, 1:2 single mullion, 230 cm overkant -> Z=130..270 = 100 % aligned w/ east facade!)
    fk.draw_kors_win_12(d, x0 + 22, -270, 80, 140, single=True)
    d.text(x0 + 62, -98, "Groventré", size=8.4, weight="800", fill="#047857")
    d.text(x0 + 62, -85, "(80×140)", size=7.8, weight="700", fill="#047857")

    # 3) FLAT Biinngang Øst door (100 x 210 cm at Z=4..214 -> ZERO pit, ZERO steps down!) + classic small pitched canopy!
    dx = x0 + 195
    d.rect(dx, -218, 100, 214, fill="#f8fafc", stroke="#1e293b", sw=1.8)
    d.rect(dx + 14, -204, 72, 86, fill="#dbeafe", stroke="#475569", sw=1.0)
    d.line(dx + 14, -174, dx + 86, -174, stroke="#ffffff", sw=2.4)
    d.line(dx + 50, -204, dx + 50, -118, stroke="#ffffff", sw=2.4)
    d.rect(dx + 14, -106, 72, 86, fill="none", stroke="#94a3b8", sw=1.1)
    # Crisp dark canopy hood over flat east door
    d.poly([(dx - 16, -234), (dx + 116, -234), (dx + 116, -244), (dx - 16, -244)], fill="#1e293b", stroke="#0f172a", sw=1.4)
    d.text(dx + 50, -254, "Biinngang Øst (Z=0,00!)", size=8.6, weight="800", fill="#15803d")
    d.text(dx + 50, 22, "0 grop / 0 trinn!", size=8.4, weight="800", fill="#15803d")

    # 4) Unified 32,7° parallel roof over full 3,10 m (+30 cm north overhang -> x = x0..x0+340)
    d.poly([(x0, -fk.Z_NORTH_EAVES), (x0 + NEW_D + 30, -fk.Z_NORTH_EAVES),
            (x0 + NEW_D + 30, -fk.Z_NORTH_RIDGE), (x0, -fk.Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.1)
    for ry in range(int(-fk.Z_NORTH_RIDGE) + 22, int(-fk.Z_NORTH_EAVES), 26):
        d.line(x0 + 2, ry, x0 + NEW_D + 26, ry, stroke="#334155", sw=0.9)
    d.text(x0 + NEW_D / 2 + 12, -fk.Z_NORTH_RIDGE - 18, "NYTT 3,10 m nord-tilbygg (32,7°)", size=9.6, weight="800", fill="#dc2626")

    # Old 2,10 m dashed red reference line!
    d.line(x0 + OLD_D, -fk.Z_NORTH_RIDGE - 8, x0 + OLD_D, 45, stroke="#dc2626", sw=1.8, dash="6,4")
    d.text(x0 + OLD_D, 56, "Gl. 2,10 m", size=8.4, weight="800", fill="#dc2626")
    # Clean bottom dimension overwrite (exact background match #faf9f6!)
    d.rect(x0 - 2, 122, 380, 42, fill="#faf9f6", stroke="none")
    d.dim_h(x0, x0 + NEW_D, 142, "3,10 m nord (+1,00 m)", color="#dc2626", bold=True)


def draw_north_rev3(d):
    """FASADE NORD — identiske klassiske proporsjoner, men UTEN senket betonggrop & rekkverk til venstre (helt flatt)!"""
    fk.draw_north_konsolidering(d)
    # Remove the old sunken pit & dark railing on left (x = -140..0) -> flat ground + small canopy profile!
    d.rect(-140, -135, 139, 195, fill="#f0f9ff", opacity=1.0)
    d.rect(-140, -135, 139, 195, fill="#ffffff", opacity=0.60)
    fk.draw_terrain_lines(d, -140, 0)
    # Small canopy profile projecting 55 cm east over the flat east biinngang door!
    d.poly([(0, -252), (-58, -234), (-58, -242), (0, -260)], fill="#1e293b", stroke="#0f172a", sw=1.3)
    d.line(0, -220, -48, -238, stroke="#334155", sw=1.6)
    d.text(-70, -268, "Baldakin øst", size=8.0, weight="800", fill="#15803d")
    d.text(-70, 22, "Flatt Z=0,00!", size=8.2, weight="800", fill="#15803d")
    # Update subtitle label on north facade (wide clean wipe!)
    d.rect(40, -1042, 1120, 26, fill="#faf9f6", stroke="none")
    d.text(583, -1024, "5,95×3,10 m nord-tilbygg (uendret 5,11 m møne!) • 0 betonggrop øst • Ren 1,5-portal vest", size=11.5, weight="700", fill="#15803d")


def build_fasader_studie():
    W, H = 3160, 2140
    s = 0.70
    d_ost = fk.ElevDraw(ox=280, oy=960, scale=s)
    d_vest = fk.ElevDraw(ox=1880, oy=960, scale=s)
    d_nord = fk.ElevDraw(ox=920, oy=1940, scale=s)

    draw_east_rev3(d_ost)
    draw_west_rev3(d_vest)
    draw_north_rev3(d_nord)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="108" fill="#0f172a"/>',
        f'<rect x="0" y="102" width="{W}" height="6" fill="#059669"/>',
        f'<text x="48" y="48" font-size="33" font-weight="800" fill="#ffffff">M6 — FASADESTUDIE (1:100): UTVIDET 5,95 × 3,10 m NORD-TILBYGG (REV 3)</text>',
        f'<text x="48" y="84" font-size="18" font-weight="500" fill="#cbd5e1">Rød stiplet linje viser gammel 2,10 m • Uendret 32,7° mønehøyde (5,11 m) • Flatt øst-biinngang (0 grop!) + 80×140 groventré-vindu + 1,30 m vindfang vest</text>',
        *d_ost.els,
        *d_vest.els,
        *d_nord.els,
        "</svg>",
    ]
    svg_path = os.path.join(OUT_DIR, "studie_nord_groventre_fasader.svg")
    png_path = os.path.join(OUT_DIR, "studie_nord_groventre_fasader.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    render_png(svg_path, png_path, 2400)
    print("WROTE:", png_path)


# =============================================================================
# DEL 2: 3D-PERSPEKTIVER — DIREKTE FØR (2,10 m) VS. NY (3,10 m REV 3) FOR NV & NØ!
# =============================================================================
def build_3d_view_rev3(view, W=1400, H=900):
    """Exact copy of m3.build_view(view) with north extension depth = 310 cm, Vindfang wall Y=+130, flat east entry + groventré window!"""
    orig_pyn = m3.PY_N
    m3.PY_N = m3.L_MAIN + 310.0

    # Temporarily intercept old sunken pit + old east door + old portal door in m3!
    orig_add_east_door = m3.add_east_door
    orig_add_entry_door = m3.add_entry_door_north

    def rev3_east_door(sc, x_wall, y1, y2, z1, z2, layer=5):
        # Replace old sunken door (L_MAIN+50..160) with NEW flat biinngang door (L_MAIN+195..295, Z=4..214) + Groventré window (L_MAIN+22..102, Z=130..270) + canopy!
        orig_add_east_door(sc, x_wall, m3.L_MAIN + 195.0, m3.L_MAIN + 295.0, 4.0, 214.0, layer=layer)
        # Canopy hood over flat east biinngang door (projecting 58 cm east!)
        y_c1, y_c2 = m3.L_MAIN + 178.0, m3.L_MAIN + 310.0
        sc.add_poly([(x_wall, y_c1, 256), (x_wall, y_c2, 256), (x_wall + 58, y_c2, 236), (x_wall + 58, y_c1, 236)],
                    "#1e293b", stroke="#0f172a", sw=1.5, layer=layer + 0.4)
        sc.add_line((x_wall, y_c1 + 6, 218), (x_wall + 48, y_c1 + 6, 238), stroke="#334155", sw=1.8, layer=layer + 0.3)
        sc.add_line((x_wall, y_c2 - 6, 218), (x_wall + 48, y_c2 - 6, 238), stroke="#334155", sw=1.8, layer=layer + 0.3)
        # New 80x140 single-mullion window for Varm Barne-Groventré on east wall (Y = L_MAIN+22..102, Z=130..270)!
        xo = x_wall + 1.5
        wy1, wy2, wz1, wz2 = m3.L_MAIN + 22.0, m3.L_MAIN + 102.0, 130.0, 270.0
        sc.add_poly([(xo, wy1 - 6, wz1 - 6), (xo, wy2 + 6, wz1 - 6), (xo, wy2 + 6, wz2 + 6), (xo, wy1 - 6, wz2 + 6)],
                    "#ffffff", stroke="#334155", sw=1.1, layer=layer)
        sc.add_poly([(xo + 0.5, wy1, wz1), (xo + 0.5, wy2, wz1), (xo + 0.5, wy2, wz2), (xo + 0.5, wy1, wz2)],
                    "#bae6fd", stroke="#1e293b", sw=1.2, layer=layer, depth_bias=-3.0)
        # Single 1:2 horizontal mullion
        sc.add_line((xo + 1.0, wy1, wz1 + 93), (xo + 1.0, wy2, wz1 + 93), stroke="#ffffff", sw=2.6, layer=layer, depth_bias=-5.0)

    def rev3_entry_door(sc, y_wall, x1, xm, x2, z1, z2, layer=3):
        # Move the 1,5-ytterdør forward +130 cm to the new Vindfang front wall (Y = L_MAIN + 130) + draw Vindfang west & front walls!
        # CRITICAL 3D OCCLUSION: In "no" view, Vindfang sits BEHIND the east extension's north wall (layer=4) -> use layer=3.1..3.5!
        # In "nv" view, Vindfang is IN FRONT of main north gable (layer=2) and visible inside portal -> layer=3.1..3.5 works for BOTH nv and no!
        yv = m3.L_MAIN + 130.0
        # Vindfang west wall (X=PX1=271, Y=L_MAIN..L_MAIN+130)
        if view in ("nv", "n"):
            sc.add_poly([(m3.PX1, m3.L_MAIN, 0), (m3.PX1, yv, 0), (m3.PX1, yv, 40), (m3.PX1, m3.L_MAIN, 40)],
                        "#64748b", stroke="#334155", sw=1.2, layer=3.4)
            sc.add_poly([(m3.PX1, m3.L_MAIN, 40), (m3.PX1, yv, 40), (m3.PX1, yv, m3.NZ_EAVES), (m3.PX1, m3.L_MAIN, m3.NZ_EAVES)],
                        "#ffffff", stroke="#1e293b", sw=1.7, layer=3.4)
            sc.add_siding_west(m3.PX1, m3.L_MAIN, yv, 40, m3.NZ_EAVES, step=28, layer=3.4)
        # Vindfang north front wall (Y=yv, X=PX1..PX2)
        sc.add_poly([(m3.PX1, yv, 0), (m3.PX2, yv, 0), (m3.PX2, yv, 40), (m3.PX1, yv, 40)],
                    "#64748b", stroke="#334155", sw=1.2, layer=3.5)
        sc.add_poly([(m3.PX1, yv, 40), (m3.PX2, yv, 40), (m3.PX2, yv, m3.NZ_EAVES), (m3.PX1, yv, m3.NZ_EAVES)],
                    "#f8fafc", stroke="#1e293b", sw=1.7, layer=3.5)
        for sz in range(68, int(m3.NZ_EAVES) - 6, 28):
            sc.add_line((m3.PX1, yv + 0.5, sz), (m3.PX2, yv + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=3.5, depth_bias=-2.0, opacity=0.65)
        # 1,5-ytterdør moved forward onto Y=yv (X=362..404..500 -> leaves room for 110x60 guest closet on west wall!)
        orig_add_entry_door(sc, yv, 362.0, 404.0, 500.0, 42.0, 268.0, layer=3.7)

    # Also filter out the old sunken concrete pit & railing in view=="no" (layers 4.4, 4.6, 4.7, 5.2)!
    orig_add_poly = m3.Scene3D.add_poly
    orig_add_line = m3.Scene3D.add_line

    def filt_poly(self, *args, **kwargs):
        if view == "no" and kwargs.get("layer") in (4.4, 4.6):
            return
        return orig_add_poly(self, *args, **kwargs)

    def filt_line(self, *args, **kwargs):
        if view == "no" and kwargs.get("layer") in (4.7, 5.2):
            return
        return orig_add_line(self, *args, **kwargs)

    m3.add_east_door = rev3_east_door
    m3.add_entry_door_north = rev3_entry_door
    m3.Scene3D.add_poly = filt_poly
    m3.Scene3D.add_line = filt_line
    try:
        els, title = m3.build_view(view, W, H)
    finally:
        m3.PY_N = orig_pyn
        m3.add_east_door = orig_add_east_door
        m3.add_entry_door_north = orig_add_entry_door
        m3.Scene3D.add_poly = orig_add_poly
        m3.Scene3D.add_line = orig_add_line
    return els, title


def build_3d_studie():
    W, H = 1400, 900
    # Render FØR (2,10 m) and NY (3,10 m Rev 3) for BOTH Nord-Vest (nv) and Nord-Øst (no)!
    nv_old, _ = m3.build_view("nv", W, H)
    no_old, _ = m3.build_view("no", W, H)
    nv_new, _ = build_3d_view_rev3("nv", W, H)
    no_new, _ = build_3d_view_rev3("no", W, H)

    CW, CH = 2880, 1980
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="110" fill="#0f172a"/>',
        f'<rect x="0" y="104" width="{CW}" height="6" fill="#059669"/>',
        f'<text x="48" y="48" font-size="34" font-weight="800" fill="#ffffff">M6 — 3D-SAMMENLIGNING: FØR (2,10 m) VS. NYTT 3,10 m NORD-TILBYGG (REV 3)</text>',
        f'<text x="48" y="86" font-size="18" font-weight="500" fill="#cbd5e1">Venstre: Låst 2,10 m (m/ senket betonggrop øst)  •  Høyre: Nytt 3,10 m Rev 3 (1,30 m vindfang vest + flatt øst-biinngang m/ baldakin + 80×140 groventré-vindu!)</text>',
    ]

    panels = [
        ("nv_old", nv_old, "FØR — NORD-VEST (2,10 m nord-tilbygg)", "#475569", 28, 130),
        ("nv_new", nv_new, "NY (REV 3) — NORD-VEST (3,10 m: 1,30 m vindfang + 1,80 m portal)", "#059669", 1452, 130),
        ("no_old", no_old, "FØR — NORD-ØST (2,10 m m/ senket betonggrop -0,54 m)", "#475569", 28, 1054),
        ("no_new", no_new, "NY (REV 3) — NORD-ØST (3,10 m • Flatt biinngang Z=0,00 + baldakin + groventré-vindu!)", "#059669", 1452, 1054),
    ]
    for cid, els, title, bar_col, tx, ty in panels:
        svg.append(f'<defs><clipPath id="c_{cid}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, {ty})">')
        svg.append(f'<g clip-path="url(#c_{cid})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="48" fill="#0f172a" opacity="0.90"/>')
        svg.append(f'<rect x="0" y="44" width="{W}" height="4" fill="{bar_col}"/>')
        svg.append(f'<text x="20" y="31" font-size="18.5" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append("</g>")
        svg.append(f'<rect width="{W}" height="{H}" fill="none" stroke="{bar_col}" stroke-width="2.5" rx="10"/>')
        svg.append("</g>")

    svg.append("</svg>")
    svg_path = os.path.join(OUT_DIR, "studie_nord_groventre_3d.svg")
    png_path = os.path.join(OUT_DIR, "studie_nord_groventre_3d.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    render_png(svg_path, png_path, 2400)
    print("WROTE:", png_path)


if __name__ == "__main__":
    build_fasader_studie()
    build_3d_studie()
