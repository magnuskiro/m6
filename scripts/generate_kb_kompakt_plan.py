#!/usr/bin/env python3
"""
Generate 1:50 floor plan (1. etg & 2. etg) for Myrteveien 6 —
KB-BASERT KOMPAKT ALTERNATIV (uten tilbygg mot vest i 2. etg og uten tilbygg mot syd):
  - Main house: 100 % original 11,66 x 8,66 m footprint (0 m south ext, 0 m heated north ext, 0 m west ext in 2. etg!)
  - Roof: 100 % pure unbroken 32,7° gable roof (A-takstoler) — ZERO cross-wing roof, ZERO valleys, ZERO chimney conflict!
  - 1. etg west: 1-story living room bump-out reusing 100 % of existing 2,28 x 4,07 m foundation (Y=415..822)
    with a sunny 9,5 m² west balcony on top accessed from 2. etg Opphold (just like KB Arkitekter!).
  - 1. etg north (Y=0..423 — KB's generous interior hall concept upgraded to full livsløpsstandard!):
      * 2,00 m covered north entry platform (Ø 1,50 m turning circle + paved step-free path west -> driveway & Trollheggveien)
      * Trapperom (4,8 m², enclosed 2-mannsbolig stair) + Vaskerom (3,7 m², 2,20 x 1,67 m — zero 69 cm tunnel!)
      * Spacious Gang / Garderobe (11,5 m²) w/ 2,6 m shoe/coat wall + prepared 2-mannsbolig EI60 split
      * Shielded Bad 1.etg (7,5 m² w/ Ø 1,50 m turning circle & 100x100 step-free shower), WC (1,7 m²), and
        Gjestesov/Kontor (11,9 m²) — ALL opening into the hall (ZERO doors in living room!)
  - 2. etg (100 % inside original 11,66 x 8,66 m rectangle!):
      * 4 bedrooms along east facade (Hovedsov 14,9 m², Sov 2 8,3 m², Sov 3 8,3 m², Sov 4 / Kjøkken-opsjon 9,8 m²)
        -> 5 bedrooms total in the house!
      * Closed 2-mannsbolig Hall (5,5 m²), Bad/Vask 2.etg (6,2 m², directly above Vaskerom 1.etg!),
        and bright 26,5 m² Opphold/Loftstue w/ fireplace north of chimney + 9,5 m² west balcony + 8,2 m² south balcony!

Output: assets/images/drawings/plan_kb_kompakt_uten_2etg_tilbygg.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166
WY1, WY2 = 415, 822     # 100 % reuse of existing 2,28 x 4,07 m west foundation in 1. etg ONLY!
WEST_D = 228


def draw_kb_floor1(pb: PlanBuilder):
    wd, wy1, wy2, tl = WEST_D, WY1, WY2, TOTAL_L

    # --- TERRACES (level with 1. etg, HC-terskel <= 2,5 cm) ---
    pb.rect(-wd - 85, 550, 85, 145, fill="#cbd5e1", stroke="#475569", sw=1.8, opacity=0.82)
    pb.text(-wd - 42, 622, "Skifer", size=11, weight="700", fill="#334155", rotate=-90)
    pts = [(-wd, wy2), (0, wy2), (0, tl), (866, tl), (866, tl + 360), (-wd, tl + 360)]
    pb.poly(pts, fill="#cbd5e1", stroke="#475569", sw=2.2, opacity=0.72)
    for gx in range(-wd + 80, 866, 80):
        pb.line(gx, wy2 if gx < 0 else tl, gx, tl + 360, stroke="#94a3b8", sw=1.0, opacity=0.55)
    for gy in range(wy2 + 80, tl + 360, 80):
        pb.line(-wd, gy, 0 if gy < tl else 866, gy, stroke="#94a3b8", sw=1.0, opacity=0.55)
    pb.rect(243, tl, 380, 215, fill="none", stroke="#64748b", sw=1.8, dash="10,7")
    pb.text(433, tl + 185, "Overbygd balkong 2.etg (2 søyler)", size=12, weight="700", fill="#475569")
    pb.text(-wd / 2, (wy2 + tl) / 2, "Lun SV-krok", size=12, weight="700", fill="#334155")
    pb.text(433, tl + 272, "SKIFERTERRASSE SØR — 3,6–4,0 m dyp (i plan m/ 1.etg)", size=15, weight="800", fill="#334155")
    pb.text(433, tl + 294, "(HC-terskel ≤ 2,5 cm + drensrist • 100 % eksisterende grunnmur rundt hele huset!)", size=11.5, weight="600", fill="#475569")

    # --- OUTER SHELL (100 % EXISTING 1946 FOOTPRINT: 11,66 x 8,66 m + existing 2,28 x 4,07 m 1-story west!) ---
    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1)]
    inner_pts = [
        (30, 30), (836, 30), (836, tl - 30), (30, tl - 30),
        (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # --- NORTH COVERED ENTRY PLATFORM (2,00 m — matches KB Arkitekter A-101PS & Anbud Nord!) ---
    pb.rect(240, -200, 260, 200, fill="#f1f5f9", stroke="#64748b", sw=2, dash="10,6", opacity=0.92)
    pb.rect(240, -200, 16, 16, fill="#ffffff", stroke="#0f172a", sw=2)
    pb.rect(484, -200, 16, 16, fill="#ffffff", stroke="#0f172a", sw=2)
    # External stair down east along north wall (KB / Anbud Nord kjellernedgang under platform!)
    pb.rect(500, -160, 366, 110, fill="#e2e8f0", stroke="#334155", sw=1.8)
    for sx in range(535, 835, 25):
        pb.line(sx, -155, sx, -55, stroke="#64748b", sw=1.2)
    pb.text(683, -102, "Kjellertrapp langs nordvegg (iht. KB / #92)", size=11, weight="700", fill="#047857")
    # Ø 1,50 m turning circle on covered north platform + paved step-free path west!
    px_c, py_c = pb.p(370, -108)
    pb.add(f'<circle cx="{px_c:.1f}" cy="{py_c:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="7,5" opacity="0.75"/>')
    pb.text(370, -104, "Ø 1,50 m", size=10, weight="700", fill="#6d28d9")
    pb.text(370, -176, "Overbygd inngangsplatting", size=11.5, weight="700", fill="#059669")
    pb.text(370, -160, "2,60 × 2,00 m (0 m oppv. nord-tilbygg!)", size=10, weight="600", fill="#475569")
    # Paved step-free path west -> north to driveway & west to Trollheggveien
    sti_pts = [(240, -65), (-260, -65), (-260, -175), (-165, -175), (-165, -280), (-60, -280), (-60, -175), (240, -175)]
    pb.poly(sti_pts, fill="#e0f2fe", stroke="#0284c7", sw=1.8, opacity=0.72)
    pb.line(210, -120, -242, -120, stroke="#0369a1", sw=1.8, dash="6,4")
    pb.poly([(-254, -120), (-238, -127), (-238, -113)], fill="#0369a1", stroke="none")
    pb.line(-112, -120, -112, -264, stroke="#0369a1", sw=1.8, dash="6,4")
    pb.poly([(-112, -276), (-119, -260), (-105, -260)], fill="#0369a1", stroke="none")
    pb.text(55, -132, "Belagt trinnfri sti vestover", size=10.5, weight="700", fill="#0369a1")
    pb.text(-112, -290, "Nordover ned til innkjøring", size=10, weight="700", fill="#0369a1")
    pb.text(-170, -48, "← Vestover til Trollheggveien (post & søppel)", size=9.5, weight="700", fill="#0369a1")

    # --- ZONE TINTS (100 % ON EXISTING 1946 BEARING WALLS: X=464, Y=423, Y=755!) ---
    pb.rect(30, 256, 220, 167, fill="#ecfdf5", opacity=0.92)       # Vaskerom / Tek (3,7 m² — 2,20 x 1,67 m, rett under Bad 2.etg!)
    pb.rect(256, 30, 300, 393, fill="#f8fafc", opacity=0.94)       # Stor Gang / Garderobe (11,5 m² — plass til 2,6 m skovegg!)
    pb.rect(556, 30, 280, 120, fill="#eff6ff", opacity=0.90)       # WC (1,8 m²) + Garderobenisje / Bod (1,4 m²)
    pb.rect(556, 150, 280, 273, fill="#eff6ff", opacity=0.85)      # Bad 1.etg (7,5 m² fullt livsløpsbad m/ Ø 1,50 m!)
    pb.rect(464, 423, 372, 332, fill="#f0fdf4", opacity=0.72)      # Gjestesov / Kontor (11,9 m²)
    pb.rect(464, 755, 372, 381, fill="#fef3c7", opacity=0.58)      # Kjøkken (13,9 m²)

    # Open Stue + Spisestue (south of Y=423 — ZERO WC/Bad/Sov doors in living room!)
    pb.rect(-wd + 30, 423, (wd - 30) + 428, 332, fill="#fffbeb", opacity=0.85)
    pb.rect(-wd + 30, 755, (wd - 30) + 30, 37, fill="#fffbeb", opacity=0.85)
    pb.rect(30, 755, 428, 381, fill="#fefce8", opacity=0.78)
    pb.rect(338, 423, 120, 332, fill="#f1f5f9", opacity=0.88)
    pb.line(338, 423, 338, 755, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(398, 589, "Passasje 120 cm", size=12, weight="700", fill="#64748b", rotate=-90)

    # --- INTERIOR WALLS ---
    pb.wall_v(256, 30, 423, 12)     # Stair + Vaskerom east wall
    pb.wall_h(30, 256, 256, 12)     # Stair south wall
    pb.wall_h(30, 256, 423, 14)     # Vaskerom south wall / TV-vegg (100 % on existing E-W bearing line Y=423!)
    pb.wall_h(256, 464, 423, 12)    # Clean Hall-to-Living partition w/ 140 cm glass door!
    pb.wall_v(556, 30, 423, 12)     # Straight NE wet-zone west wall (WC + Bad 1.etg)
    pb.wall_h(556, 836, 150, 12)    # WC / Bad divider
    pb.wall_h(464, 836, 423, 14)    # Existing E-W load-bearing wall #1 (4,23 m)
    pb.wall_v(464, 423, 755, 14)    # Existing N-S load-bearing wall (3,32 m unbroken wall facing Stue — 0 doors!)
    pb.wall_h(464, 836, 755, 14)    # Existing E-W load-bearing wall #2 (aligned w/ chimney)
    pb.line(230, 755, 464, 755, stroke="#94a3b8", sw=2.2, dash="8,8")

    # --- PREPARED 2-MANNSBOLIG SPLIT (ORANGE DASHED) ---
    pb.rect(256, 30, 185, 120, fill="#fff7ed", opacity=0.45)
    pb.line(441, 30, 441, 150, stroke="#ea580c", sw=2.2, dash="7,5")
    pb.line(256, 150, 335, 150, stroke="#ea580c", sw=2.2, dash="7,5")
    pb.line(425, 150, 441, 150, stroke="#ea580c", sw=2.2, dash="7,5")
    pb.line(425, 150, 425, 228, stroke="#ea580c", sw=1.6, dash="5,4")
    px1, py1 = pb.p(425, 228)
    px2, py2 = pb.p(335, 150)
    pb.path(f"M {px1:.1f} {py1:.1f} A 82 82 0 0 1 {px2:.1f} {py2:.1f}", stroke="#ea580c", sw=1.4, dash="5,4")
    pb.text(348, 86, "Felles sluse → OPP 2.etg", size=9.5, weight="800", fill="#c2410c")
    pb.text(350, 143, "EI60 dør 1.etg (M10)", size=9, weight="700", fill="#c2410c")

    # --- DOORS (M10 >= 90 cm + HC-terskler <= 2,5 cm) ---
    pb.rect(285, 0, 148, 30, fill="#ffffff", stroke="#0f172a", sw=2)
    pb.rect(287, 8, 22, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
    pb.rect(409, 8, 22, 14, fill="#bae6fd", stroke="#334155", sw=1.2)
    pb.door(311, 15, 96, "h_right_up", wall_t=30)
    pb.text(359, 48, "148/210 • HC ≤2,5", size=9.5, weight="700", fill="#059669")

    # Stair + Vaskerom doors
    pb.rect(249, 40, 14, 92, fill="#ffffff")
    pb.door(256, 162, 80, "v_down_right", wall_t=12)
    pb.door(256, 282, 90, "v_down_left", wall_t=12)       # M10 Vaskerom
    pb.text(274, 332, "M10", size=9.5, weight="800", fill="#6d28d9")

    # WC, Bad 1.etg & Gjestesov doors — ALL inside Gang/Garderobe (ZERO in Stue!)
    pb.door(556, 56, 74, "v_down_right", wall_t=12)       # WC
    pb.door(556, 185, 90, "v_down_right", wall_t=12)      # Bad 1.etg M10
    pb.text(538, 235, "M10", size=9.5, weight="800", fill="#6d28d9")
    pb.door(468, 423, 86, "h_right_down", wall_t=14)      # Gjestesov M10 FROM HALL (not living room!)
    pb.text(511, 444, "M10", size=9.5, weight="800", fill="#6d28d9")

    # 140 cm double glass door from Gang/Garderobe to Stue (at Y=423, X=290..430)
    pb.rect(290, 416, 140, 14, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
    pb.line(290, 423, 290, 488, stroke="#0284c7", sw=1.6, dash="4,3")
    pb.line(430, 423, 430, 488, stroke="#0284c7", sw=1.6, dash="4,3")
    pb.text(360, 410, "Glassdør til stue (140 cm)", size=9.5, weight="800", fill="#0369a1")

    # West & South veranda doors (HC <= 2,5 cm)
    pb.rect(-wd, 562, 30, 120, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + 15, 562, -wd + 15, 682, stroke="#0284c7", sw=3)
    pb.text(-wd - 46, 540, "HC ≤2,5", size=9.5, weight="700", fill="#6d28d9")
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=True)
    pb.text(433, tl - 36, "HC-terskel ≤ 2,5 cm", size=10, weight="700", fill="#6d28d9")

    # --- WINDOWS ---
    pb.window_h(120, 195, 15, 30)
    pb.window_h(595, 675, 15, 30)
    pb.window_v(15, 105, 225, 30)
    pb.window_v(15, 305, 385, 30)
    pb.window_v(-wd + 15, 445, 535, 30)
    pb.window_v(-wd + 15, 705, 795, 30)
    pb.window_h(-175, -55, wy1 + 15, 30)
    pb.window_h(-175, -55, wy2 - 15, 30)
    pb.window_v(15, 929, 1059, 30)
    pb.window_h(105, 235, tl - 15, 30)
    pb.window_h(631, 761, tl - 15, 30)
    for cy_e in [260, 560, 955]:
        pb.window_v(851, cy_e - 62, cy_e + 62, 30)

    # --- FIXTURES & FURNITURE ---
    pb.stairs_u(36, 36, 212, 212, floor=1)
    # Vaskerom (3,7 m² — full 2,20 x 1,67 m!)
    pb.washer_dryer(44, 270, count=2, vertical=False)
    pb.wardrobe(44, 368, 145, 46, "Benk / Tek.")

    # HUGE SHOE & COAT WALL in 11,5 m² Gang / Garderobe (keeping 140 cm glass door Y=416 100% open!)
    pb.wardrobe(492, 286, 58, 128, "Garderobe 1,3 m")
    pb.wardrobe(448, 38, 102, 46, "Skobenk")
    pb.wardrobe(448, 90, 42, 62, "Sko")

    # WC (3,1 m² inkl. 1,1 m innfelt lintøy-/lagringsskap i øst!)
    pb.rect(646, 42, 46, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(582, 112, 42, 28, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.wardrobe(722, 38, 108, 104, "Innfelt skap")

    # Bad 1.etg (7,5 m² — trinnfri 100x100 dusj + Ø 1,50 m snusirkel + badekar + WC + dobbel servant!)
    pb.rect(730, 158, 100, 100, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(730, 158, 830, 258, stroke="#60a5fa", sw=1.2)
    pb.line(830, 158, 730, 258, stroke="#60a5fa", sw=1.2)
    pb.text(780, 252, "Trinnfri dusj", size=9.5, weight="700", fill="#0369a1")
    pb.rect(752, 276, 78, 138, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=14)
    pb.rect(570, 356, 46, 58, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(632, 366, 112, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    px_b, py_b = pb.p(654, 266)
    pb.add(f'<circle cx="{px_b:.1f}" cy="{py_b:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="6,5" opacity="0.72"/>')
    pb.text(654, 248, "Ø 1,50 m", size=9.5, weight="700", fill="#6d28d9")

    # Gjestesov / Kontor (11,9 m²) + unbroken wall facing Stue
    pb.rect(655, 436, 155, 52, fill="#ffffff", stroke="#64748b", sw=1.8, rx=3)
    pb.text(732, 467, "Skrivepult", size=12, weight="600", fill="#475569")
    pb.double_bed(618, 550, w=200, h=176, head="right")
    pb.wardrobe(474, 475, 58, 265, "Skyvedørskap")
    pb.wardrobe(428, 445, 30, 295, "Hel vegg / Bokhylle (0 dører!)")

    # Kjøkken (13,9 m²)
    pb.rect(474, 765, 352, 56, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.text(650, 798, "Høyskapvegg (kjøl / frys / ovn)", size=12.5, weight="600", fill="#475569")
    pb.rect(766, 825, 62, 295, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.rect(778, 895, 40, 62, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=4)
    pb.rect(776, 1025, 44, 66, fill="#1e293b", stroke="#0f172a", sw=1.5, rx=3)
    pb.rect(558, 895, 104, 190, fill="#ffffff", stroke="#334155", sw=2.2, rx=4)
    pb.text(610, 990, "Kjøkkenøy", size=13.5, weight="700", fill="#334155")
    pb.text(610, 1008, "2,0 × 1,0 m", size=11, weight="600", fill="#64748b")

    # Stue (1-story west bump-out 2,28 x 4,07 m) + Spisestue (north fireplace -> 135 cm 360° walk-around!)
    pb.tv_bench(38, 434, 185, 38)
    pb.armchair(-182, 460, 72, 72)
    pb.armchair(-90, 460, 72, 72)
    pb.rect(-184, 704, 196, 78, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-184, 760, 196, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(-142, 636, 104, 50)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="north_insert")
    pb.dining_table(180, 945, 220, 96, seats=8)

    # Labels
    pb.room_label(106, 142, "Trapp", "4,8 m²")
    pb.room_label(190, 336, "Vaskerom", "3,7 m²")
    pb.room_label(392, 268, "Gang / Gard.", "11,5 m²", "(skjermet)")
    pb.room_label(624, 92, "WC", "2,0 m²")
    pb.room_label(665, 304, "Bad", "7,5 m²")
    pb.room_label(648, 520, "Gjestesov / Kontor", "11,9 m²")
    pb.room_label(610, 862, "Kjøkken", "13,9 m²")
    pb.text(-70, 578, "STUE ~21,5 m²", size=18, weight="800", fill="#059669")
    pb.text(-70, 598, "(1-etg på eksist. grunnmur!)", size=10.5, weight="700", fill="#047857")
    pb.text(225, 875, "SPISESTUE ~14,5 m²", size=17, weight="800", fill="#854d0e")

    # Dimensions
    pb.dim_h(0, 866, -335, "8,66 m (100 % eksisterende bredde)", bold=True)
    pb.dim_h(-wd, 0, -335, "2,28 m (eksist.)", color="#059669", bold=True)
    pb.dim_v(960, -200, 0, "2,00 m platting", color="#059669", bold=True, text_offset=24)
    pb.dim_v(960, 0, tl, "11,66 m (0 m syd • 0 m oppv. nord!)", bold=True, text_offset=24)
    pb.dim_v(-wd - 95, 0, wy1, "4,15 m (eksist.)", color="#475569", bold=True)
    pb.dim_v(-wd - 95, wy1, wy2, "4,07 m (eksist. 1-etg!)", color="#059669", bold=True)
    pb.dim_v(-wd - 95, wy2, tl, "3,44 m (eksist.)", color="#475569", bold=True)


def draw_kb_floor2(pb: PlanBuilder):
    wd, wy1, wy2, tl = WEST_D, WY1, WY2, TOTAL_L

    # --- OUTER SHELL (100 % PURE RECTANGLE 11,66 x 8,66 m — ZERO WEST EXT & ZERO SOUTH EXT IN 2. ETG!) ---
    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(30, 30), (836, 30), (836, tl - 30), (30, tl - 30)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # Pure straight 32,7° main ridge indicator (ZERO cross-wing roof, ZERO valleys, ZERO chimney conflict!)
    pb.line(433, -40, 433, tl + 40, stroke="#059669", sw=2.2, dash="10,6", opacity=0.7)
    pb.text(433, -55, "100 % rett hovedmøne 32,7° (0 tverrfløy-tak • 0 kilrenner • 0 pipekollisjon!)", size=13, weight="800", fill="#047857")

    # 9,3 m² sunny WEST BALCONY directly on top of 1-story 2,28 x 4,07 m west bump-out (just like KB!)
    pb.rect(-wd, wy1, wd, wy2 - wy1, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.72)
    for by in range(wy1 + 20, wy2, 20):
        pb.line(-wd + 2, by, -2, by, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(-wd + 4, wy1 + 4, wd - 8, wy2 - wy1 - 8, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    pb.text(-wd / 2, (wy1 + wy2) / 2 - 12, "VESTBALKONG", size=14, weight="800", fill="#047857")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 8, "9,3 m² (2,28 × 4,07 m)", size=11, weight="700", fill="#475569")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 24, "(over 1-etg stue)", size=10, weight="600", fill="#475569")

    # 8,2 m² SOUTH BALCONY (3,80 x 2,15 m on 2 slender columns)
    pb.rect(243, tl, 380, 215, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.72)
    for bx in range(263, 623, 20):
        pb.line(bx, tl + 2, bx, tl + 213, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(247, tl + 4, 372, 207, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    pb.text(433, tl + 30, "Sydbalkong 8,2 m² (3,80 × 2,15 m)", size=12, weight="700", fill="#047857")
    pb.rect(363, tl + 78, 140, 80, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)

    # --- ZONE TINTS 2. ETG (4 BEDROOMS EAST = 5 TOTAL + BAD ABOVE VASKEROM + 26,5 m² OPPHOLD!) ---
    pb.rect(30, 256, 220, 224, fill="#eff6ff", opacity=0.88)       # 2.02 Bad / Vask (5,0 m² rett over Vaskerom 1.etg!)
    pb.rect(256, 30, 198, 393, fill="#f8fafc", opacity=0.92)       # 2.01 Gang / Entré (7,6 m² — lukket 2-mannsbolig!)
    pb.rect(30, 480, 424, 656, fill="#fffbeb", opacity=0.85)       # 2.03 Opphold / Loftstue + Spis (~26,5 m²)
    pb.rect(454, 30, 382, 393, fill="#f0fdf4", opacity=0.78)       # 2.07 Hovedsoverom (14,9 m²)
    pb.rect(454, 423, 382, 225, fill="#f0fdf4", opacity=0.70)      # 2.06 Soverom 2 (8,3 m²)
    pb.rect(454, 648, 382, 225, fill="#f0fdf4", opacity=0.74)      # 2.05 Soverom 3 (8,3 m²)
    pb.rect(454, 873, 382, 263, fill="#fef3c7", opacity=0.62)      # 2.04 Sov 4 / Kjøkken-opsjon (9,8 m²)

    # --- INTERIOR WALLS ---
    pb.wall_v(256, 30, 480, 12)     # Stair + Bad east wall
    pb.wall_h(30, 256, 256, 12)     # Stair south wall
    pb.wall_h(30, 256, 480, 12)     # Bad south wall
    pb.wall_h(256, 454, 256, 12)    # Closed 2-mannsbolig entry Hall divider
    pb.wall_v(454, 30, tl - 30, 14) # Main N-S bearing wall
    pb.wall_h(454, 836, 423, 14)    # Over existing E-W bearing wall #1 (4,23 m)
    pb.wall_h(454, 836, 648, 12)
    pb.wall_h(454, 836, 873, 12)

    # --- DOORS ---
    pb.door(256, 158, 82, "v_down_right", wall_t=12)      # EI60 stair arrival door
    pb.door(310, 256, 90, "h_right_down", wall_t=12)      # Inner Hall door
    pb.door(256, 310, 80, "v_down_left", wall_t=12)       # Bad 2.etg
    pb.door(454, 280, 82, "v_down_right", wall_t=12)      # Hovedsoverom
    pb.door(454, 490, 82, "v_down_right", wall_t=12)      # Soverom 2
    pb.door(454, 710, 82, "v_down_right", wall_t=12)      # Soverom 3
    pb.door(454, 920, 82, "v_down_right", wall_t=12)      # Sov 4 / Kjøkken

    # Balcony doors (west to 9,3 m² west balcony + south to 8,2 m² south balcony)
    pb.rect(0, 558, 30, 128, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(15, 558, 15, 686, stroke="#0284c7", sw=3)
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=False)

    # --- WINDOWS ---
    pb.window_h(120, 235, 15, 30)
    pb.window_v(15, 105, 225, 30)
    pb.window_v(15, 320, 415, 30)
    pb.window_v(15, 929, 1059, 30)
    pb.window_h(105, 235, tl - 15, 30)
    pb.window_h(631, 761, tl - 15, 30)
    for cy_e in [220, 535, 760, 1005]:
        pb.window_v(851, cy_e - 58, cy_e + 58, 30)

    # --- FIXTURES & FURNITURE 2. ETG ---
    pb.stairs_u(36, 36, 212, 212, floor=2)
    # Bad / Vask 2.etg (5,0 m² — rett over Vaskerom 1.etg!)
    pb.rect(40, 384, 90, 88, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(40, 384, 130, 472, stroke="#60a5fa", sw=1.2)
    pb.line(130, 384, 40, 472, stroke="#60a5fa", sw=1.2)
    pb.rect(42, 266, 44, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(120, 264, 118, 46, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.washer_dryer(164, 412, count=1, vertical=False)

    # 4 East Bedrooms
    pb.double_bed(618, 46, w=180, h=200, head="top")
    pb.wardrobe(466, 40, 58, 220, "Skap")
    pb.single_bed(620, 442, w=200, h=104, head="right")
    pb.wardrobe(474, 584, 145, 48, "Skap")
    pb.single_bed(620, 668, w=200, h=104, head="right")
    pb.wardrobe(474, 810, 145, 48, "Skap")
    pb.single_bed(620, 892, w=200, h=104, head="right")
    pb.rect(505, 1042, 305, 76, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(658, 1084, "Klargjort kjøkken (2-mannsbolig)", size=11, weight="700", fill="#c2410c")

    # 2.03 Opphold / Loftstue + Spis (26,5 m² — sofa facing west balcony view + stove + north TV, 100% clear of balcony door & stove!)
    pb.tv_bench(60, 492, 180, 36)
    pb.rect(318, 515, 76, 175, fill="#ffffff", stroke="#475569", sw=1.8, rx=5)
    pb.rect(374, 515, 20, 175, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=3)
    pb.coffee_table(244, 552, 54, 100)
    pb.armchair(132, 558, 68, 68)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="north_stove")
    pb.dining_table(165, 950, 200, 90, seats=6)

    # Labels
    pb.room_label(103, 142, "Trapp", "4,8 m²")
    pb.room_label(142, 355, "Bad/Vask", "5,0 m²")
    pb.room_label(355, 112, "Hall", "4,5 m²", "(2-mannsbolig)")
    pb.room_label(668, 316, "Hovedsoverom", "14,9 m²")
    pb.room_label(575, 515, "Soverom 2", "8,3 m²")
    pb.room_label(575, 742, "Soverom 3", "8,3 m²")
    pb.room_label(575, 975, "Sov 4 / Kjøkken", "9,8 m²")
    pb.text(350, 748, "OPPHOLD / LOFTSTUE", size=14.5, weight="800", fill="#059669")
    pb.text(350, 766, "~26,5 m² (inkl. spisedel)", size=10.5, weight="700", fill="#047857")

    # Dimensions
    pb.dim_h(0, 866, -335, "8,66 m (100 % rett boks i 2. etg!)", bold=True)
    pb.dim_h(-wd, 0, -335, "2,28 m balkong", color="#059669", bold=True)
    pb.dim_v(925, 30, 423, "3,93 m (bærevegg)", text_offset=24)
    pb.dim_v(925, 423, 648, "2,25 m", text_offset=24)
    pb.dim_v(925, 648, 873, "2,25 m", text_offset=24)
    pb.dim_v(925, 873, 1136, "2,63 m", text_offset=24)


def main():
    W, H = 3280, 2320
    pb1 = PlanBuilder(ox=455, oy=560)
    pb2 = PlanBuilder(ox=2085, oy=560)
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
        f'<text x="64" y="60" font-size="37" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KB-BASERT KOMPAKT: Uten 2. etg vest-tilbygg & uten syd-tilbygg (11,66 × 8,66 m)")}</text>',
        f'<text x="64" y="102" font-size="21" font-weight="500" fill="#cbd5e1">{esc("100 % gjenbruk av eksisterende grunnmur (0 m syd • 0 m oppv. nord • 0 m vest 2.etg) • 100 % rett saltak (0 kilrenner!) • 5 soverom totalt")}</text>',
        f'<g transform="translate({W - 140}, 68)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 11,14 0,6 -11,14" fill="#ffffff"/>'
        '<text x="0" y="28" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{455 + 310}" y="182" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (11,5 m² Gang/Gard. • skjermet WC/Bad/Sov • 1-etg vest på eksist. grunnmur)</text>',
        f'<text x="{2085 + 310}" y="182" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (Rett 11,66 × 8,66 m boks • 4 soverom + 26,5 m² Opphold + Vest- &amp; Sydbalkong)</text>',
        f'<line x1="{W / 2}" y1="158" x2="{W / 2}" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="12,10"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="60" y="{H - 122}" width="{W - 120}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="95" y="{H - 84}" font-size="18" font-weight="800" fill="#047857">{esc("KB-Kompakt (lavest kostnad + maks skatt):")}</text>')
    svg.append(f'<text x="530" y="{H - 84}" font-size="16.5" font-weight="600" fill="#1e293b">{esc("• 100 % på eksist. grunnmur  • 100 % rett 32,7° saltak (0 tverrfløy-tak / 0 pipekollisjon!)  • 5 soverom totalt (1 i 1.etg + 4 i 2.etg)")}</text>')
    svg.append(f'<text x="95" y="{H - 48}" font-size="16.5" font-weight="600" fill="#1e293b">{esc("• 11,5 m² Gang/Gard. m/ god skoplass & 0 dører i stua  • Full livsløpsstandard 1.etg (M10, Ø 1,50 m, trinnfri dusj, 12 mm rupanel+fibergips)  • Enkel 2-mannsbolig")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_kb_kompakt_uten_2etg_tilbygg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
