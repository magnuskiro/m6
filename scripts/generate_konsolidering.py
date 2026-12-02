#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plan for Myrteveien 6 —
UTKAST «KONSOLIDERING» — 2. ETASJE (Rev 5):
  - Main house 2. etg: 100 % straight 11,66 × 8,66 m rectangle -> 100 % straight 32,7° gable roof
    (21 cm existing outer walls -> 8 240 mm exact interior width: 3 980 + 150 + 4 110 = 8 240 mm!)
  - EXACT STRUCTURAL GEOMETRY (matches 1946 & KB Arkitekter survey to the millimeter!):
      * West outer wall inner face (X=21) to center load-bearing wall west face (X=419) = EXACT 3 980 mm!
      * Center load-bearing wall (150 mm, X=419..434, west wall of Bad & Sov 2) carries the roof ridge
        through the full height of the house!
      * Bad 2.etg & Sov 2 interior E-W width (X=434..845) = EXACT 4 110 mm!
      * Hovedsoverom west wall stepped east (X=445..460) -> interior E-W width (X=460..845) = EXACT 3 855 mm!
      * South of Sov 2 (Y=830..1145, 3,15 m span), ridge beam carries roof load to south gable over the
        100 % CENTERED south veranda door (X=358..508)!
  - SWAPPED LIVING ZONES (Rev 5):
      * NORTH of chimney/room-divider (Y=423..748): SPISESTUE (~12,9 m²) right beside centered 14,8 m²
        west veranda & close to Sov 2 (alternative kitchen), w/ 8-pers table (2,00 × 0,95 m) + skjenk!
      * SOUTH of chimney/room-divider (Y=748..1145): TV-STUE / SOFAGRUPPE (~18,4 m²) w/ TV on divider/chimney
        (zero glare!), L-sofa in SW corner, and wide unobstructed axis straight out centered south veranda door!
  - DOORS & WINDOWS REFINEMENTS (Rev 5):
      * Bad 2.etg door (Y=500..580) & Sov 2 door (Y=600..682) placed right beside their shared wall (Y=590)!
      * Stair continues UP to attic (OPP LOFT / NED 1.etg break line)!
      * North window moved cleanly into Hall (X=295..405)!
      * Narrow window (55 cm) in Bod / Vask (Y=308..363)!
      * Removed extra sidelight window next to west veranda door!

Output: assets/images/drawings/plan_konsolidering_2etg.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166          # 100 % original main house length in 2. etg!
WALL_OUT = 21           # Existing 1946 21 cm outer walls (8 240 mm interior width)
RIDGE_X = 433           # Exact geometric house center / roof ridge (4,33 | 4,33 m)
CX_WALL = 426.5         # 150 mm center load-bearing wall: X=419..434 -> EXACT 3 980 mm west (21..419) & 4 110 mm east (434..845)!
HOVEDSOV_X = 452.5      # 150 mm Hovedsoverom west wall: X=445..460 -> EXACT 3 855 mm interior E-W width (460..845)!
SOV3_X = 528            # Soverom 3 west wall stepped east of centered 150 cm south door (X=358..508)!
WEST_VER_Y1 = 318       # 100 % CENTERED on 11,66 m: 3,18 | 5,30 | 3,18 m!
WEST_VER_Y2 = 848
WEST_VER_D = 280        # 2,80 m deep west veranda (14,8 m²)


