#!/usr/bin/env python3
"""Option preview (3D only): Liten, diskret utkraget balkong (2,20 × 0,95 m = 2,1 m²)
ut fra hagestuen i 2. etg mot nord — inntrukket i NV-hjørnet (0 søyler, 100 % klar av trappevindu Y_3d=920!).

Does NOT modify any locked master 3D files.
Outputs:
  - assets/images/drawings/alt_nv_liten_balkong_3d.{svg,png}
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D
import generate_konsolidering as gk
import generate_3d_konsolidering as g3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def add_discreet_nw_balcony(sc: Scene3D, view: str):
    """Clean rectangular floating cantilevered 3,00 × 1,35 m (4,05 m²) frameless glass balcony — ZERO columns!
    - Full 3,00 × 1,35 m rectangular deck (X = -300..0, Y_3d = 821..956) — zero chamfer needed because
      both 1F & 2F Trapp west windows (Y_3d = 920..1040) are FASTKARM (fixed safety glass)!
    - Floor-mounted frameless clear tempered glass railing (Z = 320..420) — zero window clash, easy exterior wash!
    - 120 × 228 cm double glass balcony door (X = -210..-90, Z = 322..550) aligned 100 % over 1F 120×140 window.
    """
    bx1, bx2 = -g3.WEST_D, 0.0              # -300 .. 0 (full 3,00 m width of west wing)
    by1 = g3.WY2_3D                         # 821 (north wall of west wing)
    by2 = by1 + 135.0                       # 956 (1,35 m cantilevered depth — zero columns!)
    zf = g3.Z_FLOOR2                        # 320.0
    t_slab = 18.0
    rh = 100.0
    l_base = 5.4 if view == "nv" else 1.35
    l_rail = 5.9 if view == "nv" else 1.60

    # 1) 120 × 228 cm double glass balcony door on north wall of 2F hagestue (X = -210..-90, Z = 322..550)
    g3.add_kors_north(sc, by1, -210, -90, 322, 550, single=False, is_door=True, layer=l_base)

    # 2) Clean rectangular floating cantilevered timber deck + thin 18 cm white fascia — ZERO columns!
    sc.add_poly([(bx1, by1, zf - t_slab), (bx2, by1, zf - t_slab), (bx2, by2, zf - t_slab), (bx1, by2, zf - t_slab)],
                "#94a3b8", stroke="#475569", sw=1.0, layer=l_base)
    sc.add_poly([(bx1, by1, zf), (bx2, by1, zf), (bx2, by2, zf), (bx1, by2, zf)],
                "#d6b084", stroke="#78350f", sw=1.0, layer=l_base + 0.1, ambient=0.78)
    sc.add_poly([(bx1, by1, zf - t_slab), (bx1, by2, zf - t_slab), (bx1, by2, zf), (bx1, by1, zf)],
                "#f1f5f9", stroke="#1e293b", sw=1.3, layer=l_base + 0.2)
    sc.add_poly([(bx1, by2, zf - t_slab), (bx2, by2, zf - t_slab), (bx2, by2, zf), (bx1, by2, zf)],
                "#ffffff", stroke="#1e293b", sw=1.3, layer=l_base + 0.2)

    # 3) Floor-mounted frameless clear tempered glass railing (West 1,35 m + North 3,00 m)
    zr = zf + rh
    sc.add_poly([(bx1 + 2, by1 + 2, zf + 2), (bx1 + 2, by2 - 2, zf + 2), (bx1 + 2, by2 - 2, zr), (bx1 + 2, by1 + 2, zr)],
                "#bae6fd", stroke="#38bdf8", sw=1.0, layer=l_rail, auto_shade=False, opacity=0.34)
    sc.add_line((bx1 + 2, by1 + 2, zr), (bx1 + 2, by2 - 2, zr), stroke="#334155", sw=2.2, layer=l_rail + 0.05)

    sc.add_poly([(bx1 + 2, by2 - 2, zf + 2), (bx2 - 3, by2 - 2, zf + 2), (bx2 - 3, by2 - 2, zr), (bx1 + 2, by2 - 2, zr)],
                "#bae6fd", stroke="#38bdf8", sw=1.0, layer=l_rail + 0.02, auto_shade=False, opacity=0.34)
    sc.add_line((bx1 + 2, by2 - 2, zr), (bx2 - 3, by2 - 2, zr), stroke="#334155", sw=2.2, layer=l_rail + 0.06)
    for sx in (bx1 + 2, -150.0):
        sc.add_line((sx, by2 - 2, zf + 2), (sx, by2 - 2, zr), stroke="#475569", sw=1.1, layer=l_rail + 0.06, opacity=0.7)


def build_view_with_nw_balcony(view: str, W=1400, H=900):
    configs = {
        "nv": {
            "pos": (-2580.0, 3380.0, 960.0),
            "target": (200.0, 740.0, 310.0),
            "sun": (-0.68, 0.50, 0.53),
            "title": "NORDVEST (NV) — Rett fritthengende glassbalkong (3,00 × 1,35 m = 4,05 m²) • 0 stolper • Fastkarm trappevinduer",
        },
        "n": {
            "pos": (420.0, 4150.0, 200.0),
            "target": (370.0, 1166.0, 390.0),
            "sun": (-0.52, 0.65, 0.55),
            "title": "ADKOMST NORD (N) — Rett 3,00 × 1,35 m fritthengende glassbalkong (0 stolper • fastkarm i trapp)",
        },
    }
    cfg = configs[view]
    cam = Camera3D(pos=cfg["pos"], target=cfg["target"], fov_deg=36.0, cx=W / 2.0, cy=H * 0.54, width=W)
    sc = Scene3D(cam)
    sc.sun = cfg["sun"]

    g3.add_ground_and_terraces(sc)
    g3.add_main_house_shell(sc, view)
    g3.add_main_roof(sc, view)
    g3.add_west_wing_and_veranda(sc, view)
    if view == "n":
        sc.add_line((-g3.OV, g3.L_MAIN + g3.OV, g3.Z_OV), (g3.RIDGE_X, g3.L_MAIN + g3.OV, g3.Z_RIDGE_MAIN), stroke="#0f172a", sw=5.0, layer=2.6)
        sc.add_line((g3.W_MAIN + g3.OV, g3.L_MAIN + g3.OV, g3.Z_OV), (g3.RIDGE_X, g3.L_MAIN + g3.OV, g3.Z_RIDGE_MAIN), stroke="#0f172a", sw=5.0, layer=2.6)
    add_discreet_nw_balcony(sc, view)
    chim_layer = 8 if view == "nv" else 1
    g3.add_chimney(sc, view, layer=chim_layer)
    return sc.render(), cfg["title"]


def build_plan_2etg_with_nw_balcony():
    W, H = 1920, 2320
    pb = PlanBuilder(ox=530, oy=555)
    gk.draw_konsolidering_floor2(pb)

    wy1, wy2, wd, wo = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D, gk.WALL_OUT  # 345, 822, 300, 21
    wmid = (wy1 + wy2) / 2.0

    # 1) Enclosed 2F Hagestue / Vest-fløy (ALT B: 3×100 vest + 1×120 sør + 120×228 balkongdør nord!)
    outer_v = [(-wd, wy1), (0, wy1), (0, wy2), (-wd, wy2)]
    inner_v = [(-wd + wo, wy1 + wo), (0, wy1 + wo), (0, wy2 - wo), (-wd + wo, wy2 - wo)]
    pb.poly(outer_v, fill="#334155", stroke="#0f172a", sw=2.8)
    pb.poly(inner_v, fill="#fffbeb", stroke="#334155", sw=1.8)

    # Cozy sunroom furniture inside 12,1 m² hagestue (kept clear of north balcony door at X=-210..-90!)
    pb.rect(-wd + 44, wy2 - 104, 180, 66, fill="#ffffff", stroke="#475569", sw=1.5, rx=6)
    pb.rect(-wd + 44, wy2 - 56, 180, 18, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=3)
    pb.rect(-wd + 76, wmid - 16, 110, 48, fill="#ffffff", stroke="#475569", sw=1.4, rx=4)
    pb.rect(-wd + 44, wy1 + 42, 62, 62, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)

    # West ALT B windows (3 × 100×140) + South centered 120×140
    for y1, y2 in [(407.5, 507.5), (533.5, 633.5), (659.5, 759.5)]:
        pb.window_v(-wd + wo / 2, y1, y2, wo)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)

    # 2) CLEAN RECTANGULAR FLOATING CANTILEVERED GLASS BALCONY (3,00 × 1,35 m = 4,05 m², 0 columns!)
    #    Y_plan = 210 .. 345 (135 cm north), clean straight edge — both 1F & 2F Trapp west windows are FASTKARM (safety glass)!
    by_n = wy1 - 135.0  # 210.0
    pb.rect(-wd, by_n, wd, 135.0, fill="#fef3c7", stroke="#334155", sw=2.2, opacity=0.88)
    for py_b in range(int(by_n) + 18, int(wy1), 18):
        pb.line(-wd + 3, py_b, -3, py_b, stroke="#d97706", sw=0.8, opacity=0.45)
    # Floor-mounted frameless clear glass railing (West 1,35 m + North 3,00 m)
    pb.line(-wd + 3, wy1, -wd + 3, by_n + 3, stroke="#0284c7", sw=3.6)
    pb.line(-wd + 3, by_n + 3, -3, by_n + 3, stroke="#0284c7", sw=3.6)

    # 3) Double 120×228 outward-swinging balcony door (X = -210..-90, Y = 345)
    pb.double_terrace_door_h(-150, wy1 + wo / 2, 120, wall_t=wo, swing_down=False)

    # 4) TWO COZY LOUNGE/CAFÉ CHAIRS (60×60 cm) + SMALL ROUND CAFÉ TABLE (Ø 52 cm) on full 3,00×1,35 m deck!
    pb.rect(-280, 226, 60, 60, fill="#ffffff", stroke="#334155", sw=1.7, rx=8)
    pb.rect(-278, 228, 16, 56, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=4)
    pb.text(-246, 259, "Stol", size=8.0, weight="800", fill="#334155")
    tx_c, ty_c = pb.p(-150, 254)
    pb.els.append(f'<circle cx="{tx_c:.1f}" cy="{ty_c:.1f}" r="26" fill="#ffffff" stroke="#475569" stroke-width="1.6"/>')
    pb.text(-150, 257, "Bord", size=7.4, weight="700", fill="#475569")
    pb.rect(-82, 226, 60, 60, fill="#ffffff", stroke="#334155", sw=1.7, rx=8)
    pb.rect(-40, 228, 16, 56, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=4)
    pb.text(-56, 259, "Stol", size=8.0, weight="800", fill="#334155")

    # Exact dimensions & callouts on the balcony + Fastkarm note on Trapp west window!
    pb.dim_h(-wd, 0, by_n - 26, "3,00 m (full tverrfløy-dybde)", color="#0369a1", bold=True)
    pb.dim_v(-wd - 36, by_n, wy1, "1,35 m", color="#0369a1", bold=True)
    pb.text(-150, by_n - 54, "FRITTHENGENDE GLASSBALKONG — 4,05 m² (3,00 × 1,35 m • 0 stolper!)", size=10.5, weight="800", fill="#0369a1")
    pb.text(-18, 186, "Fastkarm (sikkerhetsglass)", size=8.0, weight="800", fill="#059669", rotate=-90)
    pb.text(-150, wy1 + 36, "Balkongdør 120×228", size=8.4, weight="800", fill="#0369a1")

    pb.text(-wd - 20, wmid, "ALT B: 3 × 100×140", size=9.2, weight="800", fill="#059669", rotate=-90)
    pb.text(-wd / 2, wy2 + 20, "1 × 120×140 (likt 1. etg)", size=8.8, weight="800", fill="#0369a1")
    pb.rect(-wd + 34, wmid + 34, wd - 68, 58, fill="#ffffff", stroke="#059669", sw=1.8, rx=8, opacity=0.95)
    pb.text(-wd / 2, wmid + 58, "HAGESTUE / VEST-FLØY (12,1 m²)", size=10.6, weight="800", fill="#047857")
    pb.text(-wd / 2, wmid + 76, "ALT B: 3×100 vest • 1×120 sør • 120 dør nord", size=8.2, weight="700", fill="#334155")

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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("2. ETASJE (ALT B) — RETT FRITTHENGENDE GLASSBALKONG (4,05 m²) + FASTKARM I TRAPP")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#bae6fd">{esc("3,00 × 1,35 m utkraget balkong (0 stolper) • 2 stoler (60×60) + kafébord • Gulvmontert glassrekkverk • Fastkarm sikkerhetsglass på begge trappevinduer vest")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 108}" width="{W - 116}" height="78" fill="#ffffff" stroke="#bae6fd" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 74}" font-size="15.5" font-weight="800" fill="#0369a1">{esc("• 3,00 × 1,35 m (4,05 m²) rett, fritthengende glassbalkong (0 stolper): god plass til 2 stoler (60×60) + Ø 52 cm kafébord og fullt dørslag på 120×228 balkongdør!")}</text>')
    svg.append(f'<text x="90" y="{H - 44}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Begge trappevinduer mot vest (1. + 2. etg) utføres som fastkarm m/ sikkerhetsglass (lufting via dobbelt Velux over trapp) -> null åpningskonflikt og rett, ren balkongkant!")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "alt_nv_liten_balkong_2etg_plan.svg")
    out_png = os.path.join(OUT_DIR, "alt_nv_liten_balkong_2etg_plan.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_svg}")
    subprocess.run(
        ["/usr/bin/inkscape", "--export-type=png", "--export-width=2400", f"--export-filename={out_png}", out_svg],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"Exported {out_png}")


def main():
    W, H = 1400, 900
    build_plan_2etg_with_nw_balcony()
    els_nv, title_nv = build_view_with_nw_balcony("nv", W, H)
    els_n, title_n = build_view_with_nw_balcony("n", W, H)

    CW, CH = 2880, 1060
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="106" fill="#0f172a"/>',
        f'<rect x="0" y="100" width="{CW}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — RETT FRITTHENGENDE GLASSBALKONG (3,00 × 1,35 m = 4,05 m²) • 0 STOLPER")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#bae6fd">{esc("Utkraget 1,35 m uten stolpe • Fastkarm sikkerhetsglass på begge trappevinduer vest -> helt rett balkongkant & gulvmontert glassrekkverk!")}</text>',
    ]
    for idx, (els, title, tx) in enumerate([(els_nv, title_nv, 28), (els_n, title_n, 1452)]):
        cid = f"clip_nwb_{idx}"
        svg.append(f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, 128)"><g clip-path="url(#{cid})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="46" fill="#0f172a" opacity="0.88"/>')
        svg.append(f'<text x="20" y="30" font-size="17.5" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append(f'</g><rect width="{W}" height="{H}" fill="none" stroke="#94a3b8" stroke-width="2" rx="10"/></g>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "alt_nv_liten_balkong_3d.svg")
    out_png = os.path.join(OUT_DIR, "alt_nv_liten_balkong_3d.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_svg}")
    subprocess.run(
        ["/usr/bin/inkscape", "--export-type=png", "--export-width=2600", f"--export-filename={out_png}", out_svg],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"Exported {out_png}")


if __name__ == "__main__":
    main()
