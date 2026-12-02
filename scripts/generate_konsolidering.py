#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plan for Myrteveien 6 —
UTKAST «KONSOLIDERING» — 2. ETASJE (Rev 3):
  - Main house 2. etg: 100 % straight 11,66 × 8,66 m rectangle -> 100 % straight 32,7° gable roof
    (0 cross-wing roof, 0 valleys, 0 chimney conflict!)
  - STRUCTURAL RIDGE WALL (Rev 3):
      * Longitudinal load-bearing wall (west wall of Hovedsoverom, Bad 2.etg, Sov 2) is centered at
        X = 4,33 m (exact center of 8,66 m house: 4,33 | 4,33 m), carrying the roof ridge continuously
        through the full height of the house (down to basement/1F)!
      * South of Sov 2 (Y=830..1136, only 3,06 m span), a ridge beam spans from the center column at
        (4,33, 8,30) straight to the south gable over the 100 % CENTERED south veranda door!
  - 100 % SYMMETRICAL SOUTH GABLE:
      * Centered double veranda door (150 cm, X=358..508) centered on X=433!
      * Centered 9,0 m² south veranda (3,90 × 2,30 m, X=238..628 on 2 slender columns)!
      * Mirror-symmetrical flanking gable windows (X=85..205 & X=661..781, both 85 cm from corners)!
      * Soverom 3 west wall stepped east to X=528 (20 cm clear of centered door) -> 9,1 m² (3,02 × 3,00 m)
        clean square corner bedroom + expanded 18,0 m² Spisestue with unobstructed sightline straight out!
  - East side (from Alt 1):
      * Hovedsoverom (14,0 m², 3,95 × 3,54 m)
      * Bad 2.etg (7,4 m², 3,95 × 1,88 m — narrow 62 cm window aligned south, 94x94 shower, WC, double vanity)
      * Soverom 2 / Kjøkken-opsjon (9,0 m², 3,95 × 2,28 m — adjacent to Bad 2.etg plumbing & Spisestue!)
      * Soverom 3 (9,1 m², 3,02 × 3,00 m — adjusted east for centered south veranda door!)
  - West/North core (from Alt 1):
      * Trapp (4,8 m², enclosed 2-mannsbolig stairwell)
      * Hall (3,6 m², closed 2-mannsbolig entry)
      * Avlang Bod / Vask (4,0 m², 2,59 × 1,54 m south of stair, Y=256..423 aligned w/ existing 4,23 m wall!)
        -> 2,65 m wide TV-vegg + 1,30 m wide hallway!
  - Room-divider wall from original chimney to west wall (X=30..135, Y=748, NO fireplace in 2. etg!):
      * North of divider (Y=423..748): Defined, cozy TV-stue (~12,8 m²) w/ sofa backed against divider/chimney
        facing TV-vegg & wide double veranda door out to centered 14,8 m² west veranda!
      * South of divider (Y=748..1136): Generous Spisestue (~18,0 m²) w/ 8-pers dining table (2,00 × 0,95 m)
        and clear axial walk-through straight out the 100 % centered south veranda door!

Output: assets/images/drawings/plan_konsolidering_2etg.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166          # 100 % original main house length in 2. etg!
CENTER_X = 433          # Exact center of 8,66 m house -> ridge-bearing center wall (4,33 | 4,33 m)!
SOV3_X = 528            # Soverom 3 west wall stepped east of centered 150 cm south door (X=358..508)!
WEST_VER_Y1 = 318       # 100 % CENTERED on 11,66 m: 3,18 | 5,30 | 3,18 m!
WEST_VER_Y2 = 848
WEST_VER_D = 280        # 2,80 m deep west veranda (14,8 m²)


