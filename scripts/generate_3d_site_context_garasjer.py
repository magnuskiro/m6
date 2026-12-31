#!/usr/bin/env python3
"""
Exact mathematical 3D site-context views placing BOTH garages (existing G1 + new 6,9 × 9,9 m garage,
4,07 m north of ALT 4) and the old beech tree at their exact real-plot coordinates around
Myrteveien 6 (both Liten 11,66 m and Stor 14,70 m variants!).

Outputs exact 3D structural templates for photorealistic rendering:
  - /tmp/ref_3d_ctx_liten_nv.png, /tmp/ref_3d_ctx_liten_vest.png, /tmp/ref_3d_ctx_liten_no.png, /tmp/ref_3d_ctx_liten_ost.png
  - /tmp/ref_3d_ctx_stor_nv.png, /tmp/ref_3d_ctx_stor_vest.png
  - assets/images/drawings/modell_3d_tun_med_garasjer.png (clean 2×2 site verification sheet)
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D, esc
import generate_3d_konsolidering as g3
import generate_3d_stor_variant as gs

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def add_garages_and_beech(sc: Scene3D, y_shift: float, base_layer: float, view: str):
    """Add exact New 6.9 x 9.9 m Double Garage, existing G1, and old beech tree with clean per-view depth ordering!"""
    # Depth ordering per view:
    # - NV / Vest: camera is West -> G1 (X=-880..-110) is CLOSEST (layer +1.2), Beech (X=-89) is mid (+0.8), New Garage (X=866..1556) is behind (base_layer)
    # - NØ / Øst:  camera is East -> New Garage (X=866..1556) is CLOSEST (base_layer), Beech & G1 are far behind (-8.5)!
    l_new = base_layer
    l_g1 = base_layer + 1.2 if view in ("nv", "vest") else -0.6
    l_beech = base_layer + 0.8 if view in ("nv", "vest") else -0.4

    # 1. NEW 6.9 x 9.9 m DOUBLE GARAGE: X = 866..1556, Y = (1896..2886) + y_shift (EXACT 4,00 m north of 3,30 m ALT 4!)
    gx1, gx2 = 866.0, 1556.0
    gy1, gy2 = 1896.0 + y_shift, 2886.0 + y_shift
    gmx = 0.5 * (gx1 + gx2)
    z0 = 0.0
    z1f = 60.0
    ze = 345.0
    tr = math.tan(math.radians(32.7))
    zr = ze + 345.0 * tr
    ov = 38.0
    zov = ze - ov * tr

    # Only draw visible faces of New Garage to avoid back-face painter overlap
    if view in ("nv", "vest"):
        sc.add_poly([(gx1, gy1, z0), (gx1, gy2, z0), (gx1, gy2, z1f), (gx1, gy1, z1f)], "#64748b", stroke="#334155", sw=1.1, layer=l_new)
        # Only draw south gable & south bod door when camera is south of gy1 (e.g. "vest" view!)
        if view == "vest":
            sc.add_poly([(gx1, gy1, z0), (gx2, gy1, z0), (gx2, gy1, z1f), (gx1, gy1, z1f)], "#64748b", stroke="#334155", sw=1.1, layer=l_new)
            sc.add_poly([(gx1, gy1, z1f), (gx2, gy1, z1f), (gx2, gy1, ze), (gmx, gy1, zr), (gx1, gy1, ze)], "#f8fafc", stroke="#0f172a", sw=1.5, layer=l_new + 0.1)
            dx1, dx2 = gx1 + 48.0, gx1 + 148.0
            sc.add_poly([(dx1 - 5, gy1 - 1.2, z1f), (dx2 + 5, gy1 - 1.2, z1f), (dx2 + 5, gy1 - 1.2, z1f + 215), (dx1 - 5, gy1 - 1.2, z1f + 215)],
                        "#ffffff", stroke="#1e293b", sw=1.3, layer=l_new + 0.25, auto_shade=False)
            sc.add_poly([(dx1, gy1 - 1.6, z1f + 2), (dx2, gy1 - 1.6, z1f + 2), (dx2, gy1 - 1.6, z1f + 210), (dx1, gy1 - 1.6, z1f + 210)],
                        "#f8fafc", stroke="#0f172a", sw=1.4, layer=l_new + 0.27, auto_shade=False)
            sc.add_poly([(dx1 + 14, gy1 - 2.0, z1f + 115), (dx2 - 14, gy1 - 2.0, z1f + 115),
                         (dx2 - 14, gy1 - 2.0, z1f + 196), (dx1 + 14, gy1 - 2.0, z1f + 196)],
                        "#93c5fd", stroke="#1e293b", sw=1.0, layer=l_new + 0.29, auto_shade=False)
            sc.add_line((0.5 * (dx1 + dx2), gy1 - 2.3, z1f + 115), (0.5 * (dx1 + dx2), gy1 - 2.3, z1f + 196), stroke="#ffffff", sw=1.6, layer=l_new + 0.30)
            sc.add_line((dx1 + 14, gy1 - 2.3, z1f + 155), (dx2 - 14, gy1 - 2.3, z1f + 155), stroke="#ffffff", sw=1.6, layer=l_new + 0.30)
            gs.add_kors_south(sc, gy1, gmx - 55, gmx + 55, ze + 35, ze + 145, single=False, layer=l_new + 0.25)
        sc.add_poly([(gx1, gy1, z1f), (gx1, gy2, z1f), (gx1, gy2, ze), (gx1, gy1, ze)], "#ffffff", stroke="#0f172a", sw=1.6, layer=l_new + 0.15)
        # West wall: ONLY 2× 2,75 m SUV garage doors + 1 centered bod window (NO exterior door on west wall!)
        for py1, py2 in [(gy1 + 315, gy1 + 590), (gy1 + 640, gy1 + 915)]:
            sc.add_poly([(gx1 - 1.0, py1, z1f), (gx1 - 1.0, py2, z1f), (gx1 - 1.0, py2, z1f + 240), (gx1 - 1.0, py1, z1f + 240)],
                        "#f1f5f9", stroke="#334155", sw=1.4, layer=l_new + 0.25, auto_shade=False)
            for dz in (60, 120, 180):
                sc.add_line((gx1 - 1.4, py1 + 4, z1f + dz), (gx1 - 1.4, py2 - 4, z1f + dz), stroke="#94a3b8", sw=0.9, layer=l_new + 0.27)
        gs.add_kors_west(sc, gx1, gy1 + 108, gy1 + 208, z1f + 95, z1f + 215, single=False, layer=l_new + 0.25)
        sc.add_poly([(gmx, gy1 - ov, zr), (gmx, gy2 + ov, zr), (gx1 - ov, gy2 + ov, zov), (gx1 - ov, gy1 - ov, zov)],
                    "#1e293b", stroke="#0f172a", sw=1.6, layer=l_new + 0.4)
    else:
        sc.add_poly([(gx2, gy1, -80), (gx2, gy2, -80), (gx2, gy2, z1f), (gx2, gy1, z1f)], "#64748b", stroke="#334155", sw=1.1, layer=l_new)
        sc.add_poly([(gx1, gy2, -20), (gx2, gy2, -140), (gx2, gy2, z1f), (gx1, gy2, z1f)], "#64748b", stroke="#334155", sw=1.1, layer=l_new)
        sc.add_poly([(gx1, gy2, z1f), (gx2, gy2, z1f), (gx2, gy2, ze), (gmx, gy2, zr), (gx1, gy2, ze)], "#f8fafc", stroke="#0f172a", sw=1.5, layer=l_new + 0.1)
        sc.add_poly([(gx2, gy1, z1f), (gx2, gy2, z1f), (gx2, gy2, ze), (gx2, gy1, ze)], "#ffffff", stroke="#0f172a", sw=1.6, layer=l_new + 0.15)
        g3.add_kors_east(sc, gx2, gy1 + 220, gy1 + 340, z1f + 95, z1f + 225, single=False, layer=l_new + 0.25)
        g3.add_kors_east(sc, gx2, gy1 + 620, gy1 + 740, z1f + 95, z1f + 225, single=False, layer=l_new + 0.25)
        sc.add_poly([(1221, gy2 + 1.0, -140), (1521, gy2 + 1.0, -140), (1521, gy2 + 1.0, 55), (1221, gy2 + 1.0, 55)],
                    "#f1f5f9", stroke="#1e293b", sw=1.4, layer=l_new + 0.25, auto_shade=False)
        sc.add_poly([(gmx, gy1 - ov, zr), (gmx, gy2 + ov, zr), (gx2 + ov, gy2 + ov, zov), (gx2 + ov, gy1 - ov, zov)],
                    "#1e293b", stroke="#0f172a", sw=1.6, layer=l_new + 0.4)

    # 2. EXISTING GARAGE G1: NW of house (visible on NV/Vest!)
    if view in ("nv", "vest"):
        g1x1, g1x2 = -880.0, -110.0
        g1y1, g1y2 = 2320.0 + y_shift, 2750.0 + y_shift
        g1my = 0.5 * (g1y1 + g1y2)
        z1_0, z1_e, z1_r = 35.0, 265.0, 395.0
        sc.add_poly([(g1x1, g1y1, 0), (g1x2, g1y1, 0), (g1x2, g1y1, z1_0), (g1x1, g1y1, z1_0)], "#64748b", stroke="#334155", sw=1.1, layer=l_g1)
        sc.add_poly([(g1x1, g1y1, z1_0), (g1x2, g1y1, z1_0), (g1x2, g1y1, z1_e), (g1x1, g1y1, z1_e)], "#f8fafc", stroke="#334155", sw=1.4, layer=l_g1 + 0.05)
        sc.add_poly([(g1x2, g1y1, z1_0), (g1x2, g1y2, z1_0), (g1x2, g1y2, z1_e), (g1x2, g1my, z1_r), (g1x2, g1y1, z1_e)], "#ffffff", stroke="#334155", sw=1.4, layer=l_g1 + 0.05)
        sc.add_poly([(g1x2 + 1.0, g1my - 125, z1_0), (g1x2 + 1.0, g1my + 125, z1_0),
                     (g1x2 + 1.0, g1my + 125, z1_0 + 205), (g1x2 + 1.0, g1my - 125, z1_0 + 205)],
                    "#f1f5f9", stroke="#334155", sw=1.3, layer=l_g1 + 0.1, auto_shade=False)
        sc.add_poly([(g1x1 - 25, g1my, z1_r), (g1x2 + 25, g1my, z1_r), (g1x2 + 25, g1y1 - 25, z1_e - 15), (g1x1 - 25, g1y1 - 25, z1_e - 15)],
                    "#334155", stroke="#0f172a", sw=1.4, layer=l_g1 + 0.2)
        if view == "nv":
            sc.add_poly([(g1x1 - 25, g1my, z1_r), (g1x2 + 25, g1my, z1_r), (g1x2 + 25, g1y2 + 25, z1_e - 15), (g1x1 - 25, g1y2 + 25, z1_e - 15)],
                        "#334155", stroke="#0f172a", sw=1.4, layer=l_g1 + 0.18)

    # 3. OLD BEECH TREE TRUNK (clean trunk marker, no warped flat canopy!)
    bx, by = -89.0, 2186.0 + y_shift
    sc.add_poly([(bx - 36, by - 36, 0), (bx + 36, by - 36, 0), (bx + 28, by - 28, 460), (bx - 28, by - 28, 460)],
                "#78350f", stroke="#451a03", sw=1.2, layer=l_beech, auto_shade=False)
    sc.add_poly([(bx - 36, by - 36, 0), (bx - 36, by + 36, 0), (bx - 28, by + 28, 460), (bx - 28, by - 28, 460)],
                "#92400e", stroke="#451a03", sw=1.2, layer=l_beech, auto_shade=False)


def render_context_view(variant: str, view: str, out_png: str, PW=1400, PH=900):
    is_stor = (variant == "stor")
    y_shift = 304.0 if is_stor else 0.0
    # Cameras carefully placed so BOTH the house AND the new garage (4,07 m north of ALT 4) + beech/G1 frame naturally!
    if view == "nv":
        pos = (-3450.0, 2350.0 + y_shift, 860.0)
        tgt = (360.0, 1250.0 + y_shift * 0.55, 310.0)
        sun = (-0.68, 0.50, 0.53)
        fov = 45.0
    elif view == "vest":
        pos = (-3450.0, 1080.0 + y_shift * 0.5, 420.0)
        tgt = (200.0, 1080.0 + y_shift * 0.5, 360.0)
        sun = (-0.75, 0.35, 0.55)
        fov = 47.0
    elif view == "no":
        pos = (3950.0, 2650.0 + y_shift, 860.0)
        tgt = (620.0, 1120.0 + y_shift * 0.5, 300.0)
        sun = (0.72, 0.46, 0.52)
        fov = 46.0
    elif view == "ost":
        pos = (4250.0, 1120.0 + y_shift * 0.5, 420.0)
        tgt = (650.0, 1120.0 + y_shift * 0.5, 360.0)
        sun = (0.75, 0.35, 0.55)
        fov = 48.0
    elif view == "nord":
        # Direct eye-level North (N) view showing exact 6,00 × 3,30 m utv. (~3,00 m innv.) ALT 4 depth + 1,50 m glass-bislag!
        pos = (280.0, 3250.0 + y_shift, 220.0)
        tgt = (320.0, 1166.0 + y_shift, 330.0)
        sun = (0.35, 0.72, 0.58)
        fov = 44.0
    elif view == "innkjoring":
        # Driveway entrance from Myrteveien looking straight south past G1 + beech + new 6,9×9,9 garage to ALT 4 6×3 m!
        pos = (260.0, 3850.0 + y_shift, 220.0)
        tgt = (340.0, 1400.0 + y_shift, 310.0)
        sun = (0.35, 0.72, 0.58)
        fov = 54.0
    elif view == "trollheggveien":
        # Exact Kartverket DTM1 eye-level (+3,99 m over house terrain) standing on Trollheggveien West looking ESE across lawn, beech, G1, new garage & ALT 4!
        pos = (-2650.0, 1650.0 + y_shift, 399.0)
        tgt = (320.0, 1380.0 + y_shift, 310.0)
        sun = (-0.65, 0.48, 0.58)
        fov = 52.0

    cam = Camera3D(pos=pos, target=tgt, fov_deg=fov, cx=PW / 2.0, cy=PH * 0.54, width=PW)
    sc = Scene3D(cam)
    sc.sun = sun

    # Lawn & gravel courtyard
    sc.add_poly([(-2000, -1200, 0), (2600, -1200, 0), (2600, 3600 + y_shift, 0), (-2000, 3600 + y_shift, 0)],
                "#bbf7d0", stroke="none", sw=0, layer=-2.0, auto_shade=False)
    sc.add_poly([(-450, 1476 + y_shift, 2), (1050, 1476 + y_shift, 2), (1050, 3350 + y_shift, 2), (-450, 3350 + y_shift, 2)],
                "#e7e5e4", stroke="none", sw=0, layer=-1.5, auto_shade=False)

    # Layer ordering: in NV/Vest, garages are BEHIND/LEFT of house -> layer 0.5; in NØ/Øst/Innkjoring, garages are closer -> layer 9.0!
    if view != "nord":
        g_layer = 9.0 if view in ("no", "ost", "innkjoring") else 0.5
        add_garages_and_beech(sc, y_shift, base_layer=g_layer, view="nv" if view in ("nv", "vest", "innkjoring", "trollheggveien") else view)

    # Draw Main House (Stor or Liten) into sc!
    if is_stor:
        v_house = "nv" if view in ("nv", "vest", "trollheggveien") else "no"
        gs.add_stor_house(sc, v_house)
        # Also show 0-post South Veranda peeking cleanly from Vest view!
        if view in ("nv", "vest", "trollheggveien"):
            sc.add_poly([(238, -304, 300), (628, -304, 300), (628, -304, 320), (238, -304, 320)], "#ffffff", stroke="#1e293b", sw=1.3, layer=1.8)
            sc.add_poly([(238, 0, 300), (238, -304, 300), (238, -304, 320), (238, 0, 320)], "#ffffff", stroke="#1e293b", sw=1.3, layer=1.8)
            sc.add_poly([(244, -298, 22), (244, -284, 22), (244, -284, 300), (244, -298, 300)], "#ffffff", stroke="#1e293b", sw=1.3, layer=1.85)
            g3.add_picket_segment(sc, (242, 0), (242, -300), z_floor=320, h=102, step=16.0, layer=1.9)
    else:
        v_house = "n" if view in ("nord", "innkjoring") else ("nv" if view in ("nv", "vest", "trollheggveien") else "no")
        g3.add_main_house_shell(sc, v_house)
        g3.add_main_roof(sc, v_house)
        g3.add_west_wing_and_veranda(sc, v_house)
        g3.add_chimney(sc, v_house, layer=7.2 if v_house == "nv" else 1.5)
        if view in ("nv", "vest", "trollheggveien"):
            sc.add_poly([(238, -304, 300), (628, -304, 300), (628, -304, 320), (238, -304, 320)], "#ffffff", stroke="#1e293b", sw=1.3, layer=1.8)
            sc.add_poly([(238, 0, 300), (238, -304, 300), (238, -304, 320), (238, 0, 320)], "#ffffff", stroke="#1e293b", sw=1.3, layer=1.8)
            sc.add_poly([(244, -298, 22), (244, -284, 22), (244, -284, 300), (244, -298, 300)], "#ffffff", stroke="#1e293b", sw=1.3, layer=1.85)
            g3.add_picket_segment(sc, (242, 0), (242, -300), z_floor=320, h=102, step=16.0, layer=1.9)

    els = sc.render()
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" width="{PW}" height="{PH}" style="font-family: sans-serif;">',
        f'<rect width="{PW}" height="{PH}" fill="#e0f2fe"/>',
        *els,
        "</svg>",
    ]
    tmp_svg = out_png.replace(".png", ".svg")
    with open(tmp_svg, "w") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", tmp_svg, "--export-type=png", f"--export-filename={out_png}", f"--export-width={PW}"], check=True)
    print("Wrote:", out_png)


def main():
    render_context_view("liten", "nv", "/tmp/ref_3d_ctx_liten_nv.png")
    render_context_view("liten", "vest", "/tmp/ref_3d_ctx_liten_vest.png")
    render_context_view("liten", "no", "/tmp/ref_3d_ctx_liten_no.png")
    render_context_view("liten", "ost", "/tmp/ref_3d_ctx_liten_ost.png")
    render_context_view("liten", "nord", "/tmp/ref_3d_nord_alt4_6x3.png")
    render_context_view("liten", "innkjoring", "/tmp/ref_3d_innkjoring_alt4_6x3.png")
    render_context_view("stor", "nv", "/tmp/ref_3d_ctx_stor_nv.png")
    render_context_view("stor", "vest", "/tmp/ref_3d_ctx_stor_vest.png")
    render_context_view("liten", "trollheggveien", "/tmp/ref_3d_ctx_trollheggveien.png")

    # Assemble clean 2×2 site verification sheet showing garages (bod door on SOUTH gable!) + beech + Liten/Stor!
    from PIL import Image, ImageDraw, ImageFont
    try:
        f_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        f_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
        f_lbl = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
    except Exception:
        f_title = f_sub = f_lbl = ImageFont.load_default()
    panels = [
        ("/tmp/ref_3d_ctx_liten_nv.png", "LITEN (11,66 m) NV — Eksist. G1 + Bøk + Ny garasje (boddør MOT SØR!)"),
        ("/tmp/ref_3d_ctx_stor_nv.png", "STOR (14,70 m) NV — Møne 8,38 m (-50 cm) • Uflyttet pipe • Garasjedør MOT SØR!"),
        ("/tmp/ref_3d_ctx_liten_vest.png", "LITEN (11,66 m) VEST — 2× SUV-porter vest + boddør på sørgavl"),
        ("/tmp/ref_3d_ctx_stor_vest.png", "STOR (14,70 m) VEST — 4,30|6,10|4,30 m • Møne 8,38 m • Uflyttet pipe"),
    ]
    pw, ph = 1160, 746
    sheet = Image.new("RGB", (2400, 1700), (15, 23, 42))
    draw = ImageDraw.Draw(sheet)
    for idx, (path, label) in enumerate(panels):
        r, c = divmod(idx, 2)
        im = Image.open(path).convert("RGB").resize((pw, ph), Image.LANCZOS)
        x0 = 28 + c * (pw + 24)
        y0 = 122 + r * (ph + 52)
        sheet.paste(im, (x0, y0))
        draw.rectangle([x0, y0 - 36, x0 + pw, y0], fill=(30, 41, 59))
        draw.text((x0 + 14, y0 - 29), label, fill=(255, 255, 255), font=f_lbl)
    draw.text((30, 22), "3D TOMT & TUN — EKSIST. G1 + BØK + NY 6,9×9,9 GARASJE (BODDØR MOT SØR) • LITEN VS. STOR", fill=(255, 255, 255), font=f_title)
    draw.text((30, 62), "Garasjedør flyttet til SØRGAVL (vestkant) • Stor variant: tverrfløy-møne 8,38 m (-50 cm) + uflyttet 1947-pipe", fill=(148, 163, 184), font=f_sub)
    out_sheet = os.path.join(OUT_DIR, "modell_3d_tun_med_garasjer.png")
    sheet.save(out_sheet)
    print("Wrote verification sheet:", out_sheet)


if __name__ == "__main__":
    main()
