#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plans for KJELLER (U. etg) & LOFT (Loftsetasje)
matching Myrteveien 6 — KONSOLIDERING (same style, coordinates, and precision as
plan_konsolidering.svg / 1. etg + 2. etg).

Exact synchronization with locked Konsolidering:
  - Main footprint: 8,66 × 11,66 m (X=0..866 vest->øst, Y=0..1166 nord->sør)
  - Existing 1946 basement concrete foundation walls (~36–39 cm outer, ~28–30 cm load-bearing
    interior walls along X=427, Y=435, Y=725) + original chimney (X=135..230, Y=720..775)
  - North overbygg (5,80 × 2,10 m: 3,40 m innebygd kjellernedgang/utebod + 2,40 m portal,
    centered 110/210 east door + 1,30×1,30 m landing + 3 steps north) connecting straight into
    NØ Kjellerhall!
  - Vertical plumbing shaft at (427, 456) feeding directly into Teknisk rom in basement!
  - Loftsetasje (C+32,3 / Z=5,90 m, 32,7° roof, 2,38 m ridge collar beam):
      * Exact height contour lines: 2,38 m ridge, 2,00 m headroom (X=342/524),
        NS 3940 BRA boundary (X=266/600 -> ~37,5 m² BRA), 1,20 m knee walls (X=217/649)
      * Locked Loftstrapp Løsning A (X=27..305) + stacked double Velux skylight (X=65..330, Y=100..220)
      * All 7 Velux skylights (1 stacked double + 1 single west, 4 mirror-symmetric east)
      * Both 120×110 gable windows (north & south, X=373..493) + chimney (135..230, 720..775)

Outputs:
  - assets/images/drawings/plan_konsolidering_kjeller.svg
  - assets/images/drawings/plan_konsolidering_loft.svg
  - assets/images/drawings/plan_konsolidering_kjeller_og_loft.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
