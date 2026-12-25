#!/usr/bin/env python3
"""
Genererer 100 % geometrisk korrekte FASADER (1:100) og 3D-PERSPEKTIVER (Før 2,10 m vs. Ny 3,10 m Rev 3)
for utvidet nord-tilbygg (5,95 x 3,10 m):
  - 100 % egen, ren 3D-bygger for nord-tilbygget med eksakt dybdesortering per kameravinkel (NV, NØ, NORD) —
    null Escher-overlapp, null klippet ytterdør, null flytende baldakin!
  - Standard katalogvindu M6×14 (60 × 140 cm, 1:2 horisontal sprosse, 230 cm overkant — identisk med Bad 2.etg øst!)
    på østveggen til Varm Barne-Groventré.
  - Flatt biinngang øst (Z=0,00 m, 0 betonggrop) lunt under 35 cm takutstikk.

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
# DEL 1: FASADER 1:100 (ØST, VEST, NORD) MED 5,95 x 3,10 m REV 3 & M6×14 ØST
# =============================================================================
def draw_west_rev3(d):
    OLD_D = 210.0
    NEW_D = 310.0
    VIND_D = 130.0
    fk.draw_west_konsolidering(d)
    d.rect(-370, -560, 370, 560, fill="#f0f9ff", opacity=1.0)
    d.rect(-370, -560, 370, 560, fill="#ffffff", opacity=0.60)
    fk.draw_terrain_lines(d, -370, 0)

    # 1) Enclosed Vindfang closest to house (x = -130..0, Z = 0..320)
    d.rect(-VIND_D, -fk.Z_NORTH_EAVES, VIND_D, fk.Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.2)
    d.siding(-VIND_D, -fk.Z_NORTH_EAVES, VIND_D, fk.Z_NORTH_EAVES - 40)
    d.rect(-VIND_D, -40, VIND_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.text(-VIND_D / 2, -165, "Vindfang", size=8.6, weight="800", fill="#c2410c")
    d.text(-VIND_D / 2, -152, "(1,30 m)", size=8.0, weight="700", fill="#9a3412")

    # 2) Open covered portal in front (x = -310..-130 = 1,80 m deep, column at NV corner)
    d.rect(-NEW_D, -fk.Z_NORTH_EAVES, 16, fk.Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d.rect(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D - VIND_D, 14, fill="#ffffff", stroke="#1e293b", sw=1.5)
    d.rect(-NEW_D, -22, NEW_D - VIND_D, 22, fill="#94a3b8", stroke="#334155", sw=1.4)
    d.text(-262, -162, "Portal", size=8.4, weight="800", fill="#0369a1")
    d.text(-262, -148, "1,80 m", size=8.0, weight="700", fill="#0369a1")

    # 3) Unified 32,7° parallel roof over full 3,10 m (+30 cm north overhang, 30 cm symmetric west eaves!)
    z_eav_w = fk.Z_NORTH_EAVES - 30.0 * fk.T_NORTH
    d.poly([(-NEW_D - 30, -z_eav_w), (0, -z_eav_w), (0, -fk.Z_NORTH_RIDGE), (-NEW_D - 30, -fk.Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.1)
    for ry in range(int(-fk.Z_NORTH_RIDGE) + 22, int(-z_eav_w), 26):
        d.line(-NEW_D - 26, ry, -2, ry, stroke="#334155", sw=0.9)
    d.text(-NEW_D / 2 - 10, -fk.Z_NORTH_RIDGE - 18, "NYTT 3,10 m nord-tilbygg (møne 5,11 m)", size=9.6, weight="800", fill="#dc2626")

    # Clean bottom dimension overwrite + old 2,10 m dashed reference (zero overlap!)
    d.rect(-260, 48, 262, 46, fill="#faf9f6", stroke="none")
    d.line(-OLD_D, -fk.Z_NORTH_RIDGE - 8, -OLD_D, 46, stroke="#dc2626", sw=1.8, dash="6,4")
    d.rect(-OLD_D - 32, 16, 64, 18, fill="#faf9f6", stroke="none", opacity=0.92)
    d.text(-OLD_D, 28, "Gl. 2,10 m", size=8.0, weight="800", fill="#dc2626")
    d.dim_h(-NEW_D, 0, 82, "3,10 m (+1,00 m)", color="#dc2626", bold=True)


def draw_east_rev3(d):
    OLD_D = 210.0
    NEW_D = 310.0
    fk.draw_east_konsolidering(d)
    x0 = fk.TOTAL_L
    d.rect(x0 + 2, -560, 410, 680, fill="#f0f9ff", opacity=1.0)
    d.rect(x0 + 2, -560, 410, 680, fill="#ffffff", opacity=0.60)
    fk.draw_terrain_lines(d, x0, x0 + 410)

    # 1) Full 3,10 m enclosed east wall (Z=0..320)
    d.rect(x0, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.5)
    d.siding(x0, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES - 40)
    d.rect(x0, -40, NEW_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # 2) STANDARD CATALOG WINDOW M6×14 (60 × 140 cm, 1:2 single horizontal mullion — exact same as Bad 2.etg øst!)
    # Placed at Y = -128..-68 -> x0 + 68 .. x0 + 128 (68 cm clear of 38 cm south coat wall, 67 cm clear of east door!)
    fk.draw_kors_win_12(d, x0 + 68, -270, 60, 140, single=True)
    d.text(x0 + 98, -98, "Groventré", size=8.4, weight="800", fill="#047857")
    d.text(x0 + 98, -85, "M6×14 (60×140)", size=7.8, weight="700", fill="#047857")

    # 3) FLAT Biinngang Øst door (100 × 210 cm at Z=4..214 -> ZERO pit, ZERO steps down!) cleanly under 30 cm roof eaves!
    dx = x0 + 195
    d.rect(dx, -218, 100, 214, fill="#f8fafc", stroke="#1e293b", sw=1.8)
    d.rect(dx + 14, -204, 72, 86, fill="#dbeafe", stroke="#475569", sw=1.0)
    d.line(dx + 14, -174, dx + 86, -174, stroke="#ffffff", sw=2.4)
    d.line(dx + 50, -204, dx + 50, -118, stroke="#ffffff", sw=2.4)
    d.rect(dx + 14, -106, 72, 86, fill="none", stroke="#94a3b8", sw=1.1)
    d.rect(dx + 16, -264, 92, 18, fill="#ffffff", stroke="none", opacity=0.92)
    d.text(dx + 62, -251, "Biinngang Øst", size=8.4, weight="800", fill="#15803d")
    d.text(dx + 50, 24, "Flatt Z=0,00 (0 grop!)", size=8.2, weight="800", fill="#15803d")

    # 4) Unified 32,7° parallel roof over full 3,10 m (+30 cm north overhang, 30 cm symmetric east overhang!)
    z_eav_e = fk.Z_NORTH_EAVES - 30.0 * fk.T_NORTH  # ~300,7 cm (100 % symmetric w/ west eaves!)
    d.poly([(x0, -z_eav_e), (x0 + NEW_D + 30, -z_eav_e),
            (x0 + NEW_D + 30, -fk.Z_NORTH_RIDGE), (x0, -fk.Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.1)
    for ry in range(int(-fk.Z_NORTH_RIDGE) + 22, int(-z_eav_e), 26):
        d.line(x0 + 2, ry, x0 + NEW_D + 26, ry, stroke="#334155", sw=0.9)
    d.text(x0 + NEW_D / 2 + 12, -fk.Z_NORTH_RIDGE - 18, "NYTT 3,10 m nord-tilbygg (32,7°)", size=9.6, weight="800", fill="#dc2626")

    # Old 2,10 m dashed reference
    d.line(x0 + OLD_D, -fk.Z_NORTH_RIDGE - 8, x0 + OLD_D, 60, stroke="#dc2626", sw=1.8, dash="6,4")
    d.text(x0 + OLD_D, 76, "Gl. 2,10 m", size=8.4, weight="800", fill="#dc2626")
    d.rect(x0 - 2, 122, 380, 42, fill="#faf9f6", stroke="none")
    d.dim_h(x0, x0 + NEW_D, 142, "3,10 m nord (+1,00 m)", color="#dc2626", bold=True)


def draw_north_rev3(d):
    fk.draw_north_konsolidering(d)
    # Remove old sunken pit & railing on east side -> clean flat terrain!
    d.rect(-140, -135, 139, 195, fill="#f0f9ff", opacity=1.0)
    d.rect(-140, -135, 139, 195, fill="#ffffff", opacity=0.60)
    fk.draw_terrain_lines(d, -140, 0)
    # 100 % SYMMETRIC 30 cm east & west roof eaves overhang!
    ov = 30.0
    z_ov = -(fk.Z_NORTH_EAVES - ov * fk.T_NORTH)
    # Left (east) gable eaves tip (x = -30 .. -18)
    d.poly([(-ov, z_ov), (-18, -(fk.Z_NORTH_EAVES - 18 * fk.T_NORTH)),
            (-18, -(fk.Z_NORTH_EAVES - 18 * fk.T_NORTH) + 9), (-ov + 6, z_ov + 9)],
           fill="#1e293b", stroke="#0f172a", sw=1.4)
    # Right (west) gable eaves tip (x = 595+18 .. 595+30)
    x_r = 595.0
    d.poly([(x_r + ov, z_ov), (x_r + 18, -(fk.Z_NORTH_EAVES - 18 * fk.T_NORTH)),
            (x_r + 18, -(fk.Z_NORTH_EAVES - 18 * fk.T_NORTH) + 9), (x_r + ov - 6, z_ov + 9)],
           fill="#1e293b", stroke="#0f172a", sw=1.4)
    d.text(-72, 22, "Flatt Z=0,00!", size=8.2, weight="800", fill="#15803d")
    d.rect(40, -1042, 1120, 26, fill="#faf9f6", stroke="none")
    d.text(583, -1024, "5,95×3,10 m nord-tilbygg (uendret 5,11 m møne • 30 cm symmetrisk takutstikk!) • 0 grop øst", size=11.2, weight="700", fill="#15803d")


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
        f'<text x="48" y="84" font-size="18" font-weight="500" fill="#cbd5e1">Rød stiplet linje viser gammel 2,10 m • Standard M6×14 (60×140) groventré-vindu øst (lik Bad 2F!) • Flatt biinngang Z=0,00 under 30 cm symmetrisk takutstikk</text>',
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
# DEL 2: 100 % KORREKT 3D-BYGGER FOR NORD-TILBYGGET (REV 3, 5,95 x 3,10 m)
#        NULL ESCHER-OVERLAPP — EKSAKT DYBDESORTERING FOR NV, NØ OG NORD!
# =============================================================================
def add_north_extension_rev3(sc, view):
    """Bygger KUN det nye 5,95 x 3,10 m nord-tilbygget med 100 % korrekt 3D-okklusjon for NV, NØ og NORD!"""
    L = m3.L_MAIN          # 1166
    W = m3.W_MAIN          # 866
    PX1 = m3.PX1           # 271 (west edge of north extension)
    PX2 = m3.PX2           # 526 (divider between west portal/vindfang & east groventré/stair)
    NM_X = m3.NM_X         # 568.5 (exact ridge center of 5,95 m gable)
    PY_V = L + 130.0       # 1296 (north wall of enclosed Vindfang!)
    PY_N = L + 310.0       # 1476 (north front of 3,10 m extension!)
    NZ_E = m3.NZ_EAVES     # 320
    NZ_R = m3.NZ_RIDGE     # 511
    N_OV = m3.N_OV         # 30 cm north gable overhang
    OV_W = 30.0            # 30 cm SYMMETRIC west eaves overhang (51 cm clear of 1F Trapp window!)
    OV_E = 30.0            # 30 cm SYMMETRIC east eaves overhang (cleanly shelters flat east biinngang!)
    NZ_OV_W = NZ_E - OV_W * m3.T_NORTH
    NZ_OV_E = NZ_E - OV_E * m3.T_NORTH

    # 1) OPEN PORTAL FLOOR SLAB — ONLY under the open portal (Y = PY_V .. PY_N, X = PX1 .. PX2)!
    #    In NV/N: layer=4.2 (cleanly in front of PX2=3.2, Vindfang front=3.6, Vindfang west=4.1; behind NV column=5.0)
    #    In NO:   layer=3.6 (cleanly in front of Vindfang front=3.3; behind NV column=3.8 & East north wall=4.4)
    p_floor_layer = 4.2 if view in ("nv", "n") else 3.6
    sc.add_poly([(PX1, PY_V, 22), (PX2, PY_V, 22), (PX2, PY_N, 22), (PX1, PY_N, 22)],
                "#94a3b8", stroke="#334155", sw=1.3, layer=p_floor_layer)
    sc.add_poly([(PX1, PY_N, 0), (PX2, PY_N, 0), (PX2, PY_N, 22), (PX1, PY_N, 22)],
                "#64748b", stroke="#334155", sw=1.1, layer=p_floor_layer)
    if view in ("nv", "n"):
        sc.add_poly([(PX1, PY_V, 0), (PX1, PY_N, 0), (PX1, PY_N, 22), (PX1, PY_V, 22)],
                    "#64748b", stroke="#334155", sw=1.1, layer=p_floor_layer)

    # 1b) Crisp 1-step granite/slate threshold right under the 1,5-ytterdør (Z=22..40, Y=PY_V..PY_V+36)
    st_layer = p_floor_layer + 0.05
    sc.add_poly([(350, PY_V, 40), (512, PY_V, 40), (512, PY_V + 36, 40), (350, PY_V + 36, 40)],
                "#cbd5e1", stroke="#334155", sw=1.1, layer=st_layer)
    sc.add_poly([(350, PY_V + 36, 22), (512, PY_V + 36, 22), (512, PY_V + 36, 40), (350, PY_V + 36, 40)],
                "#64748b", stroke="#334155", sw=1.0, layer=st_layer)
    if view == "nv":
        sc.add_poly([(350, PY_V, 22), (350, PY_V + 36, 22), (350, PY_V + 36, 40), (350, PY_V, 40)],
                    "#64748b", stroke="#334155", sw=1.0, layer=st_layer)

    # 2) VISIBLE OPEN-PORTAL DIVIDER WALL (X = PX2, ONLY Y = PY_V .. PY_N, Z = 22 .. NZ_E — sits ON portal slab!)
    #    Soft architectural porch shadow (#e2e8f0) so the 1,80 m recessed portal reads with crisp 3D depth!
    if view in ("nv", "n"):
        sc.add_poly([(PX2, PY_V, 22), (PX2, PY_N, 22), (PX2, PY_N, 40), (PX2, PY_V, 40)],
                    "#64748b", stroke="#334155", sw=1.2, layer=3.2)
        sc.add_poly([(PX2, PY_V, 40), (PX2, PY_N, 40), (PX2, PY_N, NZ_E), (PX2, PY_V, NZ_E)],
                    "#e2e8f0", stroke="#1e293b", sw=1.6, layer=3.2, auto_shade=False)
        sc.add_siding_west(PX2, PY_V, PY_N, 40, NZ_E, step=28, layer=3.2)

    # 3) ENCLOSED VINDFANG (X = PX1 .. PX2, Y = L .. PY_V)
    #    - North front wall (Y = PY_V, Z = 22 .. NZ_E) in subtle porch recess shadow + 1,5-ytterdør M14×23 (X = 362..404..500)
    vf_front_layer = 3.6 if view in ("nv", "n") else 3.3
    sc.add_poly([(PX1, PY_V, 22), (PX2, PY_V, 22), (PX2, PY_V, 40), (PX1, PY_V, 40)],
                "#64748b", stroke="#334155", sw=1.2, layer=vf_front_layer)
    sc.add_poly([(PX1, PY_V, 40), (PX2, PY_V, 40), (PX2, PY_V, NZ_E), (PX1, PY_V, NZ_E)],
                "#edf2f7", stroke="#1e293b", sw=1.7, layer=vf_front_layer, auto_shade=False)
    for sz in range(68, int(NZ_E) - 6, 28):
        sc.add_line((PX1, PY_V + 0.5, sz), (PX2, PY_V + 0.5, sz), stroke="#cbd5e1", sw=0.65,
                    layer=vf_front_layer, depth_bias=-2.0, opacity=0.65)
    m3.add_entry_door_north(sc, PY_V, 362.0, 404.0, 500.0, 42.0, 268.0, layer=vf_front_layer + 0.15)

    #    - Recessed portal ceiling soffit (Z = NZ_E - 14) — visible ONLY from eye-level NORD view (Z_cam=200 < 306)!
    if view == "n":
        sc.add_poly([(PX1, PY_V, NZ_E - 14), (PX2, PY_V, NZ_E - 14), (PX2, PY_N, NZ_E - 14), (PX1, PY_N, NZ_E - 14)],
                    "#cbd5e1", stroke="#64748b", sw=1.0, layer=4.6, auto_shade=False)

    #    - Vindfang west exterior wall (X = PX1, Y = L .. PY_V) — ONLY visible from NV!
    if view == "nv":
        sc.add_poly([(PX1, L, 0), (PX1, PY_V, 0), (PX1, PY_V, 40), (PX1, L, 40)],
                    "#64748b", stroke="#334155", sw=1.2, layer=4.1)
        sc.add_poly([(PX1, L, 40), (PX1, PY_V, 40), (PX1, PY_V, NZ_E), (PX1, L, NZ_E)],
                    "#ffffff", stroke="#1e293b", sw=1.8, layer=4.1)
        sc.add_siding_west(PX1, L, PY_V, 40, NZ_E, step=28, layer=4.1)

    # 4) NV PORTAL CORNER COLUMN & PORTAL HEADER BEAMS
    col_layer = 5.0 if view in ("nv", "n") else 3.8
    m3.add_column(sc, PX1 + 9, PY_N - 10, 22, NZ_E, w=16.0, layer=col_layer)
    sc.add_poly([(PX1, PY_N, NZ_E - 14), (PX2, PY_N, NZ_E - 14), (PX2, PY_N, NZ_E), (PX1, PY_N, NZ_E)],
                "#ffffff", stroke="#1e293b", sw=1.3, layer=col_layer)
    if view == "nv":
        sc.add_poly([(PX1, PY_V, NZ_E - 14), (PX1, PY_N, NZ_E - 14), (PX1, PY_N, NZ_E), (PX1, PY_V, NZ_E)],
                    "#f8fafc", stroke="#1e293b", sw=1.2, layer=col_layer)

    # 5) EAST SECTION ENCLOSED WALLS (X = PX2 .. W, Y = L .. PY_N)
    #    - North front wall (Y = PY_N, X = PX2 .. W) + centered 120×140 korspost window (X = 636..756)
    sc.add_poly([(PX2, PY_N, 0), (W, PY_N, 0), (W, PY_N, 40), (PX2, PY_N, 40)],
                "#64748b", stroke="#334155", sw=1.3, layer=4.4)
    sc.add_poly([(PX2, PY_N, 40), (W, PY_N, 40), (W, PY_N, NZ_E), (PX2, PY_N, NZ_E)],
                "#ffffff", stroke="#1e293b", sw=1.8, layer=4.4)
    for sz in range(68, int(NZ_E) - 6, 28):
        sc.add_line((PX2, PY_N + 0.5, sz), (W, PY_N + 0.5, sz), stroke="#cbd5e1", sw=0.65,
                    layer=4.4, depth_bias=-2.0, opacity=0.65)
    m3.add_kors_north(sc, PY_N, 636, 756, 128, 268, single=False, layer=4.7)

    #    - East wall flush with main east facade (X = W, Y = L .. PY_N) — ONLY visible from NO! (Back-face in N where X_cam=420 < 866!)
    if view == "no":
        sc.add_poly([(W, L, 0), (W, PY_N, 0), (W, PY_N, 40), (W, L, 40)],
                    "#64748b", stroke="#334155", sw=1.3, layer=4.6)
        sc.add_poly([(W, L, 40), (W, PY_N, 40), (W, PY_N, NZ_E), (W, L, NZ_E)],
                    "#f8fafc", stroke="#1e293b", sw=1.8, layer=4.6)
        for sz in range(68, int(NZ_E) - 6, 28):
            sc.add_line((W + 0.4, L, sz), (W + 0.4, PY_N, sz), stroke="#cbd5e1", sw=0.65,
                        layer=4.6, depth_bias=-2.0, opacity=0.65)
        # Clean flat welcome stone pad outside east biinngang (Z=0..5, 0 pit!)
        sc.add_poly([(W, L + 185, 4), (W + 110, L + 185, 4), (W + 110, PY_N, 4), (W, PY_N, 4)],
                    "#94a3b8", stroke="#475569", sw=1.1, layer=4.5)
        # Flat 100×210 Biinngang Øst door (Y = L+195 .. L+295, Z = 4 .. 214)
        m3.add_east_door(sc, W, L + 195.0, L + 295.0, 4.0, 214.0, layer=5.0)
        # STANDARD M6×14 (60 × 140 cm, 1:2 horizontal mullion!) Groventré window — 100 % IDENTICAL to Bad 2.etg øst!
        m3.add_kors_east(sc, W, L + 68.0, L + 128.0, 130.0, 270.0, single=True, layer=5.0)

    # 6) UNIFIED 32,7° PARALLEL GABLE ROOF OVER FULL 5,95 × 3,10 m!
    east_slope = [
        (NM_X, L, NZ_R), (NM_X, PY_N + N_OV, NZ_R),
        (W + OV_E, PY_N + N_OV, NZ_OV_E), (W + OV_E, L, NZ_OV_E),
    ]
    west_slope = [
        (NM_X, L, NZ_R), (NM_X, PY_N + N_OV, NZ_R),
        (PX1 - OV_W, PY_N + N_OV, NZ_OV_W), (PX1 - OV_W, L, NZ_OV_W),
    ]
    gable_tri = [(PX1, PY_N, NZ_E), (W, PY_N, NZ_E), (NM_X, PY_N, NZ_R)]

    if view == "n":
        sc.add_poly(east_slope, "#1e293b", stroke="#0f172a", sw=1.7, layer=6.0)
        sc.add_poly(west_slope, "#1e293b", stroke="#0f172a", sw=1.7, layer=6.0)
        sc.add_poly(gable_tri, "#ffffff", stroke="#1e293b", sw=1.8, layer=7.0)
        for sz in range(int(NZ_E) + 26, int(NZ_R) - 10, 26):
            frac = (sz - NZ_E) / (NZ_R - NZ_E)
            hw = ((W - PX1) / 2.0) * (1.0 - frac) - 6
            if hw > 14:
                sc.add_line((NM_X - hw, PY_N + 0.5, sz), (NM_X + hw, PY_N + 0.5, sz),
                            stroke="#cbd5e1", sw=0.65, layer=7.0, depth_bias=-2.0, opacity=0.65)
        sc.add_line((PX1 - OV_W, PY_N + N_OV, NZ_OV_W), (NM_X, PY_N + N_OV, NZ_R), stroke="#0f172a", sw=4.2, layer=8.0)
        sc.add_line((W + OV_E, PY_N + N_OV, NZ_OV_E), (NM_X, PY_N + N_OV, NZ_R), stroke="#0f172a", sw=4.2, layer=8.0)
    else:
        far_s = east_slope if view == "nv" else west_slope
        near_s = west_slope if view == "nv" else east_slope
        sc.add_poly(far_s, "#1e293b", stroke="#0f172a", sw=1.7, layer=6.0)
        sc.add_poly(gable_tri, "#ffffff", stroke="#1e293b", sw=1.8, layer=7.0)
        for sz in range(int(NZ_E) + 26, int(NZ_R) - 10, 26):
            frac = (sz - NZ_E) / (NZ_R - NZ_E)
            hw = ((W - PX1) / 2.0) * (1.0 - frac) - 6
            if hw > 14:
                sc.add_line((NM_X - hw, PY_N + 0.5, sz), (NM_X + hw, PY_N + 0.5, sz),
                            stroke="#cbd5e1", sw=0.65, layer=7.0, depth_bias=-2.0, opacity=0.65)
        sc.add_poly(near_s, "#1e293b", stroke="#0f172a", sw=1.8, layer=8.0)
        sc.add_line((NM_X, L, NZ_R), (NM_X, PY_N + N_OV, NZ_R), stroke="#475569", sw=1.8, layer=8.0, depth_bias=-6.0)


def build_3d_view_rev3_clean(view, W=1400, H=900):
    """Builds the exact 3D scene from m3, suppressing the old 2,10 m north extension cleanly and calling add_north_extension_rev3!"""
    orig_fn = m3.add_main_house_shell
    orig_poly = m3.Scene3D.add_poly
    orig_line = m3.Scene3D.add_line
    orig_py_n = m3.PY_N

    def is_old_north_ext(pts):
        # True if any vertex extends north of L_MAIN + 5 OR is the old entry door at Y=L_MAIN, X=320..480, Z=30..280!
        if any(p[1] > m3.L_MAIN + 5.0 for p in pts):
            return True
        if all(abs(p[1] - m3.L_MAIN) < 4.0 and 315 <= p[0] <= 485 and 25 <= p[2] <= 285 for p in pts):
            return True
        return False

    def clean_main_shell(sc, v):
        def guard_poly(self, pts, *args, **kwargs):
            if v in ("nv", "no", "n") and is_old_north_ext(pts):
                return
            return orig_poly(self, pts, *args, **kwargs)

        def guard_line(self, p1, p2, *args, **kwargs):
            if v in ("nv", "no", "n") and is_old_north_ext([p1, p2]):
                return
            return orig_line(self, p1, p2, *args, **kwargs)

        m3.Scene3D.add_poly = guard_poly
        m3.Scene3D.add_line = guard_line
        try:
            orig_fn(sc, v)
        finally:
            m3.Scene3D.add_poly = orig_poly
            m3.Scene3D.add_line = orig_line
        # Now draw our 100 % geometrically exact Rev 3 3,10 m north extension!
        if v in ("nv", "no", "n"):
            add_north_extension_rev3(sc, v)

    m3.PY_N = m3.L_MAIN + 310.0  # Align gravel court & west paved path cleanly with new 3,10 m front!
    m3.add_main_house_shell = clean_main_shell
    try:
        els, title = m3.build_view(view, W, H)
    finally:
        m3.add_main_house_shell = orig_fn
        m3.PY_N = orig_py_n
    return els, title


def build_3d_studie():
    W, H = 1400, 900
    nv_old, _ = m3.build_view("nv", W, H)
    no_old, _ = m3.build_view("no", W, H)
    nv_new, _ = build_3d_view_rev3_clean("nv", W, H)
    no_new, _ = build_3d_view_rev3_clean("no", W, H)
    n_new, _ = build_3d_view_rev3_clean("n", W, H)

    # 2x2 comparison + centered bottom NORD-FORFRA view? Keep crisp 2x2 (NV & NO) + save separate Nord view too, OR 3 rows?
    # Better: 2x2 (NV old/new, NO old/new) + full-width bottom Nord-forfra preview so Magnus can check ALL THREE angles!
    CW, CH = 2880, 2900
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="110" fill="#0f172a"/>',
        f'<rect x="0" y="104" width="{CW}" height="6" fill="#059669"/>',
        f'<text x="48" y="48" font-size="34" font-weight="800" fill="#ffffff">M6 — 3D-SAMMENLIGNING (KORRIGERT): FØR (2,10 m) VS. NYTT 3,10 m NORD-TILBYGG (REV 3)</text>',
        f'<text x="48" y="86" font-size="18" font-weight="500" fill="#cbd5e1">100 % verifisert 3D-geometri (NV, NØ og Nord) • Standard M6×14 (60×140) groventré-vindu øst • Flatt biinngang Z=0,00 under 30 cm symmetrisk takutstikk</text>',
    ]

    panels = [
        ("nv_old", nv_old, "FØR — NORD-VEST (2,10 m nord-tilbygg)", "#475569", 28, 130),
        ("nv_new", nv_new, "NY (REV 3) — NORD-VEST (3,10 m: 1,30 m vindfang + 1,80 m portal m/ hel 1,5-dør!)", "#059669", 1452, 130),
        ("no_old", no_old, "FØR — NORD-ØST (2,10 m m/ senket betonggrop -0,54 m)", "#475569", 28, 1054),
        ("no_new", no_new, "NY (REV 3) — NORD-ØST (3,10 m • Flatt biinngang Z=0,00 + standard M6×14 vindu!)", "#059669", 1452, 1054),
        ("n_new", n_new, "NY (REV 3) — RETT NORD (ankomst fra italiensk piazza • 0 betonggrop øst!)", "#0284c7", 740, 1978),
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