def draw_konsolidering_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    hs_x = HOVEDSOV_X
    s3x = SOV3_X
    wy1, wy2, wd = WEST_VER_Y1, WEST_VER_Y2, WEST_VER_D

    # --- OUTER SHELL (100 % STRAIGHT 11,66 × 8,66 m RECTANGLE, 21 cm EXISTING WALLS -> 8 240 mm CLEAR!) ---
    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(wo, wo), (866 - wo, wo), (866 - wo, tl - wo), (wo, tl - wo)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # --- WEST VERANDA (100 % CENTERED ON WEST WALL: 3,18 | 5,30 | 3,18 m = 11,66 m -> 14,8 m²) ---
    pb.rect(-wd, wy1, wd, wy2 - wy1, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.76)
    for by in range(wy1 + 22, wy2, 22):
        pb.line(-wd + 2, by, -2, by, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(-wd + 6, wy1 + 6, wd - 12, wy2 - wy1 - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    # Outdoor lounge furniture on centered 14,8 m² west veranda
    pb.rect(-wd + 42, wy1 + 48, 165, 60, fill="#ffffff", stroke="#64748b", sw=1.4, rx=5, opacity=0.88)
    pb.rect(-wd + 76, wy1 + 126, 95, 42, fill="#ffffff", stroke="#64748b", sw=1.3, rx=4, opacity=0.88)
    pb.rect(-wd + 50, wy2 - 115, 62, 62, fill="#ffffff", stroke="#64748b", sw=1.3, rx=6, opacity=0.88)
    pb.rect(-wd + 145, wy2 - 115, 62, 62, fill="#ffffff", stroke="#64748b", sw=1.3, rx=6, opacity=0.88)
    pb.text(-wd / 2, (wy1 + wy2) / 2 - 10, "VEST-VERANDA", size=15.5, weight="800", fill="#047857")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 12, "14,8 m² (5,30 × 2,80 m)", size=12, weight="700", fill="#334155")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 30, "(100 % sentrert: 3,18 | 5,30 | 3,18 m)", size=10.5, weight="600", fill="#475569")

    # --- SOUTH VERANDA (-10 % SMALLER: 3,90 × 2,30 m = 9,0 m² on 2 slender columns, 100 % CENTERED!) ---
    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)   # 238..628 (100 % centered on south gable!)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.76)
    for bx in range(sv_x + 20, sv_x + sv_w, 20):
        pb.line(bx, tl + 2, bx, tl + sv_d - 2, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(sv_x + 6, tl + 6, sv_w - 12, sv_d - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    # 2 slender support columns
    pb.rect(sv_x + 8, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 22, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    # Outdoor table + chairs centered cleanly on 9,0 m² south veranda
    pb.rect(363, tl + 86, 140, 76, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
    for cx_c in [384, 446]:
        pb.rect(cx_c, tl + 56, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
        pb.rect(cx_c, tl + 168, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(rx, tl + 32, "SYD-VERANDA — 9,0 m² (3,90 × 2,30 m • 2 søyler)", size=12.5, weight="800", fill="#047857")

    # --- ZONE TINTS ---
    # West/North core (open Trapp + Hall stairwell w/ 1 closed 2-mannsbolig door at Y=250!)
    pb.rect(wo, 250, 285 - wo, 173, fill="#ecfdf5", opacity=0.92)                 # Avlang Bod / Vask (4,1 m²)
    pb.rect(239, wo, (hs_x - 7.5) - 239, 250 - wo, fill="#f8fafc", opacity=0.94)  # Åpen Hall mot trapp (4,5 m² — med nordvindu!)
    pb.rect(285, 250, (hs_x - 7.5) - 285, 140, fill="#f8fafc", opacity=0.72)
    pb.rect(285, 390, (cw - 7.5) - 285, 33, fill="#f8fafc", opacity=0.72)

    # East side:
    #   * Hovedsoverom: X=460..845 -> EXACT 3 855 mm interior E-W width!
    #   * Bad 2.etg & Sov 2: X=434..845 -> EXACT 4 110 mm interior E-W width!
    #   * Soverom 3: X=534..845 -> 3,11 × 3,09 m = 9,6 m² (adjusted for centered south veranda door!)
    pb.rect(hs_x + 7.5, wo, (866 - wo) - (hs_x + 7.5), 390 - wo, fill="#f0fdf4", opacity=0.78)
    pb.rect(cw + 7.5, 390, (866 - wo) - (cw + 7.5), 200, fill="#eff6ff", opacity=0.88)
    pb.rect(cw + 7.5, 590, (866 - wo) - (cw + 7.5), 240, fill="#fef3c7", opacity=0.65)
    pb.rect(s3x + 6, 830, (866 - wo) - (s3x + 6), (tl - wo) - 830, fill="#f0fdf4", opacity=0.74)

    # SWAPPED LIVING ZONES:
    #   * NORTH of divider (Y=423..748, X=21..419 = EXACT 3 980 mm): SPISESTUE (~12,9 m²)
    #   * SOUTH of divider (Y=748..1145, opens east to X=522): TV-STUE / SOFA (~18,4 m²)
    pb.rect(wo, 423, (cw - 7.5) - wo, 325, fill="#fefce8", opacity=0.88)
    pb.rect(wo, 748, (cw - 7.5) - wo, 82, fill="#fffbeb", opacity=0.90)
    pb.rect(wo, 830, (s3x - 6) - wo, (tl - wo) - 830, fill="#fffbeb", opacity=0.90)

    # Gangpassasje (110 cm along center load-bearing wall, X=309..419)
    pb.rect(309, 423, 110, 407, fill="#f1f5f9", opacity=0.80)
    pb.line(309, 423, 309, 830, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(364, 570, "Gangpassasje 110 cm", size=12, weight="700", fill="#64748b", rotate=-90)

    # --- INTERIOR WALLS ---
    # Open Trapp -> Hall (NO wall or door in front of stairs; stairs continue freely up to loft!)
    pb.wall_h(wo, hs_x, 250, 12)                # Continuous wall separating Trapp/Hall from Bod/Vask & apartment (EI60-ready!)
    pb.wall_v(285, 250, 423, 12)                # Elongated Bod/Vask east wall (X=285 -> 2,58 m net width!)
    pb.wall_h(wo, 285, 423, 14)                 # Bod/Vask south wall (aligned w/ existing 4,23 m wall!)

    # HOVEDSOVEROM WEST WALL: stepped east so inner width = EXACT 3 855 mm (X=460..845)!
    pb.wall_v(hs_x, wo, 390, 15, fill="#334155")

    # MAIN CENTER RIDGE-BEARING WALL (150 mm, X=419..434 -> EXACT 3 980 mm from west wall, carries roof ridge!)
    pb.wall_v(cw, 390, 830, 15, fill="#1e293b")
    # Pure straight 32,7° main ridge axis (X=433 = geometric center of 8,66 m house)
    pb.line(rx, -45, rx, tl + 10, stroke="#059669", sw=2.2, dash="10,6", opacity=0.86)
    pb.text(rx, -58, "Hovedmøne 32,7° = bærevegg Bad & Sov 2 (3 980 | 150 | 4 110 mm)", size=13, weight="800", fill="#047857")
    # Structural ridge-bearing column markers (matches existing 1946/KB red column notation!)
    for sy in [wo + 6, 390, 590, 830]:
        pb.rect(cw - 6, sy - 6, 12, 12, fill="#dc2626", stroke="#7f1d1d", sw=1.2)
    # Dashed ridge beam label over the 3,15 m open span south of Sov 2
    pb.text(rx + 14, 985, "Mønebjelke i tak (3,15 m spenn)", size=10, weight="700", fill="#047857", rotate=-90)

    pb.wall_h(cw, 866 - wo, 390, 12)            # Hovedsoverom / Bad 2.etg (bridges step from X=426.5 to X=452.5!)
    pb.wall_h(cw, 866 - wo, 590, 12)            # Shared wall Bad 2.etg / Sov 2 (both doors right next to this wall!)
    pb.wall_h(cw, 866 - wo, 830, 12)            # Soverom 2 / Soverom 3 (and step-out to X=528!)
    pb.wall_v(s3x, 830, tl - wo, 12)            # Soverom 3 west wall stepped east to X=528 (20 cm clear of centered door!)

    # Room-divider wall from original chimney (X=135) straight to west exterior wall (X=21) at Y=748!
    pb.wall_h(wo, 135, 748, 14, fill="#334155")
    pb.text(78, 738, "Romdeler", size=10, weight="800", fill="#334155")

    # --- DOORS ---
    pb.door(320, 250, 90, "h_right_down", wall_t=12)          # Apartment entry door from open Trapp/Hall (EI60-ready!)
    pb.door(285, 296, 82, "v_down_left", wall_t=12)           # Elongated Bod / Vask door
    pb.door(hs_x, 282, 82, "v_down_right", wall_t=15)         # Hovedsoverom (on stepped wall X=452.5!)
    # BOTH Bad 2.etg and Sov 2 doors placed right beside their shared wall (Y=590)!
    pb.door(cw, 580, 80, "v_up_right", wall_t=15)             # Bad 2.etg (hinged at Y=580 right next to Y=590!)
    pb.door(cw, 600, 82, "v_down_right", wall_t=15)           # Sov 2 / Kjøkken-opsjon (hinged at Y=600 right next to Y=590!)
    pb.door(s3x, 850, 80, "v_down_right", wall_t=12)          # Soverom 3 (cleanly inside stepped wall X=528!)

    # Veranda doors:
    # 1. WEST double veranda door (Y=518..650, opening out onto centered 5,30 m west veranda — NO extra sidelight window!)
    pb.rect(0, 518, wo, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(wo / 2, 518, wo / 2, 650, stroke="#0284c7", sw=3)
    pb.line(0, 518, -62, 518, stroke="#334155", sw=2.4)
    pb.line(0, 650, -62, 650, stroke="#334155", sw=2.4)
    px_w, py_w1 = pb.p(0, 518)
    _, py_w2 = pb.p(0, 650)
    pb.path(f"M {px_w - 62:.1f} {py_w1:.1f} A 62 62 0 0 0 {px_w:.1f} {py_w1 + 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w - 62:.1f} {py_w2:.1f} A 62 62 0 0 1 {px_w:.1f} {py_w2 - 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    # 2. SOUTH double veranda door — 100 % CENTERED on south gable (X=358..508, cx=433 -> 20 cm clear of Soverom 3!)
    pb.double_terrace_door_h(rx, tl - wo / 2, 150, wall_t=wo, swing_down=False)

    # --- WINDOWS ---
    pb.window_h(295, 405, wo / 2, wo)        # HALL nordvindu (fikset: 100 % inne i Hallen!)
    pb.window_v(wo / 2, 100, 220, wo)        # Trapp vest
    pb.window_v(wo / 2, 308, 363, wo)        # Bod / Vask vest — SMALT vindu (55 cm)!
    # (Sidelys-vindu ved vest-verandadør FJERNET!)
    pb.window_v(wo / 2, 795, 915, wo)        # TV-stue vest nord (ut mot sørdelen av vest-veranda!)
    pb.window_v(wo / 2, 975, 1095, wo)       # TV-stue vest sør
    pb.window_h(85, 205, tl - wo / 2, wo)    # Sørgavl vest (85 cm fra hjørne, 33 cm klar av 3,90 m syd-veranda!)
    pb.window_h(661, 781, tl - wo / 2, wo)   # Sørgavl øst — Soverom 3 (85 cm fra hjørne, 100 % speilsymmetrisk!)
    # East 4 axes (Alt 1 exact: narrow 62 cm Bad window aligned south!)
    pb.window_v(866 - wo / 2, 220 - 62, 220 + 62, wo)
    pb.window_v(866 - wo / 2, 495, 495 + 62, wo)
    pb.window_v(866 - wo / 2, 710 - 62, 710 + 62, wo)
    pb.window_v(866 - wo / 2, 990 - 62, 990 + 62, wo)

    # --- STAIRS CONTINUING UP TO ATTIC (OPP LOFT + NED 1.etg!) ---
    pb.stairs_u(27, 27, 212, 212, floor=2)
    # Break line across stair indicating continuation up to attic (loft)
    pb.line(130, 27, 195, 126, stroke="#0f172a", sw=2.0, dash="5,4")
    pb.text(192, 45, "OPP LOFT", size=10.5, weight="800", fill="#0369a1")
    pb.text(192, 232, "NED 1.etg", size=10, weight="800", fill="#b45309")

    # Avlang Bod / Vask (4,1 m² — 2,58 × 1,60 m: V + T + lang benk + høyskap!)
    pb.washer_dryer(30, 262, count=2, vertical=False)
    pb.wardrobe(30, 366, 178, 46, "Benk / Skap 1,78 m")
    pb.wardrobe(160, 262, 114, 44, "Skap")

    # Hovedsoverom (14,0 m² — EXACT 3 855 mm interior E-W width!)
    pb.double_bed(628, 34, w=180, h=200, head="top")
    pb.wardrobe(468, 32, 58, 225, "Skap")
    # Explicit interior width callout inside Hovedsoverom (3 855 mm)
    pb.line(462, 366, 843, 366, stroke="#047857", sw=1.3)
    pb.line(462, 358, 462, 374, stroke="#047857", sw=1.3)
    pb.line(843, 358, 843, 374, stroke="#047857", sw=1.3)
    pb.text(652, 359, "Indre bredde: 3 855 mm", size=11, weight="800", fill="#047857")

    # Bad 2.etg (7,7 m² — 4 110 mm interior E-W width; door at Y=500..580 next to shared wall!)
    pb.rect(742, 398, 94, 94, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(742, 398, 836, 492, stroke="#60a5fa", sw=1.2)
    pb.line(836, 398, 742, 492, stroke="#60a5fa", sw=1.2)
    pb.rect(548, 400, 156, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(572, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(638, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(448, 400, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.wardrobe(558, 534, 175, 44, "Skap")

    # Soverom 2 / Alternativt Kjøkken (9,4 m² — 4 110 mm E-W; door at Y=600..682 next to shared wall!)
    pb.single_bed(636, 610, w=200, h=108, head="right")
    pb.wardrobe(444, 700, 56, 118, "Skap")
    pb.rect(596, 742, 236, 74, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(714, 774, "Alternativt kjøkken", size=10.5, weight="800", fill="#c2410c")
    pb.text(714, 790, "(rør vegg-i-vegg m/ Bad!)", size=9.5, weight="600", fill="#c2410c")

    # Soverom 3 (9,6 m² — 3,11 × 3,09 m, justert øst for sentrert syd-verandadør!)
    pb.single_bed(636, 850, w=200, h=108, head="right")
    pb.rect(662, 1076, 164, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(744, 1107, "Skrivepult", size=11.5, weight="600", fill="#475569")
    pb.wardrobe(s3x + 10, 976, 56, 152, "Skap")

    # --- CLEAN ORIGINAL 1946 CHIMNEY CORE INTEGRATED WITH ROOM-DIVIDER WALL (NO FIREPLACE!) ---
    cx, cy, cw_p, ch_p = 135, 720, 95, 55
    pb.rect(cx, cy, cw_p, ch_p, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw_p / 2, cy - 8, "Orig. pipe 95×55 (ingen peis)", size=10, weight="700", fill="#9a3412")

    # --- SPISESTUE (NORTH OF ROOM-DIVIDER Y=423..748 — SWAPPED! Close to vest-veranda & Sov 2 alt. kitchen!) ---
    pb.wardrobe(56, 433, 185, 36, "Skjenk / Buffet")
    # 8-pers dining table (2,00 × 0,95 m) centered at (204, 594) -> clean clearance to label, vest door & chimney!
    pb.dining_table(204, 594, 200, 95, seats=8)

    # Explicit 3 980 mm interior width callout (west wall inner face X=21 to center load-bearing wall west face X=419)
    pb.line(23, 698, 417, 698, stroke="#047857", sw=1.3)
    pb.line(23, 690, 23, 706, stroke="#047857", sw=1.3)
    pb.line(417, 690, 417, 706, stroke="#047857", sw=1.3)
    pb.text(220, 691, "Vestvegg → senter bærevegg: 3 980 mm", size=10.5, weight="800", fill="#047857")

    # --- TV-STUE / SOFAGRUPPE (SOUTH OF ROOM-DIVIDER Y=748..1145 — SWAPPED! Zero-glare TV on divider/pipe!) ---
    pb.tv_bench(38, 784, 192, 36)
    # Spacious L-sofa / corner lounge in SW (X=52..302, Y=1002..1084 + chaise X=52..126, Y=916..1084) facing TV!
    # Leaves 100 % open sightline & walkway from Gangpassasje straight out centered south veranda door!
    pb.rect(52, 1004, 250, 80, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(52, 916, 76, 168, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    # Backrest cushions along south & west edges
    pb.rect(52, 1062, 250, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.rect(52, 916, 22, 168, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(150, 922, 118, 56)

    # --- LABELS ---
    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(116, 345, "Bod / Vask 4,1 m²", size=12.5, weight="800", fill="#0f172a")
    pb.room_label(346, 118, "Hall / Repos", "4,5 m²", "(åpen mot trapp)")
    pb.room_label(685, 290, "Hovedsoverom", "14,0 m²")
    pb.room_label(640, 492, "Bad 2.etg", "7,7 m²")
    pb.room_label(578, 668, "Sov 2", "9,4 m²")
    pb.room_label(722, 1012, "Soverom 3", "9,6 m²")
    pb.text(196, 496, "SPISESTUE ~12,9 m²", size=15.5, weight="800", fill="#854d0e")
    pb.text(204, 868, "TV-STUE / SOFA ~18,4 m²", size=16, weight="800", fill="#059669")
    pb.text(204, 886, "(TV på romdeler/pipe • fri akse til sentrert dør)", size=10, weight="600", fill="#047857")

    # --- DIMENSIONS ---
    pb.dim_h(0, 866, -150, "8,66 m (100 % rett hovedkropp i 2. etg!)", bold=True)
    pb.dim_h(0, rx, -104, "4,33 m (vest — 3 980 mm innv.)", color="#047857", bold=True)
    pb.dim_h(rx, 866, -104, "4,33 m (øst — 4 110 mm / 3 855 mm)", color="#047857", bold=True)
    pb.dim_h(-wd, 0, -150, "2,80 m vest-veranda", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 55, "3,90 m (9,0 m² syd-veranda — sentrert)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "3,18 m (speilet)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "5,30 m (100 % sentrert!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "3,18 m (speilet)", color="#059669", bold=True)
    pb.dim_v(925, wo, 390, "3,69 m", text_offset=24)
    pb.dim_v(925, 390, 590, "2,00 m", text_offset=24)
    pb.dim_v(925, 590, 830, "2,40 m", text_offset=24)
    pb.dim_v(925, 830, tl - wo, "3,15 m", text_offset=24)
    pb.dim_v(1015, 0, tl, "11,66 m (0 m syd-tilbygg i 2. etg!)", bold=True, text_offset=24)
    pb.dim_v(sv_x + sv_w + 45, tl, tl + sv_d, "2,30 m", color="#059669", text_offset=22)


def main():
    W, H = 1920, 2140
    pb2 = PlanBuilder(ox=530, oy=385)
    draw_konsolidering_floor2(pb2)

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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 5): 2. ETASJE")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#cbd5e1">{esc("3 980 | 150 | 4 110 mm • Hovedsov 3 855 mm • Spisestue nord + Sofa/TV sør • Bad/Sov 2-dører v/ fellesvegg • Trapp til loft")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — 11,66 × 8,66 m (Eksakte 1946-mål • Spisestue v/ vest-veranda • TV-stue v/ syd-veranda)</text>',
    ]
    svg.extend(pb2.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 84}" font-size="17" font-weight="800" fill="#047857">{esc("Konsolidering 2. etg (Rev 5):")}</text>')
    svg.append(f'<text x="360" y="{H - 84}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Vestvegg→bærevegg = 3 980 mm • Hovedsov = 3 855 mm • Bad & Sov 2-dører samlet v/ fellesvegg • Trapp går videre opp på loftet")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Spisestue nord (rett ut på vest-veranda) + TV-stue/L-sofa sør (TV på romdeler/pipe) • Nordvindu i Hall • Smalt 55 cm vindu på Bod/Vask • Ingen sidelys vest")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
