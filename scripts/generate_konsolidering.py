#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plans for Myrteveien 6 —
UTKAST «KONSOLIDERING» (Rev 6 for 1. etg / Rev 8 for 2. etg):

ALL LATEST USER REFINEMENTS INTEGRATED:
  1. Sov / Kontor 1.etg enlarged to 13,5 m² (4,11 × 3,28 m, Y=435..775):
     - Fits 180×200 double bed + TWO 50×42 cm nightstands (one on each side!) + 2,20 m wardrobe + desk!
     - Kjøkken remains generous 15,0 m² (Y=775..1145) w/ 3,90 m tall-cabinet wall + 2,0×1,0 m island!
  2. Built-in Garderobe / Vask / Sko (3,4 m², 2,25 × 1,52 m) south of stair (X=21..252, Y=250..415):
     - Replaces the impractical recessed TV niche! Explicit dimensions & m² shown!
     - Houses combo washer/dryer + utility sink + 1,65 m bench/shoes/coats BEFORE the glass door (0 clash w/ glass door!)
     - Sits directly beneath 2.etg Bod/Vask (easy vertical plumbing!).
     - Clean straight 2,30 m TV wall on south face (Y=415) facing Stue!
  3. More private Sov + Bad zone (ZERO walking over shoes in the morning!):
     - All outdoor shoes/coats live on the WEST side (in Garderobe / Vask / Sko 3,4 m²).
     - Sov / Kontor M10 door moved east (X=520..610, Y=435) — 1 step (30 cm) from Bad 1.etg M10 door (X=618, Y=330..420)!
     - Entry sightline from 1.etg EI60 door (X=377) aims straight at the 135 cm glass door to Stue — NOT into bedroom!
  4. 100 % clean 2-mannsbolig division in 1.etg north:
     - Felles sluse (2,5 m², X=252..445, Y=21..165) w/ main door + open stair OPP 2.etg + 1.etg M10 EI60 door.
     - Compact functional WC (1,6 m², 1,15 × 1,37 m, outward door -> room for workwear / 3-yr-old).
     - Spacious Privat Hall (10,1 m², Ø 1,50 m turning circle) + private basement stair door.
     - 9,4 m² Bad 1.etg w/ BOTH 176×76 bathtub + 100×100 walk-in shower + 1,50 m double vanity + Ø 1,50 m circle.
  5. West wing (1F Stue) & matching West Veranda (2F):
     - 4,07 × 2,80 m (Y=415..822) -> 100 % REUSES BOTH existing north (Y=415) AND south (Y=822) foundations of 1946 west bump-out!
     - Gives 11,4 m² functional west veranda in 2.etg directly on top of 1.etg Stue roof!
     - Closed fireplace wall flushes cleanly from Y=822 into chimney (0 roundabout!).
  6. 2.etg (Rev 8):
     - Built-in 1,75 m family/seasonal wardrobe opening east into entry hall + 3,8 m² Bod/Vask.
     - Existing 1946 walls drawn as orange dashed overlay in BOTH floors.

Outputs:
  - assets/images/drawings/plan_konsolidering_1etg.svg
  - assets/images/drawings/plan_konsolidering_2etg.svg
  - assets/images/drawings/plan_konsolidering.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166          # 100 % original main house length (0 m nord, 0 m syd!)
WALL_OUT = 21           # Existing 1946 21 cm outer walls (8 240 mm interior width)
RIDGE_X = 433           # Exact geometric house center / roof ridge (4,33 | 4,33 m)
CX_WALL = 426.5         # 150 mm center load-bearing wall: X=419..434 -> EXACT 3 980 mm west & 4 110 mm east!
EX_252 = 252            # Existing N-S wall NW (Y=20..435): Stair / Hall east wall (1F)
EX_470 = 470            # Existing N-S load-bearing wall north (Y=20..435): REUSED for WC west wall (1F) & Hovedsov (2F)!
EX_Y435 = 435           # Existing north cross load-bearing wall (Y=435)
EX_Y725 = 725           # Existing south cross load-bearing wall (Y=725) — KEPT 100 % INTACT between Sov/Kontor & Kjøkken!
SOV3_X = 528            # Soverom 3 west wall in 2.etg (9 cm clear east of centered M16×23 160 cm south door X=353..513 -> 9,5 m²!)

# West wing (1F Stue) & matching West Veranda (2F): +70 cm nordover (4,77 × 3,00 m -> 4,35 m innv. stue, 14,3 m² Vest-veranda, 3,45|4,77|3,44 m!)
# 210×80 cm skyvedørsskap (X=172..252, Y=264..474) vendt ØST mot Privat Hall, glassdør 135 cm flyttet til Y=484, plassen vest for skapet blir Stue (~28,9 m²)!
WEST_Y1 = 345
WEST_Y2 = 822
WEST_D = 300
WMID_W = (WEST_Y1 + WEST_Y2) / 2.0   # 583,5 cm (0,5 cm fra husets midtakse 583!)


def draw_circle(pb: PlanBuilder, cx, cy, r, fill="none", stroke="#0284c7", sw=1.3, dash="5,4"):
    px, py = pb.p(cx, cy)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')


def draw_basement_stairs_east(pb: PlanBuilder, x, y, w, h, steps=10):
    """Open exterior basement stair along north wall descending EAST (left -> right) toward basement door."""
    pb.rect(x, y, w, h, fill="#e2e8f0", stroke="#64748b", sw=1.8)
    sw = w / steps
    for i in range(1, steps):
        pb.line(x + i * sw, y, x + i * sw, y + h, stroke="#64748b", sw=1.4)
    ax1, ay = pb.p(x + 18, y + h / 2)
    ax2, _ = pb.p(x + w - 20, y + h / 2)
    pb.path(f"M {ax1:.1f} {ay:.1f} L {ax2:.1f} {ay:.1f}", stroke="#334155", sw=2.4)
    pb.path(f"M {ax2 - 12:.1f} {ay - 9:.1f} L {ax2:.1f} {ay:.1f} L {ax2 - 12:.1f} {ay + 9:.1f}", stroke="#334155", sw=2.4)


def draw_existing_walls_overlay(pb: PlanBuilder, floor=1):
    """Draw exact 1946 existing walls as orange dashed overlay (structural walls bold, demolished light walls subtle)."""
    col = "#ea580c"
    # Primary existing structural / load-bearing walls (bold orange dashed)
    struct_segs = [
        (20, 435, 846, 435),     # Existing north cross load-bearing wall (Y=435)
        (230, 725, 846, 725),    # Existing south cross load-bearing wall (Y=725, meets chimney!)
        (470, 20, 470, 435),     # Existing N-S load-bearing wall north (X=470 -> REUSED for WC 1F & Hovedsov 2F!)
        (427, 435, 427, 725),    # Existing center ridge wall (X=427)
        (252, 20, 252, 435),     # Existing NW wall (X=252)
    ]
    # Lighter demolished non-structural partition walls around old stair/bath (subtle thin dashed)
    light_segs = [
        (20, 202, 252, 202),     # Old Bad south wall
        (138, 435, 138, 720),    # Old Trapperom east wall north of chimney
        (20, 562, 138, 562),     # Old Gang / Bod divider
        (20, 815, 138, 815),     # Old Trapperom south wall
    ]
    if floor == 1:
        pb.line(-228, 415, 0, 415, stroke=col, sw=2.4, dash="9,5", opacity=0.78)
        pb.line(-228, 415, -228, 822, stroke=col, sw=2.4, dash="9,5", opacity=0.78)
        pb.line(-228, 822, 0, 822, stroke=col, sw=2.4, dash="9,5", opacity=0.78)
        pb.text(-114, 484, "Eksist. 1946-mur (Y=4,15..8,22 m) • ny nord-mur Y=3,45", size=8.6, weight="700", fill="#c2410c")

    for x1, y1, x2, y2 in light_segs:
        pb.line(x1, y1, x2, y2, stroke=col, sw=1.5, dash="6,6", opacity=0.45)
    for x1, y1, x2, y2 in struct_segs:
        pb.line(x1, y1, x2, y2, stroke=col, sw=2.4, dash="9,5", opacity=0.80)

    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 6, ry_c - 6, 12, 12, fill="#dc2626", stroke="#7f1d1d", sw=1.2)


