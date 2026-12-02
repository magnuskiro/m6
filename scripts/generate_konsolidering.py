#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plan for Myrteveien 6 —
UTKAST «KONSOLIDERING» — 2. ETASJE (Rev 2):
  - Main house 2. etg: 100 % straight 11,66 × 8,66 m rectangle -> 100 % straight 32,7° gable roof
    (0 cross-wing roof, 0 valleys, 0 chimney conflict!)
  - East side (from Alt 1):
      * Hovedsoverom (13,3 m², 3,60 m)
      * Bad 2.etg (7,0 m², 2,00 m — narrow 62 cm window aligned south, 94x94 shower, WC, double vanity)
      * Soverom 2 / Kjøkken-opsjon (9,2 m², 2,40 m — adjacent to Bad 2.etg plumbing & Spisestue!)
      * Soverom 3 (9,5 m², 3,06 m — ZERO conflict with south veranda door!)
  - West/North core (from Alt 1):
      * Trapp (4,8 m², enclosed 2-mannsbolig stairwell)
      * Hall (4,5 m², closed 2-mannsbolig entry)
      * Avlang Bod / Vask (4,0 m², 2,60 × 1,55 m south of stair, Y=256..415) -> 2,60 m wide TV-vegg + 1,74 m wide hallway!
  - Room-divider wall from original chimney to west wall (X=30..135, Y=748, NO fireplace in 2. etg!):
      * North of divider (Y=415..748): Defined, cozy TV-stue (~14,5 m²) w/ sofa backed against divider/chimney
        facing TV-vegg & wide double veranda door out to centered west veranda!
      * South of divider (Y=748..1136): Generous Spisestue (~16,5 m²) w/ properly sized 6-8 pers dining table (2,00 × 0,95 m)
        centered cleanly in the room, leading straight out south veranda door (X=290..440 -> 24 cm clear of Soverom 3)!
  - Two balanced verandas:
      * WEST VERANDA (100 % centered on west wall: 3,18 | 5,30 | 3,18 m = 11,66 m): 14,8 m² (5,30 × 2,80 m)
      * SOUTH VERANDA (-10 % smaller): 9,0 m² (3,90 × 2,30 m on 2 slender columns, clears both flanking windows!)

Output: assets/images/drawings/plan_konsolidering_2etg.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166          # 100 % original main house length in 2. etg!
WEST_VER_Y1 = 318       # 100 % CENTERED on 11,66 m: 3,18 | 5,30 | 3,18 m!
WEST_VER_Y2 = 848
WEST_VER_D = 280        # 2,80 m deep west veranda (14,8 m²)


