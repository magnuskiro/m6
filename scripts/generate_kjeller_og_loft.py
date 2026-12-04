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
    """KJELLER (U. etg) — 100 % synkronisert med 1946 grunnmur & Konsolidering 1. etg."""
    tl = TOTAL_L
    fw = 36                 # Eksisterende ~36–39 cm støpt betonggrunnmur
    iw = 26                 # Eksisterende bærende innvendige betongvegger i kjeller
    cw = CX_WALL            # 426,5 (sentral bærevegg N–S gjennom hele kjelleren)
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    # =========================================================================
    # 1. NORTH OVERBYGG FOOTPRINT + INNEBYGD KJELLERNEDGANG (Ø→V) + 110/210 DØR
    # =========================================================================
    px1, px2, py1 = 286, 526, -210
    # 2,40 m portal foundation outline (dashed — open over terrace/frost-free slab)
    pb.rect(px1, py1, px2 - px1, -py1, fill="#f8fafc", stroke="#94a3b8", sw=1.5, dash="6,4", opacity=0.70)
    pb.text((px1 + px2) / 2, py1 / 2 + 4, "Portal over (1.etg)", size=9.2, weight="700", fill="#64748b")
    pb.text((px1 + px2) / 2, py1 / 2 + 18, "(markisolert såle)", size=8.2, weight="600", fill="#94a3b8")

    # 3,40 × 2,10 m Kjellernedgang (X=526..866, Y=-210..0) — går ned fra øst (110/210) til kjellerdør ved X=480..570!
    ann_t = 24
    pb.rect(px2 - 46, -110, 866 - (px2 - 46), 110, fill="#334155", stroke="#0f172a", sw=2.4)
    pb.rect(px2 - 22, -96, 866 - (px2 - 22) - ann_t, 96, fill="#f1f5f9", stroke="#334155", sw=1.5)
    # North bod-strip over basement stair (dashed reference for 1.etg Utebod)
    pb.rect(px2, py1, 866 - px2, 100, fill="#fefce8", stroke="#94a3b8", sw=1.4, dash="6,4", opacity=0.65)
    pb.text(696, -162, "Utebod over (1.etg • ~3,0 m²)", size=9.0, weight="700", fill="#854d0e")
    # Basement stair flight descending Ø→V from east door landing down to lower basement landing!
    pb.basement_stairs_h(556, -94, 214, 90)
    pb.text(518, -56, "Nedre", size=8.0, weight="700", fill="#475569")
    pb.text(518, -44, "repos", size=8.0, weight="700", fill="#475569")
    pb.text(808, -50, "Øvre", size=8.0, weight="700", fill="#475569")
    pb.text(662, -18, "Kjellertrapp ned (Ø→V)", size=8.4, weight="800", fill="#334155")
    # Exterior east landing (1,30×1,30 m) + 3 steps north (reference dashed from 1.etg)
    pb.rect(866, -170, 130, 130, fill="#e2e8f0", stroke="#64748b", sw=1.4, dash="5,4", opacity=0.75)
    pb.rect(866, -245, 130, 75, fill="#f1f5f9", stroke="#64748b", sw=1.3, dash="5,4", opacity=0.75)
    pb.text(931, -104, "Utv. repos", size=7.8, weight="700", fill="#475569")
    pb.text(931, -90, "+ 3 trinn N", size=7.4, weight="600", fill="#64748b")
    pb.text(696, py1 - 14, "Innebygd kjellernedgang (3,40 m) → 110/210 østdør", size=9.6, weight="800", fill="#ea580c")

    # =========================================================================
    # 2. WEST WING FOUNDATION (X=-300..0, Y=415..822): EX. 1946 BUMP-OUT + NEW 68 cm STRIP
    # =========================================================================
    # New outer perimeter ring beam / slab-on-grade strip (-300..-232)
    pb.rect(-wd, wy1, 68, wy2 - wy1, fill="#e2e8f0", stroke="#475569", sw=2.0, dash="8,4")
    pb.text(-266, (wy1 + wy2) / 2, "Ny ringmur / såle (+68 cm)", size=8.4, weight="700", fill="#475569", rotate=-90)
    # Existing 1946 west bump-out basement wall (-232..0, Y=415..822)
    pb.rect(-232, wy1, 232 + fw, wy2 - wy1, fill="#475569", stroke="#0f172a", sw=2.8)
    pb.rect(-232 + 32, wy1 + 32, 200, (wy2 - wy1) - 64, fill="#f1f5f9", stroke="#334155", sw=1.5)
    pb.text(-116, (wy1 + wy2) / 2 - 12, "Eksist. vest-kjeller", size=9.8, weight="800", fill="#334155")
    pb.text(-116, (wy1 + wy2) / 2 + 4, "~6,8 m² (gjenbrukt)", size=8.8, weight="700", fill="#475569")
    pb.text(-116, (wy1 + wy2) / 2 + 20, "(lager / sykkel / ved)", size=8.0, weight="600", fill="#64748b")

    # =========================================================================
    # 3. MAIN 1946 CONCRETE FOUNDATION SHELL (8,66 × 11,66 m, 36 cm walls)
    # =========================================================================
    pb.rect(0, 0, 866, tl, fill="#475569", stroke="#0f172a", sw=3.0)
    pb.rect(fw, fw, 866 - 2 * fw, tl - 2 * fw, fill="#f8fafc", stroke="#334155", sw=1.8)

    # Room zone fills
    pb.rect(fw, fw, 246 - fw, 246 - fw, fill="#f1f5f9", opacity=0.95)                                  # Trapperom NV
    pb.rect(246, fw, (cw - iw / 2) - 246, EX_Y435 - iw / 2 - fw, fill="#fefce8", opacity=0.70)        # Kjellergang / Sluse
    pb.rect(fw, 246, 246 - fw, EX_Y435 - iw / 2 - 246, fill="#fefce8", opacity=0.70)                  # Kjellergang sør for trapp
    pb.rect(cw + iw / 2, fw, 866 - fw - (cw + iw / 2), EX_Y435 - iw / 2 - fw, fill="#ecfdf5", opacity=0.75)   # Grovbod / Kjellerinngang NØ
    pb.rect(cw + iw / 2, EX_Y435 + iw / 2, 866 - fw - (cw + iw / 2), EX_Y725 - iw / 2 - (EX_Y435 + iw / 2), fill="#eff6ff", opacity=0.90)  # Teknisk rom
    pb.rect(cw + iw / 2, EX_Y725 + iw / 2, 866 - fw - (cw + iw / 2), tl - fw - (EX_Y725 + iw / 2), fill="#fef3c7", opacity=0.55)            # Kjellerbod SØ
    pb.rect(fw, EX_Y435 + iw / 2, (cw - iw / 2) - fw, EX_Y725 - iw / 2 - (EX_Y435 + iw / 2), fill="#f1f5f9", opacity=0.85)                  # Verksted / Bod V
    pb.rect(fw, EX_Y725 + iw / 2, (cw - iw / 2) - fw, tl - fw - (EX_Y725 + iw / 2), fill="#fffbeb", opacity=0.90)                           # Hobbyrom / Trim SV

    # =========================================================================
    # 4. EXISTING 1946 INTERIOR LOAD-BEARING CONCRETE WALLS (X=427, Y=435, Y=725)
    # =========================================================================
    pb.wall_v(cw, fw, tl - fw, iw, fill="#334155")             # Sentral bærende kjellermur (X=427)
    pb.wall_h(fw, 866 - fw, EX_Y435, iw, fill="#334155")       # Nordre tverrmur (Y=435)
    pb.wall_h(fw, 866 - fw, EX_Y725, iw, fill="#334155")       # Søndre tverrmur (Y=725)

    # Interior stair enclosure walls (Trapp NV X=27..246, Y=27..246)
    pb.wall_v(EX_252, fw, 250, 14, fill="#475569")
    # Original chimney base (X=135..230, Y=720..775) + feieluke
    pb.rect(135, 720, 95, 55, fill="#b45309", stroke="#78350f", sw=2.6)
    pb.rect(147, 732, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.rect(189, 732, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.text(182, 792, "Orig. pipe + feieluke", size=9.2, weight="800", fill="#9a3412")

    # =========================================================================
    # 5. DOORS & BASEMENT WINDOWS (LYSGRAVER)
    # =========================================================================
    # Utvendig kjellerdør (M10 = 90 cm) fra nedre repos gjennom nord-grunnmur (X=480..570, Y=0)
    pb.door(480, fw / 2, 90, "h_right_down", wall_t=fw)
    pb.text(525, 118, "Kjellerdør (M10)", size=8.4, weight="800", fill="#047857")
    # Innvendige dører / åpninger mellom kjellerrom
    pb.door(cw, 360, 90, "v_up_left", wall_t=iw)               # Kjellergang <-> Grovbod NØ
    pb.door(cw, 550, 90, "v_up_right", wall_t=iw)              # Verksted/Gang <-> Teknisk rom
    pb.door(280, EX_Y435, 90, "h_right_down", wall_t=iw)       # Kjellergang -> Verksted V
    pb.door(280, EX_Y725, 90, "h_right_down", wall_t=iw)       # Verksted V -> Hobbyrom SV
    pb.door(cw, 850, 90, "v_up_right", wall_t=iw)              # Hobbyrom SV -> Kjellerbod SØ
    pb.door(fw / 2, 620, 90, "v_up_left", wall_t=fw)           # Verksted V -> Eksist. vest-kjeller

    # Kjellervinduer i lysgraver (60–100 cm brede topphengslede)
    pb.window_v(866 - fw / 2, 160, 240, fw)                    # Grovbod NØ øst
    pb.window_v(866 - fw / 2, 540, 620, fw)                    # Teknisk rom øst
    pb.window_v(866 - fw / 2, 920, 1000, fw)                   # Kjellerbod SØ øst
    pb.window_h(110, 210, tl - fw / 2, fw)                     # Hobbyrom SV sør
    pb.window_h(660, 760, tl - fw / 2, fw)                     # Kjellerbod SØ sør
    pb.window_v(fw / 2, 940, 1020, fw)                         # Hobbyrom SV vest

    # =========================================================================
    # 6. STAIRS, TECHNICAL EQUIPMENT & FIXTURES
    # =========================================================================
    # Innvendig U-trapp OPP til 1. etg (eksakt under 1. etg Trapp X=36..242, Y=36..242 — ren kjellertrapp uten 'OPP 2.etg'!)
    pb.rect(36, 36, 206, 206, fill="#e2e8f0", stroke="#334155", sw=1.8)
    for tx_k in [120, 144, 168, 192, 216]:
        pb.line(tx_k, 36, tx_k, 134, stroke="#64748b", sw=1.2)
        pb.line(tx_k, 144, tx_k, 242, stroke="#64748b", sw=1.2)
    pb.rect(120, 134, 122, 10, fill="#64748b")
    for wx, wy in [(72, 36), (36, 72), (36, 139), (36, 206), (72, 242)]:
        pb.line(120, 139, wx, wy, stroke="#64748b", sw=1.2)
    pb.line(236, 193, 95, 193, stroke="#0369a1", sw=2.0)
    pb.line(95, 193, 95, 85, stroke="#0369a1", sw=2.0)
    pb.line(95, 85, 232, 85, stroke="#0369a1", sw=2.0)
    pb.poly([(236, 85), (225, 79), (225, 91)], fill="#0369a1", stroke="none")
    pb.text(139, 260, "OPP 1. etg (M9 dør oppe)", size=8.6, weight="800", fill="#0369a1")

    # Vertical plumbing shaft from 1. & 2. etg at EXACT (427, 456) -> right inside Teknisk rom!
    pb.rect(cw - 7, 456, 14, 20, fill="#0284c7", stroke="#ffffff", sw=1.4, rx=2)
    pb.text(448, 469, "← Hovedrørsjakt 1F+2F", size=8.6, weight="800", fill="#0369a1", anchor="start")

    # Teknisk rom equipment (Varmepumpe/VVB, Balansert ventilasjon, Fordelerskap, Sikringsskap, Radonsug!)
    pb.rect(734, 464, 82, 74, fill="#ffffff", stroke="#0284c7", sw=1.8, rx=4)
    pb.text(775, 496, "Varmepumpe", size=8.0, weight="800", fill="#0369a1")
    pb.text(775, 510, "+ 300 L VVB", size=7.8, weight="700", fill="#0369a1")
    pb.rect(620, 464, 96, 60, fill="#ffffff", stroke="#334155", sw=1.6, rx=4)
    pb.text(668, 491, "Ventilasjon", size=8.2, weight="800", fill="#334155")
    pb.text(668, 505, "(balansert)", size=7.6, weight="600", fill="#64748b")
    pb.rect(456, 650, 120, 46, fill="#ffffff", stroke="#334155", sw=1.5, rx=3)
    pb.text(516, 677, "El-skap + Fordeler", size=8.0, weight="700", fill="#334155")
    draw_circle(pb, 636, 672, 18, fill="#fef3c7", stroke="#d97706", sw=1.6, dash=None)
    pb.text(636, 676, "Radon", size=7.4, weight="800", fill="#b45309")
    pb.text(636, 700, "Radonsug", size=7.4, weight="700", fill="#b45309")

    # Grovbod NØ: Arbeidsbenk + fryseboks + sykkel/ski
    pb.rect(748, 60, 74, 240, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(785, 180, "Reoler / Skismøring / Sykler", size=8.4, weight="700", fill="#475569", rotate=-90)
    pb.rect(584, 52, 118, 60, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)
    pb.text(643, 86, "Fryseboks", size=8.6, weight="700", fill="#475569")

    # Kjellerbod SØ: Lagringsreoler
    pb.rect(762, 760, 60, 340, fill="#ffffff", stroke="#64748b", sw=1.4, rx=3)
    pb.text(792, 930, "Lagerreoler / Sesongutstyr", size=8.6, weight="700", fill="#475569", rotate=-90)
    pb.rect(456, 1068, 180, 52, fill="#ffffff", stroke="#64748b", sw=1.4, rx=3)
    pb.text(546, 1098, "Vin / Matbod-reol", size=8.4, weight="700", fill="#475569")

    # Verksted V: Arbeidsbenk
    pb.rect(52, 464, 175, 58, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.text(139, 497, "Arbeidsbenk / Verktøy", size=8.6, weight="700", fill="#334155")

    # Hobbyrom / Trim SV: Sofakrok / treningsmatte + reol
    pb.rect(62, 860, 170, 96, fill="#ffffff", stroke="#475569", sw=1.6, rx=5)
    pb.text(147, 912, "Trim / Hobby / Bordtennis", size=8.8, weight="700", fill="#475569")

    # Subtle note on original unexcavated NE/SE bedrock corners (from 1946 plan)
    pb.line(710, fw, 866 - fw, 155, stroke="#ea580c", sw=1.4, dash="5,4")
    pb.text(792, 78, "Fjellkote?", size=7.4, weight="700", fill="#c2410c", rotate=42)

    # =========================================================================
    # 7. ROOM LABELS & DIMENSIONS
    # =========================================================================
    pb.room_label(138, 138, "Trapp", "4,8 m²")
    pb.room_label(330, 210, "Kjellergang", "8,2 m²", "(innv. + utv. adkomst)")
    pb.room_label(610, 240, "Grovbod / Inngang NØ", "14,2 m²", "(rett inn fra øst-trapp)")
    pb.room_label(626, 582, "Teknisk rom", "10,0 m²", "(VVB • Vent • El • Radon)")
    pb.room_label(610, 920, "Kjellerbod SØ", "14,6 m²", "(lager / vin / sesong)")
    pb.room_label(228, 592, "Verksted / Bod V", "9,6 m²")
    pb.room_label(228, 1020, "Hobbyrom / Trim SV", "14,2 m²")

    # Dimensions
    pb.dim_h(0, 866, -300, "8,66 m (eksist. 1946 støpt grunnmur • 5,80 m nord-overbygg over)", bold=True)
    pb.dim_h(-wd, 0, -300, "3,00 m vest", color="#059669", bold=True)
    pb.dim_v(1042, -210, 0, "2,10 m nord", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(1042, 0, EX_Y435, "4,35 m", bold=True, text_offset=24)
    pb.dim_v(1042, EX_Y435, EX_Y725, "2,90 m", bold=True, text_offset=24)
    pb.dim_v(1042, EX_Y725, tl, "4,41 m", bold=True, text_offset=24)
    pb.dim_v(1110, 0, tl, "11,66 m (totalt ~82 m² kjeller + ~6,8 m² vest-kjeller)", bold=True, text_offset=24)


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
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Gjenbruker 1946 støpt grunnmur & bærevegger • Innebygd kjellernedgang NØ (110/210 østdør) • Teknisk rom ved rørsjakt • ~82 m² + 6,8 m² vest")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — Teknisk rom • Grovbod NØ • Kjellerbod SØ • Verksted V • Hobby/Trim SV</text>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 110}" width="{W - 116}" height="82" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 76}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• Adkomst: Både innvendig U-trapp fra 1. etg Privat Hall (NV) OG utvendig innebygd kjellernedgang (Ø→V) via sentrert 110/210 østdør")}</text>')
    svg.append(f'<text x="90" y="{H - 46}" font-size="15" font-weight="600" fill="#475569">{esc("• Teknisk rom samlet rett under 1F/2F rørsjakt (4,27, 4,56): Varmepumpe/VVB, balansert ventilasjon, el-skap, gulvvarme-fordeler og radonsug")}</text>')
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
        f'<text x="860" y="196" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — ~82 m² + 6,8 m² vest • Teknisk • Grovbod NØ • Verksted • Hobby</text>',
        f'<text x="2550" y="196" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">LOFTSETASJE (C+32,3) — ~37,5 m² BRA • Løsning A • 7 Velux + 2 gavl-vinduer</text>',
        f'<line x1="1685" y1="168" x2="1685" y2="{H - 120}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb_k.els)
    svg.extend(pb_l.els)

    svg.append(f'<rect x="64" y="{H - 106}" width="{W - 128}" height="78" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="96" y="{H - 72}" font-size="16" font-weight="700" fill="#1e293b">{esc("• Kjeller: Gjenbruker 1946 støpte ytter- og bærevegger (X=4,27, Y=4,35, Y=7,25) • Innvendig trapp NV + utvendig innebygd kjellernedgang NØ (110/210 østdør) • Teknisk rom ved rørsjakt")}</text>')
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