def draw_konsolidering_floor1(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D
    sy_sov = EX_Y725    # KEEP existing load-bearing wall Y=725 intact between Sov/Kontor & Kjøkken!

    SLUSE_X = EX_470    # REUSES exact existing 1946 load-bearing wall X=470 between Felles sluse & WC!
    SLUSE_Y = 140       # ONE straight continuous EI60 wall Y=140 across Felles sluse AND compact WC (1,4 m²)!
    WC_Y = 140          # Compact WC pushed north to flush w/ SLUSE_Y=140 (1,21 × 1,12 m = 1,4 m²) -> Benk/Skap BACK in Hall!
    STAIR_Y = 258       # Stair south wall (+8 cm -> 105 cm vegg mellom sluse & trapp = full M9 (90 cm) kjellerdør + marginer!)
    WC_X2 = 604         # Compact functional WC: 1,21 × 1,12 m = 1,4 m² (reuses X=470 on west, WC on east wet wall!)
    BAD_X = 604         # Clean west wall of Bad 1.etg (south of shower niche) -> EXACT 121 cm (>=120 cm!) Skofri Sov/Bad!
    BAD_ALCOVE_Y = 245  # Bad 1.etg NW shower niche (Y=147..239 = 92 cm clear -> 90×120 walk-in rain shower!)
    SOV_NORTH_Y = 365   # Bad 1.etg south wall (Y=365 -> efficient 9,1 m² Bad & FULL 13,0 m² Sov/Kontor!)
    PRIVACY_Y = 358     # Extended X=470 privacy screen (+15 cm north: Y=358..435 = 77 cm shield — blocks sightline from door & stair to Sov!) -> 107 cm opening!

    # =========================================================================
    # 1. OUTDOOR SLATE TERRACES (NV + 1,50 m VEST-PLATTING + SV SOLKROK + 4,00 m SØR)
    # =========================================================================
    WEST_SLATE = 150    # 1,50 m sammenhengende skiferplatting langs vestveggen (binder sammen NV + SV!)
    pb.rect(-wd - WEST_SLATE, 0, WEST_SLATE, tl + 400, fill="#e2e8f0", stroke="#64748b", sw=1.8)
    for gy in range(44, tl + 400, 48):
        pb.line(-wd - WEST_SLATE, gy, -wd, gy, stroke="#cbd5e1", sw=1.0)
    for gx in range(-wd - WEST_SLATE + 50, -wd, 50):
        pb.line(gx, 0, gx, tl + 400, stroke="#cbd5e1", sw=1.0)
    pb.text(-wd - WEST_SLATE / 2, (wy1 + wy2) / 2, "Skiferplatting vest (1,50 m)", size=10.0, weight="800", fill="#475569", rotate=-90)

    pb.rect(-wd, 0, wd, wy1, fill="#e2e8f0", stroke="#64748b", sw=1.8)
    for gy in range(44, wy1, 46):
        pb.line(-wd, gy, 0, gy, stroke="#cbd5e1", sw=1.0)
    for gx in range(-wd + 56, 0, 56):
        pb.line(gx, 0, gx, wy1, stroke="#cbd5e1", sw=1.0)
    pb.text(-wd / 2, wy1 / 2 - 12, "SKIFERPLATTING NV", size=12.5, weight="800", fill="#475569")
    pb.text(-wd / 2, wy1 / 2 + 8, "(3,00 × 3,45 m = 10,4 m²)", size=10.5, weight="600", fill="#64748b")

    terrace_pts = [
        (-wd, wy2), (0, wy2), (0, tl), (866, tl),
        (866, tl + 400), (-wd, tl + 400),
    ]
    pb.poly(terrace_pts, fill="#e2e8f0", stroke="#64748b", sw=1.8)
    for gy in range(wy2 + 48, tl + 400, 48):
        x_end = 0 if gy < tl else 866
        pb.line(-wd, gy, x_end, gy, stroke="#cbd5e1", sw=1.0)
    for gx in range(-wd + 56, 866, 56):
        y_start = wy2 if gx < 0 else tl
        pb.line(gx, y_start, gx, tl + 400, stroke="#cbd5e1", sw=1.0)
    # Outdoor lounge furniture in the sunny sheltered SV solkrok (3,00 × 3,44 m = 10,3 m²!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(-262, wy2 + 22, 196, 70, fill="#ffffff", stroke="#475569", sw=1.5, rx=6, opacity=0.92)
        pb.rect(-262, wy2 + 22, 196, 18, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=3, opacity=0.92)
        pb.rect(-218, wy2 + 118, 114, 56, fill="#ffffff", stroke="#475569", sw=1.4, rx=5, opacity=0.92)
        pb.rect(-262, wy2 + 202, 62, 62, fill="#ffffff", stroke="#475569", sw=1.4, rx=8, opacity=0.92)
        pb.rect(-128, wy2 + 202, 62, 62, fill="#ffffff", stroke="#475569", sw=1.4, rx=8, opacity=0.92)
    pb.text(-wd / 2, tl - 34, "Lun solkrok SV (10,3 m²)", size=11.5, weight="800", fill="#334155")
    pb.text(-wd / 2, tl - 18, "(3,00 × 3,44 m skifer)", size=9.8, weight="600", fill="#64748b")
    pb.text(433, tl + 354, "SKIFERTERRASSE SØR — 4,00 m dyp (isolert betongdekke over ny sør-kjeller Y=11,66..14,70 m!)", size=13.5, weight="800", fill="#334155")
    pb.text(433, tl + 376, "(HC-terskel <= 2,5 cm + drensrist • klargjort grunnmur for fremtidig +3,04 m Stor-utvidelse!)", size=11.0, weight="600", fill="#64748b")

    # FORBEREDT GRUNNMUR / KJELLERDEKKE SØR (+3,04 m: X=0..866, Y=1166..1470 -> fremtidig STOR-sørvegg!)
    pb.rect(8, tl, 850, 304, fill="none", stroke="#dc2626", sw=2.2, dash="10,6")
    pb.text(118, tl + 322, "Ny sør-grunnmur (+3,04 m • Y=14,70)", size=9.6, weight="800", fill="#dc2626")
    # Klargjorte utsparinger i U.13-mur under terrasse (IKKE åpnet nå!): 120×80 østvindu (Y=1210..1330) + M11 dør SØ (X=700..810)
    pb.line(858, 1210, 858, 1330, stroke="#d97706", sw=4.0, dash="6,3")
    pb.text(880, 1270, "Klargj. 120×80 Ø", size=7.2, weight="800", fill="#b45309", rotate=-90)
    pb.line(700, tl + 304, 810, tl + 304, stroke="#d97706", sw=4.0, dash="6,3")
    pb.text(755, tl + 322, "Klargj. M11 dør SØ (U.13)", size=8.0, weight="800", fill="#b45309")

    # STØRRE SYD-VERANDA 2. ETG (3,90 × 3,04 m = 11,9 m²): 2 SØYLER LANDER RETT PÅ NY SØR-GRUNNMUR (Y=14,62 m)!
    sv_w, sv_d = 390, 304
    sv_x = int(rx - sv_w / 2)   # 238..628
    pb.rect(sv_x, tl, sv_w, sv_d, fill="none", stroke="#059669", sw=2.2, dash="8,5")
    # 2 veranda posts landing squarely on the new south basement foundation wall!
    pb.rect(sv_x + 8, tl + sv_d - 22, 16, 16, fill="#dc2626", stroke="#7f1d1d", sw=1.8)
    pb.rect(sv_x + sv_w - 24, tl + sv_d - 22, 16, 16, fill="#dc2626", stroke="#7f1d1d", sw=1.8)
    pb.text(rx, tl + 264, "Overbygd 11,9 m² syd-veranda (3,90 × 3,04 m • 2 søyler PÅ ny grunnmur!)", size=10.2, weight="800", fill="#047857")
    # Outdoor 10-seat dining table cleanly centered under the generous 3,90 × 3,04 m covered veranda (clear of door & posts!)
    pb.dining_table(305, tl + 114, 256, 96, seats=10)
    # Outdoor Grill / Utekjøkken on SE side of south terrace (open sky outside 0,60 m eave, steps from Kjøkken!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(674, tl + 114, 174, 62, fill="#ffffff", stroke="#334155", sw=1.8, rx=4)
        pb.rect(682, tl + 121, 72, 48, fill="#1e293b", stroke="#0f172a", sw=1.5, rx=3)
        for gx_g in range(692, 748, 10):
            pb.line(gx_g, tl + 126, gx_g, tl + 164, stroke="#94a3b8", sw=1.3)
        pb.rect(686, tl + 163, 64, 4, fill="#f97316", stroke="none")
        pb.rect(762, tl + 121, 78, 48, fill="#f1f5f9", stroke="#64748b", sw=1.2, rx=2)
        pb.text(801, tl + 149, "Benk", size=9.5, weight="700", fill="#475569")
        pb.text(761, tl + 195, "Grill / Utekjøkken", size=11, weight="800", fill="#334155")

    # SAMLET 1-ETG NORD-TILBYGG — LÅST ALT 4: 6,00 × 3,30 m utv. (~3,00 m innv.) under 32,7° parallelt saltak (møne 5,13 m)!
    # 1) Vest (X=266..526 = 2,60 m): 1,80 m åpen portal (Y=-330..-150) + 1,50 m lyst varmt glass-bislag/vindfang (Y=-150..0, M6×14 vestvindu)!
    px1, px2, py1, py_bis = 266, 526, -330, -150
    ann_t = 18
    # Åpen portal (Y=-330..-150)
    pb.rect(px1, py1, px2 - px1, py_bis - py1, fill="#f1f5f9", stroke="#334155", sw=2.2)
    pb.rect(px1 + 6, py1 + 6, 16, 16, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(px1 + 6, py_bis - 22, 16, 16, fill="#ffffff", stroke="#0f172a", sw=1.8)
    if not getattr(pb, "tech_mode", False):
        pb.rect(288, -304, 54, 96, fill="#ffffff", stroke="#0284c7", sw=1.4, rx=8)
        pb.text(315, -256, "Vogn", size=8.4, weight="800", fill="#0369a1", rotate=-90)
    draw_circle(pb, 418, -240, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text((px1 + px2) / 2, py1 - 14, "Åpen portal 2,60 × 1,80 m (ALT 4)", size=9.4, weight="800", fill="#0369a1")
    pb.text(418, -236, "Ø 1,50 m", size=9.6, weight="700", fill="#0284c7")
    # Frostfri utekran på bodvegg i portalen
    draw_circle(pb, 520, -285, 5, fill="#0284c7", stroke="#ffffff", sw=1.2, dash=None)
    pb.text(512, -282, "Utekran", size=7.4, weight="800", fill="#0369a1", anchor="end")

    # Varmt glass-bislag / utvidet vindfang (X=266..526, Y=-150..0 -> ~5,0 m² samlet m/ sluse, M6×14 vestvindu + sittebenk!)
    pb.rect(px1, py_bis, px2 - px1, -py_bis, fill="#334155", stroke="#0f172a", sw=2.4)
    pb.rect(px1 + ann_t, py_bis + ann_t, (px2 - px1) - 2 * ann_t, -py_bis - ann_t, fill="#ffedd5", stroke="none")
    pb.window_v(px1 + ann_t / 2, -108, -48, ann_t)  # Standard M6×14 (60×140) vestvindu i bislag!
    pb.text(px1 - 12, -78, "M6×14", size=7.8, weight="800", fill="#0369a1", anchor="end")
    if not getattr(pb, "tech_mode", False):
        pb.rect(px1 + ann_t + 3, py_bis + ann_t + 4, 40, 118, fill="#ffffff", stroke="#d97706", sw=1.5, rx=3)
        pb.text(px1 + ann_t + 23, -72, "Benk + sko", size=7.6, weight="800", fill="#92400e", rotate=-90)
    # 1,5-ytterdør M16/17×23 ved Y=-150: 54 cm HELGLASS sidefelt vest (X=340..394 -> rett på lyslinjen!) + M11 (110 cm) hovedblad øst (X=394..504, slår ut ØSTOVER!)
    pb.rect(340, py_bis, 54, ann_t, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.line(342, py_bis + ann_t / 2, 392, py_bis + ann_t / 2, stroke="#0284c7", sw=3.6)
    pb.door(504, py_bis + ann_t / 2, 110, "h_left_up", wall_t=ann_t)
    pb.text(422, -76, "VINDFANG / BISLAG", size=9.2, weight="800", fill="#c2410c")
    pb.text(422, -62, "(54 cm helglass V + M11 slår Ø!)", size=7.4, weight="700", fill="#9a3412")

    # Belagt trinnfri sti vestover langs innkjøring
    pb.rect(-340, -280, px1 + 340, 105, fill="#e0f2fe", stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.80)
    pb.text(-34, -232, "Belagt trinnfri sti vestover", size=10.5, weight="800", fill="#0369a1")
    pb.text(-34, -216, "(følger naturlig terreng V→Ø)", size=9.5, weight="600", fill="#0284c7")
    pb.text(-286, -142, "← Trollheggveien (post/søppel)", size=9.5, weight="700", fill="#0369a1")

    # 2) Øst (X=526..866 = 3,40 × 3,30 m): KOMBINERT BIINNGANG ØST (M11×21, Z=0,00) + 10 TRINN NED + VARM BARNE-GROVENTRÉ (~5,8 m²)!
    pb.rect(px2, py1, 866 - px2, -py1, fill="#334155", stroke="#0f172a", sw=2.6)
    # Nord-stripe (Y=-312..-200 = 112 cm fri bredde -> eksakt plass til M11 (110×210) østdør!): 10 opptrinn NED Ø→V + flatt bi-repos øst (Z=0,00!)
    pb.rect(px2 + ann_t, py1 + ann_t, 866 - px2 - 2 * ann_t, 112, fill="#e2e8f0", stroke="none")
    pb.rect(758, py1 + ann_t, 90, 112, fill="#dbeafe", stroke="none")
    # KUN 2 trinn OPP sør fra flatt repos (Z=0,00 → +0,40 m, Y=-200..-150)
    pb.rect(758, -200, 90, 50, fill="#e0f2fe", stroke="none")
    # Varm Barne-Groventré (~5,8 m² flatt varmt gulv på +0,40 m!)
    pb.rect(px2 + ann_t, -194, 206, 194, fill="#dcfce7", stroke="none")
    pb.rect(750, -150, 98, 150, fill="#dcfce7", stroke="none")
    # Isolerte skillevegger mellom kald kjellertrapp/bi-repos og varm groventré
    pb.rect(px2, -202, 232, 12, fill="#334155", stroke="#0f172a", sw=1.5)
    pb.rect(748, -202, 10, 56, fill="#334155", stroke="#0f172a", sw=1.5)
    pb.rect(748, -154, 100, 12, fill="#334155", stroke="#0f172a", sw=1.5)
    # 10 trinn NED (Ø→V, 20/24 cm)
    pb.basement_stairs_h(544, -310, 214, 108)
    pb.text(650, -252, "10 trinn ned (Ø→V)", size=8.2, weight="800", fill="#1e293b")
    # 2 trinn OPP + låsbar M9-dør (kan stenge av 1F fra kjelleradkomst!)
    pb.line(758, -175, 848, -175, stroke="#0369a1", sw=1.4)
    pb.text(803, -264, "BI-REPOS", size=7.8, weight="900", fill="#1e3a8a")
    pb.text(803, -250, "Z = 0,00", size=7.6, weight="900", fill="#15803d")
    pb.text(803, -168, "2 trinn ↑", size=7.4, weight="900", fill="#047857")
    pb.door(844, -148, 82, "h_left_down", wall_t=12)
    pb.text(798, -130, "Låsbar M9", size=7.6, weight="800", fill="#dc2626")
    # Flat øst-adkomst (Z=0,00 — 0 betonggrop, 0 utetrinn!) + M11 (110/210) ytterdør!
    pb.rect(866, -322, 166, 126, fill="#f0fdf4", stroke="#15803d", sw=1.8, dash="6,4")
    pb.text(982, -278, "Flatt Z=0,00", size=8.2, weight="800", fill="#15803d")
    pb.text(982, -262, "(0 grop/trinn!)", size=7.6, weight="700", fill="#047857")
    pb.text(982, -246, "M11 (110/210)", size=8.0, weight="900", fill="#0369a1")
    pb.door(866 - ann_t / 2, -202, 110, "v_up_right", wall_t=ann_t)
    # Standard vinduer: M12×14 nord + M6×14 (60×140) øst i Groventré!
    pb.window_h(635, 755, py1 + ann_t / 2, ann_t)
    pb.window_v(866 - ann_t / 2, -124, -64, ann_t)
    pb.text(896, -94, "M6×14", size=7.8, weight="800", fill="#0369a1", anchor="start")
    # Innvendig skyvedør mellom Barne-Groventré og Vindfang
    pb.rect(px2 - 2, -110, 22, 86, fill="#ffffff", stroke="none")
    pb.line(px2 + 9, -110, px2 + 9, -24, stroke="#059669", sw=3.2, dash="7,3")
    pb.text(px2 - 14, -67, "Skyvedør", size=7.6, weight="800", fill="#047857", rotate=-90)
    # Møblering i ~5,8 m² Varm Barne-Groventré: 60 cm vaskebenk nord + HEL 3,0 m knagg-/hyllevegg sør!
    if not getattr(pb, "tech_mode", False):
        pb.rect(546, -190, 62, 58, fill="#fde68a", stroke="#b45309", sw=1.4, rx=2)
        pb.text(577, -158, "Vask", size=7.6, weight="800", fill="#92400e")
        pb.rect(610, -190, 62, 58, fill="#fef3c7", stroke="#b45309", sw=1.4, rx=2)
        pb.text(641, -158, "Tørk", size=7.6, weight="800", fill="#92400e")
        pb.rect(674, -190, 70, 58, fill="#bae6fd", stroke="#0284c7", sw=1.5, rx=2)
        pb.text(709, -158, "Spyl", size=7.6, weight="800", fill="#0369a1")
        pb.rect(548, -42, 296, 38, fill="#ffffff", stroke="#059669", sw=1.5, rx=3)
        pb.text(696, -20, "HEL 3,0 m: Knagger, benk & skotørk", size=7.8, weight="800", fill="#047857")
    pb.text(672, -96, "BARNE-GROVENTRÉ (~5,8 m²)", size=9.2, weight="800", fill="#047857")
    pb.text(672, -82, "(60 cm benk nord • 3 m knagger sør)", size=7.6, weight="700", fill="#059669")
    pb.text(696, py1 - 14, "Groventré + kjeller (3,40 m • M11 øst)", size=9.2, weight="800", fill="#ea580c")

    # =========================================================================
    # 2. OUTER SHELL (11,66 × 8,66 m + 4,07 × 2,80 m 1F WEST WING REUSING BOTH EX. WALLS Y=415 & Y=822!)
    # =========================================================================
    outer_pts = [
        (0, 0), (866, 0), (866, tl), (0, tl),
        (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1),
    ]
    inner_pts = [
        (wo, wo), (866 - wo, wo), (866 - wo, tl - wo), (wo, tl - wo),
        (wo, wy2 - wo), (-wd + wo, wy2 - wo), (-wd + wo, wy1 + wo), (wo, wy1 + wo),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # =========================================================================
    # 3. ZONE TINTS — CLEAN 2-MANNSBOLIG + SHIELDED SOV/BAD ALCOVE + 3,7 m² GARDEROBE/VASK!
    # =========================================================================
    # Felles inngangssluse (2,3 m² — shared 1F + 2F vestibule, 1,20 m dør-til-dør, utadslående ytterdør!)
    pb.rect(EX_252, wo, SLUSE_X - EX_252, SLUSE_Y - wo, fill="#ffedd5", opacity=0.72)
    WARD_X1 = 162     # Back wall (10 cm: X=162..172) of 210×80 cm sliding-door wardrobe facing EAST into Privat Hall!
    WARD_Y2 = 484     # South end of 210×80 cm wardrobe (Y=264..474 + 10 cm end wall -> Glassdør 135 cm sits flush at Y=484!)
    # 1. etg PRIVATE Hall (~9,3 m² — Y=140..484 west of X=427/470 -> full 210×80 skyvedørsskap + M9 kjellerdør + Ø 1,50 m!)
    pb.rect(EX_252, SLUSE_Y, EX_470 - EX_252, EX_Y435 - SLUSE_Y, fill="#f8fafc", opacity=0.95)
    pb.rect(EX_252, EX_Y435, (cw - 7.5) - EX_252, WARD_Y2 - EX_Y435, fill="#f8fafc", opacity=0.95)
    STUE_NY = 359     # Rett nordvegg i Stue i flukt med WEST_Y1=345 -> 100 % firkantet stue (~27,5 m²) + 1,4 m² kott bak nordre skyvedør!
    # Built-in 210×80 cm sliding-door wardrobe + hidden 1,4 m² Kott (X=21..162, Y=264..352) behind north sliding door!
    pb.rect(wo, STAIR_Y, EX_252 - wo, STUE_NY - STAIR_Y, fill="#ecfdf5", opacity=0.92)
    pb.rect(WARD_X1, STUE_NY, EX_252 - WARD_X1, WARD_Y2 - STUE_NY, fill="#ecfdf5", opacity=0.92)
    # Shoe-free private Sov+Bad vestibule (121 cm wide, 107 cm green passage from Privat Hall, runs down to Y=435!)
    pb.rect(EX_470 + 7, BAD_ALCOVE_Y + 6, BAD_X - (EX_470 + 7), EX_Y435 - (BAD_ALCOVE_Y + 6), fill="#f0fdf4", opacity=0.82)
    pb.line(EX_470, BAD_ALCOVE_Y + 8, EX_470, PRIVACY_Y - 3, stroke="#059669", sw=2.4, dash="6,4")
    pb.text(484, 305, "107 cm åpning", size=8.4, weight="800", fill="#047857", rotate=-90)
    pb.text(544, 326, "Skofri Sov/Bad", size=8.6, weight="800", fill="#047857")
    pb.line(EX_470 + 10, 346, BAD_X - 9, 346, stroke="#047857", sw=1.1)
    pb.text(544, 341, "121 cm", size=8.5, weight="800", fill="#047857")

    # East private rooms
    pb.rect(SLUSE_X, wo, WC_X2 - SLUSE_X, WC_Y - wo, fill="#eff6ff", opacity=0.92)                       # Compact WC (1,4 m², door to sluse!)
    pb.rect(EX_470 + 7, WC_Y + 7, BAD_X - (EX_470 + 7), BAD_ALCOVE_Y - (WC_Y + 7), fill="#eff6ff", opacity=0.88)  # Bad 1.etg NW 90×120 shower!
    pb.rect(BAD_X, wo, (866 - wo) - BAD_X, SOV_NORTH_Y - wo, fill="#eff6ff", opacity=0.88)               # Spa-grade Bad 1.etg (9,8 m²!)
    # Sov / Kontor (12,4 m² — recessed private door on existing Y=435, return wall X=604, keeps Y=725 intact!)
    pb.rect(BAD_X + 6, SOV_NORTH_Y, (866 - wo) - (BAD_X + 6), EX_Y435 - SOV_NORTH_Y, fill="#f0fdf4", opacity=0.78)
    pb.rect(cw + 7.5, EX_Y435, (866 - wo) - (cw + 7.5), sy_sov - EX_Y435, fill="#f0fdf4", opacity=0.78)
    pb.rect(cw + 7.5, sy_sov, (866 - wo) - (cw + 7.5), (tl - wo) - sy_sov, fill="#fefce8", opacity=0.85)  # Kjøkken (16,8 m²!)

    # Stue (~27,5 m² — 100 % FIRKANTET stuesone: +70 cm nord (4,35 m innv.) + rett nordvegg Y=3,59 helt bort til 210×80-skapet!)
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.90)
    pb.rect(wo, STUE_NY + 7, WARD_X1 - wo, 808 - (STUE_NY + 7), fill="#fffbeb", opacity=0.90)
    pb.rect(WARD_X1, WARD_Y2, EX_252 - WARD_X1, 808 - WARD_Y2, fill="#fffbeb", opacity=0.90)
    pb.rect(EX_252, WARD_Y2, (cw - 7.5) - EX_252, 775 - WARD_Y2, fill="#fffbeb", opacity=0.90)

    # Spisestue (~14,0 m² — south of existing SW masonry wall Y=815 & chimney, open east to 16,8 m² Kjøkken!)
    pb.rect(wo, 815, 138 - wo, (tl - wo) - 815, fill="#fefce8", opacity=0.86)
    pb.rect(138, 775, (cw + 7.5) - 138, (tl - wo) - 775, fill="#fefce8", opacity=0.86)

    # Gangpassasje (120 cm along bokhylle/Sov wall from glass door Y=484 to Spisestue)
    pb.rect(268, WARD_Y2, 118, 775 - WARD_Y2, fill="#f1f5f9", opacity=0.78)
    pb.line(268, WARD_Y2, 268, 775, stroke="#94a3b8", sw=1.6, dash="6,6")
    pb.text(327, 632, "Passasje 120 cm", size=11.5, weight="700", fill="#64748b", rotate=-90)

    # GREEN DASHED RECTANGLE: Fri stuesone i vest-fløyen (4,35 m bred + utvidet øst til X=1,62 m!)
    pb.rect(-wd + wo + 6, wy1 + wo + 5, (WARD_X1 - 8) - (-wd + wo + 6), (wy2 - wo - 4) - (wy1 + wo + 5), fill="none", stroke="#059669", sw=2.4, dash="10,6")
    pb.text(-wd + wo + 14, 694, "Fri vest-stuesone: 4,35 m bred (+70 cm!)", size=9.6, weight="800", fill="#047857", anchor="start")

    # =========================================================================
    # 4. NEW / REUSED INTERIOR WALLS
    # =========================================================================
    pb.wall_v(EX_252, wo, STAIR_Y, 12)                      # REUSED existing X=252 stair/Hall wall (Y=21..258 -> under dette åpner 210×80-skapet mot Hall!)
    pb.wall_h(wo, EX_252, STAIR_Y, 12)                      # Stair south wall (Y=258 -> 105 cm vegg til M9 kjellerdør + marginer!)
    # Firkantet stue nordvegg Y=359 (X=21..162) + bakvegg 210×80-skap (X=162, Y=359..484) + sørgavl Y=484!
    # (Ingen skillevegg på X=162 mellom Y=258..359 -> åpent inn i 1,4 m² kott bak nordre skyvedør!)
    pb.wall_h(wo, WARD_X1, STUE_NY, 14, fill="#1e293b")
    pb.wall_v(WARD_X1, STUE_NY, WARD_Y2, 12, fill="#1e293b")
    pb.wall_h(WARD_X1, cw, WARD_Y2, 14, fill="#1e293b")     # End wall of wardrobe + Glassdør 135 cm wall at Y=484!
    # Existing Y=435 load-bearing wall: kept solid EAST of X=427 (Sov door!), flush steel beam west of X=427 (X=21..427)!
    pb.wall_h(cw, BAD_X, EX_Y435, 14, fill="#1e293b")       # REUSED existing Y=435 from X=427 to X=604 (holds private Sov door!)
    pb.line(wo, EX_Y435, cw, EX_Y435, stroke="#7c3aed", sw=2.3, dash="5,4")
    pb.text(72, EX_Y435 - 7, "Drager Y=4,35", size=7.4, weight="800", fill="#6d28d9")

    # 100 % CLEAN 2-MANNSBOLIG SEPARATION WALLS (ONE STRAIGHT EI60 WALL Y=140 ACROSS SLUSE + COMPACT WC!):
    pb.wall_v(SLUSE_X, wo, WC_Y, 14, fill="#c2410c")        # REUSES existing X=470 as EI60 wall (holds M8 WC door to sluse!)
    pb.wall_h(EX_252, BAD_X, SLUSE_Y, 14, fill="#c2410c")   # ONE continuous straight EI60 wall Y=140 across sluse + WC!
    pb.wall_v(BAD_X, wo, WC_Y, 12)                          # Shared wet wall between compact WC & Bad 1.etg (Y=21..140)
    # EXPANDED BAD 1.ETG NW 90×120 SHOWER NICHE (X=470..604, Y=140..245 -> 92 cm clear height!):
    pb.wall_v(EX_470, WC_Y, BAD_ALCOVE_Y, 14, fill="#1e293b")  # REUSES existing X=470 (flush alongside EI60 door swing!)
    pb.wall_h(EX_470, BAD_X, BAD_ALCOVE_Y, 12, fill="#1e293b") # South wall of 90×120 walk-in shower niche (Y=245)
    pb.wall_v(BAD_X, BAD_ALCOVE_Y, EX_Y435, 12)                # West wall of Bad 1.etg + return wall down to recessed Sov door (Y=245..435)

    # REUSED EXISTING STRUCTURAL WALLS + X=470 PRIVACY SCREEN WALL (Y=373..435 -> 62 cm shield & 122 cm green opening!):
    pb.wall_v(EX_470, PRIVACY_Y, EX_Y435, 14, fill="#1e293b")  # REUSED existing X=470 privacy screen (Y=373..435)!
    pb.wall_v(cw, EX_Y435, sy_sov, 15, fill="#1e293b")      # REUSED existing X=427 center ridge wall (Sov/Kontor!)
    pb.wall_h(BAD_X, 866 - wo, SOV_NORTH_Y, 12)             # Bad 1.etg south wall (Y=395, meets return wall at X=604!)
    pb.wall_h(cw, 866 - wo, sy_sov, 14, fill="#1e293b")     # REUSED existing Y=725 load-bearing wall (Sov/Kontor / Kjøkken!)

    # Discreet pipe-in-wall note on center ridge wall
    pb.rect(cw - 6, 456, 12, 18, fill="#0284c7", stroke="#ffffff", sw=1.2, rx=2)
    pb.text(382, 468, "Rør i mønevegg → kjeller", size=8.8, weight="700", fill="#0369a1", anchor="end")

    # REUSED EXISTING MASONRY WALL FROM SW CORNER OF CHIMNEY TO WEST WALL (NO WALL EAST OF CHIMNEY!):
    pb.wall_v(138, 775, 815, 14, fill="#334155")            # Existing 1946 SW masonry return from chimney (138,775->815)
    pb.wall_h(wo, 138, 815, 14, fill="#334155")             # Existing 1946 masonry wall to west wall (Y=815, flushes w/ Y=822!)
    pb.text(148, 832, "Eksist. murvegg SV (åpent øst for pipe)", size=8.8, weight="800", fill="#334155", anchor="start")

    # =========================================================================
    # 5. DOORS (100 % UBRUTT LYSLINJE NORD→SØR: M15×23 → 140 cm åpning → 96 cm Hall-åpning → 135 cm glassdør → M20×23 Syd verandadør!)
    # =========================================================================
    # Open 140 cm portal opening between warm ALT 4 Vindfang (Y=-150..0) and inner Sluse (Y=21..140)
    pb.rect(330, -2, 140, wo + 4, fill="#ffedd5", stroke="none")
    pb.line(330, 0, 330, wo, stroke="#0f172a", sw=2.0)
    pb.line(470, 0, 470, wo, stroke="#0f172a", sw=2.0)
    pb.rect(EX_252 - 7, 27, 14, 104, fill="#ffedd5")        # Open 104 cm access from Felles sluse into Trapp OPP 2.etg
    # WC door (M8 = 80 cm, Y=40..120 -> 19 cm top / 13 cm bottom margin!) opening OUT into Felles sluse
    pb.door(SLUSE_X, 120, 80, "v_up_left", wall_t=14)
    # 1. ETG'S OWN PRIVATE APARTMENT ENTRY DOOR (M10 = 96 cm åpning X=330..426, KUN ved ev. utleie -> åpen i enebolig! 44 cm nisje for Skohylle!)
    pb.door(426, SLUSE_Y, 96, "h_left_down", wall_t=14)
    pb.text(378, SLUSE_Y + 17, "EI60 dør (åpen i enebolig)", size=7.8, weight="800", fill="#c2410c")
    # Skohylle (30 × 98 cm) along X=470 wall behind open EI60 door (X=434..464 -> 100 % klar av lyslinje X=354..411!)
    pb.rect(434, SLUSE_Y + 8, 30, 98, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)
    pb.text(449, SLUSE_Y + 57, "Skohylle", size=8.0, weight="700", fill="#334155", rotate=-90)

    # Full-size M9 (90 cm) private door to basement stair (Y=155..245 in 105 cm wall -> 8 cm top + 7 cm bottom margin!)
    pb.door(EX_252, 245, 90, "v_up_right", wall_t=12)
    pb.text(299, 260, "Kjeller M9 (90)", size=9.0, weight="800", fill="#b45309")

    # Skyvedørsfront på 210×80 cm garderobeskap vendt ØST mot Privat Hall (X=252, Y=264..474!)
    pb.line(EX_252, 268, EX_252, 470, stroke="#0284c7", sw=3.0, dash="14,5")
    pb.text(266, 369, "Skyvedører 210 cm →", size=8.4, weight="800", fill="#0369a1", rotate=-90)

    # Private Bad 1.etg door (M10 = 90 cm, UTADSLÅENDE mot nord-vest inn i 121 cm gang -> UU/fallsikkerhet, hengslet ved Y=264!)
    pb.door(BAD_X, 264, 90, "v_down_left", wall_t=12)
    # Private Sov / Kontor door (M10 = 90 cm, RECESSED 40 cm south onto existing Y=435 -> 62 cm privacy shield & 30 cm clear of bed!)
    pb.door(496, EX_Y435, 90, "h_right_down", wall_t=14)

    # Wide 135 cm double glass door MOVED SOUTH to Y=484 (flush with south end of 210×80 cm Hall wardrobe!)
    pb.rect(275, WARD_Y2 - 7, 136, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.line(275, WARD_Y2, 411, WARD_Y2, stroke="#0284c7", sw=3)
    pb.text(343, WARD_Y2 + 19, "Glassdør 135 cm (flyttet)", size=9.2, weight="800", fill="#0369a1")

    # Terrace doors — SYD UPGRADED TO GRAND M20×23 (200 × 230 cm, X=333..533) FOR FULL UNBROKEN N→S SIGHTLINE! VEST = M16×23 (160×230):
    # 1) Syd 1.etg (M20×23 = 200 cm, X=333..533, sentrert på 433 -> 128 cm lik vegg på begge sider & full lyslinje fra norddøra!)
    pb.double_terrace_door_h(rx, tl - wo / 2, 200, wall_t=wo, swing_down=True)
    pb.text(rx, tl - 26, "Verandadør S: M20×23 (200 cm)", size=8.2, weight="800", fill="#0369a1")
    # 2) Vest 1.etg på tverrfløyen (Y=503,5..663,5, sentrert på WMID=583,5 -> 100 % linjert m/ 2.etg Vest-verandadør & 32,7° møne!)
    DY1, DY2 = WMID_W - 80, WMID_W + 80
    pb.rect(-wd, DY1, wo, 160, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + wo / 2, DY1, -wd + wo / 2, DY2, stroke="#0284c7", sw=3)
    pb.line(-wd, DY1, -wd - 78, DY1, stroke="#334155", sw=2.4)
    pb.line(-wd, DY2, -wd - 78, DY2, stroke="#334155", sw=2.4)
    px_w1, py_w1a = pb.p(-wd, DY1)
    _, py_w1b = pb.p(-wd, DY2)
    pb.path(f"M {px_w1 - 78:.1f} {py_w1a:.1f} A 78 78 0 0 0 {px_w1:.1f} {py_w1a + 78:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w1 - 78:.1f} {py_w1b:.1f} A 78 78 0 0 1 {px_w1:.1f} {py_w1b - 78:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.text(-wd - 48, DY1 - 18, "Verandadør V", size=8.4, weight="800", fill="#0369a1")
    pb.text(-wd - 48, DY1 - 6, "160 (≥150 åpn.)", size=7.6, weight="700", fill="#0284c7")

    # =========================================================================
    # 6. WINDOWS (100 % SPEILSYMMETRISK VESTFASADE: 126 | [120] | 99 || 74,5 | [60] | 24 | [160] | 24 | [60] | 74,5 || 98 | [120] | 126!)
    # =========================================================================
    pb.window_h(130, 190, wo / 2, wo)           # Trapp nord — halvvindu (M6×14 = 60×140, klar vest for portal X=2,86!)
    pb.window_v(wo / 2, 126, 246, wo)           # Trapp vest (M12×14 = 120×140 — 126 cm fra nord, 100 % speiler SV 920..1040!)
    # (Garderobe vest-halvvindu UTGÅR i ALT D -> 100 % ren, symmetrisk vestfasade! Garderoben får mekanisk avtrekk.)
    pb.window_v(-wd + wo / 2, 407.5, 487.5, wo)              # ALT B Stue vest nord sidevindu (M8×14 = 80×140, 16 cm post til 160 cm dør, flukter 2F 3×100!)
    pb.window_v(-wd + wo / 2, 679.5, 759.5, wo)              # ALT B Stue vest sør sidevindu (M8×14 = 80×140, 16 cm post til 160 cm dør, flukter 2F 3×100!)
    pb.window_h(-210, -90, wy1 + wo / 2, wo)    # Vest-tilbygg nordvindu (M12×14 = 120×140 — speiler sørveggen 100 %!)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)    # Vest-tilbygg sørvindu (M12×14 = 120×140, sentrert i 3,00 m vegg!)
    pb.window_v(wo / 2, 920, 1040, wo)          # Spisestue vest (M12×13 = 120×130 — 100 % likt 2.etg Sofastue!)
    pb.window_h(85, 205, tl - wo / 2, wo)       # Sørgavl vest (M12×13 = 120×130, speilet m/ 2.etg!)
    pb.window_h(661, 781, tl - wo / 2, wo)      # Sørgavl øst — Kjøkken (M12×13 = 120×130, speilet m/ 2.etg!)
    # 4 100 % SPEILSYMMETRISKE ØSTVINDUER (M12×13 = 120 cm hver: 140 | 120 | 190 | 120 | 26 | 120 | 190 | 120 | 140 = 1166 cm!)
    pb.window_v(866 - wo / 2, 140, 260, wo)     # Øst 1: Bad 1.etg / Hovedsov 2.etg (140 cm fra nord!)
    pb.window_v(866 - wo / 2, 450, 570, wo)     # Øst 2: Sov / Kontor 1.etg (#1) / Bad 2.etg (speilet m/ #3!)
    pb.window_v(866 - wo / 2, 596, 716, wo)     # Øst 3: Sov / Kontor 1.etg (#2) / Sov 2 2.etg (speilet m/ #2!)
    pb.window_v(866 - wo / 2, 906, 1026, wo)    # Øst 4: Kjøkken 1.etg (sentrert over Belfast-vask!) / Soverom 3 (140 cm fra sør!)

    # =========================================================================
    # 7. FIXTURES & FURNITURE
    # =========================================================================
    pb.stairs_u(27, 27, 212, 212, floor=1)

    # SKYVEDØRSSKAP 210 × 80 cm (X=172..252, Y=264..474) + SKJULT KOTT 1,4 m² (X=21..162, Y=264..352) + VERTIKAL TEKNISK SJAKT (El+Vent)!
    pb.wardrobe(172, 264, 80, 210, "Skyvedørsskap 210×80")
    pb.line(166, 272, 166, 348, stroke="#059669", sw=1.8, dash="5,4")
    pb.rect(48, 260, 66, 26, fill="#7c3aed", stroke="#ffffff", sw=1.3, rx=2)
    pb.text(81, 277, "Sjakt El+Vent", size=6.4, weight="800", fill="#ffffff")
    pb.text(94, 308, "Kott / Bøttekott", size=8.6, weight="800", fill="#047857")
    pb.text(94, 321, "1,4 m² (1,41×0,95 m)", size=7.4, weight="700", fill="#059669")
    pb.text(94, 333, "(bak nordre skyvedør)", size=6.8, weight="600", fill="#047857")
    # TV-benk (144 × 34 cm — plass til 65" TV!) på den nye, rette nordveggen av firkantet Stue (Y=359, X=10..154, vendt rett mot 3-seter!)
    pb.tv_bench(10, STUE_NY + 10, 144, 32)

    # Speil + Kommode (68 × 32 cm) vis-à-vis skyvedørsskap på forlenget skjermvegg X=470 (Y=358..435 = 77 cm -> bryter siktlinje fra dør/trapp til Sov!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(430, 360, 32, 68, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
        pb.line(460, 366, 460, 422, stroke="#0284c7", sw=3.2)   # Veggmontert speil
        pb.text(445, 394, "Komm.+Sp.", size=7.2, weight="700", fill="#334155", rotate=-90)
    draw_circle(pb, 342, 336, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text(342, 286, "Ø 1,50 m", size=9.5, weight="700", fill="#0284c7")

    # COMPACT FUNCTIONAL WC (1,4 m² — 1,21 × 1,12 m, pushed north to flush w/ SLUSE_Y=140! Wall-hung WC on shared east wet wall -> 69 cm knee space!)
    pb.rect(546, 28, 50, 40, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)    # Vegghengt WC på delt øst-våtvegg (69 cm benplass!)
    pb.rect(546, 98, 48, 30, fill="#ffffff", stroke="#475569", sw=1.4, rx=3)    # Kompakt håndvask SØ
    pb.rect(554, 104, 32, 18, fill="#e0f2fe", stroke="#0284c7", sw=1.1, rx=4)

    # EFFICIENT SPA-GRADE BAD 1. ETG (9,1 m² — Badekar snudd langs østvegg + Vask/Tørk nord + Servant 1,00 m & Høyskap sør + 90×120 dusjnisje + Ø 1,50 m!)
    # Badekar 168×74 snudd N–S inntil østveggen i dagslys fra 120×140 østvinduet (X=767..841, Y=28..196)!
    pb.rect(767, 28, 74, 168, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=16)
    pb.rect(776, 38, 56, 148, fill="#eff6ff", stroke="#38bdf8", sw=1.3, rx=14)
    pb.text(804, 112, "Badekar 168×74", size=9.4, weight="800", fill="#0369a1", rotate=-90)
    # Vegghengt WC i NV (X=631..669 -> eksakt 40 cm fra senter til vestvegg + 98 cm fri UU-/spa-sideplass til badekar fra dag 1!)
    pb.rect(631, 28, 38, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    # Klargjort V/T-punkt på nordvegg (blendet vann/avløp + 16A i vegg — brukes KUN ved ev. utleie av 1F; hovedvask i Barne-Groventré!)
    pb.rect(700, 28, 60, 60, fill="#f8fafc", stroke="#94a3b8", sw=1.4, dash="5,4", rx=4)
    pb.text(730, 52, "Klargj. V/T", size=7.2, weight="700", fill="#64748b")
    pb.text(730, 64, "(utleie)", size=6.8, weight="600", fill="#94a3b8")
    # 90×120 WALK-IN RAIN SHOWER tucked into Bad's NW alcove (innfellbare glassdører mot øst -> full 90 cm åpning!)
    pb.rect(478, 148, 120, 90, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(478, 148, 598, 238, stroke="#60a5fa", sw=1.2)
    pb.line(598, 148, 478, 238, stroke="#60a5fa", sw=1.2)
    pb.line(598, 152, 598, 234, stroke="#0284c7", sw=2.4, dash="6,4")
    pb.text(538, 187, "Dusjnisje", size=9.2, weight="800", fill="#0369a1")
    pb.text(538, 200, "90×120 (fold)", size=8.0, weight="700", fill="#0284c7")
    # FAST SØRVEGG (Y=309..357): Servant 1,00 m + stort speil (X=698..796) + Høyskap 44×48 (X=798..842) -> 1,13 m fritt foran til badekar!
    pb.rect(698, 309, 98, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(722, 317, 50, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.line(702, 355, 792, 355, stroke="#0284c7", sw=3.0)                       # Veggspeil over servant
    pb.text(747, 302, "Servant 1,0 m + speil", size=7.8, weight="700", fill="#0369a1")
    pb.wardrobe(798, 309, 44, 48, "Skap")
    draw_circle(pb, 688, 210, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text(688, 162, "Ø 1,50 m", size=9.5, weight="700", fill="#0284c7")

    # PRIVATE SOV / KONTOR (13,0 m²! — recessed door on existing Y=435 clears 180×200 bed by 30 cm! 2 east windows! Keeps Y=725 intact!):
    # 2,7 m wardrobe west + 180×200 bed (X=582..762) + 2× NB + 116×54 desk tucked in north office bay (Y=372..424)!
    pb.wardrobe(436, 444, 56, 270, "Skyvedørsgarderobe 2,7 m")
    pb.double_bed(582, 518, w=180, h=200, head="bottom")
    if not getattr(pb, "tech_mode", False):
        pb.rect(534, 674, 42, 40, fill="#ffffff", stroke="#475569", sw=1.5, rx=4)
        pb.text(555, 698, "NB", size=9, weight="700", fill="#64748b")
        pb.rect(768, 674, 42, 40, fill="#ffffff", stroke="#475569", sw=1.5, rx=4)
        pb.text(789, 698, "NB", size=9, weight="700", fill="#64748b")
        pb.rect(726, 372, 116, 52, fill="#ffffff", stroke="#64748b", sw=1.6, rx=3)  # Desk 116×52 tucked in north office alcove (clears window #2!)
        pb.text(784, 402, "Pult 116×52", size=9.6, weight="700", fill="#475569")
        pb.rect(762, 434, 44, 42, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=8)   # Office chair (>2,40 m clear behind desk!)
        pb.text(784, 459, "Stol", size=8.5, weight="700", fill="#0369a1")

    # Smal 18 cm galleri-/bokhylle på stuesiden av Sov/Kontor-veggen (X=400..418 -> 100 % klar av lyslinje X=354..400!)
    pb.wardrobe(400, 496, 18, 224, "Bokhylle 18 cm")

    # STUE (~28,9 m² — +70 cm nord (4,35 m innv.) + åpen stuesone vest for 210×80-skapet! 3-seter sør + 2-seter nord + 2 stoler + 180×100 bord!)
    if not getattr(pb, "tech_mode", False):
        # 3-seter sofa (210×80) langs SØRVEGGEN av vest-fløyen (vender nord mot TV & rommet, 24 cm klar av brannsone!)
        pb.rect(-258, 712, 210, 80, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
        pb.rect(-258, 770, 210, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
        pb.line(-188, 712, -188, 770, stroke="#cbd5e1", sw=1.2)
        pb.line(-118, 712, -118, 770, stroke="#cbd5e1", sw=1.2)
        pb.text(-153, 746, "3-seter (2,10 m)", size=9.8, weight="700", fill="#475569")
        # 2-seter sofa (168×78) langs den utvidede NORDVEGGEN av vest-fløyen (Y=376..454 — 2,58 m til 3-seter!)
        pb.rect(-258, 376, 168, 78, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
        pb.rect(-258, 376, 168, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
        pb.line(-174, 398, -174, 454, stroke="#cbd5e1", sw=1.2)
        pb.text(-174, 426, "2-seter (1,68 m)", size=9.8, weight="700", fill="#475569")
        # 2 Lenestoler (68×68) på østsiden (vendt vest mot 180×100 bordet og kveldssola — klar av TV-benk & Glassdør Y=484!)
        pb.rect(40, 502, 68, 68, fill="#ffffff", stroke="#475569", sw=1.8, rx=8)
        pb.rect(91, 502, 17, 68, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=4)
        pb.text(65, 540, "Stol", size=9.0, weight="700", fill="#475569")
        pb.rect(40, 628, 68, 68, fill="#ffffff", stroke="#475569", sw=1.8, rx=8)
        pb.rect(91, 628, 17, 68, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=4)
        pb.text(65, 666, "Stol", size=9.0, weight="700", fill="#475569")
        # Sentralt stuebord (180×100 cm — eksisterende bord!) skjøvet 40 cm øst (X=-200..-20) -> ~1,0 m fri foran vestdøra + 76 cm på hver side mot sofaene!
        pb.coffee_table(-200, WMID_W - 50, 180, 100)
        # Diskret stiplet ganglinje som viser rett flyt fra Hall/Kjøkken → 160 cm dobbel verandadør i vest!
        f1x, f1y = pb.p(266, WMID_W)
        f2x, f2y = pb.p(-20, WMID_W)
        f3x, f3y = pb.p(-140, WMID_W - 62)
        f4x, f4y = pb.p(-296, WMID_W)
        pb.path(f"M {f1x:.1f} {f1y:.1f} L {f2x:.1f} {f2y:.1f} Q {f3x:.1f} {f3y:.1f} {f4x:.1f} {f4y:.1f}", stroke="#0d9488", sw=1.7, dash="5,4")
        pb.path(f"M {f4x + 9:.1f} {f4y - 6:.1f} L {f4x:.1f} {f4y:.1f} L {f4x + 9:.1f} {f4y + 6:.1f}", stroke="#0d9488", sw=1.8)
        pb.text(-168, 508, "Fri flyt → vestdør (≥150 åpn.)", size=8.0, weight="700", fill="#0f766e")

    # ORIGINAL CHIMNEY + H2O FIREPLACE NESTLED AGAINST EXISTING SW MASONRY WALL (Y=815, NO WALL EAST OF CHIMNEY!)
    cx, cy, cw_p, ch_p = 135, 720, 95, 55
    pb.rect(79 - 95, 720 - 18, 95, 92, fill="#ef4444", opacity=0.09, stroke="#dc2626", sw=1.5, dash="6,4")
    pb.text(32, 745, "100 cm", size=10.5, weight="700", fill="#dc2626")
    pb.text(32, 759, "brannsone", size=9.5, weight="600", fill="#dc2626")
    pb.rect(25, 774, 50, 28, fill="#fef3c7", stroke="#b45309", sw=1.3, rx=2)
    pb.text(50, 792, "Ved", size=9.5, weight="700", fill="#92400e")
    pb.rect(79, 722, 56, 76, fill="#334155", stroke="#0f172a", sw=2.2, rx=2)
    pb.rect(87, 731, 40, 56, fill="#f97316", stroke="#9a3412", sw=1.5, rx=2)
    pb.rect(79, 734, 8, 46, fill="#fef08a", stroke="#b45309", sw=1.3)
    pb.rect(85, 722, 42, 8, fill="#fef08a", stroke="#b45309", sw=1.3)
    pb.text(107, 755, "H2O", size=11, weight="800", fill="#ffffff")
    pb.text(107, 769, "PEIS", size=10, weight="800", fill="#ffffff")
    pb.rect(cx, cy, cw_p, ch_p, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw_p / 2, cy - 8, "Orig. pipe 95×55", size=10, weight="700", fill="#9a3412")

    # SPISESTUE (14,0 m² — 12-pers langbord 300×100 cm + Skjenk 1,90 m under vestvindu + 2 Vitrineskap!) & HERSKAPELIG KJØKKEN (16,8 m²)!
    pb.dining_table(285, 964, 300, 100, seats=12)
    # Lav skjenk (1,90 × 0,42 m) under vestvinduet (90 cm brystning -> går rett under vindu Y=920..1040, 75 cm til bordkant!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(28, 885, 42, 190, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
        pb.text(49, 980, "Skjenk 1,9 m", size=8.6, weight="700", fill="#475569", rotate=-90)
        # Vitrineskap 1 (1,00 × 0,40 m) mot murveggen i NV (X=28..128, Y=824..864 — 56 cm klar nord for vestvinduet!)
        pb.rect(28, 824, 100, 40, fill="#fefce8", stroke="#92400e", sw=1.6, rx=3)
        pb.line(34, 862, 122, 862, stroke="#0284c7", sw=2.2)
        pb.text(78, 848, "Vitrineskap 1,0 m", size=8.0, weight="700", fill="#92400e")
        # Vitrineskap 2 (1,04 × 0,40 m) på fast sørvegg mellom sørvindu & M20×23 verandadør (X=214..318 -> 15 cm klar av dørkarm!)
        pb.rect(214, 1102, 104, 40, fill="#fefce8", stroke="#92400e", sw=1.6, rx=3)
        pb.line(220, 1104, 312, 1104, stroke="#0284c7", sw=2.2)
        pb.text(266, 1126, "Vitrineskap 1,0 m", size=8.0, weight="700", fill="#92400e")
    # 100 % GJENBRUK AV EKSISTERENDE 2020 SIGDAL-KJØKKEN (alle 9 moduler = 610 cm gjenbrukt!) + 1 nytt 60 høyskap (Frys/Apparat) + 1 nytt 60 skap!
    # 1) Nordvegg (X=438..845 = 407 cm, Y=734..794): 60 Kjøl [Sigdal] | 60 Frys/Apparat [Ny] | 80 Skuff #1 [Sigdal] | 60 Platetopp+Ovn [Sigdal] | 80 Skuff #2 [Sigdal] | 67 Hjørne/Kaffe!
    pb.rect(438, 734, 404, 60, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.rect(440, 737, 58, 54, fill="#ecfdf5", stroke="#059669", sw=1.3)
    pb.text(469, 761, "Kjøl 60", size=8.0, weight="800", fill="#047857")
    pb.text(469, 773, "(Sigdal)", size=6.8, weight="600", fill="#059669")
    pb.rect(500, 737, 58, 54, fill="#fefce8", stroke="#d97706", sw=1.3, dash="4,2")
    pb.text(529, 760, "Frys /", size=7.6, weight="800", fill="#92400e")
    pb.text(529, 772, "App. 60*", size=7.2, weight="700", fill="#b45309")
    pb.rect(560, 737, 78, 54, fill="#ecfdf5", stroke="#059669", sw=1.3)
    pb.text(599, 761, "80 Skuff #1", size=7.8, weight="800", fill="#047857")
    pb.text(599, 773, "(skuff-i-skuff)", size=6.4, weight="600", fill="#059669")
    # SENTER: Eksist. 60 cm Sigdal platetopp + stekeovn (X=640..700 — 100 % symmetrisk mellom 80+80 skuffeseksjoner!)
    pb.rect(640, 736, 60, 56, fill="#1e293b", stroke="#0f172a", sw=1.8, rx=2)
    for bx_r, by_r, rr_r in [(656, 752, 7), (684, 752, 7), (656, 776, 7), (684, 776, 7)]:
        draw_circle(pb, bx_r, by_r, rr_r, fill="none", stroke="#94a3b8", sw=1.3, dash=None)
    pb.text(670, 807, "60 Platetopp+Ovn (Sigdal)", size=8.4, weight="800", fill="#334155")
    pb.rect(702, 737, 78, 54, fill="#ecfdf5", stroke="#059669", sw=1.3)
    pb.text(741, 761, "80 Skuff #2", size=7.8, weight="800", fill="#047857")
    pb.text(741, 773, "(skuff-i-skuff)", size=6.4, weight="600", fill="#059669")
    pb.rect(782, 737, 60, 54, fill="#f1f5f9", stroke="#64748b", sw=1.2)
    pb.text(812, 761, "Kaffe-", size=7.4, weight="700", fill="#475569")
    pb.text(812, 773, "hjørne", size=7.4, weight="700", fill="#475569")

    # 2) Østbenk (X=782..842, Y=794..1142 = 348 cm): Hjørne | 60 Oppvask [Sigdal] | 80 Vask [Sigdal, senter Y=966 = Østvindu #4!] | 30 Vinskap [Sigdal] | 60/80 Skap [Ny]!
    pb.rect(782, 794, 60, 348, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.rect(785, 796, 54, 68, fill="#f8fafc", stroke="#94a3b8", sw=1.1)
    pb.text(812, 834, "Hjørne", size=7.4, weight="700", fill="#64748b")
    # 60 cm Sigdal integrert oppvaskmaskin (Y=866..926 -> rett nord for vask!)
    pb.rect(785, 866, 54, 58, fill="#ecfdf5", stroke="#059669", sw=1.3)
    pb.text(812, 898, "Oppv. 60", size=7.6, weight="800", fill="#047857")
    # 80 cm Sigdal vaskeskap eksakt sentrert foran Østvindu #4 (Y=926..1006, senter 966!)
    pb.rect(785, 926, 54, 80, fill="#ecfdf5", stroke="#059669", sw=1.6, rx=2)
    pb.rect(793, 938, 38, 56, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(774, 966, "80 Vask (Sigdal)", size=8.0, weight="800", fill="#0369a1", rotate=-90)
    # 30 cm Sigdal Vinskap rett sør for vask (Y=1008..1038 — kort vei til spisebord & terrasse!)
    pb.rect(785, 1008, 54, 30, fill="#fce7f3", stroke="#be185d", sw=1.3, rx=2)
    pb.text(812, 1026, "Vin 30", size=7.4, weight="800", fill="#9d174d")
    # 1 nytt 70/80 cm benkeskap mot sør (Y=1040..1116) + 26 cm fri mot sørvindu
    pb.rect(785, 1040, 54, 76, fill="#fefce8", stroke="#d97706", sw=1.2, dash="4,2")
    pb.text(812, 1081, "Skap 80*", size=7.4, weight="700", fill="#92400e")

    # 3) Kjøkkenøy (1,60 × 1,00 m, X=555..655, Y=895..1055): 100 % GJENBRUK = 2 × 80 cm Sigdal skuff-i-skuff (#3 + #4) + 35 cm overheng vest m/ 3 barstoler!
    pb.rect(555, 895, 100, 160, fill="#ecfdf5", stroke="#059669", sw=2.2, rx=5)
    pb.rect(590, 898, 62, 78, fill="#ffffff", stroke="#059669", sw=1.2, rx=2)
    pb.rect(590, 977, 62, 75, fill="#ffffff", stroke="#059669", sw=1.2, rx=2)
    pb.line(590, 895, 590, 1055, stroke="#059669", sw=1.4, dash="5,4")   # 35 cm sitteoverheng vest
    for sy_b in [927, 975, 1023]:
        draw_circle(pb, 539, sy_b, 15, fill="#ffffff", stroke="#475569", sw=1.5, dash=None)
        draw_circle(pb, 539, sy_b, 9, fill="#f1f5f9", stroke="#94a3b8", sw=1.0, dash=None)
    pb.text(621, 932, "80 Skuff #3", size=7.4, weight="800", fill="#047857")
    pb.text(621, 944, "(Sigdal)", size=6.6, weight="600", fill="#059669")
    pb.text(621, 1011, "80 Skuff #4", size=7.4, weight="800", fill="#047857")
    pb.text(621, 1023, "(Sigdal)", size=6.6, weight="600", fill="#059669")
    pb.text(605, 1072, "Øy 1,60×1,00 m (2×80 Sigdal!)", size=8.4, weight="800", fill="#047857")

    # =========================================================================
    # 8. EXISTING 1946 WALLS OVERLAY (ORANGE DASHED) + BLUE ROOF OVERLAY (0,60 m OVERHANG)
    # =========================================================================
    draw_existing_walls_overlay(pb, floor=1)

    # BLUE ROOF OVERLAY ON 1.ETG (SAME STYLE AS ALT 3 SYMMETRISK — INCL. 0,60 m OVERHANG & WEST WING VALLEYS/GRADRENNER!):
    ov = 60
    wy_mid = (wy1 + wy2) / 2.0        # 618,5 cm (exact centerline of 4,07 m west wing!)
    half_w = (wy2 - wy1) / 2.0        # 203,5 cm -> 32,7° parallel gable meets main roof at X = 203,5 cm!
    # 1) Continuous T-shaped outer roof eave contour (0,60 m overhang around main house + west wing!)
    roof_pts = [
        (-ov, -ov), (866 + ov, -ov), (866 + ov, tl + ov), (-ov, tl + ov),
        (-ov, wy2 + ov), (-wd - ov, wy2 + ov), (-wd - ov, wy1 - ov), (-ov, wy1 - ov),
    ]
    pb.poly(roof_pts, fill="none", stroke="#0284c7", sw=2.3, dash="12,6")
    # 2) Main 32,7° roof ridge (X = 433)
    pb.line(rx, -ov, rx, tl + ov, stroke="#0284c7", sw=2.4, dash="14,6", opacity=0.88)
    # 3) West wing 32,7° gable ridge + BOTH valleys / gradrenner (exact 45° plan lines -> +33 cm clear north of chimney!)
    pb.line(-wd - ov, wy_mid, half_w, wy_mid, stroke="#0284c7", sw=2.3, dash="12,6", opacity=0.88)
    pb.line(-ov, wy1 - ov, half_w, wy_mid, stroke="#0284c7", sw=2.1, dash="8,5", opacity=0.88)   # Nord-gradrenne/kilrenne
    pb.line(-ov, wy2 + ov, half_w, wy_mid, stroke="#0284c7", sw=2.1, dash="8,5", opacity=0.88)   # Sør-gradrenne/kilrenne (+33 cm klar pipe!)
    pb.text(192, wy_mid - 8, "Tverrfløy-møne 32,7°", size=9.0, weight="800", fill="#0369a1")
    pb.text(145, 676, "Grad-/kilrenne (+33 cm klar av pipe!)", size=9.2, weight="800", fill="#0369a1")
    pb.text(752, tl + ov + 24, "Blå stiplet = tak 32,7° inkl. 0,60 m utstikk", size=9.8, weight="800", fill="#0369a1")
    # 4) Unified 32,7° subordinate symmetric saltak over ALT 4 6,00 × 3,30 m nord-tilbygg (møne X=566 / Z=5,13 m, 20 cm Ø/V & 30 cm N utstikk!)
    pb.rect(px1 - 20, py1 - 30, (866 + 20) - (px1 - 20), -py1 + 30, fill="none", stroke="#0284c7", sw=1.9, dash="10,5", opacity=0.84)
    pb.line(566.0, py1 - 30, 566.0, 0, stroke="#0284c7", sw=1.9, dash="10,5", opacity=0.84)
    pb.text(566.0, py1 - 40, "32,7° parallelt saltak (ALT 4: 6,00 × 3,30 m • møne 5,13 m)", size=9.2, weight="800", fill="#0369a1")

    # 100 % UBRUTT LYSLINJE / GJENNOMSYN NORD → SØR (54 cm helglass sidefelt V + M11 øst → 140 cm åpning → 96 cm Hall → 135 cm glassdør → M20×23 Syd!)
    if not getattr(pb, "tech_mode", False):
        pb.poly([(344, -150), (402, -150), (402, 725), (521, tl), (345, tl), (344, 725)],
                fill="#f59e0b", stroke="#d97706", sw=1.5, dash="8,5", opacity=0.14)
        pb.line(374, -150, 374, tl + 60, stroke="#d97706", sw=2.0, dash="10,6")
        pb.text(362, 705, "LYSLINJE NORD → SØR (helglass V → M20 Syd!)", size=8.2, weight="900", fill="#b45309", rotate=-90)

    # =========================================================================
    # 9. ROOM LABELS
    # =========================================================================
    # Vertikal teknisk sjakt (El + Vent) langs trappens sørvegg (Y=258..286 — 100 % på linje fra Kjeller → 1.etg Kott → 2.etg Bod/Vask → Loft!)
    pb.rect(48, 260, 66, 26, fill="#7c3aed", stroke="#ffffff", sw=1.3, rx=2)
    pb.text(81, 277, "Sjakt El+Vent", size=6.4, weight="800", fill="#ffffff")

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(350, 68, "SLUSE / FLIS", size=10.6, weight="800", fill="#c2410c")
    pb.text(350, 83, "2,3 m² (fliser m/ varme)", size=8.6, weight="700", fill="#9a3412")
    pb.room_label(342, 346, "Privat Hall", "9,3 m²")
    pb.text(510, 78, "WC", size=12, weight="800", fill="#0f172a")
    pb.text(510, 93, "1,4 m²", size=10, weight="700", fill="#475569")
    pb.text(510, 106, "(dør i sluse)", size=8.0, weight="600", fill="#64748b")
    pb.room_label(698, 208, "Bad 1.etg", "9,1 m²")
    pb.room_label(672, 608, "Sov / Kontor", "13,0 m²")
    pb.text(196, 522, "STUE ~27,5 m²", size=14.5, weight="800", fill="#059669")
    pb.text(196, 539, "(firkantet 4,35 m innv. • 180×100 bord)", size=8.6, weight="700", fill="#047857")
    pb.text(225, 868, "SPISESTUE ~14,0 m²", size=16, weight="800", fill="#854d0e")
    pb.text(636, 842, "KJØKKEN ~16,8 m² (100 % Sigdal 2020-gjenbruk!)", size=12.5, weight="800", fill="#047857")

    # =========================================================================
    # 10. DIMENSIONS
    # =========================================================================
    pb.dim_h(0, 866, -420, "8,66 m (ALT 4 nord-tilbygg: 6,00 × 3,30 m = 2,60 m portal/bislag + 3,40 m groventré/kjeller)", bold=True)
    pb.dim_h(-wd, 0, -420, "3,00 m vest", color="#059669", bold=True)
    pb.dim_h(-wd - WEST_SLATE, -wd, -384, "1,50", color="#475569")
    pb.dim_v(1042, -330, 0, "3,30 m ALT 4 (~3 m innv.)", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(-wd - WEST_SLATE - 45, 0, wy1, "3,45 m (NV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 45, wy1, wy2, "4,77 m stamme (4,35 m innv. • ALT B)", color="#0f172a", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 45, wy2, tl, "3,44 m (SV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - WEST_SLATE - 45, tl, tl + 400, "4,00 m skifer sør (+3,04 m U.13 under)", color="#475569", bold=True)
    pb.dim_v(960, 0, tl, "11,66 m (Liten nå)", bold=True, text_offset=24)
    pb.dim_v(960, tl, tl + 304, "+3,04 m U.13", color="#dc2626", bold=True, text_offset=24)


def draw_konsolidering_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    hs_x = 470          # REUSES exact existing 1946 west wall of Hovedsoverom (orange dashed line X=470!)
    s3x = SOV3_X
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D   # 4,07 × 2,80 m = 11,4 m² — directly on 1.etg Stue roof!

    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(wo, wo), (866 - wo, wo), (866 - wo, tl - wo), (wo, tl - wo)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # LÅST 2-ETG VESTFLØY (ALT B: 4,77 × 3,00 m = 12,1 m² innv. Hagestue / Utsiktsstue) + FRITTHENGENDE 4,77 m² NV GLASSBALKONG (0 SØYLER)!
    wmid = (wy1 + wy2) / 2.0
    outer_v = [(-wd, wy1), (0, wy1), (0, wy2), (-wd, wy2)]
    inner_v = [(-wd + wo, wy1 + wo), (0, wy1 + wo), (0, wy2 - wo), (-wd + wo, wy2 - wo)]
    pb.poly(outer_v, fill="#334155", stroke="#0f172a", sw=2.8)
    pb.poly(inner_v, fill="#fffbeb", stroke="#334155", sw=1.8)
    # 3 × 100×140 vest + 1 × 120×140 sør + 120×228 balkongdør nord ut på NV glassbalkong
    for wy_a, wy_b in [(407.5, 507.5), (533.5, 633.5), (659.5, 759.5)]:
        pb.window_v(-wd + wo / 2, wy_a, wy_b, wo)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)
    if not getattr(pb, "tech_mode", False):
        pb.rect(-wd + 44, wy2 - 104, 180, 66, fill="#ffffff", stroke="#475569", sw=1.5, rx=6)
        pb.rect(-wd + 44, wy2 - 56, 180, 18, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=3)
        pb.rect(-wd + 76, wmid - 16, 110, 48, fill="#ffffff", stroke="#475569", sw=1.4, rx=4)
        pb.rect(-wd + 44, wy1 + 42, 62, 62, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)
    pb.text(-wd / 2, wmid - 26, "HAGESTUE / VESTFLØY", size=12.5, weight="800", fill="#047857")
    pb.text(-wd / 2, wmid - 8, "12,1 m² innv. (ALT B)", size=10.5, weight="700", fill="#334155")
    pb.text(-wd / 2, wmid + 10, "(3×100 vest • 1×120 sør)", size=8.6, weight="600", fill="#475569")

    # FRITTHENGENDE NV GLASSBALKONG — 4,77 m² (3,00 × 1,59 m • 0 stolper • rammeløst glassrekkverk • flukter midtsprosse Y=1,86!)
    by_n = 186.0
    bd = wy1 - by_n
    pb.rect(-wd, by_n, wd, bd, fill="#fef3c7", stroke="#334155", sw=2.2, opacity=0.88)
    for py_b in range(int(by_n) + 18, int(wy1), 18):
        pb.line(-wd + 3, py_b, -3, py_b, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.line(-wd + 3, wy1, -wd + 3, by_n + 3, stroke="#0284c7", sw=4.2)
    pb.line(-wd + 3, by_n + 3, -3, by_n + 3, stroke="#0284c7", sw=4.2)
    pb.line(-wd + 3, wy1, -wd + 3, by_n + 3, stroke="#bae6fd", sw=2.0)
    pb.line(-wd + 3, by_n + 3, -3, by_n + 3, stroke="#bae6fd", sw=2.0)
    pb.double_terrace_door_h(-150, wy1 + wo / 2, 120, wall_t=wo, swing_down=False)
    if not getattr(pb, "tech_mode", False):
        pb.rect(-280, 206, 56, 56, fill="#ffffff", stroke="#334155", sw=1.5, rx=8)
        pb.rect(-82, 206, 56, 56, fill="#ffffff", stroke="#334155", sw=1.5, rx=8)
        draw_circle(pb, -150, 234, 24, fill="#ffffff", stroke="#475569", sw=1.4, dash=None)
    pb.text(-150, by_n - 12, "NV GLASSBALKONG 4,77 m² (3,00×1,59 • 0 søyler)", size=9.2, weight="800", fill="#0284c7")
    pb.text(-18, 152, "Fastkarm", size=7.6, weight="800", fill="#059669", rotate=-90)

    # STØRRE SYD-VERANDA 2. ETG — 11,9 m² (3,90 × 3,04 m): 2 SØYLER LANDER RETT PÅ FORBEREDT SØR-GRUNNMUR (Y=14,70 m)!
    pb.rect(8, tl, 850, 304, fill="none", stroke="#dc2626", sw=1.8, dash="10,6", opacity=0.72)
    pb.text(122, tl + 294, "Forberedt sør-grunnmur (+3,04 m)", size=9.2, weight="800", fill="#dc2626")
    # HEB 220 innfelt i 20 cm gulv langs X=4,27 (Y=7,25..11,66 — klargjort for søyle ved Y=11,66 ved fremt. Stor!)
    pb.line(cw, EX_Y725, cw, tl, stroke="#7c3aed", sw=2.6, dash="8,4")
    pb.text(cw - 12, 960, "HEB 220 i 20 cm gulv", size=8.6, weight="800", fill="#6d28d9", rotate=-90)

    sv_w, sv_d = 390, 304
    sv_x = int(rx - sv_w / 2)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.78)
    for bx in range(sv_x + 20, sv_x + sv_w, 20):
        pb.line(bx, tl + 2, bx, tl + sv_d - 2, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(sv_x + 6, tl + 6, sv_w - 12, sv_d - 12, fill="none", stroke="#059669", sw=1.6, dash="6,4")
    # 2 solide søyler som lander RETT PÅ den nye sør-grunnmuren (Y = 14,62 m)!
    pb.rect(sv_x + 8, tl + sv_d - 22, 16, 16, fill="#dc2626", stroke="#7f1d1d", sw=1.8)
    pb.rect(sv_x + sv_w - 24, tl + sv_d - 22, 16, 16, fill="#dc2626", stroke="#7f1d1d", sw=1.8)
    if not getattr(pb, "tech_mode", False):
        # Generous 6-seat dining / lounge table on the enlarged 11,9 m² South Veranda!
        pb.rect(343, tl + 112, 180, 86, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
        for cx_c in [356, 412, 468]:
            pb.rect(cx_c, tl + 80, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
            pb.rect(cx_c, tl + 206, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(rx, tl + 34, "SYD-VERANDA — 11,9 m² (3,90 × 3,04 m)", size=12.5, weight="800", fill="#047857")
    pb.text(rx, tl + 54, "(2 søyler PÅ forberedt sør-grunnmur Y=14,70 • HEB 220 inne)", size=9.6, weight="700", fill="#dc2626")

    # North-west core in 2.etg:
    #   * Bod / Vask (4,3 m², X=21..307, Y=250..435 minus recessed 95×55 cm hallway wardrobe in NE!)
    #   * 80 cm Bod/Vask door (Y=352..432) & built-in wardrobe (Y=256..351) SIDE BY SIDE facing EAST into hall!
    #   * REUSES EXACT EXISTING L-CORNER (427..470, 435) + (470, 21..435) JUST LIKE 1. ETG (0 columns inside rooms!)
    #   * EQUAL kids' bedrooms: Hovedsov 13,0 m², Bad 7,2 m², Sov 2 = 10,0 m², Soverom 3 = 10,0 m²!
    HS_Y = 380
    BAD2_Y = 583
    SOV2_Y = 833
    BOD_NY = 258   # Aligned 100 % over 1F STAIR_Y=258 -> 6 cm clear south of mirrored Trapp west window (Y=126..246)!
    pb.rect(wo, BOD_NY, 307 - wo, EX_Y435 - BOD_NY, fill="#ecfdf5", opacity=0.92)
    pb.rect(EX_252, BOD_NY, 55, 96, fill="#fef3c7", opacity=0.88)
    pb.rect(239, wo, (hs_x - 7) - 239, BOD_NY - wo, fill="#f8fafc", opacity=0.94)
    pb.rect(307, BOD_NY, (hs_x - 7) - 307, EX_Y435 - BOD_NY, fill="#f8fafc", opacity=0.76)

    pb.rect(hs_x + 7, wo, (866 - wo) - (hs_x + 7), HS_Y - wo, fill="#f0fdf4", opacity=0.78)           # Hovedsoverom (13,0 m²!)
    pb.rect(hs_x + 7, HS_Y, (866 - wo) - (hs_x + 7), EX_Y435 - HS_Y, fill="#eff6ff", opacity=0.88)    # Bad 2.etg north (east of X=470)
    pb.rect(cw + 7.5, EX_Y435, (866 - wo) - (cw + 7.5), BAD2_Y - EX_Y435, fill="#eff6ff", opacity=0.88)  # Bad 2.etg south (7,2 m²!)
    pb.rect(cw + 7.5, BAD2_Y, (866 - wo) - (cw + 7.5), SOV2_Y - BAD2_Y, fill="#fef3c7", opacity=0.65) # Sov 2 (10,0 m²!)
    pb.rect(s3x + 6, SOV2_Y, (866 - wo) - (s3x + 6), (tl - wo) - SOV2_Y, fill="#f0fdf4", opacity=0.74)  # Soverom 3 (10,0 m²!)

    pb.rect(wo, EX_Y435, (cw - 7.5) - wo, 748 - EX_Y435, fill="#fefce8", opacity=0.88)
    pb.rect(wo, 748, (cw - 7.5) - wo, SOV2_Y - 748, fill="#fffbeb", opacity=0.90)
    pb.rect(wo, SOV2_Y, (s3x - 6) - wo, (tl - wo) - SOV2_Y, fill="#fffbeb", opacity=0.90)

    pb.rect(309, EX_Y435, 110, SOV2_Y - EX_Y435, fill="#f1f5f9", opacity=0.80)
    pb.line(309, EX_Y435, 309, SOV2_Y, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(364, 588, "Gangpassasje 110 cm", size=12, weight="700", fill="#64748b", rotate=-90)

    pb.wall_h(wo, hs_x, BOD_NY, 12)
    pb.wall_v(EX_252, BOD_NY, 354, 12)                                  # Back wall of built-in hallway wardrobe (reuses X=252!)
    pb.wall_h(EX_252, 307, 354, 10)                                     # Divider between built-in wardrobe & 80 cm Bod/Vask door
    pb.wall_v(307, 354, EX_Y435, 12)                                    # East wall holding 80 cm Bod/Vask door (flush w/ wardrobe!)
    pb.wall_h(wo, 307, EX_Y435, 14, fill="#1e293b")                    # REUSED existing Y=435 west wall (NO door into Spisestue!)
    pb.wall_v(hs_x, wo, EX_Y435, 14, fill="#1e293b")                   # REUSED existing 1946 wall X=470 down to (470, 435)!
    pb.wall_h(cw, hs_x, EX_Y435, 14, fill="#1e293b")                   # REUSED existing L-corner (427..470, 435) — SAME AS 1. ETG!
    pb.wall_v(cw, EX_Y435, SOV2_Y, 15, fill="#1e293b")                 # REUSED existing 1946 center ridge wall (X=427, Y=435..828!)
    # Vertical plumbing shaft aligned 100 % with 1.etg (SOUTH of red structural column (427, 435)!)
    pb.rect(cw - 6, 456, 12, 18, fill="#0284c7", stroke="#ffffff", sw=1.2, rx=2)
    pb.text(412, 469, "Rør → 1.etg", size=8.8, weight="700", fill="#0369a1", anchor="end")
    pb.text(rx + 14, 985, "Mønebjelke i tak (3,17 m spenn)", size=10, weight="700", fill="#0369a1", rotate=-90)
    pb.wall_h(hs_x, 866 - wo, HS_Y, 12)                                # Hovedsov / Bad 2.etg wall (Y=380 -> 13,0 m² Hovedsov!)
    pb.wall_h(cw, 866 - wo, BAD2_Y, 12)                                # Bad 2.etg / Sov 2 wall (Y=572 -> 7,2 m² Bad!)
    pb.wall_h(cw, 866 - wo, SOV2_Y, 12)                                # Sov 2 / Soverom 3 wall (Y=828 -> 10,0 m² / 10,0 m² EQUAL!)
    pb.wall_v(s3x, SOV2_Y, tl - wo, 12)
    pb.wall_h(wo, 135, 748, 14, fill="#334155")
    pb.text(78, 738, "Romdeler", size=10, weight="800", fill="#334155")

    pb.door(342, BOD_NY, 90, "h_right_down", wall_t=12)                 # EI60-ready apartment door from open Hall/Repos
    pb.door(307, 356, 80, "v_down_left", wall_t=12)                     # 80 cm Bod/Vask door opening into hall (side-by-side w/ wardrobe!)
    pb.door(hs_x, 282, 82, "v_down_right", wall_t=14)                  # Hovedsoverom (on reused existing wall X=470!)
    pb.door(cw, 571, 80, "v_up_right", wall_t=15)                      # Bad 2.etg door (back-to-back w/ Sov 2 door at Y=583!)
    pb.door(cw, 595, 82, "v_down_right", wall_t=15)                    # Sov 2 door
    pb.door(s3x, 849, 80, "v_down_right", wall_t=12)                   # Soverom 3 door

    # 2.etg Vest-verandadør — M16×23 (160 × 230 cm modul -> >=150 cm fri åpning, Y=503,5..663,5, sentrert på WMID=583,5!)
    DY1, DY2 = WMID_W - 80, WMID_W + 80
    pb.rect(0, DY1, wo, 160, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(wo / 2, DY1, wo / 2, DY2, stroke="#0284c7", sw=3)
    pb.line(0, DY1, -78, DY1, stroke="#334155", sw=2.4)
    pb.line(0, DY2, -78, DY2, stroke="#334155", sw=2.4)
    px_w, py_w1 = pb.p(0, DY1)
    _, py_w2 = pb.p(0, DY2)
    pb.path(f"M {px_w - 78:.1f} {py_w1:.1f} A 78 78 0 0 0 {px_w:.1f} {py_w1 + 78:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w - 78:.1f} {py_w2:.1f} A 78 78 0 0 1 {px_w:.1f} {py_w2 - 78:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.double_terrace_door_h(rx, tl - wo / 2, 160, wall_t=wo, swing_down=False)
    pb.text(rx, tl - 26, "Verandadør S 2F: M16×23 (9 cm klar Sov 3!)", size=8.0, weight="800", fill="#0369a1")

    pb.window_h(130, 250, wo / 2, wo)           # Hall/Trapp nord (M12×14 = 120×140 -> flukter 100 % med 1.etg halvvindu 130..190 & klar av portal!)
    pb.window_v(wo / 2, 126, 246, wo)           # Trapp vest (M12×14 = 120×140 — 126 cm fra nord, 100 % speiler SV 920..1040!)
    # (Bod/Vask vest-halvvindu UTGÅR i ALT B -> 100 % ren, symmetrisk vestfasade + rolig bakvegg på 14,2 m² Vest-veranda!)
    pb.window_v(wo / 2, 920, 1040, wo)          # Sofastue vest: KUN 1 vindu (M12×14 = 120×140 — 100 % linjert m/ 1.etg Spisestue!)
    pb.window_h(85, 205, tl - wo / 2, wo)       # Sørgavl vest (M12×13 = 120×130)
    pb.window_h(661, 781, tl - wo / 2, wo)      # Sørgavl øst (M12×13 = 120×130)
    # 4 100 % SPEILSYMMETRISKE ØSTVINDUER (M12×13 = 120 cm hver — 100 % likt 1.etg: 140 | 120 | 190 | 120 | 26 | 120 | 190 | 120 | 140!)
    pb.window_v(866 - wo / 2, 140, 260, wo)     # Øst 1: Hovedsov 2.etg / Bad 1.etg (M12×14 = 120×140, 140 cm fra nord)
    pb.window_v(866 - wo / 2, 510, 570, wo)     # Øst 2: Bad 2.etg HALVVINDU (M6×14 = 60×140 — 34 cm klar av dusj Y=3,88..4,76, flukter søndre halvdel av 1.etg Sov #1!)
    pb.window_v(866 - wo / 2, 596, 716, wo)     # Øst 3: Sov 2 2.etg / Sov 1.etg (#2) (M12×14 = 120×140)
    pb.window_v(866 - wo / 2, 906, 1026, wo)    # Øst 4: Soverom 3 2.etg / Kjøkken 1.etg (M12×14 = 120×140, 140 cm fra sør)

    # LOFTSTRAPP LØSNING A (LÅST): Forlenget U-trapp opp til loft ut til X=3,05 + dobbelt stablet Velux takvindu (X=0,60..3,25, Y=126..246)!
    pb.stairs_u(27, 27, 212, 212, floor=2)
    # Extended upper loft run (X=239..305, Y=136..244 -> +66 cm øst i Hall/Repos, 37 cm klar av 2F dør X=3,42!)
    pb.rect(239, 136, 66, 108, fill="#fef3c7", stroke="#d97706", sw=2.0)
    for tx_l in [261, 283]:
        pb.line(tx_l, 136, tx_l, 244, stroke="#92400e", sw=1.3)
    pb.line(239, 190, 302, 190, stroke="#c2410c", sw=2.2)
    pb.poly([(305, 190), (295, 184), (295, 196)], fill="#c2410c", stroke="none")
    # Overhead stacked double Velux skylight (X=60..325, Y=126..246 — 100 % speiler SV Velux 920..1040 & sentrert over øvre loftstrapp!)
    pb.rect(60, 126, 265, 120, fill="#38bdf8", stroke="#0284c7", sw=2.0, dash="8,4", opacity=0.22)
    pb.rect(60, 126, 265, 120, fill="none", stroke="#0284c7", sw=2.0, dash="8,4")
    pb.line(192, 126, 192, 246, stroke="#0284c7", sw=1.6, dash="5,3")
    pb.text(192, 45, "OPP LOFT (Løsning A → X=3,05)", size=9.2, weight="800", fill="#c2410c")
    pb.text(192, 118, "Dobbelt Velux (Y=1,26–2,46)", size=8.2, weight="800", fill="#0369a1")
    pb.text(158, 234, "NED 1.etg", size=9.2, weight="800", fill="#b45309")

    pb.washer_dryer(28, 266, count=2, vertical=False)
    pb.wardrobe(158, 266, 86, 48, "Skap")
    pb.wardrobe(28, 384, 178, 42, "Benk / Skap 1,8 m")
    # Built-in hallway wardrobe (90 × 55 cm) right beside 80 cm Bod/Vask door — opening EAST into hall!
    pb.wardrobe(258, 266, 49, 84, "Gard. 0,9m")
    pb.line(308, 268, 308, 346, stroke="#0284c7", sw=2.2, dash="10,4")

    pb.double_bed(635, 34, w=180, h=200, head="top")
    pb.wardrobe(482, 32, 56, 225, "Skap")
    pb.line(478, 358, 843, 358, stroke="#047857", sw=1.3)
    pb.line(478, 350, 478, 366, stroke="#047857", sw=1.3)
    pb.line(843, 350, 843, 366, stroke="#047857", sw=1.3)
    pb.text(660, 351, "Beholder eksist. X=4,70 & L-hjørne (3,68 × 3,53 m)", size=10.0, weight="800", fill="#047857")

    pb.rect(746, 388, 90, 88, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(746, 388, 836, 476, stroke="#60a5fa", sw=1.2)
    pb.line(836, 388, 746, 476, stroke="#60a5fa", sw=1.2)
    pb.rect(550, 390, 156, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(574, 398, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(640, 398, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(482, 390, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.wardrobe(558, 531, 175, 42, "Skap")

    # Sov 2 (9,8 m²): Alternativt kjøkken vegg-i-vegg m/ Bad nord + seng sør (100 % klar av vindu #3 Y=596..716!)
    pb.rect(596, 593, 236, 78, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(714, 627, "Alternativt kjøkken", size=10.5, weight="800", fill="#c2410c")
    pb.text(714, 643, "(rør rett mot Bad-vegg!)", size=9.5, weight="600", fill="#c2410c")
    pb.single_bed(636, 722, w=200, h=104, head="right")
    pb.wardrobe(444, 692, 56, 130, "Skap")

    # Soverom 3 (9,8 m²): skrivepult nord + seng sør (100 % klar av speilet vindu #4 Y=906..1026!)
    if not getattr(pb, "tech_mode", False):
        pb.rect(662, 846, 164, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
        pb.text(744, 877, "Skrivepult", size=11.5, weight="600", fill="#475569")
    pb.single_bed(636, 1034, w=200, h=102, head="right")
    pb.wardrobe(s3x + 10, 966, 56, 164, "Skap")

    cx, cy, cw_p, ch_p = 135, 720, 95, 55
    pb.rect(cx, cy, cw_p, ch_p, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw_p / 2, cy - 8, "Orig. pipe 95×55 (ingen peis)", size=10, weight="700", fill="#9a3412")

    pb.wardrobe(48, 444, 200, 34, "Skjenk / Buffet 2,0 m")
    pb.dining_table(204, 586, 200, 95, seats=8)

    pb.line(23, 698, 417, 698, stroke="#047857", sw=1.3)
    pb.line(23, 690, 23, 706, stroke="#047857", sw=1.3)
    pb.line(417, 690, 417, 706, stroke="#047857", sw=1.3)
    pb.text(220, 691, "Vestvegg → senter bærevegg: 3 980 mm", size=10.5, weight="800", fill="#047857")

    pb.tv_bench(38, 784, 192, 36)
    if not getattr(pb, "tech_mode", False):
        pb.rect(52, 1004, 250, 80, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
        pb.rect(52, 916, 76, 168, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
        pb.rect(52, 1062, 250, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
        pb.rect(52, 916, 22, 168, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(150, 922, 118, 56)

    draw_existing_walls_overlay(pb, floor=2)

    # BLUE ROOF OVERLAY ON 2.ETG (0,60 m OVERHANG + 32,7° MAIN RIDGE + WEST WING GABLE & VALLEYS/GRADRENNER!):
    ov = 60
    wy_mid = (wy1 + wy2) / 2.0        # 618,5 cm (exact centerline of 4,07 m west veranda/wing!)
    half_w = (wy2 - wy1) / 2.0        # 203,5 cm -> 32,7° parallel gable meets main roof at X = 203,5 cm!
    roof_pts = [
        (-ov, -ov), (866 + ov, -ov), (866 + ov, tl + ov), (-ov, tl + ov),
        (-ov, wy2 + ov), (-wd - ov, wy2 + ov), (-wd - ov, wy1 - ov), (-ov, wy1 - ov),
    ]
    pb.poly(roof_pts, fill="none", stroke="#0284c7", sw=2.3, dash="12,6")
    pb.line(rx, -ov, rx, tl + ov, stroke="#0284c7", sw=2.4, dash="14,6", opacity=0.88)
    pb.line(-wd - ov, wy_mid, half_w, wy_mid, stroke="#0284c7", sw=2.3, dash="12,6", opacity=0.88)
    pb.line(-ov, wy1 - ov, half_w, wy_mid, stroke="#0284c7", sw=2.1, dash="8,5", opacity=0.88)
    pb.line(-ov, wy2 + ov, half_w, wy_mid, stroke="#0284c7", sw=2.1, dash="8,5", opacity=0.88)
    # FULLT TAK & KOTT / LOFT OVER ALT 4 NORD-TILBYGG (6,00 × 3,30 m • 32,7° parallelt saltak • møne 5,13 m -> ~17,0 m² gulv!)
    # Kottdør (70 × 140 cm) fra Hovedsoverom rett mellom Skap (482..538) og seng (635..815) -> direkte tilgang til ~17,0 m² lagringskott!
    pb.rect(266, -330, 866 - 266, 330, fill="#334155", stroke="#0f172a", sw=2.2)
    pb.rect(284, -312, (866 - 18) - 284, 312, fill="#fefce8", stroke="#475569", sw=1.4, opacity=0.92)
    # 1,00 m frihøyde-kurver under 32,7° taket (X = 463 og X = 669 -> 2,06 m bredde = ~6,4 m² >= 1,0 m!)
    pb.line(463, -312, 463, 0, stroke="#d97706", sw=1.4, dash="5,4")
    pb.line(669, -312, 669, 0, stroke="#d97706", sw=1.4, dash="5,4")
    pb.text(456, -156, "h=1,0m", size=7.6, weight="700", fill="#b45309", rotate=-90)
    pb.text(681, -156, "h=1,0m", size=7.6, weight="700", fill="#b45309", rotate=-90)
    # Isolert kottdør (70 × 140 cm, X=538..608, Y=0) fra Hovedsoverom inn på nord-loftet (slår inn i kottet!)
    pb.door(538, wo / 2, 70, "h_right_up", wall_t=wo)
    pb.text(573, -10, "Kottdør 70×140", size=8.0, weight="800", fill="#c2410c")
    # Blå stiplet takkontur (32,7° parallelt saltak inkl. 20 cm Ø/V og 30 cm N utstikk) + mønelinje X=566
    pb.rect(266 - 20, -360, (866 + 20) - (266 - 20), 360, fill="none", stroke="#0284c7", sw=2.1, dash="10,5", opacity=0.88)
    pb.line(566.0, -360, 566.0, 0, stroke="#0284c7", sw=2.2, dash="10,5", opacity=0.88)
    pb.text(566.0, -210, "KOTT / LOFT NORD (~17,0 m² gulv)", size=10.0, weight="800", fill="#0f172a")
    pb.text(566.0, -192, "ALT 4: 6,00×3,30 m • 32,7° (6,4 m² ≥1,0 m)", size=8.4, weight="700", fill="#0369a1")
    pb.text(374, -156, "Skråtak <1,0 m", size=8.2, weight="600", fill="#64748b")
    pb.text(758, -156, "Skråtak <1,0 m", size=8.2, weight="600", fill="#64748b")
    pb.text(786, tl + ov + 20, "Blå stiplet = tak 32,7° inkl. 0,60 m utstikk", size=9.8, weight="800", fill="#0369a1")

    # Vertikal teknisk sjakt (El + Vent) langs trappens sørvegg (Y=258..286 — 100 % på linje fra Kjeller → 1.etg Kott → 2.etg Bod/Vask → Loft!)
    pb.rect(48, 260, 66, 26, fill="#7c3aed", stroke="#ffffff", sw=1.3, rx=2)
    pb.text(81, 277, "Sjakt El+Vent", size=6.4, weight="800", fill="#ffffff")

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(114, 356, "Bod / Vask 4,2 m²", size=12, weight="800", fill="#0f172a")
    pb.room_label(392, 118, "Hall / Repos", "4,4 m²", "(1,65 m øst)")
    pb.room_label(692, 286, "Hovedsoverom", "13,0 m²")
    pb.room_label(640, 484, "Bad 2.etg", "7,6 m²")
    pb.room_label(566, 754, "Sov 2", "9,8 m²")
    pb.room_label(720, 968, "Soverom 3", "9,8 m²")
    pb.text(196, 502, "HOBBY / SPISESTUE ~12,9 m²", size=14.0, weight="800", fill="#854d0e")
    pb.text(204, 868, "TV-STUE / SOFA ~18,4 m²", size=16, weight="800", fill="#059669")
    pb.text(204, 886, "(TV på romdeler/pipe • fri akse til sentrert dør)", size=10, weight="600", fill="#047857")

    pb.dim_h(0, 866, -420, "8,66 m (100 % rett hovedkropp • 6,00×3,30 m Kott Nord)", bold=True)
    pb.dim_h(0, rx, -374, "4,33 m (vest — 3 980 mm innv.)", color="#047857", bold=True)
    pb.dim_h(rx, 866, -374, "4,33 m (øst — 4 110 mm / 3 855 mm)", color="#047857", bold=True)
    pb.dim_h(-wd, 0, -420, "3,00 m vestfløy + NV glass", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 52, "3,90 m (11,9 m² syd-veranda • 2 søyler på ny grunnmur)", color="#059669", bold=True)
    pb.dim_v(-wd - 95, 0, by_n, "1,86 m", color="#64748b", bold=True)
    pb.dim_v(-wd - 95, by_n, wy1, "1,59 m NV", color="#0284c7", bold=True)
    pb.dim_v(-wd - 95, wy1, wy2, "4,77 m (12,1 m² Hagestue ALT B)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 95, wy2, tl, "3,44 m", color="#059669", bold=True)
    pb.dim_v(965, wo, HS_Y, "3,59 m", text_offset=24)
    pb.dim_v(965, HS_Y, BAD2_Y, "2,03 m", text_offset=24)
    pb.dim_v(965, BAD2_Y, SOV2_Y, "2,50 m", text_offset=24)
    pb.dim_v(965, SOV2_Y, tl - wo, "3,12 m", text_offset=24)
    pb.dim_v(1045, -330, 0, "3,30 m Kott N", color="#ea580c", bold=True, text_offset=24)
    pb.dim_v(1045, 0, tl, "11,66 m (Liten nå)", bold=True, text_offset=24)
    pb.dim_v(1045, tl, tl + sv_d, "+3,04 m sør-grunnmur", color="#dc2626", bold=True, text_offset=24)
    pb.dim_v(sv_x + sv_w + 45, tl, tl + sv_d, "3,04 m", color="#059669", bold=True, text_offset=22)


def export_png(svg_path, width=2000):
    import subprocess
    png_path = svg_path.replace(".svg", ".png")
    subprocess.run(["inkscape", svg_path, "--export-type=png", f"--export-filename={png_path}", f"--export-width={width}"], check=True)
    return png_path


def write_floor1_only():
    W, H = 1960, 2480
    pb1 = PlanBuilder(ox=570, oy=660)
    draw_konsolidering_floor1(pb1)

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
        f'<text x="58" y="58" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — LÅST ALT 4: PLAN 1. ETASJE")}</text>',
        f'<text x="58" y="102" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("6,00×3,30 m ALT 4 nord (portal + glass-bislag + groventré + flat Z=0,00) • ALT B vestfløy • 27,5 m² Stue • 16,8 m² Kjøkken • 11,9 m² (3,04 m) Syd-veranda over")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (C+26,8) — ALT 4 6×3 m Nord • Groventré m/ 60 cm benk &amp; 3 m knagger • 4,0 m skifer sør over forberedt +3,04 m U.13</text>',
    ]
    svg.extend(pb1.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<line x1="90" y1="{H - 90}" x2="145" y2="{H - 90}" stroke="#ea580c" stroke-width="3" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="158" y="{H - 84}" font-size="15.5" font-weight="800" fill="#c2410c">{esc("Eksist. 1946-vegger")}</text>')
    svg.append(f'<line x1="335" y1="{H - 90}" x2="390" y2="{H - 90}" stroke="#0284c7" stroke-width="3" stroke-dasharray="10,5"/>')
    svg.append(f'<text x="403" y="{H - 84}" font-size="15.5" font-weight="800" fill="#0369a1">{esc("Tak 32,7° inkl. 0,60 m utstikk & gradrenner (+33 cm klar pipe)")}</text>')
    svg.append(f'<text x="895" y="{H - 84}" font-size="15" font-weight="700" fill="#dc2626">{esc("• Rød stiplet sør = forberedt +3,04 m U.13-grunnmur (bærer 2 veranda-søyler)")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• ALT 4 Nord: 1,80 m portal + 1,50 m glass-bislag (M6×14 vest) + ~6,3 m² varm groventré (M6×14 øst, låsbar M9 mot 10 trinn ned fra flatt Z=0,00) • 13,0 m² Sov/Kontor • 9,1 m² Bad")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_1etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    png = export_png(out, 2000)
    print(f"Wrote {out} and {png}")


def write_floor2_only():
    import shutil
    W, H = 1960, 2480
    pb2 = PlanBuilder(ox=535, oy=660)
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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — LÅST ALT 4: PLAN 2. ETASJE (ALT B + NV GLASS + 3,04 m SYD)")}</text>',
        f'<text x="58" y="99" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("12,1 m² Hagestue (ALT B) • 4,77 m² fritthengende NV glassbalkong • 11,9 m² (3,90×3,04 m) Syd-veranda på 2 søyler • HEB 220 • 17 m² Kott Nord")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="23.5" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (C+29,6) — 13,0 m² Hovedsov • 7,6 m² Bad • 9,8 / 9,8 m² barnerom • Hobby/Spis • 12,1 m² Hagestue • 11,9 m² Syd-veranda</text>',
    ]
    svg.extend(pb2.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<line x1="90" y1="{H - 90}" x2="145" y2="{H - 90}" stroke="#ea580c" stroke-width="3" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="158" y="{H - 84}" font-size="15.5" font-weight="800" fill="#c2410c">{esc("Eksist. 1946-vegger")}</text>')
    svg.append(f'<line x1="335" y1="{H - 90}" x2="390" y2="{H - 90}" stroke="#0284c7" stroke-width="3" stroke-dasharray="10,5"/>')
    svg.append(f'<text x="403" y="{H - 84}" font-size="15.5" font-weight="800" fill="#0369a1">{esc("NV glassbalkong (3,00×1,59 m • 0 søyler • flukter midtsprosse Y=1,86)")}</text>')
    svg.append(f'<text x="980" y="{H - 84}" font-size="15" font-weight="700" fill="#6d28d9">{esc("• HEB 220 innfelt i 20 cm gulv (X=4,27) — 0 kuldebro!")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Låst 11,9 m² (3,90×3,04 m) Syd-veranda på 2 hvite 14×14 søyler rett på forberedt +3,04 m sør-grunnmur (U.13) • 17,0 m² Kott/Loft Nord • Loftstrapp Løsning A")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    png = export_png(out, 2000)
    # Keep alt_nv_liten_balkong_2etg_plan synced 100 % with master 2F plan
    shutil.copyfile(out, os.path.join(OUT_DIR, "alt_nv_liten_balkong_2etg_plan.svg"))
    shutil.copyfile(png, os.path.join(OUT_DIR, "alt_nv_liten_balkong_2etg_plan.png"))
    print(f"Wrote {out}, {png} (+ synced alt_nv_liten_balkong_2etg_plan)")


def write_combined_sheet():
    import shutil
    W, H = 3440, 2500
    pb1 = PlanBuilder(ox=555, oy=660)
    pb2 = PlanBuilder(ox=2220, oy=660)
    draw_konsolidering_floor1(pb1)
    draw_konsolidering_floor2(pb2)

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
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — LÅST ALT 4: KOMPLETT PLANLØSNING 1. + 2. ETASJE")}</text>',
        f'<text x="64" y="106" font-size="20.5" font-weight="500" fill="#cbd5e1">{esc("6,00×3,30 m ALT 4 nord (portal + glass-bislag + barne-groventré + flat Z=0,00) • ALT B 2-etg vestfløy + NV glassbalkong • Låst 11,9 m² (3,04 m) Syd-veranda på 2 søyler")}</text>',
        f'<g transform="translate({W - 115}, 71)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 10,14 0,6 -10,14" fill="#ffffff"/>'
        '<text x="0" y="29" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="860" y="198" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (C+26,8) — ALT 4 6×3 m Nord • Groventré • 27,5 m² Stue • 16,8 m² Kjøkken • 13,0 m² Sov</text>',
        f'<text x="2580" y="198" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (C+29,6) — ALT B Hagestue • NV Glassbalkong • 11,9 m² (3,04 m) Syd-veranda • 3 soverom</text>',
        f'<line x1="1720" y1="168" x2="1720" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="64" y="{H - 118}" width="{W - 128}" height="88" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<line x1="96" y1="{H - 86}" x2="155" y2="{H - 86}" stroke="#ea580c" stroke-width="3" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="168" y="{H - 80}" font-size="16.5" font-weight="800" fill="#c2410c">{esc("Eksist. 1946-vegger")}</text>')
    svg.append(f'<line x1="365" y1="{H - 86}" x2="424" y2="{H - 86}" stroke="#0284c7" stroke-width="3" stroke-dasharray="10,5"/>')
    svg.append(f'<text x="437" y="{H - 80}" font-size="16.5" font-weight="800" fill="#0369a1">{esc("Tak 32,7° inkl. 0,60 m utstikk & gradrenner")}</text>')
    svg.append(f'<text x="820" y="{H - 80}" font-size="16" font-weight="600" fill="#1e293b">{esc("• 1.etg: ALT 4 6,00×3,30 m nord (portal + glass-bislag + groventré + flat Z=0,00) • ALT B vest (80+160+80) • 4,0 m skifer sør over forberedt +3,04 m U.13")}</text>')
    svg.append(f'<text x="96" y="{H - 46}" font-size="16" font-weight="600" fill="#1e293b">{esc("• 2.etg: ALT B 12,1 m² Hagestue (3×100 vest) • Fritthengende 4,77 m² NV glassbalkong • Låst 11,9 m² (3,90×3,04 m) Syd-veranda på 2 søyler + HEB 220 • 17 m² Kott Nord")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    png = export_png(out, 2400)
    # Keep alt_innglasset_plan_1etg_2etg synced 100 % with master 1F+2F plan
    shutil.copyfile(out, os.path.join(OUT_DIR, "alt_innglasset_plan_1etg_2etg.svg"))
    shutil.copyfile(png, os.path.join(OUT_DIR, "alt_innglasset_plan_1etg_2etg.png"))
    print(f"Wrote {out}, {png} (+ synced alt_innglasset_plan_1etg_2etg)")


def main():
    write_floor1_only()
    write_floor2_only()
    write_combined_sheet()


if __name__ == "__main__":
    main()
