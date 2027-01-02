#!/usr/bin/env python3
"""
Generate complete 1:50 / 1:100 architectural floor plans (1. etasje + 2. etasje side-by-side) for:
  MYRTEVEIEN 6 — STOR VARIANT (ALT 4 • 4,30 | 6,10 | 4,30 m = 14,70 × 8,66 m):
    - 100 % speilsymmetrisk vestfasade: 4,30 m nord (eksist. 1947!) | 6,10 × 3,00 m vestfløy (begge etg!) | 4,30 m sør!
    - Maksimert vest-tverrgavl: møne +8,38 m (kun 50 cm under hovedmøne +8,88 m • 36,8° takvinkel, gradrenner møtes X=3,55 m)
    - UFLYTTET EKSISTERENDE 1947-PIPE (95×55 cm ved X=1,35..2,30 m, Y=7,20..7,75 m — midt i 6,10 m vestfløy-aksen!)
    - ALT 4 3,10 m nord-tilbygg: 1,80 m ren portal + 1,30 m glass-bislag/vindfang (M6×14 vest) + flatt øst-biinngang (Z=0,00) -> ~5,6 m² Groventré + kjellertrapp
    - NV fritthengende glassbalkong (3,00 × 1,84 m = 5,52 m², 0 søyler, 100 % klar av 2.etg trappevindu!)
    - Utkraget Syd-veranda (3,90 × 2,30 m = 9,0 m², 0 STOLPER — stålbjelke i 2.etg dekke!)
    - 5 soverom totalt (1 i 1.etg + 4 i 2.etg!), Walk-in spiskammer, 22,8 m² kjøkken, 37,5 m² veststue + 19,5 m² spisestue!

Outputs:
  - assets/images/drawings/plan_stor_variant_1etg_2etg.svg
  - assets/images/drawings/plan_stor_variant_1etg_2etg.png
  - assets/images/drawings/plan_stor_variant_1etg_2etg.pdf
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# EXACT STOR VARIANT GEOMETRY (cm, origin = NW outer corner of 1947 main house)
TOTAL_L = 1470          # 4,30 | 6,10 | 4,30 m (+3,04 m south extension!)
W_MAIN = 866
WALL_OUT = 21
RIDGE_X = 433
CX_WALL = 426.5         # 150 mm existing load-bearing center wall (X=419..434)
EX_252 = 252
EX_470 = 470
EX_Y435 = 435
EX_Y725 = 725

# Grand 6,10 × 3,00 m West Cross-Gable Wing (BOTH 1. etg and 2. etg!)
WEST_Y1 = 430
WEST_Y2 = 1040
WEST_D = 300
WMID = 735.0            # Exact centerline of 6,10 m wing (430..1040)

# Maximized 36,8° cross-gable ridge (+8,38 m = -50 cm below +8,88 m main ridge)
X_VALLEY_TOP = 355.1    # Where 8,38 m cross-gable ridge intersects 32,7° main west roof
OV_MAIN = 60
OV_WING_Y = 52          # Eave overhang of steeper 36,8° cross-gable matching main eave height

# UNMOVED EXISTING 1947 CHIMNEY (X=135..230, Y_plan=735..790 med +15 cm utv. nord-isol. -> 100 % på SYD-TAKET av vestfløyen!)
CHIM_X, CHIM_Y, CHIM_W, CHIM_H = 135, 735, 95, 55


def draw_circle(pb: PlanBuilder, cx, cy, r, fill="none", stroke="#0284c7", sw=1.4, dash="5,4"):
    px, py = pb.p(cx, cy)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')


def draw_existing_1947_overlay(pb: PlanBuilder, floor=1):
    """Draw original 1947 11,66 × 8,66 m footprint + preserved load-bearing walls in orange dashed lines."""
    col = "#ea580c"
    # Original 1947 south wall (Y=1166) showing the +3,04 m south extension cleanly!
    pb.line(21, 1166, 845, 1166, stroke=col, sw=2.2, dash="10,6", opacity=0.72)
    lbl_x = 715 if floor == 1 else 448
    pb.text(lbl_x, 1200 if floor == 1 else 1154, "1947 sørvegg (11,66) ↓ +3,04 m", size=8.4, weight="800", fill="#c2410c")

    # Original 1947 structural walls in north/center (REUSED 100 %!)
    struct_segs = [
        (21, 435, 845, 435),
        (230, 725, 845, 725),
        (470, 21, 470, 435),
        (427, 435, 427, 725),
        (252, 21, 252, 435),
    ]
    for x1, y1, x2, y2 in struct_segs:
        pb.line(x1, y1, x2, y2, stroke=col, sw=2.2, dash="9,5", opacity=0.72)

    if floor == 1:
        pb.line(-228, 415, 0, 415, stroke=col, sw=1.8, dash="8,5", opacity=0.55)
        pb.line(-228, 415, -228, 822, stroke=col, sw=1.8, dash="8,5", opacity=0.55)
        pb.line(-228, 822, 0, 822, stroke=col, sw=1.8, dash="8,5", opacity=0.55)
        pb.text(-114, 410, "Eksist. 1947 karnapp", size=8.0, weight="700", fill="#c2410c")

    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 5, ry_c - 5, 10, 10, fill="#dc2626", stroke="#7f1d1d", sw=1.1)


def draw_roof_overlay(pb: PlanBuilder, show_north_loft=False):
    """Blue dashed roof contour (0,60 m overhang) + main 32,7° ridge + maximized 36,8° cross-gable (8,38 m, X_valley=3,55 m)."""
    ov = OV_MAIN
    ovy = OV_WING_Y
    roof_pts = [
        (-ov, -ov), (W_MAIN + ov, -ov), (W_MAIN + ov, TOTAL_L + ov), (-ov, TOTAL_L + ov),
        (-ov, WEST_Y2 + ovy), (-WEST_D - ov, WEST_Y2 + ovy),
        (-WEST_D - ov, WEST_Y1 - ovy), (-ov, WEST_Y1 - ovy),
    ]
    pb.poly(roof_pts, fill="none", stroke="#0284c7", sw=2.1, dash="12,6", opacity=0.82)
    # Main 32,7° ridge (Z = 8,88 m)
    pb.line(RIDGE_X, -ov, RIDGE_X, TOTAL_L + ov, stroke="#0284c7", sw=2.3, dash="14,6", opacity=0.84)
    # Maximized 36,8° cross-gable ridge (Z = 8,38 m = ONLY -50 cm under 8,88 m!) & valleys meeting at X=355,1 cm!
    pb.line(-WEST_D - ov, WMID, X_VALLEY_TOP, WMID, stroke="#0284c7", sw=2.3, dash="12,6", opacity=0.90)
    pb.line(-ov, WEST_Y1 - ovy, X_VALLEY_TOP, WMID, stroke="#0284c7", sw=2.0, dash="8,5", opacity=0.85)
    pb.line(-ov, WEST_Y2 + ovy, X_VALLEY_TOP, WMID, stroke="#0284c7", sw=2.0, dash="8,5", opacity=0.85)
    pb.text(-160, WMID - 12, "Møne 8,38 m (36,8° • -50 cm)", size=9.2, weight="800", fill="#0369a1")
    pb.text(286, WMID - 12, "Gradrenne X=3,55", size=8.2, weight="800", fill="#0369a1")
    # ALT 4 6,00 × 3,30 m utv. (~3,00 m innv.) north addition roof — SENTRERT PÅ HOVEDMØNET X=4,33 (X=1,33..7,33)!
    pb.rect(133 - 22, -330 - 30, (733 + 22) - (133 - 22), 360, fill="none", stroke="#0284c7", sw=1.9, dash="10,5", opacity=0.84)
    pb.line(433.0, -360, 433.0, 0, stroke="#0284c7", sw=2.2, dash="10,5", opacity=0.90)
    if not show_north_loft:
        pb.text(433.0, -372, "32,7° saltak over 6,00 × 3,30 m — MØNE SENTRERT PÅ X=4,33 (kottdør fra Hall 2F!)", size=8.8, weight="800", fill="#0369a1")


def draw_alt4_north_1etg(pb: PlanBuilder):
    """ALT 4 6,00 × 3,30 m utv. SENTRERT PÅ HOVEDMØNET X=4,33 (X=133..733): 1,80 m portal + Vindfang (UTEN vestvindu -> gjestegarderobe!) + ~6,2 m² Groventré."""
    ann_t = 22
    NX1, NX2 = 133, 733      # 6,00 m bredde, 100 % symmetrisk rundt hovedmønet X=4,33!
    NMID = 415               # Skille mellom portal/vindfang (vest) og groventré/kjellertrapp (øst)
    # 1) West: 1,80 m open portal (X=133..415 = 2,82 m, Y=-330..-150)
    pb.rect(NX1, -330, NMID - NX1, 180, fill="#f1f5f9", stroke="#334155", sw=2.2)
    pb.rect(NX1 + 6, -324, 16, 16, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(NX1 + 18, -298, 54, 96, fill="#ffffff", stroke="#0284c7", sw=1.3, rx=8)
    pb.text(NX1 + 45, -248, "Vogn", size=8.6, weight="800", fill="#0369a1", rotate=-90)
    draw_circle(pb, 295, -240, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text(295, -236, "Ø 1,50 m", size=9.6, weight="800", fill="#0284c7")
    pb.text(274, -312, "REN HOVEDPORTAL (2,82 × 1,80 m)", size=8.4, weight="800", fill="#0369a1")

    # 2) West-South: Warm Vindfang (X=133..415, Y=-150..0) — UTEN vestvindu -> hel 128 cm gjestegarderobe / sittebenk!
    pb.rect(NX1, -150, NMID - NX1, 150, fill="#334155", stroke="#0f172a", sw=2.4)
    pb.rect(NX1 + ann_t, -128, (NMID - NX1) - ann_t - 12, 128, fill="#ffedd5", stroke="none")
    pb.rect(260, -2, 140, 25, fill="#ffedd5", stroke="none")
    # Solid west wall (no window!) -> full guest wardrobe + bench + coat hooks!
    pb.rect(NX1 + ann_t + 2, -124, 52, 120, fill="#ffffff", stroke="#d97706", sw=1.7, rx=3)
    pb.text(NX1 + ann_t + 28, -64, "Gjestegard./Benk", size=7.4, weight="800", fill="#92400e", rotate=-90)
    pb.door(390, -139, 96, "h_left_up", wall_t=ann_t)
    pb.rect(240, -150, 44, ann_t, fill="#e0f2fe", stroke="#0284c7", sw=1.5)
    pb.text(312, -68, "VINDFANG", size=9.8, weight="800", fill="#c2410c")
    pb.text(312, -52, "(hel garderobevegg V)", size=7.8, weight="700", fill="#9a3412")

    # 3) East: 3,18 × 3,30 m utv. (X=415..733) — Flatt biinngang øst (Z=0,00) + Kjellertrapp + Varm Groventré (~6,0 m²)!
    pb.rect(NMID, -330, NX2 - NMID, 330, fill="#334155", stroke="#0f172a", sw=2.5)
    pb.rect(NMID + 16, -308, (NX2 - NMID) - 38, 94, fill="#e2e8f0", stroke="none")
    pb.rect(625, -308, 86, 94, fill="#dbeafe", stroke="none")        # Flat repos Z=0,00
    pb.rect(625, -214, 86, 50, fill="#e0f2fe", stroke="none")        # 2 steps up to 1F (+0,40)
    pb.rect(NMID + 16, -208, 192, 208, fill="#dcfce7", stroke="none")
    pb.rect(623, -164, 88, 164, fill="#dcfce7", stroke="none")
    pb.rect(NMID, -216, 218, 12, fill="#334155", stroke="#0f172a", sw=1.4)
    pb.rect(618, -216, 10, 54, fill="#334155", stroke="#0f172a", sw=1.4)
    pb.rect(618, -168, 115, 12, fill="#334155", stroke="#0f172a", sw=1.4)
    pb.basement_stairs_h(NMID + 16, -306, 194, 88)
    pb.text(528, -260, "10 trinn ned (Ø→V)", size=7.8, weight="800", fill="#334155")
    pb.text(668, -266, "Z=0,00", size=8.0, weight="800", fill="#15803d")
    pb.line(625, -189, 711, -189, stroke="#0284c7", sw=1.4)
    pb.text(668, -195, "2 trinn↑", size=7.4, weight="800", fill="#0369a1")
    pb.window_h(500, 610, -330 + ann_t / 2, ann_t)
    pb.window_v(NX2 - ann_t / 2, -135, -75, ann_t)
    pb.door(NX2 - ann_t / 2, -210, 100, "v_up_right", wall_t=ann_t)
    pb.door(630, -162, 80, "h_right_down", wall_t=12)
    pb.rect(NMID - 8, -118, 16, 86, fill="#ffffff", stroke="#059669", sw=1.5)
    pb.line(NMID, -118, NMID, -32, stroke="#059669", sw=2.6, dash="6,3")
    pb.rect(NMID + 22, -200, 180, 56, fill="#ffffff", stroke="#059669", sw=1.6, rx=3)
    pb.text(NMID + 112, -168, "Vaskebenk 60 cm", size=7.8, weight="800", fill="#047857")
    pb.rect(NMID + 22, -42, 265, 36, fill="#ffffff", stroke="#475569", sw=1.4, rx=3)
    pb.text(NMID + 154, -20, "Knagg-/hyllevegg (2,6 m)", size=7.8, weight="700", fill="#334155")
    pb.text(535, -104, "GROVENTRÉ", size=10.8, weight="800", fill="#047857")
    pb.text(535, -88, "~6,0 m² (full kjeller!)", size=8.4, weight="700", fill="#059669")
    pb.rect(NX2, -310, 105, 110, fill="#f0fdf4", stroke="#15803d", sw=1.5, dash="5,4")
    pb.text(NX2 + 52, -258, "Flat Z=0,00", size=8.0, weight="800", fill="#15803d")
    pb.text(NX2 + 52, -244, "M11 dør øst", size=7.6, weight="700", fill="#047857")


def draw_stor_floor1(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    SLUSE_Y = 140
    STAIR_Y = 258
    WC_X2 = 604
    BAD_X = 604
    BAD_ALCOVE_Y = 245
    SOV_NORTH_Y = 365
    SPISK_Y = 840       # Walk-in Spiskammer (Y=725..840, starter der gl. kjøkkendør mot stue slutter X=5,45!)
    SPISK_X = 545

    # =========================================================================
    # 1. OUTDOOR TERRACES (1,50 m VEST-PLATTING + NV + SV + SØR m/ 0-STOLPER VERANDA!)
    # =========================================================================
    WEST_SLATE = 145
    pb.rect(-wd - WEST_SLATE, 0, WEST_SLATE, tl + 330, fill="#e2e8f0", stroke="#64748b", sw=1.6)
    pb.text(-wd - WEST_SLATE / 2, WMID, "Skiferplatting vest (1,45 m)", size=10.5, weight="800", fill="#475569", rotate=-90)

    pb.rect(-wd, 0, wd, wy1, fill="#e2e8f0", stroke="#64748b", sw=1.6)
    pb.text(-wd / 2, wy1 / 2 - 8, "SKIFERPLATTING NV", size=11.5, weight="800", fill="#475569")
    pb.text(-wd / 2, wy1 / 2 + 10, "(3,00 × 4,30 m = 12,9 m²)", size=9.6, weight="600", fill="#64748b")

    terrace_pts = [(-wd, wy2), (0, wy2), (0, tl), (W_MAIN, tl), (W_MAIN, tl + 330), (-wd, tl + 330)]
    pb.poly(terrace_pts, fill="#e2e8f0", stroke="#64748b", sw=1.6)
    pb.text(-wd / 2, tl - 48, "Lun solkrok SV (12,9 m²)", size=11.0, weight="800", fill="#334155")
    pb.text(-wd / 2, tl - 30, "(3,00 × 4,30 m speilet!)", size=9.4, weight="600", fill="#64748b")
    # Outdoor lounge in SV solkrok
    pb.rect(-255, wy2 + 34, 195, 70, fill="#ffffff", stroke="#475569", sw=1.4, rx=6, opacity=0.92)
    pb.rect(-210, wy2 + 128, 110, 52, fill="#ffffff", stroke="#475569", sw=1.3, rx=4, opacity=0.92)
    pb.rect(-255, wy2 + 206, 60, 60, fill="#ffffff", stroke="#475569", sw=1.3, rx=8, opacity=0.92)
    pb.rect(-122, wy2 + 206, 60, 60, fill="#ffffff", stroke="#475569", sw=1.3, rx=8, opacity=0.92)

    # Dashed 2-POST South Veranda overhead (X=238..628, Y=1470..1700 — helhetlig hvitt tre-rekkverk, sparer ~65 k!)
    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="none", stroke="#059669", sw=2.0, dash="8,5")
    pb.rect(sv_x + 4, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 18, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.text(rx, tl + 118, "9,0 m² Syd-veranda 2.etg (2 søyler)", size=11.0, weight="800", fill="#047857")
    pb.text(rx, tl + 138, "(hvitt tre-rekkverk • helhetlig uttrykk!)", size=9.6, weight="800", fill="#059669")
    pb.text(rx, tl + 286, "SKIFERTERRASSE SØR — 3,30 m (full kjeller U.13 under sør-tilbygg + M11 dør SØ!)", size=12.2, weight="800", fill="#334155")
    # Optional covered pergola/veranda over west terrace (6,0 × 1,65 m — mor's alt!)
    pb.rect(-wd - WEST_SLATE, wy1, WEST_SLATE, wy2 - wy1, fill="#dbeafe", stroke="#0284c7", sw=1.4, dash="7,4", opacity=0.45)
    pb.text(-wd - WEST_SLATE / 2, WMID + 185, "Opsj: Overbygd vest-veranda", size=8.4, weight="800", fill="#0369a1", rotate=-90)
    # Note for existing west cellar stair built-in under west wing + SØ cellar door!
    pb.rect(W_MAIN + 8, tl - 115, 118, 72, fill="#f0fdf4", stroke="#15803d", sw=1.5, dash="5,4", rx=4)
    pb.text(W_MAIN + 67, tl - 86, "KJELLERDØR SØ", size=7.8, weight="800", fill="#15803d")
    pb.text(W_MAIN + 67, tl - 72, "M11 ned i U.13", size=7.4, weight="700", fill="#047857")
    pb.text(W_MAIN + 67, tl - 58, "(2. inngang kjeller!)", size=6.8, weight="700", fill="#047857")
    # Grill / Utekjøkken SE
    pb.rect(672, tl + 96, 174, 58, fill="#ffffff", stroke="#334155", sw=1.6, rx=4)
    pb.rect(680, tl + 102, 70, 44, fill="#1e293b", stroke="#0f172a", sw=1.3, rx=3)
    pb.text(798, tl + 130, "Grill / Benk", size=9.2, weight="700", fill="#475569")

    # =========================================================================
    # 2. ALT 4 NORTH ADDITION (3,10 m)
    # =========================================================================
    draw_alt4_north_1etg(pb)

    # =========================================================================
    # 3. OUTER SHELL (14,70 × 8,66 m + 6,10 × 3,00 m WEST WING!)
    # =========================================================================
    outer_pts = [(0, 0), (W_MAIN, 0), (W_MAIN, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1)]
    inner_pts = [
        (wo, wo), (W_MAIN - wo, wo), (W_MAIN - wo, tl - wo), (wo, tl - wo),
        (wo, wy2 - wo), (-wd + wo, wy2 - wo), (-wd + wo, wy1 + wo), (wo, wy1 + wo),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3.0)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2.0)

    # =========================================================================
    # 4. ROOM ZONE TINTS
    # =========================================================================
    pb.rect(EX_252, wo, EX_470 - EX_252, SLUSE_Y - wo, fill="#ffedd5", opacity=0.72)           # Felles sluse
    pb.rect(EX_252, SLUSE_Y, EX_470 - EX_252, EX_Y435 - SLUSE_Y, fill="#f8fafc", opacity=0.95) # Privat Hall
    pb.rect(wo, STAIR_Y, EX_252 - wo, EX_Y435 - STAIR_Y, fill="#ecfdf5", opacity=0.90)         # Garderobe / Kott vest
    pb.rect(EX_470, wo, WC_X2 - EX_470, SLUSE_Y - wo, fill="#eff6ff", opacity=0.92)            # WC 1,4 m²
    pb.rect(EX_470, SLUSE_Y, BAD_X - EX_470, BAD_ALCOVE_Y - SLUSE_Y, fill="#eff6ff", opacity=0.88)  # Bad dusjnisje
    pb.rect(BAD_X, wo, (W_MAIN - wo) - BAD_X, SOV_NORTH_Y - wo, fill="#eff6ff", opacity=0.88)  # Bad 1.etg (9,2 m²)
    pb.rect(EX_470, BAD_ALCOVE_Y, BAD_X - EX_470, EX_Y435 - BAD_ALCOVE_Y, fill="#f0fdf4", opacity=0.78)  # Skofri gang
    pb.rect(BAD_X, SOV_NORTH_Y, (W_MAIN - wo) - BAD_X, EX_Y435 - SOV_NORTH_Y, fill="#f0fdf4", opacity=0.76)
    pb.rect(cw + 7.5, EX_Y435, (W_MAIN - wo) - (cw + 7.5), EX_Y725 - EX_Y435, fill="#f0fdf4", opacity=0.76)  # Sov / Kontor 14,4 m²
    pb.rect(SPISK_X, EX_Y725, (W_MAIN - wo) - SPISK_X, SPISK_Y - EX_Y725, fill="#fef3c7", opacity=0.75)      # Walk-in Spiskammer 4,6 m²
    pb.rect(cw + 7.5, EX_Y725, SPISK_X - (cw + 7.5), SPISK_Y - EX_Y725, fill="#fefce8", opacity=0.85)        # Bred passasje til kjøkken
    pb.rect(cw + 7.5, SPISK_Y, (W_MAIN - wo) - (cw + 7.5), (tl - wo) - SPISK_Y, fill="#fefce8", opacity=0.88)# Kjøkken 22,8 m²
    # Grand Veststue (6,10 × 3,00 m wing + center-west up to Y=1040 -> ~37,5 m²!)
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.92)
    pb.rect(wo, EX_Y435, (cw - 7.5) - wo, wy2 - EX_Y435, fill="#fffbeb", opacity=0.90)
    # Herskapelig Spisestue Sør (Y=1040..1449, X=21..434 -> ~19,5 m², åpen øst mot 22,8 m² Kjøkken!)
    pb.rect(wo, wy2, (cw + 7.5) - wo, (tl - wo) - wy2, fill="#fefce8", opacity=0.90)

    # =========================================================================
    # 5. INTERIOR WALLS & DOORS
    # =========================================================================
    pb.wall_v(EX_252, wo, EX_Y435, 12)
    pb.wall_h(wo, EX_252, STAIR_Y, 12)
    pb.wall_h(wo, cw, EX_Y435, 14, fill="#1e293b")         # Glassdør-vegg Hall -> Stue (på eksist. Y=4,35!)
    pb.wall_h(cw, BAD_X, EX_Y435, 14, fill="#1e293b")      # Sov-dør på eksist. Y=4,35!
    pb.wall_v(EX_470, wo, BAD_ALCOVE_Y, 14, fill="#c2410c")# EI60 / eksist. X=4,70 nord
    pb.wall_v(EX_470, 355, EX_Y435, 14, fill="#1e293b")    # Skjermvegg mot Sov/Bad (110 cm åpning!)
    pb.wall_h(EX_252, WC_X2, SLUSE_Y, 14, fill="#c2410c")  # Rett EI60-skillevegg Y=1,40
    pb.wall_v(BAD_X, wo, SLUSE_Y, 12)
    pb.wall_h(EX_470, BAD_X, BAD_ALCOVE_Y, 12)
    pb.wall_v(BAD_X, BAD_ALCOVE_Y, EX_Y435, 12)
    pb.wall_h(BAD_X, W_MAIN - wo, SOV_NORTH_Y, 12)
    pb.wall_v(cw, EX_Y435, EX_Y725, 15, fill="#1e293b")    # Eksist. bærevegg X=4,27
    pb.wall_h(cw, W_MAIN - wo, EX_Y725, 14, fill="#1e293b")# Eksist. bærevegg Y=7,25 (beholdt 100 %!)
    # Walk-in Spiskammer / Grovkjøkken (X=560..845, Y=725..890)
    pb.wall_v(SPISK_X, EX_Y725, SPISK_Y, 12)
    pb.wall_h(SPISK_X, W_MAIN - wo, SPISK_Y, 12)

    # Steel beams supporting open-plan South & West transitions (purple dashed)
    pb.line(0, wy1, 0, wy2, stroke="#7c3aed", sw=2.4, dash="7,4")
    pb.text(14, 590, "Ståldrager X=0 (6,10 m)", size=8.4, weight="800", fill="#6d28d9", rotate=-90)
    pb.line(cw, EX_Y725, cw, tl - wo, stroke="#7c3aed", sw=2.2, dash="7,4")
    pb.text(cw + 14, 1110, "Mønedrager X=4,33 (åpen sone)", size=8.4, weight="800", fill="#6d28d9", rotate=-90)

    # Interior Doors
    pb.door(325, SLUSE_Y, 92, "h_right_down", wall_t=14)       # EI60 1.etg entrédør
    pb.door(EX_470, 42, 76, "v_down_left", wall_t=14)          # WC-dør
    pb.door(EX_252, 248, 86, "v_up_right", wall_t=12)          # Kjellertrapp-dør under trapp
    pb.door(BAD_X, 348, 86, "v_up_right", wall_t=12)           # Bad 1.etg dør
    pb.door(502, EX_Y435, 86, "h_right_down", wall_t=14)       # Sov/Kontor 1.etg dør
    pb.door(SPISK_X, 745, 78, "v_down_right", wall_t=12)       # Spiskammer-dør på VESTVEGG -> frigjør 2,65 m sørvegg til høyskap!
    # 135 cm glass double door from Hall to Grand Veststue (Y=435, X=270..405)
    pb.double_terrace_door_h(338, EX_Y435, 130, wall_t=14, swing_down=True)

    # =========================================================================
    # 6. EXTERIOR WINDOWS & DOORS (100 % MATCHING FASADER_STOR_VARIANT_ALLE4!)
    # =========================================================================
    pb.window_v(wo / 2, 126, 246, wo)                          # Vest nord-flanke (Trapp fastkarm)
    pb.window_v(wo / 2, 1224, 1344, wo)                        # Vest sør-flanke (Spisestue — speilet!)
    # Grand West Wing (X=-300, Y=430..1040): 120 + 160 door + 120 west, 120 north & south!
    pb.window_v(-wd + wo / 2, wy1 + 79, wy1 + 199, wo)
    pb.window_v(-wd + wo / 2, wy1 + 411, wy1 + 531, wo)
    # 160×228 double veranda door on West Wing gable (Y=655..815, centered on WMID=735!)
    dy1, dy2 = WMID - 80, WMID + 80
    pb.rect(-wd, dy1, wo, 160, fill="#ffffff", stroke="#334155", sw=2.0)
    pb.line(-wd + wo / 2, dy1, -wd + wo / 2, dy2, stroke="#0284c7", sw=3.0)
    pb.line(-wd, dy1, -wd - 78, dy1, stroke="#334155", sw=2.4)
    pb.line(-wd, dy2, -wd - 78, dy2, stroke="#334155", sw=2.4)
    pb.window_h(-210, -90, wy1 + wo / 2, wo)                   # Vestfløy nord-vindu 120×140
    pb.window_h(-210, -90, wy2 - wo / 2, wo)                   # Vestfløy sør-vindu 120×140
    # South Gable (Y=1470): 120 + 160 centered door + 120
    pb.window_h(85, 205, tl - wo / 2, wo)
    pb.double_terrace_door_h(rx, tl - wo / 2, 160, wall_t=wo, swing_down=True)
    pb.window_h(661, 781, tl - wo / 2, wo)
    # East Wall (X=866): 4 EQUAL SYMMETRICAL AXES (140, 497, 853, 1210 — 4 vinduer per etasje -> større rom inne!)
    for y_e in [140, 497, 853, 1210]:
        pb.window_v(W_MAIN - wo / 2, y_e, y_e + 120, wo)

    # =========================================================================
    # 7. STAIR, UNMOVED 1947 CHIMNEY + H2O PEIS, AND FURNITURE
    # =========================================================================
    pb.stairs_u(27, 27, 212, 218, floor=1)
    pb.wardrobe(172, 268, 72, 158, "Gard. 1,6m")
    pb.wardrobe(30, 268, 120, 52, "Kott / Skap")
    draw_circle(pb, 360, 286, 72, fill="none", stroke="#0284c7", sw=1.2, dash="5,4")
    pb.text(360, 290, "Ø 1,50 m", size=9.0, weight="700", fill="#0284c7")

    # WC & Bad 1.etg fixtures
    pb.rect(550, 34, 42, 54, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)  # WC
    pb.rect(482, 34, 42, 30, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=4)  # Servant
    pb.rect(752, 32, 82, 175, fill="#dbeafe", stroke="#0284c7", sw=1.6, rx=14)  # Badekar 175×82
    pb.text(793, 122, "Badekar", size=9.0, weight="700", fill="#0369a1", rotate=-90)
    pb.rect(484, 152, 108, 86, fill="#dbeafe", stroke="#0284c7", sw=1.6, rx=4)  # Walk-in dusj 90×110
    pb.line(484, 152, 592, 238, stroke="#60a5fa", sw=1.1)
    pb.line(592, 152, 484, 238, stroke="#60a5fa", sw=1.1)
    pb.rect(650, 306, 175, 48, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)  # Dobbelservant 1,75 m
    pb.rect(672, 314, 46, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(752, 314, 46, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(620, 34, 44, 54, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)    # WC Bad

    # Sov / Kontor 1.etg (14,4 m²): 180×200 bed + 2 nightstands + 2,2 m PAX + desk!
    pb.double_bed(618, 494, w=200, h=180, head="right")
    pb.rect(778, 446, 40, 42, fill="#ffffff", stroke="#64748b", sw=1.2, rx=3)
    pb.rect(778, 678, 40, 40, fill="#ffffff", stroke="#64748b", sw=1.2, rx=3)
    pb.wardrobe(444, 482, 58, 228, "PAX 2,2m")
    pb.rect(624, 378, 165, 52, fill="#ffffff", stroke="#64748b", sw=1.4, rx=3)
    pb.text(706, 409, "Skrivebord", size=10.0, weight="600", fill="#475569")

    # =========================================================================
    # MOR'S VINKELKJØKKEN (100 % GJENBRUK 2020 SIGDAL — NORD FOR SØR-TILBYGGET Y=11,66!)
    # + EKSTRA BRED ØST–VEST ØY (220 × 120 cm) TIL KOLDTBORD & PEPPERKAKEBAKING!
    # =========================================================================
    # Walk-in Spiskammer (3,4 m², Y=725..840, X=545..845 — starter ved eksist. kjøkkendør!)
    pb.rect(622, 734, 214, 30, fill="#ffffff", stroke="#b45309", sw=1.3, rx=2)
    pb.text(729, 753, "Hyller / Tørrvarer / Frys", size=7.6, weight="700", fill="#92400e")

    # 1) Nordbenk langs spiskammer-vegg (Y=846..906, X=547..783 = 236 cm): 60 Kjøl (20) + 60 Frys (NY) + 80 Skuff #1 (20) + hjørne!
    pb.rect(547, 846, 60, 62, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)   # 2020 60 Kjøleskap (høyskap)
    pb.text(577, 874, "Kjøl", size=7.4, weight="800", fill="#166534")
    pb.text(577, 887, "60 (20)", size=6.6, weight="700", fill="#15803d")
    pb.rect(607, 846, 60, 62, fill="#fef3c7", stroke="#b45309", sw=1.7, rx=2)   # NY 60 Frys / Apparat (høyskap)
    pb.text(637, 874, "Frys", size=7.4, weight="800", fill="#92400e")
    pb.text(637, 887, "60 (NY)", size=6.6, weight="700", fill="#b45309")
    pb.rect(667, 846, 80, 62, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)   # 2020 80 Skuff #1 + 80 Overskap #1 over!
    pb.text(707, 873, "80 (20)", size=7.4, weight="800", fill="#166534")
    pb.text(707, 886, "+OS #1", size=6.6, weight="700", fill="#15803d")
    pb.rect(747, 846, 98, 62, fill="#fef3c7", stroke="#b45309", sw=1.5, rx=2)   # Hjørne/LeMans + 2020 60 Mikro-hylle!
    pb.text(796, 873, "Hjørne", size=6.8, weight="800", fill="#92400e")
    pb.text(796, 886, "Mikro(20)", size=6.2, weight="700", fill="#15803d")

    # 2) Østbenk (X=783..845, Y=908..1186 — SLUTTER VED 1947-SØRVEGGEN! 0 skap i sør-tilbygget!):
    #    - Y=873..953 (under Østvindu #3 853..973): 80 Vaskeskap (2020) — 0,0 cm SENTRERT UNDER VINDU #3!
    pb.rect(783, 873, 62, 80, fill="#dcfce7", stroke="#0284c7", sw=1.8, rx=2)
    pb.rect(792, 887, 44, 52, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(814, 916, "Vask 80", size=7.0, weight="800", fill="#0369a1", rotate=-90)
    #    - Y=953..1013 (60 cm): 2020 Integrert oppvaskmaskin (+ Overskap #2 over!)
    pb.rect(783, 953, 62, 60, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)
    pb.text(814, 984, "Oppv(20)", size=6.8, weight="800", fill="#166534", rotate=-90)
    #    - Y=1013..1043 (30 cm): 2020 Vinskap!
    pb.rect(783, 1013, 62, 30, fill="#dcfce7", stroke="#15803d", sw=1.6, rx=2)
    pb.text(814, 1031, "Vin30", size=6.4, weight="800", fill="#166534")
    #    - Y=1043..1103 (60 cm): 2020 Platetopp/Stekeovn + Røros VEGA 60 (rett ut østvegg!)
    pb.rect(783, 1043, 62, 60, fill="#1e293b", stroke="#0f172a", sw=1.6, rx=2)
    pb.text(814, 1074, "60+VEGA", size=6.8, weight="800", fill="#ffffff", rotate=-90)
    #    - Y=1103..1183 (80 cm): 2020 Skuff #2 + 80 Overskap #3 over! (Klar 27 cm nord for Østvindu #4!)
    pb.rect(783, 1103, 62, 80, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)
    pb.text(814, 1144, "80(20)+OS3", size=6.8, weight="800", fill="#166534", rotate=-90)

    # 3) EKSTRA BRED ØST–VEST KJØKKENØY (220 × 120 cm, X=445..665, Y=1065..1185):
    #    2×80 2020 Skuff #3 & #4 + 60 ny skuff vendt nord + 60 cm ekstra bred koldtbord-/bake-/sittebenk sør!
    pb.rect(445, 1065, 220, 120, fill="#dcfce7", stroke="#15803d", sw=2.1, rx=4)
    pb.line(445, 1125, 665, 1125, stroke="#15803d", sw=1.3, dash="5,3")          # 60 cm koldtbord/sitteoverheng sør!
    pb.line(525, 1065, 525, 1125, stroke="#15803d", sw=1.2)                      # 80 (2020 #3)
    pb.line(605, 1065, 605, 1125, stroke="#15803d", sw=1.2)                      # 80 (2020 #4) | 60 NY
    pb.rect(605, 1065, 60, 60, fill="#fef3c7", stroke="#b45309", sw=1.2, opacity=0.75)
    for bx_s in [478, 532, 586, 638]:
        draw_circle(pb, bx_s, 1208, 14, fill="#ffffff", stroke="#475569", sw=1.4, dash=None)
    pb.text(555, 1102, "ØST–VEST ØY 220 × 120 cm", size=8.6, weight="900", fill="#166534")
    pb.text(555, 1148, "Ekstra bred benk (koldtbord / baking!)", size=7.5, weight="700", fill="#15803d")
    pb.text(555, 1162, "2×80 (2020) + 60 (NY) • 118 cm passasje øst", size=6.9, weight="700", fill="#166534")

    # Ekstra lys sør-sone i tilbygget øst (Y=1220..1449 — 100 % FRI FOR KJØKKENSKAP!)
    pb.rect(668, 1342, 160, 88, fill="#ffffff", stroke="#475569", sw=1.5, rx=6, opacity=0.90)
    pb.text(748, 1390, "Kosekrok / Lesesone SØ", size=8.2, weight="700", fill="#475569")

    # =========================================================================
    # NY VANNLEDNING (32 mm PE100 SV -> U.08 SV GROP -> INNV. GRØFT -> U.11 + 2×Ø110 SØR!)
    # + Merknad om gl. vest-kjellertrapp (innbygd under 6,10 m vestfløy!)
    # =========================================================================
    wcol = "#0284c7"
    pb.line(-190, 1140, 35, 1140, stroke=wcol, sw=3.2, dash="10,4")
    pb.rect(28, 1118, 44, 44, fill="#e0f2fe", stroke=wcol, sw=2.0, rx=5)
    pb.line(50, 1118, 50, 790, stroke=wcol, sw=2.8, dash="8,4")
    pb.line(50, 790, 290, 790, stroke=wcol, sw=2.8, dash="8,4")
    pb.line(50, 1162, 50, 1235, stroke=wcol, sw=2.4, dash="6,4")
    pb.rect(-230, 1148, 195, 34, fill="#f0f9ff", stroke=wcol, sw=1.2, rx=4, opacity=0.95)
    pb.text(-132, 1163, "NY 32 mm PE100 (SV-trasé)", size=7.8, weight="900", fill="#0369a1")
    pb.text(-132, 1176, "→ Grop U.08 SV → U.11 + 2×Ø110", size=6.9, weight="700", fill="#0284c7")
    pb.rect(80, 1106, 178, 30, fill="#f0f9ff", stroke=wcol, sw=1.1, rx=4, opacity=0.94)
    pb.text(169, 1119, "Grop U.08 SV (6–8 m kveil)", size=7.4, weight="800", fill="#0369a1")
    pb.text(169, 1131, "kjellergrøft → U.11 Teknisk", size=6.8, weight="700", fill="#0284c7")
    # Dashed ghost outline of existing west exterior cellar stair (built-in under 6,10 m west wing!)
    pb.rect(-240, 815, 240, 135, fill="none", stroke="#64748b", sw=1.3, dash="5,4", opacity=0.7)
    pb.text(-120, 832, "Gl. vest-kjellertrapp (innbygd kjellerrom)", size=6.8, weight="700", fill="#64748b")

    # UNMOVED EXISTING 1947 CHIMNEY (X=135..230, Y=720..775) + 2-sided H2O Fireplace!
    pb.chimney_and_fireplace(CHIM_X, CHIM_Y, CHIM_W, CHIM_H, mode="west_insert")
    pb.rect(CHIM_X, CHIM_Y, CHIM_W, CHIM_H, fill="#b45309", stroke="#78350f", sw=2.8)
    pb.rect(CHIM_X + 12, CHIM_Y + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.rect(CHIM_X + 54, CHIM_Y + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.text(CHIM_X + CHIM_W / 2, CHIM_Y + CHIM_H + 18, "UFLYTTET 1947-PIPE!", size=9.2, weight="900", fill="#9a3412")

    # Grand Veststue furniture (6,10 × 3,00 m wing + center-west -> ~37,5 m²!)
    # Large U/L sofa in north-west wing facing TV wall on north (Y=451) + 2 armchairs facing fireplace!
    pb.tv_bench(-215, 458, 195, 36)
    pb.rect(-238, 608, 224, 78, fill="#ffffff", stroke="#475569", sw=1.9, rx=6)
    pb.rect(-238, 520, 76, 166, fill="#ffffff", stroke="#475569", sw=1.9, rx=6)
    pb.coffee_table(-146, 536, 114, 58)
    # Reading / fireplace armchairs south-west in grand 6,10 m wing (Y=835..985)
    pb.rect(-225, 865, 72, 72, fill="#ffffff", stroke="#475569", sw=1.7, rx=8)
    pb.rect(-115, 912, 72, 72, fill="#ffffff", stroke="#475569", sw=1.7, rx=8)
    draw_circle(pb, -124, 858, 26, fill="#ffffff", stroke="#64748b", sw=1.4, dash=None)
    # Bookcase along east wall of Stue (X=382..416, Y=485..710)
    pb.wardrobe(380, 480, 36, 225, "Bokhylle 2,2m")

    # Herskapelig Spisestue Sør (Y=1040..1449): 12-seat grand dining table (2,75 × 1,05 m!)
    pb.dining_table(130, 1215, 275, 105, seats=12)
    pb.wardrobe(30, 1055, 42, 118, "Skjenk")

    # =========================================================================
    # 8. OVERLAYS & ROOM LABELS
    # =========================================================================
    draw_existing_1947_overlay(pb, floor=1)
    draw_roof_overlay(pb, show_north_loft=False)

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(355, 76, "SLUSE", size=11.0, weight="800", fill="#c2410c")
    pb.text(355, 92, "2,3 m²", size=9.2, weight="700", fill="#9a3412")
    pb.text(534, 76, "WC", size=11.5, weight="800", fill="#0f172a")
    pb.text(534, 92, "1,4 m²", size=9.4, weight="700", fill="#475569")
    pb.room_label(346, 355, "Privat Hall", "9,4 m²")
    pb.room_label(704, 212, "Bad 1.etg", "9,2 m²")
    pb.room_label(658, 590, "Sov / Kontor", "14,4 m²")
    pb.room_label(726, 796, "Spiskammer", "3,4 m²")
    pb.text(620, 960, "VINKELKJØKKEN (100 % 2020 SIGDAL!)", size=11.0, weight="800", fill="#166534")
    pb.text(620, 976, "(0 skap i sør-tilbygget • bred Ø–V øy!)", size=8.4, weight="700", fill="#92400e")
    pb.text(175, 512, "GRAND VESTSTUE ~37,5 m²", size=15.0, weight="800", fill="#059669")
    pb.text(175, 532, "(6,10 × 3,00 m vestfløy + peisstue rundt uflyttet 1947-pipe)", size=9.2, weight="700", fill="#047857")
    pb.text(226, 1072, "SPISESTUE SØR ~19,5 m²", size=15.0, weight="800", fill="#854d0e")
    pb.text(226, 1092, "(12-pers langbord • åpen øst mot kjøkken • 0-stolper veranda)", size=8.8, weight="700", fill="#92400e")

    # =========================================================================
    # 9. DIMENSIONS
    # =========================================================================
    pb.dim_h(0, W_MAIN, -415, "8,66 m hovedkropp (ALT 4 nord-tilbygg 6,00 × 3,30 m utv. / ~3,00 m innv.)", bold=True)
    pb.dim_h(-wd, 0, -415, "3,00 m vestfløy", color="#059669", bold=True)
    pb.dim_v(1000, -330, 0, "3,30 m (~3m innv.)", color="#dc2626", bold=True, text_offset=22)
    pb.dim_v(1000, 0, tl, "14,70 m hovedkropp (+3,04 m sør • 100 % speilsymmetrisk!)", bold=True, text_offset=22)
    pb.dim_v(-wd - WEST_SLATE - 42, 0, wy1, "4,30 m nord (eksist.)", color="#0284c7", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 42, wy1, wy2, "6,10 m vestfløy (36,8° • møne 8,38 m)", color="#059669", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 42, wy2, tl, "4,30 m sør (speilet!)", color="#0284c7", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 42, tl, tl + 330, "3,30 m skifer", color="#475569", bold=True)


def draw_stor_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    BOD_NY = 258
    HS_Y = EX_Y435      # 435 — REUSES existing 1947 load-bearing wall -> GRAND 15,4 m² Hovedsoverom!
    BAD2_Y = EX_Y725    # 725 — REUSES existing 1947 load-bearing wall -> Spa-Bad 7,0 m² + Walk-in Garderobe 4,6 m²!
    BAD2_X = 604        # Separates Walk-in Garderobe (434..604) & Spa-Bad 2.etg (604..845)!
    SOV2_Y = 1085       # Cleanly between East Axis 3 (853..973) and Axis 4 (1210..1330) -> STORT Soverom 2 (14,6 m²)!
    SOV3_X = 528        # 15 cm clear east of centered 160 cm South Veranda door (353..513) -> STORT Soverom 3 (11,5 m²)!

    # =========================================================================
    # 1. OUTER SHELL (14,70 × 8,66 m + FULL 2-ETG 6,10 × 3,00 m WEST WING!)
    # =========================================================================
    outer_pts = [(0, 0), (W_MAIN, 0), (W_MAIN, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1)]
    inner_pts = [
        (wo, wo), (W_MAIN - wo, wo), (W_MAIN - wo, tl - wo), (wo, tl - wo),
        (wo, wy2 - wo), (-wd + wo, wy2 - wo), (-wd + wo, wy1 + wo), (wo, wy1 + wo),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3.0)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2.0)

    # =========================================================================
    # 2. SYD-VERANDA (9,0 m² • 2 HVITE SØYLER + HVITT TRE-REKKVERK — HELHETLIG!)
    #    NV-glassbalkong fjernet (unngår miks av glass/tre & trappevindu-konflikt!)
    # =========================================================================
    # Subtle dashed note showing optional covered west veranda 6,0 × 1,65 m below (1F) instead of NV balcony!
    pb.rect(-wd, 0, wd, wy1, fill="none", stroke="#94a3b8", sw=1.1, dash="6,5", opacity=0.65)
    pb.text(-wd / 2, wy1 / 2 - 10, "Ingen NV-glassbalkong", size=9.6, weight="800", fill="#64748b")
    pb.text(-wd / 2, wy1 / 2 + 8, "(helhetlig tre-rekkverk sør)", size=8.4, weight="600", fill="#64748b")
    pb.text(-wd / 2, wy1 / 2 + 24, "(sparer ~150 k • 0 vindu-krasj!)", size=8.0, weight="600", fill="#059669")

    # 2-POST South Veranda (X=238..628, Y=1470..1700 -> 9,0 m², 2 hvite søyler + klassisk hvitt tre-spilerekkverk!)
    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="#fef3c7", stroke="#334155", sw=2.4, opacity=0.78)
    for bx in range(sv_x + 20, sv_x + sv_w, 20):
        pb.line(bx, tl + 2, bx, tl + sv_d - 2, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(sv_x + 6, tl + 6, sv_w - 12, sv_d - 12, fill="none", stroke="#059669", sw=1.6, dash="6,4")
    pb.rect(sv_x + 4, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 18, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    # Cafebord + 4 stoler
    pb.rect(363, tl + 86, 140, 74, fill="#ffffff", stroke="#475569", sw=1.5, rx=4)
    for cx_c in [384, 446]:
        pb.rect(cx_c, tl + 56, 40, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=4)
        pb.rect(cx_c, tl + 166, 40, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=4)
    pb.text(rx, tl + 32, "SYD-VERANDA — 9,0 m² (2 søyler • hvitt tre-rekkverk!)", size=11.5, weight="800", fill="#047857")

    # KOTT / LOFT NORD OVER ALT 4 SENTRERT PÅ HOVEDMØNET X=4,33 (X=133..733 = 6,00 × 3,30 m -> Kottdør fra HALL 2. ETG!)
    pb.rect(133, -330, 600, 330, fill="#334155", stroke="#0f172a", sw=2.2)
    pb.rect(155, -308, 556, 308, fill="#fefce8", stroke="#475569", sw=1.4, opacity=0.92)
    pb.line(331, -308, 331, 0, stroke="#d97706", sw=1.4, dash="5,4")
    pb.line(535, -308, 535, 0, stroke="#d97706", sw=1.4, dash="5,4")
    pb.door(378, wo / 2, 76, "h_right_up", wall_t=wo)
    pb.text(416, -12, "Kottdør fra Hall!", size=8.4, weight="900", fill="#c2410c")
    pb.text(433.0, -175, "KOTT / LOFT NORD (~17,0 m² gulv)", size=10.5, weight="800", fill="#0f172a")
    pb.text(433.0, -155, "Møne sentrert på X=4,33 (1,68 m) → dør rett fra Hall 2.etg!", size=8.4, weight="700", fill="#0369a1")

    # =========================================================================
    # 3. ROOM ZONE TINTS — MOR'S GENIGREP:
    #    - Bad/Vask 2.etg (~6,5 m²) MOT VEST (der arkitekten hadde det, rett over 1F kott / U.11 teknisk!)
    #    - Eksisterende 2020-kjøkken i 2.06 (Y=435..725, 11,8 m²) BEHOLDES URØRT i Etappe 1 -> Sov 2 i Etappe 2!
    #    - Gir 4 STORE SOVEROM på østsiden (15,4 + 11,8 + 14,6 + 11,5 m²!) + ~48 m² stuer vest/sør!
    # =========================================================================
    BADW_X2 = 300
    BADW_Y2 = 492       # Bad/Vask 2.etg vest (X=21..300, Y=258..492 = 2,79 × 2,34 m = ~6,5 m² — eksakt arkitekt-størrelse!)
    pb.rect(wo, BOD_NY, BADW_X2 - wo, BADW_Y2 - BOD_NY, fill="#eff6ff", opacity=0.92)         # Bad/Vask 2.etg VEST (6,5 m²!)
    pb.rect(239, wo, (EX_470 - 7) - 239, BOD_NY - wo, fill="#f8fafc", opacity=0.94)           # Hall / Repos (m/ kottdør nord!)
    pb.rect(BADW_X2, BOD_NY, (EX_470 - 7) - BADW_X2, EX_Y435 - BOD_NY, fill="#f8fafc", opacity=0.85)
    pb.rect(EX_470 + 7, wo, (W_MAIN - wo) - (EX_470 + 7), HS_Y - wo, fill="#f0fdf4", opacity=0.78)           # Hovedsov 15,4 m² (hel nordvegg!)
    pb.rect(cw + 7.5, HS_Y, (W_MAIN - wo) - (cw + 7.5), BAD2_Y - HS_Y, fill="#dcfce7", opacity=0.76)         # 2.06: EKSIST. 2020-KJØKKEN -> Sov 2 (11,8 m²)!
    pb.rect(cw + 7.5, BAD2_Y, (W_MAIN - wo) - (cw + 7.5), SOV2_Y - BAD2_Y, fill="#fef3c7", opacity=0.65)     # Stort Soverom 3 (14,6 m²)!
    pb.rect(SOV3_X + 6, SOV2_Y, (W_MAIN - wo) - (SOV3_X + 6), (tl - wo) - SOV2_Y, fill="#e0f2fe", opacity=0.68)  # Stort Soverom 4 (11,5 m²)!
    # Grand Vestfløy 2.etg (~28 m² vest/stue — fortsatt enormt med stueplass!) + Sørstue (~22 m²)!
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.92)
    pb.rect(wo, BADW_Y2, (cw - 7.5) - wo, SOV2_Y - BADW_Y2, fill="#fffbeb", opacity=0.88)
    pb.rect(wo, SOV2_Y, (SOV3_X - 6) - wo, (tl - wo) - SOV2_Y, fill="#fefce8", opacity=0.90)
    # Clean circulation spine along center load-bearing wall (X=309..419)
    pb.rect(309, EX_Y435, 110, SOV2_Y - EX_Y435, fill="#f1f5f9", opacity=0.75)
    pb.line(309, EX_Y435, 309, SOV2_Y, stroke="#94a3b8", sw=1.5, dash="6,6")
    pb.text(364, 770, "Galleri / gang 110 cm", size=11.0, weight="700", fill="#64748b", rotate=-90)

    # =========================================================================
    # 4. INTERIOR WALLS & DOORS (REUSES ALL 1947 LOAD-BEARING WALLS Y=435 & Y=725!)
    # =========================================================================
    pb.wall_h(wo, EX_470, BOD_NY, 12)
    pb.wall_v(BADW_X2, BOD_NY, BADW_Y2, 12)                  # Bad/Vask 2.etg vest østvegg
    pb.wall_h(wo, BADW_X2, BADW_Y2, 12)                      # Bad/Vask 2.etg vest sørvegg
    pb.wall_v(EX_470, wo, EX_Y435, 14, fill="#1e293b")
    pb.wall_h(cw, W_MAIN - wo, HS_Y, 14, fill="#1e293b")     # REUSES existing 1947 Y=435!
    pb.wall_v(cw, HS_Y, SOV2_Y, 15, fill="#1e293b")
    pb.wall_h(cw, W_MAIN - wo, BAD2_Y, 14, fill="#1e293b")   # REUSES existing 1947 Y=725!
    pb.wall_h(cw, W_MAIN - wo, SOV2_Y, 12)
    pb.wall_v(SOV3_X, SOV2_Y, tl - wo, 12)

    pb.door(342, BOD_NY, 90, "h_right_down", wall_t=12)      # 2.etg inngangsdør (EI60-klar — 100 % støvskille i Etappe 1!)
    pb.door(BADW_X2, 412, 80, "v_up_left", wall_t=12)        # Bad/Vask 2.etg (vest) dør fra Hall — helt klar av V/T og servant!
    pb.door(EX_470, 290, 82, "v_down_right", wall_t=14)      # Hovedsoverom dør
    pb.door(cw, 610, 82, "v_down_right", wall_t=15)          # 2.06 (Eksist. 2020-kjøkken -> Sov 2) dør
    pb.door(cw, 742, 82, "v_down_right", wall_t=15)          # Stort Soverom 3 dør
    pb.door(SOV3_X, 1110, 82, "v_down_right", wall_t=12)     # Stort Soverom 4 dør

    # =========================================================================
    # 5. EXTERIOR WINDOWS & BALCONY DOORS (100 % MATCHING 4-DELING ØST!)
    # =========================================================================
    pb.window_v(wo / 2, 126, 246, wo)                        # Vest nord-flanke (Trapp 120×140 — 100 % fri!)
    pb.window_v(wo / 2, 300, 410, wo)                        # Bad/Vask 2.etg vestvindu (frosted/høyt, over NV-platting!)
    pb.window_v(wo / 2, 1224, 1344, wo)                      # Vest sør-flanke (Sørstue — speilet!)
    for wy_w in [wy1 + 79, wy1 + 245, wy1 + 411]:
        pb.window_v(-wd + wo / 2, wy_w, wy_w + 120, wo)
    pb.window_h(-210, -90, wy1 + wo / 2, wo)                 # Vestfløy nordvindu (erstatter NV-balkongdør!)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)
    pb.window_h(85, 205, tl - wo / 2, wo)
    pb.double_terrace_door_h(rx, tl - wo / 2, 160, wall_t=wo, swing_down=False)
    pb.window_h(661, 781, tl - wo / 2, wo)
    # East Wall 2.etg: EXACT 4 EQUAL SYMMETRICAL AXES (4× 120×140)!
    for y_e in [140, 497, 853, 1210]:
        pb.window_v(W_MAIN - wo / 2, y_e, y_e + 120, wo)

    # =========================================================================
    # 6. STAIR, BAD/VASK VEST, BEHOLDT 2020-KJØKKEN & FURNITURE
    # =========================================================================
    pb.stairs_u(27, 27, 212, 212, floor=2)
    pb.rect(239, 136, 66, 108, fill="#fef3c7", stroke="#d97706", sw=1.8)
    pb.rect(60, 126, 265, 120, fill="#38bdf8", stroke="#0284c7", sw=1.8, dash="8,4", opacity=0.20)
    pb.text(192, 46, "OPP LOFT (Løsning A)", size=8.6, weight="800", fill="#c2410c")

    # Bad/Vask 2.etg VEST (6,5 m² — arkitektens plassering rett over 1F kott / U.11 teknisk!)
    pb.rect(28, 266, 92, 92, fill="#dbeafe", stroke="#0284c7", sw=1.6, rx=4)   # Dusj 90×90 NV
    pb.line(28, 266, 120, 358, stroke="#60a5fa", sw=1.1)
    pb.line(120, 266, 28, 358, stroke="#60a5fa", sw=1.1)
    pb.rect(134, 266, 44, 54, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)  # WC (rett ved trapp/sjakt!)
    pb.washer_dryer(194, 266, count=1, vertical=False)                         # V/T-søyle!
    pb.rect(28, 434, 165, 48, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)  # Dobbelservant 1,65 m sørvegg
    pb.rect(48, 442, 44, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(128, 442, 44, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)

    # Hovedsoverom (15,4 m² — 100 % hel nordvegg uten kottdør!)
    pb.double_bed(635, 52, w=180, h=200, head="top")
    pb.wardrobe(482, 34, 56, 235, "PAX 2,3m")

    # 2.06 (11,8 m²): ETAPPE 1 = EKSISTERENDE 2020 SIGDAL-KJØKKEN URØRT! -> ETAPPE 2 = SOVEROM 2!
    pb.rect(442, 444, 394, 56, fill="#dcfce7", stroke="#15803d", sw=1.7, dash="6,3", rx=3)
    pb.rect(442, 658, 394, 56, fill="#dcfce7", stroke="#15803d", sw=1.7, dash="6,3", rx=3)
    pb.text(638, 476, "2020 Sigdal benk nord (BEHOLDES URØRT i Etappe 1!)", size=7.6, weight="800", fill="#166534")
    pb.text(638, 690, "2020 Sigdal benk sør → flyttes rett ned i 1F i Etappe 2!", size=7.6, weight="800", fill="#166534")

    # Stort Soverom 3 (14,6 m² — dobbeltseng + skrivepult + stort skap!)
    pb.double_bed(632, 855, w=200, h=160, head="right")
    pb.rect(648, 742, 175, 48, fill="#ffffff", stroke="#64748b", sw=1.4, rx=3)
    pb.text(735, 770, "Skrivepult", size=9.6, weight="600", fill="#475569")
    pb.wardrobe(444, 865, 56, 200, "PAX 2,0m")

    # Stort Soverom 4 (11,5 m² — hjørnesoverom SØ m/ øst- og sørvindu!)
    pb.single_bed(636, 1320, w=200, h=110, head="right")
    pb.rect(648, 1106, 175, 50, fill="#ffffff", stroke="#64748b", sw=1.4, rx=3)
    pb.text(735, 1136, "Skrivepult", size=10.0, weight="600", fill="#475569")
    pb.wardrobe(SOV3_X + 12, 1235, 56, 195, "PAX 2,0m")

    # UNMOVED EXISTING 1947 CHIMNEY (EXACT SAME X=135..230, Y=735..790 -> 100 % on SOUTH roof slope of cross-gable!)
    pb.rect(CHIM_X, CHIM_Y, CHIM_W, CHIM_H, fill="#b45309", stroke="#78350f", sw=2.8)
    pb.rect(CHIM_X + 12, CHIM_Y + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.rect(CHIM_X + 54, CHIM_Y + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.text(CHIM_X + CHIM_W / 2, CHIM_Y - 12, "UFLYTTET 1947-PIPE", size=9.2, weight="900", fill="#9a3412")
    pb.text(CHIM_X + CHIM_W / 2, CHIM_Y + CHIM_H + 16, "(syd-tak vestfløy • stålmøne!)", size=8.4, weight="700", fill="#9a3412")

    # Grand Vestfløy 2.etg furniture (Bibliotek / Hagestue / Hobbyrom ~28 m²!)
    pb.dining_table(-200, 665, 220, 96, seats=8)
    pb.wardrobe(24, 502, 240, 34, "Bokhylle / Hobby-skap 2,4 m")
    pb.rect(-230, 880, 76, 76, fill="#ffffff", stroke="#475569", sw=1.6, rx=8)
    pb.rect(-118, 922, 76, 76, fill="#ffffff", stroke="#475569", sw=1.6, rx=8)

    # Sørstue / TV-stue 2.etg (~22 m² — rett ut til 9,0 m² Syd-veranda!)
    pb.tv_bench(38, 1048, 192, 36)
    pb.rect(52, 1320, 250, 78, fill="#ffffff", stroke="#475569", sw=1.9, rx=6)
    pb.rect(52, 1232, 76, 166, fill="#ffffff", stroke="#475569", sw=1.9, rx=6)
    pb.coffee_table(150, 1244, 118, 56)

    # =========================================================================
    # 7. OVERLAYS & ROOM LABELS
    # =========================================================================
    draw_existing_1947_overlay(pb, floor=2)
    draw_roof_overlay(pb, show_north_loft=True)

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(158, 392, "Bad / Vask 2.etg", size=11.0, weight="800", fill="#0369a1")
    pb.text(158, 408, "6,5 m² (arkitekt-plass!)", size=8.6, weight="700", fill="#0284c7")
    pb.room_label(390, 116, "Hall", "4,4 m²")
    pb.room_label(692, 326, "Hovedsoverom", "15,4 m²")
    pb.text(638, 568, "ETAPPE 1: 2020-KJØKKEN (URØRT!)", size=10.6, weight="900", fill="#166534")
    pb.text(638, 586, "→ Etappe 2: Soverom 2 (11,8 m²)", size=9.6, weight="800", fill="#15803d")
    pb.room_label(570, 916, "Soverom 3", "14,6 m²")
    pb.room_label(720, 1230, "Soverom 4", "11,5 m²")
    pb.text(-80, 566, "VESTFLØY / HAGESTUE", size=14.0, weight="800", fill="#059669")
    pb.text(-80, 586, "Hobby / Spiseplass ~28,0 m²", size=11.0, weight="700", fill="#047857")
    pb.text(-80, 604, "(~50 m² stueplass totalt i 2.etg!)", size=8.8, weight="600", fill="#047857")
    pb.text(192, 1138, "SØRSTUE / TV ~22,0 m²", size=14.5, weight="800", fill="#854d0e")
    pb.text(192, 1158, "(rett ut på 9,0 m² Syd-veranda m/ hvitt tre-rekkverk)", size=8.8, weight="700", fill="#92400e")

    # =========================================================================
    # 8. DIMENSIONS
    # =========================================================================
    pb.dim_h(0, W_MAIN, -415, "8,66 m hovedkropp (6×3 m ALT 4 sentrert på X=4,33 → kottdør fra Hall!)", bold=True)
    pb.dim_h(-wd, 0, -415, "3,00 m vestfløy", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 48, "3,90 m (9,0 m² Syd-veranda • 2 søyler • tre-rekkverk)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "4,30 m nord (fri)", color="#64748b", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "6,10 m vestfløy 2.etg", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "4,30 m sør", color="#0284c7", bold=True)
    pb.dim_v(960, wo, HS_Y, "4,14 m (Hovedsov)", text_offset=22)
    pb.dim_v(960, HS_Y, BAD2_Y, "2,90 m (2020-Kjøk→Sov2)", text_offset=22)
    pb.dim_v(960, BAD2_Y, SOV2_Y, "3,60 m (Sov 3)", text_offset=22)
    pb.dim_v(960, SOV2_Y, tl - wo, "3,64 m (Sov 4)", text_offset=22)
    pb.dim_v(1045, 0, tl, "14,70 m (4 fulle soverom øst + Bad/Vask vest!)", bold=True, text_offset=22)
    pb.dim_v(sv_x + sv_w + 42, tl, tl + sv_d, "2,30 m", color="#059669", text_offset=20)


def main():
    W, H = 3560, 2760
    pb1 = PlanBuilder(ox=580, oy=710)
    pb2 = PlanBuilder(ox=2320, oy=710)
    draw_stor_floor1(pb1)
    draw_stor_floor2(pb2)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.55"/>',
        # Header banner
        f'<rect x="0" y="0" width="{W}" height="148" fill="#0f172a"/>',
        f'<rect x="0" y="140" width="{W}" height="8" fill="#059669"/>',
        f'<text x="64" y="62" font-size="42" font-weight="800" fill="#ffffff">{esc("MYRTEVEIEN 6 — STOR VARIANT REV 2 (14,70 × 8,66 m + 6,10 m VEST • FULL KJELLER SØR & NORD)")}</text>',
        f'<text x="64" y="110" font-size="22" font-weight="500" fill="#cbd5e1">{esc("Mor + Magnus Rev 2 (~281 m² BRA): Vinkelkjøkken + Ø–V bakeøy • Bad 2F vest • Urørt 2020-kjøkken 2F → Sov 2 • Møne X=4,33 (kottdør Hall!) • Helhetlig tre-rekkverk")}</text>',
        # North arrow
        f'<g transform="translate({W - 125}, 74)">'
        '<circle cx="0" cy="0" r="42" fill="#1e293b" stroke="#94a3b8" stroke-width="2.2"/>'
        '<polygon points="0,-26 12,15 0,6 -12,15" fill="#ffffff"/>'
        '<text x="0" y="32" font-size="15" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        # Floor section headings (cleanly 100 px ABOVE top dimension lines at y=315!)
        f'<text x="900" y="216" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("1. ETASJE (~146 m²) — Hel garderobe Vindfang • Vinkelkjøkken + Ø–V koldtbord-øy • Fri Sør-spisestue • Full kjeller Sør/Nord")}</text>',
        f'<text x="2660" y="216" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("2. ETASJE (~135 m² + 17 m² Kott) — Kottdør Hall (X=4,33) • Bad/Vask VEST (6,5 m²) • Urørt 2020-kjøkken → 4 Sov øst!")}</text>',
        # Vertical divider between 1. etg and 2. etg
        f'<line x1="1760" y1="240" x2="1760" y2="{H - 175}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    # Footer Legend & Liten vs. Stor Comparison Bar
    fy = H - 150
    svg.append(f'<rect x="64" y="{fy}" width="{W - 128}" height="118" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.2" rx="12"/>')
    svg.append(f'<line x1="100" y1="{fy + 38}" x2="165" y2="{fy + 38}" stroke="#ea580c" stroke-width="3.2" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="178" y="{fy + 45}" font-size="18" font-weight="800" fill="#c2410c">{esc("Eksist. 1947-vegger (11,66 m) + 100 % uflyttet 1947-pipe (X=1,35..2,30 • Y=7,35..7,90 syd-tak vestfløy)")}</text>')
    svg.append(f'<line x1="1020" y1="{fy + 38}" x2="1085" y2="{fy + 38}" stroke="#0284c7" stroke-width="3.2" stroke-dasharray="10,5"/>')
    svg.append(f'<text x="1098" y="{fy + 45}" font-size="18" font-weight="800" fill="#0369a1">{esc("Tak 32,7° hovedmøne 8,88 m • Maksimert vest-tverrgavl 36,8° møne 8,38 m (kun -50 cm!) • gradrenner X=3,55 m")}</text>')
    svg.append(f'<line x1="2300" y1="{fy + 38}" x2="2365" y2="{fy + 38}" stroke="#7c3aed" stroke-width="3.2" stroke-dasharray="7,4"/>')
    svg.append(f'<text x="2378" y="{fy + 45}" font-size="18" font-weight="800" fill="#6d28d9">{esc("Innfelt ståldrager (X=0 & X=4,33) + 0-stolper Syd-veranda")}</text>')
    svg.append(
        f'<text x="100" y="{fy + 88}" font-size="18" font-weight="700" fill="#1e293b">'
        f'{esc("STOR REV 2:  Full kjeller Nord (ALT 4) + Sør (U.13 21,6 m² m/ M11 dør SØ)  •  Vinkelkjøkken + 220×120 Ø–V øy (0 skap i sør-tilbygg!)  •  Bad/Vask 2F VEST + urørt 2020-kjøkken i 2.06 → 5 soverom totalt!")}'
        f'</text>'
    )
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "plan_stor_variant_1etg_2etg.svg")
    out_png = os.path.join(OUT_DIR, "plan_stor_variant_1etg_2etg.png")
    out_pdf = os.path.join(OUT_DIR, "plan_stor_variant_1etg_2etg.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2600"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print("Generated:", out_svg, out_png, out_pdf)


if __name__ == "__main__":
    main()