from generate_konsolidering import (
    TOTAL_L, WALL_OUT, RIDGE_X, CX_WALL, EX_252, EX_Y435, EX_Y725,
    WEST_Y1, WEST_Y2, WEST_D, draw_circle,
)

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_konsolidering_kjeller(pb: PlanBuilder):
    """KJELLER (U. etg) — TILPASNING BASERT 100 % PÅ LASER-OPPMÅLT GRUNNLAG (8 = 10 716 mm, L = 7 739 mm) + ISSUE #96:
    - Full kjeller under hele 5,95 × 2,10 m nord-tilbygget (U.01 Kjellerentré → M10 dør inn i U.02 Gang)
    - NØ åpnet (I = 3 595 mm): Ny 15 cm Leca-/betongvegg (m/ M9×20 dør iht. #96) gir U.04 Bad (~1,22 m) + U.03 Kontor/Sov (~2,22 m)
    - Østdør i U.11 Teknisk rom LUKKET — ny dør i sydenden av U.02 Gang ("Ved og diverse") inn mot U.05 Kjøkken!
    - Arkitektens romnummerering (U.01–U.12) + 5 røde bærepunkter fra 1./2. etg + eksakt 95×55 pipe."""
    tl = TOTAL_L
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    # Exact laser-measured outer & inner foundation boundaries (8,50 × 11,50 m -> inner L=7 739 mm, 8=10 716 mm!)
    FX0, FX1 = 8.0, 858.0
    FY0, FY1 = 8.0, 1158.0
    WT_X, WT_Y = 38.05, 39.2
    IX0, IX1 = FX0 + WT_X, FX1 - WT_X   # 46.05 .. 819.95 (773.9 cm)
    IY0, IY1 = FY0 + WT_Y, FY1 - WT_Y   # 47.20 .. 1118.80 (1071.6 cm)

    # Exact laser-measured N-S coordinates (cm):
    YE1_N = IY0 + 411.4            # 458.6 (south inner face of U.03 Kontor / U.04 Bad)
    YE1_S = YE1_N + 30.9           # 489.5 (north inner face of U.05 Kjøkken)
    YE2_N = YE1_S + 241.8          # 731.3 (south inner face of U.05 Kjøkken)
    YE2_S = YE2_N + 30.9           # 762.2 (north inner face of U.06/U.07 SØ)

    YW1_N = IY0 + 373.3            # 420.5 (south inner face of U.12 / U.02)
    YW1_S = YW1_N + 12.2           # 432.7 (north inner face of U.11 Teknisk rom)
    YW2_N = YW1_S + 293.5          # 726.2 (south inner face of U.11 Teknisk rom)
    YW2_S = YW2_N + 30.9           # 757.1 (north inner face of U.08 Vaskerom SV)

    # Exact laser-measured E-W coordinates (cm):
    XN_C2 = IX0 + 396.5            # 442.55 (west face of north center bearing wall)
    XN_B1 = XN_C2 + 17.9           # 460.45 (east face -> west inner face of U.03 Kontor!)

    # FAKTISK MURET 15 cm Leca/våtvegg mellom U.03 Kjøkken (205 cm) & U.04 Bad (138 cm) — vegger rettes parallelle (#96)!
    XN_BAD_E = IX1 - 138.0         # 681.95 (west face of U.04 Bad = 1,38 m wide!)
    XN_BAD_W = XN_BAD_E - 15.0     # 666.95 (15 cm Leca wall -> U.03 Kjøkken = ~2,05 m innv. bredde m/ puss!)
    # U.03 Kontor / Sov = ~6,5 m² mot nord (2,23 × 2,91 m -> Y = 47..338); sør for Y=348 blir åpen gang inn i U.05 Kjøkken!
    YU3_S = IY0 + 291.0            # 338.2 (south inner face of U.03 Kontor -> 2,23 × 2,91 = 6,5 m²!)

    XM_E1 = IX1 - 373.9            # 446.05 (east face of 26,5 cm center bearing wall)
    XM_D2 = XM_E1 - 26.5           # 419.55 (west face of 26,5 cm center bearing wall)
    XM_D1 = XM_D2 - 275.4          # 144.15 (EXACT laser east face of existing concrete wall between U.10 & U.11: D = 2 754 mm!)
    XM_U10_E = XM_D1 - 26.0        # 118.15 (west face of existing 26 cm concrete wall separating U.10 & U.11 -> ZERO riving!)

    XS_J2 = IX0 + 374.3            # 420.35 (west face of 13,1 cm south partition -> J = 3 743 mm!)
    XS_K1 = XS_J2 - 271.9          # 148.45 (EXACT laser north-west corner of U.08: K = 2 719 mm!)
    YS_7N = IY1 - 293.5            # 825.30 (EXACT laser south face of U.10 south concrete wall: 7 = 2 935 mm!)
    XS_F1 = XS_J2 + 13.1           # 433.45 (east face -> F = 386,5 cm to IX1)
    XS_G1 = IX1 - 120.8            # 699.15 (opened SØ corner G = 120,8 cm)
    XS_H2 = XS_G1 - 28.6           # 670.55

    WX0, WY1_EX, WY2_EX = -224.0, 425.0, YS_7N  # U.10 south outer wall flush with laser 7 = 2 935 mm!

    # =========================================================================
    # 1. FULL KJELLER UNDER HELE ALT 4 NORD-TILBYGGET (6,00 × 3,30 m utv. / ~3,00 m innv.: X=266..866, Y=-330..8!)
    # =========================================================================
    px1, py1, ann_t = 266, -330, 30
    # Outer 30 cm insulated foundation walls & interior cavity (X=296..836 = 5,40 m, Y=-300..8 = 3,08 m)
    pb.rect(px1, py1, 866 - px1, -py1 + 8, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(px1 + ann_t, py1 + ann_t, 866 - px1 - 2 * ann_t, -py1 + 8 - ann_t, fill="#ecfdf5", stroke="#334155", sw=1.5)

    # Zone fills inside 6,00 × 3,30 m ALT 4 basement (~14,0 m² netto gulv + 110 cm trappeløp for M11 østdør!)
    pb.rect(296, -300, 260, 308, fill="#d1fae5", stroke="none", opacity=0.80)          # U.01 Arbeidsklær / Kjellerentré (~7,8 m²)
    pb.rect(556, -300, 280, 110, fill="#e2e8f0", stroke="none", opacity=0.92)          # Trappeløp nord (Y=-300..-190 = 110 cm for M11!)
    pb.rect(556, -190, 280, 198, fill="#fefce8", stroke="none", opacity=0.90)          # Sykkel- & Sportsbod (~5,5 m²)
    pb.line(556, -190, 836, -190, stroke="#475569", sw=2.2)                            # Bærende/skillende trappevegg sør for trapp

    # 10 risers down along north strip (Ø→V: 20/24 cm, Z=0,00 -> -2,00 m) + flat east repos (X=776..836)
    pb.basement_stairs_h(556, -300, 220, 110)
    pb.text(806, -252, "Flatt", size=7.8, weight="800", fill="#15803d")
    pb.text(806, -238, "repos", size=7.4, weight="700", fill="#15803d")
    pb.text(696, -174, "10 trinn NED (Ø→V • 20/24 • Z=0,00 → -2,00)", size=7.8, weight="800", fill="#0f172a")

    # Lockable cellar door at foot of stair (X=556, Y=-296..-206, swings west into U.01 — keeps warm 1F entry & cellar separable!)
    pb.door(556, -206, 90, "v_up_left", wall_t=10)
    pb.text(552, -174, "Låsbar M10 (valgfritt)", size=7.2, weight="800", fill="#dc2626", anchor="end")

    # Flat east exterior entry (Z=0,00, M11 110/210 door at Y=-300..-190 — ZERO concrete pit / ZERO outdoor steps!)
    pb.rect(866, -326, 152, 186, fill="#f0fdf4", stroke="#15803d", sw=1.6, dash="5,4", opacity=0.90)
    pb.door(851, -190, 110, "v_up_right", wall_t=30)
    pb.text(942, -178, "Flatt Z=0,00", size=8.0, weight="800", fill="#15803d")
    pb.text(942, -163, "M11 (110/210) østdør", size=7.6, weight="900", fill="#0369a1")
    pb.text(942, -148, "(0 grop/utetrinn!)", size=7.2, weight="700", fill="#047857")

    # Indoor watertight & radon-tight BH1? well pit (Ø 700 mm) flush in U.01 floor NW
    draw_circle(pb, 354, -248, 34, fill="#fee2e2", stroke="#dc2626", sw=2.2)
    draw_circle(pb, 354, -248, 22, fill="#ffffff", stroke="#dc2626", sw=1.4, dash="5,3")
    draw_circle(pb, 354, -248, 6, fill="#dc2626", stroke="#ffffff", sw=1.2)
    pb.text(396, -264, "BH1? Brønnkum", size=7.8, weight="900", fill="#dc2626", anchor="start")
    pb.text(396, -250, "Ø700 radon-/gasstett", size=7.2, weight="700", fill="#991b1b", anchor="start")
    pb.text(396, -236, "lokk i gulvnivå", size=7.0, weight="600", fill="#991b1b", anchor="start")

    # Workwear closet along west wall of U.01 (clear of BH1? pit north AND M10 door south!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(300, -184, 48, 148, fill="#ffffff", stroke="#059669", sw=1.3, rx=2)
        pb.text(324, -110, "Arbeidsklær / Sko", size=7.2, weight="800", fill="#047857", rotate=-90)

    pb.room_label(450, -118, "U.01 Kjellerentré", "~7,8 m²", "(arbeidsklær + BH1?-kum)")
    pb.room_label(696, -98, "Sykkel- & Sportsbod", "~5,5 m²", "(under varm barne-groventré)")

    # Crisp circulation arrow from foot of stair -> U.01 -> M10 door into U.02
    if not getattr(pb, "tech_mode", False):
        pb.line(542, -256, 480, -256, stroke="#059669", sw=1.8, dash="6,4", opacity=0.80)
        pb.line(480, -256, 480, -34, stroke="#059669", sw=1.8, dash="6,4", opacity=0.80)
        pb.line(480, -34, 375, -34, stroke="#059669", sw=1.8, dash="6,4", opacity=0.80)
        pb.line(375, -34, 375, 22, stroke="#059669", sw=1.8, dash="6,4", opacity=0.80)

    pb.dim_h(px1, 866, -366, "6,00 m ALT 4 full kjeller (~3,00 m innv. nord • ~14,5 m² netto + trapp)", color="#ea580c", bold=True)

    # =========================================================================
    # 2. OUTER CONCRETE SHELL + RING BEAM UNDER 3,00 m WEST WING
    # =========================================================================
    pb.rect(-wd, wy1, 76, wy2 - wy1, fill="#e2e8f0", stroke="#475569", sw=1.6, dash="8,4")
    pb.text(-262, (wy1 + wy2) / 2, "Ny ringmur / såle (+76 cm)", size=7.8, weight="700", fill="#475569", rotate=-90)
    pb.rect(0, 0, 866, tl, fill="none", stroke="#94a3b8", sw=1.2, dash="6,4")

    pb.rect(FX0, FY0, FX1 - FX0, FY1 - FY0, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(WX0, WY1_EX, 232 + 38, WY2_EX - WY1_EX, fill="#475569", stroke="#0f172a", sw=2.6)

    # Clear interior cavities
    pb.rect(IX0, IY0, IX1 - IX0, IY1 - IY0, fill="#f8fafc", stroke="none")
    pb.rect(WX0 + 38, WY1_EX + 38, 232 + 12, (WY2_EX - WY1_EX) - 76, fill="#eff6ff", stroke="none")

    # =========================================================================
    # 3. LASER-EXACT ROOM FILLS (MED ARKITEKTENS NUMMERERING U.01–U.12!)
    # =========================================================================
    pb.rect(IX0, IY0, XN_C2 - IX0, YW1_N - IY0, fill="#fffbeb", opacity=0.92)                      # U.02 / U.12 Åpen Gang & Ny Trapp (C: 3,965 m!)
    pb.rect(XN_B1, IY0, XN_BAD_W - XN_B1, 411.4, fill="#fefce8", opacity=0.92)                     # U.03 Åpent Kjøkken (vegg-i-vegg m/ U.04 Bad -> rett inn i U.05 Stue!)
    pb.rect(XN_BAD_E, IY0, IX1 - XN_BAD_E, 411.4, fill="#e0f2fe", opacity=0.88)                    # U.04 Bad NØ (~1,21 × 4,11 m = 5,0 m²)
    pb.rect(XM_D1, YW1_S, 275.4, 293.5, fill="#e0f2fe", opacity=0.72)                              # U.11 Teknisk rom (EXACT D=2754 × 5=2935 = 8,1 m², østdør lukket!)
    pb.rect(XM_E1, YE1_S, 373.9, 241.8, fill="#fef9c3", opacity=0.78)                              # U.05 Stue (~9,0 m², åpent fra U.03 Kjøkken -> ~18 m² samlet!)
    pb.rect(XM_E1, YE1_S, 100.0, 241.8, fill="#fffbeb", opacity=0.88)                              # 1,00 m gangpassasje langs bærevegg mot U.11 -> U.06 Soverom!
    # U.08 Verksted SV (EXACT L-shape from laser: J=3743 × 6=3617, north K=2719, west 7=2935!)
    pb.poly([(IX0, YS_7N), (XS_K1, YS_7N), (XS_K1, YW2_S), (XS_J2, YW2_S), (XS_J2, IY1), (IX0, IY1)], fill="#e0f2fe", stroke="none", opacity=0.65)
    pb.rect(XS_F1, YE2_S, IX1 - XS_F1, 356.6, fill="#f0fdf4", opacity=0.90)                        # U.06/U.07 Soverom / Kontor SØ (~13,8 m², m/ rømningsvindu øst!)
    # U.10 Matbod (EXACT existing concrete shell: X=-186..118, Y=463..787 -> 3,04 × 3,24 m = ~9,5 m² helt åpent gulvareal!)
    pb.rect(WX0 + 38, WY1_EX + 38, XM_U10_E - (WX0 + 38), (WY2_EX - WY1_EX) - 76, fill="#f0fdf4", opacity=0.95)

    # =========================================================================
    # 4. LASER-EXACT EXISTING CONCRETE WALLS (0 BÆREVEGGER FLYTTET!) + NY 15 cm LECA NØ (#96)
    # =========================================================================
    wc, ws = "#475569", "#0f172a"
    # North vertical walls:
    pb.rect(XN_C2, IY0, 17.9, YE1_N - IY0, fill=wc, stroke=ws, sw=1.5)                     # Bærevegg U.02 / U.03
    # NY 15 cm Leca/betongvegg mellom U.03 Kjøkken og U.04 Bad (JANUAR MURER-RUNDE — rettes 100 % parallell + lodd!)
    pb.rect(XN_BAD_W, IY0, 15.0, 411.4, fill="#dc2626", stroke="#7f1d1d", sw=2.0)
    pb.text(XN_BAD_W + 7.5, 210, "JANUAR MURER: 15 cm Leca (4,11 m • 90°)", size=6.7, weight="900", fill="#ffffff", rotate=-90)
    # Vertikal S3 4" soil- & vannsjakt helt inntil nordvegg i Leca-veggen (X=674, Y=56)
    pb.rect(XN_BAD_W - 1, IY0 + 1, 17, 18, fill="#0284c7", stroke="#ffffff", sw=1.4, rx=2)
    pb.text(XN_BAD_W + 7.5, IY0 + 13, "S3", size=6.2, weight="900", fill="#ffffff")
    # (Åpent mellom U.03 Kjøkken og U.05 Stue -> ~18 m² sammenhengende Kjøkken + Stue!)

    # Middle vertical walls:
    # 26,5 cm hoved bærevegg midt — ØSTDØR I U.11 TEKNISK ROM ER LUKKET (HEL BÆREVEGG!)
    pb.rect(XM_D2, YW1_N, 26.5, YW2_N - YW1_N, fill=wc, stroke=ws, sw=1.6)
    # EKSISTERENDE 26 cm betongvegg mellom U.10 Matbod og U.11 Teknisk rom:
    # Laser-mål 9 = 1 804 mm fra YW2_N (726,2) nordover til Y = 545,8 cm -> skrå NØ-dør definert av N=71, O=64, P=38!
    YU10_DOOR_S = YW2_N - 180.4    # 545.8 cm (exact north end of 9 = 1 804 mm concrete wall!)
    pb.rect(XM_U10_E, YU10_DOOR_S, 26.0, YS_7N - YU10_DOOR_S, fill=wc, stroke=ws, sw=1.6)
    # EKSISTERENDE sørvegg i U.10 Matbod mot U.08 Verksted (Y=787..825 -> 7 = 2 935 mm vest i U.08 — IKKE FLYTTET!)
    pb.rect(IX0, WY2_EX - 38, XM_D1 - IX0, 38.0, fill=wc, stroke=ws, sw=1.6)
    # Clean open west connection inside U.10 (X=FX0..IX0, Y=463..787)
    pb.rect(FX0 - 2, WY1_EX + 38, WT_X + 4, (WY2_EX - WY1_EX) - 76, fill="#f0fdf4", stroke="none")

    # South vertical walls:
    pb.rect(XS_J2, YW2_S, 13.1, 361.7, fill=wc, stroke=ws, sw=1.2)

    # Horizontal E-W walls:
    pb.rect(IX0, YW1_N, XN_C2 - IX0, 12.2, fill=wc, stroke=ws, sw=1.2)
    # Åpen forbindelse mellom gang sør for U.03 og U.05 Kjøkken (åpning X=460..660 i YE1_N m/ stålbjelke!)
    pb.rect(660, YE1_N, IX1 - 660, 30.9, fill=wc, stroke=ws, sw=1.6)
    pb.line(XN_B1, YE1_N + 15, 660, YE1_N + 15, stroke="#0284c7", sw=2.0, dash="8,5")
    pb.text(560, YE1_N + 19, "Åpen inn i U.05 (drager)", size=7.2, weight="800", fill="#0369a1")
    pb.rect(XM_D1, YW2_N, XM_E1 - XM_D1, 30.9, fill=wc, stroke=ws, sw=1.6)
    pb.rect(XM_E1, YE2_N, IX1 - XM_E1, 30.9, fill=wc, stroke=ws, sw=1.6)

    # SKRÅ DØRINNGANG I NØ-HJØRNET AV U.10 MATBOD — definert av lasermål 9=1804, N=71, O=64, P=38!
    # Nord-vest karmpunkt: (IX0 + 18 = 64, WY1_EX + 38 = 463) -> Sør-øst karmpunkt: (XM_U10_E = 118, YU10_DOOR_S = 546) => ~99 cm skrå åpning!
    pb.poly([(64, 433), (XM_D1, 433), (XM_D1, YU10_DOOR_S), (XM_U10_E, YU10_DOOR_S), (64, 463)], fill="#e0f2fe", stroke="none", opacity=0.72)
    pb.line(64, 463, XM_U10_E, YU10_DOOR_S, stroke="#334155", sw=2.6)   # Dørblad skrå karm (hengslet ved 118, 546)
    pb.line(XM_U10_E, YU10_DOOR_S, 42, 608, stroke="#334155", sw=2.2)  # Åpent dørblad slår inn i U.10
    px_d1, py_d1 = pb.p(64, 463)
    px_d2, py_d2 = pb.p(42, 608)
    pb.path(f"M {px_d1:.1f} {py_d1:.1f} A 98 98 0 0 0 {px_d2:.1f} {py_d2:.1f}", stroke="#64748b", sw=1.3, dash="5,4")
    pb.text(105, 488, "Skrå dør (N=71/9=1804)", size=6.6, weight="800", fill="#047857", rotate=56)

    # =========================================================================
    # 5. DOORS (NY DØR SYD I U.02 + ØSTDØR U.11 LUKKET + 1,0 m PASSASJE TIL U.06!)
    # =========================================================================
    # M10 utvendig kjellerdør rett inn i U.02 Gang fra U.01 Kjellerentré!
    pb.door(330, 27, 90, "h_right_down", wall_t=40)
    pb.text(375, 134, "M10 dør (fra U.01)", size=7.6, weight="800", fill="#047857")

    # NY DØR I SYDENDEN AV U.02 ØSTOVER INN I ÅPEN KJØKKEN/STUE-SONE (U.03 / U.04 BAD / U.05 STUE / U.06 SOV)!
    pb.door(XN_C2 + 9, YW1_N - 4, 86, "v_up_right", wall_t=19)
    pb.text(508, 405, "NY dør fra U.02", size=7.4, weight="800", fill="#0369a1")

    # M9×20 døråpning i ny 15 cm Leca-vegg inn til U.04 Bad (iht. #96)
    pb.door(XN_BAD_W + 7.5, 444, 86, "v_up_right", wall_t=16)

    # Dør i 1,0 m gangpassasje langs U.11-veggen rett inn i U.06/U.07 Soverom SØ!
    pb.door(XM_E1 + 10, YE2_N + 15, 86, "h_right_down", wall_t=31)
    pb.line(XM_E1 + 50, YE1_S + 10, XM_E1 + 50, YE2_N - 10, stroke="#059669", sw=1.8, dash="6,4")
    pb.text(XM_E1 + 42, 610, "1,0 m gang → U.06 Sov", size=7.4, weight="800", fill="#047857", rotate=-90)

    # Øvrige dører (rett linjert M10 90 cm gjennomgang U.02 -> U.11 -> U.08 Verksted for enkel bæring!):
    pb.door(272, YW1_N + 6, 90, "h_right_up", wall_t=12)          # U.02 -> U.11 Teknisk rom & U.10 Matbod (90 cm)
    pb.door(268, YW2_N + 15, 88, "h_right_down", wall_t=31)       # U.11 -> U.08 Verksted (rett linjert under U.02-dør!)
    # (Dør mellom U.08 Verksted og U.06 Soverom LUKKET for støy/støv/privatliv! Østdør i U.11 LUKKET!)

    # =========================================================================
    # 6. NY 1. ETG U-TRAPP I U.12/U.02 (GL. VINKELTRAPP I U.10 FJERNET!), 95×55 PIPE & INNREDNING
    # =========================================================================
    # NY 1. etg U-trapp i NV (X=48..252, Y=48..258 -> 100 % linjert m/ 1. etg! Lander NØ mot U.02 Gang!)
    # Fri bredde mellom trapp/vegg (X=252..297) og bærevegg øst (XN_C2=442,5) = ~145–190 cm!
    pb.rect(48, 48, 204, 210, fill="#dbeafe", stroke="#1e40af", sw=2.0)
    for tx_k in [126, 149, 172, 195, 218, 241]:
        pb.line(tx_k, 48, tx_k, 148, stroke="#475569", sw=1.2)
        pb.line(tx_k, 158, tx_k, 258, stroke="#475569", sw=1.2)
    pb.rect(126, 148, 126, 10, fill="#475569")
    for wx, wy in [(86, 48), (48, 88), (48, 153), (48, 218), (86, 258)]:
        pb.line(126, 153, wx, wy, stroke="#475569", sw=1.2)
    # Arrow showing walking UP to 1. etg (enter at NE X=252, Y=98 -> go WEST -> turn SOUTH -> go EAST up to Kjeller M9!)
    pb.line(252, 98, 100, 98, stroke="#1d4ed8", sw=2.2)
    pb.line(100, 98, 100, 208, stroke="#1d4ed8", sw=2.2)
    pb.line(100, 208, 244, 208, stroke="#1d4ed8", sw=2.2)
    pb.poly([(248, 208), (236, 201), (236, 215)], fill="#1d4ed8", stroke="none")
    pb.text(150, 246, "NY trapp OPP 1. etg (Kjeller M9)", size=7.6, weight="800", fill="#1d4ed8")

    # TØRR-TEKNISK NISJE KOMPAKT UNDER TRAPPA (U.12: X=48..252, Y=258..326 = 68 cm dyp -> gir hele 95 cm fri bredde sør for U.12!)
    pb.rect(48, 258, 204, 68, fill="#f1f5f9", stroke="#334155", sw=1.5, rx=3)
    # Vertikal teknisk sjakt (El + Vent) langs trappens sørvegg (Y=258..286) — eksakt samme posisjon i Kjeller, 1.etg, 2.etg og Loft!
    pb.rect(48, 258, 66, 28, fill="#7c3aed", stroke="#ffffff", sw=1.4, rx=2)
    pb.text(81, 276, "Sjakt El+Vent", size=6.6, weight="800", fill="#ffffff")
    pb.rect(50, 288, 68, 36, fill="#ffffff", stroke="#334155", sw=1.2, rx=2)
    pb.text(84, 304, "Bal. vent.", size=6.6, weight="800", fill="#334155")
    pb.text(84, 316, "aggregat", size=6.2, weight="600", fill="#475569")
    pb.rect(122, 262, 60, 60, fill="#ffffff", stroke="#b45309", sw=1.3, rx=2)
    pb.text(152, 289, "El-tavle", size=6.8, weight="800", fill="#92400e")
    pb.text(152, 302, "400V", size=6.4, weight="700", fill="#b45309")
    pb.rect(186, 262, 62, 60, fill="#ffffff", stroke="#0284c7", sw=1.2, rx=2)
    pb.text(217, 289, "UniFi /", size=6.6, weight="800", fill="#0369a1")
    pb.text(217, 302, "Nettverk", size=6.4, weight="700", fill="#0369a1")

    # Clear width dimension between stair and bearing wall (~145–190 cm!)
    pb.line(254, 195, XN_C2 - 4, 195, stroke="#047857", sw=1.5, dash="4,3")
    pb.text((254 + XN_C2) / 2, 188, "190 cm (~145 m/ skap)", size=7.6, weight="800", fill="#047857")
    # Garderobe/sko-nisje langs bærevegg øst (45 cm dyp, slutter ved Y=310 -> 100 % fri sving foran NY dør til U.03!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(XN_C2 - 45, 160, 43, 150, fill="#ffffff", stroke="#64748b", sw=1.2, rx=2)
        pb.text(XN_C2 - 23, 235, "Skap/Sko 45", size=7.0, weight="700", fill="#475569", rotate=-90)

    # Original 95 × 55 cm 2-flue chimney
    PX1, PX2, PY1, PY2 = 135.0, 230.0, 702.0, 757.0
    pb.rect(PX1, PY1, PX2 - PX1, PY2 - PY1, fill="#b45309", stroke="#78350f", sw=2.2)
    pb.rect(PX1 + 14, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(PX1 + 54, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.text((PX1 + PX2) / 2, PY1 - 9, "PIPE 95×55", size=8.0, weight="800", fill="#9a3412")

    # U.04 Bad fixtures (1,38 × 4,11 m = 5,7 m²: romslig 90×138 dusj nord, WC m/ 68 cm benplass + servant langs 15 cm våtvegg!)
    pb.rect(XN_BAD_E + 6, IY0 + 6, 126, 95, fill="#bae6fd", stroke="#0284c7", sw=1.3, rx=3)
    pb.text(XN_BAD_E + 69, IY0 + 56, "Dusj 90×138", size=7.2, weight="700", fill="#0369a1")
    pb.rect(XN_BAD_E + 8, 178, 56, 38, fill="#ffffff", stroke="#475569", sw=1.2, rx=4)
    pb.text(XN_BAD_E + 36, 201, "WC", size=7.0, weight="700", fill="#334155")
    pb.rect(XN_BAD_E + 8, 240, 48, 86, fill="#ffffff", stroke="#475569", sw=1.2, rx=3)
    pb.text(XN_BAD_E + 32, 286, "Servant", size=6.8, weight="700", fill="#334155", rotate=-90)

    # U.03 KJØKKEN (~8,4 m², 2,05 m bred — L-kjøkken langs nordvegg + ny 15 cm Leca-våtvegg, 145 cm fri gulvplass foran benk!)
    pb.rect(464, 52, 58, 58, fill="#f1f5f9", stroke="#334155", sw=1.3, rx=2)
    pb.text(493, 85, "Kjøl", size=6.8, weight="700", fill="#334155")
    pb.rect(524, 52, 139, 58, fill="#ffffff", stroke="#475569", sw=1.3)
    pb.rect(536, 58, 58, 44, fill="#f1f5f9", stroke="#334155", sw=1.2, rx=2)
    pb.text(565, 84, "Komfyr", size=6.8, weight="700", fill="#334155")
    pb.rect(605, 110, 58, 205, fill="#ffffff", stroke="#475569", sw=1.3)
    pb.rect(611, 162, 44, 58, fill="#e0f2fe", stroke="#0284c7", sw=1.1, rx=2)
    pb.text(633, 194, "Vask", size=6.8, weight="700", fill="#0369a1")
    pb.text(633, 266, "Oppv.", size=6.6, weight="600", fill="#64748b")
    # Spiseplass / kjøkkenbord (105 × 60 cm) ryddig langs vestveggen i U.03 — lar hele søndre passasje (Y=315..458 = 143 cm!) være 100 % FRI!
    if not getattr(pb, "tech_mode", False):
        pb.rect(466, 148, 56, 108, fill="#ffffff", stroke="#b45309", sw=1.4, rx=4)
        pb.text(494, 202, "Kjøkkenbord", size=6.6, weight="700", fill="#92400e", rotate=-90)
        for chy in [164, 214]:
            pb.rect(524, chy, 15, 26, fill="#fef3c7", stroke="#b45309", sw=1.0, rx=2)

        # U.05 STUE (~9,0 m² — åpen fra U.03 Kjøkken -> ~18 m² samlet Stue/Kjøkken med østvindu!)
        # TV-benk (145 × 38 cm) på nord-øst veggstubbe YE1_S
        pb.rect(665, YE1_S + 8, 146, 38, fill="#ffffff", stroke="#334155", sw=1.3, rx=2)
        pb.text(738, YE1_S + 30, "TV-benk 145×38", size=7.0, weight="700", fill="#334155")
        # 3-seter sofa (205 × 84 cm) langs sørveggen YE2_N trukket helt øst -> gir hele 115 cm fri gang til U.06!
        pb.rect(604, YE2_N - 92, 204, 84, fill="#ffffff", stroke="#475569", sw=1.5, rx=6)
        pb.rect(612, YE2_N - 26, 188, 16, fill="#e2e8f0", stroke="#64748b", sw=1.0, rx=3)
        pb.text(706, YE2_N - 50, "3-seter Sofa (205×84)", size=7.4, weight="700", fill="#334155")
        pb.rect(654, YE1_S + 78, 100, 48, fill="#ffffff", stroke="#b45309", sw=1.3, rx=4)
        pb.text(704, YE1_S + 105, "Stuebord", size=7.0, weight="700", fill="#92400e")

        # U.06/U.07 SOVEROM / KONTOR (~13,8 m²: 3,87 × 3,57 m) — dobbeltseng 160×200, skrivepult ved rømningsvindu øst & 2,0 m garderobe!
        # Dobbeltseng 160 × 200 cm langs sørveggen (hodegavl sør) + 2 nattbord
        pb.rect(565, IY1 - 208, 160, 196, fill="#ffffff", stroke="#059669", sw=1.5, rx=5)
        pb.rect(575, IY1 - 52, 66, 36, fill="#ecfdf5", stroke="#64748b", sw=1.0, rx=3)
        pb.rect(649, IY1 - 52, 66, 36, fill="#ecfdf5", stroke="#64748b", sw=1.0, rx=3)
        pb.text(645, IY1 - 115, "Dobbeltseng 160×200", size=7.6, weight="700", fill="#047857")
        pb.rect(520, IY1 - 48, 38, 36, fill="#f8fafc", stroke="#64748b", sw=1.0, rx=2)
        pb.rect(732, IY1 - 48, 38, 36, fill="#f8fafc", stroke="#64748b", sw=1.0, rx=2)
        # Skrivepult / hjemmekontor (135 × 60 cm) i NØ ved godkjent rømningsvindu øst!
        pb.rect(670, YE2_S + 10, 136, 58, fill="#ffffff", stroke="#475569", sw=1.3, rx=2)
        pb.text(738, YE2_S + 42, "Skrivepult / Kontor", size=7.2, weight="700", fill="#334155")
        draw_circle(pb, 738, YE2_S + 84, 14, fill="#f1f5f9", stroke="#64748b", sw=1.1)
        # 2,0 m garderobeskap (58 × 200 cm) langs vestveggen XS_F1 (hel vegg mot U.08 Verksted!)
        pb.rect(XS_F1 + 6, 895, 56, 200, fill="#ffffff", stroke="#059669", sw=1.3, rx=2)
        pb.text(XS_F1 + 34, 995, "Garderobe 200×58", size=7.0, weight="700", fill="#047857", rotate=-90)

        # U.10 NY MATBOD (eksist. uendrede betongvegger + skrå NØ-dør! 1,95 m hyller nord -> 115 cm fri snusone innenfor døra! + 2,9 m sør!)
        pb.rect(WX0 + 42, WY1_EX + 42, 196, 38, fill="#ffffff", stroke="#059669", sw=1.3, rx=2)
        pb.rect(WX0 + 42, WY2_EX - 80, 294, 38, fill="#ffffff", stroke="#059669", sw=1.3, rx=2)
        pb.text(WX0 + 140, WY1_EX + 64, "Matbod-hyller 40 (1,95 m)", size=6.8, weight="700", fill="#047857")
        pb.text(-35, WY2_EX - 57, "Hyller / Fryser / Vin (2,9 m)", size=6.8, weight="700", fill="#047857")
    pb.text(808, 966, "Rømningsvindu 120×80", size=6.4, weight="800", fill="#047857", rotate=-90)
    pb.text(808, 605, "Rømningsvindu 120×80", size=6.4, weight="800", fill="#047857", rotate=-90)

    # U.11 VÅT-TEKNISK ROM (EXACT laser D=2,754 × 5=2,935 m = 8,1 m²):
    # RYDDIG VEST-SAMLING (VP + VVB + Akkumulator langs vestvegg, Ford. Vann/VBV langs østvegg) => RETT 125 cm FRI GJENNOMGANG TIL U.08 VERKSTED!
    pb.rect(402, 456, 16, 22, fill="#0284c7", stroke="#ffffff", sw=1.3, rx=2)
    pb.text(398, 452, "Rørsjakt 1F/2F", size=6.4, weight="800", fill="#0369a1", anchor="end")
    # Varmepumpe (66 × 58 cm) nord-vest i U.11
    pb.rect(150, 442, 66, 58, fill="#ffffff", stroke="#0284c7", sw=1.4, rx=4)
    pb.text(183, 468, "Varme-", size=6.8, weight="800", fill="#0369a1")
    pb.text(183, 480, "pumpe", size=6.8, weight="800", fill="#0369a1")
    # VVB 300 L (Ø 58 cm) rett sør for varmepumpe langs vestveggen!
    draw_circle(pb, 182, 542, 28, fill="#ffffff", stroke="#0284c7", sw=1.4)
    pb.text(182, 540, "VVB", size=7.0, weight="800", fill="#0369a1")
    pb.text(182, 551, "300 L", size=6.4, weight="700", fill="#0369a1")
    # Akkumulatortank (Ø 62 cm — rett ved pipe/peis m/ vannkappe langs vestveggen!)
    draw_circle(pb, 182, 636, 30, fill="#fff7ed", stroke="#ea580c", sw=1.5)
    pb.text(182, 634, "Akkum.", size=6.8, weight="800", fill="#c2410c")
    pb.text(182, 645, "tank", size=6.6, weight="700", fill="#c2410c")
    # Fordelingsskap Tappevann + Fordelingsskap Vannbåren varme (VBV) slanke (28 cm) langs østveggen rett ved rørsjakten!
    pb.rect(388, 492, 28, 92, fill="#ffffff", stroke="#0284c7", sw=1.3, rx=2)
    pb.text(402, 538, "Ford. Vann", size=6.3, weight="800", fill="#0369a1", rotate=-90)
    pb.rect(388, 592, 28, 108, fill="#fff7ed", stroke="#ea580c", sw=1.3, rx=2)
    pb.text(402, 646, "Ford. VBV", size=6.3, weight="800", fill="#c2410c", rotate=-90)
    # Radonsug + eksisterende SLUK
    draw_circle(pb, 242, 668, 13, fill="#fef3c7", stroke="#d97706", sw=1.3)
    pb.text(242, 671, "Radon", size=6.0, weight="800", fill="#b45309")
    draw_circle(pb, 326, 540, 14, fill="#ffffff", stroke="#0284c7", sw=1.5)
    pb.text(326, 566, "SLUK", size=7.2, weight="800", fill="#0369a1")
    draw_circle(pb, 325, 895, 16, fill="#ffffff", stroke="#0284c7", sw=1.5)
    pb.text(325, 924, "SLUK", size=7.6, weight="800", fill="#0369a1")

    # Ryddige grønne hovedganglinjer (viser 100 % frie bærepassasjer i hele kjelleren!)
    if not getattr(pb, "tech_mode", False):
        # 1) Rett gjennomgang U.01 -> U.02 -> U.11 -> U.08 Verksted (125 cm fri bredde!)
        pb.line(316, 150, 316, 800, stroke="#059669", sw=1.8, dash="6,4", opacity=0.75)
        pb.text(306, 622, "125 cm fri gang → Verksted", size=6.8, weight="800", fill="#047857", rotate=-90)
        # 2) Rett ganglinje fra U.02 -> søndre U.03 -> U.04 Bad & U.05/U.06 (130+ cm fri passasje!)
        pb.line(316, 382, 660, 382, stroke="#059669", sw=1.8, dash="6,4", opacity=0.75)
        pb.text(560, 373, "130 cm fri hovedpassasje → Bad / Stue", size=6.8, weight="800", fill="#047857")
        # 3) Fri passasje fra U.02 -> skrå dør inn i U.10 Matbod (95 cm)
        pb.line(316, 382, 160, 382, stroke="#059669", sw=1.6, dash="6,4", opacity=0.75)
        pb.line(160, 382, 85, 510, stroke="#059669", sw=1.6, dash="6,4", opacity=0.75)

    # Windows (3 HELT LIKE 120×80 cm TEK17 rømningsvinduer + 75 cm lysgrav på østveggen — 100 % linjert med 3D & 1F/2F!)
    pb.window_v(WX0 + 19, 560, 658, 38)
    pb.window_v(FX1 - 19, 140, 260, 38)    # U.04 Bad nord: 120×80 cm (Y_3d=906..1026 — rett under østvindu #1, 1,40 m klar av tilbygget!)
    pb.window_v(FX1 - 19, 545, 665, 38)    # U.05 Stue midt: 120×80 cm TEK17 rømningsvindu (Y_3d=501..621, fri åpn. >=90×60!)
    pb.window_v(FX1 - 19, 906, 1026, 38)   # U.06/U.07 Soverom sør: 120×80 cm TEK17 rømningsvindu (Y_3d=140..260, rett under østvindu #4!)

    # Exact 5 red load-bearing reference points from 1. & 2. etg
    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 7, ry_c - 7, 14, 14, fill="#dc2626", stroke="#7f1d1d", sw=1.4)

    # U.08 Verksted arbeidsbenk langs sørvegg vest (X=64..256 — 100 % klar av M10-dør til U.13 og SLUK!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(IX0 + 18, IY1 - 68, 192, 58, fill="#ffffff", stroke="#475569", sw=1.4, rx=2)
        pb.text(IX0 + 114, IY1 - 35, "Arbeidsbenk / Verktøy", size=7.4, weight="700", fill="#334155")

    # =========================================================================
    # 7. ARCHITECT'S ROOM NUMBERING (U.01–U.12) & LASER DIMENSIONS
    # =========================================================================
    pb.room_label(345, 378, "U.02 / U.12 Gang & Trapp", "~14,4 m²", "(tørr-teknisk El/Vent under trapp!)")
    pb.room_label(550, 245, "U.03 Kjøkken", "~8,4 m²", "(2,05 m bred • 145 cm foran benk)")
    pb.room_label(751, 372, "U.04 Bad", "~5,7 m²", "(1,38 × 4,11 m • 68 cm WC)")

    # Eksakte murer-mål for januar-vegg (tegnet SIST over møbler/dører for 100 % lesbarhet!)
    pb.line(XN_B1 + 2, 344, XN_BAD_W - 2, 344, stroke="#dc2626", sw=1.8)
    pb.line(XN_B1 + 2, 337, XN_B1 + 2, 351, stroke="#dc2626", sw=1.8)
    pb.line(XN_BAD_W - 2, 337, XN_BAD_W - 2, 351, stroke="#dc2626", sw=1.8)
    pb.text((XN_B1 + XN_BAD_W) / 2, 337, "205 cm (parallell)", size=9.5, weight="900", fill="#dc2626")

    pb.line(XN_BAD_E + 2, 344, IX1 - 2, 344, stroke="#dc2626", sw=1.8)
    pb.line(XN_BAD_E + 2, 337, XN_BAD_E + 2, 351, stroke="#dc2626", sw=1.8)
    pb.line(IX1 - 2, 337, IX1 - 2, 351, stroke="#dc2626", sw=1.8)
    pb.text((XN_BAD_E + IX1) / 2, 337, "138 cm", size=9.5, weight="900", fill="#dc2626")
    pb.room_label(282, 608, "U.11 Våt-teknisk", "~8,1 m²", "(VP • VVB • Akk • Vann • VBV)")
    pb.room_label(620, 555, "U.05 Stue", "~9,0 m²", "(~18 m² m/ U.03 • østvindu)")
    pb.room_label(-40, 625, "U.10 Matbod", "~9,5 m²", "(helt åpent • skrå NØ-dør)")
    pb.room_label(230, 965, "U.08 Verksted", "~12,8 m²", "(J: 3,743 • K: 2,719 • 7: 2,935)")
    pb.room_label(595, 868, "U.06/U.07 Soverom", "~13,8 m²", "(3,87 × 3,57 m • rømningsvindu Ø)")

    # =========================================================================
    # 7B. FORBEREDT SØR-KJELLER / GRUNNMUR (+3,04 m: Y=1158..1462 — KLAR FOR STOR-UTVIDELSE + SØYLEFESTE SYD-VERANDA!)
    # =========================================================================
    SY1, SY2 = FY1, FY1 + 304.0    # 1158.0 .. 1462.0 (+3,04 m sørover = 14,54 m grunnmur / 14,70 m treverk!)
    s_t = 30.0
    pb.rect(FX0, SY1, FX1 - FX0, SY2 - SY1, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(FX0 + s_t, SY1, (FX1 - FX0) - 2 * s_t, (SY2 - SY1) - s_t, fill="#f0fdf4", stroke="#334155", sw=1.5)
    # Innvendig M10 dør fra U.08 Verksted rett inn i ny U.13 Sør-kjeller (linjert langs 125 cm bærepassasje X=268!)
    pb.door(268, FY1 - 19, 90, "h_right_down", wall_t=42)
    pb.text(315, FY1 + 32, "M10 dør fra U.08", size=7.6, weight="800", fill="#047857")
    # 2 tydelige søylepunkter PÅ ny sør-grunnmur for 2. etg Syd-veranda (3,90 × 3,04 m = 11,9 m²!)
    for sx_p in (246.0, 620.0):
        pb.rect(sx_p - 10, SY2 - 22, 20, 20, fill="#dc2626", stroke="#7f1d1d", sw=1.8)
    pb.text(246, SY2 + 16, "Søyle V (Syd-veranda)", size=7.6, weight="900", fill="#dc2626")
    pb.text(620, SY2 + 16, "Søyle Ø (Syd-veranda)", size=7.6, weight="900", fill="#dc2626")
    # Klargjort søylepunkt på eksist. sørvegg for ev. HEB 220-søyle ved fremtidig Stor-utvidelse
    pb.rect(427 - 8, FY1 - 24, 16, 16, fill="#7c3aed", stroke="#ffffff", sw=1.4)
    pb.text(433, FY1 + 14, "HEB 220 søylepunkt (ev. Stor)", size=7.4, weight="800", fill="#6d28d9")
    # KLARGJØRING (IKKE ÅPNET NÅ!): 1) 120×80 østvindu i U.13 (Y=1210..1330 — linjert m/ fremt. Stor #4!) + 2) M11 (110×210) kjellerdør i SØ-hjørnet (X=700..810)!
    # 1) Klargjort utsparing / overdekning for 120×80 østvindu (Leca-fylt nå, 0 lysgrav bygges i Liten!)
    pb.rect(FX1 - s_t, 1210, s_t, 120, fill="#fef3c7", stroke="#d97706", sw=2.0, dash="6,3")
    pb.text(FX1 - 44, 1270, "Klargjort 120×80", size=6.6, weight="800", fill="#b45309", rotate=-90)
    pb.text(FX1 + 14, 1270, "Utsparing Ø (fremt. Stor #4 • 0 lysgrav nå)", size=6.6, weight="800", fill="#b45309", rotate=-90)
    # 2) Klargjort utsparing / overdekning for M11 (110×210) kjellerdør i SØ-hjørnet (X=700..810 — 70 cm klar øst for Søyle Ø!)
    pb.rect(700, SY2 - s_t, 110, s_t, fill="#fef3c7", stroke="#d97706", sw=2.0, dash="6,3")
    pb.text(755, SY2 + 16, "Klargjort M11 dør SØ (overdekning)", size=7.4, weight="900", fill="#b45309")
    # Isolert betongdekke over U.13 -> bærer 8,66 × 3,04 m skiferterrasse + 2 veranda-søyler!
    pb.room_label(433, SY1 + 122, "U.13 Forberedt Sør-kjeller", "~21,6 m²", "(+3,04 m • 7,90 × 2,74 m innv. • isolert betongdekke over)")
    pb.text(433, SY1 + 180, "Klargjort i mur: 120×80 østvindu (fremt. Stor #4) + M11 (110×210) kjellerdør i SØ-hjørnet (70 cm klar av Søyle Ø)!", size=8.0, weight="800", fill="#b45309")

    # Outer & laser dimensions
    pb.dim_h(FX0, FX1, -416, "8,50 m hovedgrunnmur (innv. L = 7,739 m • +3,04 m forberedt sør-kjeller!)", bold=True)
    pb.dim_h(WX0, FX0, -416, "2,32 m vest", color="#475569", bold=True)
    pb.dim_h(-wd, WX0, -376, "+0,76", color="#059669")

    pb.dim_v(-335, IY0, YW1_N, "4: 3,733 m", color="#b91c1c", bold=True, text_offset=-24)
    pb.dim_v(-335, YW1_S, YW2_N, "5: 2,935 m", color="#b91c1c", bold=True, text_offset=-24)
    pb.dim_v(-335, YW2_S, IY1, "6: 3,617 m", color="#b91c1c", bold=True, text_offset=-24)
    pb.dim_v(-335, SY1, SY2, "+3,04 m sør", color="#059669", bold=True, text_offset=-24)
    pb.dim_v(-395, IY0, SY2, "14,54 m grunnmur total (11,50 m eksist. + 3,04 m forberedt sør)", bold=True, text_offset=-24)

    pb.dim_v(1042, -330, 0, "3,30 m ALT 4 (~3 m innv.)", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(1042, IY0, YE1_N, "1: 4,114 m", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(1042, YE1_S, YE2_N, "2: 2,418 m", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(1042, YE2_S, IY1, "3: 3,566 m", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(1042, SY1, SY2, "+3,04 m sør-kjeller", color="#059669", bold=True, text_offset=24)
    pb.dim_v(1110, -330, SY2, "17,92 m total m/ ALT 4 nord + 3,04 m forberedt sør-kjeller", bold=True, text_offset=24)


def draw_konsolidering_loft(pb: PlanBuilder):
    """LOFT (Loftsetasje, C+32,3 / Z=5,90 m) — Låst Loftstrapp Løsning A + alle 7 Velux + høydekurver!"""
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X            # 433 cm (exact ridge, 2,38 m collar beam!)

    # Exact trigonometric X-coordinates from Snitt A (32,7°, 35 cm insulated rafters, Z_LOFT=590):
    X_KNEE_W, X_KNEE_E = 217, 649      # H = 1,20 m (knevegger -> 4,32 m bredt gulv mellom knevegger!)
    X_BRA_W, X_BRA_E = 266, 600        # NS 3940 BRA-grense (60 cm utenfor 1,90 m -> 3,34 m bred -> ~37,5 m² måleverdig BRA!)
    X_190_W, X_190_E = 326, 540        # H = 1,90 m (måleverdig takhøyde)
    X_200_W, X_200_E = 342, 524        # H = 2,00 m (full TEK17 ståhøyde -> 1,82 m bred midtsone!)

    # =========================================================================
    # 1. OUTER ROOF OVERHANG (0,60 m) + WEST CROSS-GABLE ROOF BELOW (32,7°)
    # =========================================================================
    ov = 60
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D
    wy_mid = (wy1 + wy2) / 2.0
    half_w = (wy2 - wy1) / 2.0
    roof_pts = [
        (-ov, -ov), (866 + ov, -ov), (866 + ov, tl + ov), (-ov, tl + ov),
        (-ov, wy2 + ov), (-wd - ov, wy2 + ov), (-wd - ov, wy1 - ov), (-ov, wy1 - ov),
    ]
    pb.poly(roof_pts, fill="none", stroke="#0284c7", sw=2.2, dash="12,6")
    # West cross-gable roof valley lines (meets main roof at X=203,5 -> outside west knee wall X=217!)
    pb.line(-wd - ov, wy_mid, half_w, wy_mid, stroke="#0284c7", sw=1.8, dash="10,5", opacity=0.75)
    pb.line(-ov, wy1 - ov, half_w, wy_mid, stroke="#0284c7", sw=1.8, dash="8,5", opacity=0.75)
    pb.line(-ov, wy2 + ov, half_w, wy_mid, stroke="#0284c7", sw=1.8, dash="8,5", opacity=0.75)
    pb.text(-wd / 2, wy_mid - 10, "Tverrgavl 32,7° over", size=10.5, weight="800", fill="#0369a1")
    pb.text(-wd / 2, wy_mid + 8, "Vestfløy ALT B (møne 7,63 m)", size=9.2, weight="600", fill="#475569")

    # =========================================================================
    # 2. MAIN LOFT SHELL (8,66 × 11,66 m) & ZONE FILLS
    # =========================================================================
    pb.rect(0, 0, 866, tl, fill="#334155", stroke="#0f172a", sw=3.0)
    pb.rect(wo, wo, 866 - 2 * wo, tl - 2 * wo, fill="#ffffff", stroke="#334155", sw=2.0)

    # Low eaves storage zones (Kneveggskott, H < 1,20 m: X=21..217 & X=649..845)
    pb.rect(wo, 250, X_KNEE_W - wo, tl - wo - 250, fill="#f1f5f9", opacity=0.92)
    pb.rect(X_KNEE_E, wo, 866 - wo - X_KNEE_E, tl - 2 * wo, fill="#f1f5f9", opacity=0.92)

    # Usable loft rooms between knee walls (X=217..649):
    #   - Åpen Trappehall / Kontor / Loftsstue (Y=21..790 -> null gjennomgang gjennom soverom, masse dagslys fra nordgavl + 3× øst-Velux + dobbelt Velux!)
    #   - Privat Loftsrom Sør / Ungdomsrom / Gjesterom (Y=790..1145 -> dør rett under 2,38 m mønet, sørgavl + 2× Velux!)
    Y_SOR = 790
    pb.rect(310, wo, X_KNEE_E - 310, 250 - wo, fill="#fffbeb", opacity=0.88)                     # Trappehall / Kontorkrok nord
    pb.rect(X_KNEE_W, 250, X_KNEE_E - X_KNEE_W, Y_SOR - 250, fill="#fffbeb", opacity=0.88)       # Åpen Loftsstue / Hobby / Gaming
    pb.rect(X_KNEE_W, Y_SOR, X_KNEE_E - X_KNEE_W, tl - wo - Y_SOR, fill="#ecfdf5", opacity=0.84) # Privat Loftsrom Sør

    # =========================================================================
    # 3. KNEE WALLS (H = 1,20 m) & INTERIOR PARTITION WALLS
    # =========================================================================
    pb.wall_v(X_KNEE_W, 250, tl - wo, 10, fill="#475569")      # Vest knevegg (H=1,20 m, X=217)
    pb.wall_v(X_KNEE_E, wo, tl - wo, 10, fill="#475569")       # Øst knevegg (H=1,20 m, X=649)
    pb.wall_h(X_KNEE_W, X_KNEE_E, Y_SOR, 12, fill="#334155")   # Vegg Loftsstue / Privat Loftsrom Sør

    # Door into Privat Loftsrom Sør (M9 = 80 cm, placed right under the 2,38 m ridge X=393..473 so FULL DOOR HEIGHT fits easily!)
    pb.door(393, Y_SOR, 80, "h_right_down", wall_t=12)
    # Low inspection/storage hatches (60 cm) into west & east knee-wall storage (Skottdører)
    for hy_k in [190, 560, 960]:
        pb.rect(X_KNEE_E - 6, hy_k, 12, 62, fill="#ffffff", stroke="#64748b", sw=1.4)
    for hy_k in [520, 960]:
        pb.rect(X_KNEE_W - 6, hy_k, 12, 62, fill="#ffffff", stroke="#64748b", sw=1.4)

    # =========================================================================
    # 4. LOCKED LOFTSTRAPP LØSNING A (X=27..305, Y=27..244) + REKKVERK
    # =========================================================================
    pb.rect(24, 24, 218, 222, fill="#e2e8f0", stroke="#334155", sw=2.0)
    pb.stairs_u(27, 27, 212, 212, floor=2)
    # Extended upper arrival run (X=239..305, Y=136..244)
    pb.rect(239, 136, 66, 108, fill="#fef3c7", stroke="#d97706", sw=2.2)
    for tx_l in [261, 283]:
        pb.line(tx_l, 136, tx_l, 244, stroke="#92400e", sw=1.3)
    # Arrival arrow exiting east directly onto open loft landing at X=305 (212–216 cm headroom in double Velux well!)
    pb.line(239, 190, 326, 190, stroke="#c2410c", sw=2.4)
    pb.poly([(330, 190), (319, 184), (319, 196)], fill="#c2410c", stroke="none")
    # Guardrail along east (north half) & south edges of stair opening
    pb.line(27, 246, 305, 246, stroke="#0f172a", sw=3.2)
    pb.line(242, 24, 242, 136, stroke="#0f172a", sw=3.0)
    pb.text(142, 266, "Rekkverk (Løsning A → X=3,05)", size=7.8, weight="800", fill="#c2410c")
    pb.text(132, 46, "NED 2. etg", size=9.5, weight="800", fill="#b45309")

    # =========================================================================
    # 5. ALL 7 VELUX SKYLIGHTS + BOTH 120×110 GABLE WINDOWS + CHIMNEY
    # =========================================================================
    # Both 120×110 loft gable windows (X=373..493, centered under ridge!)
    pb.window_h(373, 493, wo / 2, wo)                          # Nordgavl M12×11 (120×110)
    pb.window_h(373, 493, tl - wo / 2, wo)                     # Sørgavl M12×11 (120×110)

    # 1) STACKED DOUBLE VELUX SKYLIGHT OVER LOFT STAIR (X=65..330, Y=100..220 — Løsning A!)
    pb.rect(65, 100, 265, 120, fill="#38bdf8", stroke="#0284c7", sw=2.2, dash="8,4", opacity=0.28)
    pb.rect(65, 100, 265, 120, fill="none", stroke="#0284c7", sw=2.2, dash="8,4")
    pb.line(196, 100, 196, 220, stroke="#0284c7", sw=1.8, dash="5,3")
    pb.text(196, 92, "Dobbelt Velux (X=0,65–3,30 • +36 cm)", size=8.4, weight="800", fill="#0369a1")

    # 2) Single Velux south-west (X=165..330, Y=920..1040 — aligned w/ Spisestue/Sofastue!)
    pb.rect(165, 920, 165, 120, fill="#38bdf8", stroke="#0284c7", sw=2.0, dash="8,4", opacity=0.25)
    pb.text(248, 984, "Velux V2", size=8.4, weight="800", fill="#0369a1")

    # 3) 3 symmetrical East Velux skylights (X=536..701 — underordnet 1F/2F og linjert m/ 3 kjellervinduer!)
    for idx_e, (sy1, sy2) in enumerate([(140, 260), (523, 643), (906, 1026)], start=1):
        pb.rect(536, sy1, 165, sy2 - sy1, fill="#38bdf8", stroke="#0284c7", sw=2.0, dash="8,4", opacity=0.25)
        pb.text(618, (sy1 + sy2) / 2 + 3, f"Velux Ø{idx_e}", size=8.4, weight="800", fill="#0369a1")

    # Original chimney passing through west eaves/roof (X=135..230, Y=720..775)
    pb.rect(135, 720, 95, 55, fill="#b45309", stroke="#78350f", sw=2.6)
    pb.rect(147, 732, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.rect(189, 732, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.text(182, 710, "Orig. pipe 95×55", size=8.8, weight="800", fill="#9a3412")

    # =========================================================================
    # 6. EXACT CEILING HEIGHT CONTOUR LINES (MØNE 2,38 m • 2,00 m • NS 3940 BRA • 1,20 m)
    # =========================================================================
    pb.line(rx, -40, rx, tl + 40, stroke="#0284c7", sw=2.2, dash="14,6", opacity=0.85)
    pb.text(rx, -74, "Møne X=4,33 (hanebjelke 2,38 m fri høyde)", size=10.2, weight="800", fill="#0369a1")
    # 2,00 m headroom band (X=342 & X=524)
    pb.line(X_200_W, wo, X_200_W, tl - wo, stroke="#059669", sw=1.5, dash="6,4", opacity=0.85)
    pb.line(X_200_E, wo, X_200_E, tl - wo, stroke="#059669", sw=1.5, dash="6,4", opacity=0.85)
    pb.text(X_200_W, tl + 22, "2,00 m", size=8.4, weight="800", fill="#047857")
    pb.text(X_200_E, tl + 22, "2,00 m", size=8.4, weight="800", fill="#047857")
    # NS 3940 BRA boundary (60 cm outside 1,90 m -> X=266 & X=600)
    pb.line(X_BRA_W, wo, X_BRA_W, tl - wo, stroke="#d97706", sw=1.3, dash="4,4", opacity=0.80)
    pb.line(X_BRA_E, wo, X_BRA_E, tl - wo, stroke="#d97706", sw=1.3, dash="4,4", opacity=0.80)
    pb.text(X_BRA_W, tl + 36, "BRA", size=8.2, weight="800", fill="#b45309")
    pb.text(X_BRA_E, tl + 36, "BRA", size=8.2, weight="800", fill="#b45309")

    # =========================================================================
    # 7. SAMPLE LOFT FURNITURE (SHOWING PRACTICAL USABILITY UNDER 32,7° ROOF!)
    # =========================================================================
    if not getattr(pb, "tech_mode", False):
        # Nordre arbeids-/kontorkrok ved nordgavl-vindu + lesekrok/sovesofa under Velux Ø1
        pb.rect(368, 34, 130, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
        pb.text(433, 64, "Hjemmekontor", size=8.4, weight="700", fill="#475569")
        pb.rect(552, 134, 82, 155, fill="#ffffff", stroke="#475569", sw=1.6, rx=5)
        pb.text(593, 212, "Sovesofa", size=8.4, weight="700", fill="#475569", rotate=-90)

        # Åpen Loftsstue / Gaming / Bibliotek (Y=380..790): Sofa langs vestre knevegg + TV/gaming langs østre knevegg
        pb.rect(236, 470, 82, 200, fill="#ffffff", stroke="#475569", sw=1.8, rx=6)
        pb.rect(236, 470, 20, 200, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=3)
        pb.text(286, 570, "Sofa", size=9.2, weight="700", fill="#475569", rotate=-90)
        pb.coffee_table(356, 530, 62, 100)
        pb.rect(584, 505, 48, 150, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
        pb.text(608, 580, "TV / Gaming", size=8.2, weight="700", fill="#475569", rotate=-90)

        # Privat Loftsrom Sør (Ungdomsrom / Gjesterom, Y=790..1145): 160×190 seng under mønet + pult ved sørgavl-vindu
        pb.double_bed(353, 888, w=160, h=190, head="top")
        pb.rect(368, 1090, 130, 48, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
        pb.text(433, 1118, "Skrivepult", size=8.6, weight="700", fill="#475569")

    # Exact 5 red load-bearing reference points from 1. & 2. etg + vertical technical shaft (El+Vent) at stair south wall!
    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 7, ry_c - 7, 14, 14, fill="#dc2626", stroke="#7f1d1d", sw=1.4)
    pb.rect(48, 258, 66, 28, fill="#7c3aed", stroke="#ffffff", sw=1.4, rx=2)
    pb.text(81, 276, "Sjakt El+Vent", size=6.6, weight="800", fill="#ffffff")

    # =========================================================================
    # 8. ROOM LABELS & DIMENSIONS
    # =========================================================================
    pb.room_label(445, 292, "Trappehall / Kontor", "~10 m² BRA", "(åpen ankomst • nordgavl + Velux Ø1)")
    pb.room_label(445, 424, "Åpen Loftsstue / Hobby", "~15 m² BRA", "(~20 m² gulv • Velux Ø2 midt)")
    pb.room_label(433, 986, "Privat Loftsrom Sør", "~12,5 m² BRA", "(~15,5 m² gulv • Velux Ø3+V2 + sørgavl)")
    pb.text(118, 505, "Kneveggskott vest", size=10.5, weight="800", fill="#64748b", rotate=-90)
    pb.text(136, 505, "(H < 1,20 m • kaldt/lager)", size=8.8, weight="600", fill="#94a3b8", rotate=-90)
    pb.text(746, 505, "Kneveggskott øst", size=10.5, weight="800", fill="#64748b", rotate=-90)
    pb.text(764, 505, "(H < 1,20 m • kaldt/lager)", size=8.8, weight="600", fill="#94a3b8", rotate=-90)

    # Top width breakdown showing exact knee walls & BRA zone (clean spacing!)
    pb.dim_h(0, X_KNEE_W, -124, "2,17 m skott", color="#64748b")
    pb.dim_h(X_KNEE_W, X_KNEE_E, -124, "4,32 m mellom knevegger (3,34 m BRA)", color="#047857", bold=True)
    pb.dim_h(X_KNEE_E, 866, -124, "2,17 m skott", color="#64748b")
    pb.dim_h(0, 866, -176, "8,66 m (32,7° saltak • ~37,5 m² måleverdig BRA • ~48 m² gulv mellom knevegger)", bold=True)
    pb.dim_v(960, 0, Y_SOR, "7,90 m (åpen hall + loftsstue)", bold=True, text_offset=24)
    pb.dim_v(960, Y_SOR, tl, "3,76 m (privat rom sør)", bold=True, text_offset=24)
    pb.dim_v(1030, 0, tl, "11,66 m (0 m påbygg på loft • 6 Velux [3 Ø] + 2 gavl-vinduer)", bold=True, text_offset=24)


def write_kjeller_only():
    import subprocess
    W, H = 1920, 2380
    pb = PlanBuilder(ox=520, oy=660)
    draw_konsolidering_kjeller(pb)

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
        f'<text x="58" y="58" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — ALT 4: KJELLER (U. ETG) + MURER-VEGG NØ")}</text>',
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("ALT 4: 6,00 × 3,30 m utv. (~3,00 m innv.) full nord-kjeller • Trapp langs nordvegg (Ø→V, Z=0,00) • BH1?-kum • Rød = Januar 15 cm Leca-vegg (138 / 205 cm)")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — ALT 4 (6,00×3,30 m nord • nord-trapp Ø→V) &amp; 15 cm Leca-vegg NØ</text>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 110}" width="{W - 116}" height="82" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 76}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• ALT 4 Nord-kjeller (6,00 × 3,30 m utv. / ~3,00 m innv.): 10 trinn (Ø→V) langs nordvegg fra flatt øst-inngang Z=0,00 → U.01 (~7,8 m² m/ Ø700 BH1?-kum) + Sykkelbod (~6,1 m²)")}</text>')
    svg.append(f'<text x="90" y="{H - 46}" font-size="15" font-weight="700" fill="#b91c1c">{esc("• JANUAR MURER-RUNDE (rød vegg NØ): 15 cm Leca-våtvegg (L=4,114 m) rettes 100 % parallell & i lodd → U.04 Bad = 138 cm • U.03 Kjøkken = 205 cm • M9-åpning sør • S3 4\" soil nord")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_kjeller.svg")
    out_png = os.path.join(OUT_DIR, "plan_konsolidering_kjeller.png")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out, "--export-type=png", f"--export-filename={out_png}", "--export-width=2000"], check=True)
    print(f"Wrote {out} and {out_png}")


def write_loft_only():
    W, H = 1920, 2180
    pb = PlanBuilder(ox=530, oy=480)
    draw_konsolidering_loft(pb)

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
        f'<text x="58" y="58" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING: LOFT (LOFTSETASJE • C+32,3)")}</text>',
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Låst Loftstrapp Løsning A (X=3,05 + dobbelt Velux) • 6 takvinduer (3 symm. øst) + 2 gavl-vinduer (120×110) • 2,38 m hanebjelke • ~37,5 m² BRA")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">LOFTSETASJE — Loftsrom Nord • Loftsstue / Hobby • Loftsrom Sør • Kneveggskott øst/vest</text>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 110}" width="{W - 116}" height="82" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 76}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• Høydekurver (32,7° tak, 35 cm isolert takoppbygging): Blå = møne 2,38 m (X=4,33) • Grønn = 2,00 m ståhøyde (1,82 m bred) • Oransje = NS 3940 BRA (3,34 m bred)")}</text>')
    svg.append(f'<text x="90" y="{H - 46}" font-size="15" font-weight="600" fill="#475569">{esc("• Låst Loftstrapp Løsning A: Dobbelt stablet Velux over trapp (X=0,65–3,30) gir +36 cm ekstra frihøyde (212–216 cm) • 3 symm. Velux øst underordnet 1F/2F")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_loft.svg")
    out_png = os.path.join(OUT_DIR, "plan_konsolidering_loft.png")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    import subprocess
    subprocess.run(["inkscape", out, "--export-type=png", f"--export-filename={out_png}", "--export-width=2000"], check=True)
    print(f"Wrote {out} and {out_png}")


def write_combined_kjeller_og_loft():
    import subprocess
    W, H = 3360, 2380
    pb_k = PlanBuilder(ox=480, oy=660)
    pb_l = PlanBuilder(ox=2180, oy=520)
    draw_konsolidering_kjeller(pb_k)
    draw_konsolidering_loft(pb_l)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="142" fill="#0f172a"/>',
        f'<rect x="0" y="136" width="{W}" height="6" fill="#059669"/>',
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — LÅST ALT 4: KJELLER (U. ETG + U.13) + LOFTSETASJE")}</text>',
        f'<text x="64" y="106" font-size="21" font-weight="500" fill="#cbd5e1">{esc("ALT 4: 6,00×3,30 m nord-kjeller m/ nord-trapp Ø→V & BH1?-kum + forberedt +3,04 m U.13 sør-kjeller • Loft m/ Løsning A & 3 symm. Velux øst")}</text>',
        f'<g transform="translate({W - 115}, 71)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 10,14 0,6 -10,14" fill="#ffffff"/>'
        '<text x="0" y="29" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="860" y="196" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — ALT 4 6×3 m Nord + Forberedt +3,04 m U.13 Sør</text>',
        f'<text x="2550" y="196" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">LOFTSETASJE (C+32,3) — ~37,5 m² BRA • Løsning A • 6 Velux (3 Ø) + 2 gavl</text>',
        f'<line x1="1685" y1="168" x2="1685" y2="{H - 120}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb_k.els)
    svg.extend(pb_l.els)

    svg.append(f'<rect x="64" y="{H - 106}" width="{W - 128}" height="78" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="96" y="{H - 72}" font-size="16" font-weight="700" fill="#1e293b">{esc("• Kjeller (ALT 4): 6,00×3,30 m nord-kjeller m/ 10 trinn (Ø→V) fra flatt øst Z=0,00, Ø700 BH1?-kum + forberedt +3,04 m U.13 sør-kjeller (~21,6 m²) som bærer 2 veranda-søyler")}</text>')
    svg.append(f'<text x="96" y="{H - 44}" font-size="15.5" font-weight="600" fill="#475569">{esc("• Loft: Blå stiplet = møne 2,38 m (X=4,33) • Grønn = 2,00 m fri høyde (1,82 m bred) • Oransje = NS 3940 BRA (3,34 m bred) • Løsning A loftstrapp ut til X=3,05 • 3 symm. Velux øst")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_kjeller_og_loft.svg")
    out_png = os.path.join(OUT_DIR, "plan_konsolidering_kjeller_og_loft.png")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    print(f"Wrote {out} and {out_png}")


if __name__ == "__main__":
    write_kjeller_only()
    write_loft_only()
    write_combined_kjeller_og_loft()
