#!/usr/bin/env python3
"""Option study: INNGLASSET BALKONG / HAGESTUE I 2. ETG MOT VEST (14,3 m², 4,77 × 3,00 m)
Based 100 % on latest locked Konsolidering geometry:
  - +70 cm north west wing (Y = 345..822 -> 4,77 × 3,00 m, 3,45 | 4,77 | 3,44 m, 100 % symmetric West facade)
  - 32,7° parallel north overbygg (5,95 × 2,10 m, ridge 5,11 m) + 80×80 gable window + Kott/Loft Nord (10,5 m²)
  - Unheated glazed 2F veranda (slanke hvite profiler + fullhøyde skyveglass/foldeglass m/ diskret 1,0 m sikkerhetsglass-linje)
  - Keeps insulated M16×23 (160 cm) double veranda door between 2F Spisestue & glazed veranda (kaldsone / vinterhage!)

Does NOT modify any locked Konsolidering master drawings.

Outputs:
  - assets/images/drawings/alt_innglasset_2etg_plan.{svg,png}
  - assets/images/drawings/alt_innglasset_fasade_vest.{svg,png}
  - assets/images/drawings/alt_innglasset_3d_nv_sv.{svg,png}
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
import generate_konsolidering as gk
import generate_fasader_konsolidering as gf
import generate_3d_konsolidering as g3
from generate_fasader_alle4 import ElevDraw
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


# =============================================================================
# 1. PLANTEGNING 2. ETG (med innglasset Vest-veranda / Hagestue 14,3 m²)
# =============================================================================
def build_plan_2etg():
    W, H = 1920, 2320
    pb = PlanBuilder(ox=530, oy=555)
    gk.draw_konsolidering_floor2(pb)

    wy1, wy2, wd = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D  # 345, 822, 300
    # Overlay crisp glazed enclosure on West Veranda (skyveglass / foldeglass langs vest, nord og sør!)
    pb.rect(-wd, wy1, wd, wy2 - wy1, fill="#e0f2fe", stroke="#0284c7", sw=3.2, opacity=0.32)
    # Double-line glazing frame along west (-wd), north (wy1), and south (wy2) edges
    pb.rect(-wd - 3, wy1 - 3, 12, wy2 - wy1 + 6, fill="#e0f2fe", stroke="#0369a1", sw=1.8)
    pb.rect(-wd - 3, wy1 - 3, wd + 6, 12, fill="#e0f2fe", stroke="#0369a1", sw=1.8)
    pb.rect(-wd - 3, wy2 - 9, wd + 6, 12, fill="#e0f2fe", stroke="#0369a1", sw=1.8)
    # Sliding glass tracks (cyan centerlines + panel mullions: 4 panels west, 3 panels north/south)
    pb.line(-wd + 3, wy1 + 6, -wd + 3, wy2 - 6, stroke="#0284c7", sw=2.6)
    pb.line(-wd + 6, wy1 + 3, -6, wy1 + 3, stroke="#0284c7", sw=2.6)
    pb.line(-wd + 6, wy2 - 3, -6, wy2 - 3, stroke="#0284c7", sw=2.6)
    # Sliding arrows on west glass wall
    wmid = (wy1 + wy2) / 2.0
    pb.text(-wd - 18, wmid, "4-felts skyveglass (100 % åpningsbart)", size=9.2, weight="800", fill="#0369a1", rotate=-90)
    pb.text(-wd / 2, wy1 - 14, "Skyveglass nord (3 felt)", size=8.8, weight="800", fill="#0369a1")
    pb.text(-wd / 2, wy2 + 20, "Skyveglass sør (3 felt)", size=8.8, weight="800", fill="#0369a1")

    # Crisp badge inside glazed veranda
    pb.rect(-wd + 26, wmid - 46, wd - 52, 86, fill="#ffffff", stroke="#0284c7", sw=2.0, rx=8, opacity=0.94)
    pb.text(-wd / 2, wmid - 20, "INNGLASSET VERANDA", size=13.5, weight="800", fill="#0369a1")
    pb.text(-wd / 2, wmid - 1, "Hagestue • 14,3 m² (4,77 × 3,00 m)", size=11.0, weight="700", fill="#0f172a")
    pb.text(-wd / 2, wmid + 16, "(uoppvarmet kaldsone • 160 cm isolert dør inne)", size=8.6, weight="700", fill="#047857")
    pb.text(-wd / 2, wmid + 31, "Skyveglass V + N + S • lunt vår/høst/kveld!", size=8.4, weight="600", fill="#475569")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="136" fill="#0f172a"/>',
        f'<rect x="0" y="130" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — INNGLASSET VEST-VERANDA (2. ETASJE • 14,3 m²)")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#bae6fd">{esc("Basert på siste låste plan (+70 cm N, Kott/Loft Nord 10,5 m², 32,7° nord-tak) • Fullhøyde skyveglass i 2. etg vest (kaldsone/hagestue)")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="23" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — Innglasset 14,3 m² Vest-veranda (skyveglass V+N+S) • Beholder isolert 160 cm verandadør mot Spisestue</text>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 116}" width="{W - 116}" height="86" fill="#ffffff" stroke="#bae6fd" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 80}" font-size="15.5" font-weight="800" fill="#0369a1">{esc("• Innglasset uoppvarmet hagestue (14,3 m²): 4-felts skyveglass vest + 3-felts nord/sør • Åpnes helt om sommeren, forlenger sesongen april–oktober!")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Beholder isolert M16×23 verandadør i klimaskallet (X=0) -> null TEK17 energikrav på hagestua, samme 32,7° tverrgavl & +33 cm pipeklaring!")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_2etg_plan.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


# =============================================================================
# 2. FASADE VEST + SØR (med innglasset 2. etg Vest-veranda!)
# =============================================================================
def draw_glazed_band_elev(d: ElevDraw, x1, x2, z_bot=320.0, z_top=594.0, n_panes=4):
    """Draw sleek white-framed full-height sliding glass enclosure with 1,02 m safety rail transom on elevation."""
    w = x2 - x1
    h = z_top - z_bot
    # Translucent sky-blue glass fill
    d.rect(x1, -z_top, w, h, fill="#bae6fd", opacity=0.45, stroke="#0f172a", sw=2.0)
    # Subtle glass sheen upper diagonal tint
    d.rect(x1 + 4, -z_top + 4, w - 8, h * 0.45, fill="#e0f2fe", opacity=0.45, stroke="none")
    # Slim white vertical sliding-glass frames (mullions)
    pw = w / n_panes
    for i in range(1, n_panes):
        mx = x1 + i * pw
        d.rect(mx - 3, -z_top, 6, h, fill="#ffffff", stroke="#334155", sw=1.1)
    # Crisp horizontal safety transom bar at Z = 422 cm (1,02 m above veranda floor — matches South Veranda railing height!)
    z_rail = z_bot + 102.0
    d.rect(x1, -z_rail - 4, w, 8, fill="#ffffff", stroke="#334155", sw=1.2)
    # Upper transom matching korspost window proportions (Z = 540 cm!)
    d.rect(x1, -544, w, 6, fill="#ffffff", stroke="#475569", sw=1.0)


def build_facade_vest_sor():
    W, H = 2960, 1280
    s = 0.80
    d_vest = ElevDraw(ox=270, oy=1075, scale=s)
    d_sor = ElevDraw(ox=1990, oy=1075, scale=s)

    # Draw standard latest locked West & South facades, suppressing picket railing ONLY on the glazed 2F West Veranda!
    orig_picket_f = gf.draw_picket_railing
    def picket_south_only(d, x1, x2, z_floor=320.0, h=102.0):
        # Keep picket railing on South Veranda (x1 >= 1000 in West view, or x1 >= 200 in South view!)
        if x1 >= 1000 or (x1 >= 200 and x1 < 300):
            orig_picket_f(d, x1, x2, z_floor, h)
    gf.draw_picket_railing = picket_south_only
    try:
        gf.draw_west_konsolidering(d_vest)
        gf.draw_south_konsolidering(d_sor)
    finally:
        gf.draw_picket_railing = orig_picket_f

    # Overlay glazed enclosure on 2. etg West Veranda in WEST elevation (WY1+22 .. WY2-22, Z=320..594 -> 4 panes!)
    draw_glazed_band_elev(d_vest, gf.WY1 + 22, gf.WY2 - 22, z_bot=320.0, z_top=594.0, n_panes=4)
    # White fascia beam cleanly on top & bottom
    d_vest.rect(gf.WY1 - 4, -320, gf.W_CW + 8, 22, fill="#ffffff", stroke="#0f172a", sw=2.0)
    d_vest.rect(gf.WY1 - 4, -gf.Z_EAVES, gf.W_CW + 8, 16, fill="#ffffff", stroke="#0f172a", sw=2.0)
    d_vest.text(gf.WMID, -478, "INNGLASSET (4-felts skyveglass)", size=11.5, weight="800", fill="#0369a1")

    # Overlay glazed enclosure on 2. etg West Veranda side in SOUTH elevation (-WEST_D+24 .. 0, Z=320..594 -> 3 panes!)
    draw_glazed_band_elev(d_sor, -gf.WEST_D + 24, 0.0, z_bot=320.0, z_top=594.0, n_panes=3)
    d_sor.rect(-gf.WEST_D, -320, gf.WEST_D, 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d_sor.rect(-gf.WEST_D, -gf.Z_EAVES, gf.WEST_D, 16, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d_sor.text(-gf.WEST_D / 2, -478, "Skyveglass (3 felt)", size=10.5, weight="800", fill="#0369a1")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="118" fill="#0f172a"/>',
        f'<rect x="0" y="112" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="54" y="52" font-size="33" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — FASADE VEST & SØR MED INNGLASSET 2. ETG VEST-VERANDA (14,3 m²)")}</text>',
        f'<text x="54" y="92" font-size="18.5" font-weight="500" fill="#bae6fd">{esc("Slanke hvite skyveglass-profiler (4 felt vest • 3 felt nord/sør) m/ brystningslinje i eksakt 1,02 m høyde (flukter med Syd-verandaens rekkverk!)")}</text>',
        f'<line x1="1585" y1="140" x2="1585" y2="{H - 36}" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
    ]
    svg.extend(d_vest.els)
    svg.extend(d_sor.els)
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_fasade_vest.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


# =============================================================================
# 3. 3D-MODELL: NORDVEST (NV) & SØRVEST (SV) SIDE-OM-SIDE (med innglasset 2. etg!)
# =============================================================================
def add_glazed_wall_3d(sc: Scene3D, p1, p2, z_bot=320.0, z_top=592.0, n_panes=4, layer=6):
    """3D translucent sliding glass wall with crisp white mullions & 1,02 m safety rail bar."""
    x1, y1 = p1
    x2, y2 = p2
    # Translucent glass pane
    sc.add_poly(
        [(x1, y1, z_bot), (x2, y2, z_bot), (x2, y2, z_top), (x1, y1, z_top)],
        "#7dd3fc", stroke="#1e293b", sw=1.4, layer=layer, auto_shade=False, opacity=0.38,
    )
    # Upper sky reflection band
    sc.add_poly(
        [(x1, y1, z_bot + (z_top - z_bot) * 0.55), (x2, y2, z_bot + (z_top - z_bot) * 0.55),
         (x2, y2, z_top - 4), (x1, y1, z_top - 4)],
        "#e0f2fe", stroke="none", sw=0, layer=layer, auto_shade=False, opacity=0.28, depth_bias=-3.0,
    )
    # Horizontal safety transom at Z = 422 (1,02 m) & upper transom at Z = 542 (matches korspost!)
    for zh, swb in [(z_bot + 102.0, 2.8), (542.0, 2.0)]:
        sc.add_line((x1, y1, zh), (x2, y2, zh), stroke="#334155", sw=swb + 1.4, layer=layer, depth_bias=-5.0)
        sc.add_line((x1, y1, zh), (x2, y2, zh), stroke="#ffffff", sw=swb, layer=layer, depth_bias=-7.0)
    # Vertical sliding glass mullions
    for i in range(1, n_panes):
        t = i / n_panes
        mx = x1 + (x2 - x1) * t
        my = y1 + (y2 - y1) * t
        sc.add_line((mx, my, z_bot), (mx, my, z_top), stroke="#334155", sw=3.2, layer=layer, depth_bias=-5.0)
        sc.add_line((mx, my, z_bot), (mx, my, z_top), stroke="#ffffff", sw=2.0, layer=layer, depth_bias=-7.0)


def build_3d_glazed_view(view: str, W=1400, H=900):
    configs = {
        "nv": {
            "pos": (-2580.0, 3380.0, 960.0),
            "target": (200.0, 740.0, 310.0),
            "sun": (-0.68, 0.50, 0.53),
            "title": "NORDVEST (NV) — Innglasset 14,3 m² Vest-veranda + 32,7° nord-overbygg (5,95×2,10 m)",
        },
        "sv": {
            "pos": (-2620.0, -2140.0, 960.0),
            "target": (240.0, 420.0, 310.0),
            "sun": (-0.72, -0.50, 0.48),
            "title": "SØRVEST (SV) — Innglasset 14,3 m² Vest-veranda + 9,0 m² åpen Syd-veranda",
        },
    }
    cfg = configs[view]
    cam = Camera3D(pos=cfg["pos"], target=cfg["target"], fov_deg=36.0, cx=W / 2.0, cy=H * 0.54, width=W)
    sc = Scene3D(cam)
    sc.sun = cfg["sun"]

    g3.add_ground_and_terraces(sc)
    g3.add_main_house_shell(sc, view)
    g3.add_main_roof(sc, view)

    # Temporarily swap add_picket_segment to no-op ONLY for the 2F west veranda (South veranda uses sc.add_south_balcony!)
    orig_picket = g3.add_picket_segment
    g3.add_picket_segment = lambda *a, **kw: None
    try:
        g3.add_west_wing_and_veranda(sc, view)
    finally:
        g3.add_picket_segment = orig_picket

    # Add 3D glazed sliding walls around 2. etg West Veranda (far side on layer 5.8, near sides on layer 6.2!)
    wx = -g3.WEST_D + 6.0
    wy1 = g3.WY1_3D + 6.0
    wy2 = g3.WY2_3D - 6.0
    if view == "sv":
        # Far side = north glass wall (layer 5.8), near sides = west & south glass walls (layer 6.2)
        add_glazed_wall_3d(sc, (wx, wy2), (0.0, wy2), g3.Z_FLOOR2, 592.0, n_panes=3, layer=5.8)
        add_glazed_wall_3d(sc, (wx, wy1), (wx, wy2), g3.Z_FLOOR2, 592.0, n_panes=4, layer=6.2)
        add_glazed_wall_3d(sc, (wx, wy1), (0.0, wy1), g3.Z_FLOOR2, 592.0, n_panes=3, layer=6.2)
    else:
        # NV: Far side = south glass wall (layer 5.8), near sides = west & north glass walls (layer 6.2)
        add_glazed_wall_3d(sc, (wx, wy1), (0.0, wy1), g3.Z_FLOOR2, 592.0, n_panes=3, layer=5.8)
        add_glazed_wall_3d(sc, (wx, wy1), (wx, wy2), g3.Z_FLOOR2, 592.0, n_panes=4, layer=6.2)
        add_glazed_wall_3d(sc, (wx, wy2), (0.0, wy2), g3.Z_FLOOR2, 592.0, n_panes=3, layer=6.2)

    chim_layer = 10 if view == "sv" else 8
    g3.add_chimney(sc, view, layer=chim_layer)
    return sc.render(), cfg["title"]


def build_3d_sheet():
    W, H = 1400, 900
    els_nv, title_nv = build_3d_glazed_view("nv", W, H)
    els_sv, title_sv = build_3d_glazed_view("sv", W, H)

    CW, CH = 2880, 1060
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="106" fill="#0f172a"/>',
        f'<rect x="0" y="100" width="{CW}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — 3D-PERSPEKTIVER (NV & SV): INNGLASSET 2. ETG VEST-VERANDA (14,3 m²)")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#bae6fd">{esc("Eksakt 3D-modell basert på siste låste geometri (+70 cm N, 3,45 | 4,77 | 3,44 m, 32,7° nord-overbygg 5,95×2,10 m m/ 80×80 gavlvindu) • Slanke hvite skyveglass-profiler")}</text>',
    ]
    for view, els, title, tx in [("nv", els_nv, title_nv, 28), ("sv", els_sv, title_sv, 1452)]:
        clip_id = f"clip_gl_{view}"
        svg.append(f'<defs><clipPath id="{clip_id}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, 128)">')
        svg.append(f'<g clip-path="url(#{clip_id})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="46" fill="#0f172a" opacity="0.88"/>')
        svg.append(f'<text x="20" y="30" font-size="18.5" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append("</g>")
        svg.append(f'<rect width="{W}" height="{H}" fill="none" stroke="#94a3b8" stroke-width="2" rx="10"/>')
        svg.append("</g>")
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "alt_innglasset_3d_nv_sv.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


def main():
    svgs = [
        (build_plan_2etg(), 2400),
        (build_facade_vest_sor(), 2960),
        (build_3d_sheet(), 2880),
    ]
    for svg_path, width in svgs:
        png_path = svg_path.replace(".svg", ".png")
        subprocess.run(
            ["inkscape", "--export-type=png", f"--export-width={width}", f"--export-filename={png_path}", svg_path],
            check=True,
        )
        print(f"Exported {png_path}")


if __name__ == "__main__":
    main()
