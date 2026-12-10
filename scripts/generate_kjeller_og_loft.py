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
    """KJELLER (U. etg) — 100 % MILLIMETER-EKSAKTE EKSISTERENDE 1946-VEGGER (målt direkte fra plan_eksisterende_kjeller_10e.jpg)!
    Hovedgrunnmur: 8,50 × 11,50 m (sentrert i 8,66 × 11,66 m 1.etg -> X=8..858, Y=8..1158, veggtykkelse 38 cm).
    Eksist. vest-utstikk U.01: 2,32 × 3,94 m (X=-224..8, Y=425..819).
    Null betongriving — kun 2 nye tilkoblinger:
      1) Ny innvendig U-trapp i NV (lander rett i nordenden av eksist. U.03: X=48..228, Y=48..242 -> passer eksakt i 185 cm bredde!)
      2) Ny innebygd kjellernedgang Ø→V i NØ (eksist. nordvindu i U.05 ved X=492..590 sages ned til ny M10 kjellerdør, helt klar av Ikke utgravd NØ!)"""
    tl = TOTAL_L
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    # Exact 1946 foundation outer & inner boundaries (850 × 1150 cm centered in 866 × 1166 cm -> +8 cm inset)
    FX0, FX1 = 8, 858       # 850 cm outer foundation E-W
    FY0, FY1 = 8, 1158      # 1150 cm outer foundation N-S
    IX0, IX1 = 46, 820      # Inner foundation faces (38 cm outer walls)
    IY0, IY1 = 46, 1120

    # =========================================================================
    # 1. NORTH OVERBYGG FOOTPRINT + INNEBYGD KJELLERNEDGANG (Ø→V)
    # =========================================================================
    px1, px2, py1 = 286, 526, -210
    pb.rect(px1, py1, px2 - px1, -py1, fill="#f8fafc", stroke="#94a3b8", sw=1.5, dash="6,4", opacity=0.70)
    pb.text((px1 + px2) / 2, py1 / 2 + 4, "Portal over (1.etg)", size=9.2, weight="700", fill="#64748b")
    pb.text((px1 + px2) / 2, py1 / 2 + 18, "(markisolert såle)", size=8.2, weight="600", fill="#94a3b8")

    # 3,40 × 2,10 m Kjellernedgang (X=526..866) -> nedre repos rett foran eksist. U.05-vindu (X=492..590) -> NY M10 kjellerdør!
    ann_t = 24
    pb.rect(476, -110, 866 - 476, 118, fill="#334155", stroke="#0f172a", sw=2.4)
    pb.rect(500, -96, 866 - 500 - ann_t, 104, fill="#f1f5f9", stroke="#334155", sw=1.5)
    pb.rect(px2, py1, 866 - px2, 100, fill="#fefce8", stroke="#94a3b8", sw=1.4, dash="6,4", opacity=0.65)
    pb.text(696, -162, "Utebod over (1.etg • ~3,0 m²)", size=9.0, weight="700", fill="#854d0e")
    pb.basement_stairs_h(572, -94, 198, 90)
    pb.text(536, -56, "Nedre", size=8.0, weight="700", fill="#475569")
    pb.text(536, -44, "repos", size=8.0, weight="700", fill="#475569")
    pb.text(808, -50, "Øvre", size=8.0, weight="700", fill="#475569")
    pb.text(672, -16, "8 trinn ned (Ø→V)", size=8.2, weight="800", fill="#047857")
    pb.rect(866, -170, 130, 130, fill="#cbd5e1", stroke="#475569", sw=1.4, dash="5,4", opacity=0.78)
    pb.rect(866, -245, 130, 75, fill="#f1f5f9", stroke="#64748b", sw=1.3, dash="5,4", opacity=0.75)
    pb.text(931, -108, "Repos -0,54 m", size=7.6, weight="700", fill="#334155")
    pb.text(931, -93, "3 trinn NED + sluk", size=7.2, weight="600", fill="#0369a1")
    pb.text(696, py1 - 14, "Innebygd kjellernedgang (3,40 m) → 110/210 østdør", size=9.6, weight="800", fill="#ea580c")

    # =========================================================================
    # 2. NEW +76 cm WEST RING BEAM & EXISTING EXTERIOR STAIRWELL OUTLINE
    # =========================================================================
    # Ny ringmur/såle ytterst under 3,00 m vest-fløy (-300..-224)
    pb.rect(-wd, wy1, 76, wy2 - wy1, fill="#e2e8f0", stroke="#475569", sw=1.8, dash="8,4")
    pb.text(-262, (wy1 + wy2) / 2, "Ny ringmur / såle (+76 cm)", size=8.0, weight="700", fill="#475569", rotate=-90)
    # Eksisterende utvendig kjellernedgang / trappesjakt utenfor U.08 (1 350 mm, stiplet som på 10e)
    pb.rect(-224, 819, 232, 135, fill="#f8fafc", stroke="#64748b", sw=1.5, dash="7,4", opacity=0.80)
    pb.text(-108, 882, "Gl. utv. nedgang", size=8.4, weight="700", fill="#64748b")
    pb.text(-108, 896, "(1,35 m • gjenfylles/terrasse)", size=7.2, weight="600", fill="#94a3b8")

    # Subtle dashed 1. etg outer timber frame (8,66 × 11,66 m) showing exact 8 cm panel overhang over 8,50 × 11,50 m foundation
    pb.rect(0, 0, 866, tl, fill="none", stroke="#94a3b8", sw=1.2, dash="6,4")

    # =========================================================================
    # 3. EXACT 1946 CONCRETE FOUNDATION SHELL (8,50 × 11,50 m + U.01 2,32 × 3,94 m)
    # =========================================================================
    # Main 850 × 1150 foundation body
    pb.rect(FX0, FY0, FX1 - FX0, FY1 - FY0, fill="#475569", stroke="#0f172a", sw=2.6)
    # U.01 west bump-out (232 × 394 cm: X=-224..8, Y=425..819)
    pb.rect(-224, 425, 232 + 38, 394, fill="#475569", stroke="#0f172a", sw=2.6)

    # Clear main interior cavity
    pb.rect(IX0, IY0, IX1 - IX0, IY1 - IY0, fill="#f8fafc", stroke="none")

    # Exact existing 1946 room fills (100 % exact polygons matching 10e!)
    # U.03 Bod (9,1 m²: X=46..231, Y=46..538)
    pb.rect(46, 46, 185, 492, fill="#f1f5f9", opacity=0.95)
    # U.04 Husholdningsrom (9,6 m²: stepped SE corner around thick U.04/U.06 wall!)
    pb.poly([(241, 46), (442, 46), (442, 413), (417, 413), (417, 538), (241, 538)], fill="#fefce8", stroke="none", opacity=0.88)
    # U.05 Husholdningsrom / Ny Inngang NØ (7,8 m²: X=473..674, Y=46..434)
    pb.rect(473, 46, 201, 388, fill="#ecfdf5", opacity=0.88)
    # U.06 Bod / Teknisk (9,7 m²: wraps under NØ Ikke utgravd!)
    pb.poly([(448, 444), (674, 444), (674, 485), (820, 485), (820, 721), (448, 721)], fill="#eff6ff", stroke="none", opacity=0.92)
    # U.02 Gang (4,8 m²: X=141..417, Y=548..721)
    pb.rect(141, 548, 276, 173, fill="#fffbeb", opacity=0.92)
    # U.01 Eksist. rom / gl. trapperom (7,1 m²: L-shaped cavity around NW solid block!)
    pb.poly([(-73, 463), (8, 463), (8, 570), (115, 570), (115, 779), (-186, 779), (-186, 572), (-73, 572)], fill="#f1f5f9", stroke="none", opacity=0.95)
    # U.08 Eksist. Vaskerom (10,0 m²: steps up under U.02 & chimney!)
    pb.poly([(46, 819), (141, 819), (141, 769), (228, 769), (228, 753), (342, 753), (342, 1120), (46, 1120)], fill="#e0f2fe", stroke="none", opacity=0.78)
    # U.08 raised south laundry plinth (white strip Y=1017..1120 as on 10e)
    pb.rect(46, 1017, 296, 103, fill="#ffffff", stroke="#94a3b8", sw=1.1)
    # U.07 Rulle- og tørkerom (12,9 m²: wraps around SØ Ikke utgravd rectangle!)
    pb.poly([(355, 753), (820, 753), (820, 842), (674, 842), (674, 1120), (355, 1120)], fill="#fef3c7", stroke="none", opacity=0.60)

    # =========================================================================
    # 4. BOTH EXACT 'IKKE UTGRAVD' RECTANGLES + U.01 NW CONCRETE BOX (100 % 10e!)
    # =========================================================================
    # 1) NØ Ikke utgravd (X=674..820, Y=46..485 — rectangular block along east wall!)
    pb.rect(674, 46, 146, 439, fill="#ffffff", stroke="#475569", sw=1.8)
    pb.line(713, 46, 713, 449, stroke="#64748b", sw=1.2, dash="7,5")
    pb.line(713, 449, 820, 449, stroke="#64748b", sw=1.2, dash="7,5")
    pb.line(820, 46, 674, 485, stroke="#475569", sw=1.2)
    pb.text(747, 250, "Ikke utgravd", size=9.4, weight="800", fill="#334155", rotate=-71)

    # 2) SØ Ikke utgravd (X=674..820, Y=842..1120 — rectangular block along east wall!)
    pb.rect(674, 842, 146, 278, fill="#ffffff", stroke="#475569", sw=1.8)
    pb.line(713, 881, 713, 1120, stroke="#64748b", sw=1.2, dash="7,5")
    pb.line(713, 881, 820, 881, stroke="#64748b", sw=1.2, dash="7,5")
    pb.line(820, 842, 674, 1120, stroke="#475569", sw=1.2)
    pb.text(747, 982, "Ikke utgravd", size=9.0, weight="800", fill="#334155", rotate=-62)

    # 3) U.01 NW corner masonry box (exact from 10e: X=-208..-90, Y=441..533 inside concrete frame)
    pb.rect(-208, 441, 118, 92, fill="#ffffff", stroke="#475569", sw=1.5)
    pb.text(-149, 491, "Eksist. sjakt", size=7.2, weight="600", fill="#64748b")

    # =========================================================================
    # 5. 100 % MILLIMETER-EXACT EXISTING 1946 INTERIOR CONCRETE WALLS (0 RIVING!)
    # =========================================================================
    wall_c = "#475569"
    wall_s = "#0f172a"
    # 1) U.03 / U.04 tynn skillevegg (X=231..241, 10 cm)
    pb.rect(231, 46, 10, 492, fill=wall_c, stroke=wall_s, sw=1.2)
    # 2) U.04 / U.05 tykk bæremur (X=442..473, 31 cm, Y=46..444)
    pb.rect(442, 46, 31, 398, fill=wall_c, stroke=wall_s, sw=1.6)
    # 3) U.04+U.02 / U.06 forskutt tykk bæremur (X=417..448, 31 cm, Y=413..721 — eksakt 25 cm sprang!)
    pb.rect(417, 413, 31, 308, fill=wall_c, stroke=wall_s, sw=1.6)
    # Clean seamless concrete merge between the two jogged bearing walls
    pb.rect(442, 414, 7, 30, fill=wall_c, stroke="none")
    # 4) U.05 / U.06 skillevegg (Y=434..444, 10 cm, X=448..674)
    pb.rect(448, 434, 226, 10, fill=wall_c, stroke=wall_s, sw=1.2)
    # 5) U.03 / U.01 tykk vegg-stubbe (X=46..141, Y=538..570, 32 cm) + U.03+U.04 / U.02 vegg (X=141..417, Y=538..548, 10 cm)
    pb.rect(8, 538, 133, 32, fill=wall_c, stroke=wall_s, sw=1.6)
    pb.rect(141, 538, 276, 10, fill=wall_c, stroke=wall_s, sw=1.2)
    # 6) U.01 østvegg mot U.02 & U.08 (X=115..141, 26 cm, Y=570..819) + U.01 sørvegg mot U.08 (X=46..141, Y=779..819, 40 cm)
    pb.rect(115, 570, 26, 249, fill=wall_c, stroke=wall_s, sw=1.6)
    pb.rect(46, 779, 95, 40, fill=wall_c, stroke=wall_s, sw=1.6)
    # Clean open west connection into U.01 (removing main west wall stroke where U.01 opens at Y=570..779)
    pb.rect(6, 571, 42, 207, fill="#f1f5f9", stroke="none")
    # 7) U.02+U.06 / U.08+U.07 tykk bæremur (Y=721..753, 32 cm, X=228..820)
    pb.rect(228, 721, 592, 32, fill=wall_c, stroke=wall_s, sw=1.6)
    # 8) U.08 / U.07 skillevegg (X=342..355, 13 cm, Y=753..1120)
    pb.rect(342, 753, 13, 367, fill=wall_c, stroke=wall_s, sw=1.2)

    # Original chimney base (EXACT 10e position: X=141..228, Y=721..769, two flues!)
    pb.rect(141, 721, 87, 48, fill="#b45309", stroke="#78350f", sw=2.2)
    pb.rect(154, 733, 24, 24, fill="#fef3c7", stroke="#78350f", sw=1.6)
    pb.rect(191, 733, 24, 24, fill="#fef3c7", stroke="#78350f", sw=1.6)
    pb.text(184, 785, "Orig. pipe + feieluke", size=8.4, weight="800", fill="#9a3412")

    # =========================================================================
    # 6. EXACT EXISTING DOORS & WINDOWS (10e) + ONLY 1 NEW DOOR (U.05 NORD)
    # =========================================================================
    # NY M10 kjellerdør (X=492..582) — eksisterende U.05 nordvindu (492..590) sages rett ned til døråpning!
    pb.door(492, 27, 90, "h_right_down", wall_t=40)
    pb.text(552, 132, "NY kjellerdør M10", size=8.0, weight="800", fill="#047857")
    pb.text(552, 144, "(eksist. vindu sages ned)", size=7.0, weight="600", fill="#059669")

    # Eksisterende innvendige kjellerdører (100 % eksakte koordinater & slagretning fra 10e!):
    pb.door(228, 543, 87, "h_left_up", wall_t=12)              # U.02 -> U.03 (X=141..228)
    pb.door(277, 543, 87, "h_right_up", wall_t=12)             # U.02 -> U.04 (X=277..364)
    pb.door(619, 439, 86, "h_left_up", wall_t=12)              # U.06 -> U.05 (X=533..619)
    pb.door(128, 572, 88, "v_down_left", wall_t=28)            # U.01 -> U.02 (Y=572..660)
    pb.door(432, 675, 88, "v_up_left", wall_t=33)              # U.02 -> U.06 (Y=587..675)
    pb.door(249, 737, 88, "h_right_up", wall_t=34)             # U.02 -> U.08 (X=249..337)
    pb.door(348, 978, 88, "v_up_left", wall_t=15)              # U.08 -> U.07 (Y=890..978)
    # Eksisterende vest-kjellerdør i U.08 (Y=824..912)
    pb.door(27, 912, 88, "v_up_right", wall_t=40)

    # Eksisterende kjellervinduer (100 % eksakte posisjoner fra 10e — 0 sørvinduer!):
    pb.window_h(66, 164, 27, 38)                               # U.03 nord (98 cm)
    pb.window_h(244, 346, 27, 38)                              # U.04 nord (102 cm)
    pb.window_v(839, 182, 280, 38)                             # Ikke utgravd NØ øst (98 cm)
    pb.window_v(839, 614, 711, 38)                             # U.06 øst (97 cm)
    pb.window_v(-205, 627, 725, 38)                            # U.01 vest (98 cm)

    # =========================================================================
    # 7. NEW NW INTERIOR STAIR (IN EX. U.03) + TECHNICAL GEAR (IN EX. U.06)
    # =========================================================================
    # Ny innvendig U-trapp OPP til 1. etg (X=48..228, Y=48..242 -> passer eksakt i 185 cm bredde av U.03!)
    pb.rect(48, 48, 180, 194, fill="#e2e8f0", stroke="#334155", sw=1.8)
    for tx_k in [122, 143, 164, 185, 206]:
        pb.line(tx_k, 48, tx_k, 140, stroke="#64748b", sw=1.2)
        pb.line(tx_k, 150, tx_k, 242, stroke="#64748b", sw=1.2)
    pb.rect(122, 140, 106, 10, fill="#64748b")
    for wx, wy in [(82, 48), (48, 84), (48, 145), (48, 206), (82, 242)]:
        pb.line(122, 145, wx, wy, stroke="#64748b", sw=1.2)
    pb.line(222, 196, 98, 196, stroke="#0369a1", sw=2.0)
    pb.line(98, 196, 98, 94, stroke="#0369a1", sw=2.0)
    pb.line(98, 94, 218, 94, stroke="#0369a1", sw=2.0)
    pb.poly([(222, 94), (211, 88), (211, 100)], fill="#0369a1", stroke="none")
    pb.text(138, 260, "NY trapp OPP 1.etg", size=8.2, weight="800", fill="#0369a1")
    pb.text(138, 272, "(passer i 185 cm U.03!)", size=7.2, weight="600", fill="#0284c7")

    # Vertical plumbing shaft from 1F + 2F at (427, 456) -> right along U.06 NW bearing wall!
    pb.rect(427, 456, 18, 22, fill="#0284c7", stroke="#ffffff", sw=1.4, rx=2)
    pb.text(456, 471, "← Rørsjakt 1F+2F", size=7.8, weight="800", fill="#0369a1", anchor="start")

    # Teknisk utstyr plassert rett i eksist. U.06 Bod (0 veggriving, klar av dører og østvindu!)
    pb.rect(726, 496, 84, 72, fill="#ffffff", stroke="#0284c7", sw=1.5, rx=4)
    pb.text(768, 528, "Varmepumpe", size=7.6, weight="800", fill="#0369a1")
    pb.text(768, 542, "+ 300 L VVB", size=7.4, weight="700", fill="#0369a1")
    pb.rect(624, 496, 94, 56, fill="#ffffff", stroke="#334155", sw=1.4, rx=4)
    pb.text(671, 522, "Ventilasjon", size=7.8, weight="800", fill="#334155")
    pb.text(671, 535, "(balansert)", size=7.2, weight="600", fill="#64748b")
    pb.rect(466, 668, 118, 42, fill="#ffffff", stroke="#334155", sw=1.4, rx=3)
    pb.text(525, 693, "El-skap + Fordeler", size=7.6, weight="700", fill="#334155")
    draw_circle(pb, 622, 689, 15, fill="#fef3c7", stroke="#d97706", sw=1.5, dash=None)
    pb.text(622, 692, "Radon", size=7.0, weight="800", fill="#b45309")

    # Eksist. sluk & dobbel vaskekum på sokkel i U.08 Vaskerom (100 % eksakte koordinater fra 10e!)
    draw_circle(pb, 195, 845, 16, fill="#ffffff", stroke="#0284c7", sw=1.5, dash=None)
    pb.text(195, 874, "Eksist. sluk", size=7.4, weight="700", fill="#0369a1")
    pb.rect(128, 1046, 141, 72, fill="#f8fafc", stroke="#475569", sw=1.5, rx=2)
    pb.rect(136, 1054, 60, 56, fill="#ffffff", stroke="#64748b", sw=1.2, rx=2)
    pb.rect(202, 1054, 60, 56, fill="#ffffff", stroke="#64748b", sw=1.2, rx=2)
    pb.text(198, 1036, "Eksist. dobbel vaskekum", size=7.4, weight="700", fill="#475569")

    # =========================================================================
    # 8. EXISTING 1946 ROOM LABELS (U.01 – U.08, EXACT 10e AREAS!) & DIMENSIONS
    # =========================================================================
    pb.room_label(-52, 704, "U.01 Eksist. rom", "7,1 m²", "(gl. trapp fjernet)")
    pb.room_label(138, 366, "U.03 Bod + Trapp", "9,1 m²", "(185 × 492 cm)")
    pb.room_label(342, 238, "U.04 Husholdn.", "9,6 m²", "(eksist. vegger)")
    pb.room_label(574, 245, "U.05 Inngang NØ", "7,8 m²", "(ny dør i eksist. vindu)")
    pb.room_label(242, 592, "U.02 Gang", "4,8 m²", "(knutepunkt)")
    pb.room_label(595, 606, "U.06 Bod / Teknisk", "9,7 m²", "(VVB • Vent • El)")
    pb.room_label(166, 954, "U.08 Vaskerom", "10,0 m²", "(eksist. sluk/kum)")
    pb.room_label(514, 920, "U.07 Rulle-/tørkerom", "12,9 m²", "(eksist. kjellerbod)")

    # Exact 10e dimensions (Top, Left matching 10e printed dims, and Right)
    pb.dim_h(FX0, FX1, -300, "8,50 m eksist. grunnmur (8,66 m 1.etg • 100 % beholdte 1946-vegger)", bold=True)
    pb.dim_h(-224, FX0, -300, "2,32 m vest", color="#475569", bold=True)
    pb.dim_h(-wd, -224, -264, "+0,76", color="#059669")

    # Left dimension chain — 100 % identical to printed 10e numbers (4 170 / 3 940 / 1 350 / 2 040 = 11 500 mm)!
    pb.dim_v(-335, FY0, 425, "4,17 m", color="#475569", text_offset=-24)
    pb.dim_v(-335, 425, 819, "3,94 m", color="#475569", text_offset=-24)
    pb.dim_v(-335, 819, 954, "1,35 m", color="#475569", text_offset=-24)
    pb.dim_v(-335, 954, FY1, "2,04 m", color="#475569", text_offset=-24)
    pb.dim_v(-388, FY0, FY1, "11,50 m eksist. grunnmur (10e)", bold=True, text_offset=-24)

    # Right dimension chain
    pb.dim_v(1042, -210, 0, "2,10 m nord", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(1042, FY0, 444, "4,36 m", bold=True, text_offset=24)
    pb.dim_v(1042, 444, 737, "2,93 m", bold=True, text_offset=24)
    pb.dim_v(1042, 737, FY1, "4,21 m", bold=True, text_offset=24)
    pb.dim_v(1110, FY0, FY1, "11,50 m grunnmur (11,66 m 1.etg • 0 betongriving • ~71 m² utgravd)", bold=True, text_offset=24)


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
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("100 % beholdte 1946 kjellervegger (U.01–U.08) & Ikke utgravd fjell • Kun ny innv. trapp i U.03 + ny kjellerdør inn i U.05 • Teknisk i U.06")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — 100 % beholdte 1946-vegger (U.01–U.08) • 0 betongriving!</text>',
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
        f'<text x="860" y="196" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">KJELLER (U. ETG) — 100 % beholdte 1946-vegger (U.01–U.08) • 0 betongriving</text>',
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