def draw_konsolidering_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    wy1, wy2, wd = WEST_VER_Y1, WEST_VER_Y2, WEST_VER_D

    # --- OUTER SHELL (100 % STRAIGHT 11,66 × 8,66 m RECTANGLE) ---
    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(30, 30), (836, 30), (836, tl - 30), (30, tl - 30)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # Pure straight 32,7° main ridge overlay
    pb.line(433, -45, 433, tl + 45, stroke="#059669", sw=2.2, dash="10,6", opacity=0.72)
    pb.text(433, -60, "100 % rett hovedmøne 32,7° (0 tverrfløy-tak • 0 kilrenner • 0 pipekollisjon!)", size=13.5, weight="800", fill="#047857")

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

    # --- SOUTH VERANDA (-10 % SMALLER: 3,90 × 2,30 m = 9,0 m² on 2 slender columns!) ---
    sv_w, sv_d = 390, 230
    sv_x = int(433 - sv_w / 2)   # 238..628 (centered on south gable, clears both flanking windows!)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.76)
    for bx in range(sv_x + 20, sv_x + sv_w, 20):
        pb.line(bx, tl + 2, bx, tl + sv_d - 2, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(sv_x + 6, tl + 6, sv_w - 12, sv_d - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    # 2 slender support columns
    pb.rect(sv_x + 8, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 22, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    # Outdoor table + chairs on 9,0 m² south veranda
    pb.rect(363, tl + 82, 140, 80, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
    for cx_c in [384, 446]:
        pb.rect(cx_c, tl + 52, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
        pb.rect(cx_c, tl + 168, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(433, tl + 30, "SYD-VERANDA — 9,0 m² (3,90 × 2,30 m • 2 søyler)", size=12.5, weight="800", fill="#047857")

    # --- ZONE TINTS ---
    pb.rect(30, 256, 260, 159, fill="#ecfdf5", opacity=0.92)       # Avlang Bod / Vask (4,0 m² — 2,60 × 1,55 m!)
    pb.rect(256, 30, 208, 226, fill="#f8fafc", opacity=0.94)       # Hall (4,5 m² — lukket 2-mannsbolig-entré!)
    pb.rect(290, 256, 174, 159, fill="#f8fafc", opacity=0.72)      # Bred 1,74 m mellomgang forbi Bod/Vask!

    # East side (Alt 1: Sov 2 is alternative kitchen, Sov 3 is pure bedroom!)
    pb.rect(464, 30, 372, 360, fill="#f0fdf4", opacity=0.78)       # Hovedsoverom (13,3 m²)
    pb.rect(464, 390, 372, 200, fill="#eff6ff", opacity=0.88)      # Bad 2.etg (7,0 m²)
    pb.rect(464, 590, 372, 240, fill="#fef3c7", opacity=0.65)      # Soverom 2 / Kjøkken-opsjon (9,2 m² — vegg-i-vegg m/ Bad!)
    pb.rect(464, 830, 372, 306, fill="#f0fdf4", opacity=0.74)      # Soverom 3 (9,5 m² — rent hjørnesoverom!)

    # TV-stue (north of room-divider wall Y=748) & Spisestue (south of Y=748)
    pb.rect(30, 415, 434, 333, fill="#fffbeb", opacity=0.90)       # TV-stue (~14,5 m²)
    pb.rect(30, 748, 434, 388, fill="#fefce8", opacity=0.85)       # Spisestue (~16,5 m²)
    pb.rect(338, 415, 120, 435, fill="#f1f5f9", opacity=0.82)
    pb.line(338, 415, 338, 850, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(398, 632, "Gangpassasje 120 cm", size=12.5, weight="700", fill="#64748b", rotate=-90)

    # --- INTERIOR WALLS ---
    pb.wall_v(256, 30, 256, 12)      # Stair east wall
    pb.wall_h(30, 290, 256, 12)      # Stair / Bod-Vask north wall
    pb.wall_v(290, 256, 415, 12)     # Elongated Bod/Vask east wall (X=290 -> 2,60 m wide!)
    pb.wall_h(30, 290, 415, 14)      # Bod/Vask south wall / 2,60 m wide TV-vegg!
    pb.wall_h(256, 464, 256, 12)     # Closed 2-mannsbolig Hall divider
    pb.wall_v(464, 30, tl - 30, 14)  # Main N-S load-bearing wall
    pb.wall_h(464, 836, 390, 12)     # Hovedsoverom / Bad 2.etg
    pb.wall_h(464, 836, 590, 12)     # Bad 2.etg / Soverom 2 (Kjøkken-opsjon)
    pb.wall_h(464, 836, 830, 12)     # Soverom 2 / Soverom 3

    # NEW: Room-divider wall from original chimney (X=135) straight to west exterior wall (X=30) at Y=748!
    pb.wall_h(30, 135, 748, 14, fill="#334155")
    pb.text(82, 770, "Romdeler", size=10, weight="800", fill="#334155")

    # --- DOORS ---
    pb.door(256, 158, 82, "v_down_right", wall_t=12)      # EI60 stair arrival door into closed Hall
    pb.door(310, 256, 90, "h_right_down", wall_t=12)      # Inner Hall door into apartment
    pb.door(290, 295, 82, "v_down_left", wall_t=12)       # Elongated Bod / Vask door
    pb.door(464, 272, 82, "v_down_right", wall_t=12)      # Hovedsoverom
    pb.door(464, 445, 80, "v_down_right", wall_t=12)      # Bad 2.etg
    pb.door(464, 645, 82, "v_down_right", wall_t=12)      # Soverom 2 / Kjøkken-opsjon
    pb.door(464, 882, 82, "v_down_right", wall_t=12)      # Soverom 3

    # Veranda doors:
    # 1. WEST double veranda door (centered in TV-stue Y=515..647, opening straight out onto centered 5,30 m west veranda!)
    pb.rect(0, 515, 30, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(15, 515, 15, 647, stroke="#0284c7", sw=3)
    pb.line(0, 515, -62, 515, stroke="#334155", sw=2.4)
    pb.line(0, 647, -62, 647, stroke="#334155", sw=2.4)
    px_w, py_w1 = pb.p(0, 515)
    _, py_w2 = pb.p(0, 647)
    pb.path(f"M {px_w - 62:.1f} {py_w1:.1f} A 62 62 0 0 0 {px_w:.1f} {py_w1 + 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w - 62:.1f} {py_w2:.1f} A 62 62 0 0 1 {px_w:.1f} {py_w2 - 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    # 2. SOUTH double veranda door (150 cm wide at X=290..440 -> 100 % inside Spisestue, 24 cm CLEAR west of Soverom 3 wall X=464!)
    pb.double_terrace_door_h(365, tl - 15, 150, wall_t=30, swing_down=False)

    # --- WINDOWS ---
    pb.window_h(128, 252, 15, 30)           # Trapp nord 2.etg
    pb.window_v(15, 105, 225, 30)           # Trapp vest
    pb.window_v(15, 295, 385, 30)           # Avlang Bod / Vask vest
    pb.window_v(15, 435, 495, 30)           # TV-stue sidelys nord (ev. fastfelt)
    pb.window_v(15, 790, 910, 30)           # Spisestue vest nord (ut mot sørdelen av vest-veranda!)
    pb.window_v(15, 975, 1095, 30)          # Spisestue vest sør
    pb.window_h(85, 205, tl - 15, 30)       # Sørgavl vest (33 cm klar av 3,90 m syd-veranda!)
    pb.window_h(660, 780, tl - 15, 30)      # Sørgavl øst — Soverom 3 (32 cm klar av 3,90 m syd-veranda!)
    # East 4 axes (Alt 1 exact: narrow 62 cm Bad window aligned south!)
    pb.window_v(851, 220 - 62, 220 + 62, 30)
    pb.window_v(851, 495, 495 + 62, 30)
    pb.window_v(851, 710 - 62, 710 + 62, 30)
    pb.window_v(851, 990 - 62, 990 + 62, 30)

    # --- FIXTURES & FURNITURE ---
    pb.stairs_u(36, 36, 212, 212, floor=2)

    # Avlang Bod / Vask (4,0 m² — 2,60 × 1,55 m: V + T + lang benk + høyskap!)
    pb.washer_dryer(40, 266, count=2, vertical=False)
    pb.wardrobe(40, 360, 175, 46, "Benk / Skap 1,75 m")
    pb.wardrobe(170, 266, 110, 44, "Skap")

    # East side
    pb.double_bed(618, 42, w=180, h=200, head="top")
    pb.wardrobe(474, 40, 58, 210, "Skap")

    # Bad 2.etg (7,0 m²)
    pb.rect(734, 398, 94, 94, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(734, 398, 828, 492, stroke="#60a5fa", sw=1.2)
    pb.line(828, 398, 734, 492, stroke="#60a5fa", sw=1.2)
    pb.rect(558, 400, 148, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(580, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(646, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(476, 400, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.wardrobe(555, 534, 155, 44, "Skap")

    # Soverom 2 / Alternativt Kjøkken (9,2 m² — rett vegg-i-vegg med Bad 2.etg rør & nær Spisestue!)
    pb.single_bed(620, 610, w=200, h=108, head="right")
    pb.wardrobe(474, 755, 130, 50, "Skap")
    pb.rect(612, 742, 212, 74, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(718, 774, "Alternativt kjøkken", size=10.5, weight="800", fill="#c2410c")
    pb.text(718, 790, "(rør vegg-i-vegg m/ Bad!)", size=9.5, weight="600", fill="#c2410c")

    # Soverom 3 (9,5 m² — rent, rolig sørøst-soverom, NULL konflikt med verandadør!)
    pb.single_bed(620, 852, w=200, h=108, head="right")
    pb.rect(655, 1055, 165, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(738, 1086, "Skrivepult", size=11.5, weight="600", fill="#475569")
    pb.wardrobe(474, 990, 58, 135, "Skap")

    # --- CLEAN ORIGINAL 1946 CHIMNEY CORE INTEGRATED WITH ROOM-DIVIDER WALL (NO FIREPLACE!) ---
    cx, cy, cw, ch = 135, 720, 95, 55
    pb.rect(cx, cy, cw, ch, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw / 2, cy + ch + 18, "Orig. pipe 95×55 (ingen peis)", size=10.5, weight="700", fill="#9a3412")

    # --- TV-STUE (NORTH OF ROOM-DIVIDER Y=415..748) ---
    pb.tv_bench(65, 426, 200, 38)
    # Spacious 3-seater sofa backed against room-divider wall & chimney (Y=630..712) facing TV!
    pb.rect(80, 628, 225, 82, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(80, 688, 225, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(130, 552, 125, 54)

    # --- SPISESTUE (SOUTH OF ROOM-DIVIDER Y=748..1136 — PROPERLY SIZED & CENTERED 8-PERS DINING TABLE!) ---
    # dining_table takes CENTER (cx, cy)! Center at (245, 955) -> X=145..345, Y=907..1003 (115+ cm clear on ALL 4 sides!)
    pb.dining_table(245, 955, 200, 95, seats=8)

    # --- LABELS ---
    pb.room_label(103, 142, "Trapp", "4,8 m²")
    pb.room_label(222, 340, "Bod / Vask", "4,0 m²")
    pb.room_label(360, 114, "Hall", "4,5 m²", "(lukket 2-mannsbolig)")
    pb.room_label(685, 304, "Hovedsoverom", "13,3 m²")
    pb.room_label(640, 502, "Bad 2.etg", "7,0 m²")
    pb.room_label(572, 672, "Sov 2 / Kjøkken", "9,2 m²")
    pb.room_label(665, 995, "Soverom 3", "9,5 m²")
    pb.text(185, 515, "TV-STUE ~14,5 m²", size=16, weight="800", fill="#059669")
    pb.text(245, 832, "SPISESTUE ~16,5 m²", size=16.5, weight="800", fill="#854d0e")
    pb.text(245, 851, "(2,00 × 0,95 m bord • 8 pers)", size=10.5, weight="600", fill="#a16207")

    # --- DIMENSIONS ---
    pb.dim_h(0, 866, -120, "8,66 m (100 % rett hovedkropp i 2. etg!)", bold=True)
    pb.dim_h(-wd, 0, -120, "2,80 m vest-veranda", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 55, "3,90 m (9,0 m² syd-veranda)", color="#059669", bold=True)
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
    W, H = 1920, 2120
    pb2 = PlanBuilder(ox=530, oy=360)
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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 2): 2. ETASJE")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#cbd5e1">{esc("100 % sentrert vest-veranda (14,8 m²) • 9,0 m² syd-veranda • Romdeler pipe→vest • Sov 2 = alt. kjøkken • Avlang 4,0 m² Bod/Vask • Ingen peis")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — 11,66 × 8,66 m (100 % rett saltak • TV-stue + Spisestue delt ved pipe • 2 verandaer)</text>',
    ]
    svg.extend(pb2.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 84}" font-size="17" font-weight="800" fill="#047857">{esc("Konsolidering 2. etg (Rev 2):")}</text>')
    svg.append(f'<text x="360" y="{H - 84}" font-size="15" font-weight="600" fill="#1e293b">{esc("• 100 % sentrert vest-veranda (3,18 | 5,30 | 3,18 m)  • 9,0 m² syd-veranda (klar av Sov 3!)  • Sov 2 = alternativt kjøkken (rør v/ Bad)")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Avlang 4,0 m² Bod/Vask (2,60×1,55 m)  • Romdeler pipe→vest skaper lun TV-stue (14,5 m²) + sentrert Spisestue (16,5 m², 8 pers) • Ingen peis i 2. etg")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
