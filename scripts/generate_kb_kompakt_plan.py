#!/usr/bin/env python3
"""
Generate 1:50 floor plan (1. etg & 2. etg) for Myrteveien 6 —
KB-BASERT FORSLAG (Alt 1 nord + 1-etg utvidelser vest & syd, ren 2. etg uten vest-/syd-tilbygg):
  - 1. etg Nord (Y = 0..433 — 100 % EKSAKT fra KB Arkitekter / opplastet utsnitt!):
      * 1.01 Trapperom (6,5 m², NV: X=30..265, Y=30..265)
      * 1.02 Bad (4,3 m², rett sør for trapp: X=30..293, Y=275..428, 2,63 × 1,53 m)
      * 1.06 WC (1,9 m², NØ-hjørne: X=736..836, Y=30..222, 1,00 × 1,925 m)
      * 1.05 Vaskerom (4,7 m², rett sør for WC langs østvegg: X=590..836, Y=235..425, 2,46 × 1,895 m)
      * 1.07 Gang/garderobe (14,7 m² i midten m/ 2,5 m skovegg nord + 1,9 m garderobeskap foran vaskerom)
      * 1.04 Gjestesov / Kontor (12,5 m²: X=425..836, Y=435..740 — rett innenfor eksist. bærevegger)
      * Overbygd 2,00 m inngangsplatting nord + 1,10 m kjellertrapp langs nordvegg mot øst
  - 1. etg Utvidelser (KUN 1. etasje!):
      * Vest-tverrfløy: 5,30 m bred × 2,80 m dyp mot vest (X=-280..0, Y=433..963)
      * Syd-utvidelse: +3,00 m mot syd (Y=1166..1466 -> totalt 14,66 m i 1. etg!)
      * Stor, åpen Kjøkken + Spisestue + Stue (~74 m²) med peis nord på original 1946-pipe
  - 2. etg (Fra KB Arkitekter / Alt 1, men UTEN tilbygg mot vest & syd -> rett 11,66 × 8,66 m kropp!):
      * 100 % rett 32,7° hovedsaltak (0 tverrfløy-tak, 0 kilrenner, 0 pipekollisjon!)
      * 2.01 Trapperom (6,3 m²), 2.01 Gang (8,5 m²), 2.02 Bad/Vask (6,5 m² rett over 1.02 Bad!)
      * 4 soverom langs østveggen (2.07 Hovedsov 14,9 m², 2.06 Sov 2 8,3 m², 2.05 Sov 3 8,3 m², 2.04 Sov 4/Kjøkken 9,8 m²)
      * 2.03 Opphold (~26,5 m²) med utgang til 14,8 m² VEST-VERANDA (5,30 × 2,80 m over 1. etg vest-fløy!)
        og stor SYD-VERANDA (over 1. etg +3,00 m syd-tilbygg!)

Output: assets/images/drawings/plan_kb_kompakt_uten_2etg_tilbygg.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

MAIN_L = 1166          # Original main house length (2. etg stays 100 % inside 11,66 x 8,66 m!)
SOUTH_EXT = 300        # +3,00 m south extension in 1. etg ONLY!
F1_L = MAIN_L + SOUTH_EXT  # 1466 cm (14,66 m in 1. etg)
WY1 = 433              # Cross-wing starts flush with south wall of 1.02 Bad / bearing line (4,33 m)
WY2 = 963              # 5,30 m wide west cross-wing (433 + 530 = 963)
WEST_D = 280           # 2,80 m west projection (1. etg ONLY -> 14,8 m² west veranda for 2. etg!)


def draw_kb_floor1(pb: PlanBuilder):
    wd, wy1, wy2, f1l, ml = WEST_D, WY1, WY2, F1_L, MAIN_L

    # --- SOUTH SLATE TERRACE (level w/ 1. etg, HC-terskel <= 2,5 cm) ---
    pb.rect(-wd, wy2, wd, f1l - wy2 + 180, fill="#cbd5e1", stroke="#475569", sw=2.0, opacity=0.68)
    pb.rect(0, f1l, 866, 180, fill="#cbd5e1", stroke="#475569", sw=2.0, opacity=0.68)
    pb.text(433, f1l + 95, "SKIFERTERRASSE SØR — i plan m/ 1.etg (HC-terskel ≤ 2,5 cm + drensrist)", size=14, weight="800", fill="#334155")
    pb.text(-wd / 2, (wy2 + f1l) / 2, "Lun SV-krok", size=12, weight="700", fill="#334155")
    pb.text(-wd / 2, (wy2 + f1l) / 2 + 18, "(2,80 × 5,03 m)", size=10.5, weight="600", fill="#475569")

    # --- OUTER SHELL 1. ETG (14,66 m long + 5,30 x 2,80 m west wing, 0 m heated north ext!) ---
    outer_pts = [(0, 0), (866, 0), (866, f1l), (0, f1l), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1)]
    inner_pts = [
        (30, 30), (836, 30), (836, f1l - 30), (30, f1l - 30),
        (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # Dashed reference line showing original south wall (Y = 1166 -> +3,00 m 1-story south extension!)
    pb.line(30, ml, 836, ml, stroke="#ea580c", sw=2.0, dash="10,7", opacity=0.75)
    pb.text(700, ml - 10, "Eksist. sørvegg (11,66 m)", size=10.5, weight="700", fill="#c2410c")

    # --- NORTH COVERED ENTRY PLATFORM (2,00 m) + EXTERNAL BASEMENT STAIR (1,10 m east) — EXACT KB MATCH! ---
    pb.rect(140, -200, 300, 200, fill="#f1f5f9", stroke="#64748b", sw=2, dash="10,6", opacity=0.92)
    pb.rect(140, -200, 16, 16, fill="#ffffff", stroke="#0f172a", sw=2)
    pb.rect(424, -200, 16, 16, fill="#ffffff", stroke="#0f172a", sw=2)
    pb.rect(440, -140, 426, 110, fill="#e2e8f0", stroke="#334155", sw=1.8)
    for sx in range(475, 845, 26):
        pb.line(sx, -135, sx, -35, stroke="#64748b", sw=1.2)
    pb.text(653, -82, "Kjellertrapp 1,10 m langs nordvegg (KB / #92)", size=11, weight="700", fill="#047857")
    px_c, py_c = pb.p(290, -108)
    pb.add(f'<circle cx="{px_c:.1f}" cy="{py_c:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="7,5" opacity="0.75"/>')
    pb.text(290, -104, "Ø 1,50 m", size=10, weight="700", fill="#6d28d9")
    pb.text(290, -178, "Overbygd inngangsplatting", size=11.5, weight="700", fill="#059669")
    pb.text(290, -162, "3,00 × 2,00 m (iht. KB)", size=10, weight="600", fill="#475569")

    # Paved step-free path west -> north to driveway & west to Trollheggveien
    sti_pts = [(140, -65), (-260, -65), (-260, -175), (-165, -175), (-165, -270), (-60, -270), (-60, -175), (140, -175)]
    pb.poly(sti_pts, fill="#e0f2fe", stroke="#0284c7", sw=1.8, opacity=0.72)
    pb.line(115, -120, -242, -120, stroke="#0369a1", sw=1.8, dash="6,4")
    pb.poly([(-254, -120), (-238, -127), (-238, -113)], fill="#0369a1", stroke="none")
    pb.line(-112, -120, -112, -254, stroke="#0369a1", sw=1.8, dash="6,4")
    pb.poly([(-112, -266), (-119, -250), (-105, -250)], fill="#0369a1", stroke="none")
    pb.text(10, -132, "Belagt sti vestover", size=10, weight="700", fill="#0369a1")
    pb.text(-112, -280, "Nordover til innkjøring", size=9.5, weight="700", fill="#0369a1")
    pb.text(-170, -48, "← Trollheggveien (post/søppel)", size=9.5, weight="700", fill="#0369a1")

    # --- ZONE TINTS 1. ETG NORTH (100 % EXACT MATCH TO KB UPLOADED SNIPPET!) ---
    # 1.06 WC (1,9 m²): NE corner X=736..836 (1,00 m wide) x Y=30..222 (1,925 m long)
    pb.rect(736, 30, 100, 192, fill="#eff6ff", opacity=0.92)
    # 1.05 Vaskerom (4,7 m²): south of WC along east wall X=590..836 (2,46 m) x Y=235..425 (1,895 m)
    pb.rect(590, 235, 246, 190, fill="#ecfdf5", opacity=0.92)
    # 1.02 Bad (4,3 m²): south of Trapperom along west wall X=30..293 (2,63 m) x Y=275..428 (1,525 m)
    pb.rect(30, 275, 263, 153, fill="#eff6ff", opacity=0.90)
    # 1.07 Gang / garderobe (14,7 m²): spacious center T/L hall!
    pb.rect(265, 30, 471, 205, fill="#f8fafc", opacity=0.95)
    pb.rect(293, 235, 297, 198, fill="#f8fafc", opacity=0.95)
    # 1.04 Gjestesov / Kontor (12,5 m²): X=425..836 (4,11 m) x Y=435..740 (3,04 m)
    pb.rect(425, 435, 411, 305, fill="#f0fdf4", opacity=0.75)

    # Open 1.03 Kjøkken / Spis / Opphold (~74 m² with 5,30x2,80 m west wing & +3,00 m south ext!)
    pb.rect(-wd + 30, wy1 + 30, (wd - 30) + 395, wy2 - wy1 - 60, fill="#fffbeb", opacity=0.88)
    pb.rect(30, 740, 806, f1l - 770, fill="#fefce8", opacity=0.75)
    pb.rect(460, 740, 376, f1l - 770, fill="#fef3c7", opacity=0.55)

    # --- INTERIOR WALLS 1. ETG (EXACT KB NORTH GRID!) ---
    pb.wall_v(265, 30, 275, 12)     # 1.01 Trapperom east wall
    pb.wall_h(30, 293, 275, 12)     # 1.01 Trapperom / 1.02 Bad divider
    pb.wall_v(293, 275, 433, 12)    # 1.02 Bad east wall
    pb.wall_h(30, 293, 433, 14)     # 1.02 Bad south wall (bearing line Y=4,33 m!)

    pb.wall_v(736, 30, 228, 12)     # 1.06 WC west wall (1,00 m from east wall!)
    pb.wall_h(590, 836, 228, 14)    # 1.06 WC / 1.05 Vaskerom divider
    pb.wall_v(590, 228, 433, 12)    # 1.05 Vaskerom west wall (2,46 m from east wall!)
    pb.wall_h(525, 836, 433, 14)    # Existing E-W load-bearing wall #1 (north of 1.04 Gjestesov!)

    # 1.04 Gjestesov / Kontor walls (between bearing walls Y=433 & Y=740, X=425..836)
    pb.wall_v(425, 433, 740, 14)    # 1.04 Gjestesov west wall (unbroken toward Stue!)
    pb.wall_h(425, 836, 740, 14)    # Existing E-W load-bearing wall #2 (south of 1.04 Gjestesov!)
    pb.wall_h(425, 525, 433, 14)    # North wall of 1.04 Gjestesov (contains M10 door directly from 1.07 Gang!)

    # Optional clean hall-to-living glass double door at Y=433 (X=293..425)
    pb.rect(298, 426, 122, 14, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
    pb.text(359, 418, "Åpning / Glassdør", size=9.5, weight="700", fill="#0369a1")

    # --- PREPARED 2-MANNSBOLIG SPLIT IN 1.07 GANG (ORANGE DASHED) ---
    pb.rect(265, 30, 185, 130, fill="#fff7ed", opacity=0.45)
    pb.line(450, 30, 450, 160, stroke="#ea580c", sw=2.2, dash="7,5")
    pb.line(265, 160, 345, 160, stroke="#ea580c", sw=2.2, dash="7,5")
    pb.line(435, 160, 450, 160, stroke="#ea580c", sw=2.2, dash="7,5")
    pb.line(435, 160, 435, 240, stroke="#ea580c", sw=1.6, dash="5,4")
    px1, py1 = pb.p(435, 240)
    px2, py2 = pb.p(345, 160)
    pb.path(f"M {px1:.1f} {py1:.1f} A 82 82 0 0 1 {px2:.1f} {py2:.1f}", stroke="#ea580c", sw=1.4, dash="5,4")
    pb.text(358, 92, "Felles sluse → OPP 2.etg", size=9.5, weight="800", fill="#c2410c")
    pb.text(358, 152, "EI60 dør 1.etg (M10)", size=9, weight="700", fill="#c2410c")

    # --- DOORS (ALL NORTH ROOMS OPEN INTO 1.07 GANG — ZERO IN LIVING ROOM!) ---
    # Main entry door (outward swinging on north wall Y=0..30, X=290..438)
    pb.rect(290, 0, 148, 30, fill="#ffffff", stroke="#0f172a", sw=2)
    pb.rect(292, 8, 22, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
    pb.rect(414, 8, 22, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
    pb.door(316, 15, 96, "h_right_up", wall_t=30)
    pb.text(364, 48, "148/210 • HC ≤2,5", size=9.5, weight="700", fill="#059669")

    # Stair openings (OPP 2.etg north inside Felles sluse + NED KJELLER south private!)
    pb.rect(258, 45, 14, 95, fill="#ffffff")
    pb.door(265, 172, 82, "v_down_right", wall_t=12)

    # 1.02 Bad, 1.06 WC, 1.05 Vaskerom & 1.04 Gjestesov doors — ALL directly off 1.07 Gang/garderobe!
    pb.door(293, 305, 88, "v_down_left", wall_t=12)       # 1.02 Bad (M10)
    pb.door(736, 95, 76, "v_down_left", wall_t=12)        # 1.06 WC (opening out into Gang!)
    pb.door(615, 228, 86, "h_right_down", wall_t=14)      # 1.05 Vaskerom door on NORTH wall (exact KB -> keeps 1,9 m Garderobe unobstructed!)
    pb.door(434, 433, 88, "h_right_down", wall_t=14)      # 1.04 Gjestesov (M10 directly from 1.07 Gang!)
    pb.text(478, 452, "M10", size=9.5, weight="800", fill="#6d28d9")

    # West & South veranda doors (HC <= 2,5 cm)
    pb.rect(-wd, 632, 30, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + 15, 632, -wd + 15, 764, stroke="#0284c7", sw=3)
    pb.text(-wd - 46, 610, "HC ≤2,5", size=9.5, weight="700", fill="#6d28d9")
    pb.double_terrace_door_h(433, f1l - 15, 160, wall_t=30, swing_down=True)
    pb.text(433, f1l - 36, "HC-terskel ≤ 2,5 cm", size=10, weight="700", fill="#6d28d9")

    # --- WINDOWS ---
    pb.window_h(120, 210, 15, 30)
    pb.window_h(520, 650, 15, 30)
    pb.window_v(15, 100, 220, 30)
    pb.window_v(15, 325, 395, 30)
    pb.window_v(-wd + 15, 480, 595, 30)
    pb.window_v(-wd + 15, 800, 915, 30)
    pb.window_h(-205, -75, wy1 + 15, 30)
    pb.window_h(-205, -75, wy2 - 15, 30)
    pb.window_v(15, 1080, 1210, 30)
    pb.window_v(15, 1290, 1410, 30)
    pb.window_h(105, 235, f1l - 15, 30)
    pb.window_h(631, 761, f1l - 15, 30)
    for cy_e in [125, 330, 585, 920, 1280]:
        pb.window_v(851, cy_e - 55, cy_e + 55, 30)

    # --- FIXTURES & FURNITURE (EXACT KB NORTH + SPACIOUS 5,30 m WEST & +3,00 m SOUTH!) ---
    pb.stairs_u(36, 36, 222, 232, floor=1)

    # 1.06 WC (1,9 m²): toilet north, sink south (exact KB snippet!)
    pb.rect(764, 38, 44, 52, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(762, 184, 52, 34, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)

    # 1.05 Vaskerom (4,7 m²): washer/dryer on east wall + counter south + built-in wardrobe facing Gang!
    pb.washer_dryer(768, 250, count=2, vertical=True)
    pb.wardrobe(604, 370, 152, 48, "Benk / Skap")
    # HUGE SHOE & COAT STORAGE IN 1.07 GANG (EXACT KB!)
    pb.wardrobe(530, 235, 54, 190, "Garderobe 1,9 m")
    pb.wardrobe(465, 36, 248, 46, "SKO + BENK + GARDEROBE 2,5 m")

    # 1.02 Bad (4,3 m²): shower SW, toilet middle-south, sink NE (exact KB snippet!)
    pb.rect(38, 336, 86, 86, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(38, 336, 124, 422, stroke="#60a5fa", sw=1.2)
    pb.line(124, 336, 38, 422, stroke="#60a5fa", sw=1.2)
    pb.rect(146, 368, 44, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(206, 282, 76, 42, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)
    pb.rect(222, 288, 44, 28, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=4)

    # 1.04 Gjestesov / Kontor (12,5 m² — 4,11 x 3,04 m)
    pb.rect(645, 446, 165, 52, fill="#ffffff", stroke="#64748b", sw=1.8, rx=3)
    pb.text(728, 477, "Skrivepult", size=12, weight="600", fill="#475569")
    pb.double_bed(618, 542, w=200, h=176, head="right")
    pb.wardrobe(436, 525, 58, 200, "Skap")

    # 1.03 STUE (5,30 x 2,80 m west wing!) + peis north of original chimney -> 360° walk-around!
    pb.tv_bench(-20, 444, 190, 38)
    pb.armchair(-232, 495, 76, 76)
    pb.armchair(-132, 495, 76, 76)
    pb.rect(-232, 825, 220, 84, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-232, 887, 220, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(-182, 750, 118, 54)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="north_insert")

    # HUGE +3,00 m SOUTH EXTENSION: Kjøkken (SØ) + Spisestue (SV) = ~55 m² open south zone!
    pb.rect(445, 752, 380, 58, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.text(635, 786, "Høyskapvegg (kjøl / frys / ovn)", size=13, weight="600", fill="#475569")
    pb.rect(764, 812, 64, 460, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.rect(776, 940, 42, 68, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=4)
    pb.rect(774, 1110, 44, 72, fill="#1e293b", stroke="#0f172a", sw=1.5, rx=3)
    pb.rect(520, 920, 115, 280, fill="#ffffff", stroke="#334155", sw=2.2, rx=4)
    pb.text(578, 1055, "Stor Kjøkkenøy", size=14, weight="700", fill="#334155")
    pb.text(578, 1075, "2,8 × 1,15 m", size=11, weight="600", fill="#64748b")
    # Dining table for 10 people in sunny SW south extension!
    pb.dining_table(145, 1185, 260, 100, seats=10)

    # Labels
    pb.room_label(112, 148, "1.01 Trapp", "6,5 m²")
    pb.room_label(195, 348, "1.02 Bad", "4,3 m²")
    pb.room_label(786, 134, "1.06 WC", "1,9 m²")
    pb.room_label(684, 312, "1.05 Vask", "4,7 m²")
    pb.room_label(415, 285, "1.07 Gang / Garderobe", "14,7 m²")
    pb.room_label(610, 520, "1.04 Gjestesov / Kontor", "12,5 m²")
    pb.text(-110, 675, "STUE ~29 m²", size=19, weight="800", fill="#059669")
    pb.text(-110, 697, "(5,30 × 2,80 m 1-etg vest!)", size=11, weight="700", fill="#047857")
    pb.text(260, 1085, "SPISESTUE ~24 m²", size=18, weight="800", fill="#854d0e")
    pb.text(640, 1320, "KJØKKEN ~22 m²", size=18, weight="800", fill="#b45309")

    # Dimensions
    pb.dim_h(0, 866, -325, "8,66 m (eksist. bredde)", bold=True)
    pb.dim_h(-wd, 0, -325, "2,80 m vest (1.etg)", color="#059669", bold=True)
    pb.dim_v(965, -200, 0, "2,00 m platting", color="#059669", bold=True, text_offset=24)
    pb.dim_v(965, 0, ml, "11,66 m (eksist.)", bold=True, text_offset=24)
    pb.dim_v(965, ml, f1l, "+3,00 m syd (kun 1.etg!)", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(-wd - 95, 0, wy1, "4,33 m (KB nord)", color="#475569", bold=True)
    pb.dim_v(-wd - 95, wy1, wy2, "5,30 m (tverrfløy 1.etg)", color="#059669", bold=True)
    pb.dim_v(-wd - 95, wy2, f1l, "5,03 m", color="#475569", bold=True)


def draw_kb_floor2(pb: PlanBuilder):
    wd, wy1, wy2, ml, f1l = WEST_D, WY1, WY2, MAIN_L, F1_L

    # --- OUTER SHELL 2. ETG (100 % PURE RECTANGLE 11,66 x 8,66 m — NO WEST EXT, NO SOUTH EXT!) ---
    outer_pts = [(0, 0), (866, 0), (866, ml), (0, ml)]
    inner_pts = [(30, 30), (836, 30), (836, ml - 30), (30, ml - 30)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # Pure straight 32,7° main ridge (ZERO cross-wing roof, ZERO valleys, ZERO chimney conflict!)
    pb.line(433, -40, 433, ml + 40, stroke="#059669", sw=2.2, dash="10,6", opacity=0.7)
    pb.text(433, -55, "100 % rett hovedmøne 32,7° (0 tverrfløy-tak • 0 kilrenner • 0 pipekollisjon!)", size=13, weight="800", fill="#047857")

    # 14,8 m² WEST VERANDA on top of 1. etg 5,30 x 2,80 m west cross-wing!
    pb.rect(-wd, wy1, wd, wy2 - wy1, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.75)
    for by in range(wy1 + 20, wy2, 20):
        pb.line(-wd + 2, by, -2, by, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(-wd + 5, wy1 + 5, wd - 10, wy2 - wy1 - 10, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    pb.text(-wd / 2, (wy1 + wy2) / 2 - 14, "VEST-VERANDA", size=15, weight="800", fill="#047857")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 8, "14,8 m² (5,30 × 2,80 m)", size=11.5, weight="700", fill="#475569")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 26, "(oppå 1. etg vest-tverrfløy)", size=10, weight="600", fill="#475569")

    # SOUTH VERANDA / ROOF TERRACE on top of 1. etg +3,00 m south extension!
    pb.rect(0, ml, 866, f1l - ml, fill="#fef3c7", stroke="#334155", sw=2.4, opacity=0.62)
    for bx in range(24, 866, 24):
        pb.line(bx, ml + 2, bx, f1l - 2, stroke="#d97706", sw=0.8, opacity=0.38)
    pb.rect(6, ml + 6, 854, f1l - ml - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    pb.text(433, ml + 135, "SYD-VERANDA / TAKTERRASSE (oppå +3,00 m 1. etg syd-tilbygg)", size=14.5, weight="800", fill="#047857")
    pb.text(433, ml + 158, "(kan gjøres hel 26 m² terrasse eller delvis balkong + skråtak over kjøkken)", size=11.5, weight="600", fill="#475569")

    # --- ZONE TINTS 2. ETG (DIRECT FROM KB ALT 1 — 4 EAST BEDROOMS = 5 TOTAL!) ---
    pb.rect(30, 275, 235, 225, fill="#eff6ff", opacity=0.88)       # 2.02 Bad / Vask (6,5 m² rett over 1.02 Bad!)
    pb.rect(265, 30, 189, 450, fill="#f8fafc", opacity=0.92)       # 2.01 Gang (8,5 m² — lukket 2-mannsbolig!)
    pb.rect(30, 500, 424, ml - 530, fill="#fffbeb", opacity=0.85)  # 2.03 Opphold (~26,5 m²)
    pb.rect(454, 30, 382, 393, fill="#f0fdf4", opacity=0.78)       # 2.07 Hovedsoverom (14,9 m²)
    pb.rect(454, 423, 382, 225, fill="#f0fdf4", opacity=0.70)      # 2.06 Soverom 2 (8,3 m²)
    pb.rect(454, 648, 382, 225, fill="#f0fdf4", opacity=0.74)      # 2.05 Soverom 3 (8,3 m²)
    pb.rect(454, 873, 382, 263, fill="#fef3c7", opacity=0.62)      # 2.04 Sov 4 / Kjøkken-opsjon (9,8 m²)

    # --- INTERIOR WALLS ---
    pb.wall_v(265, 30, 500, 12)     # Stair + Bad east wall
    pb.wall_h(30, 265, 275, 12)     # Stair south wall
    pb.wall_h(30, 265, 500, 12)     # Bad south wall
    pb.wall_h(265, 454, 275, 12)    # Closed 2-mannsbolig entry Hall divider
    pb.wall_v(454, 30, ml - 30, 14) # Main N-S bearing wall
    pb.wall_h(454, 836, 423, 14)    # Over existing E-W bearing wall #1
    pb.wall_h(454, 836, 648, 12)
    pb.wall_h(454, 836, 873, 12)

    # --- DOORS ---
    pb.door(265, 172, 82, "v_down_right", wall_t=12)      # EI60 stair arrival door
    pb.door(315, 275, 90, "h_right_down", wall_t=12)      # Inner Hall door
    pb.door(265, 325, 82, "v_down_left", wall_t=12)       # 2.02 Bad/Vask
    pb.door(454, 290, 82, "v_down_right", wall_t=12)      # 2.07 Hovedsoverom
    pb.door(454, 490, 82, "v_down_right", wall_t=12)      # 2.06 Soverom 2
    pb.door(454, 710, 82, "v_down_right", wall_t=12)      # 2.05 Soverom 3
    pb.door(454, 920, 82, "v_down_right", wall_t=12)      # 2.04 Sov 4 / Kjøkken

    # Veranda doors: WEST to 14,8 m² west veranda + SOUTH to south veranda!
    pb.rect(0, 625, 30, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(15, 625, 15, 757, stroke="#0284c7", sw=3)
    pb.double_terrace_door_h(245, ml - 15, 160, wall_t=30, swing_down=False)

    # --- WINDOWS ---
    pb.window_h(120, 235, 15, 30)
    pb.window_v(15, 100, 220, 30)
    pb.window_v(15, 340, 430, 30)
    pb.window_v(15, 920, 1050, 30)
    pb.window_h(580, 720, ml - 15, 30)
    for cy_e in [220, 535, 760, 1005]:
        pb.window_v(851, cy_e - 58, cy_e + 58, 30)

    # --- FIXTURES & FURNITURE 2. ETG ---
    pb.stairs_u(36, 36, 222, 232, floor=2)
    # 2.02 Bad / Vask (6,5 m² — rett over 1.02 Bad!)
    pb.rect(40, 404, 92, 88, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(40, 404, 132, 492, stroke="#60a5fa", sw=1.2)
    pb.line(132, 404, 40, 492, stroke="#60a5fa", sw=1.2)
    pb.rect(42, 286, 44, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(122, 284, 126, 46, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.washer_dryer(174, 432, count=1, vertical=False)

    # 4 East Bedrooms
    pb.double_bed(618, 46, w=180, h=200, head="top")
    pb.wardrobe(466, 40, 58, 220, "Skap")
    pb.single_bed(620, 442, w=200, h=104, head="right")
    pb.wardrobe(474, 584, 145, 48, "Skap")
    pb.single_bed(620, 668, w=200, h=104, head="right")
    pb.wardrobe(474, 810, 145, 48, "Skap")
    pb.single_bed(620, 892, w=200, h=104, head="right")
    pb.rect(505, 1042, 305, 76, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(658, 1084, "Klargjort kjøkken (utleie 2.etg)", size=11, weight="700", fill="#c2410c")

    # 2.03 Opphold (~26,5 m² — sofa facing west veranda view + north stove + dining south!)
    pb.tv_bench(60, 512, 180, 36)
    pb.rect(318, 535, 76, 175, fill="#ffffff", stroke="#475569", sw=1.8, rx=5)
    pb.rect(374, 535, 20, 175, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=3)
    pb.coffee_table(244, 572, 54, 100)
    pb.armchair(132, 575, 68, 68)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="north_stove")
    pb.dining_table(165, 950, 200, 90, seats=6)

    # Labels
    pb.room_label(112, 148, "2.01 Trapp", "6,3 m²")
    pb.room_label(148, 376, "2.02 Bad/Vask", "6,5 m²")
    pb.room_label(360, 122, "2.01 Gang", "8,5 m²", "(2-mannsbolig)")
    pb.room_label(668, 316, "2.07 Hovedsoverom", "14,9 m²")
    pb.room_label(575, 515, "2.06 Soverom 2", "8,3 m²")
    pb.room_label(575, 742, "2.05 Soverom 3", "8,3 m²")
    pb.room_label(575, 975, "2.04 Sov 4 / Kjøkken", "9,8 m²")
    pb.text(350, 756, "2.03 OPPHOLD", size=15, weight="800", fill="#059669")
    pb.text(350, 774, "~26,5 m²", size=11, weight="700", fill="#047857")

    # Dimensions
    pb.dim_h(0, 866, -325, "8,66 m (100 % rett boks i 2. etg!)", bold=True)
    pb.dim_h(-wd, 0, -325, "2,80 m veranda", color="#059669", bold=True)
    pb.dim_v(925, 30, 423, "3,93 m (bærevegg)", text_offset=24)
    pb.dim_v(925, 423, 648, "2,25 m", text_offset=24)
    pb.dim_v(925, 648, 873, "2,25 m", text_offset=24)
    pb.dim_v(925, 873, 1136, "2,63 m", text_offset=24)


def main():
    W, H = 3300, 2530
    pb1 = PlanBuilder(ox=455, oy=595)
    pb2 = PlanBuilder(ox=2095, oy=595)
    draw_kb_floor1(pb1)
    draw_kb_floor2(pb2)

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
        f'<text x="64" y="60" font-size="37" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KB-BASERT HYBRID: 1-etg utvidelser (5,3×2,8 m vest + 3,0 m syd) • Ren 2. etg m/ verandaer")}</text>',
        f'<text x="64" y="102" font-size="21" font-weight="500" fill="#cbd5e1">{esc("Eksakt KB/Alt 1 nord (14,7 m² Gang, WC, Vask, Bad, Gjestesov) • 100 % rett 32,7° hovedtak over 2. etg (0 kilrenner!) • 5 soverom totalt")}</text>',
        f'<g transform="translate({W - 140}, 68)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 11,14 0,6 -11,14" fill="#ffffff"/>'
        '<text x="0" y="28" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{455 + 310}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (KB nord 14,7 m² Gang + 5,3×2,8 m vest + 3,0 m syd = 14,66 m)</text>',
        f'<text x="{2095 + 310}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (KB Alt 1 på 11,66 × 8,66 m • 4 sov + 14,8 m² vest-veranda + syd-veranda)</text>',
        f'<line x1="{W / 2}" y1="158" x2="{W / 2}" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="12,10"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="60" y="{H - 122}" width="{W - 120}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="95" y="{H - 84}" font-size="18" font-weight="800" fill="#047857">{esc("KB-Hybrid (kun 1-etg utvidelser):")}</text>')
    svg.append(f'<text x="455" y="{H - 84}" font-size="16.5" font-weight="600" fill="#1e293b">{esc("• 1. etg nord 100 % fra KB/Alt 1 (14,7 m² Gang, 4,4 lm sko/gard., WC, Vask, Bad, Gjestesov)  • 5,30×2,80 m vest + 3,00 m syd i 1. etg!")}</text>')
    svg.append(f'<text x="95" y="{H - 48}" font-size="16.5" font-weight="600" fill="#1e293b">{esc("• 2. etg uten vest-/syd-tilbygg -> 100 % rett 32,7° hovedtak (0 kilrenner / 0 pipekollisjon) + 14,8 m² vest-veranda + stor syd-veranda + 5 soverom totalt!")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_kb_kompakt_uten_2etg_tilbygg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
