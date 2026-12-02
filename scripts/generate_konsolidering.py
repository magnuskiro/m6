#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plan for Myrteveien 6 —
UTKAST «KONSOLIDERING» — 2. ETASJE:
  - Main house 2. etg: 100 % pure straight 11,66 × 8,66 m rectangle -> 100 % straight 32,7° gable roof
    (0 cross-wing roof, 0 valleys, 0 chimney conflict!)
  - East side (from Alt 1):
      * Hovedsoverom (13,3 m², 3,60 m)
      * Bad 2.etg (7,0 m², 2,00 m — narrow 62 cm window aligned south, 90x90 shower, WC, vanity)
      * Soverom 2 (9,2 m², 2,40 m)
      * Soverom 3 / Kjøkken-opsjon for 2-mannsbolig (9,5 m², 3,06 m)
  - West/North core (from Alt 1):
      * Trapp (4,8 m², enclosed 2-mannsbolig stairwell)
      * Hall (4,5 m², closed 2-mannsbolig entry)
      * Bod / Vask (~3,9 m², 2,20 × 1,77 m directly south of stair down to Y=4,33 m!)
  - Living / Dining (2. etg — NO fireplace/stove, only clean original 95 × 55 cm brick chimney passing through!):
      * Open ~29,5 m² Loftstue + Spisedel (4,28 × 7,03 m) w/ TV wall on Bod/Vask south wall (Y=4,33 m)
  - Two generous verandas:
      * WEST VERANDA (from KB-Hybrid): 14,8 m² (5,30 × 2,80 m, Y=4,33..9,63 m, on top of 1F west wing!)
      * SOUTH VERANDA (from Alt 1, ~10 m²): 10,1 m² (4,20 × 2,40 m on 2 slender columns!)

Output: assets/images/drawings/plan_konsolidering_2etg.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166          # 100 % original main house length in 2. etg!
WEST_VER_Y1 = 433       # Starts flush with Bod/Vask south wall (4,33 m)
WEST_VER_Y2 = 963       # 5,30 m wide west veranda (from KB-Hybrid)
WEST_VER_D = 280        # 2,80 m deep west veranda


