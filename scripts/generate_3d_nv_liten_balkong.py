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
    """3,00 × 2,40 m (7,2 m²) NV glass balcony extending cleanly past the Trapp west window (Y_3d=920..1040).
    - North edge at Y_3d = 1061 (21 cm clear north of Trapp window frame -> glass railing lands on solid white wall!)
    - Full 3,00 m width flush with west wing (X = -300..0)
    - Supported on both house walls + ONLY 1 slim white corner column at NW outer corner (-290, 1051)!
    - Frameless clear tempered glass railing + 120×228 balcony door aligned over 1F 120×140 window.
    """
    bx1, bx2 = -g3.WEST_D, 0.0              # -300 .. 0 (3,00 m)
    by1, by2 = g3.WY2_3D, 1061.0            # 821 .. 1061 (2,40 m — 21 cm clear past Trapp window at 1040!)
    zf = g3.Z_FLOOR2                         # 320.0
    rh = 100.0
    l_base = 5.4 if view == "nv" else 1.35
    l_rail = 5.9 if view == "nv" else 1.60

    # 1) 120 × 228 cm double glass balcony door on north wall of 2F hagestue (X = -210..-90, Z = 322..550)
    g3.add_kors_north(sc, by1, -210, -90, 322, 550, single=False, is_door=True, layer=l_base)

    # 2) Single slim white square column at outer NW corner (-292, 1053) from slate terrace (Z=12) to fascia (Z=302)
    g3.add_column(sc, bx1 + 8, by2 - 8, 12.0, zf - 18.0, w=15.0, layer=l_base)

    # 3) Timber deck + thin 18 cm white fascia
    sc.add_poly([(bx1, by1, zf), (bx2, by1, zf), (bx2, by2, zf), (bx1, by2, zf)],
                "#d6b084", stroke="#78350f", sw=1.0, layer=l_base + 0.1, ambient=0.78)
    sc.add_poly([(bx1, by2, zf - 18), (bx2, by2, zf - 18), (bx2, by2, zf), (bx1, by2, zf)],
                "#ffffff", stroke="#1e293b", sw=1.3, layer=l_base + 0.2)
    sc.add_poly([(bx1, by1, zf - 18), (bx1, by2, zf - 18), (bx1, by2, zf), (bx1, by1, zf)],
                "#f1f5f9", stroke="#1e293b", sw=1.3, layer=l_base + 0.2)
    sc.add_poly([(bx1, by1, zf - 18), (bx2, by1, zf - 18), (bx2, by2, zf - 18), (bx1, by2, zf - 18)],
                "#94a3b8", stroke="#475569", sw=1.0, layer=l_base)

    # 4) Frameless clear tempered glass railing (subtle translucent glass + thin top handrail!)
    zr = zf + rh
    # West glass panel (X = bx1, Y = 821..1061 = 2,40 m) w/ 1 subtle center seam
    sc.add_poly([(bx1 + 2, by1 + 2, zf + 2), (bx1 + 2, by2 - 2, zf + 2), (bx1 + 2, by2 - 2, zr), (bx1 + 2, by1 + 2, zr)],
                "#bae6fd", stroke="#38bdf8", sw=1.0, layer=l_rail, auto_shade=False, opacity=0.34)
    sc.add_line((bx1 + 2, by1 + 2, zr), (bx1 + 2, by2 - 2, zr), stroke="#334155", sw=2.2, layer=l_rail + 0.05)
    sc.add_line((bx1 + 2, (by1 + by2) / 2.0, zf + 2), (bx1 + 2, (by1 + by2) / 2.0, zr), stroke="#64748b", sw=0.9, layer=l_rail + 0.04, opacity=0.65)
    # North glass panel (Y = by2 = 1061, X = -300..0 = 3,00 m) — lands squarely on solid wall 21 cm north of Trapp window!
    sc.add_poly([(bx1 + 2, by2 - 2, zf + 2), (bx2 - 2, by2 - 2, zf + 2), (bx2 - 2, by2 - 2, zr), (bx1 + 2, by2 - 2, zr)],
                "#bae6fd", stroke="#38bdf8", sw=1.0, layer=l_rail + 0.02, auto_shade=False, opacity=0.34)
    sc.add_line((bx1 + 2, by2 - 2, zr), (bx2 - 2, by2 - 2, zr), stroke="#334155", sw=2.2, layer=l_rail + 0.06)
    sc.add_line((-150.0, by2 - 2, zf + 2), (-150.0, by2 - 2, zr), stroke="#64748b", sw=0.9, layer=l_rail + 0.04, opacity=0.65)
    sc.add_line((bx1 + 2, by2 - 2, zf + 2), (bx1 + 2, by2 - 2, zr), stroke="#334155", sw=1.5, layer=l_rail + 0.06)


def build_view_with_nw_balcony(view: str, W=1400, H=900):
    configs = {
        "nv": {
            "pos": (-2580.0, 3380.0, 960.0),
            "target": (200.0, 740.0, 310.0),
            "sun": (-0.68, 0.50, 0.53),
            "title": "NORDVEST (NV) — Glassbalkong (3,00 × 2,40 m = 7,2 m²) forbi trappevinduet • 1 slank hjørnesøyle",
        },
        "n": {
            "pos": (420.0, 4150.0, 200.0),
            "target": (370.0, 1166.0, 390.0),
            "sun": (-0.52, 0.65, 0.55),
            "title": "ADKOMST NORD (N) — 3,00 × 2,40 m glassbalkong (+21 cm forbi trappevindu • 1 hjørnesøyle)",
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
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("ALTERNATIV — GLASSBALKONG (3,00 × 2,40 m = 7,2 m²) FORBI TRAPPEVINDUET I NV")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#bae6fd">{esc("Rekkverket treffer fast vegg 21 cm nord for trappevinduet • Rammeløst glassrekkverk • 1 slank hjørnesøyle • Overbygd skifer-uteplass under i 1. etg!")}</text>',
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
