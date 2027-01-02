#!/usr/bin/env python3
"""
Generate clean, clutter-free architectural floor plans (1. etasje + 2. etasje side-by-side) for:
  MYRTEVEIEN 6 — STOR VARIANT REV 3 (14,70 × 8,66 m + 6,10 m VESTFLØY • FULL KJELLER SØR & NORD):
    - VERIFISERT PIPE & TAK: Uflyttet laser-oppmålt 1947-pipe (X=135..230, Y=717..772 cm med +15 cm utv. nord-isol.)
      + Vestfløy 6,10 m plassert på Y=405..1015 cm (flukter eksist. 1947 vest-kjellermur, møne Y=710 cm, 36,8° Z=8,38 m):
        -> Pipa ligger 100 % på SYD-TAKET av vestfløyen: +7 cm klar sør for vest-mønet OG +46 cm klar nord for sør-gradrennen!
    - ALLTID 2 HVITE SØYLER UNDER SYD-VERANDA (3,90 × 2,30 m = 9,0 m² — aldri 0-stolper utkraging!)
    - 1. ETASJE (~146 m²):
        * 100 % UBRUTT LYSLINJE Nord -> Sør (M11 + 54 cm helglass -> 140 portal -> 135 cm dobbel fransk dør m/ FROSTET GLASS -> M20×23 Syd!)
        * Kott vest i gang = Vaskerom 1F (~4,0 m²) | Privat Hall (9,4 m²) m/ plass til kommode & sittebenk | Vindfang nord (hel vestvegg = gjestegarderobe!)
        * L-kjøkken fra ALT 4-konsolideringen (100 % gjenbruk 2020 Sigdal Scala 14/14 deler!) + spisebord på kjøkkenet/mot øst-sør (som arkitekten!)
        * Walk-in Spiskammer (3,4 m²) med diskret dør RETT MOT VEST vis-à-vis pipa (minst oppmerksomhet!)
        * Ny 32 mm PE100 vannledning SV -> Grop U.08 SV -> U.11 Teknisk + 2×Ø110 sør
    - 2. ETASJE (~135 m² + 17 m² Kott):
        * Bad 2. etg (6,5 m²) MOT VEST (arkitektens plass, rett over 1F Vaskerom / U.11 teknisk!)
        * Eksisterende 2020-kjøkken i 2.06 (11,8 m²) BEHOLDES URØRT i Etappe 1 -> Soverom 2 i Etappe 2 (4 fulle soverom øst!)
        * SKIKKELIGE VEGGER & LUKKBARE DØRER på vest/sør (ikke 50 m² åpent hav!):
          - Lukkbar Vest-Hagestue / Bibliotek / Hobbyrom (~18,5 m²) med egen dør fra sentral 115 cm gang!
          - Lukkbar TV-stue / Sørstue (~22,0 m²) med egen dør fra gang + utgang 9,0 m² Syd-veranda!
        * Kott/Loft Nord vist med kottdør fra Hall 2. etg (se egen Studie A for sentrert vs. øst!)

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

# EXACT STOR VARIANT REV 4 GEOMETRY (cm, origin = NW outer corner of insulated 1947 main house)
TOTAL_L = 1470          # 4,25 nord | 5,40 vestfløy | 5,05 sør = 14,70 m (+3,04 m sør over full U.13 kjeller!)
W_MAIN = 866
WALL_OUT = 21
RIDGE_X = 433
CX_WALL = 426.5         # 150 mm existing load-bearing center wall (X=419..434)
EX_252 = 252
EX_470 = 470
EX_Y435 = 435
EX_Y725 = 725

# 5,40 × 3,00 m West Cross-Gable Wing (Y=425..965, WMID=695):
#   - Flushes 100 % with existing 1947 U.10 north cellar wall (Y=425) -> ZERO north demolition + full 2F bath window!
#   - Shortened -75 cm on south end so ridge (Y=695) clears laser-verified 1947 chimney (Y=702..757) by +7 cm!
#   - Full 95×55 chimney (Løp 1 + Løp 2 + 17 cm tilluft øst REUSED!) gets +26,4 cm perp (+43,6 cm Ø-V) to south valley!
WEST_Y1 = 425
WEST_Y2 = 965
WEST_D = 300
WMID = 695.0

# Maximized 40,2° cross-gable ridge (+8,38 m = -50 cm below +8,88 m main ridge)
X_VALLEY_TOP = 355.1
OV_MAIN = 60
OV_WING_Y = 47

# EXACT LASER-MEASURED UNMOVED 1947 CHIMNEY (0 mm deviation from basement laser survey: X=135..230, Y=702..757 cm!)
# 2 flues (west/mid) + 17 cm tilluft channel (east X=213..230) — ALL 3 CHANNELS REUSED!
CHIM_X, CHIM_Y, CHIM_W, CHIM_H = 135, 702, 95, 55


def draw_circle(pb: PlanBuilder, cx, cy, r, fill="none", stroke="#0284c7", sw=1.4, dash="5,4"):
    px, py = pb.p(cx, cy)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')


def draw_existing_1947_overlay(pb: PlanBuilder, floor=1):
    """Draw original 1947 11,66 × 8,66 m footprint + preserved load-bearing walls cleanly (orange dashed)."""
    col = "#ea580c"
    pb.line(21, 1166, 845, 1166, stroke=col, sw=2.0, dash="10,6", opacity=0.65)
    pb.text(440 if floor == 2 else 300, 1155, "1947 sørvegg (11,66) ↓ +3,04 m", size=8.0, weight="800", fill="#c2410c")

    # Original 1947 structural walls in north/center (REUSED 100 %!)
    for x1, y1, x2, y2 in [
        (21, 435, 845, 435),
        (230, 725, 845, 725),
        (470, 21, 470, 435),
        (427, 435, 427, 725),
        (252, 21, 252, 435),
    ]:
        pb.line(x1, y1, x2, y2, stroke=col, sw=1.8, dash="9,5", opacity=0.58)

    if floor == 1:
        # Existing 2,32 m west cellar wall outline (shows 2,40 m alt vs. 3,00 m!)
        pb.line(-240, 425, -240, 819, stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.55)
        pb.text(-236, 444, "Eksist. 2,32 m kjellermur", size=7.2, weight="700", fill="#0369a1", anchor="start")

    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 4.5, ry_c - 4.5, 9, 9, fill="#dc2626", stroke="#7f1d1d", sw=1.0)


def draw_roof_overlay(pb: PlanBuilder, show_north_loft=False):
    """Blue dashed roof contour + main 32,7° ridge + 40,2° cross-gable ridge at Y=695 (CLEAR of laser pipe Y=702..757!)."""
    ov, ovy = OV_MAIN, OV_WING_Y
    roof_pts = [
        (-ov, -ov), (W_MAIN + ov, -ov), (W_MAIN + ov, TOTAL_L + ov), (-ov, TOTAL_L + ov),
        (-ov, WEST_Y2 + ovy), (-WEST_D - ov, WEST_Y2 + ovy),
        (-WEST_D - ov, WEST_Y1 - ovy), (-ov, WEST_Y1 - ovy),
    ]
    pb.poly(roof_pts, fill="none", stroke="#0284c7", sw=1.8, dash="12,6", opacity=0.72)
    pb.line(RIDGE_X, -ov, RIDGE_X, TOTAL_L + ov, stroke="#0284c7", sw=2.0, dash="14,6", opacity=0.72)
    # Cross-gable ridge at WMID=695 (+7 cm NORTH of laser 1947 chimney Y=702..757!)
    pb.line(-WEST_D - ov, WMID, X_VALLEY_TOP, WMID, stroke="#0284c7", sw=2.2, dash="12,6", opacity=0.88)
    pb.line(-ov, WEST_Y1 - ovy, X_VALLEY_TOP, WMID, stroke="#0284c7", sw=1.8, dash="8,5", opacity=0.82)
    pb.line(-ov, WEST_Y2 + ovy, X_VALLEY_TOP, WMID, stroke="#0284c7", sw=1.8, dash="8,5", opacity=0.82)
    pb.text(-160, WMID - 12, "Møne vest Y=6,95 (8,38 m • +7 cm klar pipe!)", size=8.4, weight="800", fill="#0369a1")
    pb.text(286, WMID - 12, "Gradrenne +26,4 cm", size=7.8, weight="800", fill="#0369a1")
    # ALT 4 north addition roof — LÅST MOT ØST (X=2,66..8,66 • 6,00 × 3,30 m • maks portrom & bøk-margin!)
    pb.rect(266 - 22, -330 - 30, (W_MAIN + 22) - (266 - 22), 360, fill="none", stroke="#0284c7", sw=1.8, dash="10,5", opacity=0.80)
    pb.line(566.0, -360, 566.0, 0, stroke="#0284c7", sw=2.0, dash="10,5", opacity=0.85)
    if not show_north_loft:
        pb.text(566.0, -372, "LÅST ALT 4 Nord mot øst (6,00 × 3,30 m • møne X=5,66 • maks portrom & bøk-margin!)", size=8.4, weight="800", fill="#0369a1")


def draw_alt4_north_1etg(pb: PlanBuilder):
    """LÅST ALT 4 6,00 × 3,30 m utv. MOT ØST (X=266..866): 1,80 m portal + Vindfang (UTEN vestvindu -> gjestegarderobe!) + ~6,2 m² Groventré."""
    ann_t = 22
    NX1, NX2, NMID = 266, W_MAIN, 526
    # 1) Open Portal (west: X=266..526)
    pb.rect(NX1, -330, NMID - NX1, 180, fill="#f1f5f9", stroke="#334155", sw=2.2)
    pb.rect(NX1 + 6, -324, 16, 16, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(NX1 + 18, -298, 54, 96, fill="#ffffff", stroke="#0284c7", sw=1.3, rx=8)
    pb.text(NX1 + 45, -248, "Vogn", size=8.2, weight="800", fill="#0369a1", rotate=-90)
    draw_circle(pb, 420, -240, 70, fill="none", stroke="#0284c7", sw=1.2, dash="5,4")
    pb.text(420, -236, "Ø 1,50 m", size=9.0, weight="800", fill="#0284c7")
    pb.text(396, -312, "HOVEDPORTAL (2,60 × 1,80 m)", size=8.2, weight="800", fill="#0369a1")

    # 2) Warm Vindfang (NO west window -> hel vestvegg for gjestegarderobe & benk!)
    pb.rect(NX1, -150, NMID - NX1, 150, fill="#334155", stroke="#0f172a", sw=2.4)
    pb.rect(NX1 + ann_t, -128, (NMID - NX1) - ann_t - 12, 128, fill="#ffedd5", stroke="none")
    pb.rect(345, -2, 125, 25, fill="#ffedd5", stroke="none")
    pb.rect(NX1 + ann_t + 2, -124, 48, 120, fill="#ffffff", stroke="#d97706", sw=1.7, rx=3)
    pb.text(NX1 + ann_t + 26, -64, "Gjestegard./Benk", size=7.1, weight="800", fill="#92400e", rotate=-90)
    # Main M11 door (east-swing) + 54 cm full-glass sidelight WEST aligned on Lyslinje!
    pb.door(496, -139, 96, "h_left_up", wall_t=ann_t)
    pb.rect(346, -150, 54, ann_t, fill="#bae6fd", stroke="#0284c7", sw=1.6)
    pb.text(422, -68, "VINDFANG", size=9.4, weight="800", fill="#c2410c")
    pb.text(422, -53, "(hel vegg vest)", size=7.5, weight="700", fill="#9a3412")

    # 3) East: Groventré (~6,2 m²) + Flat Z=0,00 east entrance + basement stair (flukter østvegg X=8,66!)
    pb.rect(NMID, -330, NX2 - NMID, 330, fill="#334155", stroke="#0f172a", sw=2.5)
    pb.rect(NMID + 16, -308, (NX2 - NMID) - 38, 94, fill="#e2e8f0", stroke="none")
    pb.rect(756, -308, 88, 94, fill="#dbeafe", stroke="none")
    pb.rect(756, -214, 88, 50, fill="#e0f2fe", stroke="none")
    pb.rect(NMID + 16, -208, 206, 208, fill="#dcfce7", stroke="none")
    pb.rect(748, -164, 96, 164, fill="#dcfce7", stroke="none")
    pb.rect(NMID, -216, 230, 12, fill="#334155", stroke="#0f172a", sw=1.4)
    pb.rect(746, -216, 10, 54, fill="#334155", stroke="#0f172a", sw=1.4)
    pb.rect(746, -168, 100, 12, fill="#334155", stroke="#0f172a", sw=1.4)
    pb.basement_stairs_h(NMID + 16, -306, 208, 88)
    pb.text(648, -260, "10 trinn ned (Ø→V)", size=7.6, weight="800", fill="#334155")
    pb.text(800, -266, "Z=0,00", size=7.8, weight="800", fill="#15803d")
    pb.line(756, -189, 844, -189, stroke="#0284c7", sw=1.4)
    pb.text(800, -195, "2 trinn↑", size=7.2, weight="800", fill="#0369a1")
    pb.window_h(620, 740, -330 + ann_t / 2, ann_t)
    pb.window_v(NX2 - ann_t / 2, -135, -75, ann_t)
    pb.door(NX2 - ann_t / 2, -210, 100, "v_up_right", wall_t=ann_t)
    pb.door(758, -162, 80, "h_right_down", wall_t=12)
    pb.rect(NMID - 8, -118, 16, 86, fill="#ffffff", stroke="#059669", sw=1.5)
    pb.line(NMID, -118, NMID, -32, stroke="#059669", sw=2.6, dash="6,3")
    pb.rect(NMID + 22, -200, 192, 52, fill="#ffffff", stroke="#059669", sw=1.5, rx=3)
    pb.text(NMID + 118, -170, "Benk / Tørkeskap", size=7.6, weight="800", fill="#047857")
    pb.rect(NMID + 22, -40, 280, 34, fill="#ffffff", stroke="#475569", sw=1.4, rx=3)
    pb.text(NMID + 162, -19, "Knagg-/hyllevegg (2,8 m)", size=7.6, weight="700", fill="#334155")
    pb.text(648, -104, "GROVENTRÉ", size=10.5, weight="800", fill="#047857")
    pb.text(648, -88, "~6,2 m² (full kjeller!)", size=8.2, weight="700", fill="#059669")
    pb.rect(NX2, -310, 95, 110, fill="#f0fdf4", stroke="#15803d", sw=1.5, dash="5,4")
    pb.text(NX2 + 48, -258, "Flat Z=0,00", size=7.8, weight="800", fill="#15803d")
    pb.text(NX2 + 48, -244, "M11 dør øst", size=7.4, weight="700", fill="#047857")


def draw_stor_floor1(pb: PlanBuilder):
    tl, wo, rx, cw = TOTAL_L, WALL_OUT, RIDGE_X, CX_WALL
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    SLUSE_Y = 140
    STAIR_Y = 258
    WC_X2 = 604
    BAD_X = 604
    BAD_ALCOVE_Y = 245
    SOV_NORTH_Y = 365
    # Walk-in Spiskammer (Y=725..845, X=434..620? Wait: door faces WEST vis-a-vis chimney at X=427 -> X=434..615!)
    # Wait: Check ALT 4 kitchen! In ALT 4, Kitchen North wall is Y=725..735, East wall is X=845!
    # Put Walk-in Spiskammer in NW of kitchen (X=434..585, Y=725..870 -> door faces WEST at X=427, vis-a-vis pipe Y=717..772!)
    # NO! Wait: if Spiskammer is X=434..585, Y=725..855 (151 × 130 = 2,0 m²) OR X=434..565, Y=725..945 (131 × 220 = 2,9 m²):
    #   - Door on WEST wall X=427 facing chimney (Y=755..835 — discreet, zero attention from dining/kitchen!)
    #   - Leaves the ENTIRE East kitchen wall Y=725..1145 (420 cm!) + North wall X=565..845 (280 cm!) 100 % open for ALT 4 L-kitchen!
    #   - AND leaves Y=1145..1449 (3,04 m south!) for a bright KITCHEN DINING TABLE (like the architect's plan!)!
    SP_X2 = 565
    SP_Y2 = 945

    # =========================================================================
    # 1. OUTDOOR TERRACES (2-POST SOUTH VERANDA LOCKED!)
    # =========================================================================
    WEST_SLATE = 145
    pb.rect(-wd - WEST_SLATE, 0, WEST_SLATE, tl + 310, fill="#e2e8f0", stroke="#64748b", sw=1.5)
    pb.text(-wd - WEST_SLATE / 2, WMID, "Skiferplatting vest (1,45 m)", size=10.0, weight="800", fill="#475569", rotate=-90)

    pb.rect(-wd, 0, wd, wy1, fill="#e2e8f0", stroke="#64748b", sw=1.5)
    pb.text(-wd / 2, wy1 / 2 - 8, "SKIFERPLATTING NV", size=11.0, weight="800", fill="#475569")
    pb.text(-wd / 2, wy1 / 2 + 10, "(3,00 × 4,25 m = 12,8 m²)", size=9.2, weight="600", fill="#64748b")

    terrace_pts = [(-wd, wy2), (0, wy2), (0, tl), (W_MAIN, tl), (W_MAIN, tl + 310), (-wd, tl + 310)]
    pb.poly(terrace_pts, fill="#e2e8f0", stroke="#64748b", sw=1.5)
    pb.text(-wd / 2, tl - 42, "Lun solkrok SV (15,2 m²)", size=10.8, weight="800", fill="#334155")
    pb.rect(-255, wy2 + 46, 190, 68, fill="#ffffff", stroke="#475569", sw=1.3, rx=6, opacity=0.90)
    pb.rect(-208, wy2 + 134, 108, 48, fill="#ffffff", stroke="#475569", sw=1.2, rx=4, opacity=0.90)

    # LOCKED 2-POST South Veranda overhead (X=238..628, Y=1470..1700 — ALWAYS 2 POSTS!)
    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="none", stroke="#059669", sw=2.0, dash="8,5")
    pb.rect(sv_x + 4, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 18, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.text(rx, tl + 115, "9,0 m² Syd-veranda 2.etg (ALLTID 2 søyler!)", size=10.8, weight="800", fill="#047857")
    pb.text(rx, tl + 134, "(likt rekkverk som NV — se Studie B!)", size=9.2, weight="700", fill="#059669")
    pb.text(rx, tl + 270, "SKIFERTERRASSE SØR — Full kjeller U.13 (21,6 m²) under sør-tilbygget!", size=12.0, weight="800", fill="#334155")
    pb.rect(672, tl + 88, 174, 54, fill="#ffffff", stroke="#334155", sw=1.5, rx=4)
    pb.text(759, tl + 120, "Grill / Utekjøkken", size=9.0, weight="700", fill="#475569")

    # SØ M11 cellar door callout
    pb.rect(W_MAIN + 10, tl - 110, 120, 68, fill="#f0fdf4", stroke="#15803d", sw=1.5, dash="5,4", rx=4)
    pb.text(W_MAIN + 70, tl - 82, "KJELLERDØR SØ", size=7.8, weight="800", fill="#15803d")
    pb.text(W_MAIN + 70, tl - 68, "M11 ned i U.13", size=7.4, weight="700", fill="#047857")
    pb.text(W_MAIN + 70, tl - 55, "(2. nedgang kjeller!)", size=6.8, weight="700", fill="#047857")

    # =========================================================================
    # 2. ALT 4 NORTH ADDITION
    # =========================================================================
    draw_alt4_north_1etg(pb)

    # =========================================================================
    # 3. OUTER SHELL (14,70 × 8,66 m + 6,10 × 3,00 m WEST WING AT Y=405..1015!)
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
    pb.rect(EX_252, SLUSE_Y, EX_470 - EX_252, EX_Y435 - SLUSE_Y, fill="#f8fafc", opacity=0.95) # Privat Hall 9,4 m²
    pb.rect(wo, STAIR_Y, EX_252 - wo, EX_Y435 - STAIR_Y, fill="#e0f2fe", opacity=0.88)         # NYTT VASKEROM 1F (4,0 m²!)
    pb.rect(EX_470, wo, WC_X2 - EX_470, SLUSE_Y - wo, fill="#eff6ff", opacity=0.92)            # WC 1,4 m²
    pb.rect(EX_470, SLUSE_Y, BAD_X - EX_470, BAD_ALCOVE_Y - SLUSE_Y, fill="#eff6ff", opacity=0.88)
    pb.rect(BAD_X, wo, (W_MAIN - wo) - BAD_X, SOV_NORTH_Y - wo, fill="#eff6ff", opacity=0.88)  # Bad 1F 9,2 m²
    pb.rect(EX_470, BAD_ALCOVE_Y, BAD_X - EX_470, EX_Y435 - BAD_ALCOVE_Y, fill="#f0fdf4", opacity=0.78)
    pb.rect(BAD_X, SOV_NORTH_Y, (W_MAIN - wo) - BAD_X, EX_Y435 - SOV_NORTH_Y, fill="#f0fdf4", opacity=0.76)
    pb.rect(cw + 7.5, EX_Y435, (W_MAIN - wo) - (cw + 7.5), EX_Y725 - EX_Y435, fill="#f0fdf4", opacity=0.76) # Sov/Kontor 14,4 m²
    pb.rect(cw + 7.5, EX_Y725, SP_X2 - (cw + 7.5), SP_Y2 - EX_Y725, fill="#fef3c7", opacity=0.82)           # Walk-in Spiskammer (dør vest!)
    pb.rect(SP_X2, EX_Y725, (W_MAIN - wo) - SP_X2, (tl - wo) - EX_Y725, fill="#fefce8", opacity=0.88)       # L-kjøkken + Spiseplass øst!
    pb.rect(cw + 7.5, SP_Y2, SP_X2 - (cw + 7.5), (tl - wo) - SP_Y2, fill="#fefce8", opacity=0.88)
    # Grand Veststue + Sørstue/Spisestue
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.92)
    pb.rect(wo, EX_Y435, (cw - 7.5) - wo, (tl - wo) - EX_Y435, fill="#fffbeb", opacity=0.88)

    # =========================================================================
    # 5. INTERIOR WALLS, STEEL BEAMS & DOORS (CLEAN CONSTRUCTION!)
    # =========================================================================
    pb.wall_v(EX_252, wo, EX_Y435, 12)
    pb.wall_h(wo, EX_252, STAIR_Y, 12)
    pb.wall_h(wo, cw, EX_Y435, 14, fill="#1e293b")
    pb.wall_h(cw, BAD_X, EX_Y435, 14, fill="#1e293b")
    pb.wall_v(EX_470, wo, BAD_ALCOVE_Y, 14, fill="#c2410c")
    pb.wall_v(EX_470, 355, EX_Y435, 14, fill="#1e293b")
    pb.wall_h(EX_252, WC_X2, SLUSE_Y, 14, fill="#c2410c")
    pb.wall_v(BAD_X, wo, SLUSE_Y, 12)
    pb.wall_h(EX_470, BAD_X, BAD_ALCOVE_Y, 12)
    pb.wall_v(BAD_X, BAD_ALCOVE_Y, EX_Y435, 12)
    pb.wall_h(BAD_X, W_MAIN - wo, SOV_NORTH_Y, 12)
    pb.wall_v(cw, EX_Y435, SP_Y2, 15, fill="#1e293b")      # Bærevegg X=4,27 fortsetter pent forbi Spiskammer (Y=435..945)!
    pb.wall_h(cw, W_MAIN - wo, EX_Y725, 14, fill="#1e293b")
    # Walk-in Spiskammer walls (X=427..565, Y=725..945 = 2,9 m² — DOOR FACING WEST VIS-A-VIS PIPE!)
    pb.wall_v(SP_X2, EX_Y725, SP_Y2, 12)
    pb.wall_h(cw, SP_X2, SP_Y2, 12)

    # Steel beams (clean purple dashed)
    pb.line(0, wy1, 0, wy2, stroke="#7c3aed", sw=2.2, dash="7,4")
    pb.text(14, 575, "Ståldrager X=0 (5,40 m)", size=8.0, weight="800", fill="#6d28d9", rotate=-90)
    pb.line(cw, SP_Y2, cw, tl - wo, stroke="#7c3aed", sw=2.2, dash="7,4")
    pb.text(cw + 14, 1110, "Mønedrager X=4,33", size=8.0, weight="800", fill="#6d28d9", rotate=-90)

    # 100 % UNBROKEN LYSLINJE NORD -> SØR (Amber/Cyan sightline axis — ZERO furniture blocking!)
    pb.line(340, -155, 340, tl + 65, stroke="#0ea5e9", sw=2.0, dash="12,6", opacity=0.72)
    pb.rect(256, 985, 168, 28, fill="#f0f9ff", stroke="#0284c7", sw=1.1, rx=4, opacity=0.94)
    pb.text(340, 1002, "LYSLINJE NORD → SØR", size=8.0, weight="900", fill="#0369a1")

    # Interior Doors
    pb.door(325, SLUSE_Y, 92, "h_right_down", wall_t=14)       # EI60 1F entrédør (m/ frostet glassfelt!)
    pb.door(EX_470, 42, 76, "v_down_left", wall_t=14)          # WC-dør
    pb.door(EX_252, 248, 82, "v_up_right", wall_t=12)          # Kjellertrapp-dør under trapp
    pb.door(EX_252, 355, 80, "v_down_left", wall_t=12)         # Dør inn til Vaskerom 1F (vest i gang!)
    pb.door(BAD_X, 348, 86, "v_up_right", wall_t=12)           # Bad 1F dør
    pb.door(502, EX_Y435, 86, "h_right_down", wall_t=14)       # Sov/Kontor 1F dør
    pb.door(cw, 785, 78, "v_down_right", wall_t=15)            # DISKRET Spiskammer-dør RETT MOT VEST (vis-à-vis pipa!)
    # 135 cm double French glass door w/ FROSTET GLASS (centered on Lyslinje X=340!)
    pb.double_terrace_door_h(340, EX_Y435, 134, wall_t=14, swing_down=True)
    pb.text(340, 425, "135 fransk dør (frostet glass)", size=7.2, weight="800", fill="#0369a1")

    # =========================================================================
    # 6. EXTERIOR WINDOWS & DOORS (SYMMETRIC 4-DELING ØST + M20×23 SYD!)
    # =========================================================================
    pb.window_v(wo / 2, 126, 246, wo)                          # Vest nord-flanke (Trapp)
    pb.window_v(wo / 2, 1224, 1344, wo)                        # Vest sør-flanke
    # West Wing (Y=425..965, WMID=695): 45|120|25|160|25|120|45 = 540 cm!
    pb.window_v(-wd + wo / 2, wy1 + 45, wy1 + 165, wo)
    pb.window_v(-wd + wo / 2, wy1 + 375, wy1 + 495, wo)
    dy1, dy2 = WMID - 80, WMID + 80
    pb.rect(-wd, dy1, wo, 160, fill="#ffffff", stroke="#334155", sw=2.0)
    pb.line(-wd + wo / 2, dy1, -wd + wo / 2, dy2, stroke="#0284c7", sw=3.0)
    pb.line(-wd, dy1, -wd - 76, dy1, stroke="#334155", sw=2.2)
    pb.line(-wd, dy2, -wd - 76, dy2, stroke="#334155", sw=2.2)
    pb.window_h(-210, -90, wy1 + wo / 2, wo)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)
    # South Gable (Y=1470): 120 + M20 (200 cm!) centered door (reaches Lyslinje X=333..533!) + 120
    pb.window_h(85, 205, tl - wo / 2, wo)
    pb.double_terrace_door_h(rx, tl - wo / 2, 200, wall_t=wo, swing_down=True)
    pb.window_h(661, 781, tl - wo / 2, wo)
    # East Wall: 4 EQUAL SYMMETRICAL AXES (140, 497, 853, 1210)
    for y_e in [140, 497, 853, 1210]:
        pb.window_v(W_MAIN - wo / 2, y_e, y_e + 120, wo)

    # =========================================================================
    # 7. STAIR, VASKEROM 1F, PRIVAT HALL (KOMMODE + BENK) & BAD 1F
    # =========================================================================
    pb.stairs_u(27, 27, 212, 218, floor=1)
    # Vaskerom 1F (~4,0 m² in west closet X=21..252, Y=258..435): V+T + utslagsvask + skap!
    pb.washer_dryer(30, 266, count=2, vertical=False)
    pb.rect(162, 266, 80, 56, fill="#ffffff", stroke="#0284c7", sw=1.4, rx=3)
    pb.text(202, 297, "Vask/Benk", size=7.2, weight="800", fill="#0369a1")
    pb.rect(30, 388, 175, 38, fill="#ffffff", stroke="#475569", sw=1.3, rx=2)
    pb.text(117, 411, "Skittentøy / Skap", size=7.2, weight="700", fill="#334155")
    # Privat Hall (9,4 m²): Kommode & Sittebenk along west wall (X=258..300) + 150 cm turning circle!
    pb.rect(260, 152, 40, 125, fill="#ffffff", stroke="#0f172a", sw=1.4, rx=3)
    pb.text(280, 214, "Kommode / Benk", size=7.0, weight="800", fill="#334155", rotate=-90)
    draw_circle(pb, 365, 290, 68, fill="none", stroke="#0284c7", sw=1.1, dash="5,4")

    # WC & Bad 1F
    pb.rect(550, 34, 42, 54, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)
    pb.rect(482, 34, 42, 30, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=4)
    pb.rect(752, 32, 82, 175, fill="#dbeafe", stroke="#0284c7", sw=1.6, rx=14)
    pb.text(793, 122, "Badekar", size=8.6, weight="700", fill="#0369a1", rotate=-90)
    pb.rect(484, 152, 108, 86, fill="#dbeafe", stroke="#0284c7", sw=1.5, rx=4)
    pb.line(484, 152, 592, 238, stroke="#60a5fa", sw=1.0)
    pb.line(592, 152, 484, 238, stroke="#60a5fa", sw=1.0)
    pb.rect(650, 306, 175, 48, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)
    pb.rect(620, 34, 44, 54, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)

    # Sov / Kontor 1F (14,4 m²)
    pb.double_bed(618, 494, w=200, h=180, head="right")
    pb.wardrobe(444, 482, 56, 224, "PAX 2,2m")
    pb.rect(624, 378, 165, 50, fill="#ffffff", stroke="#64748b", sw=1.4, rx=3)
    pb.text(706, 408, "Skrivebord", size=9.4, weight="600", fill="#475569")

    # =========================================================================
    # 8. ALT 4 L-KJØKKEN (100 % 2020 SIGDAL SCALA 14/14 DELER!) + SPISEBORD ØST/SØR
    #    + DISKRET WALK-IN SPISKAMMER (2,9 m², DØR RETT MOT VEST VIS-À-VIS PIPA!)
    # =========================================================================
    # Spiskammer shelves (X=434..565, Y=725..945 -> door at X=427 facing chimney!)
    pb.rect(522, 734, 36, 202, fill="#ffffff", stroke="#b45309", sw=1.3, rx=2)
    pb.text(540, 835, "Hyller/Frys", size=7.2, weight="700", fill="#92400e", rotate=-90)

    # ALT 4 L-Kitchen North Wall (Y=732..794, X=570..845 = 275 cm): 60 Kjøl (20) + 60 Frys (NY) + 80 Skuff #1 (20) + LeMans/Mikro!
    pb.rect(570, 732, 60, 62, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)
    pb.text(600, 766, "Kjøl(20)", size=6.8, weight="800", fill="#166534")
    pb.rect(630, 732, 60, 62, fill="#fef3c7", stroke="#b45309", sw=1.7, rx=2)
    pb.text(660, 766, "Frys(NY)", size=6.8, weight="800", fill="#92400e")
    pb.rect(690, 732, 80, 62, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)
    pb.text(730, 766, "80(20)+OS", size=6.8, weight="800", fill="#166534")
    pb.rect(770, 732, 75, 62, fill="#fef3c7", stroke="#b45309", sw=1.5, rx=2)
    pb.text(807, 766, "LeMans", size=6.6, weight="800", fill="#92400e")

    # ALT 4 L-Kitchen East Wall (X=783..845, Y=794..1195 — 100 % ALT 4 modules!):
    #   Y=794..873: LeMans blind + kaffe
    #   Y=873..953: 80 Vaskeskap (2020) — 0,0 cm SENTRERT UNDER ØSTVINDU #3 (853..973)!
    #   Y=953..1013: 60 Oppvask (2020) + OS #2
    #   Y=1013..1043: 30 Vinskap (2020)
    #   Y=1043..1103: 60 Platetopp/Stekeovn + Røros VEGA 60 (rett ut østvegg!)
    #   Y=1103..1183: 80 Skuff #2 (2020) + OS #3 (slutter rent før Østvindu #4 1210..1330!)
    pb.rect(783, 794, 62, 79, fill="#fef3c7", stroke="#b45309", sw=1.4, rx=2)
    pb.rect(783, 873, 62, 80, fill="#dcfce7", stroke="#0284c7", sw=1.8, rx=2)
    pb.rect(792, 887, 44, 52, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(814, 916, "Vask 80", size=6.8, weight="800", fill="#0369a1", rotate=-90)
    pb.rect(783, 953, 62, 60, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)
    pb.text(814, 984, "Oppv(20)", size=6.6, weight="800", fill="#166534", rotate=-90)
    pb.rect(783, 1013, 62, 30, fill="#dcfce7", stroke="#15803d", sw=1.6, rx=2)
    pb.text(814, 1031, "Vin30", size=6.2, weight="800", fill="#166534")
    pb.rect(783, 1043, 62, 60, fill="#1e293b", stroke="#0f172a", sw=1.6, rx=2)
    pb.text(814, 1074, "60+VEGA", size=6.6, weight="800", fill="#ffffff", rotate=-90)
    pb.rect(783, 1103, 62, 80, fill="#dcfce7", stroke="#15803d", sw=1.7, rx=2)
    pb.text(814, 1144, "80(20)+OS3", size=6.6, weight="800", fill="#166534", rotate=-90)

    # ALT 4 Kitchen Island (160 × 100 cm: 2×80 2020 Skuff #3 & #4, X=570..670, Y=955..1115 — 113 cm passasje øst!)
    pb.rect(570, 955, 100, 160, fill="#dcfce7", stroke="#15803d", sw=2.0, rx=4)
    pb.line(610, 955, 610, 1115, stroke="#15803d", sw=1.2, dash="5,3")
    pb.line(610, 1035, 670, 1035, stroke="#15803d", sw=1.2)
    for by_s in [985, 1035, 1085]:
        draw_circle(pb, 548, by_s, 13, fill="#ffffff", stroke="#475569", sw=1.3, dash=None)
    pb.text(620, 1028, "ØY 160×100", size=8.4, weight="800", fill="#166534")
    pb.text(620, 1043, "2×80 (2020)", size=7.4, weight="700", fill="#15803d")

    # Arkitektens spisebord på kjøkkenet / SØ-hjørnet (GOD margin til både østvegg, sørvegg & 1947-linje!)
    pb.dining_table(570, 1270, 200, 92, seats=8)
    pb.text(670, 1222, "Spisebord på kjøkkenet (SØ-lys)", size=8.2, weight="800", fill="#854d0e")

    # =========================================================================
    # 9. UNMOVED 1947 LASER CHIMNEY (X=135..230, Y=702..757: 2 LØP + TILLUFT ØST!) + CLEAN STUE FURNITURE
    # =========================================================================
    pb.chimney_and_fireplace(CHIM_X, CHIM_Y, CHIM_W, CHIM_H, mode="west_insert")
    pb.rect(CHIM_X, CHIM_Y, CHIM_W, CHIM_H, fill="#b45309", stroke="#78350f", sw=2.6)
    pb.rect(CHIM_X + 8, CHIM_Y + 12, 26, 31, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(CHIM_X + 40, CHIM_Y + 12, 26, 31, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(CHIM_X + 72, CHIM_Y + 12, 16, 31, fill="#bae6fd", stroke="#0369a1", sw=1.3)
    pb.text(CHIM_X + CHIM_W / 2, CHIM_Y + CHIM_H + 16, "1947-PIPE (2 løp + tilluft øst)", size=7.8, weight="900", fill="#9a3412")

    # Clean Veststue furniture (ZERO collision with walls, steel beam X=0, roof lines or Lyslinje X=340!)
    pb.tv_bench(-220, 454, 175, 32)
    pb.rect(-238, 594, 190, 68, fill="#ffffff", stroke="#475569", sw=1.7, rx=6)
    pb.rect(-238, 514, 66, 148, fill="#ffffff", stroke="#475569", sw=1.7, rx=6)
    pb.coffee_table(-154, 526, 94, 48)
    # Two armchairs south-west in 5,40 m vestfløy (100 % inside wing X=-279..-10, Y=805..930!)
    pb.rect(-235, 815, 62, 62, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(-132, 845, 62, 62, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    # Bookcase east wall of Stue (clear of Lyslinje X=340!)
    pb.wardrobe(382, 480, 34, 215, "Bokhylle 2,2m")

    # Langbord / Sørstue SV (X=88..268, Y=1275..1360 — rikelig luft mot ALLE vegger, 1947-linje & Lyslinje X=340!)
    pb.dining_table(88, 1275, 180, 86, seats=6)

    # NY 32 mm PE100 VANNLEDNING SV (cleanly placed, zero furniture collision!)
    wcol = "#0284c7"
    pb.line(-190, 1120, 35, 1120, stroke=wcol, sw=3.0, dash="10,4")
    pb.rect(28, 1100, 40, 40, fill="#e0f2fe", stroke=wcol, sw=1.9, rx=5)
    pb.line(48, 1100, 48, 790, stroke=wcol, sw=2.4, dash="8,4")
    pb.line(48, 790, 290, 790, stroke=wcol, sw=2.4, dash="8,4")
    pb.line(48, 1140, 48, 1210, stroke=wcol, sw=2.2, dash="6,4")
    pb.rect(-238, 1082, 195, 32, fill="#f0f9ff", stroke=wcol, sw=1.1, rx=4, opacity=0.95)
    pb.text(-140, 1096, "NY 32 mm PE100 (SV-trasé)", size=7.6, weight="900", fill="#0369a1")
    pb.text(-140, 1108, "→ Grop U.08 SV → U.11 + 2×Ø110", size=6.7, weight="700", fill="#0284c7")

    # =========================================================================
    # 10. OVERLAYS & CLEAN ROOM LABELS
    # =========================================================================
    draw_existing_1947_overlay(pb, floor=1)
    draw_roof_overlay(pb, show_north_loft=False)

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(122, 344, "Vaskerom 1F", size=9.6, weight="800", fill="#0369a1")
    pb.text(122, 358, "4,0 m²", size=8.4, weight="700", fill="#0284c7")
    pb.text(355, 76, "SLUSE", size=10.5, weight="800", fill="#c2410c")
    pb.text(355, 91, "2,3 m²", size=8.8, weight="700", fill="#9a3412")
    pb.text(534, 76, "WC", size=11.0, weight="800", fill="#0f172a")
    pb.text(534, 91, "1,4 m²", size=9.0, weight="700", fill="#475569")
    pb.room_label(365, 355, "Privat Hall", "9,4 m²")
    pb.room_label(704, 212, "Bad 1.etg", "9,2 m²")
    pb.room_label(658, 590, "Sov / Kontor", "14,4 m²")
    pb.text(476, 855, "Spisk.", size=8.8, weight="800", fill="#92400e")
    pb.text(476, 869, "2,9 m²", size=7.8, weight="700", fill="#b45309")
    pb.text(672, 845, "ALT 4 L-KJØKKEN", size=10.8, weight="800", fill="#166534")
    pb.text(672, 860, "(100 % 2020 Sigdal)", size=8.2, weight="700", fill="#15803d")
    pb.text(165, 495, "VESTSTUE ~34 m²", size=14.0, weight="800", fill="#059669")
    pb.text(165, 1192, "SPISESTUE / SØRSTUE", size=12.5, weight="800", fill="#854d0e")

    # DIMENSIONS
    pb.dim_h(0, W_MAIN, -415, "8,66 m hovedkropp (LÅST ALT 4 6,00 × 3,30 m mot øst)", bold=True)
    pb.dim_h(-wd, 0, -415, "3,00 m (alt. 2,40 m)", color="#059669", bold=True)
    pb.dim_v(1000, -330, 0, "3,30 m (~3 m innv.)", color="#dc2626", bold=True, text_offset=22)
    pb.dim_v(1000, 0, tl, "14,70 m (+3,04 m sør over full U.13 kjeller!)", bold=True, text_offset=22)
    pb.dim_v(-wd - WEST_SLATE - 42, 0, wy1, "4,25 m nord (eksist. U.10!)", color="#0284c7", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 42, wy1, wy2, "5,40 m vestfløy (møne Y=6,95 • +7 cm klar pipe!)", color="#059669", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 42, wy2, tl, "5,05 m sør", color="#0284c7", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 42, tl, tl + 310, "3,10 m skifer", color="#475569", bold=True)


def draw_stor_floor2(pb: PlanBuilder):
    tl, wo, rx, cw = TOTAL_L, WALL_OUT, RIDGE_X, CX_WALL
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    BOD_NY = 258
    HS_Y = EX_Y435      # 435 -> Hovedsoverom 15,4 m²
    BAD2_Y = EX_Y725    # 725 -> 2.06 Urørt 2020-kjøkken (Etappe 1) -> Sov 2 (11,8 m²)
    SOV2_Y = 1060       # -> Sov 3 (13,8 m²) & Sov 4 (12,3 m² m/ dør rett ved inngang Sørstue!)
    SOV3_X = 528

    # ISSUE #50 MASTER BAD 2. ETG (~10,6 m² netto, Y=258..695) + INNFELT SKYVEDØRSGARDEROBE (2,00 × 0,68 m) I 2F-GANGEN!
    BADW_X2 = 296       # Østvegg nordre baddel (gang X=296..419 = 123 cm bred!)
    SKAP_X1 = 228       # Innfelt 68 cm dypt skyvedørskap mot 2F-gangen (Y=490..695)!
    SKAP_Y1 = 488
    BADW_Y2 = 695       # Rett nord for eksisterende 1947-pipe (Y=702..757)!

    # SKIKKELIGE VEGGER & LUKKBARE ROM PÅ VEST/SØR (100 % oppryddet 2. etg!)
    GANG_X1 = 296       # 123 cm lys, sentral gang (X=296..419) med dør til ALLE rom!
    VEST_SPLIT_Y = wy2  # Y=965 (flukter 100 % med vestfløyens sørvegg! 0 rare hjørner!)

    # =========================================================================
    # 1. OUTER SHELL
    # =========================================================================
    outer_pts = [(0, 0), (W_MAIN, 0), (W_MAIN, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1)]
    inner_pts = [
        (wo, wo), (W_MAIN - wo, wo), (W_MAIN - wo, tl - wo), (wo, tl - wo),
        (wo, wy2 - wo), (-wd + wo, wy2 - wo), (-wd + wo, wy1 + wo), (wo, wy1 + wo),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3.0)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2.0)

    # =========================================================================
    # 2. LOCKED 2-POST SOUTH VERANDA + NV BALCONY (1,79 m, 100 % KLAR TRAPPEVINDU!)
    # =========================================================================
    balc_n = 246
    pb.rect(-wd, balc_n, wd, wy1 - balc_n, fill="#e0f2fe", stroke="#0284c7", sw=1.8, dash="6,4", opacity=0.60)
    pb.text(-wd / 2, balc_n + 52, "NV BALKONG (OPSJON)", size=9.6, weight="800", fill="#0369a1")
    pb.text(-wd / 2, balc_n + 68, "3,00 × 1,79 m (glassrekkverk)", size=7.8, weight="700", fill="#0284c7")
    pb.text(-wd / 2, balc_n + 82, "(100 % klar 2F trappevindu!)", size=7.6, weight="700", fill="#0369a1")

    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="#fef3c7", stroke="#334155", sw=2.4, opacity=0.78)
    for bx in range(sv_x + 20, sv_x + sv_w, 20):
        pb.line(bx, tl + 2, bx, tl + sv_d - 2, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(sv_x + 4, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 18, tl + sv_d - 18, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(363, tl + 84, 140, 72, fill="#ffffff", stroke="#475569", sw=1.4, rx=4)
    pb.text(rx, tl + 30, "SYD-VERANDA — 9,0 m² (2 SØYLER + GLASS)", size=11.4, weight="800", fill="#047857")

    # KOTT / LOFT NORD OVER LÅST ALT 4 MOT ØST (X=266..866 = 6,00 × 3,30 m, møne X=5,66!)
    pb.rect(266, -330, W_MAIN - 266, 330, fill="#334155", stroke="#0f172a", sw=2.2)
    pb.rect(288, -308, (W_MAIN - 22) - 288, 308, fill="#fefce8", stroke="#475569", sw=1.4, opacity=0.92)
    pb.line(464, -308, 464, 0, stroke="#d97706", sw=1.4, dash="5,4")
    pb.line(668, -308, 668, 0, stroke="#d97706", sw=1.4, dash="5,4")
    pb.door(395, wo / 2, 70, "h_right_up", wall_t=wo)
    pb.text(430, -12, "Kottluke Hall", size=7.8, weight="800", fill="#c2410c")
    pb.text(566.0, -175, "KOTT / LOFT NORD (~17,0 m²)", size=10.2, weight="800", fill="#0f172a")
    pb.text(566.0, -155, "LÅST ALT 4 mot øst (X=2,66..8,66 • maks portrom!)", size=8.2, weight="700", fill="#0369a1")

    # =========================================================================
    # 3. ROOM ZONE TINTS — MASTER BAD 10,6 m² + INNFELT SKAP + LUKKEDE ROM!
    # =========================================================================
    # Master Bad 2F (L-formet rundt innfelt skyvedørskap i gangen -> 10,6 m² netto!)
    pb.rect(wo, BOD_NY, BADW_X2 - wo, SKAP_Y1 - BOD_NY, fill="#eff6ff", opacity=0.94)
    pb.rect(wo, SKAP_Y1, SKAP_X1 - wo, BADW_Y2 - SKAP_Y1, fill="#eff6ff", opacity=0.94)
    # Innfelt skyvedørsgarderobe i gangen (2,00 × 0,68 m)
    pb.rect(SKAP_X1, SKAP_Y1, BADW_X2 - SKAP_X1, BADW_Y2 - SKAP_Y1, fill="#fef3c7", opacity=0.90)
    # Hall / Repos + Sentral 123 cm gang (Y=258..965)
    pb.rect(239, wo, (EX_470 - 7) - 239, BOD_NY - wo, fill="#f8fafc", opacity=0.94)
    pb.rect(GANG_X1, BOD_NY, (cw - 7.5) - GANG_X1, VEST_SPLIT_Y - BOD_NY, fill="#f1f5f9", opacity=0.92)
    # 4 fulle soverom øst (100 % urørt 2020-kjøkken i 2.06 i Etappe 1!)
    pb.rect(EX_470 + 7, wo, (W_MAIN - wo) - (EX_470 + 7), HS_Y - wo, fill="#f0fdf4", opacity=0.78)
    pb.rect(cw + 7.5, HS_Y, (W_MAIN - wo) - (cw + 7.5), BAD2_Y - HS_Y, fill="#dcfce7", opacity=0.78)
    pb.rect(cw + 7.5, BAD2_Y, (W_MAIN - wo) - (cw + 7.5), SOV2_Y - BAD2_Y, fill="#fef3c7", opacity=0.68)
    pb.rect(SOV3_X + 6, SOV2_Y, (W_MAIN - wo) - (SOV3_X + 6), (tl - wo) - SOV2_Y, fill="#e0f2fe", opacity=0.70)

    # Lukkbar Veststue / Bibliotek / Hobbyrom (~19,5 m²: hele 5,40×3,00 vestfløy + peis-/lesesone Y=695..965!)
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#ecfdf5", opacity=0.92)
    pb.rect(wo, BADW_Y2, GANG_X1 - wo, VEST_SPLIT_Y - BADW_Y2, fill="#ecfdf5", opacity=0.92)
    # Lukkbar TV-stue / Sørstue (~25,5 m²: rett fra Y=965 ned til Syd-veranda!)
    pb.rect(wo, VEST_SPLIT_Y, (cw - 7.5) - wo, SOV2_Y - VEST_SPLIT_Y, fill="#fefce8", opacity=0.92)
    pb.rect(wo, SOV2_Y, (SOV3_X - 6) - wo, (tl - wo) - SOV2_Y, fill="#fefce8", opacity=0.92)

    # =========================================================================
    # 4. INTERIOR WALLS & DOORS (100 % ENCLOSED ROOMS, ZERO AWKWARD CORNERS!)
    # =========================================================================
    pb.wall_h(wo, EX_470, BOD_NY, 12)                                 # Trappevegg nord (Y=258)
    pb.wall_v(wo, wy1, BADW_Y2, 12, fill="#1e293b")                   # Lydtett skillevegg Master Bad / Vestfløy (X=21, Y=425..695)
    pb.wall_v(BADW_X2, BOD_NY, SKAP_Y1, 12, fill="#1e293b")           # Master Bad østvegg nord (X=296)
    pb.wall_h(SKAP_X1, BADW_X2, SKAP_Y1, 10, fill="#1e293b")          # Nordvegg skyvedørskap
    pb.wall_v(SKAP_X1, SKAP_Y1, BADW_Y2, 10, fill="#1e293b")          # Bakvegg skyvedørskap mot dusj
    pb.wall_h(wo, BADW_X2, BADW_Y2, 12, fill="#1e293b")               # Master Bad sørvegg rett nord for 1947-pipa (Y=695)!
    pb.wall_v(GANG_X1, BADW_Y2, VEST_SPLIT_Y, 12, fill="#1e293b")     # Skillevegg gang / Veststue sør for pipa (X=296, Y=695..965)
    pb.wall_h(wo, cw, VEST_SPLIT_Y, 12, fill="#1e293b")               # HEL, RETT TVERRVEGG Y=965 (flukter vestfløy sør!) mellom Veststue & TV-stue!
    pb.wall_v(EX_470, wo, EX_Y435, 14, fill="#1e293b")
    pb.wall_h(cw, W_MAIN - wo, HS_Y, 14, fill="#1e293b")
    pb.wall_v(cw, HS_Y, SOV2_Y, 15, fill="#1e293b")
    pb.wall_h(cw, W_MAIN - wo, BAD2_Y, 14, fill="#1e293b")
    pb.wall_h(cw, W_MAIN - wo, SOV2_Y, 12)
    pb.wall_v(SOV3_X, SOV2_Y, tl - wo, 12)

    # Doors (alle rom har egen, skikkelig dør!)
    pb.door(332, BOD_NY, 90, "h_right_down", wall_t=12)               # 2F inngangsdør (EI60-klar!)
    pb.door(BADW_X2, 472, 80, "v_up_right", wall_t=12)                # Master Bad 2F utadslående dør (TEK17 UU!)
    pb.door(EX_470, 290, 82, "v_down_right", wall_t=14)               # Hovedsoverom dør
    pb.door(cw, 580, 82, "v_down_right", wall_t=15)                   # 2.06 (Urørt 2020-kjøkken -> Sov 2) dør
    pb.door(cw, 760, 82, "v_down_right", wall_t=15)                   # Sov 3 dør
    pb.door(GANG_X1, 800, 86, "v_down_left", wall_t=12)               # DØR inn til lukkbar Veststue / Bibliotek (rett sør for pipa!)
    pb.door(316, VEST_SPLIT_Y, 92, "h_right_down", wall_t=12)         # DØR (ev. glassdør) fra 2F-gang inn til lukkbar TV-stue / Sørstue!
    pb.door(SOV3_X, 1078, 82, "v_down_right", wall_t=12)              # Sov 4 dør (helt i nordkant ved inngang Sørstue!)

    # =========================================================================
    # 5. EXTERIOR WINDOWS & BALCONY DOORS (2F Nord Trapp + Bad 2F Vestvindu 100 % FRITT!)
    # =========================================================================
    pb.window_h(110, 230, wo / 2, wo)                                 # 2F Nord Trapp 120×140 (fri m/ ALT 4 mot øst!)
    pb.window_v(wo / 2, 126, 246, wo)                                 # Vest trappevindu
    pb.window_v(wo / 2, 298, 388, wo)                                 # Master Bad 2F 90×140 dagslysvindu (100 % fritt nord for vestfløy 425!)
    pb.window_v(wo / 2, 1224, 1344, wo)                               # TV-stue vestvindu sør
    # 5,40 m vestfløy: eksakt 45|120|45|120|45|120|45 vindusrytme!
    for wy_w in [wy1 + 45, wy1 + 210, wy1 + 375]:
        pb.window_v(-wd + wo / 2, wy_w, wy_w + 120, wo)
    pb.door(-200, wy1 + wo / 2, 100, "h_right_up", wall_t=wo)         # Balkongdør til Opsjon NV glassbalkong (1,79 m!)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)                          # Veststue sørvindu
    pb.window_h(85, 205, tl - wo / 2, wo)
    pb.double_terrace_door_h(rx, tl - wo / 2, 160, wall_t=wo, swing_down=False)
    pb.window_h(661, 781, tl - wo / 2, wo)
    for y_e in [140, 497, 853, 1210]:
        pb.window_v(W_MAIN - wo / 2, y_e, y_e + 120, wo)

    # =========================================================================
    # 6. FURNITURE — MASTER BAD 10,6 m² (ISSUE #50) + RENT MØBLERT 2. ETG (0 KRASJ!)
    # =========================================================================
    pb.stairs_u(27, 27, 212, 212, floor=2)
    pb.rect(239, 136, 66, 108, fill="#fef3c7", stroke="#d97706", sw=1.6)
    pb.rect(60, 126, 265, 120, fill="#38bdf8", stroke="#0284c7", sw=1.6, dash="8,4", opacity=0.18)
    pb.text(192, 46, "OPP LOFT (Løsning A)", size=8.2, weight="800", fill="#c2410c")

    # ISSUE #50 MASTER BAD 2F (10,6 m² netto: X=21..296/228, Y=258..695 — eksakt innredning!)
    # 1) Snudd badekar 170×75 cm langs trappevegg rett ved dagslysvinduet (X=28..198, Y=264..339)
    pb.rect(28, 264, 170, 75, fill="#dbeafe", stroke="#0284c7", sw=1.6, rx=14)
    pb.text(113, 306, "Badekar 170×75", size=7.8, weight="800", fill="#0369a1")
    # 2) 12 cm skillevegg m/ 2 innfelte nisjer (kar + WC)
    pb.rect(200, 264, 12, 80, fill="#475569", stroke="#0f172a", sw=1.2)
    pb.rect(199, 290, 4, 34, fill="#fde047", stroke="#a16207", sw=0.8)
    pb.rect(209, 290, 4, 34, fill="#fde047", stroke="#a16207", sw=0.8)
    # 3) Vegghengt WC + 18 cm sisterne på trappevegg (avløp S1 rett ned til 1F Vaskerom/U.11, >95 cm benplass!)
    pb.rect(214, 262, 76, 18, fill="#e2e8f0", stroke="#475569", sw=1.2)
    pb.rect(234, 280, 36, 52, fill="#ffffff", stroke="#475569", sw=1.4, rx=10)
    pb.text(252, 310, "WC", size=7.2, weight="800", fill="#334155")
    # 4) Servantmøbel 105×48 cm langs vestvegg (Y=394..499) + Vask/tørk 60×60 (Y=506..566)
    pb.rect(27, 394, 48, 105, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)
    pb.text(51, 446, "Servant 105", size=6.8, weight="700", fill="#334155", rotate=-90)
    pb.rect(27, 506, 58, 58, fill="#ffffff", stroke="#475569", sw=1.4, rx=3)
    pb.text(56, 538, "V+T", size=7.4, weight="800", fill="#334155")
    # 5) Walk-in dusj 140×110 cm mot pipa (X=27..167, Y=578..688) + nisje + varmestige
    pb.rect(27, 578, 140, 110, fill="#dbeafe", stroke="#0284c7", sw=1.6, rx=4)
    pb.line(27, 578, 167, 688, stroke="#60a5fa", sw=1.0)
    pb.line(167, 578, 27, 688, stroke="#60a5fa", sw=1.0)
    pb.rect(68, 681, 56, 7, fill="#fde047", stroke="#a16207", sw=0.8)
    pb.text(97, 636, "Dusj 140×110", size=7.6, weight="800", fill="#0369a1")
    pb.rect(214, 608, 8, 64, fill="#f59e0b", stroke="#b45309", sw=1.0, rx=2)  # Varmestige
    # 6) Innfelt skyvedørsgarderobe 2,00 × 0,68 m mot 2F-gangen!
    pb.rect(SKAP_X1 + 4, SKAP_Y1 + 4, (BADW_X2 - SKAP_X1) - 8, (BADW_Y2 - SKAP_Y1) - 8, fill="#ffffff", stroke="#b45309", sw=1.5, rx=2)
    pb.line(BADW_X2 - 2, SKAP_Y1 + 8, BADW_X2 - 2, BADW_Y2 - 8, stroke="#0f172a", sw=2.4, dash="18,6")
    pb.text((SKAP_X1 + BADW_X2) / 2, (SKAP_Y1 + BADW_Y2) / 2, "Skyvedørskap 2,0×0,7m", size=7.0, weight="800", fill="#92400e", rotate=-90)

    # Hovedsoverom (15,4 m²)
    pb.double_bed(635, 52, w=180, h=200, head="top")
    pb.wardrobe(482, 34, 56, 235, "PAX 2,3m")

    # 2.06 (11,8 m²): URØRT 2020-KJØKKEN i Etappe 1 -> Soverom 2 i Etappe 2!
    pb.rect(442, 444, 394, 52, fill="#dcfce7", stroke="#15803d", sw=1.6, dash="6,3", rx=3)
    pb.rect(442, 662, 394, 52, fill="#dcfce7", stroke="#15803d", sw=1.6, dash="6,3", rx=3)
    pb.text(638, 474, "2020 Sigdal (BEHOLDES URØRT i Etappe 1!)", size=7.4, weight="800", fill="#166534")
    pb.text(638, 692, "→ Flyttes rett ned i 1F → Soverom 2 (11,8 m²)", size=7.4, weight="800", fill="#166534")

    # Sov 3 (13,8 m²) & Sov 4 (12,3 m²)
    pb.double_bed(632, 845, w=200, h=160, head="right")
    pb.rect(648, 742, 175, 46, fill="#ffffff", stroke="#64748b", sw=1.3, rx=3)
    pb.wardrobe(444, 845, 56, 195, "PAX 2,0m")

    pb.single_bed(636, 1320, w=200, h=110, head="right")
    pb.rect(648, 1085, 175, 46, fill="#ffffff", stroke="#64748b", sw=1.3, rx=3)
    pb.wardrobe(SOV3_X + 12, 1235, 56, 195, "PAX 2,0m")

    # UNMOVED 1947 LASER CHIMNEY (X=135..230, Y=702..757: 2 LØP + TILLUFT ØST!)
    pb.rect(CHIM_X, CHIM_Y, CHIM_W, CHIM_H, fill="#b45309", stroke="#78350f", sw=2.6)
    pb.rect(CHIM_X + 8, CHIM_Y + 12, 26, 31, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(CHIM_X + 40, CHIM_Y + 12, 26, 31, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(CHIM_X + 72, CHIM_Y + 12, 16, 31, fill="#bae6fd", stroke="#0369a1", sw=1.3)
    pb.text(CHIM_X + CHIM_W / 2, CHIM_Y + CHIM_H + 15, "1947-PIPE (+7 cm møne / +26,4 cm renne!)", size=7.2, weight="900", fill="#9a3412")

    # Lukkbar Veststue / Bibliotek / Kontor (~19,5 m², Y=425..965): Rent plassert i 5,40×3,00 vestfløy (0 tekst-/møbelkrasj!)
    pb.wardrobe(-25, 456, 34, 212, "Bokhylle 2,1m")                   # Langs fast lydtett vegg mot Master Bad!
    pb.rect(-248, 505, 66, 172, fill="#ffffff", stroke="#475569", sw=1.7, rx=6)  # 3-seter nord for mønelinje Y=695!
    pb.coffee_table(-156, 540, 50, 102)
    pb.rect(-238, 760, 62, 62, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)   # Lenestol SV (sør for møne Y=695!)
    pb.rect(-136, 795, 62, 62, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)   # Lenestol SØ
    pb.rect(58, 868, 165, 52, fill="#ffffff", stroke="#64748b", sw=1.4, rx=3)    # Arbeidsbord / lesekrok ved sørvegg Y=965
    pb.text(140, 898, "Kontor / Bord", size=7.6, weight="700", fill="#475569")

    # Lukkbar TV-stue / Sørstue (~25,5 m², Y=965..1449): TV på rett vegg Y=965 + hjørnesofa + åpen akse til Syd-veranda!
    pb.tv_bench(46, 978, 195, 32)
    pb.rect(54, 1265, 220, 70, fill="#ffffff", stroke="#475569", sw=1.7, rx=6)
    pb.rect(54, 1185, 70, 150, fill="#ffffff", stroke="#475569", sw=1.7, rx=6)
    pb.coffee_table(142, 1196, 102, 48)

    # =========================================================================
    # 7. OVERLAYS & CLEAN ROOM LABELS
    # =========================================================================
    draw_existing_1947_overlay(pb, floor=2)
    draw_roof_overlay(pb, show_north_loft=True)

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(158, 435, "MASTER BAD 2F", size=10.2, weight="900", fill="#0369a1")
    pb.text(158, 451, "10,6 m² (Issue #50)", size=8.2, weight="700", fill="#0284c7")
    pb.room_label(390, 116, "Hall", "5,3 m²")
    pb.text(358, 700, "Lukket 2F-gang 123 cm (dør til alle rom!)", size=9.2, weight="800", fill="#475569", rotate=-90)
    pb.room_label(692, 326, "Hovedsoverom", "15,4 m²")
    pb.text(638, 568, "ETAPPE 1: 2020-KJØKKEN", size=10.2, weight="900", fill="#166534")
    pb.text(638, 586, "→ Etappe 2: Sov 2 (11,8 m²)", size=9.2, weight="800", fill="#15803d")
    pb.room_label(570, 905, "Soverom 3", "13,8 m²")
    pb.room_label(720, 1215, "Soverom 4", "12,3 m²")
    pb.text(-140, 486, "VESTSTUE / BIBLIOTEK", size=11.0, weight="800", fill="#047857")
    pb.text(-140, 502, "~19,5 m² (LUKKBAR!)", size=8.8, weight="700", fill="#059669")
    pb.text(235, 1085, "TV-STUE / SØRSTUE ~25,5 m²", size=12.6, weight="800", fill="#854d0e")
    pb.text(235, 1103, "(LUKKBAR m/ dør i rett vegg Y=9,65 • utgang 9,0 m² Syd)", size=8.2, weight="700", fill="#92400e")

    # DIMENSIONS
    pb.dim_h(0, W_MAIN, -415, "8,66 m hovedkropp (LÅST ALT 4 6×3 m øst)", bold=True)
    pb.dim_h(-wd, 0, -415, "3,00 m (alt. 2,40 m)", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 48, "3,90 m (9,0 m² Syd-veranda • 2 søyler + glass!)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "4,25 m nord (U.10)", color="#64748b", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "5,40 m vestfløy 2.etg", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "5,05 m sør", color="#0284c7", bold=True)
    pb.dim_v(960, wo, HS_Y, "4,14 m (Hovedsov)", text_offset=22)
    pb.dim_v(960, HS_Y, BAD2_Y, "2,90 m (2020-Kjøk→Sov2)", text_offset=22)
    pb.dim_v(960, BAD2_Y, SOV2_Y, "3,35 m (Sov 3)", text_offset=22)
    pb.dim_v(960, SOV2_Y, tl - wo, "3,89 m (Sov 4)", text_offset=22)
    pb.dim_v(1045, 0, tl, "14,70 m (Master Bad 10,6 m² + 4 sov øst + 2 lukkbare stuer!)", bold=True, text_offset=22)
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
        f'<rect x="0" y="0" width="{W}" height="148" fill="#0f172a"/>',
        f'<rect x="0" y="140" width="{W}" height="8" fill="#059669"/>',
        f'<text x="64" y="62" font-size="39" font-weight="800" fill="#ffffff">{esc("MYRTEVEIEN 6 — STOR VARIANT REV 4 (4,25 | 5,40 | 5,05 = 14,70 m • MASTER BAD 2F 10,6 m²)")}</text>',
        f'<text x="64" y="110" font-size="20.5" font-weight="500" fill="#cbd5e1">{esc("Eksakt laser-pipe (Y=7,02..7,57 • 2 løp + tilluft øst gjenbrukt!) • Vestfløy forkortet sør til 5,40 m (+7 cm møne / +26,4 cm gradrenne!) • 2 søyler + glass Syd • LÅST ALT 4 øst")}</text>',
        f'<g transform="translate({W - 125}, 74)">'
        '<circle cx="0" cy="0" r="42" fill="#1e293b" stroke="#94a3b8" stroke-width="2.2"/>'
        '<polygon points="0,-26 12,15 0,6 -12,15" fill="#ffffff"/>'
        '<text x="0" y="32" font-size="15" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="900" y="216" font-size="24.5" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("1. ETASJE (~144 m²) — 5,40 m Vestfløy • Vaskerom 1F • Frostet Lyslinje • ALT 4 L-kjøkken + Spisebord SØ")}</text>',
        f'<text x="2660" y="216" font-size="24.5" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("2. ETASJE (~133 m²) — Master Bad 10,6 m² + 2m Gangskap • 4 Sov øst • Lukkbar Veststue & TV-stue!")}</text>',
        f'<line x1="1760" y1="240" x2="1760" y2="{H - 175}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    fy = H - 150
    svg.append(f'<rect x="64" y="{fy}" width="{W - 128}" height="118" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.2" rx="12"/>')
    svg.append(f'<line x1="100" y1="{fy + 38}" x2="165" y2="{fy + 38}" stroke="#ea580c" stroke-width="3.0" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="178" y="{fy + 45}" font-size="17.5" font-weight="800" fill="#c2410c">{esc("Laser-verifisert 1947-pipe (X=1,35..2,30 • Y=7,02..7,57 • 2 løp + tilluft øst) + 5,40 m vestfløy Y=4,25..9,65 (+7 cm klar møne 6,95 • +26,4 cm vinkelrett gradrenne!)")}</text>')
    svg.append(f'<line x1="2010" y1="{fy + 38}" x2="2075" y2="{fy + 38}" stroke="#0ea5e9" stroke-width="3.0" stroke-dasharray="10,5"/>')
    svg.append(f'<text x="2088" y="{fy + 45}" font-size="17.5" font-weight="800" fill="#0369a1">{esc("Ubrutt Lyslinje Nord→Sør + Ny 32 mm SV vannledning")}</text>')
    svg.append(
        f'<text x="100" y="{fy + 88}" font-size="17.5" font-weight="700" fill="#1e293b">'
        f'{esc("STOR REV 4:  Full kjeller Nord + Sør (U.13 21,6 m²)  •  2 søyler + glass Syd-veranda  •  Master Bad 2F 10,6 m² (snudd kar ved vestvindu, WC, 140×110 dusj, 2m innfelt gangskap)  •  4 sov øst + 2 lukkbare stuer!")}'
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