def draw_konsolidering_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    wy1, wy2, wd = WEST_VER_Y1, WEST_VER_Y2, WEST_VER_D

    # --- OUTER SHELL (100 % STRAIGHT 11,66 × 8,66 m RECTANGLE — ZERO 2. ETG WEST/SOUTH EXTENSIONS!) ---
    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(30, 30), (836, 30), (836, tl - 30), (30, tl - 30)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # Pure straight 32,7° main ridge overlay (ZERO valleys, ZERO chimney conflict!)
    pb.line(433, -45, 433, tl + 45, stroke="#059669", sw=2.2, dash="10,6", opacity=0.72)
    pb.text(433, -60, "100 % rett hovedmøne 32,7° (0 tverrfløy-tak • 0 kilrenner • 0 pipekollisjon!)", size=13.5, weight="800", fill="#047857")

    # --- WEST VERANDA (FROM KB-HYBRID: 5,30 × 2,80 m = 14,8 m² over 1F west wing!) ---
    pb.rect(-wd, wy1, wd, wy2 - wy1, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.76)
    for by in range(wy1 + 22, wy2, 22):
        pb.line(-wd + 2, by, -2, by, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(-wd + 6, wy1 + 6, wd - 12, wy2 - wy1 - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    # Outdoor lounge furniture on sunny 14,8 m² west veranda
    pb.rect(-wd + 42, wy1 + 52, 165, 62, fill="#ffffff", stroke="#64748b", sw=1.4, rx=5, opacity=0.88)
    pb.rect(-wd + 76, wy1 + 132, 95, 44, fill="#ffffff", stroke="#64748b", sw=1.3, rx=4, opacity=0.88)
    pb.rect(-wd + 50, wy2 - 120, 62, 62, fill="#ffffff", stroke="#64748b", sw=1.3, rx=6, opacity=0.88)
    pb.rect(-wd + 145, wy2 - 120, 62, 62, fill="#ffffff", stroke="#64748b", sw=1.3, rx=6, opacity=0.88)
    pb.text(-wd / 2, (wy1 + wy2) / 2 - 10, "VEST-VERANDA", size=15.5, weight="800", fill="#047857")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 12, "14,8 m² (5,30 × 2,80 m)", size=12, weight="700", fill="#334155")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 30, "(fra KB-Hybrid • kveldssol)", size=10.5, weight="600", fill="#475569")

    # --- SOUTH VERANDA (FROM ALT 1, ~10 m²: 4,20 × 2,40 m = 10,1 m² on 2 slender columns!) ---
    sv_w, sv_d = 420, 240
    sv_x = int(433 - sv_w / 2)   # 223..643 (centered on south gable, clears flanking windows!)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.76)
    for bx in range(sv_x + 20, sv_x + sv_w, 20):
        pb.line(bx, tl + 2, bx, tl + sv_d - 2, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(sv_x + 6, tl + 6, sv_w - 12, sv_d - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    # 2 slender support columns
    pb.rect(sv_x + 8, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 22, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    # Outdoor dining table + chairs on 10,1 m² south veranda
    pb.rect(353, tl + 86, 160, 84, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
    for cx_c in [378, 448]:
        pb.rect(cx_c, tl + 54, 44, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
        pb.rect(cx_c, tl + 176, 44, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(433, tl + 32, "SYD-VERANDA — 10,1 m² (4,20 × 2,40 m • 2 søyler)", size=13, weight="800", fill="#047857")

    # --- ZONE TINTS (ALT 1 EAST + ALT 1 NW TRAPP/HALL/BOD-VASK + OPEN LOFTSTUE WITHOUT FIREPLACE!) ---
    pb.rect(30, 256, 226, 177, fill="#ecfdf5", opacity=0.92)       # Bod / Vask (3,9 m² — 2,20 × 1,77 m syd for trapp!)
    pb.rect(256, 30, 208, 226, fill="#f8fafc", opacity=0.94)       # Hall (4,5 m² — lukket 2-mannsbolig-entré!)
    pb.rect(256, 256, 208, 177, fill="#f8fafc", opacity=0.72)      # Mellomgang ved Bod/Vask & Hovedsoverom

    # East side (EXACT ALT 1: 3,60 m Hovedsov | 2,00 m Bad | 2,40 m Sov 2 | 3,06 m Sov 3/Kjøkken!)
    pb.rect(464, 30, 372, 360, fill="#f0fdf4", opacity=0.78)       # Hovedsoverom (13,3 m²)
    pb.rect(464, 390, 372, 200, fill="#eff6ff", opacity=0.88)      # Bad 2.etg (7,0 m²)
    pb.rect(464, 590, 372, 240, fill="#f0fdf4", opacity=0.74)      # Soverom 2 (9,2 m²)
    pb.rect(464, 830, 372, 306, fill="#fef3c7", opacity=0.62)      # Soverom 3 / Kjøkken-opsjon (9,5 m²)

    # Open Loftstue + Spisedel (X=30..464, Y=433..1136 -> ~29,5 m² — NO FIREPLACE!)
    pb.rect(30, 433, 434, 703, fill="#fffbeb", opacity=0.88)
    pb.rect(338, 433, 120, 430, fill="#f1f5f9", opacity=0.88)
    pb.line(338, 433, 338, 863, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(398, 648, "Gangpassasje 120 cm", size=12.5, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 830, 428, 306, fill="#fefce8", opacity=0.80)

    # --- INTERIOR WALLS ---
    pb.wall_v(256, 30, 433, 12)     # Stair + Bod/Vask east wall
    pb.wall_h(30, 256, 256, 12)     # Stair south wall
    pb.wall_h(30, 256, 433, 14)     # Bod/Vask south wall / TV-vegg (aligned flush w/ west veranda start Y=4,33 m!)
    pb.wall_h(256, 464, 256, 12)    # Closed 2-mannsbolig entry Hall partition
    pb.wall_v(464, 30, tl - 30, 14) # Main N-S load-bearing wall
    pb.wall_h(464, 836, 390, 12)    # Hovedsoverom / Bad 2.etg
    pb.wall_h(464, 836, 590, 12)    # Bad 2.etg / Soverom 2
    pb.wall_h(464, 836, 830, 12)    # Soverom 2 / Soverom 3

    # --- DOORS ---
    pb.door(256, 158, 82, "v_down_right", wall_t=12)      # EI60 stair arrival door into closed Hall
    pb.door(310, 256, 90, "h_right_down", wall_t=12)      # Inner Hall door into apartment
    pb.door(256, 305, 82, "v_down_left", wall_t=12)       # Bod / Vask door
    pb.door(464, 272, 82, "v_down_right", wall_t=12)      # Hovedsoverom
    pb.door(464, 445, 80, "v_down_right", wall_t=12)      # Bad 2.etg
    pb.door(464, 645, 82, "v_down_right", wall_t=12)      # Soverom 2
    pb.door(464, 882, 82, "v_down_right", wall_t=12)      # Soverom 3 / Kjøkken-opsjon

    # Veranda doors: WEST to 14,8 m² west veranda + SOUTH centered to 10,1 m² south veranda!
    pb.rect(0, 625, 30, 136, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(15, 625, 15, 761, stroke="#0284c7", sw=3)
    pb.line(0, 625, -62, 625, stroke="#334155", sw=2.4)
    pb.line(0, 761, -62, 761, stroke="#334155", sw=2.4)
    px_w, py_w1 = pb.p(0, 625)
    _, py_w2 = pb.p(0, 761)
    pb.path(f"M {px_w - 62:.1f} {py_w1:.1f} A 62 62 0 0 0 {px_w:.1f} {py_w1 + 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w - 62:.1f} {py_w2:.1f} A 62 62 0 0 1 {px_w:.1f} {py_w2 - 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=False)

    # --- WINDOWS ---
    pb.window_h(128, 252, 15, 30)           # Trapp nord 2.etg
    pb.window_v(15, 105, 225, 30)           # Trapp vest
    pb.window_v(15, 300, 395, 30)           # Bod / Vask vest
    pb.window_v(15, 480, 585, 30)           # Loftstue vest nord (ut mot vest-veranda)
    pb.window_v(15, 800, 905, 30)           # Loftstue vest sør (ut mot vest-veranda)
    pb.window_v(15, 985, 1095, 30)          # Spisedel vest
    pb.window_h(90, 200, tl - 15, 30)       # Sørgavl vest (klar av 4,20 m syd-veranda!)
    pb.window_h(666, 776, tl - 15, 30)      # Sørgavl øst (klar av 4,20 m syd-veranda!)
    # East 4 axes (Alt 1 exact: narrow 62 cm Bad window aligned south!)
    pb.window_v(851, 220 - 62, 220 + 62, 30)
    pb.window_v(851, 495, 495 + 62, 30)
    pb.window_v(851, 710 - 62, 710 + 62, 30)
    pb.window_v(851, 990 - 62, 990 + 62, 30)

    # --- FIXTURES & FURNITURE ---
    pb.stairs_u(36, 36, 212, 212, floor=2)

    # Bod / Vask (3,9 m² — 2,20 × 1,77 m syd for trappa, fra Alt 1!)
    pb.washer_dryer(42, 268, count=2, vertical=False)
    pb.wardrobe(42, 376, 152, 46, "Skap / Benk")

    # East side (EXACT ALT 1!)
    pb.double_bed(618, 42, w=180, h=200, head="top")
    pb.wardrobe(474, 40, 58, 210, "Skap")

    # Bad 2.etg (7,0 m² — 90x90 dusj NØ, dobbel servant nord, WC NV, skap/vask sør!)
    pb.rect(734, 398, 94, 94, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(734, 398, 828, 492, stroke="#60a5fa", sw=1.2)
    pb.line(828, 398, 734, 492, stroke="#60a5fa", sw=1.2)
    pb.rect(558, 400, 148, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(580, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(646, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(476, 400, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.wardrobe(555, 534, 155, 44, "Skap")

    # Soverom 2 (9,2 m²) & Soverom 3 / Kjøkken-opsjon (9,5 m²)
    pb.single_bed(620, 610, w=200, h=108, head="right")
    pb.rect(665, 766, 145, 50, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(738, 795, "Pult", size=11, weight="600", fill="#475569")
    pb.wardrobe(474, 755, 130, 50, "Skap")

    pb.single_bed(620, 852, w=200, h=108, head="right")
    pb.rect(520, 1045, 290, 74, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(665, 1086, "Klargjort kjøkken (utleie 2.etg)", size=11, weight="700", fill="#c2410c")

    # --- CLEAN ORIGINAL 1946 CHIMNEY CORE ONLY (NO FIREPLACE / NO STOVE IN 2. ETG!) ---
    cx, cy, cw, ch = 135, 720, 95, 55
    pb.rect(cx, cy, cw, ch, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw / 2, cy + ch + 18, "Orig. pipe 95×55 (ingen peis i 2.etg)", size=11, weight="700", fill="#9a3412")

    # --- LOFTSTUE & SPISEDEL (~29,5 m² — EXTRA AIRY WITHOUT FIREPLACE!) ---
    pb.tv_bench(46, 444, 190, 38)
    # Generous 3-seater sofa facing north TV & west veranda view (plenty of clearance around chimney & veranda door!)
    pb.rect(105, 598, 205, 80, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(105, 656, 205, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(145, 526, 120, 52)
    pb.armchair(44, 515, 72, 72)
    # 6-8 person dining table south of chimney leading out to 10,1 m² south veranda!
    pb.dining_table(115, 965, 215, 92, seats=6)

    # --- LABELS ---
    pb.room_label(103, 142, "Trapp", "4,8 m²")
    pb.room_label(192, 344, "Bod / Vask", "3,9 m²")
    pb.room_label(360, 114, "Hall", "4,5 m²", "(lukket 2-mannsbolig)")
    pb.room_label(685, 304, "Hovedsoverom", "13,3 m²")
    pb.room_label(640, 502, "Bad 2.etg", "7,0 m²")
    pb.room_label(560, 682, "Soverom 2", "9,2 m²")
    pb.room_label(612, 995, "Soverom 3 / Kjøkken", "9,5 m²")
    pb.text(185, 838, "LOFTSTUE + SPISEDEL ~29,5 m²", size=16.5, weight="800", fill="#059669")
    pb.text(185, 858, "(helt åpen uten peis • 2 store verandaer!)", size=11, weight="700", fill="#047857")

    # --- DIMENSIONS ---
    pb.dim_h(0, 866, -120, "8,66 m (100 % rett hovedkropp i 2. etg!)", bold=True)
    pb.dim_h(-wd, 0, -120, "2,80 m vest-veranda", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 55, "4,20 m (10,1 m² syd-veranda)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "4,33 m", color="#475569", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "5,30 m (vest-veranda)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "2,03 m", color="#475569", bold=True)
    pb.dim_v(925, 30, 390, "3,60 m", text_offset=24)
    pb.dim_v(925, 390, 590, "2,00 m", text_offset=24)
    pb.dim_v(925, 590, 830, "2,40 m", text_offset=24)
    pb.dim_v(925, 830, 1136, "3,06 m", text_offset=24)
    pb.dim_v(1015, 0, tl, "11,66 m (0 m syd-tilbygg i 2. etg!)", bold=True, text_offset=24)
    pb.dim_v(sv_x + sv_w + 45, tl, tl + sv_d, "2,40 m", color="#059669", text_offset=22)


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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 1): 2. ETASJE")}</text>',
        f'<text x="58" y="99" font-size="19.5" font-weight="500" fill="#cbd5e1">{esc("Alt 1 øst (3 sov + 7,0 m² Bad) & NV (Trapp, Hall, 3,9 m² Bod/Vask) • KB-Hybrid vest-veranda (14,8 m²) • 10,1 m² syd-veranda • Ingen peis i 2. etg")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — 11,66 × 8,66 m (100 % rett saltak • 3 soverom + Bad + Bod/Vask + 2 verandaer)</text>',
    ]
    svg.extend(pb2.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 84}" font-size="17" font-weight="800" fill="#047857">{esc("Konsolidering 2. etg:")}</text>')
    svg.append(f'<text x="310" y="{H - 84}" font-size="15" font-weight="600" fill="#1e293b">{esc("• 100 % rett 32,7° hovedtak (0 kilrenner / 0 pipekollisjon)  • Alt 1 øst (Hovedsov 13,3 + Bad 7,0 + Sov 2 9,2 + Sov 3/Kjøkken 9,5 m²)")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Alt 1 NV (Trapp 4,8 + lukket 2-mannsbolig Hall 4,5 + Bod/Vask 3,9 m²)  • 14,8 m² vest-veranda + 10,1 m² syd-veranda  • Ingen peis i 2. etg -> ~29,5 m² åpen stue!")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
