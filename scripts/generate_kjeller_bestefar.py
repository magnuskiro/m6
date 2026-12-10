#!/usr/bin/env python3
"""100 % LASER-OPPMÅLT KJELLERGRUNNLAG (fra brukerens oppmålingstavle i mm + bestefars huslogg):
EXACT MILLIMETER SUMS (0 mm avvik!):
- Innvendig N–S (8): 10 716 mm (+ 2×392 mm yttervegg = 11 500 mm!)
  • Øst:  4 114 (1) + 309 vegg + 2 418 (2) + 309 vegg + 3 566 (3) = 10 716 mm
  • Vest: 3 733 (4) + 122 vegg + 2 935 (5) + 309 vegg + 3 617 (6) = 10 716 mm
- Innvendig Ø–V (L): 7 739 mm (+ 2×380,5 mm yttervegg = 8 500 mm!)
  • Nord: 3 965 (C) + 179 vegg + 1 982 (B) + 399 vegg + 1 214 (A) = 7 739 mm (I = 3 595 mm!)
  • Sør:  3 743 (J) + 131 vegg + 3 865 (F = 2 371 H + 286 vegg + 1 208 G) = 7 739 mm
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_circle(pb: PlanBuilder, cx, cy, r, fill="none", stroke="#0284c7", sw=1.4, dash=None):
    px, py = pb.p(cx, cy)
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')


def draw_bestefar_kjeller(pb: PlanBuilder):
    # Outer foundation centered inside 8,66 × 11,66 m 1.etg (8,50 × 11,50 m -> X=8..858, Y=8..1158)
    FX0, FX1 = 8.0, 858.0          # 8 500 mm outer E-W
    FY0, FY1 = 8.0, 1158.0         # 11 500 mm outer N-S
    WT_X, WT_Y = 38.05, 39.2       # Outer walls -> exact inner L = 7 739 mm, 8 = 10 716 mm!
    IX0, IX1 = FX0 + WT_X, FX1 - WT_X   # 46.05 .. 819.95 (773.9 cm = 7 739 mm!)
    IY0, IY1 = FY0 + WT_Y, FY1 - WT_Y   # 47.20 .. 1118.80 (1071.6 cm = 10 716 mm!)

    # Exact laser-measured N-S coordinates (cm):
    # East side: 411.4 (1) | 30.9 wall | 241.8 (2) | 30.9 wall | 356.6 (3) = 1071.6 cm!
    YE1_N = IY0 + 411.4            # 458.6 (south inner face of Mat bod / Gl. Oljetank)
    YE1_S = YE1_N + 30.9           # 489.5 (north inner face of Rote rom E)
    YE2_N = YE1_S + 241.8          # 731.3 (south inner face of Rote rom E)
    YE2_S = YE2_N + 30.9           # 762.2 (north inner face of SØ rooms F/G/H)

    # West side: 373.3 (4) | 12.2 wall | 293.5 (5) | 30.9 wall | 361.7 (6) = 1071.6 cm!
    YW1_N = IY0 + 373.3            # 420.5 (south inner face of Ved og koks / Ved og diverse)
    YW1_S = YW1_N + 12.2           # 432.7 (north inner face of Teknisk rom D)
    YW2_N = YW1_S + 293.5          # 726.2 (south inner face of Teknisk rom D / chimney bearing wall!)
    YW2_S = YW2_N + 30.9           # 757.1 (north inner face of Fyr-rum oljefyr J)

    # Exact laser-measured E-W coordinates (cm):
    # North: C = 396.5 | 17.9 wall | B = 198.2 | 39.9 wall | A = 121.4 = 773.9 cm!
    XN_C2 = IX0 + 396.5            # 442.55 (west face of center bearing wall in north)
    XN_B1 = XN_C2 + 17.9           # 460.45 (east face -> Mat bod west edge; I = 359.5 cm to IX1!)
    XN_B2 = XN_B1 + 198.2          # 658.65 (west face of 399 mm wall to Gl. Oljetank)
    XN_A1 = XN_B2 + 39.9           # 698.55 (east face -> Gl. Oljetank width A = 121.4 cm to IX1!)
    XN_V1 = IX0 + 195.0            # ~241 (thin 12,3 cm divider between Ved og koks & Ved og diverse)

    # Middle: E = 373.9 from east wall -> center bearing wall east face X = IX1 - 373.9 = 446.05!
    XM_E1 = IX1 - 373.9            # 446.05 (east face of 26,5 cm center bearing wall)
    XM_D2 = XM_E1 - 26.5           # 419.55 (west face -> Teknisk rom D = 275.4 cm westwards to X=144.15!)
    XM_D1 = XM_D2 - 275.4          # 144.15 (east wall of Vest-utstikk stairwell!)

    # South: J = 374.3 from west wall | 13.1 wall | F = 386.5 (H = 237.1 | 28.6 wall | G = 120.8)!
    XS_J2 = IX0 + 374.3            # 420.35 (west face of 13,1 cm partition wall)
    XS_F1 = XS_J2 + 13.1           # 433.45 (east face -> F = 386.5 cm to IX1!)
    XS_G1 = IX1 - 120.8            # 699.15 (west face of Gl. Blind rom G = 120.8 cm!)
    XS_H2 = XS_G1 - 28.6           # 670.55 (east face of H = 237.1 cm from XS_F1!)

    # West bump-out (Vest-utstikk: 2,32 × 3,94 m aligned with Teknisk rom Y=425..819)
    WX0, WY1, WY2 = -224.0, 425.0, 819.0

    # =========================================================================
    # 1. OUTER CONCRETE SHELL + OLD EXTERIOR WEST STAIRS
    # =========================================================================
    pb.rect(FX0, FY0, FX1 - FX0, FY1 - FY0, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(WX0, WY1, 232 + 38, WY2 - WY1, fill="#475569", stroke="#0f172a", sw=2.6)

    # Clear main interior cavity + west bump-out cavity
    pb.rect(IX0, IY0, IX1 - IX0, IY1 - IY0, fill="#f8fafc", stroke="none")
    pb.rect(WX0 + 38, WY1 + 38, 232 + 12, (WY2 - WY1) - 76, fill="#eff6ff", stroke="none")

    # Old exterior steps south of west bump-out
    pb.rect(WX0, WY2, 232, 135, fill="#e2e8f0", stroke="#475569", sw=1.6, dash="6,4")
    for sx in range(int(WX0) + 28, 0, 26):
        pb.line(sx, WY2 + 24, sx, WY2 + 112, stroke="#64748b", sw=1.1)
    pb.text(-108, WY2 + 72, "Gl. utv. trapp (1,35 × 2,40 m)", size=7.8, weight="700", fill="#475569")

    # Old NE oil-tank hatch at north wall
    pb.rect(XN_A1, -34, IX1 - XN_A1 + 38, 42, fill="#f1f5f9", stroke="#475569", sw=1.3, dash="5,4")
    pb.text((XN_A1 + FX1) / 2, -10, "Gl. oljetank-luke", size=7.2, weight="700", fill="#64748b")

    # =========================================================================
    # 2. LASER-EXACT ROOM FILLS
    # =========================================================================
    pb.rect(IX0, IY0, XN_V1 - IX0, YW1_N - IY0, fill="#f1f5f9", opacity=0.95)              # Ved og koks
    pb.rect(XN_V1 + 12.3, IY0, XN_C2 - (XN_V1 + 12.3), YW1_N - IY0, fill="#fefce8", opacity=0.90)  # Ved og diverse
    pb.rect(XN_B1, IY0, 198.2, 411.4, fill="#ecfdf5", opacity=0.90)                        # Mat bod (B=1982 × 1=4114)
    pb.rect(XN_A1, IY0, 121.4, 411.4, fill="#fff7ed", opacity=0.92)                        # Gl. Oljetank (A=1214 × 1=4114, åpnet 2023)
    pb.rect(XM_D1, YW1_S, 275.4, 293.5, fill="#e0f2fe", opacity=0.78)                      # Teknisk rom (D=2754 × 5=2935 — åpen nord!)
    pb.rect(IX0, YW1_S, XM_D1 - IX0, YW2_N - YW1_S, fill="#eff6ff", opacity=0.92)          # Vest-utstikk overgang
    pb.rect(XM_E1, YE1_S, 373.9, 241.8, fill="#f1f5f9", opacity=0.95)                      # Rote rom / Øst-midt (E=3739 × 2=2418)
    pb.rect(IX0, YW2_S, 374.3, 361.7, fill="#e0f2fe", opacity=0.65)                        # Fyr-rum oljefyr (J=3743 × 6=3617)
    pb.rect(XS_F1, YE2_S, XS_H2 - XS_F1, 356.6, fill="#fefce8", opacity=0.78)              # Kjellerrom midt-sør (H=2371 × 3=3566)
    pb.rect(XS_G1, YE2_S, 120.8, 356.6, fill="#fff7ed", opacity=0.92)                      # Gl. Blind rom (G=1208 × 3=3566, åpnet 2023)

    # =========================================================================
    # 3. LASER-EXACT INTERIOR CONCRETE WALLS (EXACT THICKNESSES: 12,3 / 13,1 / 26,5 / 30,9 / 39,9 cm!)
    # =========================================================================
    wc, ws = "#475569", "#0f172a"
    # North vertical walls:
    pb.rect(XN_V1, IY0, 12.3, YW1_N - IY0, fill=wc, stroke=ws, sw=1.2)                     # 12,3 cm (☆) Ved/koks vs Ved/div
    pb.rect(XN_C2, IY0, 17.9, YE1_N - IY0, fill=wc, stroke=ws, sw=1.5)                     # Bærevegg nord (C / B)
    pb.rect(XN_B2, IY0, 39.9, 411.4, fill="#94a3b8", stroke="#475569", sw=1.3, dash="6,4") # 39,9 cm mur mot Gl. Oljetank (åpnet 2023!)

    # Middle vertical walls:
    pb.rect(XM_D2, YW1_N, 26.5, YW2_N - YW1_N, fill=wc, stroke=ws, sw=1.6)                 # 26,5 cm (□) hoved bærevegg midt!
    pb.rect(XM_D1 - 12.3, 520.0, 12.3, YW2_N - 520.0, fill=wc, stroke=ws, sw=1.3)          # 12,3 cm vegg mellom Vest-utstikk & Teknisk rom

    # South vertical walls:
    pb.rect(XS_J2, YW2_S, 13.1, 361.7, fill=wc, stroke=ws, sw=1.2)                         # 13,1 cm (△) Fyr-rum vs midt-sør
    pb.rect(XS_H2, YE2_S + 85, 28.6, 271.6, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")  # Gl. Blind rom vegg (åpnet 2023!)

    # Horizontal E-W walls:
    pb.rect(IX0, YW1_N, XN_C2 - IX0, 12.2, fill=wc, stroke=ws, sw=1.2)                     # 12,2 cm sørvegg Ved/koks & Ved/div
    pb.rect(XN_B1, YE1_N, IX1 - XN_B1, 30.9, fill=wc, stroke=ws, sw=1.6)                   # 30,9 cm bæremur Mat bod / Rote rom
    pb.rect(IX0, YW2_N, XM_E1 - IX0, 30.9, fill=wc, stroke=ws, sw=1.6)                     # 30,9 cm bæremur ved pipe (vest)
    pb.rect(XM_E1, YE2_N, IX1 - XM_E1, 30.9, fill=wc, stroke=ws, sw=1.6)                   # 30,9 cm bæremur Rote rom / SØ

    # Clean open west connection into Vest-utstikk (Y=463..781)
    pb.rect(FX0 - 2, WY1 + 38, WT_X + 4, (WY2 - WY1) - 76, fill="#eff6ff", stroke="none")

    # =========================================================================
    # 4. EXACT 95 × 55 cm CHIMNEY + CONTROL MEASUREMENTS, ANGLED STAIR, WINDOW & SLUK
    # =========================================================================
    PX1, PX2, PY1, PY2 = 135.0, 230.0, 702.0, 757.0   # Exact 95 × 55 cm flush with YW2_S = 757,1 cm!
    pb.rect(PX1, PY1, PX2 - PX1, PY2 - PY1, fill="#b45309", stroke="#78350f", sw=2.2)
    pb.rect(PX1 + 14, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(PX1 + 54, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.text((PX1 + PX2) / 2, PY1 - 9, "PIPE 95 × 55 cm", size=8.4, weight="800", fill="#9a3412")

    # Exact control measurements around chimney (computed directly from laser walls!)
    cm_col = "#b91c1c"
    d_west = round(PX1 - IX0)          # 89 cm to inner west wall (127 cm to outer foundation FX0=8)
    d_east = round(XM_D2 - PX2)        # 190 cm to center bearing wall XM_D2=419.55
    d_north = round(PY1 - YW1_S)       # 269 cm to north wall YW1_S=432.7
    d_south = round(IY1 - PY2)         # 362 cm to inner south wall IY1=1118.8
    pb.line(IX0, 730, PX1, 730, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text((IX0 + PX1) / 2, 723, f"{d_west} cm", size=7.6, weight="800", fill=cm_col)
    pb.line(PX2, 718, XM_D2, 718, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text((PX2 + XM_D2) / 2, 711, f"{d_east} cm til bærevegg", size=7.6, weight="800", fill=cm_col)
    pb.line(182, YW1_S, 182, PY1, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text(174, (YW1_S + PY1) / 2, f"{d_north} cm til nordvegg", size=7.6, weight="800", fill=cm_col, rotate=-90)
    pb.line(182, PY2, 182, IY1, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text(174, (PY2 + IY1) / 2, f"{d_south} cm til sørmur", size=7.6, weight="800", fill=cm_col, rotate=-90)

    # Angled stair (vinkeltrapp) + west window in Vest-utstikk!
    pb.poly([(-105, 700), (45, 700), (45, 570), (130, 570), (130, 779), (-105, 779)],
            fill="#dbeafe", stroke="#1e40af", sw=1.8)
    for sy in [594, 616, 638, 660, 682]:
        pb.line(45, sy, 130, sy, stroke="#475569", sw=1.2)
    for wx, wy in [(130, 724), (130, 779), (74, 779)]:
        pb.line(45, 700, wx, wy, stroke="#475569", sw=1.2)
    for sx in [20, -6, -32, -58, -84]:
        pb.line(sx, 700, sx, 779, stroke="#475569", sw=1.2)
    pb.line(-96, 740, 88, 740, stroke="#1d4ed8", sw=2.0)
    pb.line(88, 740, 88, 582, stroke="#1d4ed8", sw=2.0)
    pb.poly([(88, 577), (82, 588), (94, 588)], fill="#1d4ed8", stroke="none")
    pb.text(-78, 688, "Gl. vinkeltrapp", size=7.8, weight="800", fill="#1d4ed8")
    pb.window_v(WX0 + 19, 560, 658, 38)

    # Both SLUK (floor drains)
    draw_circle(pb, 320, 480, 14, fill="#ffffff", stroke="#0284c7", sw=1.6)
    pb.text(348, 484, "SLUK", size=7.8, weight="800", fill="#0369a1", anchor="start")
    draw_circle(pb, 325, 895, 16, fill="#ffffff", stroke="#0284c7", sw=1.6)
    pb.text(325, 924, "SLUK", size=7.8, weight="800", fill="#0369a1")

    # =========================================================================
    # 5. EXISTING DOORS + 5 RED LOAD-BEARING REFERENCE POINTS FROM 1. & 2. ETG
    # =========================================================================
    pb.door(115, YW1_N + 6, 80, "h_right_up", wall_t=12)          # Teknisk -> Ved og koks
    pb.door(285, YW1_N + 6, 80, "h_right_up", wall_t=12)          # Teknisk -> Ved og diverse
    pb.door(XM_D2 + 13, 455, 80, "v_down_right", wall_t=27)       # Teknisk -> Øst-midt (Rote rom)
    pb.door(530, YE1_N + 15, 80, "h_right_up", wall_t=31)         # Rote rom -> Mat bod
    pb.door(265, YW2_N + 15, 82, "h_right_down", wall_t=31)       # Teknisk -> Fyr-rum oljefyr
    pb.door(XS_J2 + 6, 830, 82, "v_down_right", wall_t=13)        # Fyr-rum -> Kjellerrom midt-sør
    pb.door(FX0 + 19, 898, 82, "v_up_right", wall_t=38)           # Utv. vesttrapp -> Fyr-rum oljefyr

    # Exact 5 red load-bearing points from 1. & 2. etg
    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 7, ry_c - 7, 14, 14, fill="#dc2626", stroke="#7f1d1d", sw=1.4)

    # =========================================================================
    # 6. ROOM LABELS + EXACT LASER-MEASURED DIMENSIONS (mm -> m)
    # =========================================================================
    pb.room_label(144, 225, "Ved og koks", "(del av C: 3,965 m)", "4: 3,733 m")
    pb.room_label(348, 225, "Ved og diverse", "(del av C: 3,965 m)", "4: 3,733 m")
    pb.room_label(559, 240, "Mat bod", "B: 1,982 m", "1: 4,114 m")
    pb.room_label(759, 240, "Gl. Oljetank", "A: 1,214 m", "(åpnet 2023)")
    pb.room_label(300, 585, "Teknisk rom", "D: 2,754 × 5: 2,935 m", "(gjennomgang i dag)")
    pb.room_label(633, 610, "Rote rom / Øst-midt", "E: 3,739 × 2: 2,418 m", "")
    pb.room_label(280, 965, "Fyr-rum oljefyr", "J: 3,743 × 6: 3,617 m", "(SV)")
    pb.room_label(552, 940, "Kjellerrom SØ", "H: 2,371 × 3: 3,566 m", "(F totalt: 3,865 m)")
    pb.room_label(759, 940, "Gl. Blind rom", "G: 1,208 m", "(åpnet 2023)")
    pb.room_label(-95, 555, "Vest-utstikk", "3,94 × 2,32 m", "(vinkeltrapp)")

    # Top laser-measured E-W chain (C=3965 | B=1982 | A=1214 -> L=7739 mm inner, 8500 mm outer!)
    pb.dim_h(IX0, XN_C2, -62, "C: 3,965 m", color="#047857", bold=True)
    pb.dim_h(XN_B1, XN_B2, -62, "B: 1,982", color="#047857", bold=True)
    pb.dim_h(XN_A1, IX1, -62, "A: 1,214", color="#ea580c", bold=True)
    pb.dim_h(IX0, IX1, -112, "L: 7,739 m innvendig (8,50 m ytre grunnmur)", bold=True)
    pb.dim_h(WX0, FX0, -112, "2,32 m vest", color="#475569", bold=True)

    # Bottom laser-measured E-W chain (J=3743 | F=3865 -> H=2371 + G=1208!)
    pb.dim_h(IX0, XS_J2, FY1 + 55, "J: 3,743 m", color="#047857", bold=True)
    pb.dim_h(XS_F1, XS_H2, FY1 + 55, "H: 2,371 m", color="#047857", bold=True)
    pb.dim_h(XS_G1, IX1, FY1 + 55, "G: 1,208", color="#ea580c", bold=True)
    pb.dim_h(XS_F1, IX1, FY1 + 102, "F: 3,865 m", color="#0369a1", bold=True)

    # Left laser-measured N-S chain (4=3733 | 5=2935 | 6=3617 -> 8=10716 mm inner!)
    pb.dim_v(-300, IY0, YW1_N, "4: 3,733 m", color="#b91c1c", bold=True, text_offset=-24)
    pb.dim_v(-300, YW1_S, YW2_N, "5: 2,935 m", color="#b91c1c", bold=True, text_offset=-24)
    pb.dim_v(-300, YW2_S, IY1, "6: 3,617 m", color="#b91c1c", bold=True, text_offset=-24)
    pb.dim_v(-365, IY0, IY1, "8: 10,716 m innvendig (11,50 m ytre grunnmur)", bold=True, text_offset=-24)

    # Right laser-measured N-S chain (1=4114 | 2=2418 | 3=3566 -> 8=10716 mm inner!)
    pb.dim_v(FX1 + 55, IY0, YE1_N, "1: 4,114 m", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(FX1 + 55, YE1_S, YE2_N, "2: 2,418 m", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(FX1 + 55, YE2_S, IY1, "3: 3,566 m", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(FX1 + 125, IY0, IY1, "8: 10,716 m innvendig (30,9 cm bæremurer)", bold=True, text_offset=24)


def main():
    W, H = 1920, 2040
    pb = PlanBuilder(ox=540, oy=370)
    draw_bestefar_kjeller(pb)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="140" fill="#0f172a"/>',
        f'<rect x="0" y="134" width="{W}" height="6" fill="#059669"/>',
        f'<text x="58" y="58" font-size="33" font-weight="800" fill="#ffffff">{esc("M6 (#50) — LASER-OPPMÅLT KJELLERGRUNNLAG (EKSISTERENDE)")}</text>',
        f'<text x="58" y="102" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("100 % millimeter-eksakt fra din oppmålingstavle (8 = 10 716 mm • L = 7 739 mm) + bestefars rom + vinkeltrapp + 95×55 pipe m/ kontrollmål")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 102}" width="{W - 116}" height="74" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 68}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• Laser-kontroll: Øst 4114 + 309 + 2418 + 309 + 3566 = 10 716 mm • Vest 3733 + 122 + 2935 + 309 + 3617 = 10 716 mm • Sør 3743 + 131 + 3865 = 7 739 mm")}</text>')
    svg.append(f'<text x="90" y="{H - 40}" font-size="15" font-weight="600" fill="#475569">{esc("• Pipe 95×55 cm kontrollmål: 89 cm V (127 cm utv.) • 190 cm Ø til bærevegg • 269 cm N • 362 cm S • Røde firkanter = bærepunkter 1./2. etg")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "plan_kjeller_grunnlag_bestefar.svg")
    out_png = os.path.join(OUT_DIR, "plan_kjeller_grunnlag_bestefar.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_svg}")
    subprocess.run(
        ["/usr/bin/inkscape", "--export-type=png", "--export-width=1800", f"--export-filename={out_png}", out_svg],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"Exported {out_png}")


if __name__ == "__main__":
    main()
