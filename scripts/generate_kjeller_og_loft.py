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
    """KJELLER (U. etg) — Basert på A-10PS U. Etg plan (plan_kjeller_malsatt.jpg, rotert 90° med Nord = OPP),
    MINUS 2,31 m syd-tilbygg (U.09 + søndre del av U.07/U.08 fjernet -> 8,50 × 11,50 m hovedgrunnmur),
    MED oppdatert trapperom U.12 som matcher eksakt U-trapp fra 1. etg (Kjeller M9 sør -> vest-repos -> lander NØ inn i U.02)
    OG vår innebygde kjellernedgang NØ (3 trinn NED -> Repos -0,54 m m/ sluk -> 8 trinn ned Ø→V -> M10 dør inn i U.03)!"""
    tl = TOTAL_L
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    # Exact A-10PS outer & inner foundation boundaries (minus 2,31 m south extension: 8,50 × 11,50 m!)
    FX0, FX1 = 8, 858       # 850 cm outer foundation E-W
    FY0, FY1 = 8, 1158      # 1150 cm outer foundation N-S (13 810 - 2 310 = 11 500 mm!)
    IX0, IX1 = 47, 819      # Inner foundation faces (390 mm outer concrete walls from A-10PS!)
    IY0, IY1 = 47, 1119

    # =========================================================================
    # 1. FULL KJELLER UNDER HELE NORD-TILBYGGET (5,95 × 2,10 m: X=271..866, Y=-210..8!)
    # =========================================================================
    px1, px2, py1 = 271, 526, -210
    ann_t = 30  # 30 cm isolert betong-/Leca-grunnmur rundt hele 5,95 × 2,10 m nord-tilbygget!
    pb.rect(px1, py1, 866 - px1, -py1 + 8, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(px1 + ann_t, py1 + ann_t, 866 - px1 - 2 * ann_t, -py1 + 8 - ann_t, fill="#f0fdf4", stroke="#334155", sw=1.5)
    # Vestlig del under 1.etg portal = fullverdig U.01 Kjellerentré / Bod Nord (~4,9 m², X=301..560, Y=-180..8) -> M10 dør rett inn i U.02!
    pb.rect(px1 + ann_t, py1 + ann_t, 560 - (px1 + ann_t), -py1 + 8 - ann_t, fill="#ecfdf5", stroke="none", opacity=0.95)
    # Nordre bodstripe langs nordvegg øst (Y=-180..-96, ~2,3 m²) under Utebod 1.etg (lagring/fryser/sykkel!)
    pb.rect(560, py1 + ann_t, 836 - 560, 84, fill="#fefce8", stroke="none", opacity=0.88)
    pb.line(560, -96, 836, -96, stroke="#475569", sw=2.0)
    pb.text(698, -142, "Lagring / Bod under utebod (~2,3 m²)", size=8.0, weight="700", fill="#854d0e")
    # 8 innvendige kjellertrinn NED (Ø→V: X=564..770, Y=-94..-4) fra senket 110/210 østdør til full kjellerhøyde i U.01!
    pb.basement_stairs_h(564, -94, 206, 90)
    pb.text(803, -50, "Øvre", size=8.0, weight="700", fill="#475569")
    pb.text(668, -16, "8 trinn ned (Ø→V)", size=8.2, weight="800", fill="#047857")
    pb.room_label(430, -95, "U.01 Kjellerentré", "~4,9 m²", "(full kjeller under portal)")
    # Utvendig nedtrappet repos (3 trinn NED -> -0,54 m m/ sluk) utenfor senket 110/210 østdør
    pb.rect(866, -170, 130, 130, fill="#cbd5e1", stroke="#475569", sw=1.4, dash="5,4", opacity=0.78)
    pb.rect(866, -245, 130, 75, fill="#f1f5f9", stroke="#64748b", sw=1.3, dash="5,4", opacity=0.75)
    pb.text(931, -108, "Repos -0,54 m", size=7.6, weight="700", fill="#334155")
    pb.text(931, -93, "3 trinn NED + sluk", size=7.2, weight="600", fill="#0369a1")
    pb.dim_h(px1, 866, -246, "5,95 m full kjeller under hele nord-tilbygget (~9,5 m² netto)", color="#ea580c", bold=True)

    # =========================================================================
    # 2. NEW +77 cm WEST RING BEAM & REMOVED SOUTH EXTENSION NOTE
    # =========================================================================
    # Ny ringmur/såle ytterst under 3,00 m vest-fløy (-300..-223)
    pb.rect(-wd, wy1, 77, wy2 - wy1, fill="#e2e8f0", stroke="#475569", sw=1.8, dash="8,4")
    pb.text(-262, (wy1 + wy2) / 2, "Ny ringmur / såle (+77 cm)", size=8.0, weight="700", fill="#475569", rotate=-90)
    # Subtle dashed 1. etg outer timber frame (8,66 × 11,66 m)
    pb.rect(0, 0, 866, tl, fill="none", stroke="#94a3b8", sw=1.2, dash="6,4")

    # =========================================================================
    # 3. CONCRETE FOUNDATION SHELL (A-10PS MINUS 2,31 m SYD-TILBYGG!)
    # =========================================================================
    # Main 850 × 1150 foundation body
    pb.rect(FX0, FY0, FX1 - FX0, FY1 - FY0, fill="#475569", stroke="#0f172a", sw=2.6)
    # U.10 West wing basement (A-10PS: 4 370 mm inner N-S × 1 920 mm inner E-W -> outer X=-223..8, Y=345..822!)
    pb.rect(-223, wy1, 231 + 39, wy2 - wy1, fill="#475569", stroke="#0f172a", sw=2.6)

    # Clear main interior cavity + U.10 interior cavity
    pb.rect(IX0, IY0, IX1 - IX0, IY1 - IY0, fill="#f8fafc", stroke="none")
    pb.rect(-184, wy1 + 39, 192 + 40, (wy2 - wy1) - 78, fill="#f1f5f9", stroke="none")

    # Exact A-10PS room fills (rotated 90° CW: N=top, E=right, S=bottom, W=left, minus 2,31 m south extension!)
    # U.12 Trapperom NV (250 × 373 cm = 9,3 m²: X=47..297, Y=47..420)
    pb.rect(47, 47, 250, 373, fill="#eff6ff", opacity=0.92)
    # U.02 Gang / Knutepunkt (141 × 373 cm = 5,2 m²: X=307..448, Y=47..420)
    pb.rect(307, 47, 141, 373, fill="#fffbeb", opacity=0.92)
    # U.03 Soverom / Kontor NØ (198 × 251 cm = 5,0 m²: X=460..658, Y=47..298 — skjermet, eget rom!)
    pb.rect(460, 47, 198, 251, fill="#f0fdf4", opacity=0.92)
    # U.04 Bod NØ (121 × 251 cm = 3,0 m²: X=698..819, Y=47..298 — excavated per A-10PS!)
    pb.rect(698, 47, 121, 251, fill="#f1f5f9", opacity=0.95)
    # U.05 Kjøkken (L-shape: X=460..819, Y=451..693 + north alcove X=460..658, Y=308..451 + X=698..819, Y=308..451 -> ~13,0 m²!)
    pb.poly([(460, 308), (658, 308), (658, 451), (819, 451), (819, 693), (460, 693)], fill="#fefce8", stroke="none", opacity=0.90)
    pb.rect(698, 308, 121, 143, fill="#fefce8", opacity=0.90)
    # U.11 Teknisk rom (X=47..429, Y=451..745 -> ~7,5 m², rett ved rørsjakt & pipe!)
    pb.rect(47, 451, 382, 294, fill="#e0f2fe", opacity=0.82)
    # U.10 Kjellerrom Vest (192 × 437 cm = 8,4 m² + passasje ~10,5 m²: X=-184..47, Y=384..783)
    pb.rect(-184, wy1 + 39, 231, (wy2 - wy1) - 78, fill="#f1f5f9", opacity=0.95)
    # U.08 Kjellerrom / Vaskerom SV (382 × 343 cm = ~13,1 m²: X=47..429, Y=776..1119 — A-10PS minus 2,31 m south!)
    pb.rect(47, 776, 382, 343, fill="#e0f2fe", opacity=0.70)
    # U.06 Kjellerrom SØ (359 × 395 cm = ~14,2 m²: X=460..819, Y=724..1119 — A-10PS U.06+U.07 minus 2,31 m south!)
    pb.rect(460, 724, 359, 395, fill="#fef3c7", opacity=0.65)

    # =========================================================================
    # 4. A-10PS INTERIOR STRUCTURAL & PARTITION WALLS (EXACT MILLIMETER GRID!)
    # =========================================================================
    wall_c = "#475569"
    wall_s = "#0f172a"
    # Vertical (N-S) walls:
    # 1) U.12 / U.02 vegg (100 mm: X=297..307, Y=47..420)
    pb.rect(297, 47, 10, 373, fill=wall_c, stroke=wall_s, sw=1.2)
    # 2) U.02 / U.03+U.05 skillevegg (123 mm: X=448..460, Y=47..420)
    pb.rect(448, 47, 12, 373, fill=wall_c, stroke=wall_s, sw=1.2)
    # 3) U.03 / U.04 tykk vegg (399 mm fra A-10PS: X=658..698, Y=47..298)
    pb.rect(658, 47, 40, 251, fill=wall_c, stroke=wall_s, sw=1.6)
    # 4) Hoved bærevegg midt (311 mm fra A-10PS: X=429..460, Y=420..1119)
    pb.rect(429, 420, 31, 699, fill=wall_c, stroke=wall_s, sw=1.6)

    # Horizontal (E-W) walls:
    # 5) U.03+U.04 / U.05 vegg (100 mm: Y=298..308, X=460..819)
    pb.rect(460, 298, 359, 10, fill=wall_c, stroke=wall_s, sw=1.2)
    # 6) Bæremur nord/midt (311 mm fra A-10PS: Y=420..451, X=47..460)
    pb.rect(47, 420, 413, 31, fill=wall_c, stroke=wall_s, sw=1.6)
    # 7) Bæremur øst U.05 / U.06 (311 mm fra A-10PS: Y=693..724, X=460..819)
    pb.rect(460, 693, 359, 31, fill=wall_c, stroke=wall_s, sw=1.6)
    # 8) Bæremur vest U.11 / U.08 (311 mm fra A-10PS: Y=745..776, X=47..429)
    pb.rect(47, 745, 382, 31, fill=wall_c, stroke=wall_s, sw=1.6)

    # Clean open west connection into U.10 (between U.11 and U.10 at Y=460..690)
    pb.rect(6, 460, 43, 220, fill="#f1f5f9", stroke="none")
    pb.text(28, 570, "Åpning U.10", size=7.2, weight="700", fill="#64748b", rotate=-90)

    # Original 2-flue chimney base (EXACT position: X=141..228, Y=715..763)
    pb.rect(141, 715, 87, 48, fill="#b45309", stroke="#78350f", sw=2.2)
    pb.rect(154, 727, 24, 24, fill="#fef3c7", stroke="#78350f", sw=1.6)
    pb.rect(191, 727, 24, 24, fill="#fef3c7", stroke="#78350f", sw=1.6)
    pb.text(184, 704, "Orig. 2-løps pipe + feieluke", size=8.0, weight="800", fill="#9a3412")

    # =========================================================================
    # 5. DOORS & WINDOWS (A-10PS + NY M10 KJELLERDØR RETT INN I U.02 GANG!)
    # =========================================================================
    # NY M10 kjellerdør (X=338..428) — RETT inn i U.02 Gang fra nedre repos (null inngrep i bærevegger eller U.03)!
    pb.door(338, 27, 90, "h_right_down", wall_t=40)
    pb.text(377, 134, "M10 dør", size=8.0, weight="800", fill="#047857")
    pb.text(377, 146, "(utv. inngang)", size=6.8, weight="600", fill="#059669")

    # Innvendige kjellerdører (iht. A-10PS + åpen forbindelse fra ny trapp U.12 til U.02!):
    pb.rect(295, 56, 14, 96, fill="#eff6ff", stroke="none")    # Åpen 96 cm utstigning fra U.12 trapp rett inn i U.02!
    pb.door(454, 150, 86, "v_down_right", wall_t=14)           # U.02 -> U.03 Soverom / Kontor
    pb.door(706, 303, 86, "h_right_up", wall_t=12)             # U.05 -> U.04
    pb.door(454, 325, 86, "v_down_right", wall_t=14)           # U.02 -> U.05 Kjøkken
    pb.door(325, 435, 88, "h_right_down", wall_t=33)           # U.02 -> U.11 Teknisk rom
    pb.door(445, 560, 88, "v_down_right", wall_t=33)           # U.11 -> U.05 Kjøkken
    pb.door(275, 760, 88, "h_right_down", wall_t=33)           # U.11 -> U.08
    pb.door(445, 820, 88, "v_down_right", wall_t=33)           # U.08 -> U.06

    # Kjellervinduer (beholdte 1946/A-10PS vinduer — 0 sørvinduer):
    pb.window_h(95, 195, 27, 39)                               # U.12 nord (trapperom)
    pb.window_h(505, 605, 27, 39)                              # U.03 nord (Soverom / Kontor — dagslys!)
    pb.window_v(838, 130, 225, 39)                             # U.04 øst
    pb.window_v(838, 530, 625, 39)                             # U.05 øst (Kjøkken)
    pb.window_v(838, 890, 985, 39)                             # U.06 øst
    pb.window_v(-203, 540, 638, 39)                            # U.10 vest

    # =========================================================================
    # 6. EXACT 1. ETG U-TRAPP IN U.12 (MATCHES 1F STAIR 100 %!)
    #    1. etg: Kjeller M9 (X=252, Y=155..245) -> Sør-løp vestover -> Vest-repos -> Nord-løp østover -> LANDER NØ i U.12 (X=240, Y=47..145)!
    # =========================================================================
    pb.rect(48, 48, 192, 202, fill="#dbeafe", stroke="#1e40af", sw=2.0)
    # Horizontal flights (north flight Y=48..144, south flight Y=154..250, center stringer Y=144..154)
    for tx_k in [124, 146, 168, 190, 212, 234]:
        pb.line(tx_k, 48, tx_k, 144, stroke="#475569", sw=1.2)
        pb.line(tx_k, 154, tx_k, 250, stroke="#475569", sw=1.2)
    pb.rect(124, 144, 116, 10, fill="#475569")
    # West winder/landing turn (X=48..124, Y=48..250)
    for wx, wy in [(84, 48), (48, 86), (48, 149), (48, 212), (84, 250)]:
        pb.line(124, 149, wx, wy, stroke="#475569", sw=1.2)
    # Arrow showing walking UP to 1. etg (enter at NE X=240, Y=96 -> go WEST -> turn SOUTH -> go EAST up to Kjeller M9!)
    pb.line(240, 96, 98, 96, stroke="#1d4ed8", sw=2.2)
    pb.line(98, 96, 98, 202, stroke="#1d4ed8", sw=2.2)
    pb.line(98, 202, 234, 202, stroke="#1d4ed8", sw=2.2)
    pb.poly([(238, 202), (226, 195), (226, 209)], fill="#1d4ed8", stroke="none")
    pb.text(144, 268, "OPP 1. etg (Kjeller M9)", size=8.4, weight="800", fill="#1d4ed8")
    pb.text(144, 281, "(lander i NØ rett mot U.02!)", size=7.2, weight="700", fill="#0284c7")
    pb.text(172, 384, "Fri bodplass under trapp (~4,0 m²)", size=7.6, weight="700", fill="#475569")

    # Vertical plumbing shaft from 1F + 2F at (427, 456) -> right inside U.11 Teknisk rom!
    pb.rect(410, 456, 18, 22, fill="#0284c7", stroke="#ffffff", sw=1.4, rx=2)
    pb.text(404, 471, "Rørsjakt 1F+2F →", size=7.4, weight="800", fill="#0369a1", anchor="end")

    # Teknisk utstyr samlet i U.11 Teknisk rom (rett ved rørsjakt og pipe!)
    pb.rect(58, 464, 92, 66, fill="#ffffff", stroke="#0284c7", sw=1.5, rx=4)
    pb.text(104, 494, "Varmepumpe", size=7.4, weight="800", fill="#0369a1")
    pb.text(104, 507, "+ 300 L VVB", size=7.2, weight="700", fill="#0369a1")
    pb.rect(158, 464, 96, 54, fill="#ffffff", stroke="#334155", sw=1.4, rx=4)
    pb.text(206, 489, "Ventilasjon", size=7.6, weight="800", fill="#334155")
    pb.text(206, 502, "(balansert)", size=7.0, weight="600", fill="#64748b")
    pb.rect(58, 632, 118, 42, fill="#ffffff", stroke="#334155", sw=1.4, rx=3)
    pb.text(117, 657, "El-skap + Fordeler", size=7.4, weight="700", fill="#334155")
    draw_circle(pb, 198, 653, 15, fill="#fef3c7", stroke="#d97706", sw=1.5, dash=None)
    pb.text(198, 656, "Radon", size=7.0, weight="800", fill="#b45309")

    # Kjøkkeninnredning (L-benk øst + sør) i U.05 Kjøkken (~13,0 m²)!
    pb.rect(756, 456, 60, 232, fill="#ffffff", stroke="#475569", sw=1.4)
    pb.rect(556, 630, 200, 60, fill="#ffffff", stroke="#475569", sw=1.4)
    pb.rect(764, 548, 44, 58, fill="#e0f2fe", stroke="#0284c7", sw=1.1, rx=2)
    pb.text(786, 581, "Vask", size=7.0, weight="700", fill="#0369a1")
    pb.rect(624, 638, 62, 44, fill="#f1f5f9", stroke="#334155", sw=1.2, rx=2)
    pb.text(655, 664, "Komfyr", size=7.0, weight="700", fill="#334155")

    # Skrivepult / Seng i U.03 Soverom / Kontor (198 × 251 cm)
    pb.rect(544, 66, 106, 52, fill="#ffffff", stroke="#475569", sw=1.3, rx=2)
    pb.text(597, 96, "Pult / Seng", size=7.0, weight="700", fill="#475569")

    # Eksist. sluk & dobbel vaskekum i U.08 SV
    draw_circle(pb, 195, 845, 16, fill="#ffffff", stroke="#0284c7", sw=1.5, dash=None)
    pb.text(195, 874, "Eksist. sluk", size=7.4, weight="700", fill="#0369a1")
    pb.rect(128, 1040, 141, 70, fill="#f8fafc", stroke="#475569", sw=1.5, rx=2)
    pb.rect(136, 1048, 60, 54, fill="#ffffff", stroke="#64748b", sw=1.2, rx=2)
    pb.rect(202, 1048, 60, 54, fill="#ffffff", stroke="#64748b", sw=1.2, rx=2)
    pb.text(198, 1030, "Vaskekum / Vask", size=7.4, weight="700", fill="#475569")

    # =========================================================================
    # 7. A-10PS ROOM LABELS (MINUS 2,31 m SYD-TILBYGG!) & EXACT DIMENSIONS
    # =========================================================================
    pb.room_label(172, 316, "U.12 Trapperom", "9,3 m²", "(250 × 373 cm)")
    pb.room_label(377, 265, "U.02 Gang", "5,2 m²", "(innv. + utv. inngang)")
    pb.room_label(559, 196, "U.03 Sov / Kontor", "5,0 m²", "(198 × 251 cm)")
    pb.room_label(758, 175, "U.04 Bod", "3,0 m²", "(utgravd NØ)")
    pb.room_label(618, 540, "U.05 Kjøkken", "~13,0 m²", "(L-kjøkken + spiseplass)")
    pb.room_label(280, 588, "U.11 Teknisk rom", "7,5 m²", "(VVB • Vent • El • Radon)")
    pb.room_label(-88, 585, "U.10 Kjeller Vest", "~10,5 m²", "(192 × 437 cm)")
    pb.room_label(238, 945, "U.08 Vask / Rom SV", "~13,1 m²", "(382 × 343 cm)")
    pb.room_label(640, 920, "U.06 Kjellerrom SØ", "~14,2 m²", "(359 × 395 cm)")

    # Exact 5 red load-bearing reference points from 1. & 2. etg
    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 7, ry_c - 7, 14, 14, fill="#dc2626", stroke="#7f1d1d", sw=1.4)

    # Exact A-10PS dimensions (minus 2,31 m south extension!)
    pb.dim_h(FX0, FX1, -300, "8,50 m hovedgrunnmur (A-10PS • 8,66 m 1.etg • 0 m syd-tilbygg)", bold=True)
    pb.dim_h(-223, FX0, -300, "2,31 m vest", color="#475569", bold=True)
    pb.dim_h(-wd, -223, -264, "+0,77", color="#059669")

    # Left dimension chain
    pb.dim_v(-335, FY0, wy1, "3,37 m", color="#475569", text_offset=-24)
    pb.dim_v(-335, wy1, wy2, "4,77 m (U.10)", color="#475569", text_offset=-24)
    pb.dim_v(-335, wy2, FY1, "3,36 m", color="#475569", text_offset=-24)
    pb.dim_v(-388, FY0, FY1, "11,50 m grunnmur (A-10PS minus 2,31 m syd-tilbygg!)", bold=True, text_offset=-24)

    # Right dimension chain
    pb.dim_v(1042, -210, 0, "2,10 m nord", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(1042, FY0, 435, "4,27 m", bold=True, text_offset=24)
    pb.dim_v(1042, 435, 709, "2,74 m", bold=True, text_offset=24)
    pb.dim_v(1042, 709, FY1, "4,49 m", bold=True, text_offset=24)
    pb.dim_v(1110, FY0, FY1, "11,50 m hovedgrunnmur + 2,10 m nord-kjeller (~90 m² netto)", bold=True, text_offset=24)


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
    pb.text(-wd / 2, wy_mid + 8, "Vest-veranda (møne 7,41 m)", size=9.2, weight="600", fill="#475569")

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

    # 3) 4 East Velux skylights (X=536..701 — 100 % aligned w/ all 4 east window axes!)
    for idx_e, (sy1, sy2) in enumerate([(140, 260), (450, 570), (596, 716), (906, 1026)], start=1):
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

    # Exact 5 red load-bearing reference points from 1. & 2. etg (vertical structural alignment reference on Loft!)
    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 7, ry_c - 7, 14, 14, fill="#dc2626", stroke="#7f1d1d", sw=1.4)

    # =========================================================================
    # 8. ROOM LABELS & DIMENSIONS
    # =========================================================================
    pb.room_label(445, 292, "Trappehall / Kontor", "~10 m² BRA", "(åpen ankomst • nordgavl + Velux Ø1)")
    pb.room_label(445, 424, "Åpen Loftsstue / Hobby", "~15 m² BRA", "(~20 m² gulv • 2× Velux Ø)")
    pb.room_label(433, 986, "Privat Loftsrom Sør", "~12,5 m² BRA", "(~15,5 m² gulv • 2× Velux + sørgavl)")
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
    pb.dim_v(1030, 0, tl, "11,66 m (0 m påbygg på loft • 7 Velux + 2 gavl-vinduer)", bold=True, text_offset=24)


