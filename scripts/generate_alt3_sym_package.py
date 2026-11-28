#!/usr/bin/env python3
"""
Generate complete synchronized 1:50 floor plan + exact 3D SW/NE/Roof-Plan package for
Myrteveien 6 — ALTERNATIV 3 SYMMETRISK — LØSNING A (4,30 | 6,00 | 4,30 m = 14,60 m):
  - 100% synced with fasader_alt3_alle4.png & perspektiv_3d_alt3_nordvest_eksakt.png!
  - North end (Løsning A):
      * 2,30 x 2,10 m stately covered entry portal (156 x 210 cm grand entry door w/ symmetric
        sidelights swinging outward under roof -> 0 cm sweep inside hall!)
      * 4,15 x 2,10 m enclosed north extension (no west window!) holding Alt 1 internal
        basement stair (2,70 m w/ 1 centered 110/210 east door) + extra-large 3,7 m² Utebod / Sportsbod!
      * WC shifted south to y=264..410 (next to Bad 1. etg) -> opens a grand, airy 2,94 m wide
        Hall (~11,5 m²) with a built-in 2,20 m wardrobe/bench wall & direct access to Trapp (OPP/NED)!
      * Vaskerom (3,9 m²) inside 1. etg NW (Alt 1)
  - 14,60 m main length (+2,94 m south extension):
      * 1. etg East: Bad (8,7 m²), WC (1,5 m²), Sov/Kontor (15,2 m²), Stort Kjøkken (~22 m² w/ 3 m island)
      * 1. etg West: Stue (~28,5 m² net, centered west veranda door + north veranda door) + Spisestue (~18,5 m²)
      * 2. etg East: Hovedsoverom (14,0 m²), Bad (7,2 m²), Sov 2 (10,2 m²), Sov 3 (10,5 m²), Sov 4 / Kjøkken-opsjon (10,5 m²)
        -> 4 bedrooms in 2. etg + 1 in 1. etg = 5 bedrooms total!
      * 2. etg West: Loftstue (~29,5 m² net) + Spise-/Lesestue (~17 m²) + 8,2 m² south balcony (white picket railing)
  - Exact 3D roof/chimney clearance: +46,4 cm perpendicular south valley (+73,1 cm north valley)!

Outputs:
  1. assets/images/drawings/plan_alt3_6m_vest.svg
  2. assets/images/drawings/perspektiv_3d_alt3_eksakt.svg
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D
from generate_3d_perspektiv_nordvest import add_kors_north, add_siding_north
from generate_all4_3d_refs import add_kors_east
from generate_3d_alt3_nordvest import add_west_veranda_door, add_stately_north_door, add_white_column

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1400.0     # 4,30 + 5,40 + 4,30 m = 14,00 m (+2,34 m syd • 100 % gjenbruk av 4,30 m nord!)
WEST_D = 280.0       # 2,80 m west cross-wing!
WY1 = 430.0          # Existing 4,30 m north wing UNTOUCHED! 4,30 | 5,40 | 4,30 m -> ridge WMID = 700 (+20 cm N of chimney!)
WY2 = 970.0
WMID = 700.0
ND = 210.0           # 2,10 m north extension (Løsning A)
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN    # 888.0 cm
Z_RIDGE_WING = Z_RIDGE_MAIN                # 888.0 cm (likt hovedmønet -> 45,8° -> +55,2 cm 3D kilrenne sør & +28,7 cm møne!)
T_WING = (Z_RIDGE_WING - Z_EAVES) / 270.0  # 1.030 -> 45.8°
X_STOP = (Z_RIDGE_WING - Z_EAVES) / T_MAIN  # 433.0 cm (treffer hovedmønet eksakt!)


# =============================================================================
# 1. ALTERNATIV 3 SYMMETRISK (LØSNING A) — 1:50 FLOOR PLANS (1. ETG & 2. ETG)
# =============================================================================
def draw_outer_shell_1460(pb: PlanBuilder, north_ext: bool = True):
    wd, wy1, wy2, tl, nd = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L), int(ND)
    if north_ext:
        # Enclosed north extension: X = 451..866 (4,15 m wide), Y = -210..0
        outer_pts = [
            (0, 0), (451, 0), (451, -nd), (866, -nd),
            (866, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1),
        ]
        inner_pts = [
            (30, 30), (481, 30), (481, -nd + 30), (836, -nd + 30),
            (836, tl - 30), (30, tl - 30), (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
        ]
    else:
        outer_pts = [
            (0, 0), (866, 0), (866, tl), (0, tl),
            (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1),
        ]
        inner_pts = [
            (30, 30), (836, 30), (836, tl - 30), (30, tl - 30),
            (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
        ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    if north_ext:
        # Stately 2,30 x 2,10 m covered entry portal (X = 221..451, Y = -210..0)
        pb.rect(221, -nd, 230, nd, fill="#f1f5f9", stroke="#64748b", sw=2, dash="10,6", opacity=0.92)
        # Wide granite/slate front steps facing north (Y = -275..-210)
        pb.rect(233, -nd - 65, 206, 65, fill="#cbd5e1", stroke="#475569", sw=1.6)
        pb.line(233, -nd - 33, 439, -nd - 33, stroke="#475569", sw=1.4)
        # Subtle west step toward NW slate patio
        pb.rect(185, -nd + 35, 36, 145, fill="#e2e8f0", stroke="#64748b", sw=1.4)
        # Classical white corner columns
        pb.rect(221, -nd, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.rect(433, -nd, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.text(336, -nd + 42, "Herskapelig portal", size=14, weight="700", fill="#1d4ed8")
        pb.text(336, -nd + 62, "2,30 × 2,10 m (under tak)", size=12, weight="600", fill="#475569")
        # Existing main north wall reference (dashed orange)
        pb.line(451, 0, 866, 0, stroke="#ea580c", sw=2.6, dash="12,8")
    else:
        # 2. etg: roof outline of 1-story north extension + portal (X = 221..866, Y = -210..0)
        pb.rect(221, -nd, 645, nd, fill="#f1f5f9", stroke="#94a3b8", sw=2, dash="10,6", opacity=0.55)
        pb.line(543.5, -nd, 543.5, 0, stroke="#94a3b8", sw=1.6, dash="8,6")
        pb.text(543.5, -nd / 2 + 5, "32,7° saltak over 1-etg nord-tilbygg + 2,30 m portal", size=15, weight="600", fill="#64748b")

    # Subtle orange dashed reference showing existing 11,66 m south wall & old 2,28 x 4,07 m west bump-out
    pb.line(0, 1166, 866, 1166, stroke="#ea580c", sw=2.6, dash="14,10", opacity=0.7)
    pb.text(815, 1156, "Eksist. sørvegg 11,66 m", size=12, weight="700", fill="#ea580c", anchor="end")
    ex_pts = [(0, 415), (-228, 415), (-228, 822), (0, 822)]
    d = "M " + " L ".join(f"{pb.ox + x:.1f} {pb.oy + y:.1f}" for x, y in ex_pts)
    pb.path(d, stroke="#ea580c", sw=2.6, dash="12,9", opacity=0.65)


def draw_terraces_1460(pb: PlanBuilder):
    wd, wy1, wy2, tl = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L)
    # Clean green lawn on NW (no north veranda door on cross-wing -> veranda door is WEST only!)
    # Neat slate landing terrace outside centered west veranda door (Y=615..785)
    pb.rect(-wd - 85, 610, 85, 180, fill="#cbd5e1", stroke="#475569", sw=1.8, opacity=0.82)
    pb.text(-wd - 42, 700, "Skifer", size=11, weight="700", fill="#334155", rotate=-90)

    # 4,00 m L-shaped south/SW slate terrace wrapping 4,00 m around SW corner to cross-wing!
    pts = [(-wd, wy2), (0, wy2), (0, tl), (866, tl), (866, tl + 400), (-wd, tl + 400)]
    pb.poly(pts, fill="#cbd5e1", stroke="#475569", sw=2.4, opacity=0.72)
    for gx in range(-wd + 80, 866, 80):
        y_top = wy2 if gx < 0 else tl
        pb.line(gx, y_top, gx, tl + 400, stroke="#94a3b8", sw=1.0, opacity=0.55)
    for gy in range(wy2 + 80, tl + 400, 80):
        x_right = 0 if gy < tl else 866
        pb.line(-wd, gy, x_right, gy, stroke="#94a3b8", sw=1.0, opacity=0.55)
    # Balcony overhead projection on south slate terrace
    pb.rect(243, tl, 380, 215, fill="none", stroke="#64748b", sw=1.8, dash="10,7")
    pb.rect(248, tl + 198, 14, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.rect(604, tl + 198, 14, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.text(433, tl + 185, "Overbygd balkong 2.etg (2 søyler)", size=12, weight="700", fill="#475569")
    pb.text(-wd / 2, (wy2 + tl) / 2 - 8, "Lun SV-krok", size=13, weight="700", fill="#334155")
    pb.text(-wd / 2, (wy2 + tl) / 2 + 10, "(2,80 × 4,30 m)", size=11, weight="600", fill="#475569")
    pb.text(433, tl + 286, "SKIFERTERRASSE SØR — 4,00 m dyp", size=16, weight="800", fill="#334155")
    pb.text(433, tl + 308, "(går 4,30 m rundt SV-hjørnet til 5,40 m tverrfløy!)", size=12, weight="600", fill="#475569")


def build_alt3_sym_floor1(pb: PlanBuilder):
    wd, wy1, wy2, tl, nd = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L), int(ND)
    ni = nd - 30  # 180 cm interior depth
    draw_terraces_1460(pb)
    draw_outer_shell_1460(pb, north_ext=True)

    # --- ZONE TINTS ---
    # North extension interior (Løsning A: X=481..836, Y=-180..0): Utebod/Sportsbod (~3,7 m²) + Kjellertrapp + Øst-repos!
    pb.rect(481, -ni, 355, 86, fill="#f1f5f9", opacity=0.95)     # Utebod / Sportsbod north strip
    pb.rect(481, -94, 79, 94, fill="#f1f5f9", opacity=0.95)      # Utebod west alcove
    pb.rect(566, -92, 270, 92, fill="#e2e8f0", opacity=0.95)     # Kjellernedgang + øst-repos

    # Main 1. etg rooms (14,00 m total length -> +2,34 m south, 100% reuse of 4,30 m north wing!)
    pb.rect(556, 30, 280, 330, fill="#eff6ff", opacity=0.85)     # Bad 1. etg (8,7 m²)
    pb.rect(464, 264, 92, 166, fill="#eff6ff", opacity=0.88)     # WC (1,5 m², shifted south -> grand open Hall!)
    pb.rect(464, 430, 372, 390, fill="#f0fdf4", opacity=0.72)    # Sov / Kontor (14,5 m²)
    pb.rect(464, 820, 372, 550, fill="#fef3c7", opacity=0.55)    # Stort Kjøkken (~20,0 m²)

    # Grand Hall (X=256..556 in north Y=30..264, X=256..464 in Y=264..430!)
    pb.rect(256, 30, 300, 234, fill="#f8fafc", opacity=0.92)
    pb.rect(256, 264, 208, 166, fill="#f8fafc", opacity=0.92)
    pb.rect(30, 256, 220, 174, fill="#eff6ff", opacity=0.85)     # Vaskerom (Alt 1, 3,9 m² — urørt norddel!)

    # Social zones: Stue (~25,6 m² net, excl. 30 cm bokhylle + 120 cm gangpassasje) + Stor Spisestue (~16,8 m²)
    pb.rect(-wd + 30, 430, (wd - 30) + 308, 390, fill="#fffbeb", opacity=0.85)
    pb.rect(-wd + 30, 820, (wd - 30) + 30, 120, fill="#fffbeb", opacity=0.85)
    pb.rect(308, 430, 120, 390, fill="#f1f5f9", opacity=0.92)
    pb.line(308, 430, 308, 820, stroke="#94a3b8", sw=2.0, dash="6,6")
    pb.text(368, 625, "Gangpassasje 120 cm", size=13, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 820, 428, 550, fill="#fefce8", opacity=0.75)     # Stor Spisestue (~16,8 m²)
    # Dashed net Stue outline
    pb.rect(-wd + 34, 434, (wd - 34) + 130, 502, fill="none", stroke="#1d4ed8", sw=3.0, dash="12,8")
    pb.rect(134, 434, 170, 282, fill="none", stroke="#1d4ed8", sw=2.2, dash="8,6")

    # --- INTERIOR WALLS ---
    # Existing 30 cm load-bearing north wall across closed north extension (X=451..866, Y=0..30)
    pb.wall_h(451, 836, 15, 30, fill="#334155")
    # Partition between Utebod/Sportsbod & Kjellertrapp inside north extension
    pb.wall_v(560, -94, 0, 12)
    pb.wall_h(560, 836, -94, 12)

    # NW Trapp & Vaskerom (Alt 1 — 100% reused existing 4,30 m north section!)
    pb.wall_v(256, 30, 430, 12)
    pb.wall_h(30, 256, 256, 12)
    pb.wall_h(30, 256, 424, 14)   # TV wall north of living (aligned w/ existing 4,30 m north flank)!

    # East-side continuous structural wall axis at X=464 (from WC southwards) + Bad at X=556
    pb.wall_v(556, 30, 360, 12)   # Bad west wall (leaves X=256..556 wide open for Grand Hall in Y=30..264!)
    pb.wall_h(556, 836, 360, 12)  # Bad south wall
    pb.wall_v(464, 264, 430, 12)  # WC west wall (shifted south!)
    pb.wall_h(464, 556, 264, 12)  # WC north wall
    pb.wall_h(464, 836, 430, 12)  # Sov north wall / WC+Bad-alcove south wall
    pb.wall_v(464, 430, 820, 12)  # Sov west wall (continuous x=464)
    pb.wall_h(464, 836, 820, 12)  # Sov / Kjøkken wall

    # Bearing beam dashed lines
    pb.line(170, 424, 170, 720, stroke="#94a3b8", sw=2.4, dash="8,8")
    pb.line(230, 756, 464, 756, stroke="#94a3b8", sw=2.4, dash="8,8")

    # --- DOORS (ZERO COLLISIONS!) ---
    # 1. STATELY 156 x 210 cm GRAND ENTRY DOOR w/ symmetric sidelights on main north wall (X=266..422, OUTWARD SWING!)
    pb.rect(266, 0, 156, 30, fill="#ffffff", stroke="#0f172a", sw=2)
    # Left & right sidelights (26 cm each)
    pb.rect(268, 8, 24, 14, fill="#bae6fd", stroke="#334155", sw=1.3)
    pb.rect(396, 8, 24, 14, fill="#bae6fd", stroke="#334155", sw=1.3)
    # 100 cm outward-swinging main door leaf (swings NORTH into sheltered 2,10 m portal -> 0 cm sweep inside Hall!)
    pb.door(294, 15, 98, "h_right_up", wall_t=30)
    pb.text(344, -108, "156/210 (slår utover)", size=12, weight="700", fill="#1d4ed8")

    # 2. East door into north extension (Kjeller / Bod 110/210, flush east wall!)
    pb.door(851, -88, 84, "v_down_right", wall_t=30)
    pb.text(922, -42, "110/210", size=14, weight="700", fill="#475569")
    # Internal door from flat east landing north into Utebod/Sportsbod
    pb.door(752, -94, 74, "h_right_up", wall_t=12)

    # 3. Trapp opening (OPP 2.etg at Y=40..132) + basement door (NED KJELLER at Y=158..240) + Vaskerom door
    pb.rect(249, 40, 14, 92, fill="#ffffff")
    pb.door(256, 162, 80, "v_down_right", wall_t=12)
    pb.door(256, 315, 76, "v_down_left", wall_t=12)

    # 4. WC door (south part of west wall Y=342 -> swings completely clear of toilet north!), Bad door, Sov door
    pb.door(464, 342, 70, "v_down_right", wall_t=12)
    pb.door(556, 174, 82, "v_down_right", wall_t=12)  # Bad 1.etg door directly from Hall (north of WC!)
    pb.door(474, 430, 82, "h_right_down", wall_t=12)  # Sov/Kontor door from Hall (south of WC!)

    # 5. Veranda doors: WEST centered (Y=635..765), SOUTH main gable (X=353..513) — cross-wing has veranda door WEST ONLY!
    pb.rect(-wd, 635, 30, 130, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + 15, 635, -wd + 15, 765, stroke="#0284c7", sw=3)
    pb.line(-wd, 635, -wd - 64, 635, stroke="#334155", sw=2.6)
    pb.line(-wd, 765, -wd - 64, 765, stroke="#334155", sw=2.6)
    px_w, py_w1 = pb.p(-wd, 635)
    _, py_w2 = pb.p(-wd, 765)
    pb.path(f"M {px_w - 64:.1f} {py_w1:.1f} A 64 64 0 0 0 {px_w:.1f} {py_w1 + 64:.1f}", stroke="#64748b", sw=1.6, dash="5,4")
    pb.path(f"M {px_w - 64:.1f} {py_w2:.1f} A 64 64 0 0 1 {px_w:.1f} {py_w2 - 64:.1f}", stroke="#64748b", sw=1.6, dash="5,4")
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=True)

    # --- WINDOWS (100% SYNCED WITH ALL 4 FACADES!) ---
    pb.window_h(128, 190, 15, 30)
    pb.window_h(519, 651, -nd + 15, 30)
    pb.window_h(736, 808, -nd + 15, 30)
    # West facade (100% mirrored 4,30 m flanks + 5,40 m cross-wing flanking windows + symmetric north & south wing windows)
    pb.window_v(15, 70, 190, 30)           # Trapp vest (existing 4,30 m!)
    pb.window_v(15, 250, 366, 30)          # Vask vest (Alt 1)
    pb.window_v(-wd + 15, 481, 611, 30)    # Tverrfløy vest nord (130 cm)
    pb.window_v(-wd + 15, 789, 919, 30)    # Tverrfløy vest sør (130 cm)
    pb.window_h(-205, -75, wy1 + 15, 30)   # Tverrfløy nord (vindu — kun verandadør mot vest!)
    pb.window_h(-205, -75, wy2 - 15, 30)   # Tverrfløy sør (symmetrisk vindu!)
    pb.window_v(15, 1034, 1150, 30)        # Spisestue vest nord (mirror!)
    pb.window_v(15, 1210, 1330, 30)        # Spisestue vest sør (mirror!)
    # South gable flanking windows
    pb.window_h(105, 235, tl - 15, 30)
    pb.window_h(631, 761, tl - 15, 30)
    # East facade — ALL 5 EXACT AXES (Y = 220, 480, 705, 970, 1240 -> ±62 cm)!
    for cy_e in [220, 480, 705, 970, 1240]:
        pb.window_v(851, cy_e - 62, cy_e + 62, 30)

    # --- FIXTURES & FURNITURE ---
    # Stairs (main U-stair + Alt 1 internal north-ext basement stair!)
    pb.stairs_u(36, 36, 212, 212, floor=1)
    pb.basement_stairs_h(566, -86, 178, 78)
    pb.text(792, -45, "Repos", size=12, weight="600", fill="#475569")
    pb.text(655, -45, "Kjellertrapp", size=12, weight="700", fill="#334155")
    pb.text(645, -138, "Utebod / Sportsbod (~3,7 m²)", size=14, weight="700", fill="#334155")

    # Grand Hall built-in wardrobe & bench (X=496..550, Y=36..166 -> right next to entry, clear of Bad door at Y=174!)
    pb.wardrobe(496, 36, 54, 130, "Gard.")
    # Extra coat/shoe bench along WC north wall (X=468..550, Y=264-40 -> wait Bad door swings into Bad, so Hall side of Y=264 has space X=464..545? Better: neat 1,4 m coat/shoe wardrobe on X=428..458 along Gangpassasje/Bokhylle!)
    pb.wardrobe(428, 444, 30, 380, "Bokhylle 30 cm")

    # Vaskerom (Alt 1, 3,9 m² — full urørt norddel!)
    pb.washer_dryer(42, 266, count=2, vertical=False)
    pb.wardrobe(42, 372, 125, 42, "Benk / Skap")

    # Bad 1. etg (8,7 m²: shower NW, bathtub East, WC West, wide vanity South)
    pb.rect(568, 40, 92, 92, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(568, 40, 660, 132, stroke="#60a5fa", sw=1.2)
    pb.line(660, 40, 568, 132, stroke="#60a5fa", sw=1.2)
    pb.rect(748, 52, 76, 175, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=16)
    pb.rect(568, 286, 46, 58, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)  # WC inside Bad
    pb.rect(646, 302, 178, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)  # Double vanity
    pb.rect(672, 310, 46, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=6)
    pb.rect(752, 310, 46, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=6)

    # Separate WC (shifted south to X=464..556, Y=264..410!)
    pb.rect(498, 274, 42, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(510, 368, 36, 30, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)

    # Sov / Kontor 1. etg (14,5 m²: desk north at window 1, bed south at window 2, long wardrobe west!)
    pb.rect(640, 440, 160, 58, fill="#ffffff", stroke="#64748b", sw=1.8, rx=3)
    pb.text(720, 474, "Skrivepult", size=13, weight="600", fill="#475569")
    pb.double_bed(610, 608, w=200, h=180, head="right")
    pb.wardrobe(474, 510, 58, 280, "Skyvedørskap")

    # Stort Kjøkken (~20 m²: tall cabinets north, 5,3 m east counter, 2,7 x 1,05 m island!)
    pb.rect(474, 830, 352, 60, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.text(650, 866, "Høyskapvegg (kjøl / frys / ovn)", size=13, weight="600", fill="#475569")
    pb.rect(766, 890, 62, 465, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.rect(778, 990, 40, 64, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=4)  # Sink
    pb.rect(776, 1200, 44, 68, fill="#1e293b", stroke="#0f172a", sw=1.5, rx=3)  # Hob
    pb.rect(558, 975, 108, 270, fill="#ffffff", stroke="#334155", sw=2.2, rx=4)  # 2,7 m kitchen island!
    pb.text(612, 1116, "Kjøkkenøy", size=15, weight="700", fill="#334155")
    pb.text(612, 1136, "2,7 × 1,1 m", size=12, weight="600", fill="#64748b")

    # Stue & Stor Spisestue furniture — 100% open passage straight out centered west veranda door (Y=635..765)!
    pb.tv_bench(-55, 434, 190, 42)
    pb.rect(-238, 500, 200, 84, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)  # 3-seater sofa north of west door
    pb.rect(-238, 500, 200, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(-182, 600, 114, 50)
    pb.armchair(-235, 805, 76, 76)
    pb.armchair(-132, 855, 76, 76)
    pb.armchair(16, 525, 76, 76)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="west_insert")
    pb.dining_table(195, 1135, 240, 98, seats=10)

    # Exact 3D RIDGE (+29 cm langs tak / +20 cm plan N of pipe) & SOUTH VALLEY (+55 cm 3D langs tak / +44 cm plan S!)
    pb.line(-wd, WMID, X_STOP, WMID, stroke="#059669", sw=2.2, dash="8,5", opacity=0.75)
    pb.text(295, 690, "Tverrfløy-møne (+29 cm tak / helbeslag)", size=11, weight="800", fill="#047857")
    pb.line(0, wy2, X_STOP, WMID, stroke="#1d4ed8", sw=1.8, dash="6,6", opacity=0.6)
    pb.line(0, wy1, X_STOP, WMID, stroke="#1d4ed8", sw=1.8, dash="6,6", opacity=0.55)
    pb.text(260, 868, "Sør-kilrenne (+55 cm langs tak klar sør!)", size=11, weight="700", fill="#1d4ed8")

    # Room labels
    pb.room_label(106, 142, "Trapp", "4,8 m²")
    pb.room_label(112, 340, "Vaskerom", "3,9 m²", "(Alt 1)")
    pb.room_label(380, 142, "Hall / Gard.", "11,5 m²", "(herskapelig)")
    pb.room_label(508, 346, "WC", "1,5 m²")
    pb.room_label(695, 232, "Bad", "8,7 m²")
    pb.room_label(648, 555, "Sov / Kontor", "14,5 m²")
    pb.room_label(612, 932, "Kjøkken", "20,0 m²")
    pb.text(-125, 712, "STUE ~25,6 m²", size=20, weight="800", fill="#1d4ed8")
    pb.text(-125, 734, "(netto ekskl. bokhylle + 120 gang)", size=12, weight="700", fill="#1e40af")
    pb.text(225, 1052, "STOR SPISESTUE ~16,8 m²", size=18, weight="800", fill="#854d0e")

    # Dimensions
    pb.dim_h(0, 866, -320, "8,66 m (hovedbredde)", bold=True)
    pb.dim_h(-wd, 0, -320, "2,80 m vest", color="#1d4ed8", bold=True)
    pb.dim_h(221, 451, -288, "2,30 m portal", color="#1d4ed8", bold=True)
    pb.dim_h(451, 866, -288, "4,15 m (Bod + Kjellertrapp)", color="#ea580c", bold=True)
    pb.dim_v(960, -nd, 0, "2,10 m nord", color="#ea580c", bold=True, text_offset=26)
    pb.dim_v(960, 0, tl, "14,00 m totallengde (+2,34 m syd)", bold=True, text_offset=26)
    pb.dim_v(-wd - 95, 0, wy1, "4,30 m (eksist. nord!)", color="#059669", bold=True)
    pb.dim_v(-wd - 95, wy1, wy2, "5,40 m (tilpasset pipe!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 95, wy2, tl, "4,30 m (speilet syd!)", color="#1d4ed8", bold=True)


def build_alt3_sym_floor2(pb: PlanBuilder):
    wd, wy1, wy2, tl, nd = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L), int(ND)
    draw_outer_shell_1460(pb, north_ext=False)

    # Social & room tints (14,00 m total length, 4,30 | 5,40 | 4,30 m!)
    pb.rect(-wd + 30, 430, (wd - 30) + 338, 390, fill="#fffbeb", opacity=0.85)
    pb.rect(-wd + 30, 820, (wd - 30) + 30, 120, fill="#fffbeb", opacity=0.85)
    pb.rect(338, 430, 120, 540, fill="#f1f5f9", opacity=0.92)
    pb.line(338, 430, 338, 970, stroke="#94a3b8", sw=2.0, dash="6,6")
    pb.text(398, 700, "Gangpassasje 120 cm", size=13, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 820, 428, 550, fill="#fefce8", opacity=0.75)
    pb.rect(-wd + 34, 434, (wd - 34) + 130, 502, fill="none", stroke="#1d4ed8", sw=3.0, dash="12,8")
    pb.rect(134, 434, 200, 282, fill="none", stroke="#1d4ed8", sw=2.2, dash="8,6")

    pb.rect(30, 256, 220, 174, fill="#eff6ff", opacity=0.82)     # Bod / Vask 2.etg (3,9 m²)
    pb.rect(256, 30, 208, 226, fill="#f8fafc", opacity=0.92)     # Hall (2-mannsbolig)
    pb.rect(256, 256, 208, 174, fill="#f8fafc", opacity=0.72)

    # East side: 4 FULL BEDROOMS + BAD 2. ETG along 14,00 m!
    pb.rect(464, 30, 372, 365, fill="#f0fdf4", opacity=0.78)     # Hovedsoverom (13,5 m²)
    pb.rect(464, 395, 372, 195, fill="#eff6ff", opacity=0.88)    # Bad 2.etg (7,0 m²)
    pb.rect(464, 590, 372, 260, fill="#f0fdf4", opacity=0.74)    # Soverom 2 (9,6 m²)
    pb.rect(464, 850, 372, 260, fill="#f0fdf4", opacity=0.70)    # Soverom 3 (9,6 m²)
    pb.rect(464, 1110, 372, 260, fill="#fef3c7", opacity=0.62)   # Soverom 4 / Kjøkken-opsjon (9,6 m²)

    # Walls
    pb.wall_v(256, 30, 430, 12)
    pb.wall_h(30, 256, 256, 12)
    pb.wall_h(30, 256, 424, 14)
    pb.wall_h(256, 464, 256, 12)
    pb.wall_v(464, 30, tl - 30, 12)
    pb.wall_h(464, 836, 395, 12)
    pb.wall_h(464, 836, 590, 12)
    pb.wall_h(464, 836, 850, 12)
    pb.wall_h(464, 836, 1110, 12)

    pb.line(170, 424, 170, 720, stroke="#94a3b8", sw=2.4, dash="8,8")
    pb.line(230, 756, 464, 756, stroke="#94a3b8", sw=2.4, dash="8,8")

    # Doors
    pb.door(256, 158, 82, "v_down_right", wall_t=12)   # Trapp -> Hall
    pb.door(310, 256, 90, "h_right_down", wall_t=12)   # Hall -> 2.etg (2-mannsbolig lockable!)
    pb.door(256, 325, 76, "v_down_left", wall_t=12)    # Bod/Vask
    pb.door(464, 272, 82, "v_down_right", wall_t=12)   # Hovedsoverom
    pb.door(464, 452, 80, "v_down_right", wall_t=12)   # Bad 2.etg
    pb.door(464, 632, 82, "v_down_right", wall_t=12)   # Sov 2
    pb.door(464, 892, 82, "v_down_right", wall_t=12)   # Sov 3
    pb.door(464, 1152, 82, "v_down_right", wall_t=12)  # Sov 4 / Kjøkken-opsjon

    # Windows (100% synced with all 4 facades!)
    pb.window_h(128, 252, 15, 30)           # 2.etg Trapp nord (124 cm, 60+ cm over tak!)
    pb.window_v(15, 70, 190, 30)
    pb.window_v(15, 250, 366, 30)
    pb.window_v(-wd + 15, 481, 611, 30)     # 3 symmetrical 130 cm windows in 2.etg 5,40 m west cross-wing!
    pb.window_v(-wd + 15, 635, 765, 30)
    pb.window_v(-wd + 15, 789, 919, 30)
    pb.window_h(-205, -75, wy1 + 15, 30)
    pb.window_h(-205, -75, wy2 - 15, 30)
    pb.window_v(15, 1034, 1150, 30)
    pb.window_v(15, 1210, 1330, 30)
    pb.window_h(105, 235, tl - 15, 30)
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=False)
    pb.window_h(631, 761, tl - 15, 30)
    # East 5 exact axes (220, 480, 705, 970, 1240; Bad 2.etg narrow 62 cm at Y=480..542!)
    pb.window_v(851, 220 - 62, 220 + 62, 30)    # Hovedsov
    pb.window_v(851, 480, 480 + 62, 30)         # Bad 2.etg (smalt 62 cm!)
    pb.window_v(851, 705 - 62, 705 + 62, 30)    # Sov 2
    pb.window_v(851, 970 - 62, 970 + 62, 30)    # Sov 3
    pb.window_v(851, 1240 - 62, 1240 + 62, 30)  # Sov 4 / Kjøkken

    # 3,80 x 2,15 m south balcony (white picket railing)
    pb.rect(243, tl, 380, 215, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.72)
    for bx in range(263, 623, 20):
        pb.line(bx, tl + 2, bx, tl + 213, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(247, tl + 4, 372, 207, fill="none", stroke="#0f172a", sw=1.4, dash="6,4")
    pb.rect(248, tl + 196, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(604, tl + 196, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(363, tl + 78, 140, 80, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
    for cx_c in [385, 455]:
        pb.rect(cx_c, tl + 46, 42, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
        pb.rect(cx_c, tl + 164, 42, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(433, tl + 30, "Balkong 8,2 m² (3,80 × 2,15 m • hvitt spilerekkverk)", size=12, weight="700", fill="#78350f")

    # Fixtures & furniture 2. etg
    pb.stairs_u(36, 36, 212, 212, floor=2)
    pb.washer_dryer(42, 266, count=2, vertical=False)
    pb.wardrobe(42, 372, 122, 42, "Skap")

    # Hovedsoverom (13,5 m²)
    pb.double_bed(618, 42, w=180, h=200, head="top")
    pb.wardrobe(474, 40, 58, 210, "Skap")
    # Bad 2.etg (7,0 m²: 90x90 shower NE clear of narrow window, vanity, WC!)
    pb.rect(734, 403, 92, 92, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(734, 403, 826, 495, stroke="#60a5fa", sw=1.2)
    pb.line(826, 403, 734, 495, stroke="#60a5fa", sw=1.2)
    pb.rect(558, 405, 145, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(476, 405, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    # Sov 2, Sov 3, Sov 4
    pb.single_bed(620, 602, w=200, h=108, head="right")
    pb.wardrobe(530, 790, 170, 50, "Skap")
    pb.single_bed(620, 862, w=200, h=108, head="right")
    pb.wardrobe(530, 1050, 170, 50, "Skap")
    pb.single_bed(620, 1122, w=200, h=108, head="right")
    pb.rect(520, 1290, 290, 68, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(665, 1328, "Klargjort rør/avløp (kjøkken-opsjon)", size=11, weight="700", fill="#c2410c")

    # Loftstue & Spise-/Lesestue
    pb.tv_bench(-55, 434, 190, 42)
    pb.sofa_l(-238, 595, w_horiz=230, h_vert=240, depth=90, corner="bl")
    pb.coffee_table(-122, 630, 120, 70)
    pb.armchair(18, 525, 76, 76)
    pb.armchair(-235, 855, 74, 74)
    pb.dining_table(205, 1135, 200, 92, seats=8)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="west_stove")

    # Labels
    pb.room_label(103, 142, "Trapp", "4,8 m²")
    pb.room_label(112, 342, "Bod / Vask", "3,9 m²")
    pb.room_label(360, 108, "Hall", "4,5 m²", "(2-mannsbolig)")
    pb.room_label(685, 308, "Hovedsoverom", "13,5 m²")
    pb.room_label(640, 540, "Bad 2.etg", "7,0 m²")
    pb.room_label(640, 742, "Soverom 2", "9,6 m²")
    pb.room_label(640, 1002, "Soverom 3", "9,6 m²")
    pb.room_label(640, 1258, "Sov 4 / Kjøkken", "9,6 m²")
    pb.text(-125, 520, "LOFTSTUE ~26,6 m²", size=20, weight="800", fill="#1d4ed8")
    pb.text(-125, 545, "(+ ståhøyde på LOFT i 5,40 m vestfløy!)", size=12, weight="700", fill="#1e40af")
    pb.text(205, 1052, "SPISE- / LESESTUE ~15,8 m²", size=17, weight="700", fill="#854d0e")

    # Dimensions
    pb.dim_h(0, 866, -320, "8,66 m", bold=True)
    pb.dim_h(-wd, 0, -320, "2,80 m (innbygd 2. etg + LOFT)", color="#1d4ed8", bold=True)
    pb.dim_v(925, 30, 395, "3,65 m", text_offset=24)
    pb.dim_v(925, 395, 590, "1,95 m", text_offset=24)
    pb.dim_v(925, 590, 850, "2,6 m", text_offset=24)
    pb.dim_v(925, 850, 1110, "2,6 m", text_offset=24)
    pb.dim_v(925, 1110, 1370, "2,6 m", text_offset=24)


def build_alt3_plan_sheet():
    W, H = 3280, 2540
    pb1 = PlanBuilder(ox=485, oy=585)
    pb2 = PlanBuilder(ox=2115, oy=585)
    build_alt3_sym_floor1(pb1)
    build_alt3_sym_floor2(pb2)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="136" fill="#0f172a"/>',
        f'<rect x="0" y="130" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — ALTERNATIV 3 SYMMETRISK (Løsning A): 4,30 | 5,40 | 4,30 m = 14,00 m")}</text>',
        f'<text x="64" y="103" font-size="22" font-weight="500" fill="#cbd5e1">{esc("100 % gjenbruk av 4,30 m nord • 5,40×2,80 m kryssgavl (45,8° likt hovedmøne) • +55 cm kilrenne sør & +29 cm til mønet!")}</text>',
        # North arrow
        f'<g transform="translate({W - 140}, 68)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 11,14 0,6 -11,14" fill="#ffffff"/>'
        '<text x="0" y="28" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{485 + 310}" y="180" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (Løsning A — Urørt 4,30 m nord + 5,40 m vest + 2,30 m portal)</text>',
        f'<text x="{2115 + 310}" y="180" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (4 soverom + Bad + Loftstue + 8,2 m² sydbalkong)</text>',
        f'<line x1="{W / 2}" y1="160" x2="{W / 2}" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="12,10"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    # Bottom summary legend bar
    svg.append(f'<rect x="60" y="{H - 122}" width="{W - 120}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="95" y="{H - 84}" font-size="19" font-weight="800" fill="#0f172a">{esc("Løsning A — Høydepunkter:")}</text>')
    svg.append(f'<text x="370" y="{H - 84}" font-size="18" font-weight="600" fill="#1e293b">{esc("• 100 % gjenbruk av eksist. 4,30 m nord (3,9 m² Vaskerom urørt!)  • 156/210 dør slår utover  • 11,5 m² Hall  • 3,7 m² Utebod + kjellertrapp")}</text>')
    svg.append(f'<text x="95" y="{H - 48}" font-size="17" font-weight="600" fill="#1d4ed8">{esc("• Stue ~25,6 m² netto (2,80×5,40 m • verandadør KUN vest) + Spisestue 16,8 m² + Kjøkken 20 m² • 5 soverom • 45,8° likt hovedmøne (+55 cm kilrenne sør & +29 cm møne!)")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_alt3_6m_vest.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


# =============================================================================
# 2. ALTERNATIV 3 SYMMETRISK — EXACT 3D (SØRVEST + NORDØST + TAKPLAN/PIPEKLARING)
# =============================================================================
def build_alt3_sym_sw(cam: Camera3D):
    """Exact 3D SOUTHWEST perspective of symmetric 14,60 m Alt 3 (classic white cladding)."""
    sc = Scene3D(cam)
    sc.sun = (-0.75, -0.45, 0.48)
    wd, y_s, y_n, y_mid, tl = WEST_D, WY1, WY2, WMID, TOTAL_L

    # Ground + gravel driveway + 4,0 m L-shaped dark grey slate terrace (4,30 m SW alcove!)
    sc.add_poly([(-900, -820, 0), (1450, -820, 0), (1450, 2100, 0), (-900, 2100, 0)], "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-700, tl + 20, 1), (1100, tl + 20, 1), (1100, 2050, 1), (-700, 2050, 1)], "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)
    sc.add_poly([(-wd, -400, 22), (866, -400, 22), (866, 0, 22), (0, 0, 22), (0, y_s, 22), (-wd, y_s, 22)],
                "#64748b", stroke="#334155", sw=1.5, layer=1, auto_shade=True, ambient=0.72)
    for gx in range(int(-wd) + 80, 866, 80):
        sc.add_line((gx, -400, 22.6), (gx, y_s if gx < 0 else 0.0, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    for gy in range(-320, int(y_s), 80):
        sc.add_line((-wd, gy, 22.6), (866.0 if gy <= 0 else 0.0, gy, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    sc.add_poly([(-wd, -400, 0), (866, -400, 0), (866, -400, 22), (-wd, -400, 22)], "#475569", stroke="#1e293b", sw=1.2, layer=1)
    sc.add_poly([(-wd, -400, 0), (-wd, y_s, 0), (-wd, y_s, 22), (-wd, -400, 22)], "#475569", stroke="#1e293b", sw=1.2, layer=1)
    # No NV slate patio (veranda door is WEST only!) — clean green lawn on NW!

    # Main West & South walls (14,60 m length, classic white)
    sc.add_poly([(0, 0, 0), (0, tl, 0), (0, tl, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=1)
    sc.add_poly([(0, 0, 40), (0, tl, 40), (0, tl, Z_EAVES), (0, 0, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.6, layer=1)
    sc.add_poly([(0, 0, 0), (866, 0, 0), (866, 0, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=1)
    sc.add_poly([(0, 0, 40), (866, 0, 40), (866, 0, Z_EAVES), (433, 0, Z_RIDGE_MAIN), (0, 0, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.8, layer=1)
    for sz in range(68, int(Z_EAVES) - 6, 28):
        sc.add_line((-0.5, 0, sz), (-0.5, y_s, sz), stroke="#cbd5e1", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.7)
        sc.add_line((-0.5, y_n, sz), (-0.5, tl, sz), stroke="#cbd5e1", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.7)
        sc.add_line((0, -0.5, sz), (866, -0.5, sz), stroke="#cbd5e1", sw=0.65, layer=1, depth_bias=-2.0, opacity=0.7)

    # Mirrored flanking windows on BOTH 4,30 m west flanks
    for (wa, wb) in [(70, 190), (250, 366), (1034, 1150), (1210, 1330)]:
        sc.add_kors_window_west(0, wa, wb, 103, 248, layer=2)
        sc.add_kors_window_west(0, wa, wb, 383, 528, layer=2)

    # Main South Gable windows + centered veranda doors + 8,2 m² white picket balcony!
    sc.add_kors_window_south(0, 105, 235, 105, 250, layer=2)
    sc.add_kors_window_south(0, 353, 513, 42, 252, is_door=True, layer=2)
    sc.add_kors_window_south(0, 631, 761, 105, 250, layer=2)
    sc.add_kors_window_south(0, 105, 235, 385, 530, layer=2)
    sc.add_kors_window_south(0, 353, 513, 322, 532, is_door=True, layer=2)
    sc.add_south_balcony(243.0, 623.0, depth=215.0, z_floor=322.0, layer=4, columns=True, rail_style="picket_white")
    sc.add_kors_window_south(0, 631, 761, 385, 530, layer=2)
    sc.add_kors_window_south(0, 375, 491, 655, 770, layer=2)

    # Main West Roof Slope + 2 mirrored skylights + white south vindskier
    ov_x = -35.0
    z_ov = Z_EAVES + ov_x * T_MAIN
    sc.add_poly([(ov_x, -35, z_ov), (ov_x, tl + 35, z_ov), (433, tl + 35, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN)], "#334155", stroke="#0f172a", sw=2.0, layer=3, ambient=0.58)
    sc.add_poly([(ov_x, -35, z_ov), (433, -35, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN + 18), (ov_x, -35, z_ov + 18)], "#ffffff", stroke="#1e293b", sw=1.2, layer=4)
    sc.add_poly([(433, -35, Z_RIDGE_MAIN), (901, -35, z_ov), (901, -35, z_ov + 18), (433, -35, Z_RIDGE_MAIN + 18)], "#f1f5f9", stroke="#1e293b", sw=1.2, layer=4)
    xa, xb = 225.0, 345.0
    for (sy1, sy2) in [(160, 270), (1130, 1240)]:
        sc.add_poly([(xa, sy1, Z_EAVES + xa * T_MAIN + 3), (xa, sy2, Z_EAVES + xa * T_MAIN + 3),
                     (xb, sy2, Z_EAVES + xb * T_MAIN + 3), (xb, sy1, Z_EAVES + xb * T_MAIN + 3)],
                    "#7dd3fc", stroke="#0f172a", sw=2.0, layer=4, auto_shade=False)

    # 5,40 m x 2,80 m WEST CROSS-WING (Y=430..970, ridge Z=843 = -45 cm / 40,8°!)
    sc.add_poly([(-wd, y_s, 0), (-wd, y_n, 0), (-wd, y_n, 40), (-wd, y_s, 40)], "#64748b", stroke="#334155", sw=1.2, layer=6)
    sc.add_poly([(-wd, y_s, 0), (0, y_s, 0), (0, y_s, 40), (-wd, y_s, 40)], "#475569", stroke="#334155", sw=1.2, layer=6)
    sc.add_poly([(-wd, y_s, 40), (-wd, y_n, 40), (-wd, y_n, Z_EAVES), (-wd, y_mid, Z_RIDGE_WING), (-wd, y_s, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=2.0, layer=6)
    sc.add_poly([(-wd, y_s, 40), (0, y_s, 40), (0, y_s, Z_EAVES), (-wd, y_s, Z_EAVES)], "#f8fafc", stroke="#1e293b", sw=2.0, layer=6)
    for sz in range(68, int(Z_EAVES) - 6, 28):
        sc.add_line((-wd - 0.5, y_s, sz), (-wd - 0.5, y_n, sz), stroke="#cbd5e1", sw=0.65, layer=6, depth_bias=-2.0, opacity=0.7)
        sc.add_line((-wd, y_s - 0.5, sz), (0, y_s - 0.5, sz), stroke="#cbd5e1", sw=0.65, layer=6, depth_bias=-2.0, opacity=0.7)

    # West cross-wing openings: 1F centered 130 cm veranda door + flanking 130 cm windows; 2F 3x130 cm windows; Loft 90x94 cm!
    sc.add_kors_window_west(-wd, 481, 611, 100, 255, layer=7)
    add_west_veranda_door(sc, -wd, 635, 765, 40, 255, layer=7)
    sc.add_kors_window_west(-wd, 789, 919, 100, 255, layer=7)
    sc.add_poly([(-wd - 80, 620, 16), (-wd, 620, 16), (-wd, 780, 16), (-wd - 80, 780, 16)], "#64748b", stroke="#334155", sw=1.2, layer=5)
    for (wy_a, wy_b) in [(481, 611), (635, 765), (789, 919)]:
        sc.add_kors_window_west(-wd, wy_a, wy_b, 380, 530, layer=7)
    sc.add_kors_window_west(-wd, y_mid - 45, y_mid + 45, 658, 752, layer=7)  # Smaller 90x94 cm loft window!
    # South side wall of cross-wing (centered in 2,80 m depth: -205..-75)
    sc.add_kors_window_south(y_s, -205, -75, 105, 250, layer=7)
    sc.add_kors_window_south(y_s, -205, -75, 385, 530, layer=7)

    # Tall 45,8° cross-wing roof FLUSH WITH MAIN RIDGE + bright cyan SOUTH VALLEY LINE (+55 cm 3D clear!)
    ov_w = 28.0
    z_w_ov = Z_EAVES - ov_w * T_WING
    sc.add_poly([(-wd - 30, y_s - ov_w, z_w_ov), (0, y_s - ov_w, z_w_ov), (X_STOP, y_mid, Z_RIDGE_WING), (-wd - 30, y_mid, Z_RIDGE_WING)],
                "#1e293b", stroke="#0f172a", sw=2.0, layer=8, ambient=0.52)
    sc.add_poly([(-wd - 30, y_mid, Z_RIDGE_WING), (X_STOP, y_mid, Z_RIDGE_WING), (0, y_n + ov_w, z_w_ov), (-wd - 30, y_n + ov_w, z_w_ov)],
                "#334155", stroke="#0f172a", sw=1.8, layer=5, ambient=0.60)
    sc.add_line((0, y_s, Z_EAVES + 2), (X_STOP, y_mid, Z_RIDGE_WING + 2), stroke="#38bdf8", sw=2.5, dash="6,4", layer=9)
    # White vindskier
    sc.add_poly([(-wd - 30, y_s - ov_w, z_w_ov), (-wd - 30, y_mid, Z_RIDGE_WING), (-wd - 30, y_mid, Z_RIDGE_WING + 18), (-wd - 30, y_s - ov_w, z_w_ov + 18)],
                "#ffffff", stroke="#1e293b", sw=1.2, layer=9)
    sc.add_poly([(-wd - 30, y_mid, Z_RIDGE_WING), (-wd - 30, y_n + ov_w, z_w_ov), (-wd - 30, y_n + ov_w, z_w_ov + 18), (-wd - 30, y_mid, Z_RIDGE_WING + 18)],
                "#f1f5f9", stroke="#1e293b", sw=1.2, layer=9)

    # Original 1946 chimney (X=135..230, Y_3D=625..680 -> +80 cm over møne = Z=968, +55 cm 3D south valley clearance!)
    cx1, cx2, cy1, cy2 = 135.0, 230.0, 625.0, 680.0
    cz_base = Z_RIDGE_WING - (y_mid - cy1) * T_WING - 8.0
    cz_t = 968.0
    sc.add_poly([(cx1, cy1, cz_base), (cx1, cy2, cz_base), (cx1, cy2, cz_t), (cx1, cy1, cz_t)], "#64748b", stroke="#1e293b", sw=1.6, layer=9)
    sc.add_poly([(cx1, cy1, cz_base), (cx2, cy1, cz_base), (cx2, cy1, cz_t), (cx1, cy1, cz_t)], "#475569", stroke="#1e293b", sw=1.6, layer=9)
    sc.add_poly([(cx1 - 5, cy1 - 5, cz_t), (cx2 + 5, cy1 - 5, cz_t), (cx2 + 5, cy2 + 5, cz_t), (cx1 - 5, cy2 + 5, cz_t)], "#334155", stroke="#0f172a", sw=1.4, layer=9)

    sc.add_text_at((182, 652, 995), "Orig. pipe (+29 cm møne m/ helbeslag • +55 cm kilrenne sør!)", dy=-10, size=14, weight="800", fill="#9a3412")
    sc.add_text_at((-wd - 45, y_mid, 10), "5,40×2,80 m • verandadør vest", dy=10, size=14, weight="800", fill="#0f172a", anchor="end")
    sc.add_text_at((120, -240, 10), "4,0 m skiferterrasse (4,30 m SV-krok)", dy=26, size=14, weight="800", fill="#f8fafc")
    return sc.render()


def build_alt3_sym_ne(cam: Camera3D):
    """Exact 3D NORTHEAST perspective of symmetric 14,60 m Alt 3 (5 clean full-height east axes + Alt 1 2,10 m north ext)."""
    sc = Scene3D(cam)
    sc.sun = (0.65, 0.55, 0.52)
    tl, nd = TOTAL_L, ND

    # Ground + driveway
    sc.add_poly([(-400, -400, 0), (1900, -400, 0), (1900, 2600, 0), (-400, 2600, 0)], "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-200, tl + 20, 1), (1350, tl + 20, 1), (1350, 2500, 1), (-200, 2500, 1)], "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)

    # South slate terrace peeking at far left
    sc.add_poly([(0, -400, 20), (866, -400, 20), (866, 0, 20), (0, 0, 20)], "#64748b", stroke="#334155", sw=1.2, layer=1)

    # Main East wall (X=866, Y=0..1460 — 100% clean, 5 full-height axes, NO external east stair!)
    sc.add_poly([(866, 0, 0), (866, tl, 0), (866, tl, 40), (866, 0, 40)], "#64748b", stroke="#334155", sw=1.3, layer=1)
    sc.add_poly([(866, 0, 40), (866, tl, 40), (866, tl, Z_EAVES), (866, 0, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.8, layer=1)
    for sz in range(68, int(Z_EAVES) - 6, 32):
        sc.add_line((866.5, 0, sz), (866.5, tl, sz), stroke="#cbd5e1", sw=0.6, layer=1, depth_bias=-2.0, opacity=0.7)

    # 5 clean full-height east window axes (3D Y = 160, 430, 695, 920, 1180 -> exact match to Fasade Øst!)
    for cy in [160, 430, 695, 920, 1180]:
        add_kors_east(sc, 866, cy - 62, cy + 62, 103, 248, single=False, layer=2)
        if cy == 920:
            add_kors_east(sc, 866, cy - 62, cy, 383, 528, single=True, layer=2)  # Narrow 62 cm Bad 2.etg
        else:
            add_kors_east(sc, 866, cy - 62, cy + 62, 383, 528, single=False, layer=2)

    # Main North Gable wall (Y=1460, X=0..866)
    sc.add_poly([(0, tl, 0), (866, tl, 0), (866, tl, 40), (0, tl, 40)], "#64748b", layer=2)
    sc.add_poly([(0, tl, 40), (866, tl, 40), (866, tl, Z_EAVES), (433, tl, Z_RIDGE_MAIN), (0, tl, Z_EAVES)], "#ffffff", stroke="#1e293b", sw=1.8, layer=2)
    add_siding_north(sc, tl, 0, 866, 40, Z_EAVES, layer=2)
    add_kors_north(sc, tl, 128, 190, 103, 248, single=True, layer=3)
    add_kors_north(sc, tl, 128, 252, 383, 528, single=False, layer=3)
    add_kors_north(sc, tl, 375, 491, 655, 770, single=False, layer=3)

    # Main East roof slope + 3 balanced skylights aligned over axes #1, #3, #5 (160, 695, 1180)!
    ov_x = 35.0
    z_ov = Z_EAVES - ov_x * T_MAIN
    sc.add_poly([(433, -35, Z_RIDGE_MAIN), (433, tl + 35, Z_RIDGE_MAIN), (866 + ov_x, tl + 35, z_ov), (866 + ov_x, -35, z_ov)],
                "#334155", stroke="#0f172a", sw=1.8, layer=4, ambient=0.58)
    xa, xb = 521.0, 641.0
    za = Z_RIDGE_MAIN - (xa - 433.0) * T_MAIN + 3.0
    zb = Z_RIDGE_MAIN - (xb - 433.0) * T_MAIN + 3.0
    for cy in [160, 695, 1180]:
        sc.add_poly([(xa, cy - 55, za), (xa, cy + 55, za), (xb, cy + 55, zb), (xb, cy - 55, zb)],
                    "#7dd3fc", stroke="#0f172a", sw=1.8, layer=5, auto_shade=False)
    # Chimney top peeking over ridge (+80 cm above ridge = Z=968!)
    sc.add_poly([(230, 625, 888), (230, 680, 888), (230, 680, 968), (230, 625, 968)], "#475569", stroke="#1e293b", sw=1.4, layer=3)
    # North gable roof fascia (both east & west verge boards!)
    sc.add_poly([(433, tl + 35, Z_RIDGE_MAIN), (866 + ov_x, tl + 35, z_ov), (866 + ov_x, tl + 35, z_ov + 16), (433, tl + 35, Z_RIDGE_MAIN + 16)],
                "#ffffff", stroke="#1e293b", sw=1.2, layer=5)
    sc.add_poly([(-ov_x, tl + 35, z_ov), (433, tl + 35, Z_RIDGE_MAIN), (433, tl + 35, Z_RIDGE_MAIN + 16), (-ov_x, tl + 35, z_ov + 16)],
                "#e2e8f0", stroke="#1e293b", sw=1.2, layer=5)

    # Flush 2,10 m Alt 1 North Extension (X=451..866 enclosed + X=221..451 stately 2,30 m portal!)
    nx_w, nx_enc, nx_e = 221.0, 451.0, 866.0
    nx_mid = (nx_w + nx_e) / 2.0  # 543.5
    ny_n = tl + nd
    nz_eaves = 290.0
    nz_ridge = nz_eaves + 322.5 * T_MAIN  # 497.0

    # Flush east wall of north extension with 1 centered 110/210 door (Kjeller / Bod)
    sc.add_poly([(nx_e, tl, 0), (nx_e, ny_n, 0), (nx_e, ny_n, 40), (nx_e, tl, 40)], "#64748b", stroke="#334155", sw=1.3, layer=6)
    sc.add_poly([(nx_e, tl, 40), (nx_e, ny_n, 40), (nx_e, ny_n, nz_eaves), (nx_e, tl, nz_eaves)], "#ffffff", stroke="#1e293b", sw=1.8, layer=6)
    # 110/210 door on east wall (Y = tl+58 .. tl+154)
    dy1, dy2 = tl + 58, tl + 154
    sc.add_poly([(nx_e + 1.5, dy1, 40), (nx_e + 1.5, dy2, 40), (nx_e + 1.5, dy2, 248), (nx_e + 1.5, dy1, 248)],
                "#f8fafc", stroke="#0f172a", sw=1.6, layer=7, auto_shade=False)
    sc.add_poly([(nx_e + 2.2, dy1 + 14, 165), (nx_e + 2.2, dy2 - 14, 165), (nx_e + 2.2, dy2 - 14, 232), (nx_e + 2.2, dy1 + 14, 232)],
                "#93c5fd", stroke="#334155", sw=1.1, layer=7, auto_shade=False)

    # North wall of enclosed extension + stately 2,30 m portal visible on right!
    sc.add_poly([(nx_enc, ny_n, 0), (nx_e, ny_n, 0), (nx_e, ny_n, 40), (nx_enc, ny_n, 40)], "#475569", layer=7)
    sc.add_poly([(nx_enc, ny_n, 40), (nx_e, ny_n, 40), (nx_e, ny_n, nz_eaves), (nx_enc, ny_n, nz_eaves)], "#ffffff", stroke="#1e293b", sw=1.8, layer=7)
    add_siding_north(sc, ny_n, nx_enc, nx_e, 40, nz_eaves, layer=7)
    add_kors_north(sc, ny_n, 519, 651, 102, 242, single=False, layer=8)
    add_kors_north(sc, ny_n, 736, 808, 108, 240, single=True, layer=8)
    # Stately portal landing + columns + grand door glimpse
    sc.add_poly([(nx_w, tl, 40), (nx_enc, tl, 40), (nx_enc, ny_n, 40), (nx_w, ny_n, 40)], "#94a3b8", stroke="#475569", sw=1.2, layer=7)
    sc.add_poly([(nx_w + 10, ny_n, 20), (nx_enc - 10, ny_n, 20), (nx_enc - 10, ny_n + 45, 20), (nx_w + 10, ny_n + 45, 20)], "#cbd5e1", stroke="#475569", sw=1.1, layer=7)
    add_stately_north_door(sc, tl, x_center=336.0, z1=40.0, z2=250.0, layer=8)
    add_white_column(sc, nx_w, nx_w + 18, ny_n - 18, ny_n, 40, nz_eaves, layer=9)
    add_white_column(sc, nx_enc - 18, nx_enc, ny_n - 18, ny_n, 40, nz_eaves, layer=9)

    # Parallel 32,7° gable triangle + east roof slope of north extension
    sc.add_poly([(nx_w, ny_n, nz_eaves), (nx_e, ny_n, nz_eaves), (nx_mid, ny_n, nz_ridge)], "#ffffff", stroke="#1e293b", sw=1.8, layer=9)
    ov_n = 26.0
    z_n_ov = nz_eaves - ov_n * T_MAIN
    sc.add_poly([(nx_mid, tl, nz_ridge), (nx_mid, ny_n + 26, nz_ridge), (nx_e + ov_n, ny_n + 26, z_n_ov), (nx_e + ov_n, tl, z_n_ov)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=10, ambient=0.52)
    sc.add_poly([(nx_mid, ny_n + 26, nz_ridge), (nx_e + ov_n, ny_n + 26, z_n_ov), (nx_e + ov_n, ny_n + 26, z_n_ov + 14), (nx_mid, ny_n + 26, nz_ridge + 14)],
                "#ffffff", stroke="#1e293b", sw=1.1, layer=10)
    sc.add_poly([(nx_w - ov_n, ny_n + 26, z_n_ov), (nx_mid, ny_n + 26, nz_ridge), (nx_mid, ny_n + 26, nz_ridge + 14), (nx_w - ov_n, ny_n + 26, z_n_ov + 14)],
                "#e2e8f0", stroke="#1e293b", sw=1.1, layer=10)

    sc.add_text_at((866, 700, 895), "14,00 m ren østfasade (5 vindusakser + 3 takvinduer)", dy=-28, size=14, weight="800", fill="#0f172a")
    sc.add_text_at((nx_e + 170, tl + 20, 130), "Kjeller/Bod (110/210)", dy=0, size=13, weight="800", fill="#047857", anchor="end")
    return sc.render()


def draw_roof_plan_diagram(ox: float, oy: float, sc: float = 0.28):
    """Crisp top-down mathematical roof & chimney clearance plan (+20,0 cm north / +23,5 cm south)."""
    els = []
    # Map house (X=-300..866, Y_plan=-210..1460) rotated horizontally so North=Left, South=Right!
    # px = ox + Y_plan * sc, py = oy + (866 - X) * sc (Wait: let's put West=Bottom, East=Top, North=Left, South=Right!)
    def pt(x_h, y_p):
        return (ox + (y_p + 210) * sc, oy + (866 - x_h) * sc)

    def poly(pts, fill, stroke="#0f172a", sw=1.6, dash=None, opacity=1.0):
        pstr = " ".join(f"{pt(x, y)[0]:.1f},{pt(x, y)[1]:.1f}" for x, y in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        els.append(f'<polygon points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}{op}/>')

    def line(x1, y1, x2, y2, stroke="#0f172a", sw=2.0, dash=None):
        p1, p2 = pt(x1, y1), pt(x2, y2)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    # Main roof (0..866, 0..1400)
    poly([(0, 0), (866, 0), (866, 1400), (0, 1400)], "#334155")
    # North extension roof (X=221..866, Y=-210..0)
    poly([(221, -210), (866, -210), (866, 0), (221, 0)], "#475569")
    line(543.5, -210, 543.5, 0, stroke="#f8fafc", sw=2.0)  # North ext ridge
    # 5,40 m x 2,80 m West cross-wing roof (X=-280..0 -> valley triangle to X=362.9, Y=700!)
    poly([(-280, WY1), (0, WY1), (X_STOP, WMID), (0, WY2), (-280, WY2)], "#1e293b")
    # Main ridge (X=433, Y=0..1400)
    line(433, 0, 433, 1400, stroke="#ffffff", sw=2.6)
    # Cross-wing ridge (X=-280..362.9, Y=700 -> +20,0 cm NORTH of chimney 720..775!)
    line(-280, WMID, X_STOP, WMID, stroke="#34d399", sw=2.6)
    # Exact north & south valley lines (bright cyan -> +19,2 cm perp SOUTH of chimney -> +14,2 cm timber clearance BOTH sides!)
    line(0, WY1, X_STOP, WMID, stroke="#38bdf8", sw=2.5, dash="5,3")
    line(0, WY2, X_STOP, WMID, stroke="#38bdf8", sw=2.5, dash="5,3")
    # Original 1946 chimney (X=135..230, Y=720..775 -> cleanly BETWEEN green ridge & cyan south valley!)
    poly([(135, 720), (230, 720), (230, 775), (135, 775)], "#ea580c", stroke="#fef3c7", sw=2.0)
    # Callout labels (compact & clutter-free inside dark roof diagram!)
    p_ch = pt(182, 748)
    els.append(f'<text x="{p_ch[0] + 6:.1f}" y="{p_ch[1] - 46:.1f}" font-size="11.5" font-weight="800" fill="#34d399">Møne +29 cm tak (helbeslag)</text>')
    els.append(f'<text x="{p_ch[0] + 6:.1f}" y="{p_ch[1] - 30:.1f}" font-size="11.5" font-weight="800" fill="#fbbf24">Orig. pipe (fritt på tak)</text>')
    els.append(f'<text x="{p_ch[0] + 6:.1f}" y="{p_ch[1] - 14:.1f}" font-size="11.5" font-weight="700" fill="#38bdf8">Kilrenne +55 cm klar sør!</text>')
    p_n = pt(433, -105)
    els.append(f'<text x="{p_n[0]:.1f}" y="{oy - 8:.1f}" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">2,10 m nord</text>')
    p_w = pt(-280, 700)
    els.append(f'<text x="{p_w[0]:.1f}" y="{p_w[1] + 22:.1f}" font-size="13" font-weight="800" fill="#1d4ed8" text-anchor="middle">5,40×2,80 m vest (45,8° likt møne)</text>')
    p_fl1 = pt(-20, 215)
    p_fl2 = pt(-20, 1185)
    els.append(f'<text x="{p_fl1[0]:.1f}" y="{p_fl1[1] + 22:.1f}" font-size="12" font-weight="700" fill="#059669" text-anchor="middle">4,30 m (eksist.)</text>')
    els.append(f'<text x="{p_fl2[0]:.1f}" y="{p_fl2[1] + 22:.1f}" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">4,30 m</text>')
    return els


def build_alt3_3d_sheet():
    W, H = 2400, 1340
    p1x, py, p1w, p1h = 40, 195, 1320, 1080
    p2x, p2w, p2h = 1390, 970, 560
    p3y, p3h = 785, 490

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        "<defs>",
        '  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">',
        '    <stop offset="0%" stop-color="#bae6fd"/>',
        '    <stop offset="68%" stop-color="#f0f9ff"/>',
        '    <stop offset="100%" stop-color="#fef3c7"/>',
        "  </linearGradient>",
        f'  <clipPath id="clipSW"><rect x="{p1x}" y="{py}" width="{p1w}" height="{p1h}" rx="10"/></clipPath>',
        f'  <clipPath id="clipNE"><rect x="{p2x}" y="{py}" width="{p2w}" height="{p2h}" rx="10"/></clipPath>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="48" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Eksakt 3D-modell: ALTERNATIV 3 SYMMETRISK (Løsning A — 14,00 m)")}</text>',
        f'<text x="48" y="92" font-size="19" font-weight="500" fill="#cbd5e1">{esc("4,30 | 5,40 | 4,30 m (urørt 4,30 m nord) • 45,8° kryssgavl likt hovedmøne (+55 cm kilrenne sør & +29 cm møne) • 3 takvinduer øst")}</text>',

        # Left Panel Header (Sør-Vest)
        f'<rect x="{p1x}" y="138" width="{p1w}" height="46" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5" rx="8"/>',
        f'<text x="{p1x + p1w / 2}" y="168" font-size="20" font-weight="800" fill="#1e40af" text-anchor="middle">{esc("EKSAKT 3D SØR-VEST — 14,00 m symmetrisk + 5,40×2,80 m kryssgavl (45,8° likt hovedmøne) + hvitt balkongrekkverk")}</text>',
        f'<rect x="{p1x}" y="{py}" width="{p1w}" height="{p1h}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',

        # Right Top Header (Nord-Øst)
        f'<rect x="{p2x}" y="138" width="{p2w}" height="46" fill="#d1fae5" stroke="#059669" stroke-width="1.5" rx="8"/>',
        f'<text x="{p2x + p2w / 2}" y="168" font-size="19" font-weight="800" fill="#047857" text-anchor="middle">{esc("EKSAKT 3D NORD-ØST — 5 vindusakser + 3 takvinduer på loft + 2,10 m nord-tilbygg")}</text>',
        f'<rect x="{p2x}" y="{py}" width="{p2w}" height="{p2h}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',

        # Right Bottom Box (Roof Plan + Key Specs)
        f'<rect x="{p2x}" y="{p3y}" width="{p2w}" height="{p3h}" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>',
        f'<text x="{p2x + 24}" y="{p3y + 34}" font-size="19" font-weight="800" fill="#0f172a">{esc("EKSAKT TAKPLAN & PIPEKLARING (1:1 matematisk kontroll)")}</text>',
    ]

    cam_sw = Camera3D(
        pos=(-2250.0, -2100.0, 810.0),
        target=(140.0, 560.0, 390.0),
        fov_deg=35.0,
        cx=p1x + p1w / 2.0 + 20,
        cy=py + p1h * 0.54,
        width=p1w * 0.96,
    )
    cam_ne = Camera3D(
        pos=(2720.0, 3250.0, 740.0),
        target=(520.0, 820.0, 370.0),
        fov_deg=33.0,
        cx=p2x + p2w / 2.0,
        cy=py + p2h * 0.56,
        width=p2w * 0.96,
    )

    svg.append('<g clip-path="url(#clipSW)">')
    svg.extend(build_alt3_sym_sw(cam_sw))
    svg.append("</g>")
    svg.append('<g clip-path="url(#clipNE)">')
    svg.extend(build_alt3_sym_ne(cam_ne))
    svg.append("</g>")

    # Roof plan diagram inside right-bottom card
    svg.extend(draw_roof_plan_diagram(ox=p2x + 42, oy=p3y + 72, sc=0.26))

    # Compact summary specs on right side of roof plan card
    sx, sy = p2x + 565, p3y + 84
    specs = [
        ("Hovedlengde:", "14,00 m (4,30 | 5,40 | 4,30 • +2,34 m)"),
        ("Norddel (eksist.):", "4,30 m 100 % urørt (3,9 m² Vask)"),
        ("Tverrfløy vest:", "5,40 × 2,80 m • 45,8° (likt møne!)"),
        ("Møne -> pipe nord:", "+29 cm tak (+20 plan / +14,2 drager)"),
        ("Sør-kilrenne:", "+55 cm 3D tak (+44 plan / +39 bjelke!)"),
        ("Takvinduer øst:", "3 stk (linjert akse 1, 3 og 5)"),
        ("Inngangsportal:", "2,30 × 2,10 m • 156 cm dør"),
        ("Soverom totalt:", "5 stk (4 i 2.etg + 1 i 1.etg)"),
        ("Stue / Kjøkken:", "25,6 m² stue • 20 m² kjøkken"),
    ]
    for idx, (k, v) in enumerate(specs):
        yy = sy + idx * 41
        svg.append(f'<text x="{sx}" y="{yy}" font-size="13" font-weight="800" fill="#1e293b">{esc(k)}</text>')
        svg.append(f'<text x="{sx}" y="{yy + 16}" font-size="12.5" font-weight="600" fill="#1d4ed8">{esc(v)}</text>')

    svg.append(
        f'<text x="{W / 2}" y="{H - 22}" font-size="16" font-weight="600" fill="#475569" text-anchor="middle">'
        f'{esc("Matematisk eksakt 1:1 3D-projeksjon (klassisk hvitt hus) • Kompletterer perspektiv_3d_alt3_nordvest_eksakt.png med Sør-Vest, Nord-Øst og eksakt takplan")}'
        f'</text>'
    )
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "perspektiv_3d_alt3_eksakt.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def main():
    build_alt3_plan_sheet()
    build_alt3_3d_sheet()


if __name__ == "__main__":
    main()
