#!/usr/bin/env python3
"""Eye-level 3D North Arrival comparison (3 variants on exact same camera):
  1. ARKITEKT (Fasader bolig 300): Small open entrance canopy + open basement stair w/ picket railing
  2. HYBRID (Åpent 32,7° svalgang-tak): Full 5,95×2,10 m 32,7° parallel roof on 3 white columns — OPEN over
     both entrance portal AND basement stair (dry/snow-free stair, keeps 1F window & Kott/Loft Nord, zero enclosed box!)
  3. KONSOLIDERING (ALT B): Enclosed 3,40 m bod/kjeller + 2,55 m portal under 32,7° roof

Outputs:
  - assets/images/drawings/perspektiv_3d_nord_arkitekt.{svg,png}
  - assets/images/drawings/perspektiv_3d_nord_hybrid.{svg,png}
  - assets/images/drawings/sammenligning_3d_adkomst_nord.{svg,png}
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import esc
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D
import generate_3d_konsolidering as g3

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def _base_north_scene(W=1400, H=900):
    cam = Camera3D(pos=(420.0, 4150.0, 200.0), target=(370.0, 1166.0, 390.0), fov_deg=36.0, cx=W / 2.0, cy=H * 0.54, width=W)
    sc = Scene3D(cam)
    sc.sun = (-0.52, 0.65, 0.55)
    g3.add_ground_and_terraces(sc)
    g3.add_main_roof(sc, "n")
    g3.add_west_wing_and_veranda(sc, "n")
    g3.add_chimney(sc, "n", layer=1)

    L, Wm, rx, ze, zr = g3.L_MAIN, g3.W_MAIN, g3.RIDGE_X, g3.Z_EAVES, g3.Z_RIDGE_MAIN
    sc.add_poly([(0, L, 0), (Wm, L, 0), (Wm, L, 40), (0, L, 40)], "#64748b", stroke="#334155", sw=1.4, layer=2)
    sc.add_poly([(0, L, 40), (Wm, L, 40), (Wm, L, ze), (rx, L, zr), (0, L, ze)], "#ffffff", stroke="#1e293b", sw=2.0, layer=2)
    for sz in range(68, int(ze) - 6, 28):
        sc.add_line((0, L + 0.5, sz), (Wm, L + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=2, depth_bias=-2.0, opacity=0.65)
    for sz in range(int(ze) + 26, int(zr) - 10, 26):
        frac = (sz - ze) / (zr - ze)
        hw = (Wm / 2.0) * (1.0 - frac) - 6
        if hw > 14:
            sc.add_line((rx - hw, L + 0.5, sz), (rx + hw, L + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=2, depth_bias=-2.0, opacity=0.65)
    sc.add_line((-g3.OV, L + g3.OV, g3.Z_OV), (rx, L + g3.OV, zr), stroke="#0f172a", sw=5.0, layer=2.6)
    sc.add_line((Wm + g3.OV, L + g3.OV, g3.Z_OV), (rx, L + g3.OV, zr), stroke="#0f172a", sw=5.0, layer=2.6)
    return sc


def build_north_architect_view(W=1400, H=900):
    sc = _base_north_scene(W, H)
    L, Wm = g3.L_MAIN, g3.W_MAIN

    # Architect's North Gable windows (Fasader bolig 300)
    g3.add_kors_north(sc, L, 636, 756, 130, 270, single=False, layer=3)
    g3.add_kors_north(sc, L, 636, 756, 410, 550, single=False, layer=3)
    g3.add_kors_north(sc, L, 403, 463, 410, 550, single=True, layer=3)
    g3.add_kors_north(sc, L, 130, 250, 410, 550, single=False, layer=3)
    g3.add_kors_north(sc, L, 373, 493, 658, 768, single=False, layer=3)

    # Open exterior basement stair on east side w/ white picket railing
    y_st = L + 124.0
    sc.add_poly([(560, L, 0), (Wm, L, 0), (Wm, y_st, 0), (560, y_st, 0)], "#475569", stroke="#334155", sw=1.1, layer=3)
    sc.add_poly([(560, y_st, 0), (Wm, y_st, 0), (Wm, y_st, 42), (560, y_st, 42)], "#64748b", stroke="#334155", sw=1.3, layer=3.5)
    sc.add_poly([(Wm, L, 0), (Wm, y_st, 0), (Wm, y_st, 42), (Wm, L, 42)], "#475569", stroke="#334155", sw=1.2, layer=3.5)
    g3.add_picket_segment(sc, (566, y_st - 4), (Wm - 4, y_st - 4), 42.0, 96.0, step=16.0, layer=4.2)
    g3.add_picket_segment(sc, (Wm - 4, L + 4), (Wm - 4, y_st - 4), 42.0, 96.0, step=16.0, layer=4.2)

    # Small open entrance canopy (2,70 × 1,80 m, 32,7°)
    cx1, cx2 = 275.0, 545.0
    cm = (cx1 + cx2) / 2.0
    cy_n = L + 180.0
    cz_e = 282.0
    cz_r = cz_e + ((cx2 - cx1) / 2.0) * g3.T_MAIN
    ov_s, ov_f = 28.0, 32.0
    cz_ov = cz_e - ov_s * g3.T_MAIN

    g3.add_entry_door_north(sc, L, 320.0, 356.0, 456.0, 42.0, 264.0, layer=3.2)
    sc.add_poly([(cx1, L, 22), (cx2, L, 22), (cx2, cy_n, 22), (cx1, cy_n, 22)], "#cbd5e1", stroke="#475569", sw=1.3, layer=3.4)
    sc.add_poly([(cx1, cy_n, 0), (cx2, cy_n, 0), (cx2, cy_n, 22), (cx1, cy_n, 22)], "#64748b", stroke="#334155", sw=1.2, layer=3.6)
    sc.add_poly([(cx1 - 12, cy_n + 26, 0), (cx2 + 12, cy_n + 26, 0), (cx2 + 12, cy_n + 26, 11), (cx1 - 12, cy_n + 26, 11)],
                "#94a3b8", stroke="#334155", sw=1.1, layer=3.7)
    g3.add_column(sc, cx1 + 8, cy_n - 8, 22.0, cz_e, w=15.0, layer=5)
    g3.add_column(sc, cx2 - 8, cy_n - 8, 22.0, cz_e, w=15.0, layer=5)
    sc.add_poly([(cx1, cy_n, cz_e - 14), (cx2, cy_n, cz_e - 14), (cx2, cy_n, cz_e), (cx1, cy_n, cz_e)],
                "#ffffff", stroke="#1e293b", sw=1.4, layer=5.2)
    sc.add_poly([(cm, L, cz_r), (cm, cy_n + ov_f, cz_r), (cx2 + ov_s, cy_n + ov_f, cz_ov), (cx2 + ov_s, L, cz_ov)],
                "#1e293b", stroke="#0f172a", sw=1.7, layer=6)
    sc.add_poly([(cm, L, cz_r), (cm, cy_n + ov_f, cz_r), (cx1 - ov_s, cy_n + ov_f, cz_ov), (cx1 - ov_s, L, cz_ov)],
                "#1e293b", stroke="#0f172a", sw=1.7, layer=6)
    sc.add_poly([(cx1, cy_n, cz_e), (cx2, cy_n, cz_e), (cm, cy_n, cz_r)], "#ffffff", stroke="#1e293b", sw=1.7, layer=7)
    for sz in range(int(cz_e) + 22, int(cz_r) - 8, 22):
        frac = (sz - cz_e) / (cz_r - cz_e)
        hw = ((cx2 - cx1) / 2.0) * (1.0 - frac) - 5
        if hw > 12:
            sc.add_line((cm - hw, cy_n + 0.5, sz), (cm + hw, cy_n + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=7, depth_bias=-2.0, opacity=0.65)
    sc.add_line((cx1 - ov_s, cy_n + ov_f, cz_ov), (cm, cy_n + ov_f, cz_r), stroke="#0f172a", sw=4.0, layer=8)
    sc.add_line((cx2 + ov_s, cy_n + ov_f, cz_ov), (cm, cy_n + ov_f, cz_r), stroke="#0f172a", sw=4.0, layer=8)

    return sc.render(), "ARKITEKT (Fasader bolig 300) — Lite inngangstak + åpen kjellernedgang"


def build_north_hybrid_view(W=1400, H=900):
    """HYBRID: Architect's open north facade (NO enclosed box, open basement stair w/ picket railing + 1F Bad window)
    crowned by our full 5,95×2,10 m 32,7° parallel gable roof on 3 slim white columns!"""
    sc = _base_north_scene(W, H)
    L, Wm = g3.L_MAIN, g3.W_MAIN
    px1, px2 = g3.PX1, g3.PX2  # 271, 526
    py_n = g3.PY_N             # 1376
    nm_x = g3.NM_X             # 568.5
    nz_e, nz_r, nz_ov = g3.NZ_EAVES, g3.NZ_RIDGE, g3.NZ_OV
    n_ov, n_ov_s = g3.N_OV, g3.N_OV_S

    # Main north gable windows:
    #   - 1F east (Bad 1.etg, X=636..756, Z=130..270) — OPEN under the 320 cm eaves beam!
    #   - 1F west (Trapp 60×140, X=130..190) + 2F west (Hall/Trapp 120×140, X=130..250) + Attic (373..493)
    g3.add_kors_north(sc, L, 636, 756, 130, 270, single=False, layer=3)
    g3.add_kors_north(sc, L, 130, 190, 130, 270, single=True, layer=3)
    g3.add_kors_north(sc, L, 130, 250, 410, 550, single=False, layer=3)
    g3.add_kors_north(sc, L, 373, 493, 658, 768, single=False, layer=3)

    # Entrance door + glass sidelight under open porch
    g3.add_entry_door_north(sc, L, 330.0, 366.0, 466.0, 42.0, 268.0, layer=3.2)

    # Open covered porch floor on west (entrance) + open covered basement stair w/ white picket railing on east!
    sc.add_poly([(px1, L, 22), (px2, L, 22), (px2, py_n, 22), (px1, py_n, 22)], "#cbd5e1", stroke="#475569", sw=1.3, layer=3.4)
    sc.add_poly([(px1, py_n, 0), (px2, py_n, 0), (px2, py_n, 22), (px1, py_n, 22)], "#64748b", stroke="#334155", sw=1.2, layer=3.6)
    # Basement stair concrete parapet + crisp white picket railing (100 % under roof!)
    sc.add_poly([(px2, L, 0), (Wm, L, 0), (Wm, py_n, 0), (px2, py_n, 0)], "#475569", stroke="#334155", sw=1.1, layer=3.2)
    sc.add_poly([(px2, py_n, 0), (Wm, py_n, 0), (Wm, py_n, 42), (px2, py_n, 42)], "#64748b", stroke="#334155", sw=1.3, layer=3.6)
    sc.add_poly([(Wm, L, 0), (Wm, py_n, 0), (Wm, py_n, 42), (Wm, L, 42)], "#475569", stroke="#334155", sw=1.2, layer=3.6)
    g3.add_picket_segment(sc, (px2 + 12, py_n - 6), (Wm - 12, py_n - 6), 42.0, 96.0, step=16.0, layer=4.4)
    g3.add_picket_segment(sc, (Wm - 6, L + 6), (Wm - 6, py_n - 10), 42.0, 96.0, step=16.0, layer=4.4)

    # 3 slim white square columns supporting the full 5,95 m 32,7° gable roof (open coastal svalgang!)
    g3.add_column(sc, px1 + 8, py_n - 8, 22.0, nz_e, w=16.0, layer=5)
    g3.add_column(sc, px2, py_n - 8, 22.0, nz_e, w=16.0, layer=5)
    g3.add_column(sc, Wm - 8, py_n - 8, 42.0, nz_e, w=16.0, layer=5)
    # Continuous white horizontal eaves beam (X = 271..866)
    sc.add_poly([(px1, py_n, nz_e - 15), (Wm, py_n, nz_e - 15), (Wm, py_n, nz_e), (px1, py_n, nz_e)],
                "#ffffff", stroke="#1e293b", sw=1.5, layer=5.2)

    # Exact 5,95 × 2,10 m 32,7° parallel gable roof (same as Konsolidering — solid white gable, NO loft window!)
    sc.add_poly([(nm_x, L, nz_r), (nm_x, py_n + n_ov, nz_r), (Wm + n_ov_s, py_n + n_ov, nz_ov), (Wm + n_ov_s, L, nz_ov)],
                "#1e293b", stroke="#0f172a", sw=1.7, layer=6)
    sc.add_poly([(nm_x, L, nz_r), (nm_x, py_n + n_ov, nz_r), (px1 - n_ov_s, py_n + n_ov, nz_ov), (px1 - n_ov_s, L, nz_ov)],
                "#1e293b", stroke="#0f172a", sw=1.7, layer=6)
    sc.add_poly([(px1, py_n, nz_e), (Wm, py_n, nz_e), (nm_x, py_n, nz_r)], "#ffffff", stroke="#1e293b", sw=1.8, layer=7)
    for sz in range(int(nz_e) + 26, int(nz_r) - 10, 26):
        frac = (sz - nz_e) / (nz_r - nz_e)
        hw = ((Wm - px1) / 2.0) * (1.0 - frac) - 6
        if hw > 14:
            sc.add_line((nm_x - hw, py_n + 0.5, sz), (nm_x + hw, py_n + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=7, depth_bias=-2.0, opacity=0.65)
    sc.add_line((px1 - n_ov_s, py_n + n_ov, nz_ov), (nm_x, py_n + n_ov, nz_r), stroke="#0f172a", sw=4.2, layer=8)
    sc.add_line((Wm + n_ov_s, py_n + n_ov, nz_ov), (nm_x, py_n + n_ov, nz_r), stroke="#0f172a", sw=4.2, layer=8)

    return sc.render(), "HYBRID — Arkitektens åpne fasade + 32,7° nord-tak på 3 søyler (åpen overbygd kjellernedgang & portal)"


def main():
    W, H = 1400, 900
    els_ark, title_ark = build_north_architect_view(W, H)
    els_hyb, title_hyb = build_north_hybrid_view(W, H)
    els_cur, _ = g3.build_view("n", W, H)

    out_ark = os.path.join(OUT_DIR, "perspektiv_3d_nord_arkitekt.svg")
    out_hyb = os.path.join(OUT_DIR, "perspektiv_3d_nord_hybrid.svg")
    g3.save_single(out_ark, W, H, els_ark, title_ark)
    g3.save_single(out_hyb, W, H, els_hyb, title_hyb)

    # 3-way side-by-side comparison sheet (3 columns)
    CW, CH = 3180, 980
    pw, ph = 1020, 656  # exact 1400:900 aspect ratio
    s = pw / W
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="106" fill="#0f172a"/>',
        f'<rect x="0" y="100" width="{CW}" height="6" fill="#059669"/>',
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("SAMMENLIGNING — ADKOMST NORD (N): 3 LØSNINGER I ØYEHØYDE")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#a7f3d0">{esc("1) Arkitektens inngangstak   •   2) HYBRID: Arkitektens åpne fasade + 32,7° nord-tak på 3 søyler   •   3) Innebygd 32,7° nord-overbygg (bod + portal)")}</text>',
    ]
    cards = [
        (els_ark, "1. ARKITEKT (Fasader bolig 300)", "Lite inngangstak • Åpen kjellertrapp • 0 m nord-tilbygg", "#0284c7", 36),
        (els_hyb, "2. HYBRID — Åpent 32,7° tak på 3 søyler", "Tørr kjellertrapp + 1.etg vindu + Kott/Loft Nord • Ingen bodvegg!", "#059669", 1080),
        (els_cur, "3. LUKKET NORD-OVERBYGG (32,7°)", "3,40 m innebygd bod/kjeller + 2,55 m portal + Kott/Loft Nord", "#7c3aed", 2124),
    ]
    for idx, (els, t1, t2, accent, tx) in enumerate(cards):
        cid = f"clip_n3_{idx}"
        svg.append(f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{pw}" height="{ph}" rx="10"/></clipPath></defs>')
        svg.append(f'<rect x="{tx}" y="132" width="{pw}" height="{ph + 150}" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="12"/>')
        svg.append(f'<rect x="{tx}" y="132" width="{pw}" height="74" fill="#0f172a" rx="12"/>')
        svg.append(f'<rect x="{tx}" y="190" width="{pw}" height="16" fill="#0f172a"/>')
        svg.append(f'<rect x="{tx}" y="202" width="{pw}" height="4" fill="{accent}"/>')
        svg.append(f'<text x="{tx + 20}" y="166" font-size="20" font-weight="800" fill="#ffffff">{esc(t1)}</text>')
        svg.append(f'<text x="{tx + 20}" y="192" font-size="14" font-weight="500" fill="#cbd5e1">{esc(t2)}</text>')
        svg.append(f'<g transform="translate({tx}, 212)"><g clip-path="url(#{cid})">')
        svg.append(f'<rect width="{pw}" height="{ph}" fill="#e0f2fe"/>')
        svg.append(f'<g transform="scale({s:.5f})">')
        svg.extend(els)
        svg.append('</g></g></g>')
    svg.append("</svg>")
    out_cmp = os.path.join(OUT_DIR, "sammenligning_3d_adkomst_nord.svg")
    with open(out_cmp, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_cmp}")

    for s_path, w in [(out_hyb, 2200), (out_cmp, 2800)]:
        p_path = s_path.replace(".svg", ".png")
        subprocess.run(
            ["/usr/bin/inkscape", "--export-type=png", f"--export-width={w}", f"--export-filename={p_path}", s_path],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        print(f"Exported {p_path}")


if __name__ == "__main__":
    main()
