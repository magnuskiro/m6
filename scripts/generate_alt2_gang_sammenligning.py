#!/usr/bin/env python3
"""
Side-by-side 1:50 comparison of 1. etasje north-hall / entry solutions for
Myrteveien 6 — ALTERNATIV 2 (3,44 | 4,78 | 3,44 m = 11,66 m, existing south foundation Y=8,22 m):

Both panels implement GREP 1 (shielded private hallway for WC, Bad & Sov — ZERO doors in living room!):
  - Panel Left  (ALT A): Enclosed heated Vindfang / Entré (6,5 m²) + Vaskerom (6,1 m²) inside 2,50 m north ext
                         + 1,65 m covered portico w/ Ø 1,50 m turning circle + 2,20 m continuous shoe/coat wall!
  - Panel Right (ALT B): Stately 2,30 x 2,50 m external covered portal kept + 7,8 m² Vaskerom/Grovinngang
                         w/ direct family entry from portal + 1,40 m guest shoe/coat wall in Hall!

Output: assets/images/drawings/sammenligning_alt2_gang_a_vs_b.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166
WY1, WY2, WMID = 344, 822, 583
WEST_D = 280
ND = 250
X_STOP = 239


def draw_shared_south_and_core(pb: PlanBuilder, variant: str):
    """Draw outer shell (main body), shared terraces, Grep 1 shielded WC/Bad/Sov zone,
    Kjøkken, Spisestue, Stue (fireplace on north of chimney), and compact 2,12x2,12 m U-stair."""
    wd, wy1, wy2, tl, nd = WEST_D, WY1, WY2, TOTAL_L, ND
    ni = nd - 30  # 220 cm interior depth of north extension

    # --- TERRACES ---
    pb.rect(-wd - 85, 502, 85, 162, fill="#cbd5e1", stroke="#475569", sw=1.8, opacity=0.82)
    pb.text(-wd - 42, 583, "Skifer", size=11, weight="700", fill="#334155", rotate=-90)
    pts = [(-wd, wy2), (0, wy2), (0, tl), (866, tl), (866, tl + 260), (-wd, tl + 260)]
    pb.poly(pts, fill="#cbd5e1", stroke="#475569", sw=2.2, opacity=0.70)
    pb.text(433, tl + 135, "SKIFERTERRASSE SØR — i plan m/ 1.etg (HC-terskel ≤ 2,5 cm)", size=14, weight="800", fill="#334155")
    pb.text(-wd / 2, (wy2 + tl) / 2, "Lun SV-krok", size=12, weight="700", fill="#334155")

    # --- OUTER SHELL ---
    if variant == "A":
        # Full enclosed 2,50 m north extension (X = 221..866): Vindfang (left) + Vaskerom (right)!
        outer_pts = [
            (0, 0), (221, 0), (221, -nd), (866, -nd),
            (866, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1),
        ]
        inner_pts = [
            (30, 30), (251, 30), (251, -nd + 30), (836, -nd + 30),
            (836, tl - 30), (30, tl - 30), (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
        ]
    else:
        # Stately 2,30 x 2,50 m open covered portal (X = 221..451) + 4,15 m enclosed Vaskerom (X = 451..866)
        outer_pts = [
            (0, 0), (451, 0), (451, -nd), (866, -nd),
            (866, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1),
        ]
        inner_pts = [
            (30, 30), (481, 30), (481, -nd + 30), (836, -nd + 30),
            (836, tl - 30), (30, tl - 30), (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
        ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # --- NORTH APPROACH, PORTICO & PAVED PATH ---
    if variant == "A":
        # Compact 1,65 m covered portico north of front door (X = 221..455, Y = -415..-250) w/ Ø 1,50 m circle
        pb.rect(221, -415, 234, 165, fill="#f1f5f9", stroke="#64748b", sw=2, dash="10,6", opacity=0.92)
        pb.rect(221, -415, 16, 16, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.rect(439, -415, 16, 16, fill="#ffffff", stroke="#0f172a", sw=2)
        px_c, py_c = pb.p(338, -332)
        pb.add(f'<circle cx="{px_c:.1f}" cy="{py_c:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="7,5" opacity="0.72"/>')
        pb.text(338, -388, "Takoverbygg 1,65 m", size=11.5, weight="700", fill="#059669")
        pb.text(338, -330, "Ø 1,50 m", size=10, weight="700", fill="#6d28d9")
        # Paved step-free path west -> north to driveway & west to Trollheggveien
        sti_pts = [(221, -280), (-260, -280), (-260, -370), (-150, -370), (-150, -440), (-60, -440), (-60, -370), (221, -370)]
        pb.poly(sti_pts, fill="#e0f2fe", stroke="#0284c7", sw=1.6, opacity=0.72)
        pb.text(45, -322, "Belagt trinnfri sti V → innkjøring + Trollheggv.", size=9.5, weight="700", fill="#0369a1")
    else:
        # Stately 2,30 x 2,50 m covered portal (X = 221..451, Y = -250..0)
        pb.rect(221, -nd, 230, nd, fill="#f1f5f9", stroke="#64748b", sw=2, dash="10,6", opacity=0.92)
        pb.rect(233, -nd - 55, 206, 55, fill="#cbd5e1", stroke="#475569", sw=1.5)
        pb.rect(221, -nd, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.rect(433, -nd, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2)
        px_c, py_c = pb.p(336, -130)
        pb.add(f'<circle cx="{px_c:.1f}" cy="{py_c:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="7,5" opacity="0.72"/>')
        pb.text(336, -225, "Herskapelig portal", size=12, weight="700", fill="#059669")
        pb.text(336, -210, "2,30 × 2,50 m", size=10.5, weight="600", fill="#475569")
        pb.text(336, -126, "Ø 1,50 m", size=10, weight="700", fill="#6d28d9")
        # Paved step-free path west -> north to driveway & west to Trollheggveien
        sti_pts = [(221, -90), (-260, -90), (-260, -180), (-150, -180), (-150, -255), (-60, -255), (-60, -180), (221, -180)]
        pb.poly(sti_pts, fill="#e0f2fe", stroke="#0284c7", sw=1.6, opacity=0.72)
        pb.text(45, -132, "Belagt trinnfri sti V → innkjøring + Trollheggv.", size=9.5, weight="700", fill="#0369a1")

    # External east basement stair (12° roof)
    pb.rect(866, -75, 110, 365, fill="#e2e8f0", stroke="#334155", sw=1.8)
    for sy in range(-50, 225, 25):
        pb.line(872, sy, 970, sy, stroke="#64748b", sw=1.2)
    pb.text(921, 145, "Kjellertrapp (12°)", size=11, weight="700", fill="#047857", rotate=-90)

    # Existing south foundation reference (Y=822 reused 100%)
    ex_pts = [(0, 415), (-228, 415), (-228, 822), (0, 822)]
    pb.path("M " + " L ".join(f"{pb.ox + x:.1f} {pb.oy + y:.1f}" for x, y in ex_pts), stroke="#ea580c", sw=2.4, dash="12,8", opacity=0.75)

    # --- ZONE TINTS ---
    if variant == "A":
        pb.rect(251, -ni, 303, ni + 30, fill="#fefce8", opacity=0.90)  # Oppvarmet Vindfang / Entré (6,5 m²)
        pb.rect(560, -ni, 276, ni, fill="#ecfdf5", opacity=0.92)       # Vaskerom (6,1 m²)
    else:
        pb.rect(481, -ni, 355, ni, fill="#ecfdf5", opacity=0.92)       # Vaskerom / Grovinngang (7,8 m²)

    # GREP 1 (BOTH PANELS!): Shielded private WC + Bad + Sov-gang (ZERO doors in living room!)
    pb.rect(464, 30, 116, 145, fill="#eff6ff", opacity=0.90)       # WC (1,6 m² — skjermet, rygg-mot-rygg m/ Bad & Vask!)
    pb.rect(464, 175, 116, 248, fill="#f1f5f9", opacity=0.95)      # Privat Bad/WC/Sov-sluse (1,16 × 2,48 m)
    pb.rect(580, 30, 256, 393, fill="#eff6ff", opacity=0.85)       # Bad 1.etg (9,7 m² rent rektangel!)
    pb.rect(464, 423, 372, 352, fill="#f0fdf4", opacity=0.72)      # Sov / Kontor (12,4 m²)
    pb.rect(464, 775, 372, 361, fill="#fef3c7", opacity=0.58)      # Kjøkken (13,0 m²)

    # Inner Hall (shielded north of Y=338 glass door!) + Gard./Bod
    pb.rect(256, 30, 208, 308, fill="#f8fafc", opacity=0.92)
    pb.rect(30, 256, 220, 82, fill="#f1f5f9", opacity=0.90)

    # Living & Dining zones (south of Y=338 — ZERO bedroom/WC doors!)
    pb.rect(-wd + 30, 344, (wd - 30) + 308, 401, fill="#fffbeb", opacity=0.85)
    pb.rect(-wd + 30, 745, (wd - 30) + 30, 47, fill="#fffbeb", opacity=0.85)
    pb.rect(308, 344, 120, 431, fill="#f1f5f9", opacity=0.90)
    pb.line(308, 344, 308, 775, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(368, 560, "Gangpassasje 120 cm", size=12, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 745, 428, 391, fill="#fefce8", opacity=0.75)

    # --- INTERIOR WALLS ---
    if variant == "A":
        pb.wall_h(455, 836, 15, 30, fill="#334155")  # Main north wall between Vindfang/Vaskerom & WC/Bad
        pb.wall_v(554, -nd + 30, 15, 12)             # Straight partition between Vindfang (6,5 m²) & Vaskerom (6,1 m²)
    else:
        pb.wall_h(451, 836, 15, 30, fill="#334155")

    pb.wall_v(256, 30, 344, 12)     # Stair east wall
    pb.wall_h(30, 256, 256, 12)     # Stair south wall
    pb.wall_h(30, 256, 338, 14)     # TV wall (Y=338)
    pb.wall_h(256, 464, 338, 12)    # Clean hall-to-living partition w/ wide 140 cm glass door!

    # GREP 1 walls: ALL aligned on 1946 load-bearing grid (X=464, X=580, Y=423, Y=775)
    pb.wall_v(580, 30, 423, 12)     # Bad west wall (straight)
    pb.wall_v(464, 30, 175, 12)     # WC west wall (solid wall facing Hall -> 1,45 m guest coat/shoe wall in Alt B!)
    pb.wall_h(464, 580, 175, 12)    # WC south wall (door into private Bad/WC/Sov hallway!)
    pb.wall_v(464, 338, 775, 14)    # UNBROKEN 4,37 m load-bearing wall facing Living Room (ZERO doors in living room!)
    pb.wall_h(464, 836, 423, 14)    # Existing E-W load-bearing wall #1 (4,23 m)
    pb.wall_h(464, 836, 775, 14)    # Existing E-W load-bearing wall #2

    pb.line(170, 338, 170, 720, stroke="#94a3b8", sw=2.0, dash="8,8")
    pb.line(230, 775, 464, 775, stroke="#94a3b8", sw=2.0, dash="8,8")

    # --- PREPARED 2-MANNSBOLIG HORIZONTAL SPLIT (ORANGE DASHED — ONE STRAIGHT 2,08 m WALL AT Y=150!) ---
    if variant == "A":
        # Shared Vindfang + OPP 2.etg; ONE straight 2,08 m EI60 wall w/ M10 door at Y=150 gives 100% private 1.etg!
        pb.rect(256, 30, 208, 120, fill="#fff7ed", opacity=0.40)
        pb.line(256, 150, 345, 150, stroke="#ea580c", sw=2.2, dash="7,5")
        pb.line(435, 150, 464, 150, stroke="#ea580c", sw=2.2, dash="7,5")
        pb.line(435, 150, 435, 228, stroke="#ea580c", sw=1.6, dash="5,4")
        px1, py1 = pb.p(435, 228)
        px2, py2 = pb.p(345, 150)
        pb.path(f"M {px1:.1f} {py1:.1f} A 82 82 0 0 1 {px2:.1f} {py2:.1f}", stroke="#ea580c", sw=1.4, dash="5,4")
        pb.text(355, 86, "Felles sluse → OPP 2.etg", size=9.5, weight="800", fill="#c2410c")
        pb.text(358, 143, "EI60 dør 1.etg (M10)", size=9, weight="700", fill="#c2410c")
    else:
        # Shared vestibule right inside main door (X=256..464, Y=30..150)
        pb.rect(256, 30, 208, 120, fill="#fff7ed", opacity=0.40)
        pb.line(256, 150, 345, 150, stroke="#ea580c", sw=2.2, dash="7,5")
        pb.line(435, 150, 464, 150, stroke="#ea580c", sw=2.2, dash="7,5")
        pb.line(435, 150, 435, 228, stroke="#ea580c", sw=1.6, dash="5,4")
        px1, py1 = pb.p(435, 228)
        px2, py2 = pb.p(345, 150)
        pb.path(f"M {px1:.1f} {py1:.1f} A 82 82 0 0 1 {px2:.1f} {py2:.1f}", stroke="#ea580c", sw=1.4, dash="5,4")
        pb.text(355, 86, "Felles sluse → OPP 2.etg", size=9.5, weight="800", fill="#c2410c")
        pb.text(358, 143, "EI60 dør 1.etg (M10)", size=9, weight="700", fill="#c2410c")

    # --- DOORS ---
    if variant == "A":
        # Outward-swinging 140/210 main entry door on north wall of Vindfang (HC-terskel <= 2,5 cm)
        pb.rect(266, -nd, 148, 30, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.rect(268, -nd + 8, 22, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
        pb.rect(390, -nd + 8, 22, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
        pb.door(292, -nd + 15, 96, "h_right_up", wall_t=30)
        pb.text(340, -nd + 46, "148/210 • HC ≤2,5", size=9.5, weight="700", fill="#059669")
        # Direct M10 door between Bad 1.etg & Vaskerom (plus optional grovinngang/Vindfang door!)
        pb.door(605, 15, 86, "h_right_up", wall_t=30)
        pb.text(648, -14, "M10", size=9.5, weight="800", fill="#6d28d9")
    else:
        # Outward-swinging 156/210 grand door on main north wall
        pb.rect(266, 0, 156, 30, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.rect(268, 8, 24, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
        pb.rect(396, 8, 24, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
        pb.door(294, 15, 98, "h_right_up", wall_t=30)
        pb.text(344, 48, "156/210 • HC ≤2,5", size=9.5, weight="700", fill="#059669")
        # Family Grovinngang M10 door directly from covered portal into Vaskerom!
        pb.door(466, -175, 88, "v_down_right", wall_t=30)
        pb.text(432, -130, "Grovinng.", size=9.5, weight="800", fill="#059669", rotate=-90)
        # Direct M10 door from Vaskerom into Bad 1.etg (private 1.etg link!)
        pb.door(605, 15, 86, "h_right_up", wall_t=30)
        pb.text(648, -14, "M10", size=9.5, weight="800", fill="#6d28d9")

    # Stair + Gard./Bod doors
    pb.rect(249, 40, 14, 92, fill="#ffffff")
    pb.door(256, 162, 80, "v_down_right", wall_t=12)
    pb.door(256, 266, 66, "v_down_left", wall_t=12)

    # Hall-to-Living glass double door at Y=338 (X=290..430) -> cleanly separates hall/WC/Bad/Sov from living room!
    pb.rect(290, 331, 140, 14, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
    pb.line(290, 338, 290, 404, stroke="#0284c7", sw=1.6, dash="4,3")
    pb.line(430, 338, 430, 404, stroke="#0284c7", sw=1.6, dash="4,3")
    pb.text(360, 326, "Glassdør til stue (140 cm)", size=9.5, weight="800", fill="#0369a1")

    # GREP 1 DOORS (ALL 3 inside shielded private Bad/WC/Sov hallway — ZERO doors in living room!)
    pb.door(486, 175, 74, "h_right_down", wall_t=12)      # WC door opening into private hallway
    pb.door(580, 212, 90, "v_down_right", wall_t=12)      # Bad 1.etg M10 door
    pb.text(562, 260, "M10", size=9.5, weight="800", fill="#6d28d9")
    pb.door(478, 423, 90, "h_right_down", wall_t=14)      # Sov / Kontor M10 door FROM PRIVATE HALLWAY (not living room!)
    pb.text(523, 444, "M10", size=9.5, weight="800", fill="#6d28d9")

    # Veranda doors (west & south)
    pb.rect(-wd, 517, 30, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + 15, 517, -wd + 15, 649, stroke="#0284c7", sw=3)
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=True)

    # --- WINDOWS ---
    pb.window_h(128, 190, 15, 30)
    if variant == "A":
        pb.window_h(430, 520, -nd + 15, 30)
        pb.window_h(640, 770, -nd + 15, 30)
    else:
        pb.window_h(530, 660, -nd + 15, 30)
        pb.window_h(740, 810, -nd + 15, 30)
    pb.window_v(15, 107, 237, 30)
    pb.window_v(-wd + 15, 380, 495, 30)
    pb.window_v(-wd + 15, 671, 786, 30)
    pb.window_h(-205, -75, wy1 + 15, 30)
    pb.window_h(-205, -75, wy2 - 15, 30)
    pb.window_v(15, 929, 1059, 30)
    pb.window_h(105, 235, tl - 15, 30)
    pb.window_h(631, 761, tl - 15, 30)
    for cy_e in [220, 495, 710, 990]:
        pb.window_v(851, cy_e - 62, cy_e + 62, 30)

    # --- FIXTURES & FURNITURE ---
    pb.stairs_u(36, 36, 212, 212, floor=1)
    pb.wardrobe(42, 266, 175, 42, "Garderobe / Tek.")

    if variant == "A":
        # HUGE shoe & coat walls in heated Vindfang (6,5 m²)!
        pb.wardrobe(486, -214, 60, 208, "SKO + GARDEROBE 2,1 m")
        pb.wardrobe(253, -195, 36, 155, "Skobenk")
        pb.text(384, -120, "Vindfang / Entré", size=14, weight="800", fill="#0f172a")
        pb.text(384, -102, "6,5 m² (oppvarmet!)", size=11, weight="700", fill="#059669")
        # Vaskerom (6,1 m²)
        pb.washer_dryer(705, -210, count=2, vertical=False)
        pb.wardrobe(570, -210, 120, 50, "Benk")
        pb.wardrobe(776, -125, 54, 115, "Skap")
        pb.room_label(675, -130, "Vaskerom", "6,1 m²")
    else:
        # Guest shoe cabinet along solid WC west wall in Hall (1,40 m!)
        pb.wardrobe(424, 38, 36, 132, "Sko")
        # Vaskerom / Grovinngang (7,8 m²) w/ 3,5 m daily family shoe/coat wall!
        pb.washer_dryer(705, -210, count=2, vertical=False)
        pb.wardrobe(492, -210, 195, 54, "SKO + BENK + SKAP 2,0 m")
        pb.wardrobe(774, -125, 56, 115, "Jakker")
        pb.room_label(650, -130, "Vaskerom / Grovinng.", "7,8 m²", "(daglige sko & jakker)")

    # WC (1,6 m²) in NW of NE structural bay (100% shielded from living room!)
    pb.rect(476, 38, 44, 52, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(544, 88, 28, 40, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)

    # Bad 1.etg (9,7 m² — shower NE so M10 door to Vaskerom at X=605..691 is wide open!)
    pb.rect(730, 38, 100, 100, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(730, 38, 830, 138, stroke="#60a5fa", sw=1.2)
    pb.line(830, 38, 730, 138, stroke="#60a5fa", sw=1.2)
    pb.text(780, 132, "Trinnfri dusj", size=9.5, weight="700", fill="#0369a1")
    pb.rect(754, 155, 76, 175, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=16)
    pb.rect(594, 344, 46, 58, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(658, 364, 168, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(682, 372, 44, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=6)
    pb.rect(758, 372, 44, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=6)
    px_b, py_b = pb.p(674, 240)
    pb.add(f'<circle cx="{px_b:.1f}" cy="{py_b:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="6,5" opacity="0.72"/>')
    pb.text(674, 222, "Ø 1,50 m", size=9.5, weight="700", fill="#6d28d9")

    # Sov / Kontor (12,4 m² — FULL 3,50 m unbroken west wall! Entrance ONLY from private hallway!)
    pb.rect(655, 436, 155, 52, fill="#ffffff", stroke="#64748b", sw=1.8, rx=3)
    pb.text(732, 467, "Skrivepult", size=12, weight="600", fill="#475569")
    pb.double_bed(618, 558, w=200, h=176, head="right")
    pb.wardrobe(474, 470, 58, 290, "Skyvedørskap 2,9 m")
    # FULL 3,80 m unbroken living-room wall bookshelf (ZERO doors facing Stue!)
    pb.wardrobe(428, 365, 30, 395, "Hel vegg / Bokhylle 3,9 m (0 dører!)")

    # Kjøkken (13,0 m²)
    pb.rect(474, 785, 352, 56, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.text(650, 818, "Høyskapvegg", size=12.5, weight="600", fill="#475569")
    pb.rect(766, 843, 62, 280, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.rect(558, 905, 104, 185, fill="#ffffff", stroke="#334155", sw=2.2, rx=4)
    pb.text(610, 998, "Kjøkkenøy", size=13, weight="700", fill="#334155")

    # Living & Dining (fireplace north of chimney -> 135 cm 360° walk-around)
    pb.tv_bench(-40, 349, 190, 40)
    pb.armchair(-232, 412, 76, 76)
    pb.armchair(-132, 412, 76, 76)
    pb.armchair(22, 448, 74, 74)
    pb.rect(-232, 696, 215, 82, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-232, 756, 215, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(-182, 626, 112, 52)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="north_insert")
    pb.dining_table(195, 955, 210, 92, seats=8)

    # Labels
    pb.room_label(106, 142, "Trapp", "4,8 m²")
    pb.text(132, 325, "Gard./Bod 1,8 m²", size=11.5, weight="700", fill="#475569")
    pb.room_label(360, 262, "Indre Hall", "6,4 m²", "(skjermet)")
    pb.room_label(506, 140, "WC", "1,6 m²")
    pb.text(522, 322, "Privat gang", size=9.5, weight="800", fill="#047857", rotate=-90)
    pb.text(536, 322, "WC/Bad/Sov", size=9, weight="700", fill="#475569", rotate=-90)
    pb.room_label(682, 275, "Bad", "9,7 m²")
    pb.room_label(648, 526, "Sov / Kontor", "12,4 m²")
    pb.room_label(610, 875, "Kjøkken", "13,0 m²")
    pb.text(-115, 540, "STUE ~23,3 m²", size=18, weight="800", fill="#059669")
    pb.text(225, 885, "SPISESTUE ~12,8 m²", size=16, weight="800", fill="#854d0e")

    # Key dimensions
    pb.dim_v(1030, -nd, 0, "2,50 m nord", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(1030, 0, tl, "11,66 m", bold=True, text_offset=24)
    if variant == "A":
        pb.dim_h(221, 554, -460, "3,33 m (Vindfang 6,5 m²)", color="#059669", bold=True)
        pb.dim_h(554, 866, -460, "3,12 m (Vask 6,1 m²)", color="#ea580c", bold=True)
    else:
        pb.dim_h(221, 451, -320, "2,30 m portal", color="#059669", bold=True)
        pb.dim_h(451, 866, -320, "4,15 m (7,8 m² Vask/Grovinng.)", color="#ea580c", bold=True)


def main():
    W, H = 3300, 2420
    pb_a = PlanBuilder(ox=455, oy=745)
    pb_b = PlanBuilder(ox=2105, oy=745)
    draw_shared_south_and_core(pb_a, variant="A")
    draw_shared_south_and_core(pb_b, variant="B")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="136" fill="#0f172a"/>',
        f'<rect x="0" y="130" width="{W}" height="6" fill="#059669"/>',
        f'<text x="64" y="60" font-size="37" font-weight="800" fill="#ffffff">{esc("M6 (#50) — SAMMENLIGNING 1. ETG GANG & NORD: Alternativ A vs. Alternativ B")}</text>',
        f'<text x="64" y="102" font-size="21" font-weight="500" fill="#cbd5e1">{esc("Begge har GREP 1: skjermet privat gang til WC, Bad & Sov (0 dører ut i stua!) + glassdør ved TV-vegg + enkel 2-mannsbolig-deling")}</text>',
        f'<text x="{455 + 310}" y="182" font-size="25" font-weight="800" fill="#047857" text-anchor="middle">ALTERNATIV A — Innbygd Vindfang (6,5 m²) + Vaskerom (6,1 m²)</text>',
        f'<text x="{455 + 310}" y="208" font-size="16" font-weight="600" fill="#475569" text-anchor="middle">2,1 m hel skovegg + 1,5 m skobenk rett ved hoveddør • Nett 1,65 m takoverbygg • Enkel 2-mannsbolig</text>',
        f'<text x="{2105 + 310}" y="182" font-size="25" font-weight="800" fill="#1e293b" text-anchor="middle">ALTERNATIV B — Stor 2,30 m portal + Grovinngang i Vaskerom (7,8 m²)</text>',
        f'<text x="{2105 + 310}" y="208" font-size="16" font-weight="600" fill="#475569" text-anchor="middle">Daglige sko &amp; jakker i Grovinngang (egen dør fra portal) • 1,3 m gjestesko i Hall • Beholder stor portal</text>',
        f'<line x1="{W / 2}" y1="158" x2="{W / 2}" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="12,10"/>',
    ]
    svg.extend(pb_a.els)
    svg.extend(pb_b.els)

    # Bottom comparison summary bar
    svg.append(f'<rect x="60" y="{H - 122}" width="{W - 120}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="95" y="{H - 84}" font-size="18" font-weight="800" fill="#047857">{esc("ALT A (Innbygd Vindfang):")}</text>')
    svg.append(f'<text x="365" y="{H - 84}" font-size="16.5" font-weight="600" fill="#1e293b">{esc("Best hverdagsflyt ved hoveddør (3,6 lm skoplass/garderobe inne!) • Rent felles vindfang v/ 2-mannsbolig • Samme 2,50 m dybde & 32,7° tak")}</text>')
    svg.append(f'<text x="95" y="{H - 48}" font-size="18" font-weight="800" fill="#0f172a">{esc("ALT B (Beholder portal):")}</text>')
    svg.append(f'<text x="365" y="{H - 48}" font-size="16.5" font-weight="600" fill="#1e293b">{esc("Beholder den 2,30 × 2,50 m herskapelige portalen • Familien bruker egen Grovinngang-dør rett i 7,8 m² Vaskerom • 1,3 m gjestesko ved hoveddør")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "sammenligning_alt2_gang_a_vs_b.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
