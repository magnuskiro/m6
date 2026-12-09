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
from generate_vest_alternativer import esc
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D
import generate_3d_konsolidering as g3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def add_discreet_nw_balcony(sc: Scene3D, view: str):
    """Cantilevered 2,20 × 0,95 m (X = -220..0, Y_3d = 821..916) discreet balcony from 2F hagestue north wall.
    - 120 × 228 cm glass balcony door (X = -210..-90, Z = 322..550) aligned 100 % over 1F 120×140 window!
    - Zero columns (utkraget 95 cm from floor joists) -> clean, light & unobtrusive!
    - 80 cm recessed inside west gable corner (X=-300) & 4 cm clear south of Trapp west window (Y_3d=920)!
    """
    bx1, bx2 = -220.0, 0.0
    by1, by2 = g3.WY2_3D, g3.WY2_3D + 95.0  # 821 .. 916 (4 cm clear of Trapp window at 920!)
    zf = g3.Z_FLOOR2                         # 320.0
    rh = 100.0
    l_base = 5.4 if view == "nv" else 1.35
    l_rail = 5.8 if view == "nv" else 1.55

    # 1) 120 × 228 cm double glass balcony door on north wall of 2F hagestue (X = -210..-90, Z = 322..550)
    g3.add_kors_north(sc, by1, -210, -90, 322, 550, single=False, is_door=True, layer=l_base)

    # 2) Slim cantilevered timber deck + crisp white fascia (16 cm thin!) — ZERO columns!
    sc.add_poly([(bx1, by1, zf), (bx2, by1, zf), (bx2, by2, zf), (bx1, by2, zf)],
                "#d6b084", stroke="#78350f", sw=1.0, layer=l_base + 0.1, ambient=0.78)
    # Thin 16 cm white fascia edges (north & west)
    sc.add_poly([(bx1, by2, zf - 16), (bx2, by2, zf - 16), (bx2, by2, zf), (bx1, by2, zf)],
                "#ffffff", stroke="#1e293b", sw=1.3, layer=l_base + 0.2)
    sc.add_poly([(bx1, by1, zf - 16), (bx1, by2, zf - 16), (bx1, by2, zf), (bx1, by1, zf)],
                "#f1f5f9", stroke="#1e293b", sw=1.3, layer=l_base + 0.2)
    # Under-soffit shadow
    sc.add_poly([(bx1, by1, zf - 16), (bx2, by1, zf - 16), (bx2, by2, zf - 16), (bx1, by2, zf - 16)],
                "#94a3b8", stroke="#475569", sw=1.0, layer=l_base)

    # 3) Slim, airy dark-charcoal/slate vertical spindle railing (subtle & unobtrusive!)
    def add_slim_railing(p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        zr = zf + rh
        sc.add_line((x1, y1, zr), (x2, y2, zr), stroke="#1e293b", sw=2.6, layer=l_rail)
        sc.add_line((x1, y1, zf + 8), (x2, y2, zf + 8), stroke="#334155", sw=1.6, layer=l_rail)
        # Corner posts
        for px, py in ((x1, y1), (x2, y2)):
            sc.add_line((px, py, zf), (px, py, zr), stroke="#1e293b", sw=2.4, layer=l_rail)
        import math
        dist = math.hypot(x2 - x1, y2 - y1)
        n = max(3, int(dist / 16.0))
        for i in range(1, n):
            t = i / n
            sx = x1 + t * (x2 - x1)
            sy = y1 + t * (y2 - y1)
            sc.add_line((sx, sy, zf + 8), (sx, sy, zr), stroke="#475569", sw=1.0, layer=l_rail)

    add_slim_railing((bx1 + 3, by2 - 3), (bx2 - 2, by2 - 3))  # North edge
    add_slim_railing((bx1 + 3, by1 + 2), (bx1 + 3, by2 - 3))  # West edge


def build_view_with_nw_balcony(view: str, W=1400, H=900):
    configs = {
        "nv": {
            "pos": (-2580.0, 3380.0, 960.0),
            "target": (200.0, 740.0, 310.0),
            "sun": (-0.68, 0.50, 0.53),
            "title": "NORDVEST (NV) — Liten utkraget balkong (2,20 × 0,95 m) ut fra hagestue 2. etg mot nord",
        },
        "n": {
            "pos": (420.0, 4150.0, 200.0),
            "target": (370.0, 1166.0, 390.0),
            "sun": (-0.52, 0.65, 0.55),
            "title": "ADKOMST NORD (N) — Diskret inntrukket balkong i NV-hjørnet (0 søyler • klar av trappevindu)",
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


def main():
    W, H = 1400, 900
    els_nv, title_nv = build_view_with_nw_balcony("nv", W, H)
    els_n, title_n = build_view_with_nw_balcony("n", W, H)

    CW, CH = 2880, 1060
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="106" fill="#0f172a"/>',
        f'<rect x="0" y="100" width="{CW}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — LITEN, DISKRET BALKONG I 2. ETG MOT NORD (UT FRA HAGESTUE)")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#bae6fd">{esc("2,20 × 0,95 m (2,1 m²) utkraget balkong uten søyler • 120×228 balkongdør linjert over 1.etg vindu • 80 cm inntrukket fra vesthjørne & klar av trappevindu!")}</text>',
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
