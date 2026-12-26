#!/usr/bin/env python3
"""
Rask sammenligning (1:100 Fasade Vest + 3D Nord-Vest) av 3 arkitekturgrep
for å rydde opp vestsiden på det utvidede 3,10 m nord-tilbygget (med hvitt spilerekkverk på NV-balkong):

  ALT 2 — VINDSTILLE LOGGIA: Hel 3,10 m vestvegg helt ut til NV-hjørnet + M12×14 (120×140) vindu i leveggen
  ALT 3 — HEL-ÅPEN VERANDA-PORTAL: 0 blindvegg, 2 hvite stolper + hvitt spilerekkverk i bakre felt (lik balkong!)
  ALT 4 — GLASS-BISLAG: 1,30 m vindfang m/ standard M6×14 (60×140) vestvindu + 1,80 m åpen portal

Utfil (separat studie — rører IKKE låste byggesøknadstegninger):
  - assets/images/drawings/studie_nord_vestvegg_2_3_4.png
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_3d_konsolidering as m3
import generate_fasader_konsolidering as fk
import generate_nord_groventre_3d_fasader as rev3
import generate_nv_balkong_studie as balc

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
# DEL 1: 1:100 FASADE VEST FOR ALT 2, 3 OG 4 (MED HVITT SPILEREKKVERK PÅ NV-BALKONG!)
# =============================================================================
def draw_west_alt(d, alt):
    NEW_D = 310.0
    VIND_D = 130.0
    balc.draw_west_with_style(d, style="spiler")

    # Visk ut gammelt 2,10 m nord-overbygg på venstre side (x = -370..0)
    d.rect(-370, -560, 370, 560, fill="#f0f9ff", opacity=1.0)
    d.rect(-370, -560, 370, 560, fill="#ffffff", opacity=0.60)
    fk.draw_terrain_lines(d, -370, 0)

    if alt == 2:
        # ALT 2: HEL 3,10 m VESTVEGG (Loggia) + M12×14 (120×140) vindu i fremre portal-levegg!
        d.rect(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.3)
        d.siding(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES - 40)
        d.rect(-NEW_D, -40, NEW_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
        # Standard M12×14 (120×140) i fremre del (x = -280..-160 -> 30 cm fra NV-hjørne, 30 cm fra 1,30 m vindfang-skille!)
        fk.draw_kors_win_12(d, -280, -270, 120, 140, single=False)
        d.line(-VIND_D, -fk.Z_NORTH_EAVES, -VIND_D, -40, stroke="#94a3b8", sw=1.0, dash="4,4")
        d.text(-220, -96, "Glass i levegg", size=8.0, weight="800", fill="#0369a1")
        d.text(-220, -83, "M12×14 (120×140)", size=7.6, weight="700", fill="#475569")
        d.text(-65, -162, "Vindfang", size=8.2, weight="800", fill="#059669")
        d.text(-65, -148, "(skap bak)", size=7.6, weight="700", fill="#047857")
        roof_lbl = "ALT 2: Hel 3,10 m vestvegg (loggia)"
        lbl_col = "#0284c7"

    elif alt == 3:
        # ALT 3: HEL-ÅPEN 3,10 m VERANDA-PORTAL (0 blindvegg, 2 hvite stolper + spilerekkverk i bakre felt!)
        # Skyggelagt hel bakvegg (PX2 Groventré, 2,55 m bak stolpene!)
        d.rect(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES - 22, fill="#f1f5f9", stroke="#475569", sw=1.4)
        d.siding(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D, fk.Z_NORTH_EAVES - 40)
        d.rect(-NEW_D, -40, NEW_D, 18, fill="#64748b", stroke="#334155", sw=1.2)
        # Gulvplate 0..22 i hele 3,10 m
        d.rect(-NEW_D, -22, NEW_D, 22, fill="#94a3b8", stroke="#334155", sw=1.4)
        # Takbjelke/drager langs hele 3,10 m
        d.rect(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D, 14, fill="#ffffff", stroke="#1e293b", sw=1.5)
        # 2 hvite firkantstolper: NV-hjørne (-310) + midtstolpe (-155)
        d.rect(-NEW_D, -fk.Z_NORTH_EAVES, 15, fk.Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.6)
        d.rect(-162, -fk.Z_NORTH_EAVES, 15, fk.Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.6)
        # Hvitt spilerekkverk i bakre felt (-147..0, Z_floor=22, H=92) — matcher balkong & syd-veranda!
        fk.draw_picket_railing(d, -147, -2, z_floor=22.0, h=92.0)
        d.text(-236, -158, "Åpen adkomst", size=8.0, weight="800", fill="#059669")
        d.text(-236, -145, "(1,55 m)", size=7.6, weight="700", fill="#047857")
        d.text(-74, -158, "Åpen veranda", size=8.0, weight="800", fill="#059669")
        d.text(-74, -145, "m/ spiler", size=7.6, weight="700", fill="#047857")
        roof_lbl = "ALT 3: Hel-åpen 3,10 m portal (2 stolper + spiler)"
        lbl_col = "#059669"

    else:
        # ALT 4: GLASS-BISLAG (1,30 m vindfang m/ standard M6×14 (60×140) vestvindu + 1,80 m åpen portal)
        d.rect(-VIND_D, -fk.Z_NORTH_EAVES, VIND_D, fk.Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.2)
        d.siding(-VIND_D, -fk.Z_NORTH_EAVES, VIND_D, fk.Z_NORTH_EAVES - 40)
        d.rect(-VIND_D, -40, VIND_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
        # Standard M6×14 (60×140) sentrert midt på 1,30 m vindfang-vegg (x = -95..-35 -> 35 cm vegg hver side!)
        fk.draw_kors_win_12(d, -95, -270, 60, 140, single=True)
        d.text(-65, -96, "M6×14", size=8.0, weight="800", fill="#d97706")
        d.text(-65, -83, "(benk under)", size=7.4, weight="700", fill="#92400e")
        # Åpen 1,80 m portal foran — med HEL, skyggelagt hvit bakvegg (PX2 Groventré, 2,55 m bak stolpen!)
        d.rect(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D - VIND_D, fk.Z_NORTH_EAVES - 22, fill="#f1f5f9", stroke="#475569", sw=1.4)
        d.siding(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D - VIND_D, fk.Z_NORTH_EAVES - 40)
        d.rect(-NEW_D, -40, NEW_D - VIND_D, 18, fill="#64748b", stroke="#334155", sw=1.2)
        d.rect(-NEW_D, -fk.Z_NORTH_EAVES, NEW_D - VIND_D, 14, fill="#ffffff", stroke="#1e293b", sw=1.5)
        d.rect(-NEW_D, -fk.Z_NORTH_EAVES, 16, fk.Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.7)
        d.rect(-NEW_D, -22, NEW_D - VIND_D, 22, fill="#94a3b8", stroke="#334155", sw=1.4)
        d.text(-220, -158, "Åpen portal", size=8.2, weight="800", fill="#0369a1")
        d.text(-220, -145, "(1,80 m)", size=7.6, weight="700", fill="#0369a1")
        roof_lbl = "ALT 4: Glass-bislag (1,30 m m/ M6×14 + 1,80 m portal)"
        lbl_col = "#d97706"

    # Felles 32,7° saltak over hele 3,10 m (+30 cm nord-utstikk, 30 cm symmetrisk vest-utstikk)
    z_eav_w = fk.Z_NORTH_EAVES - 30.0 * fk.T_NORTH
    d.poly([(-NEW_D - 30, -z_eav_w), (0, -z_eav_w), (0, -fk.Z_NORTH_RIDGE), (-NEW_D - 30, -fk.Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.1)
    for ry in range(int(-fk.Z_NORTH_RIDGE) + 22, int(-z_eav_w), 26):
        d.line(-NEW_D - 26, ry, -2, ry, stroke="#334155", sw=0.9)
    d.text(-NEW_D / 2 - 12, -fk.Z_NORTH_RIDGE - 18, roof_lbl, size=8.8, weight="800", fill=lbl_col)

    # Rydd bunnmålsetting
    d.rect(-260, 48, 262, 46, fill="#faf9f6", stroke="none")
    d.dim_h(-NEW_D, 0, 82, "3,10 m nord (+1,00 m)", color=lbl_col, bold=True)


# =============================================================================
# DEL 2: 3D NORD-VEST FOR ALT 2, 3 OG 4 (MED HVITT SPILEREKKVERK PÅ NV-BALKONG!)
# =============================================================================
def add_north_ext_alt(sc, view, alt):
    L = m3.L_MAIN
    W = m3.W_MAIN
    PX1 = m3.PX1
    PX2 = m3.PX2
    NM_X = m3.NM_X
    PY_V = L + 130.0
    PY_N = L + 310.0
    NZ_E = m3.NZ_EAVES
    NZ_R = m3.NZ_RIDGE
    N_OV = m3.N_OV
    OV_W = 30.0
    OV_E = 30.0
    NZ_OV_W = NZ_E - OV_W * m3.T_NORTH
    NZ_OV_E = NZ_E - OV_E * m3.T_NORTH

    if alt == 4:
        # ALT 4 = eksakt Rev 3 + standard M6×14 vindu på 1,30 m vindfang-vestvegg!
        rev3.add_north_extension_rev3(sc, view)
        sc.add_kors_window_west(PX1, L + 35.0, L + 95.0, 130.0, 270.0, single=True, layer=4.35)
        return

    if alt == 2:
        # ALT 2: HEL 3,10 m VESTVEGG (Loggia) + M12×14 vindu i fremre portal-levegg!
        # Portal floor & inner walls sit BEHIND the full west wall (layer 4.6)
        sc.add_poly([(PX1, PY_V, 22), (PX2, PY_V, 22), (PX2, PY_N, 22), (PX1, PY_N, 22)],
                    "#94a3b8", stroke="#334155", sw=1.3, layer=3.9)
        sc.add_poly([(PX1, PY_N, 0), (PX2, PY_N, 0), (PX2, PY_N, 22), (PX1, PY_N, 22)],
                    "#64748b", stroke="#334155", sw=1.1, layer=3.9)
        # 1-step threshold under 1,5-door
        sc.add_poly([(350, PY_V, 40), (512, PY_V, 40), (512, PY_V + 36, 40), (350, PY_V + 36, 40)],
                    "#cbd5e1", stroke="#334155", sw=1.1, layer=3.95)
        sc.add_poly([(350, PY_V + 36, 22), (512, PY_V + 36, 22), (512, PY_V + 36, 40), (350, PY_V + 36, 40)],
                    "#64748b", stroke="#334155", sw=1.0, layer=3.95)
        # PX2 inner portal wall
        sc.add_poly([(PX2, PY_V, 22), (PX2, PY_N, 22), (PX2, PY_N, 40), (PX2, PY_V, 40)],
                    "#64748b", stroke="#334155", sw=1.2, layer=3.2)
        sc.add_poly([(PX2, PY_V, 40), (PX2, PY_N, 40), (PX2, PY_N, NZ_E), (PX2, PY_V, NZ_E)],
                    "#e2e8f0", stroke="#1e293b", sw=1.6, layer=3.2, auto_shade=False)
        sc.add_siding_west(PX2, PY_V, PY_N, 40, NZ_E, step=28, layer=3.2)
        # Recessed Vindfang north wall + 1,5-door
        sc.add_poly([(PX1, PY_V, 22), (PX2, PY_V, 22), (PX2, PY_V, 40), (PX1, PY_V, 40)],
                    "#64748b", stroke="#334155", sw=1.2, layer=3.6)
        sc.add_poly([(PX1, PY_V, 40), (PX2, PY_V, 40), (PX2, PY_V, NZ_E), (PX1, PY_V, NZ_E)],
                    "#edf2f7", stroke="#1e293b", sw=1.7, layer=3.6, auto_shade=False)
        m3.add_entry_door_north(sc, PY_V, 362.0, 404.0, 500.0, 42.0, 268.0, layer=3.75)
        # FULL 3,10 m CONTINUOUS WEST WALL (X=PX1, Y=L..PY_N) + M12×14 (120×140) window in front loggia bay!
        sc.add_poly([(PX1, L, 0), (PX1, PY_N, 0), (PX1, PY_N, 40), (PX1, L, 40)],
                    "#64748b", stroke="#334155", sw=1.3, layer=4.6)
        sc.add_poly([(PX1, L, 40), (PX1, PY_N, 40), (PX1, PY_N, NZ_E), (PX1, L, NZ_E)],
                    "#ffffff", stroke="#1e293b", sw=1.8, layer=4.6)
        sc.add_siding_west(PX1, L, PY_N, 40, NZ_E, step=28, layer=4.6)
        sc.add_kors_window_west(PX1, L + 160.0, L + 280.0, 130.0, 270.0, single=False, layer=4.9)
        # North portal header beam (meets full west wall cleanly!)
        sc.add_poly([(PX1, PY_N, NZ_E - 14), (PX2, PY_N, NZ_E - 14), (PX2, PY_N, NZ_E), (PX1, PY_N, NZ_E)],
                    "#ffffff", stroke="#1e293b", sw=1.3, layer=5.0)
    else:
        # ALT 3: HEL-ÅPEN 3,10 m VERANDA-PORTAL (0 blindvegg, 2 hvite stolper + spilerekkverk i bakre felt!)
        sc.add_poly([(PX1, L, 22), (PX2, L, 22), (PX2, PY_N, 22), (PX1, PY_N, 22)],
                    "#94a3b8", stroke="#334155", sw=1.3, layer=4.2)
        sc.add_poly([(PX1, PY_N, 0), (PX2, PY_N, 0), (PX2, PY_N, 22), (PX1, PY_N, 22)],
                    "#64748b", stroke="#334155", sw=1.1, layer=4.2)
        sc.add_poly([(PX1, L, 0), (PX1, PY_N, 0), (PX1, PY_N, 22), (PX1, L, 22)],
                    "#64748b", stroke="#334155", sw=1.1, layer=4.2)
        # 1-step granite threshold under main-wall 1,5-door
        sc.add_poly([(320, L, 40), (474, L, 40), (474, L + 34, 40), (320, L + 34, 40)],
                    "#cbd5e1", stroke="#334155", sw=1.0, layer=4.25)
        sc.add_poly([(320, L + 34, 22), (474, L + 34, 22), (474, L + 34, 40), (320, L + 34, 40)],
                    "#64748b", stroke="#334155", sw=1.0, layer=4.25)
        # Full 3,10 m PX2 divider wall (open portal east wall)
        sc.add_poly([(PX2, L, 22), (PX2, PY_N, 22), (PX2, PY_N, 40), (PX2, L, 40)],
                    "#64748b", stroke="#334155", sw=1.2, layer=3.2)
        sc.add_poly([(PX2, L, 40), (PX2, PY_N, 40), (PX2, PY_N, NZ_E), (PX2, L, NZ_E)],
                    "#e2e8f0", stroke="#1e293b", sw=1.6, layer=3.2, auto_shade=False)
        sc.add_siding_west(PX2, L, PY_N, 40, NZ_E, step=28, layer=3.2)
        # 1,5-ytterdør tilbake på hovedhusets nordvegg (Y=L)
        m3.add_entry_door_north(sc, L, 328.0, 370.0, 466.0, 42.0, 268.0, layer=3.7)
        # 2 hvite stolper (NV-hjørne + midtstolpe) + langsgående drager + hvitt spilerekkverk i bakre felt!
        m3.add_column(sc, PX1 + 9, PY_N - 10, 22, NZ_E, w=16.0, layer=5.0)
        m3.add_column(sc, PX1 + 9, L + 155.0, 22, NZ_E, w=16.0, layer=5.0)
        m3.add_picket_segment(sc, (PX1 + 9, L), (PX1 + 9, L + 150.0), z_floor=22.0, h=92.0, step=16.0, layer=5.1)
        sc.add_poly([(PX1, PY_N, NZ_E - 14), (PX2, PY_N, NZ_E - 14), (PX2, PY_N, NZ_E), (PX1, PY_N, NZ_E)],
                    "#ffffff", stroke="#1e293b", sw=1.3, layer=5.0)
        sc.add_poly([(PX1, L, NZ_E - 14), (PX1, PY_N, NZ_E - 14), (PX1, PY_N, NZ_E), (PX1, L, NZ_E)],
                    "#f8fafc", stroke="#1e293b", sw=1.2, layer=5.0)

    # Felles østdel nordfront (X=PX2..W, Y=PY_N) + 120×140 korspostvindu
    sc.add_poly([(PX2, PY_N, 0), (W, PY_N, 0), (W, PY_N, 40), (PX2, PY_N, 40)],
                "#64748b", stroke="#334155", sw=1.3, layer=4.4)
    sc.add_poly([(PX2, PY_N, 40), (W, PY_N, 40), (W, PY_N, NZ_E), (PX2, PY_N, NZ_E)],
                "#ffffff", stroke="#1e293b", sw=1.8, layer=4.4)
    for sz in range(68, int(NZ_E) - 6, 28):
        sc.add_line((PX2, PY_N + 0.5, sz), (W, PY_N + 0.5, sz), stroke="#cbd5e1", sw=0.65,
                    layer=4.4, depth_bias=-2.0, opacity=0.65)
    m3.add_kors_north(sc, PY_N, 636, 756, 128, 268, single=False, layer=4.7)

    # Felles 32,7° symmetrisk saltak (+30 cm nord, 30 cm øst/vest)
    east_slope = [(NM_X, L, NZ_R), (NM_X, PY_N + N_OV, NZ_R), (W + OV_E, PY_N + N_OV, NZ_OV_E), (W + OV_E, L, NZ_OV_E)]
    west_slope = [(NM_X, L, NZ_R), (NM_X, PY_N + N_OV, NZ_R), (PX1 - OV_W, PY_N + N_OV, NZ_OV_W), (PX1 - OV_W, L, NZ_OV_W)]
    gable_tri = [(PX1, PY_N, NZ_E), (W, PY_N, NZ_E), (NM_X, PY_N, NZ_R)]
    sc.add_poly(east_slope, "#1e293b", stroke="#0f172a", sw=1.7, layer=6.0)
    sc.add_poly(gable_tri, "#ffffff", stroke="#1e293b", sw=1.8, layer=7.0)
    for sz in range(int(NZ_E) + 26, int(NZ_R) - 10, 26):
        frac = (sz - NZ_E) / (NZ_R - NZ_E)
        hw = ((W - PX1) / 2.0) * (1.0 - frac) - 6
        if hw > 14:
            sc.add_line((NM_X - hw, PY_N + 0.5, sz), (NM_X + hw, PY_N + 0.5, sz),
                        stroke="#cbd5e1", sw=0.65, layer=7.0, depth_bias=-2.0, opacity=0.65)
    sc.add_poly(west_slope, "#1e293b", stroke="#0f172a", sw=1.8, layer=8.0)
    sc.add_line((NM_X, L, NZ_R), (NM_X, PY_N + N_OV, NZ_R), stroke="#475569", sw=1.8, layer=8.0, depth_bias=-6.0)


def build_3d_alt(alt, W=1400, H=900):
    orig_shell = m3.add_main_house_shell
    orig_west = m3.add_west_wing_and_veranda
    orig_kors_n = m3.add_kors_north
    orig_poly = m3.Scene3D.add_poly
    orig_line = m3.Scene3D.add_line
    orig_py_n = m3.PY_N

    def is_old_north_ext(pts):
        if any(p[1] > m3.L_MAIN + 5.0 for p in pts):
            return True
        if all(abs(p[1] - m3.L_MAIN) < 4.0 and 315 <= p[0] <= 485 and 25 <= p[2] <= 285 for p in pts):
            return True
        return False

    def clean_shell(sc, v):
        def g_poly(self, pts, *a, **kw):
            if is_old_north_ext(pts):
                return
            return orig_poly(self, pts, *a, **kw)

        def g_line(self, p1, p2, *a, **kw):
            if is_old_north_ext([p1, p2]):
                return
            return orig_line(self, p1, p2, *a, **kw)

        m3.Scene3D.add_poly = g_poly
        m3.Scene3D.add_line = g_line
        try:
            orig_shell(sc, v)
        finally:
            m3.Scene3D.add_poly = orig_poly
            m3.Scene3D.add_line = orig_line
        add_north_ext_alt(sc, v, alt)

    def patched_west(sc, v):
        def g_kn(s, y_w, x1, x2, z1, z2, *a, **kw):
            if abs(y_w - m3.WY2_3D) < 2.0 and z1 > 350.0:
                return
            return orig_kors_n(s, y_w, x1, x2, z1, z2, *a, **kw)

        m3.add_kors_north = g_kn
        try:
            orig_west(sc, v)
        finally:
            m3.add_kors_north = orig_kors_n
        balc.add_nv_balcony_3d(sc, v, style="spiler")

    m3.PY_N = m3.L_MAIN + 310.0
    m3.add_main_house_shell = clean_shell
    m3.add_west_wing_and_veranda = patched_west
    try:
        els, _ = m3.build_view("nv", W, H)
    finally:
        m3.add_main_house_shell = orig_shell
        m3.add_west_wing_and_veranda = orig_west
        m3.PY_N = orig_py_n
    return els


def main():
    CW, CH = 2960, 2940
    W3D, H3D = 1360, 840
    s_elev = 0.67

    rows = [
        (2, "ALT 2 — VINDSTILLE LOGGIA (Hel 3,10 m vestvegg + M12×14 glass i leveggen • Beholder 110×60 gjesteskap & 1,80 m portal!)", "#0284c7", 132),
        (3, "ALT 3 — HEL-ÅPEN 3,10 m VERANDA-PORTAL (0 blindvegg • 2 hvite stolper + spilerekkverk • Mister varmt vindfang-skap)", "#059669", 1068),
        (4, "ALT 4 — KLASSISK GLASS-BISLAG (1,30 m vindfang m/ M6×14 vestvindu + 1,80 m åpen portal • Lav benk under vindu)", "#d97706", 2004),
    ]

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{CW}" height="{CH}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{CW}" height="110" fill="#0f172a"/>',
        f'<rect x="0" y="104" width="{CW}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="48" font-size="33" font-weight="800" fill="#ffffff">M6 — SAMMENLIGNING VESTSIDE AV 3,10 m NORD-TILBYGG: ALT 2, 3 OG 4</text>',
        f'<text x="48" y="85" font-size="18" font-weight="500" fill="#cbd5e1">Venstre: 1:100 Fasade Vest  •  Høyre: 3D Nord-Vest (alle vist med hvitt spilerekkverk på NV-balkong og 30 cm symmetrisk takutstikk)</text>',
    ]

    for alt, title, col, ry in rows:
        # Row header bar
        svg.append(f'<rect x="28" y="{ry}" width="{CW - 56}" height="46" rx="8" fill="#0f172a"/>')
        svg.append(f'<rect x="28" y="{ry + 41}" width="{CW - 56}" height="5" rx="2" fill="{col}"/>')
        svg.append(f'<text x="48" y="{ry + 30}" font-size="20" font-weight="800" fill="#ffffff">{esc(title)}</text>')

        # Left panel: 1:100 Fasade Vest
        d_v = fk.ElevDraw(ox=310, oy=ry + 785, scale=s_elev)
        draw_west_alt(d_v, alt)
        svg.append(f'<rect x="28" y="{ry + 54}" width="1508" height="{H3D}" rx="10" fill="#faf9f6" stroke="{col}" stroke-width="2.2"/>')
        svg.append(f'<defs><clipPath id="cf_{alt}"><rect x="30" y="{ry + 56}" width="1504" height="{H3D - 4}" rx="8"/></clipPath></defs>')
        svg.append(f'<g clip-path="url(#cf_{alt})">')
        svg.extend(d_v.els)
        svg.append("</g>")

        # Right panel: 3D NV
        els_3d = build_3d_alt(alt, W3D, H3D)
        tx, ty = 1568, ry + 54
        svg.append(f'<defs><clipPath id="c3_{alt}"><rect x="0" y="0" width="{W3D}" height="{H3D}" rx="10"/></clipPath></defs>')
        svg.append(f'<g transform="translate({tx}, {ty})">')
        svg.append(f'<g clip-path="url(#c3_{alt})">')
        svg.append(f'<rect width="{W3D}" height="{H3D}" fill="#e0f2fe"/>')
        svg.extend(els_3d)
        svg.append("</g>")
        svg.append(f'<rect width="{W3D}" height="{H3D}" fill="none" stroke="{col}" stroke-width="2.2" rx="10"/>')
        svg.append("</g>")

    svg.append("</svg>")
    svg_path = os.path.join(OUT_DIR, "studie_nord_vestvegg_2_3_4.svg")
    png_path = os.path.join(OUT_DIR, "studie_nord_vestvegg_2_3_4.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    render_png(svg_path, png_path, 2400)
    print("WROTE:", png_path)


if __name__ == "__main__":
    main()