def write_kjeller_only():
    W, H = 1920, 2180
    pb = PlanBuilder(ox=520, oy=580)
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
        f'<text x="58" y="58" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING: KJELLER (U. ETG)")}</text>',
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("A-10PS grunnlag (uten 2,31 m syd-tilbygg) • Full kjeller under hele 5,95 × 2,10 m nord-tilbygget (U.01 → U.02) • U.03 Sov/Kontor • U.05 Kjøkken • U.11 Teknisk")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — A-10PS grunnlag (minus syd-tilbygg) • Inngang rett i U.02</text>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 110}" width="{W - 116}" height="82" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 76}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• Full kjeller under hele nord-tilbygget (5,95 × 2,10 m): U.01 Kjellerentré (~4,9 m²) + lagring (~2,3 m²) + 8 trinn (Ø→V) → M10 dør rett inn i U.02 Gang")}</text>')
    svg.append(f'<text x="90" y="{H - 46}" font-size="15" font-weight="600" fill="#475569">{esc("• Romfordeling: U.03 Soverom / Kontor (nordvindu) • U.05 Kjøkken (~13 m²) • U.11 Teknisk rom (VVB/Vent/El/Radon ved rørsjakt) • U.08 Vask SV • U.06 SØ")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_kjeller.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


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
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Låst Loftstrapp Løsning A (X=3,05 + dobbelt Velux) • 7 takvinduer + 2 gavl-vinduer (120×110) • 2,38 m hanebjelke • ~37,5 m² måleverdig BRA")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">LOFTSETASJE — Loftsrom Nord • Loftsstue / Hobby • Loftsrom Sør • Kneveggskott øst/vest</text>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 110}" width="{W - 116}" height="82" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 76}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• Høydekurver (32,7° tak, 35 cm isolert takoppbygging): Blå = møne 2,38 m (X=4,33) • Grønn = 2,00 m ståhøyde (1,82 m bred) • Oransje = NS 3940 BRA (3,34 m bred)")}</text>')
    svg.append(f'<text x="90" y="{H - 46}" font-size="15" font-weight="600" fill="#475569">{esc("• Låst Loftstrapp Løsning A: Dobbelt stablet Velux over trapp (X=0,65–3,30) gir +36 cm ekstra frihøyde (212–216 cm) ved øvre utstigning mot X=3,05")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_loft.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def write_combined_kjeller_og_loft():
    W, H = 3360, 2180
    pb_k = PlanBuilder(ox=480, oy=580)
    pb_l = PlanBuilder(ox=2180, oy=480)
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
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING: KJELLER (U. ETG) + LOFT (LOFTSETASJE)")}</text>',
        f'<text x="64" y="106" font-size="21" font-weight="500" fill="#cbd5e1">{esc("Komplett 4-etasjers dokumentasjon synkronisert med 1. & 2. etg: 1946 kjeller + innebygd nedgang Ø→V • Loft m/ Løsning A, 7 Velux & eksakte høydekurver")}</text>',
        f'<g transform="translate({W - 115}, 71)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 10,14 0,6 -10,14" fill="#ffffff"/>'
        '<text x="0" y="29" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="860" y="196" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — A-10PS grunnlag (minus syd-tilbygg) + 1. etg trapp U.12</text>',
        f'<text x="2550" y="196" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">LOFTSETASJE (C+32,3) — ~37,5 m² BRA • Løsning A • 7 Velux + 2 gavl-vinduer</text>',
        f'<line x1="1685" y1="168" x2="1685" y2="{H - 120}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb_k.els)
    svg.extend(pb_l.els)

    svg.append(f'<rect x="64" y="{H - 106}" width="{W - 128}" height="78" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="96" y="{H - 72}" font-size="16" font-weight="700" fill="#1e293b">{esc("• Kjeller: 100 % eksakte 1946-vegger fra 10e (8,50×11,50 m grunnmur • U.01–U.08 • begge Ikke utgravd) • Innv. trapp i U.03 + ny M10 dør i eksist. U.05-vindu • Teknisk i U.06")}</text>')
    svg.append(f'<text x="96" y="{H - 44}" font-size="15.5" font-weight="600" fill="#475569">{esc("• Loft: Blå stiplet = møne 2,38 m (X=4,33) • Grønn = 2,00 m fri høyde (1,82 m bred) • Oransje = NS 3940 BRA (3,34 m bred) • Løsning A loftstrapp ut til X=3,05 under dobbelt Velux")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_kjeller_og_loft.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    write_kjeller_only()
    write_loft_only()
    write_combined_kjeller_og_loft()
