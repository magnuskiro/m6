#!/usr/bin/env python3
"""Eye-level 3D North Arrival perspective matching arkitektens Fasader bolig 300 (KB 2026-04):
- NO enclosed north overbygg/bod
- Small open gable entrance canopy (2,60 × 1,80 m, 32,7° parallel roof, 2 white columns)
- Open exterior basement stair on east side with white vertical picket railing
- Main north gable windows matching Fasader bolig 300 (1F/2F east 120×140, 2F center 60×140, 2F west 120×140, attic 120×110)
- Locked ALT B 2-story enclosed west wing on right for exact apples-to-apples comparison!

Outputs:
  - assets/images/drawings/perspektiv_3d_nord_arkitekt.{svg,png}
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


def build_north_architect_view(W=1400, H=900):
    # Exact same eye-level North arrival camera as perspektiv_3d_konsolidering_nord
    cam = Camera3D(pos=(420.0, 4150.0, 200.0), target=(370.0, 1166.0, 390.0), fov_deg=36.0, cx=W / 2.0, cy=H * 0.54, width=W)
    sc = Scene3D(cam)
    sc.sun = (-0.52, 0.65, 0.55)

    g3.add_ground_and_terraces(sc)
    g3.add_main_roof(sc, "n")
    g3.add_west_wing_and_veranda(sc, "n")
    g3.add_chimney(sc, "n", layer=1)

    L = g3.L_MAIN
    Wm = g3.W_MAIN
    rx = g3.RIDGE_X
    ze = g3.Z_EAVES
    zr = g3.Z_RIDGE_MAIN

    # 1) Full clean 2-story North Gable wall (Y = 1166, X = 0..866)
    sc.add_poly([(0, L, 0), (Wm, L, 0), (Wm, L, 40), (0, L, 40)], "#64748b", stroke="#334155", sw=1.4, layer=2)
    sc.add_poly([(0, L, 40), (Wm, L, 40), (Wm, L, ze), (rx, L, zr), (0, L, ze)],
                "#ffffff", stroke="#1e293b", sw=2.0, layer=2)
    for sz in range(68, int(ze) - 6, 28):
        sc.add_line((0, L + 0.5, sz), (Wm, L + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=2, depth_bias=-2.0, opacity=0.65)
    for sz in range(int(ze) + 26, int(zr) - 10, 26):
        frac = (sz - ze) / (zr - ze)
        hw = (Wm / 2.0) * (1.0 - frac) - 6
        if hw > 14:
            sc.add_line((rx - hw, L + 0.5, sz), (rx + hw, L + 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=2, depth_bias=-2.0, opacity=0.65)
    # Crisp dark main gable bargeboards
    sc.add_line((-g3.OV, L + g3.OV, g3.Z_OV), (rx, L + g3.OV, zr), stroke="#0f172a", sw=5.0, layer=2.6)
    sc.add_line((Wm + g3.OV, L + g3.OV, g3.Z_OV), (rx, L + g3.OV, zr), stroke="#0f172a", sw=5.0, layer=2.6)

    # 2) Architect's North Gable windows (Fasader bolig 300):
    #    - East column (left): 1F 120×140 + 2F 120×140 (X = 636..756)
    #    - Center 2F: narrow 60×140 (X = 403..463)
    #    - West column (right): 2F 120×140 (X = 130..250)
    #    - Attic gable centered: 120×110 (X = 373..493)
    g3.add_kors_north(sc, L, 636, 756, 130, 270, single=False, layer=3)
    g3.add_kors_north(sc, L, 636, 756, 410, 550, single=False, layer=3)
    g3.add_kors_north(sc, L, 403, 463, 410, 550, single=True, layer=3)
    g3.add_kors_north(sc, L, 130, 250, 410, 550, single=False, layer=3)
    g3.add_kors_north(sc, L, 373, 493, 658, 768, single=False, layer=3)

    # 3) Open exterior basement stair on EAST side (left, X = 560..866, Y = 1166..1290) w/ white picket railing!
    y_st = L + 124.0
    sc.add_poly([(560, L, 0), (Wm, L, 0), (Wm, y_st, 0), (560, y_st, 0)], "#475569", stroke="#334155", sw=1.1, layer=3)
    sc.add_poly([(560, y_st, 0), (Wm, y_st, 0), (Wm, y_st, 42), (560, y_st, 42)], "#64748b", stroke="#334155", sw=1.3, layer=3.5)
    sc.add_poly([(Wm, L, 0), (Wm, y_st, 0), (Wm, y_st, 42), (Wm, L, 42)], "#475569", stroke="#334155", sw=1.2, layer=3.5)
    g3.add_picket_segment(sc, (566, y_st - 4), (Wm - 4, y_st - 4), 42.0, 96.0, step=16.0, layer=4.2)
    g3.add_picket_segment(sc, (Wm - 4, L + 4), (Wm - 4, y_st - 4), 42.0, 96.0, step=16.0, layer=4.2)

    # 4) Architect's small open entrance canopy (X = 275..545 = 2,70 m wide, Y = 1166..1346 = 1,80 m deep, 32,7° gable!)
    cx1, cx2 = 275.0, 545.0
    cm = (cx1 + cx2) / 2.0  # 410 cm
    cy_n = L + 180.0
    cz_e = 282.0
    cz_r = cz_e + ((cx2 - cx1) / 2.0) * g3.T_MAIN  # ~369 cm (cleanly below 2F windows at Z=410!)
    ov_s, ov_f = 28.0, 32.0
    cz_ov = cz_e - ov_s * g3.T_MAIN

    # Entrance door + glass sidelight + small side window under canopy
    g3.add_entry_door_north(sc, L, 320.0, 356.0, 456.0, 42.0, 264.0, layer=3.2)
    # Stone porch slab & step
    sc.add_poly([(cx1, L, 22), (cx2, L, 22), (cx2, cy_n, 22), (cx1, cy_n, 22)], "#cbd5e1", stroke="#475569", sw=1.3, layer=3.4)
    sc.add_poly([(cx1, cy_n, 0), (cx2, cy_n, 0), (cx2, cy_n, 22), (cx1, cy_n, 22)], "#64748b", stroke="#334155", sw=1.2, layer=3.6)
    sc.add_poly([(cx1 - 12, cy_n + 26, 0), (cx2 + 12, cy_n + 26, 0), (cx2 + 12, cy_n + 26, 11), (cx1 - 12, cy_n + 26, 11)],
                "#94a3b8", stroke="#334155", sw=1.1, layer=3.7)
    # Two crisp white square columns + horizontal header beam
    g3.add_column(sc, cx1 + 8, cy_n - 8, 22.0, cz_e, w=15.0, layer=5)
    g3.add_column(sc, cx2 - 8, cy_n - 8, 22.0, cz_e, w=15.0, layer=5)
    sc.add_poly([(cx1, cy_n, cz_e - 14), (cx2, cy_n, cz_e - 14), (cx2, cy_n, cz_e), (cx1, cy_n, cz_e)],
                "#ffffff", stroke="#1e293b", sw=1.4, layer=5.2)
    # Canopy 32,7° gable roof slopes + white gable triangle + dark bargeboards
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

    title = "ADKOMST NORD (N) — Arkitektens løsning (Fasader bolig 300: inngangstak + åpen kjellernedgang, uten nord-tilbygg)"
    return sc.render(), title


def main():
    W, H = 1400, 900
    els_ark, title_ark = build_north_architect_view(W, H)
    out_single = os.path.join(OUT_DIR, "perspektiv_3d_nord_arkitekt.svg")
    g3.save_single(out_single, W, H, els_ark, title_ark)

    # Also build side-by-side comparison with current locked north overbygg
    els_cur, title_cur = g3.build_view("n", W, H)
    CW, CH = 2880, 1060
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="106" fill="#0f172a"/>',
        f'<rect x="0" y="100" width="{CW}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="46" font-size="33" font-weight="800" fill="#ffffff">{esc("SAMMENLIGNING — ADKOMST NORD (N) I ØYEHØYDE")}</text>',
        f'<text x="48" y="83" font-size="18" font-weight="500" fill="#bae6fd">{esc("Venstre: Arkitektens løsning (Fasader bolig 300 — inngangstak + åpen kjellernedgang)  vs.  Høyre: Innebygd 32,7° nord-overbygg (bod/kjeller + 2,55 m portal)")}</text>',
    ]
    for idx, (els, title, tx) in enumerate([
        (els_ark, "ARKITEKT (Fasader bolig 300) — Lite inngangstak + åpen kjellernedgang (0 m nord-tilbygg)", 28),
        (els_cur, "KONSOLIDERING (ALT B) — 5,95×2,10 m nord-overbygg (32,7° • innebygd kjeller/bod + 2,55 m portal)", 1452),
    ]):
        cid = f"clip_ncmp_{idx}"
        svg.append(f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, 128)"><g clip-path="url(#{cid})">')
        svg.append(f'<rect width="{W}" height="{H}" fill="#e0f2fe"/>')
        svg.extend(els)
        svg.append(f'<rect x="0" y="0" width="{W}" height="46" fill="#0f172a" opacity="0.88"/>')
        svg.append(f'<text x="20" y="30" font-size="17.5" font-weight="800" fill="#ffffff">{esc(title)}</text>')
        svg.append(f'</g><rect width="{W}" height="{H}" fill="none" stroke="#94a3b8" stroke-width="2" rx="10"/></g>')
    svg.append("</svg>")
    out_cmp = os.path.join(OUT_DIR, "sammenligning_3d_adkomst_nord.svg")
    with open(out_cmp, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_cmp}")

    for s_path, w in [(out_single, 2200), (out_cmp, 2600)]:
        p_path = s_path.replace(".svg", ".png")
        subprocess.run(
            ["/usr/bin/inkscape", "--export-type=png", f"--export-width={w}", f"--export-filename={p_path}", s_path],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        print(f"Exported {p_path}")


if __name__ == "__main__":
    main()
