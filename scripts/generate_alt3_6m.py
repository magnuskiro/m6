#!/usr/bin/env python3
"""
Generate complete architectural package for Myrteveien 6 — ALTERNATIV 3:
  - 6,00 m wide x 3,00 m deep west cross-wing (y = 4,10 .. 10,10 m -> 4,10 | 6,00 | 1,56 m)
  - Cross-wing ridge pulled all the way up to 50 cm below main ridge (Z = 8,38 m vs 8,88 m -> 37,2° pitch)
  - Exact 3D valley clearance:
      * South valley clears original 1946 chimney (x=135..230, y=720..775) by 31,1 cm perpendicular (41 cm along Y)!
      * North valley clears chimney by 88,4 cm perpendicular!
      * Chimney penetrates cleanly through cross-wing south roof slope just 10 cm south of cross-wing ridge (Z=8,09 m)
  - Full standing loft bonus space into west cross-wing with centered west loft gable window!
  - 2,50 m 1-story north extension (6 m² Vindfang + 6 m² Vaskerom + moved-north east basement stair 1,43 m clear of Sov 1.etg)
  - Shared NW veranda door + full flush NW slate patio (3,00 x 4,10 m) & 4,0 m L-shaped south/SW slate terrace
  - Classic white wooden picket balcony railing ("white picket fence") on 3,80 x 2,15 m 2nd-floor south balcony
  - 4-corner exact 3D perspective rendered in classic Norwegian DARK BLUE cladding with CRISP WHITE trim & vindskier!

Outputs:
  1. assets/images/drawings/plan_alt3_6m_vest.svg
  2. assets/images/drawings/fasader_alt3_alle4.svg
  3. assets/images/drawings/perspektiv_3d_alt3_eksakt.svg
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import (
    PlanBuilder,
    draw_outer_shell,
    draw_shared_east_floor1,
    draw_shared_east_floor2,
    draw_slate_terraces_floor1,
    make_sheet,
)
from generate_fasader_alle4 import ElevDraw, draw_east, draw_north, draw_south, esc
from generate_3d_perspektiv_eksakt import Camera3D, Scene3D
from generate_3d_perspektiv_nordvest import add_kors_north, add_siding_north
from generate_all4_3d_refs import add_kors_east
from generate_3d_perspektiv_nordost_alt2 import add_top_third_east

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# Alt 3 locked geometry constants (cm)
WEST_D = 300.0
WY1 = 410.0          # 4,10 m from main north wall
WY2 = 1010.0         # 10,10 m from main north wall (width = 6,00 m; south flank = 1,56 m)
WING_MID_PLAN = 710.0
# In 3D world coords (Y=0 at south wall, Y=1166 at north wall):
Y_S_3D = 1166.0 - WY2   # 156.0 cm from south wall
Y_N_3D = 1166.0 - WY1   # 756.0 cm from south wall
Y_MID_3D = (Y_S_3D + Y_N_3D) / 2.0  # 456.0 cm
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN  # 888.0 cm
Z_RIDGE_WING = Z_RIDGE_MAIN - 50.0       # 838.0 cm (EXACTLY 50 cm below main ridge!)
T_WING = (Z_RIDGE_WING - Z_EAVES) / 300.0  # 0.760 -> 37.23°
WING_DEG = math.degrees(math.atan(T_WING))
X_STOP = (Z_RIDGE_WING - Z_EAVES) / T_MAIN  # 355.1 cm


# =============================================================================
# 1. ALTERNATIV 3 — 1:50 FLOOR PLANS (1. ETG & 2. ETG)
# =============================================================================
def build_alt3_floor1(pb: PlanBuilder):
    west_d, wy1, wy2 = int(WEST_D), int(WY1), int(WY2)
    draw_slate_terraces_floor1(pb, west_d, wy1, wy2)
    draw_outer_shell(pb, west_d, wy1, wy2, north_ext=True, north_depth=250)

    # Social & hall tints — strictly exclude 30 cm Bokhylle (x=428..458) + 120 cm Gangpassasje (x=308..428)
    pb.rect(-west_d + 30, 440, (west_d - 30) + 308, 352, fill="#fffbeb", opacity=0.85)  # Stue nord-del (y=440..792)
    pb.rect(-west_d + 30, 792, (west_d - 30) + 30, 188, fill="#fffbeb", opacity=0.85)   # Vestfløy sør-del (y=792..980)
    pb.rect(308, 440, 120, 352, fill="#f1f5f9", opacity=0.92)                           # Gangpassasje 120 cm
    pb.line(308, 440, 308, 792, stroke="#94a3b8", sw=2.0, dash="6,6")
    pb.text(368, 625, "Gangpassasje 120 cm", size=13, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 792, 428, 344, fill="#fefce8", opacity=0.75)                            # Spisestue
    # Dashed net living rectangle (6,00 m wide wing -> huge 5,40 m internal N-S span!)
    pb.rect(-west_d + 34, 444, (west_d - 34) + 130, 532, fill="none", stroke="#1d4ed8", sw=3.2, dash="12,8")
    pb.rect(134, 444, 170, 272, fill="none", stroke="#1d4ed8", sw=2.2, dash="8,6")
    pb.rect(30, 256, 220, 178, fill="#eff6ff", opacity=0.85)                            # Garderobe / Teknisk bod (3,9 m²)
    pb.rect(256, 30, 202, 410, fill="#f8fafc", opacity=0.85)                            # Gang

    # Shared east side + 2,50 m north extension (6 m² Vindfang + 6 m² Vaskerom + moved-north east basement stair!)
    draw_shared_east_floor1(pb, north_vaskerom=True, north_depth=250)

    # NW stairwell + Garderobe/Bod (y=256..434)
    pb.wall_v(256, 30, 440, 12)
    pb.wall_h(30, 256, 256, 12)
    pb.wall_h(30, 256, 434, 14)  # TV wall north of living!
    pb.rect(249, 40, 14, 92, fill="#ffffff")
    pb.door(256, 162, 82, "v_down_right", wall_t=12)
    pb.door(256, 332, 80, "v_down_left", wall_t=12)

    # Bearing beam dashed lines
    pb.line(170, 434, 170, 720, stroke="#94a3b8", sw=2.5, dash="8,8")
    pb.line(230, 756, 464, 756, stroke="#94a3b8", sw=2.5, dash="8,8")

    # Windows & north veranda door (6,00 m west gable -> 3 crisp symmetrical kors-sprosse windows OR 2 wide + 1 south!)
    # Two generous wide paired windows centered in upper/lower lounge + third symmetrical dining window (3 equal bays along 6,00 m!)
    pb.window_v(-west_d + 15, 470, 610, 30)  # Vestfløy vindu 1 (nord)
    pb.window_v(-west_d + 15, 640, 780, 30)  # Vestfløy vindu 2 (midt)
    pb.window_v(-west_d + 15, 810, 950, 30)  # Vestfløy vindu 3 (sør)
    pb.window_h(-215, -85, wy2 - 15, 30)     # Vestfløy sørvindu (ut mot 4 m skiferterrasse!)
    pb.double_terrace_door_h(-150, wy1 + 15, 150, wall_t=30, swing_down=False)  # Verandadør NORD -> full NV skiferplatting!
    pb.window_h(105, 235, 1151, 30)          # Spisestue sør
    pb.window_v(15, 90, 195, 30)             # Trapp vest
    pb.window_v(15, 285, 357, 30)            # Garderobe/Bod vest

    # Fixtures & generous furniture
    pb.stairs_u(36, 36, 212, 212)
    pb.wardrobe(38, 268, 155, 52, "Gard. / Tekn.")
    pb.wardrobe(38, 376, 155, 50, "Skap / Bod")
    pb.dining_table(195, 985, 220, 95, seats=8)
    pb.tv_bench(-55, 444, 190, 42)
    pb.sofa_l(-255, 620, w_horiz=245, h_vert=250, depth=92, corner="bl")
    pb.coffee_table(-130, 655, 125, 72)
    pb.armchair(18, 545, 76, 76)
    pb.armchair(-245, 895, 76, 76)           # Ekstra lesekrok i sørvest-enden av 6 m-fløyen!
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="west_insert")

    # Roof valley reference overlay (subtle dashed blue lines showing exact 31 cm chimney clearance!)
    pb.line(0, wy2, X_STOP, WING_MID_PLAN, stroke="#1d4ed8", sw=1.8, dash="6,6", opacity=0.55)
    pb.line(0, wy1, X_STOP, WING_MID_PLAN, stroke="#1d4ed8", sw=1.8, dash="6,6", opacity=0.55)
    pb.text(280, 822, "Gradrenne sør (31 cm klar av pipe!)", size=11, weight="700", fill="#1d4ed8")

    # Labels
    pb.room_label(106, 142, "Trapp", "4,8 m²")
    pb.room_label(112, 348, "Gard./Bod", "3,9 m²")
    pb.text(362, 295, "Gang", size=20, weight="700", fill="#475569")
    pb.text(-135, 535, "STUE ~28,5 m²", size=22, weight="800", fill="#1d4ed8")
    pb.text(-135, 561, "(netto ekskl. bokhylle + 120 gang)", size=13, weight="700", fill="#1e40af")
    pb.text(195, 882, "SPISESTUE ~13,5 m²", size=19, weight="700", fill="#854d0e")

    # Dimensions
    pb.dim_h(0, 866, -280, "8,66 m (eksisterende bredde)", bold=True)
    pb.dim_h(-west_d, 0, -280, "3,00 m ny vest", color="#1d4ed8", bold=True)
    pb.dim_v(1085, -250, 0, "2,50 m nord", color="#ea580c", bold=True, text_offset=26)
    pb.dim_v(1085, 0, 1166, "11,66 m (eksisterende lengde — INGEN syd-tilbygg)", bold=True, text_offset=26)
    pb.dim_v(-west_d - 65, 0, wy1, "4,10 m (nord)", color="#475569")
    pb.dim_v(-west_d - 65, wy1, wy2, "6,00 m (tverrfløy — møne -50 cm!)", color="#1d4ed8", bold=True)
    pb.dim_v(-west_d - 65, wy2, 1166, "1,56 m", color="#475569")


def build_alt3_floor2(pb: PlanBuilder):
    west_d, wy1, wy2 = int(WEST_D), int(WY1), int(WY2)
    draw_outer_shell(pb, west_d, wy1, wy2, north_ext=False, north_depth=250)

    pb.rect(-west_d + 30, 440, (west_d - 30) + 338, 352, fill="#fffbeb", opacity=0.85)
    pb.rect(-west_d + 30, 792, (west_d - 30) + 30, 188, fill="#fffbeb", opacity=0.85)
    pb.rect(338, 440, 120, 402, fill="#f1f5f9", opacity=0.92)
    pb.line(338, 440, 338, 842, stroke="#94a3b8", sw=2.0, dash="6,6")
    pb.text(398, 640, "Gangpassasje 120 cm", size=13, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 792, 428, 344, fill="#fefce8", opacity=0.75)
    pb.rect(-west_d + 34, 444, (west_d - 34) + 130, 532, fill="none", stroke="#1d4ed8", sw=3.2, dash="12,8")
    pb.rect(134, 444, 200, 272, fill="none", stroke="#1d4ed8", sw=2.2, dash="8,6")
    pb.rect(30, 256, 220, 178, fill="#eff6ff", opacity=0.8)
    pb.rect(256, 30, 202, 226, fill="#f8fafc", opacity=0.9)
    pb.rect(256, 256, 202, 184, fill="#f8fafc", opacity=0.7)

    draw_shared_east_floor2(pb)

    pb.wall_v(256, 30, 440, 12)
    pb.wall_h(30, 256, 256, 12)
    pb.wall_h(30, 256, 434, 14)
    pb.wall_h(256, 464, 256, 12)
    pb.line(170, 434, 170, 720, stroke="#94a3b8", sw=2.5, dash="8,8")
    pb.line(230, 756, 464, 756, stroke="#94a3b8", sw=2.5, dash="8,8")

    pb.door(256, 158, 82, "v_down_right", wall_t=12)
    pb.door(310, 256, 90, "h_right_down", wall_t=12)
    pb.door(256, 332, 80, "v_down_left", wall_t=12)

    pb.window_v(-west_d + 15, 470, 610, 30)
    pb.window_v(-west_d + 15, 640, 780, 30)
    pb.window_v(-west_d + 15, 810, 950, 30)
    pb.window_h(-215, -85, wy2 - 15, 30)
    pb.window_h(-215, -85, wy1 + 15, 30)
    pb.window_h(105, 235, 1151, 30)
    pb.double_terrace_door_h(433, 1151, 160, wall_t=30, swing_down=False)
    pb.window_h(631, 761, 1151, 30)

    # 3,80 x 2,15 m south balcony
    pb.rect(243, 1166, 380, 215, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.72)
    for bx in range(263, 623, 20):
        pb.line(bx, 1168, bx, 1379, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(247, 1170, 372, 207, fill="none", stroke="#0f172a", sw=1.4, dash="6,4")
    pb.rect(248, 1362, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(604, 1362, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(363, 1244, 140, 80, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
    for cx_c in [385, 455]:
        pb.rect(cx_c, 1212, 42, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
        pb.rect(cx_c, 1330, 42, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(433, 1196, "Balkong 8,2 m² (3,80 × 2,15 m • hvitt spilerekkverk)", size=12, weight="700", fill="#78350f")

    pb.window_v(15, 90, 195, 30)
    pb.window_v(15, 285, 357, 30)

    pb.stairs_u(36, 36, 212, 212, floor=2)
    pb.washer_dryer(42, 270, count=2, vertical=False)
    pb.wardrobe(42, 376, 122, 46, "Skap")
    pb.tv_bench(-55, 444, 190, 42)
    pb.sofa_l(-255, 620, w_horiz=245, h_vert=250, depth=92, corner="bl")
    pb.coffee_table(-130, 655, 125, 72)
    pb.armchair(18, 545, 76, 76)
    pb.armchair(-245, 895, 76, 76)
    pb.dining_table(200, 985, 180, 90, seats=6)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="west_stove")

    pb.room_label(103, 142, "Trapp", "4,8 m²")
    pb.room_label(112, 352, "Bod / Vask", "3,6 m²")
    pb.room_label(362, 102, "Hall", "4,5 m²", "(2-mannsbolig)")
    pb.text(-135, 535, "LOFTSTUE ~29,5 m²", size=20, weight="800", fill="#1d4ed8")
    pb.text(-135, 561, "(+ bonus full ståhøyde på LOFT i 6 m vestfløy!)", size=13, weight="700", fill="#1e40af")

    pb.dim_h(0, 866, -280, "8,66 m", bold=True)
    pb.dim_h(-west_d, 0, -280, "3,00 m (innbygd 2. etg + LOFT)", color="#1d4ed8", bold=True)
    pb.dim_v(925, 30, 392, "3,6 m", text_offset=24)
    pb.dim_v(925, 392, 598, "2,0 m", text_offset=24)
    pb.dim_v(925, 598, 842, "2,4 m", text_offset=24)
    pb.dim_v(925, 842, 1136, "2,9 m", text_offset=24)


# =============================================================================
# 2. ALTERNATIV 3 — ALL 4 ARCHITECTURAL FACADES
# =============================================================================
def draw_west_alt3(d: ElevDraw):
    """FASADE VEST — Alt 3 (4,10 | 6,00 | 1,56 m; ridge Z=8,38 m = 50 cm below main ridge!)."""
    d.rect(-260, -1020, 1520, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-260, 0, 1520, 42, fill="#dcfce7", opacity=0.8)
    d.line(-260, 0, 1260, 0, stroke="#15803d", sw=3)

    # 2,50 m 1-story north extension (left, y=-250..0)
    nd = 250
    d.rect(-nd, -290, nd, 290, fill="#f8fafc", stroke="#334155", sw=2)
    d.siding(-nd, -290, nd, 250)
    d.rect(-nd, -40, nd, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.rect(-nd + 12, -285, 16, 245, fill="#ffffff", stroke="#334155", sw=1.6)
    d.solid_door(-nd + 68, -248, 105, 208, glass_top=True)
    d.poly([(-nd - 18, -285), (0, -285), (0, -494), (-nd - 18, -494)], fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(-470, -285, 30):
        d.line(-nd - 15, ry, -2, ry, stroke="#334155", sw=1)
    d.text(-nd / 2 + 12, -262, "Inngang 140/210", size=11, weight="700", fill="#475569")

    # Main wall (0..1166)
    d.rect(0, -610, 1166, 610, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -610, 1166, 570)
    d.rect(0, -40, 1166, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main roof (32,7°, ridge -888)
    d.poly([(-35, -600), (1201, -600), (1201, -888), (-35, -888)], fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-32, ry, 1198, ry, stroke="#334155", sw=1)
    d.rect(145, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)

    # Original chimney (y=720..775) rising cleanly through south roof slope of 6 m cross-wing!
    d.rect(720, -920, 55, 145, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(714, -930, 67, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(748, -948, "Orig. pipe (på tverrfløy-tak, 31 cm klar av gradrenne!)", size=12, weight="700", fill="#9a3412")

    # North flank windows (Trapp & Garderobe/Bod)
    d.kors_win(90, -248, 105, 140, single=False)
    d.kors_win(90, -528, 105, 140, single=False)
    d.kors_win(285, -248, 72, 130, single=True)
    d.kors_win(285, -528, 72, 130, single=True)

    # 6,00 m WEST CROSS-WING (y = 410..1010, mid = 710, ridge = -838 -> 50 cm below main ridge!)
    d.rect(1010, -605, 22, 605, fill="#94a3b8", opacity=0.35)
    d.rect(410, -610, 600, 610, fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(410, -610, 600, 570)
    d.rect(410, -40, 600, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # 3 crisp symmetrical kors-sprosse windows across 6,00 m width (1st & 2nd floor) + centered WEST LOFT WINDOW!
    for wx in [470, 640, 810]:
        d.kors_win(wx, -255, 140, 155, single=False)
        d.kors_win(wx, -530, 140, 150, single=False)

    # Tall 37,2° gable triangle (peak at -838 = EXACTLY 50 cm below -888 main ridge!)
    d.poly([(385, -591), (710, -838), (1035, -591)], fill="#ffffff", stroke="#0f172a", sw=3)
    for sy in range(-620, -830, -24):
        frac = (-sy - 591) / 247.0
        hw = 325 * (1.0 - frac) - 10
        if hw > 20:
            d.line(710 - hw, sy, 710 + hw, sy, stroke="#e2e8f0", sw=0.9)
    # Centered WEST LOFT GABLE WINDOW!
    d.kors_win(710 - 58, -748, 116, 115, single=False)
    d.poly([(374, -584), (710, -854), (1046, -584), (1030, -574), (710, -832), (390, -574)], fill="#1e293b", stroke="#0f172a", sw=2)

    # 50 cm ridge-step callout cleanly in open sky to the right of main roof
    d.line(710, -838, 1235, -838, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.line(1201, -888, 1235, -888, stroke="#1d4ed8", sw=1.2, dash="5,4", opacity=0.8)
    d.dim_v(1235, -888, -838, "-50 cm", color="#1d4ed8", bold=True, dx=22)

    # Slate terraces on ground line
    d.rect(0, -20, 410, 20, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(205, -5, "Skiferplatting NV (helt til nordvegg)", size=10, weight="700", fill="#ffffff")
    d.rect(1010, -22, 250, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(1135, -6, "Skifer 4,0 m", size=10, weight="700", fill="#ffffff")

    d.dim_h(0, 410, 70, "4,10 m", color="#475569")
    d.dim_h(410, 1010, 70, "6,00 m (tverrfløy • 37,2° • loftsvindu!)", color="#1d4ed8", bold=True)
    d.dim_h(1010, 1166, 70, "1,56 m", color="#475569")
    d.dim_v(-285, -888, 0, "8,9 m møne", bold=True, dx=-20)
    d.text(490, -1065, "FASADE VEST — ALT 3 (6,00 m tverrfløy • møne -50 cm)", size=23, weight="800", fill="#0f172a")
    d.text(490, -1032, "Tverrfløy 6,00×3,00 m (37,2°, Z=8,38 m) • Eget loftsvindu mot vest • Sør-gradrenne 31 cm klar av pipa!", size=13, weight="600", fill="#1d4ed8")


def draw_south_alt3(d: ElevDraw):
    """FASADE SØR — Alt 3 (3,00 m west wing with tall Z=8,38 m ridge & chimney cleanly on cross-wing roof!)."""
    west_d = 300
    d.rect(-400, -1020, 1380, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-400, 0, 1380, 42, fill="#dcfce7", opacity=0.8)
    d.line(-400, 0, 980, 0, stroke="#15803d", sw=3)

    # West wing south side wall (x = -300..0)
    d.rect(-west_d, -610, west_d, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(-west_d, -610, west_d, 570)
    d.rect(-west_d, -40, west_d, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.kors_win(-215, -248, 130, 145, single=False)
    d.kors_win(-215, -528, 130, 145, single=False)

    # Tall west wing roof profile (Z = -838 = 50 cm below main ridge -888, penetrating main roof to x_stop=355!)
    d.poly([(-west_d - 28, -591), (-west_d - 28, -838), (X_STOP, -838), (0, -591)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    # Original chimney (x=135..230) rising cleanly through cross-wing south roof slope!
    d.rect(135, -920, 95, 160, fill="#7c2d12", stroke="#431407", sw=2.5)
    d.rect(128, -930, 109, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(182, -948, "Orig. pipe 95 cm (på tverrfløy-tak!)", size=12, weight="700", fill="#9a3412")

    # Main south gable
    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)

    d.kors_win(105, -248, 130, 145, single=False)
    d.french_door_kors(353, -250, 160, 210)
    d.kors_win(631, -248, 130, 145, single=False)
    d.kors_win(105, -528, 130, 145, single=False)
    d.french_door_kors(353, -530, 160, 208)
    # 2F south balcony with classic white wooden picket railing
    d.rect(249, -302, 14, 280, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(603, -302, 14, 280, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(243, -322, 380, 20, fill="#ffffff", stroke="#1e293b", sw=2.0)
    d.rect(243, -424, 380, 8, fill="#ffffff", stroke="#334155", sw=1.3)
    d.rect(243, -334, 380, 7, fill="#ffffff", stroke="#334155", sw=1.3)
    for px in range(252, 620, 15):
        d.rect(px, -416, 6, 82, fill="#ffffff", stroke="#475569", sw=0.9)
    d.text(433, -545, "Sydbalkong 8,2 m² (3,80 × 2,15 m • hvitt tre-spilerekkverk)", size=10, weight="700", fill="#1d4ed8")
    d.kors_win(631, -528, 130, 145, single=False)
    d.kors_win(375, -768, 116, 115, single=False)

    d.rect(-west_d, -22, west_d + 866, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.8)
    d.text((866 - west_d) / 2, -6, "Skiferterrasse sør — 4,0 m dyp (går rundt SV-hjørnet til 6 m tverrfløy)", size=12, weight="700", fill="#ffffff")

    d.dim_h(-west_d, 0, 70, "3,00 m vest", color="#1d4ed8", bold=True)
    d.dim_h(0, 866, 70, "8,66 m (eksist. bredde)", bold=True)
    d.text(275, -1065, "FASADE SØR — ALT 3 (Tverrfløy-møne 50 cm under hovedmøne)", size=23, weight="800", fill="#0f172a")
    d.text(275, -1032, "Stor kryssgavl gir full ståhøyde på loft vest • Pipa går rent klar av sør-gradrenne (31 cm)", size=14, weight="600", fill="#1d4ed8")


def draw_north_alt3(d: ElevDraw):
    """FASADE NORD — Alt 3 (same 2,50 m north ext + moved-north east stair + tall 8,38 m west cross-wing!)."""
    west_d = 300
    d.rect(-100, -1020, 1410, 1020, fill="#f0f9ff", opacity=0.45)
    d.rect(-100, 0, 1410, 42, fill="#dcfce7", opacity=0.8)
    d.line(-100, 0, 1310, 0, stroke="#15803d", sw=3)

    # West wing north wall (x=866..1166) with double veranda door + full NW skiferplatting + tall Z=-838 roof!
    d.rect(866, -610, west_d, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(866, -610, west_d, 570)
    d.rect(866, -40, west_d, 40, fill="#64748b", stroke="#334155", sw=1.5)
    dc = 866 + west_d / 2.0
    d.french_door_kors(dc - 75, -250, 150, 210)
    d.kors_win(dc - 65, -528, 130, 145, single=False)
    d.rect(866, -22, west_d, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(dc, -6, "Skiferplatting NV (helt til nordvegg)", size=10, weight="700", fill="#ffffff")
    d.poly([(866 - X_STOP, -838), (866 + west_d + 28, -838), (866 + west_d + 28, -591), (866, -591)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    # Original chimney behind ridge
    d.rect(636, -920, 95, 160, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(630, -930, 107, 12, fill="#475569", stroke="#0f172a", sw=1.4)

    # Main north gable
    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)

    d.kors_win(676, -248, 62, 145, single=True)
    d.kors_win(614, -528, 124, 145, single=False)
    d.kors_win(375, -768, 116, 115, single=False)

    # Recessed side view of moved-north east basement stair roof
    d.rect(-115, -58, 115, 58, fill="#cbd5e1", stroke="#475569", sw=1.4, opacity=0.85)
    d.rect(-112, -159, 12, 101, fill="#f8fafc", stroke="#475569", sw=1.3)
    d.poly([(-124, -157), (0, -186), (0, -176), (-124, -147)], fill="#1e293b", stroke="#0f172a", sw=1.6)

    # 2,50 m 1-story north extension (Vaskerom + Vindfang + Portico)
    d.rect(0, -290, 485, 290, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -290, 485, 250)
    d.rect(0, -40, 485, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.kors_win(85, -238, 72, 132, single=True)
    d.kors_win(240, -242, 135, 140, single=False)
    d.text(121, -72, "Vaskerom", size=12, weight="700", fill="#059669")
    d.text(308, -72, "Vindfang", size=12, weight="700", fill="#475569")

    d.rect(485, -40, 150, 40, fill="#94a3b8", stroke="#334155", sw=1.5)
    d.rect(618, -285, 16, 245, fill="#ffffff", stroke="#334155", sw=1.8)
    d.rect(485, -135, 136, 10, fill="#ffffff", stroke="#334155", sw=1.4)
    d.rect(485, -52, 136, 10, fill="#ffffff", stroke="#334155", sw=1.4)
    for rx in range(500, 616, 18):
        d.line(rx, -125, rx, -52, stroke="#475569", sw=2.2)

    d.poly([(0, -290), (317.5, -494), (635, -290)], fill="#ffffff", stroke="#0f172a", sw=2.6)
    for sy in [-318, -346, -374, -402, -430, -458]:
        frac = (-sy - 290) / 204.0
        hw = 317.5 * (1.0 - frac) - 10
        if hw > 20:
            d.line(317.5 - hw, sy, 317.5 + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(-28, -272), (317.5, -508), (663, -272), (648, -262), (317.5, -488), (-13, -262)], fill="#1e293b", stroke="#0f172a", sw=2)

    d.dim_h(0, 485, 70, "4,85 m (Vaskerom + Vindfang)", color="#ea580c", bold=True)
    d.dim_h(485, 635, 70, "1,50 m", color="#475569")
    d.dim_h(635, 866, 70, "2,31 m", color="#475569")
    d.dim_h(866, 866 + west_d, 70, "3,00 m vest", color="#1d4ed8", bold=True)
    d.text(560, -1065, "FASADE NORD — ALT 3 (6,00 m kryssgavl + 2,50 m nord-tilbygg)", size=23, weight="800", fill="#0f172a")
    d.text(560, -1032, "Parallelt 32,7° saltak på nord-tilbygg • Verandadør + full NV-skiferplatting • Møne vest 50 cm under hovedmøne", size=13, weight="600", fill="#1d4ed8")


def build_alt3_facades():
    W, H = 2660, 2000
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="135" fill="#0f172a"/>',
        f'<rect x="0" y="129" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="60" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Alle 4 fasader (Alternativ 3: 6,00×3,00 m kryssgavl — møne 50 cm under hovedmøne)")}</text>',
        f'<text x="60" y="102" font-size="22" font-weight="500" fill="#cbd5e1">{esc("6,00 m vest-tverrfløy (37,2°, Z=8,38 m) • Sør-gradrenne 31 cm klar av pipa • Fullt loft vest m/ gavl-vindu • 2,50 m nord-tilbygg")}</text>',
    ]
    d1 = ElevDraw(ox=285, oy=955, scale=0.68); draw_west_alt3(d1); svg.extend(d1.els)
    d2 = ElevDraw(ox=1520, oy=955, scale=0.68); draw_east(d2, alt=2); svg.extend(d2.els)
    d3 = ElevDraw(ox=375, oy=1885, scale=0.68); draw_south_alt3(d3); svg.extend(d3.els)
    d4 = ElevDraw(ox=1540, oy=1885, scale=0.68); draw_north_alt3(d4); svg.extend(d4.els)
    svg.append("</svg>")
    out = os.path.join(OUT_DIR, "fasader_alt3_alle4.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


# =============================================================================
# 3. ALTERNATIV 3 — EXACT 4-CORNER 3D MODEL (CLASSIC WHITE NORWEGIAN CLADDING!)
# =============================================================================
WALL_BLUE = "#ffffff"
WALL_BLUE_ALT = "#f8fafc"
SIDING_BLUE = "#cbd5e1"
CORNER_WHITE = "#ffffff"


def add_corner_board_v(sc: Scene3D, x, y, z1, z2, dx=10, dy=10, layer=2):
    """Crisp white vertical corner trim (hjørnekasse) on dark blue siding."""
    if dx != 0:
        sc.add_poly([(x, y, z1), (x + dx, y, z1), (x + dx, y, z2), (x, y, z2)],
                    CORNER_WHITE, stroke="#334155", sw=0.8, layer=layer, depth_bias=-3.0)
    if dy != 0:
        sc.add_poly([(x, y, z1), (x, y + dy, z1), (x, y + dy, z2), (x, y, z2)],
                    "#f1f5f9", stroke="#334155", sw=0.8, layer=layer, depth_bias=-3.0)


def build_alt3_sw(cam: Camera3D):
    sc = Scene3D(cam)
    sc.sun = (-0.75, -0.45, 0.48)
    wd, y_s, y_n, y_mid = WEST_D, Y_S_3D, Y_N_3D, Y_MID_3D

    # Ground + 4,0 m L-shaped dark slate terrace
    sc.add_poly([(-800, -780, 0), (1350, -780, 0), (1350, 1800, 0), (-800, 1800, 0)], "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-700, 1180, 1), (1050, 1180, 1), (1050, 1750, 1), (-700, 1750, 1)], "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)
    sc.add_poly([(-wd, -400, 22), (866, -400, 22), (866, 0, 22), (0, 0, 22), (0, y_s, 22), (-wd, y_s, 22)],
                "#64748b", stroke="#334155", sw=1.5, layer=1, auto_shade=True, ambient=0.72)
    for gx in range(int(-wd) + 80, 866, 80):
        sc.add_line((gx, -400, 22.6), (gx, y_s if gx < 0 else 0.0, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    for gy in range(-320, int(y_s), 80):
        sc.add_line((-wd, gy, 22.6), (866.0 if gy <= 0 else 0.0, gy, 22.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    sc.add_poly([(-wd, -400, 0), (866, -400, 0), (866, -400, 22), (-wd, -400, 22)], "#475569", stroke="#1e293b", sw=1.2, layer=1)
    sc.add_poly([(-wd, -400, 0), (-wd, y_s, 0), (-wd, y_s, 22), (-wd, -400, 22)], "#475569", stroke="#1e293b", sw=1.2, layer=1)

    # Full flush NW slate patio glimpse behind NW corner
    sc.add_poly([(-wd, y_n, 18), (0, y_n, 18), (0, 1166, 18), (-wd, 1166, 18)], "#64748b", stroke="#334155", sw=1.1, layer=1)

    # Main West & South walls in DARK BLUE with WHITE CORNER BOARDS
    sc.add_poly([(0, 0, 0), (0, 1166, 0), (0, 1166, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=1)
    sc.add_poly([(0, 0, 40), (0, 1166, 40), (0, 1166, Z_EAVES), (0, 0, Z_EAVES)], WALL_BLUE, stroke="#1e293b", sw=1.6, layer=1)
    sc.add_poly([(0, 0, 0), (866, 0, 0), (866, 0, 40), (0, 0, 40)], "#64748b", stroke="#334155", sw=1.2, layer=1)
    sc.add_poly([(0, 0, 40), (866, 0, 40), (866, 0, Z_EAVES), (433, 0, Z_RIDGE_MAIN), (0, 0, Z_EAVES)], WALL_BLUE, stroke="#1e293b", sw=1.8, layer=1)
    for sz in range(68, int(Z_EAVES) - 6, 28):
        sc.add_line((-0.5, 0, sz), (-0.5, y_s, sz), stroke=SIDING_BLUE, sw=0.7, layer=1, depth_bias=-2.0, opacity=0.7)
        sc.add_line((-0.5, y_n, sz), (-0.5, 1166, sz), stroke=SIDING_BLUE, sw=0.7, layer=1, depth_bias=-2.0, opacity=0.7)
        sc.add_line((0, -0.5, sz), (866, -0.5, sz), stroke=SIDING_BLUE, sw=0.7, layer=1, depth_bias=-2.0, opacity=0.7)
    add_corner_board_v(sc, -0.8, -0.8, 40, Z_EAVES, dx=14, dy=14, layer=2)
    add_corner_board_v(sc, 852, -0.8, 40, Z_EAVES, dx=14, dy=0, layer=2)

    # North-west recessed main wall windows
    sc.add_kors_window_west(0, 965, 1070, 105, 245, layer=2)
    sc.add_kors_window_west(0, 965, 1070, 385, 525, layer=2)
    sc.add_kors_window_west(0, 805, 875, 115, 245, single=True, layer=2)
    sc.add_kors_window_west(0, 805, 875, 395, 525, single=True, layer=2)

    # Main South Gable windows + centered veranda doors + white picket balcony!
    sc.add_kors_window_south(0, 105, 235, 105, 250, layer=2)
    sc.add_kors_window_south(0, 353, 513, 42, 252, is_door=True, layer=2)
    sc.add_kors_window_south(0, 631, 761, 105, 250, layer=2)
    sc.add_kors_window_south(0, 105, 235, 385, 530, layer=2)
    sc.add_kors_window_south(0, 353, 513, 322, 532, is_door=True, layer=2)
    sc.add_south_balcony(243.0, 623.0, depth=215.0, z_floor=322.0, layer=4, columns=True, rail_style="picket_white")
    sc.add_kors_window_south(0, 631, 761, 385, 530, layer=2)
    sc.add_kors_window_south(0, 375, 491, 655, 770, layer=2)

    # Main West Roof Slope + white south vindskier
    ov_x = -35.0
    z_ov = Z_EAVES + ov_x * T_MAIN
    sc.add_poly([(ov_x, -35, z_ov), (ov_x, 1201, z_ov), (433, 1201, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN)], "#334155", stroke="#0f172a", sw=2.0, layer=3, ambient=0.58)
    sc.add_poly([(ov_x, -35, z_ov), (433, -35, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN + 18), (ov_x, -35, z_ov + 18)], "#ffffff", stroke="#1e293b", sw=1.2, layer=4)
    sc.add_poly([(433, -35, Z_RIDGE_MAIN), (901, -35, z_ov), (901, -35, z_ov + 18), (433, -35, Z_RIDGE_MAIN + 18)], "#f1f5f9", stroke="#1e293b", sw=1.2, layer=4)
    # 1 north skylight (west slope north of 6 m wing)
    xa, xb = 225.0, 345.0
    sc.add_poly([(xa, 945, Z_EAVES + xa * T_MAIN + 3), (xa, 1055, Z_EAVES + xa * T_MAIN + 3),
                 (xb, 1055, Z_EAVES + xb * T_MAIN + 3), (xb, 945, Z_EAVES + xb * T_MAIN + 3)],
                "#7dd3fc", stroke="#0f172a", sw=2.0, layer=4, auto_shade=False)

    # 6,00 m WEST CROSS-WING (DARK BLUE + WHITE CORNER BOARDS + TALL 37,2° ROOF TO Z=8,38 m!)
    sc.add_poly([(-wd, y_s, 0), (-wd, y_n, 0), (-wd, y_n, 40), (-wd, y_s, 40)], "#64748b", stroke="#334155", sw=1.2, layer=6)
    sc.add_poly([(-wd, y_s, 0), (0, y_s, 0), (0, y_s, 40), (-wd, y_s, 40)], "#475569", stroke="#334155", sw=1.2, layer=6)
    sc.add_poly([(-wd, y_s, 40), (-wd, y_n, 40), (-wd, y_n, Z_EAVES), (-wd, y_mid, Z_RIDGE_WING), (-wd, y_s, Z_EAVES)],
                WALL_BLUE, stroke="#1e293b", sw=2.0, layer=6)
    sc.add_poly([(-wd, y_s, 40), (0, y_s, 40), (0, y_s, Z_EAVES), (-wd, y_s, Z_EAVES)],
                WALL_BLUE_ALT, stroke="#1e293b", sw=2.0, layer=6)
    for sz in range(68, int(Z_EAVES) - 6, 28):
        sc.add_line((-wd - 0.5, y_s, sz), (-wd - 0.5, y_n, sz), stroke=SIDING_BLUE, sw=0.7, layer=6, depth_bias=-2.0, opacity=0.7)
        sc.add_line((-wd, y_s - 0.5, sz), (0, y_s - 0.5, sz), stroke=SIDING_BLUE, sw=0.7, layer=6, depth_bias=-2.0, opacity=0.7)
    add_corner_board_v(sc, -wd - 0.8, y_s - 0.8, 40, Z_EAVES, dx=14, dy=14, layer=7)
    add_corner_board_v(sc, -wd - 0.8, y_n - 14, 40, Z_EAVES, dx=0, dy=14, layer=7)

    # 3 crisp symmetrical kors-sprosse windows (1F & 2F) + centered WEST LOFT WINDOW!
    for wy_a, wy_b in [(y_s + 60, y_s + 200), (y_s + 230, y_s + 370), (y_s + 400, y_s + 540)]:
        sc.add_kors_window_west(-wd, wy_a, wy_b, 100, 255, layer=7)
        sc.add_kors_window_west(-wd, wy_a, wy_b, 380, 530, layer=7)
    sc.add_kors_window_west(-wd, y_mid - 58, y_mid + 58, 635, 750, layer=7)  # WEST LOFT GABLE WINDOW!
    # South side wall of 6 m cross-wing
    sc.add_kors_window_south(y_s, -215, -85, 105, 250, layer=7)
    sc.add_kors_window_south(y_s, -215, -85, 385, 530, layer=7)

    # Tall 37,2° cross-wing roof (south & north slopes + crisp WHITE VINDSKIER!)
    ov_w = 28.0
    z_w_ov = Z_EAVES - ov_w * T_WING
    sc.add_poly([(-wd - 30, y_s - ov_w, z_w_ov), (0, y_s - ov_w, z_w_ov), (X_STOP, y_mid, Z_RIDGE_WING), (-wd - 30, y_mid, Z_RIDGE_WING)],
                "#1e293b", stroke="#0f172a", sw=2.0, layer=8, ambient=0.52)
    sc.add_poly([(-wd - 30, y_mid, Z_RIDGE_WING), (X_STOP, y_mid, Z_RIDGE_WING), (0, y_n + ov_w, z_w_ov), (-wd - 30, y_n + ov_w, z_w_ov)],
                "#334155", stroke="#0f172a", sw=1.8, layer=5, ambient=0.60)
    # Highlight exact SOUTH VALLEY LINE in bright cyan-blue so chimney clearance is crystal clear!
    sc.add_line((0, y_s, Z_EAVES + 2), (X_STOP, y_mid, Z_RIDGE_WING + 2), stroke="#38bdf8", sw=2.4, dash="6,4", layer=9)
    # Crisp WHITE vindskier on west gable
    sc.add_poly([(-wd - 30, y_s - ov_w, z_w_ov), (-wd - 30, y_mid, Z_RIDGE_WING), (-wd - 30, y_mid, Z_RIDGE_WING + 18), (-wd - 30, y_s - ov_w, z_w_ov + 18)],
                "#ffffff", stroke="#1e293b", sw=1.2, layer=9)
    sc.add_poly([(-wd - 30, y_mid, Z_RIDGE_WING), (-wd - 30, y_n + ov_w, z_w_ov), (-wd - 30, y_n + ov_w, z_w_ov + 18), (-wd - 30, y_mid, Z_RIDGE_WING + 18)],
                "#f1f5f9", stroke="#1e293b", sw=1.2, layer=9)

    # ORIGINAL CHIMNEY rising cleanly through cross-wing south roof slope (layer=9 -> 31 cm clear of south valley!)
    cx1, cx2, cy1, cy2 = 135.0, 230.0, 391.0, 446.0
    cz_base = Z_RIDGE_WING - (y_mid - cy1) * T_WING - 6.0  # ~782 cm
    cz_t = 920.0
    sc.add_poly([(cx1, cy1, cz_base), (cx1, cy2, cz_base), (cx1, cy2, cz_t), (cx1, cy1, cz_t)], "#64748b", stroke="#1e293b", sw=1.6, layer=9)
    sc.add_poly([(cx1, cy1, cz_base), (cx2, cy1, cz_base), (cx2, cy1, cz_t), (cx1, cy1, cz_t)], "#475569", stroke="#1e293b", sw=1.6, layer=9)
    sc.add_poly([(cx1 - 5, cy1 - 5, cz_t), (cx2 + 5, cy1 - 5, cz_t), (cx2 + 5, cy2 + 5, cz_t), (cx1 - 5, cy2 + 5, cz_t)], "#334155", stroke="#0f172a", sw=1.4, layer=9)

    # Clean callouts
    sc.add_text_at((182, 418, 945), "Orig. pipe (på tverrfløy-tak • 31 cm klar av gradrenne!)", dy=-10, size=14, weight="800", fill="#9a3412")
    sc.add_text_at((-wd - 85, y_mid, 10), "6,00 m bred • møne -50 cm", dy=6, size=15, weight="800", fill="#0f172a", anchor="end")
    sc.add_text_at((-wd / 2, -200, 10), "4,0 m skifer", dy=20, size=15, weight="800", fill="#f8fafc")
    return sc.render()


def build_alt3_nw(cam: Camera3D):
    sc = Scene3D(cam)
    sc.sun = (-0.65, 0.55, 0.52)
    wd, y_s, y_n, y_mid = WEST_D, Y_S_3D, Y_N_3D, Y_MID_3D
    north_d = 250.0

    # Ground + driveway + FULL FLUSH NW SLATE PATIO
    sc.add_poly([(-900, -300, 0), (1400, -300, 0), (1400, 2300, 0), (-900, 2300, 0)], "#bbf7d0", stroke="none", sw=0, layer=0, auto_shade=False)
    sc.add_poly([(-550, 1180, 1), (1100, 1180, 1), (1100, 2250, 1), (-550, 2250, 1)], "#d6d3d1", stroke="#a8a29e", sw=1, layer=0, auto_shade=False)
    sc.add_poly([(-wd, y_n, 18), (0, y_n, 18), (0, 1166, 18), (-wd, 1166, 18)], "#64748b", stroke="#334155", sw=1.4, layer=1, auto_shade=True, ambient=0.72)
    for gx in range(int(-wd) + 70, 0, 70):
        sc.add_line((gx, y_n, 18.6), (gx, 1166, 18.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    for gy in range(int(y_n) + 60, 1166, 60):
        sc.add_line((-wd, gy, 18.6), (0, gy, 18.6), stroke="#334155", sw=0.7, layer=1, depth_bias=-2.0, opacity=0.6)
    sc.add_poly([(-wd, 1166, 0), (0, 1166, 0), (0, 1166, 18), (-wd, 1166, 18)], "#475569", stroke="#1e293b", sw=1.1, layer=1)
    sc.add_poly([(-wd, y_n, 0), (-wd, 1166, 0), (-wd, 1166, 18), (-wd, y_n, 18)], "#475569", stroke="#1e293b", sw=1.1, layer=1)

    # 6,00 m West Cross-Wing (DARK BLUE + WHITE CORNER BOARDS)
    sc.add_poly([(-wd, y_s, 0), (-wd, y_n, 0), (-wd, y_n, 40), (-wd, y_s, 40)], "#64748b", layer=1)
    sc.add_poly([(-wd, y_n, 0), (0, y_n, 0), (0, y_n, 40), (-wd, y_n, 40)], "#475569", layer=1)
    sc.add_poly([(-wd, y_s, 40), (-wd, y_n, 40), (-wd, y_n, Z_EAVES), (-wd, y_s, Z_EAVES)], WALL_BLUE, stroke="#1e293b", sw=1.7, layer=1)
    sc.add_poly([(-wd, y_n, 40), (0, y_n, 40), (0, y_n, Z_EAVES), (-wd, y_n, Z_EAVES)], WALL_BLUE_ALT, stroke="#1e293b", sw=1.7, layer=1)
    for sz in range(68, int(Z_EAVES) - 6, 28):
        sc.add_line((-wd - 0.5, y_s, sz), (-wd - 0.5, y_n, sz), stroke=SIDING_BLUE, sw=0.7, layer=1, depth_bias=-2.0, opacity=0.7)
        sc.add_line((-wd, y_n + 0.5, sz), (0, y_n + 0.5, sz), stroke=SIDING_BLUE, sw=0.7, layer=1, depth_bias=-2.0, opacity=0.7)
    add_corner_board_v(sc, -wd - 0.8, y_n - 14, 40, Z_EAVES, dx=14, dy=14, layer=2)
    add_corner_board_v(sc, -wd - 0.8, y_s, 40, Z_EAVES, dx=0, dy=14, layer=2)

    for wy_a, wy_b in [(y_s + 60, y_s + 200), (y_s + 230, y_s + 370), (y_s + 400, y_s + 540)]:
        sc.add_kors_window_west(-wd, wy_a, wy_b, 100, 255, layer=2)
        sc.add_kors_window_west(-wd, wy_a, wy_b, 380, 530, layer=2)
    add_kors_north(sc, y_n, -225, -75, 42, 252, is_door=True, layer=2)
    add_kors_north(sc, y_n, -215, -85, 383, 528, single=False, layer=2)

    # Main house walls (DARK BLUE + WHITE CORNER BOARDS)
    sc.add_poly([(0, y_n, 0), (0, 1166, 0), (0, 1166, 40), (0, y_n, 40)], "#64748b", layer=2)
    sc.add_poly([(0, y_n, 40), (0, 1166, 40), (0, 1166, Z_EAVES), (0, y_n, Z_EAVES)], WALL_BLUE, stroke="#1e293b", sw=1.7, layer=2)
    sc.add_poly([(0, 1166, 0), (866, 1166, 0), (866, 1166, 40), (0, 1166, 40)], "#64748b", layer=2)
    sc.add_poly([(0, 1166, 40), (866, 1166, 40), (866, 1166, Z_EAVES), (433, 1166, Z_RIDGE_MAIN), (0, 1166, Z_EAVES)], WALL_BLUE, stroke="#1e293b", sw=1.8, layer=2)
    add_corner_board_v(sc, -0.8, 1152, 40, Z_EAVES, dx=14, dy=14, layer=3)

    sc.add_kors_window_west(0, 965, 1070, 105, 245, layer=3)
    sc.add_kors_window_west(0, 965, 1070, 385, 525, layer=3)
    sc.add_kors_window_west(0, 805, 875, 115, 245, single=True, layer=3)
    sc.add_kors_window_west(0, 805, 875, 395, 525, single=True, layer=3)
    add_kors_north(sc, 1166, 128, 190, 103, 248, single=True, layer=3)
    add_kors_north(sc, 1166, 128, 252, 383, 528, single=False, layer=3)
    add_kors_north(sc, 1166, 375, 491, 655, 770, single=False, layer=3)

    # Main roof + skylight + white north vindskier
    ov_x = -35.0
    z_ov = Z_EAVES + ov_x * T_MAIN
    sc.add_poly([(ov_x, -35, z_ov), (ov_x, 1201, z_ov), (433, 1201, Z_RIDGE_MAIN), (433, -35, Z_RIDGE_MAIN)], "#334155", stroke="#0f172a", sw=1.8, layer=4, ambient=0.58)
    xa, xb = 225.0, 345.0
    sc.add_poly([(xa, 945, Z_EAVES + xa * T_MAIN + 3), (xa, 1055, Z_EAVES + xa * T_MAIN + 3),
                 (xb, 1055, Z_EAVES + xb * T_MAIN + 3), (xb, 945, Z_EAVES + xb * T_MAIN + 3)], "#7dd3fc", stroke="#0f172a", sw=1.8, layer=5, auto_shade=False)
    sc.add_poly([(ov_x, 1201, z_ov), (433, 1201, Z_RIDGE_MAIN), (433, 1201, Z_RIDGE_MAIN + 18), (ov_x, 1201, z_ov + 18)], "#ffffff", stroke="#1e293b", sw=1.2, layer=5)
    sc.add_poly([(433, 1201, Z_RIDGE_MAIN), (901, 1201, z_ov), (901, 1201, z_ov + 18), (433, 1201, Z_RIDGE_MAIN + 18)], "#e2e8f0", stroke="#1e293b", sw=1.2, layer=5)

    # Tall 37,2° west cross-wing north roof slope + DARK BLUE gable triangle + WEST LOFT WINDOW + WHITE VINDSKIER!
    ov_w = 28.0
    z_w_ov = Z_EAVES - ov_w * T_WING
    sc.add_poly([(-wd - 28, y_mid, Z_RIDGE_WING), (X_STOP, y_mid, Z_RIDGE_WING), (0, y_n + ov_w, z_w_ov), (-wd - 28, y_n + ov_w, z_w_ov)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=5, ambient=0.55)
    sc.add_poly([(-wd, y_s, Z_EAVES), (-wd, y_n, Z_EAVES), (-wd, y_mid, Z_RIDGE_WING)], WALL_BLUE, stroke="#1e293b", sw=1.7, layer=6)
    sc.add_kors_window_west(-wd, y_mid - 58, y_mid + 58, 635, 750, layer=7)  # WEST LOFT GABLE WINDOW!
    sc.add_poly([(-wd - 28, y_mid, Z_RIDGE_WING), (-wd - 28, y_n + ov_w, z_w_ov), (-wd - 28, y_n + ov_w, z_w_ov + 16), (-wd - 28, y_mid, Z_RIDGE_WING + 16)],
                "#ffffff", stroke="#1e293b", sw=1.2, layer=7)
    sc.add_poly([(-wd - 28, y_mid, Z_RIDGE_WING), (-wd - 28, y_s - ov_w, z_w_ov), (-wd - 28, y_s - ov_w, z_w_ov + 16), (-wd - 28, y_mid, Z_RIDGE_WING + 16)],
                "#e2e8f0", stroke="#1e293b", sw=1.2, layer=7)

    # Chimney peeking just above cross-wing ridge
    cx1, cx2, cy1, cy2 = 135.0, 230.0, 391.0, 446.0
    sc.add_poly([(cx1, cy1, 820), (cx1, cy2, 820), (cx1, cy2, 920), (cx1, cy1, 920)], "#64748b", stroke="#1e293b", sw=1.4, layer=5)
    sc.add_poly([(cx1, cy2, 820), (cx2, cy2, 820), (cx2, cy2, 920), (cx1, cy2, 920)], "#475569", stroke="#1e293b", sw=1.4, layer=5)

    # 2,50 m 1-story north extension (DARK BLUE + WHITE PORTICO & VINDSKIER)
    nx_w, nx_door, nx_e = 231.0, 381.0, 866.0
    nx_mid = (nx_w + nx_e) / 2.0
    ny_n = 1166.0 + north_d
    nz_eaves = 290.0
    nz_ridge = nz_eaves + 317.5 * T_MAIN
    sc.add_poly([(nx_w, ny_n, 0), (nx_e, ny_n, 0), (nx_e, ny_n, 40), (nx_w, ny_n, 40)], "#64748b", stroke="#334155", sw=1.2, layer=7)
    sc.add_poly([(nx_w, 1166, 0), (nx_w, ny_n, 0), (nx_w, ny_n, 40), (nx_w, 1166, 40)], "#475569", stroke="#334155", sw=1.2, layer=7)
    sc.add_poly([(nx_w, 1166, 40), (nx_door, 1166, 40), (nx_door, ny_n, 40), (nx_w, ny_n, 40)], "#cbd5e1", stroke="#64748b", sw=1.1, layer=7)
    sc.add_poly([(nx_door, 1166, 40), (nx_door, ny_n, 40), (nx_door, ny_n, nz_eaves), (nx_door, 1166, nz_eaves)], WALL_BLUE_ALT, stroke="#1e293b", sw=1.7, layer=8)
    dy_c = (1166.0 + ny_n) / 2.0
    sc.add_poly([(nx_door - 1.5, dy_c - 70, 42), (nx_door - 1.5, dy_c + 70, 42), (nx_door - 1.5, dy_c + 70, 252), (nx_door - 1.5, dy_c - 70, 252)],
                "#ffffff", stroke="#0f172a", sw=1.8, layer=8, auto_shade=False)
    sc.add_poly([(nx_door, ny_n, 40), (nx_e, ny_n, 40), (nx_e, ny_n, nz_eaves), (nx_door, ny_n, nz_eaves)], WALL_BLUE, stroke="#1e293b", sw=1.8, layer=8)
    add_kors_north(sc, ny_n, 490, 625, 102, 242, single=False, layer=9)
    add_kors_north(sc, ny_n, 710, 782, 108, 240, single=True, layer=9)
    # White portico post + railing + gable vindskier
    sc.add_poly([(nx_w, ny_n - 16, 40), (nx_w + 16, ny_n - 16, 40), (nx_w + 16, ny_n - 16, nz_eaves), (nx_w, ny_n - 16, nz_eaves)], "#ffffff", stroke="#334155", sw=1.3, layer=9)
    sc.add_poly([(nx_w + 16, ny_n, 125), (nx_door, ny_n, 125), (nx_door, ny_n, 136), (nx_w + 16, ny_n, 136)], "#ffffff", stroke="#334155", sw=1.1, layer=9)
    for rx in range(262, 376, 18):
        sc.add_line((rx, ny_n + 1, 52), (rx, ny_n + 1, 125), stroke="#ffffff", sw=2.2, layer=9)
    sc.add_poly([(nx_w, ny_n, nz_eaves), (nx_e, ny_n, nz_eaves), (nx_mid, ny_n, nz_ridge)], WALL_BLUE, stroke="#1e293b", sw=1.8, layer=9)
    ov_n = 26.0
    z_n_ov = nz_eaves - ov_n * T_MAIN
    sc.add_poly([(nx_w - ov_n, 1166, z_n_ov), (nx_w - ov_n, ny_n + 26, z_n_ov), (nx_mid, ny_n + 26, nz_ridge), (nx_mid, 1166, nz_ridge)],
                "#1e293b", stroke="#0f172a", sw=1.8, layer=10, ambient=0.52)
    sc.add_poly([(nx_w - ov_n, ny_n + 26, z_n_ov), (nx_mid, ny_n + 26, nz_ridge), (nx_mid, ny_n + 26, nz_ridge + 15), (nx_w - ov_n, ny_n + 26, z_n_ov + 15)],
                "#ffffff", stroke="#1e293b", sw=1.1, layer=10)
    sc.add_poly([(nx_mid, ny_n + 26, nz_ridge), (nx_e + ov_n, ny_n + 26, z_n_ov), (nx_e + ov_n, ny_n + 26, z_n_ov + 15), (nx_mid, ny_n + 26, nz_ridge + 15)],
                "#f1f5f9", stroke="#1e293b", sw=1.1, layer=10)

    sc.add_text_at((-wd / 2, 1166, 0), "Full skiferplatting NV (3,00 × 4,10 m til nordvegg)", dx=25, dy=40, size=13, weight="800", fill="#0f172a")
    return sc.render()


def build_alt3_roof_plan_svg(ox, oy, w_box, h_box):
    """Crisp top-down architectural roof-plan diagram proving exact 31,1 cm south valley & 88,4 cm north valley clearance!"""
    s = 0.46
    def px(x): return ox + 225 + x * s
    def py(y): return oy + 225 + y * s
    els = [
        f'<rect x="{ox}" y="{oy}" width="{w_box}" height="{h_box}" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>',
        f'<text x="{ox + 28}" y="{oy + 42}" font-size="21" font-weight="800" fill="#0f172a">EKSAKT TAKPLAN &amp; PIPEKLARING — ALTERNATIV 3 (6,00 × 3,00 m vest, 37,2°)</text>',
        f'<text x="{ox + 28}" y="{oy + 68}" font-size="15" font-weight="600" fill="#1d4ed8">Tverrfløy-møne på Z = 8,38 m (50 cm under hovedmønet 8,88 m) • Sør-gradrenne går 31,1 cm vinkelrett klar av pipa!</text>',
    ]
    # Main roof rectangle (0..866, 0..1166)
    els.append(f'<rect x="{px(0):.1f}" y="{py(0):.1f}" width="{866*s:.1f}" height="{1166*s:.1f}" fill="#334155" stroke="#0f172a" stroke-width="2.2"/>')
    # 2,50 m north extension roof (231..866, -250..0)
    els.append(f'<rect x="{px(231):.1f}" y="{py(-250):.1f}" width="{635*s:.1f}" height="{250*s:.1f}" fill="#475569" stroke="#0f172a" stroke-width="2"/>')
    els.append(f'<line x1="{px(548.5):.1f}" y1="{py(-250):.1f}" x2="{px(548.5):.1f}" y2="{py(0):.1f}" stroke="#f8fafc" stroke-width="2.5"/>')
    # 6,00 m west cross-wing roof polygon (extending from x=-300..X_STOP with exact valleys!)
    pts_wing = [
        (px(-300), py(WY1)),
        (px(0), py(WY1)),
        (px(X_STOP), py(WING_MID_PLAN)),
        (px(0), py(WY2)),
        (px(-300), py(WY2)),
    ]
    pstr = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts_wing)
    els.append(f'<polygon points="{pstr}" fill="#1e293b" stroke="#0f172a" stroke-width="2.2"/>')
    # Main ridge (x=433)
    els.append(f'<line x1="{px(433):.1f}" y1="{py(0):.1f}" x2="{px(433):.1f}" y2="{py(1166):.1f}" stroke="#ffffff" stroke-width="3.5"/>')
    # Cross-wing ridge (y=710, x=-300..355.1)
    els.append(f'<line x1="{px(-300):.1f}" y1="{py(WING_MID_PLAN):.1f}" x2="{px(X_STOP):.1f}" y2="{py(WING_MID_PLAN):.1f}" stroke="#38bdf8" stroke-width="3.2"/>')
    # Highlighted SOUTH VALLEY & NORTH VALLEY lines
    els.append(f'<line x1="{px(0):.1f}" y1="{py(WY2):.1f}" x2="{px(X_STOP):.1f}" y2="{py(WING_MID_PLAN):.1f}" stroke="#fbbf24" stroke-width="3.2" stroke-dasharray="8,4"/>')
    els.append(f'<line x1="{px(0):.1f}" y1="{py(WY1):.1f}" x2="{px(X_STOP):.1f}" y2="{py(WING_MID_PLAN):.1f}" stroke="#fbbf24" stroke-width="3.2" stroke-dasharray="8,4"/>')
    # ORIGINAL 1946 CHIMNEY (x=135..230, y=720..775)
    els.append(f'<rect x="{px(135):.1f}" y="{py(720):.1f}" width="{95*s:.1f}" height="{55*s:.1f}" fill="#ea580c" stroke="#ffffff" stroke-width="2.2"/>')
    # Labels on roof plan
    els.append(f'<text x="{px(433)+12:.1f}" y="{py(200):.1f}" font-size="14" font-weight="700" fill="#ffffff">Hovedmøne 8,88 m</text>')
    els.append(f'<text x="{px(-150):.1f}" y="{py(WING_MID_PLAN)-12:.1f}" font-size="14" font-weight="800" fill="#38bdf8" text-anchor="middle">Møne 8,38 m (-50 cm)</text>')
    els.append(f'<text x="{px(182):.1f}" y="{py(752):.1f}" font-size="11" font-weight="800" fill="#ffffff" text-anchor="middle">PIPE</text>')
    els.append(f'<text x="{px(50):.1f}" y="{py(955):.1f}" font-size="13" font-weight="800" fill="#fde047">Gradrenne sør</text>')
    els.append(f'<text x="{px(50):.1f}" y="{py(490):.1f}" font-size="13" font-weight="800" fill="#fde047">Gradrenne nord</text>')

    # Clean engineering summary box on the right side of panel
    bx = ox + 870
    els.extend([
        f'<rect x="{bx}" y="{oy + 110}" width="250" height="720" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" rx="8"/>',
        f'<text x="{bx + 18}" y="{oy + 146}" font-size="17" font-weight="800" fill="#0f172a">Nøkkeltall Alt 3</text>',
        f'<text x="{bx + 18}" y="{oy + 182}" font-size="14" font-weight="700" fill="#1d4ed8">Tverrfløy vest:</text>',
        f'<text x="{bx + 18}" y="{oy + 204}" font-size="14" fill="#334155">• 6,00 m bred × 3,00 m dyp</text>',
        f'<text x="{bx + 18}" y="{oy + 226}" font-size="14" fill="#334155">• Plassering: 4,10 | 6,00 | 1,56 m</text>',
        f'<text x="{bx + 18}" y="{oy + 248}" font-size="14" fill="#334155">• Møne: 8,38 m (-50 cm)</text>',
        f'<text x="{bx + 18}" y="{oy + 270}" font-size="14" fill="#334155">• Takvinkel: 37,2°</text>',
        f'<text x="{bx + 18}" y="{oy + 312}" font-size="14" font-weight="700" fill="#059669">Pipeklaring (eksakt 3D):</text>',
        f'<text x="{bx + 18}" y="{oy + 334}" font-size="14" fill="#334155">• Sør-gradrenne: +31,1 cm</text>',
        f'<text x="{bx + 18}" y="{oy + 356}" font-size="14" fill="#334155">  vinkelrett (41 cm langs Y)</text>',
        f'<text x="{bx + 18}" y="{oy + 378}" font-size="14" fill="#334155">• Nord-gradrenne: +88,4 cm</text>',
        f'<text x="{bx + 18}" y="{oy + 400}" font-size="14" fill="#334155">• Pipe på tverrfløy-tak</text>',
        f'<text x="{bx + 18}" y="{oy + 422}" font-size="14" fill="#334155">  ved Z = 8,09 m (nær møne!)</text>',
        f'<text x="{bx + 18}" y="{oy + 464}" font-size="14" font-weight="700" fill="#0f172a">Rom- &amp; loftsbonus:</text>',
        f'<text x="{bx + 18}" y="{oy + 486}" font-size="14" fill="#334155">• Netto Stue ~28,5 m²</text>',
        f'<text x="{bx + 18}" y="{oy + 508}" font-size="14" fill="#334155">• Loftstue 2.etg ~29,5 m²</text>',
        f'<text x="{bx + 18}" y="{oy + 530}" font-size="14" fill="#334155">• Full ståhøyde på LOFT</text>',
        f'<text x="{bx + 18}" y="{oy + 552}" font-size="14" fill="#334155">  ut i vestfløy + vestvindu!</text>',
        f'<text x="{bx + 18}" y="{oy + 594}" font-size="14" font-weight="700" fill="#1e3a8a">Uttrykk &amp; Uteplass:</text>',
        f'<text x="{bx + 18}" y="{oy + 616}" font-size="14" fill="#334155">• Klassisk hvit trekledning</text>',
        f'<text x="{bx + 18}" y="{oy + 638}" font-size="14" fill="#334155">• Hvitt balkongrekkverk 2.etg</text>',
        f'<text x="{bx + 18}" y="{oy + 660}" font-size="14" fill="#334155">• 4,0 m L-skiferterrasse sør</text>',
        f'<text x="{bx + 18}" y="{oy + 682}" font-size="14" fill="#334155">• Full NV skiferplatting</text>',
        f'<text x="{bx + 18}" y="{oy + 704}" font-size="14" fill="#334155">• 2,5 m nord + flyttet trapp</text>',
    ])
    return els


def build_alt3_3d_sheet():
    W, H = 2500, 1980
    pw, ph = 1180, 860
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        "<defs>",
        '  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">',
        '    <stop offset="0%" stop-color="#bae6fd"/><stop offset="68%" stop-color="#f0f9ff"/><stop offset="100%" stop-color="#fef3c7"/>',
        "  </linearGradient>",
        f'  <clipPath id="c1"><rect x="40" y="185" width="{pw}" height="{ph}" rx="10"/></clipPath>',
        f'  <clipPath id="c2"><rect x="1280" y="185" width="{pw}" height="{ph}" rx="10"/></clipPath>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        f'<rect x="0" y="0" width="{W}" height="125" fill="#0f172a"/>',
        f'<rect x="0" y="119" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="48" y="56" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — ALTERNATIV 3: Eksakt 3D & Takplan (6,00 × 3,00 m vest • møne -50 cm)")}</text>',
        f'<text x="48" y="94" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Tverrfløy trukket opp til Z = 8,38 m (37,2°) • Sør-gradrenne går 31 cm vinkelrett klar av pipa • Klassisk hvit kledning & hvitt balkongrekkverk")}</text>',

        # Top-Left: SW 3D
        f'<rect x="40" y="138" width="{pw}" height="40" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5" rx="8"/>',
        f'<text x="{40 + pw/2}" y="164" font-size="19" font-weight="800" fill="#1e3a8a" text-anchor="middle">SØRVEST 3/4 — 6,00 m kryssgavl (møne -50 cm), loftsvindu vest, hvitt balkongrekkverk &amp; 4 m skifer</text>',
        f'<rect x="40" y="185" width="{pw}" height="{ph}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',

        # Top-Right: NW 3D
        f'<rect x="1280" y="138" width="{pw}" height="40" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5" rx="8"/>',
        f'<text x="{1280 + pw/2}" y="164" font-size="19" font-weight="800" fill="#1e3a8a" text-anchor="middle">NORDVEST 3/4 — 2,50 m nord-tilbygg, verandadør + full NV skiferplatting til nordvegg</text>',
        f'<rect x="1280" y="185" width="{pw}" height="{ph}" fill="url(#sky)" stroke="#cbd5e1" stroke-width="2" rx="10"/>',
    ]

    cam_sw = Camera3D(pos=(-2220.0, -2050.0, 940.0), target=(180.0, 380.0, 380.0), fov_deg=35.0, cx=40 + pw / 2.0 + 15, cy=185 + ph * 0.54, width=pw * 0.96)
    cam_nw = Camera3D(pos=(-1880.0, 3150.0, 760.0), target=(200.0, 760.0, 400.0), fov_deg=35.0, cx=1280 + pw / 2.0 + 15, cy=185 + ph * 0.54, width=pw * 0.96)

    svg.append('<g clip-path="url(#c1)">'); svg.extend(build_alt3_sw(cam_sw)); svg.append("</g>")
    svg.append('<g clip-path="url(#c2)">'); svg.extend(build_alt3_nw(cam_nw)); svg.append("</g>")

    # Bottom-Left: Exact Roof Plan & Chimney Clearance Proof
    svg.extend(build_alt3_roof_plan_svg(40, 1075, 1180, 865))

    # Bottom-Right: Direct 3-way Comparison Card (Alt 1 vs Alt 2 vs Alt 3)
    rx, ry = 1280, 1075
    svg.extend([
        f'<rect x="{rx}" y="{ry}" width="1180" height="865" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>',
        f'<text x="{rx + 36}" y="{ry + 48}" font-size="22" font-weight="800" fill="#0f172a">DIREKTE SAMMENLIGNING: ALT 1 vs. ALT 2 vs. ALT 3</text>',
        f'<text x="{rx + 36}" y="{ry + 76}" font-size="15" font-weight="600" fill="#475569">Alle 3 beholder eksisterende 11,66 × 8,66 m hovedkropp (ingen syd-tilbygg) og original 2-løps teglpipe</text>',
    ])
    rows = [
        ("Parameter", "Alt 1 (5,20×3,20)", "Alt 2 Catrine (5,02×2,80)", "Alt 3 NY (6,00×3,00)"),
        ("Bredde vest-fløy", "5,20 m (4,10|5,20|2,36)", "5,02 m (3,20|5,02|3,44)", "6,00 m (4,10|6,00|1,56)"),
        ("Dybde vest-fløy", "3,20–3,30 m", "2,80 m (+0,5 m mur)", "3,00 m"),
        ("Mønehøyde vest", "7,08 m (-1,80 m)", "7,71 m (-1,17 m)", "8,38 m (-50 cm!)"),
        ("Takvinkel vest", "20,0° (slakt)", "32,7° (parallelt!)", "37,2° (høy kryssgavl)"),
        ("Pipe vs. gradrenne", "28 cm nord for pipe", "33 cm nord for pipe", "31 cm SØR for pipe!"),
        ("Pipeplassering", "På hovedtaket", "På hovedtaket", "På tverrfløytak (nær møne)"),
        ("Netto Stue 1. etg", "~24,0 m²", "~24,1 m²", "~28,5 m² (+4,4 m²!)"),
        ("Loftstue 2. etg", "~25,0 m²", "~25,5 m²", "~29,5 m² (+4,0 m²!)"),
        ("Loft 3. etg vest", "Lavt (kun hovedloft)", "Lavt (kun hovedloft)", "FULL STÅHØYDE + vestvindu!"),
        ("Nord-tilbygg", "2,10 m (Bod+Vindf.)", "2,50 m (Vask+Vindf.)", "2,50 m (Vask+Vindf.)"),
        ("BYA vest-tilbygg", "16,6–17,2 m²", "14,1 m²", "18,0 m²"),
    ]
    col_x = [rx + 36, rx + 275, rx + 545, rx + 850]
    for i, row in enumerate(rows):
        y_row = ry + 125 + i * 58
        bg = "#0f172a" if i == 0 else ("#eff6ff" if i % 2 == 1 else "#ffffff")
        svg.append(f'<rect x="{rx + 24}" y="{y_row - 30}" width="1132" height="54" fill="{bg}" stroke="#e2e8f0" stroke-width="1" rx="4"/>')
        for c, val in enumerate(row):
            fill = "#ffffff" if i == 0 else ("#1d4ed8" if c == 3 else ("#059669" if c == 2 else "#1e293b"))
            wt = "800" if (i == 0 or c == 0 or c == 3) else "600"
            svg.append(f'<text x="{col_x[c]}" y="{y_row + 4}" font-size="15" font-weight="{wt}" fill="{fill}">{esc(val)}</text>')

    svg.append("</svg>")
    out = os.path.join(OUT_DIR, "perspektiv_3d_alt3_eksakt.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def main():
    make_sheet(
        "plan_alt3_6m_vest.svg",
        "M6 — ALTERNATIV 3: 6,00 × 3,00 m vest-tverrfløy (møne -50 cm) + 2,50 m nord-tilbygg",
        "Høy kryssgavl (37,2°, Z=8,38 m) • Sør-gradrenne går 31 cm klar av pipa • Stue ~28,5 m² + full ståhøyde på loft vest!",
        "#1d4ed8",
        build_alt3_floor1,
        build_alt3_floor2,
        [
            "Netto Stue ~28,5 m² + Loftstue ~29,5 m² (ekskl. 30 cm bokhylle + 120 cm gang!)",
            "Møne 50 cm under hovedmønet -> full ståhøyde på LOFT i vestfløy + vest-loftsvindu!",
            "Sør-gradrenne går 31,1 cm vinkelrett klar av pipa • 6 m² Vaskerom + flyttet kjellertrapp",
        ],
    )
    build_alt3_facades()
    build_alt3_3d_sheet()


if __name__ == "__main__":
    main()