def draw_konsolidering_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    cx_ridge = CENTER_X
    s3x = SOV3_X
    wy1, wy2, wd = WEST_VER_Y1, WEST_VER_Y2, WEST_VER_D

    # --- OUTER SHELL (100 % STRAIGHT 11,66 × 8,66 m RECTANGLE) ---
    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(30, 30), (836, 30), (836, tl - 30), (30, tl - 30)]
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
    sv_x = int(cx_ridge - sv_w / 2)   # 238..628 (100 % centered on south gable!)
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
    pb.text(cx_ridge, tl + 32, "SYD-VERANDA — 9,0 m² (3,90 × 2,30 m • 2 søyler)", size=12.5, weight="800", fill="#047857")

    # --- ZONE TINTS ---
    # West side (X = 30..425, net width 3,95 m)
    pb.rect(30, 256, 265, 167, fill="#ecfdf5", opacity=0.92)       # Avlang Bod / Vask (4,0 m² — 2,59 × 1,54 m!)
    pb.rect(256, 30, 169, 226, fill="#f8fafc", opacity=0.94)       # Hall (3,6 m² — lukket 2-mannsbolig-entré!)
    pb.rect(295, 256, 130, 167, fill="#f8fafc", opacity=0.72)      # 1,30 m mellomgang forbi Bod/Vask!

    # East side (Hovedsoverom, Bad 2.etg, Sov 2 align with center ridge wall X=433; Sov 3 stepped east to X=528!)
    pb.rect(441, 30, 395, 360, fill="#f0fdf4", opacity=0.78)       # Hovedsoverom (14,0 m²)
    pb.rect(441, 390, 395, 200, fill="#eff6ff", opacity=0.88)      # Bad 2.etg (7,4 m²)
    pb.rect(441, 590, 395, 240, fill="#fef3c7", opacity=0.65)      # Soverom 2 / Kjøkken-opsjon (9,0 m²)
    pb.rect(s3x + 6, 830, 836 - (s3x + 6), 306, fill="#f0fdf4", opacity=0.74)  # Soverom 3 (9,1 m², 3,02 × 3,00 m!)

    # TV-stue (north of divider Y=748) & expanded Spisestue (south of Y=748, opens east to X=522 south of Sov 2!)
    pb.rect(30, 423, 395, 325, fill="#fffbeb", opacity=0.90)       # TV-stue (~12,8 m²)
    pb.rect(30, 748, 395, 82, fill="#fefce8", opacity=0.85)        # Spisestue north strip
    pb.rect(30, 830, s3x - 36, 306, fill="#fefce8", opacity=0.85)  # Spisestue wide south bay (4,92 m wide!)

    pb.rect(305, 423, 120, 407, fill="#f1f5f9", opacity=0.82)
    pb.line(305, 423, 305, 830, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(365, 626, "Gangpassasje 120 cm", size=12.5, weight="700", fill="#64748b", rotate=-90)

    # --- INTERIOR WALLS ---
    pb.wall_v(256, 30, 256, 12)             # Stair east wall
    pb.wall_h(30, 295, 256, 12)             # Stair / Bod-Vask north wall
    pb.wall_v(295, 256, 423, 12)            # Elongated Bod/Vask east wall (X=295 -> 2,59 m net width!)
    pb.wall_h(30, 295, 423, 14)             # Bod/Vask south wall / 2,65 m TV-vegg (aligned w/ 1946 4,23 m wall!)
    pb.wall_h(256, cx_ridge, 256, 12)       # Closed 2-mannsbolig Hall divider

    # MAIN CENTER RIDGE-BEARING WALL (X = 433 = exact center of 8,66 m house, Y = 30..830!)
    # Carries roof ridge continuously through full height of house (west wall of Hovedsoverom, Bad, Sov 2)
    pb.wall_v(cx_ridge, 30, 830, 15, fill="#1e293b")
    # Pure straight 32,7° main ridge axis (wall Y=30..830 + ridge beam 3,06 m span Y=830..1136 over centered door!)
    pb.line(cx_ridge, -45, cx_ridge, tl + 10, stroke="#059669", sw=2.2, dash="10,6", opacity=0.88)
    pb.text(cx_ridge, -58, "Senter hovedmøne 32,7° = bærevegg i hele husets høyde (4,33 | 4,33 m)", size=13, weight="800", fill="#047857")
    # Structural ridge-bearing column markers (matches existing 1946 drawing's red column notation)
    for sy in [36, 390, 590, 830]:
        pb.rect(cx_ridge - 6, sy - 6, 12, 12, fill="#dc2626", stroke="#7f1d1d", sw=1.2)
    # Dashed ridge beam label over the 3,06 m open span south of Sov 2
    pb.text(cx_ridge + 14, 980, "Mønebjelke i tak (3,06 m spenn)", size=10, weight="700", fill="#047857", rotate=-90)

    pb.wall_h(cx_ridge, 836, 390, 12)       # Hovedsoverom / Bad 2.etg
    pb.wall_h(cx_ridge, 836, 590, 12)       # Bad 2.etg / Soverom 2 (Kjøkken-opsjon)
    pb.wall_h(cx_ridge, 836, 830, 12)       # Soverom 2 / Soverom 3 (and step-out to X=528!)
    pb.wall_v(s3x, 830, tl - 30, 12)        # Soverom 3 west wall stepped east to X=528 (20 cm clear of centered door!)

    # Room-divider wall from original chimney (X=135) straight to west exterior wall (X=30) at Y=748!
    pb.wall_h(30, 135, 748, 14, fill="#334155")
    pb.text(82, 770, "Romdeler", size=10, weight="800", fill="#334155")

    # --- DOORS ---
    pb.door(256, 158, 82, "v_down_right", wall_t=12)          # EI60 stair arrival door into closed Hall
    pb.door(312, 256, 90, "h_right_down", wall_t=12)          # Inner Hall door into apartment
    pb.door(295, 300, 82, "v_down_left", wall_t=12)           # Elongated Bod / Vask door
    pb.door(cx_ridge, 272, 82, "v_down_right", wall_t=15)     # Hovedsoverom
    pb.door(cx_ridge, 445, 80, "v_down_right", wall_t=15)     # Bad 2.etg
    pb.door(cx_ridge, 645, 82, "v_down_right", wall_t=15)     # Soverom 2 / Kjøkken-opsjon
    pb.door(s3x, 850, 80, "v_down_right", wall_t=12)          # Soverom 3 (cleanly inside stepped wall X=528!)

    # Veranda doors:
    # 1. WEST double veranda door (centered in TV-stue Y=518..650, opening out onto centered 5,30 m west veranda!)
    pb.rect(0, 518, 30, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(15, 518, 15, 650, stroke="#0284c7", sw=3)
    pb.line(0, 518, -62, 518, stroke="#334155", sw=2.4)
    pb.line(0, 650, -62, 650, stroke="#334155", sw=2.4)
    px_w, py_w1 = pb.p(0, 518)
    _, py_w2 = pb.p(0, 650)
    pb.path(f"M {px_w - 62:.1f} {py_w1:.1f} A 62 62 0 0 0 {px_w:.1f} {py_w1 + 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w - 62:.1f} {py_w2:.1f} A 62 62 0 0 1 {px_w:.1f} {py_w2 - 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    # 2. SOUTH double veranda door — 100 % CENTERED on south gable (X=358..508, cx=433 -> 20 cm clear of Soverom 3!)
    pb.double_terrace_door_h(cx_ridge, tl - 15, 150, wall_t=30, swing_down=False)

    # --- WINDOWS (100 % SYMMETRICAL SOUTH GABLE!) ---
    pb.window_h(128, 252, 15, 30)           # Trapp nord 2.etg
    pb.window_v(15, 105, 225, 30)           # Trapp vest
    pb.window_v(15, 298, 388, 30)           # Avlang Bod / Vask vest
    pb.window_v(15, 440, 498, 30)           # TV-stue sidelys nord (ev. fastfelt)
    pb.window_v(15, 790, 910, 30)           # Spisestue vest nord (ut mot sørdelen av vest-veranda!)
    pb.window_v(15, 975, 1095, 30)          # Spisestue vest sør
    pb.window_h(85, 205, tl - 15, 30)       # Sørgavl vest (85 cm fra hjørne, 33 cm klar av 3,90 m syd-veranda!)
    pb.window_h(661, 781, tl - 15, 30)      # Sørgavl øst — Soverom 3 (85 cm fra hjørne, 100 % speilsymmetrisk!)
    # East 4 axes (Alt 1 exact: narrow 62 cm Bad window aligned south!)
    pb.window_v(851, 220 - 62, 220 + 62, 30)
    pb.window_v(851, 495, 495 + 62, 30)
    pb.window_v(851, 710 - 62, 710 + 62, 30)
    pb.window_v(851, 990 - 62, 990 + 62, 30)

    # --- FIXTURES & FURNITURE ---
    pb.stairs_u(36, 36, 212, 212, floor=2)

    # Avlang Bod / Vask (4,0 m² — 2,59 × 1,54 m: V + T + lang benk + høyskap!)
    pb.washer_dryer(40, 268, count=2, vertical=False)
    pb.wardrobe(40, 366, 178, 46, "Benk / Skap 1,78 m")
    pb.wardrobe(170, 268, 114, 44, "Skap")

    # East side (Hovedsoverom, Bad 2.etg, Sov 2 = 3,95 m wide!)
    pb.double_bed(618, 42, w=180, h=200, head="top")
    pb.wardrobe(448, 40, 58, 215, "Skap")

    # Bad 2.etg (7,4 m²)
    pb.rect(734, 398, 94, 94, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(734, 398, 828, 492, stroke="#60a5fa", sw=1.2)
    pb.line(828, 398, 734, 492, stroke="#60a5fa", sw=1.2)
    pb.rect(545, 400, 152, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(568, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(634, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(454, 400, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.wardrobe(542, 534, 160, 44, "Skap")

    # Soverom 2 / Alternativt Kjøkken (9,0 m² — rett vegg-i-vegg med Bad 2.etg rør & nær Spisestue!)
    pb.single_bed(630, 610, w=200, h=108, head="right")
    pb.wardrobe(448, 755, 135, 50, "Skap")
    pb.rect(600, 742, 224, 74, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(712, 774, "Alternativt kjøkken", size=10.5, weight="800", fill="#c2410c")
    pb.text(712, 790, "(rør vegg-i-vegg m/ Bad!)", size=9.5, weight="600", fill="#c2410c")

    # Soverom 3 (9,1 m² — 3,02 × 3,00 m, justert øst for sentrert syd-verandadør!)
    pb.single_bed(626, 850, w=200, h=108, head="right")
    pb.rect(655, 1068, 162, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(736, 1099, "Skrivepult", size=11.5, weight="600", fill="#475569")
    pb.wardrobe(s3x + 10, 972, 56, 150, "Skap")

    # --- CLEAN ORIGINAL 1946 CHIMNEY CORE INTEGRATED WITH ROOM-DIVIDER WALL (NO FIREPLACE!) ---
    cx, cy, cw, ch = 135, 720, 95, 55
    pb.rect(cx, cy, cw, ch, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw / 2, cy + ch + 18, "Orig. pipe 95×55 (ingen peis)", size=10.5, weight="700", fill="#9a3412")

    # --- TV-STUE (NORTH OF ROOM-DIVIDER Y=423..748) ---
    pb.tv_bench(62, 434, 200, 38)
    # 3-seater sofa backed against room-divider wall & chimney (Y=628..710) facing TV (140 cm clear east!)
    pb.rect(72, 628, 212, 82, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(72, 688, 212, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(118, 552, 120, 54)

    # --- SPISESTUE (SOUTH OF ROOM-DIVIDER Y=748..1136 — 18,0 m² w/ CLEAR WALKWAY TO CENTERED SOUTH DOOR!) ---
    # dining_table takes CENTER (cx, cy)! Center at (232, 958) -> X=132..332 (102 cm vest, 190 cm øst til Sov 3, fri akse til sentrert dør!)
    pb.dining_table(232, 958, 200, 95, seats=8)

    # --- LABELS ---
    pb.room_label(103, 142, "Trapp", "4,8 m²")
    pb.text(122, 349, "Bod / Vask 4,0 m²", size=12.5, weight="800", fill="#0f172a")
    pb.room_label(341, 114, "Hall", "3,6 m²", "(lukket 2-mannsbolig)")
    pb.room_label(675, 304, "Hovedsoverom", "14,0 m²")
    pb.room_label(635, 502, "Bad 2.etg", "7,4 m²")
    pb.room_label(576, 660, "Sov 2", "9,0 m²")
    pb.room_label(718, 1008, "Soverom 3", "9,1 m²")
    pb.text(172, 518, "TV-STUE ~12,8 m²", size=15.5, weight="800", fill="#059669")
    pb.text(232, 835, "SPISESTUE ~18,0 m²", size=16, weight="800", fill="#854d0e")
    pb.text(232, 854, "(2,00 × 0,95 m bord • fri akse til sentrert dør)", size=10, weight="600", fill="#a16207")

    # --- DIMENSIONS ---
    pb.dim_h(0, 866, -150, "8,66 m (100 % rett hovedkropp i 2. etg!)", bold=True)
    pb.dim_h(0, cx_ridge, -104, "4,33 m (vest)", color="#047857", bold=True)
    pb.dim_h(cx_ridge, 866, -104, "4,33 m (øst — mønebærende sentervegg)", color="#047857", bold=True)
    pb.dim_h(-wd, 0, -150, "2,80 m vest-veranda", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 55, "3,90 m (9,0 m² syd-veranda — sentrert)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "3,18 m (speilet)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "5,30 m (100 % sentrert!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "3,18 m (speilet)", color="#059669", bold=True)
    pb.dim_v(925, 30, 390, "3,60 m", text_offset=24)
    pb.dim_v(925, 390, 590, "2,00 m", text_offset=24)
    pb.dim_v(925, 590, 830, "2,40 m", text_offset=24)
    pb.dim_v(925, 830, 1136, "3,06 m", text_offset=24)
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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 3): 2. ETASJE")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Mønebærende sentervegg (4,33 | 4,33 m) • Sentrert syd-verandadør (Sov 3 justert til 9,1 m²) • Sentrert vest-veranda (14,8 m²) • Ingen peis")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — 11,66 × 8,66 m (Mønebærevegg 4,33 | 4,33 m • 100 % symmetrisk sørgavl • TV-stue + Spisestue)</text>',
    ]
    svg.extend(pb2.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 84}" font-size="17" font-weight="800" fill="#047857">{esc("Konsolidering 2. etg (Rev 3):")}</text>')
    svg.append(f'<text x="360" y="{H - 84}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Mønebærende sentervegg i 4,33 m-aksen (Hovedsov / Bad / Sov 2) + mønebjelke 3,06 m over åpen Spisestue til sørgavl")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• 100 % sentrert 150 cm syd-verandadør (X=358..508) + speilsymmetriske gavl-vinduer • Sov 3 trukket til 3,02×3,00 m (9,1 m²) • Avlang 4,0 m² Bod/Vask")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
