#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plan for Myrteveien 6 —
UTKAST «KONSOLIDERING» — KOMPLETT 1. ETASJE + 2. ETASJE SIDE OM SIDE!

1. ETASJE (Rev 1):
  - 0 m nord-tilbygg: Kun overbygd inngang (tak over inngangsdør, 2,30 × 1,90 m) + åpen utvendig kjellertrapp langs nordveggen!
  - Store uteplasser med skifer fra Alt 1:
      * 4,00 m dyp Skiferterrasse Sør i plan med 1. etg (HC-terskel <= 2,5 cm) + overbygd sone under 9,0 m² syd-veranda 2.etg
      * Lun SV-skiferkrok (2,80 × 3,18 m = 8,9 m²) + Skiferplatting NV (2,80 × 3,18 m = 8,9 m²) + belagt trinnfri sti vestover!
  - Vest-tilbygg i 1. etg: 5,30 × 2,80 m (100 % sentrert: 3,18 | 5,30 | 3,18 m) — støtter direkte 14,8 m² vest-veranda i 2. etg!
  - Nord-kjerne (Alt 1 Bad/WC/Sov + KB garderobe/sko + Trapp fra 2.etg):
      * Trapp (4,8 m², 2,12 × 2,12 m — rett under 2.etg-trappen, OPP 2.etg + NED KJELLER)
      * Gang / Garderobe (~11,5 m²): 2,55 m Sko+Benk+Garderobe langs nordvegg (som KB!) + 1,85 m ekstra skoskap/garderobe
        + forberedt 2-mannsbolig felles sluse + 125 cm dobbel glassdør til Stue (0 bad/WC/sov-dører i stuen!)
      * WC (2,1 m²) i NØ — rett i Gangen (som Alt 1 / KB)
      * Bad 1.etg (8,1 m², 4,11 × 1,96 m, Ø 1,50 m snusirkel, trinnfri dusj) — rett på rørsjakten fra Bad 2.etg ned til kjeller!
      * Sov / Kontor (13,1 m², 4,11 × 3,20 m) — dør i den skjermede Gangen (som Alt 1)!
  - Stue (~25 m², fra Alt 2) — LUKKET mot Spisestue ved pipa (Y=775):
      * Fast skillevegg + vednisje lukker mellom Stue og Spisestue (0 rundkjøring rundt pipa!)
      * Vannkappepeis (56 × 78 cm, 2-sidig glass nord+vest) plassert i peishjørnet ved pipa, 100 cm brannsone helt fri!
      * Innfelt TV-/medievegg på Y=318 (null bortkastet plass bak TV!)
  - Spisestue (~13,6 m²) + Kjøkken (~14,8 m²) fra Alt 2:
      * 8-pers spisebord + 100 % sentrert dobbel terrassedør (180 cm, HC-terskel <= 2,5 cm) ut på Skiferterrasse Sør
      * 3,90 m høyskapvegg nord + 3,20 m benk øst + 2,00 × 1,00 m kjøkkenøy!

2. ETASJE (Rev 5 — låst + rørsjakt markert NV på Bad 2.etg):
  - 100 % rett 11,66 × 8,66 m hovedkropp (3 980 | 150 | 4 110 mm; Hovedsov 3 855 mm indre bredde)
  - Åpen Hall/Repos (4,5 m²) + Trapp videre OPP LOFT + Nordvindu i Hall + Smalt 55 cm vindu i Bod/Vask (4,1 m²)
  - Spisestue nord (~12,9 m²) + TV-stue/L-sofa sør (~18,4 m²) + Bad/Sov 2-dører samlet v/ fellesvegg
  - 100 % sentrert 14,8 m² vest-veranda + 100 % sentrert 9,0 m² syd-veranda & dør (Sov 3 = 9,6 m²)

Outputs:
  - assets/images/drawings/plan_konsolidering.svg       (komplett 1. etg + 2. etg side om side)
  - assets/images/drawings/plan_konsolidering_2etg.svg  (2. etg enkeltside)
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
HOVEDSOV_X = 452.5      # 150 mm Hovedsoverom west wall: X=445..460 -> EXACT 3 855 mm interior E-W width!
SOV3_X = 528            # Soverom 3 west wall stepped east of centered 150 cm south door (X=358..508)
WEST_Y1 = 318           # 100 % CENTERED west wing (1F) / west veranda (2F): 3,18 | 5,30 | 3,18 m!
WEST_Y2 = 848
WEST_D = 280            # 2,80 m deep west wing (1F) / west veranda (2F = 14,8 m²)


def draw_circle(pb: PlanBuilder, cx, cy, r, fill="none", stroke="#0284c7", sw=1.3, dash="5,4"):
    px, py = pb.p(cx, cy)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')


def draw_konsolidering_floor1(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    # =========================================================================
    # 1. OUTDOOR SLATE TERRACES (ALT 1) + ACCESSIBLE PATH + PORCH + OPEN BASEMENT STAIR
    # =========================================================================
    # Skiferplatting Nordvest (2,80 × 3,18 m = 8,9 m² — Alt 1!)
    pb.rect(-wd, 0, wd, wy1, fill="#e2e8f0", stroke="#64748b", sw=1.8)
    for gy in range(40, wy1, 46):
        pb.line(-wd, gy, 0, gy, stroke="#cbd5e1", sw=1.0)
    for gx in range(-wd + 56, 0, 56):
        pb.line(gx, 0, gx, wy1, stroke="#cbd5e1", sw=1.0)
    pb.text(-wd / 2, wy1 / 2 - 12, "SKIFERPLATTING NV", size=12.5, weight="800", fill="#475569")
    pb.text(-wd / 2, wy1 / 2 + 8, "(2,80 × 3,18 m = 8,9 m²)", size=10.5, weight="600", fill="#64748b")

    # Skiferterrasse Sør (4,00 m dyp) + Lun SV-skiferkrok (2,80 × 3,18 m) — Alt 1!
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
    pb.text(-wd / 2, (wy2 + tl) / 2 - 10, "Lun SV-skiferkrok", size=12, weight="700", fill="#475569")
    pb.text(-wd / 2, (wy2 + tl) / 2 + 10, "(2,80 × 3,18 m = 8,9 m²)", size=10.5, weight="600", fill="#64748b")
    pb.text(433, tl + 286, "SKIFERTERRASSE SØR — 4,00 m dyp (i plan m/ 1.etg • Alt 1)", size=14.5, weight="800", fill="#334155")
    pb.text(433, tl + 310, "(HC-terskel <= 2,5 cm + drensrist • går rundt SV-hjørnet til vest-tilbygget!)", size=11.5, weight="600", fill="#64748b")

    # Dashed footprint of 9,0 m² South Veranda (2.etg) overhead on 2 slender columns
    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)   # 238..628
    pb.rect(sv_x, tl, sv_w, sv_d, fill="none", stroke="#475569", sw=1.8, dash="8,5")
    pb.rect(sv_x + 8, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 22, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.text(rx, tl + 195, "Overbygd 9,0 m² syd-veranda 2.etg (2 søyler)", size=11.5, weight="700", fill="#475569")

    # Overbygd inngang / KUN TAK OVER INNGANGSDØR (2,30 × 1,90 m, 0 m nord-tilbygg!)
    px1, px2, py1 = 240, 470, -190
    pb.rect(px1, py1, px2 - px1, -py1, fill="#f1f5f9", stroke="#334155", sw=2.2)
    pb.rect(px1 + 6, py1 + 6, px2 - px1 - 12, -py1 - 12, fill="none", stroke="#0284c7", sw=1.4, dash="6,4")
    # 2 slender porch roof columns
    pb.rect(px1 + 8, py1 + 8, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(px2 - 22, py1 + 8, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    # Ø 1,50 m wheelchair turning circle on entry landing
    draw_circle(pb, (px1 + px2) / 2, py1 / 2 + 12, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text((px1 + px2) / 2, py1 - 18, "Kun tak over inngangsdør (2,30 × 1,90 m)", size=11.5, weight="800", fill="#0369a1")
    pb.text((px1 + px2) / 2, py1 / 2 + 16, "Ø 1,50 m", size=10, weight="700", fill="#0284c7")

    # Belagt trinnfri sti vestover fra overbygd inngang -> (a) nord til innkjøring, (b) vest til Trollheggveien
    pb.rect(-340, -150, px1 + 340, 100, fill="#e0f2fe", stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.80)
    pb.rect(-235, -225, 110, 75, fill="#e0f2fe", stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.80)
    pb.text(-70, -104, "Belagt trinnfri sti vestover", size=10.5, weight="800", fill="#0369a1")
    pb.text(-70, -88, "(følger naturlig terreng V→Ø)", size=9.5, weight="600", fill="#0284c7")
    pb.text(-180, -234, "↑ Nordover til innkjøring", size=9.5, weight="700", fill="#0369a1")
    pb.text(-286, -32, "← Trollheggveien (post/søppel)", size=9.5, weight="700", fill="#0369a1")

    # ÅPEN UTVENDIG KJELLERTRAPP langs nordveggen (uten tak / uten nord-tilbygg — som KB!)
    pb.rect(px2, -112, 866 - px2, 112, fill="#f8fafc", stroke="#475569", sw=1.8)
    pb.basement_stairs_h(px2 + 25, -106, 265, 100)
    pb.text((px2 + 866) / 2, -126, "Åpen kjellertrapp (1,10 m • uten tak/nord-tilbygg)", size=11, weight="800", fill="#334155")

    # =========================================================================
    # 2. OUTER SHELL (11,66 × 8,66 m + 5,30 × 2,80 m 1F WEST WING UNDER 2F VERANDA!)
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
    # 3. ZONE TINTS
    # =========================================================================
    # Gang / Garderobe (KB sko/garderobe i nord + skjermet indre gang ned til Y=525!)
    pb.rect(248, wo, 708 - 248, 215 - wo, fill="#f8fafc", opacity=0.95)
    pb.rect(248, 215, (cw - 7.5) - 248, 525 - 215, fill="#f8fafc", opacity=0.92)
    # Recessed TV/media niche south of stairs (Y=250..318 -> flush w/ Stue!)
    pb.rect(wo, 250, 248 - wo, wy1 - 250, fill="#e2e8f0", opacity=0.80)

    # East wet & bedroom wing (Alt 1!)
    pb.rect(710, wo, (866 - wo) - 710, 185 - wo, fill="#eff6ff", opacity=0.92)         # WC (2,1 m² — i gangen!)
    pb.rect(cw + 7.5, 215, (866 - wo) - (cw + 7.5), 423 - 215, fill="#eff6ff", opacity=0.88)  # Bad 1.etg (8,1 m²!)
    pb.rect(cw + 7.5, 423, (866 - wo) - (cw + 7.5), 755 - 423, fill="#f0fdf4", opacity=0.78)  # Sov / Kontor (13,1 m²!)
    pb.rect(cw + 7.5, 755, (866 - wo) - (cw + 7.5), (tl - wo) - 755, fill="#fefce8", opacity=0.85)  # Kjøkken (14,8 m²!)

    # Stue (Alt 2 feel — closed off from Spisestue along Y=775!)
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.90)
    pb.rect(wo, wy1 + wo, 248 - wo, 775 - (wy1 + wo), fill="#fffbeb", opacity=0.90)
    pb.rect(248, 525, (cw - 7.5) - 248, 775 - 525, fill="#fffbeb", opacity=0.90)

    # Spisestue (Alt 2 — south of closed divider Y=775, open east to Kjøkken!)
    pb.rect(wo, 775, (cw + 7.5) - wo, (tl - wo) - 775, fill="#fefce8", opacity=0.86)

    # Gangpassasje (120 cm along bokhylle/Sov wall from glass door Y=525 to Spisestue)
    pb.rect(268, 525, 118, 250, fill="#f1f5f9", opacity=0.78)
    pb.line(268, 525, 268, 775, stroke="#94a3b8", sw=1.6, dash="6,6")
    pb.text(327, 650, "Passasje 120 cm", size=11.5, weight="700", fill="#64748b", rotate=-90)

    # =========================================================================
    # 4. INTERIOR WALLS
    # =========================================================================
    pb.wall_v(248, wo, 525, 12)                 # Stair east wall + Stue/Gang shielded divider down to Y=525!
    pb.wall_h(wo, 248, 250, 12)                 # Stair south wall
    pb.wall_h(wo, 248, wy1, 14)                 # Stue north wall / recessed TV wall (aligned w/ 5,30 m west wing!)
    pb.wall_h(248, cw, 525, 12)                 # Shielded Gang / Stue divider (holds 125 cm double glass door!)

    # WC walls in NE (2,1 m² — right in Gang!)
    pb.wall_v(710, wo, 185, 12)
    pb.wall_h(710, 866 - wo, 185, 12)

    # Center load-bearing wall (150 mm, X=419..434 -> EXACT 3 980 | 150 | 4 110 mm — carries Bad & Sov 2 above!)
    pb.wall_v(cw, 215, 755, 15, fill="#1e293b")
    # Structural ridge/column line markers
    for sy in [215, 423, 755]:
        pb.rect(cw - 6, sy - 6, 12, 12, fill="#dc2626", stroke="#7f1d1d", sw=1.2)

    # East room dividers
    pb.wall_h(cw, 866 - wo, 215, 12)            # Gang / Bad 1.etg
    pb.wall_h(cw, 866 - wo, 423, 14)            # Bad 1.etg / Sov-Kontor (1946 existing 4,23 m load-bearing wall!)
    pb.wall_h(cw, 866 - wo, 755, 12)            # Sov-Kontor / Kjøkken

    # CLOSED DIVIDER WALL BETWEEN STUE & SPISESTUE (NO ROUNDABOUT AROUND CHIMNEY!)
    pb.wall_h(wo, 135, 775, 14, fill="#334155") # Solid divider wall from west corner to original chimney!
    pb.wall_v(wo, 775, wy2 - wo, 14, fill="#334155")  # Clean return closure down to west-wing south wall!
    pb.text(122, 798, "Lukket vegg (0 rundkjøring)", size=10, weight="800", fill="#334155")

    # =========================================================================
    # 5. VERTICAL PLUMBING SHAFT (RØR NED TIL KJELLER — EXACTLY UNDER NV CORNER OF BAD 2.ETG!)
    # =========================================================================
    pb.rect(cw + 8, 382, 24, 24, fill="#0284c7", stroke="#0f172a", sw=1.8, rx=3)
    pb.text(cw + 20, 398, "R", size=12, weight="900", fill="#ffffff")
    pb.text(cw + 48, 372, "Rør → kjeller", size=9.5, weight="800", fill="#0369a1")

    # =========================================================================
    # 6. DOORS (M10 / 90 cm LIVSLØPSSTANDARD IN 1.ETG!)
    # =========================================================================
    # Main entrance door (140/210, HC <= 2,5 cm)
    pb.door(325, wo / 2, 100, "h_right_down", wall_t=wo)
    pb.window_h(280, 325, wo / 2, wo)           # Sidefelt ved ytterdør
    # Prepared 2-mannsbolig shared vestibule (Felles sluse — dashed future EI60 partition!)
    pb.line(248, 178, 435, 178, stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(348, 171, "Klargjort felles sluse (2-mannsbolig)", size=9.5, weight="700", fill="#c2410c")
    # Clean open access into stair (NE -> OPP 2.etg; no door swinging onto stair treads!)
    pb.rect(248 - 7, 32, 14, 96, fill="#f8fafc")
    # WC door (in Gang — swings cleanly out into Gang for spacious WC interior!)
    pb.door(710, 102, 76, "v_down_left", wall_t=12)           # WC i gangen
    # Bad 1.etg door (M10 = 90 cm, in Gang!)
    pb.door(cw, 248, 90, "v_down_right", wall_t=15)           # Bad 1.etg (M10)
    # Sov / Kontor door (M10 = 90 cm, in Gang — ZERO doors in Stue!)
    pb.door(cw, 432, 90, "v_down_right", wall_t=15)           # Sov / Kontor (M10)
    # Wide double glass door (125 cm) separating shielded Gang from Stue!
    pb.rect(280, 525 - 7, 126, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.line(280, 525, 406, 525, stroke="#0284c7", sw=3)
    pb.text(343, 514, "Glassdør 125 cm", size=9.5, weight="700", fill="#0369a1")

    # Terrace doors (HC-terskel <= 2,5 cm):
    # 1. SOUTH double terrace door — 100 % CENTERED on south gable (X=358..508, aligned vertically with 2.etg!)
    pb.double_terrace_door_h(rx, tl - wo / 2, 150, wall_t=wo, swing_down=True)
    # 2. WEST double terrace door from Stue out onto west/SV slate patio
    pb.rect(-wd, 520, wo, 130, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + wo / 2, 520, -wd + wo / 2, 650, stroke="#0284c7", sw=3)
    pb.text(-wd - 28, 585, "HC <=2,5", size=9.5, weight="700", fill="#0284c7", rotate=-90)

    # =========================================================================
    # 7. WINDOWS (ALIGNED VERTICALLY WITH 2.ETG!)
    # =========================================================================
    pb.window_v(wo / 2, 100, 220, wo)           # Trapp vest
    pb.window_h(-215, -75, wy1 + wo / 2, wo)    # Vest-tilbygg nordvindu (ut mot NV-skiferplatting!)
    pb.window_v(-wd + wo / 2, 370, 480, wo)     # Stue vest nord
    pb.window_v(-wd + wo / 2, 685, 795, wo)     # Stue vest sør
    pb.window_h(-215, -75, wy2 - wo / 2, wo)    # Vest-tilbygg sørvindu (ut mot lun SV-skiferkrok!)
    pb.window_v(wo / 2, 915, 1045, wo)          # Spisestue vest (ut mot SV-skiferkrok!)
    pb.window_h(85, 205, tl - wo / 2, wo)       # Sørgavl vest (speilet m/ 2.etg!)
    pb.window_h(661, 781, tl - wo / 2, wo)      # Sørgavl øst — Kjøkken (speilet m/ 2.etg!)
    # East windows
    pb.window_v(866 - wo / 2, 62, 122, wo)      # WC øst (smalt 60 cm)
    pb.window_v(866 - wo / 2, 275, 345, wo)     # Bad 1.etg øst
    pb.window_v(866 - wo / 2, 535, 655, wo)     # Sov / Kontor øst
    pb.window_v(866 - wo / 2, 870, 1060, wo)    # Kjøkken øst (bredt benkevindu)

    # =========================================================================
    # 8. FIXTURES & FURNITURE
    # =========================================================================
    # Trapp (exact match to 2.etg: OPP 2.etg + NED KJELLER!)
    pb.stairs_u(27, 27, 212, 212, floor=1)

    # Garderobe & Sko i Gangen (KB-inspirert: 2,55 m rett innenfor ytterdøren + 1,80 m ekstra skap!)
    pb.wardrobe(445, 26, 255, 54, "SKO + BENK + GARDEROBE 2,55 m")
    pb.wardrobe(254, 330, 46, 178, "Sko / Skap")

    # WC (2,1 m² — i gangen!)
    pb.rect(794, 30, 42, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)   # WC
    pb.rect(780, 142, 56, 34, fill="#ffffff", stroke="#475569", sw=1.4, rx=3)  # Håndvask
    pb.rect(794, 148, 28, 22, fill="#e0f2fe", stroke="#0284c7", sw=1.1, rx=4)

    # Bad 1.etg (8,1 m² — Alt 1 + Livsløpsstandard: Ø 1,50 m snusirkel, trinnfri dusj, dobbel vask, WC v/ rør!)
    pb.rect(740, 222, 100, 100, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)  # Trinnfri dusj 100×100
    pb.line(740, 222, 840, 322, stroke="#60a5fa", sw=1.2)
    pb.line(840, 222, 740, 322, stroke="#60a5fa", sw=1.2)
    pb.text(790, 275, "Trinnfri dusj", size=9.5, weight="700", fill="#0369a1")
    pb.rect(552, 368, 158, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)  # Dobbel servant
    pb.rect(575, 376, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(643, 376, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(492, 360, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)  # WC rett v/ rørsjakt!
    pb.wardrobe(735, 340, 104, 74, "Skap / Benk")
    draw_circle(pb, 615, 298, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")  # Ø 1,50 m snusirkel
    pb.text(615, 250, "Ø 1,50 m", size=9.5, weight="700", fill="#0284c7")

    # Sov / Kontor (13,1 m² — Alt 1!)
    pb.double_bed(635, 535, w=200, h=180, head="right")
    pb.wardrobe(442, 540, 56, 200, "Skyvedørskap 2,0 m")
    pb.rect(665, 434, 168, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(749, 464, "Skrivepult", size=11.5, weight="600", fill="#475569")

    # Bokhylle på stuesiden av Sov/Kontor-veggen (Alt 2!)
    pb.wardrobe(388, 535, 30, 212, "Bokhylle")

    # STUE (Alt 2 møblering + innfelt TV-vegg + LUKKET peishjørne uten rundkjøring!)
    pb.tv_bench(36, 272, 200, 38)               # Innfelt TV-vegg (flush m/ Y=318!)
    pb.text(136, 265, "Innfelt TV-nisje", size=9.5, weight="700", fill="#475569")
    # L-sofa in vest-tilbygg facing TV & fireplace (exact Alt 2 feel!)
    pb.rect(-238, 430, 82, 280, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-238, 665, 212, 82, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-238, 430, 22, 317, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.rect(-238, 725, 212, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    # Armchair in NW corner + coffee table
    pb.rect(-210, 348, 64, 64, fill="#ffffff", stroke="#475569", sw=1.6, rx=8)
    pb.coffee_table(-126, 515, 118, 64)

    # ORIGINAL CHIMNEY + H2O FIREPLACE INTEGRATED IN CLOSED CORNER (ZERO ROUNDABOUT!)
    cx, cy, cw_p, ch_p = 135, 720, 95, 55
    # 100 cm fire safety zone west + north of corner glass fireplace (clears sofa!)
    pb.rect(79 - 95, 697 - 24, 95, 102, fill="#ef4444", opacity=0.09, stroke="#dc2626", sw=1.5, dash="6,4")
    pb.text(32, 726, "100 cm", size=10.5, weight="700", fill="#dc2626")
    pb.text(32, 740, "brannsone", size=9.5, weight="600", fill="#dc2626")
    # Vednisje nestled against closed divider wall west of fireplace
    pb.rect(25, 742, 50, 28, fill="#fef3c7", stroke="#b45309", sw=1.3, rx=2)
    pb.text(50, 760, "Ved", size=9.5, weight="700", fill="#92400e")
    # Compact H2O fireplace (56 × 78 cm) tucked cleanly against chimney & closed wall Y=775
    pb.rect(79, 697, 56, 78, fill="#334155", stroke="#0f172a", sw=2.2, rx=2)
    pb.rect(87, 706, 40, 58, fill="#f97316", stroke="#9a3412", sw=1.5, rx=2)
    pb.rect(79, 710, 8, 48, fill="#fef08a", stroke="#b45309", sw=1.3)   # West glass
    pb.rect(85, 697, 42, 8, fill="#fef08a", stroke="#b45309", sw=1.3)   # North glass
    pb.text(107, 731, "H2O", size=11, weight="800", fill="#ffffff")
    pb.text(107, 745, "PEIS", size=10, weight="800", fill="#ffffff")
    # Original 1946 2-flue brick chimney core
    pb.rect(cx, cy, cw_p, ch_p, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw_p / 2, cy - 8, "Orig. pipe 95×55", size=10, weight="700", fill="#9a3412")

    # SPISESTUE (Alt 2 — south of closed divider Y=775!)
    pb.dining_table(225, 965, 210, 96, seats=8)

    # KJØKKEN (Alt 2 — 14,8 m²: høyskapvegg nord + østbenk + 2,0 × 1,0 m kjøkkenøy!)
    pb.rect(442, 761, 400, 58, fill="#ffffff", stroke="#475569", sw=1.6)
    pb.text(642, 795, "Høyskapvegg (kjøl / frys / ovn)", size=12, weight="700", fill="#475569")
    pb.rect(784, 819, 58, 322, fill="#ffffff", stroke="#475569", sw=1.6)
    pb.rect(794, 920, 38, 74, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=4)   # Vask ved østvindu
    pb.rect(794, 1055, 38, 55, fill="#1e293b", stroke="#0f172a", sw=1.4, rx=3)  # Platetopp/kaffe
    # Kjøkkenøy (2,00 × 1,00 m)
    pb.rect(520, 895, 100, 200, fill="#ffffff", stroke="#334155", sw=2.0, rx=4)
    pb.text(570, 990, "Kjøkkenøy", size=12.5, weight="800", fill="#334155")
    pb.text(570, 1008, "2,0 × 1,0 m", size=10.5, weight="600", fill="#64748b")

    # =========================================================================
    # 9. ROOM LABELS
    # =========================================================================
    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.room_label(545, 128, "Gang / Garderobe", "~11,5 m²", "(KB sko + 4,4 lm skap)")
    pb.room_label(756, 98, "WC", "2,1 m²")
    pb.room_label(615, 304, "Bad 1.etg", "8,1 m²")
    pb.room_label(572, 622, "Sov / Kontor", "13,1 m²")
    pb.text(-18, 456, "STUE ~25,0 m²", size=17, weight="800", fill="#059669")
    pb.text(-18, 476, "(lukket mot Spisestue • peis i hjørne)", size=10.5, weight="600", fill="#047857")
    pb.text(225, 862, "SPISESTUE ~13,6 m²", size=16, weight="800", fill="#854d0e")
    pb.text(685, 862, "KJØKKEN ~14,8 m²", size=16, weight="800", fill="#854d0e")

    # =========================================================================
    # 10. DIMENSIONS
    # =========================================================================
    pb.dim_h(0, 866, -280, "8,66 m (0 m nord-tilbygg • kun tak over inngang!)", bold=True)
    pb.dim_h(-wd, 0, -280, "2,80 m vest (1.etg)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "3,18 m (NV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "5,30 m (under 2.etg veranda!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "3,18 m (SV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, tl, tl + 400, "4,00 m skifer sør", color="#475569", bold=True)
    pb.dim_v(925, 0, tl, "11,66 m (eksisterende huslengde • 0 m syd-tilbygg!)", bold=True, text_offset=24)


def draw_konsolidering_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    hs_x = HOVEDSOV_X
    s3x = SOV3_X
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    # --- OUTER SHELL (100 % STRAIGHT 11,66 × 8,66 m RECTANGLE, 21 cm EXISTING WALLS -> 8 240 mm CLEAR!) ---
    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(wo, wo), (866 - wo, wo), (866 - wo, tl - wo), (wo, tl - wo)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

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

    # --- SOUTH VERANDA (-10 % SMALLER: 3,90 × 2,30 m = 9,0 m² on 2 slender columns, 100 % CENTERED!) ---
    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)   # 238..628 (100 % centered on south gable!)
    pb.rect(sv_x, tl, sv_w, sv_d, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.76)
    for bx in range(sv_x + 20, sv_x + sv_w, 20):
        pb.line(bx, tl + 2, bx, tl + sv_d - 2, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(sv_x + 6, tl + 6, sv_w - 12, sv_d - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    pb.rect(sv_x + 8, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 22, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(363, tl + 86, 140, 76, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
    for cx_c in [384, 446]:
        pb.rect(cx_c, tl + 56, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
        pb.rect(cx_c, tl + 168, 42, 24, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(rx, tl + 32, "SYD-VERANDA — 9,0 m² (3,90 × 2,30 m • 2 søyler)", size=12.5, weight="800", fill="#047857")

    # --- ZONE TINTS ---
    pb.rect(wo, 250, 285 - wo, 173, fill="#ecfdf5", opacity=0.92)
    pb.rect(239, wo, (hs_x - 7.5) - 239, 250 - wo, fill="#f8fafc", opacity=0.94)
    pb.rect(285, 250, (hs_x - 7.5) - 285, 140, fill="#f8fafc", opacity=0.72)
    pb.rect(285, 390, (cw - 7.5) - 285, 33, fill="#f8fafc", opacity=0.72)

    pb.rect(hs_x + 7.5, wo, (866 - wo) - (hs_x + 7.5), 390 - wo, fill="#f0fdf4", opacity=0.78)
    pb.rect(cw + 7.5, 390, (866 - wo) - (cw + 7.5), 200, fill="#eff6ff", opacity=0.88)
    pb.rect(cw + 7.5, 590, (866 - wo) - (cw + 7.5), 240, fill="#fef3c7", opacity=0.65)
    pb.rect(s3x + 6, 830, (866 - wo) - (s3x + 6), (tl - wo) - 830, fill="#f0fdf4", opacity=0.74)

    pb.rect(wo, 423, (cw - 7.5) - wo, 325, fill="#fefce8", opacity=0.88)
    pb.rect(wo, 748, (cw - 7.5) - wo, 82, fill="#fffbeb", opacity=0.90)
    pb.rect(wo, 830, (s3x - 6) - wo, (tl - wo) - 830, fill="#fffbeb", opacity=0.90)

    pb.rect(309, 423, 110, 407, fill="#f1f5f9", opacity=0.80)
    pb.line(309, 423, 309, 830, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(364, 570, "Gangpassasje 110 cm", size=12, weight="700", fill="#64748b", rotate=-90)

    # --- INTERIOR WALLS ---
    pb.wall_h(wo, hs_x, 250, 12)
    pb.wall_v(285, 250, 423, 12)
    pb.wall_h(wo, 285, 423, 14)
    pb.wall_v(hs_x, wo, 390, 15, fill="#334155")
    pb.wall_v(cw, 390, 830, 15, fill="#1e293b")
    pb.line(rx, -45, rx, tl + 10, stroke="#059669", sw=2.2, dash="10,6", opacity=0.86)
    pb.text(rx, -58, "Hovedmøne 32,7° = bærevegg Bad & Sov 2 (3 980 | 150 | 4 110 mm)", size=13, weight="800", fill="#047857")
    for sy in [wo + 6, 390, 590, 830]:
        pb.rect(cw - 6, sy - 6, 12, 12, fill="#dc2626", stroke="#7f1d1d", sw=1.2)
    # Matching vertical plumbing shaft marker NV on Bad 2.etg (goes straight down through Bad 1.etg -> kjeller!)
    pb.rect(cw + 8, 396, 22, 22, fill="#0284c7", stroke="#0f172a", sw=1.6, rx=3)
    pb.text(cw + 19, 411, "R", size=11, weight="900", fill="#ffffff")

    pb.text(rx + 14, 985, "Mønebjelke i tak (3,15 m spenn)", size=10, weight="700", fill="#047857", rotate=-90)
    pb.wall_h(cw, 866 - wo, 390, 12)
    pb.wall_h(cw, 866 - wo, 590, 12)
    pb.wall_h(cw, 866 - wo, 830, 12)
    pb.wall_v(s3x, 830, tl - wo, 12)
    pb.wall_h(wo, 135, 748, 14, fill="#334155")
    pb.text(78, 738, "Romdeler", size=10, weight="800", fill="#334155")

    # --- DOORS ---
    pb.door(320, 250, 90, "h_right_down", wall_t=12)
    pb.door(285, 296, 82, "v_down_left", wall_t=12)
    pb.door(hs_x, 282, 82, "v_down_right", wall_t=15)
    pb.door(cw, 580, 80, "v_up_right", wall_t=15)
    pb.door(cw, 600, 82, "v_down_right", wall_t=15)
    pb.door(s3x, 850, 80, "v_down_right", wall_t=12)

    pb.rect(0, 518, wo, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(wo / 2, 518, wo / 2, 650, stroke="#0284c7", sw=3)
    pb.line(0, 518, -62, 518, stroke="#334155", sw=2.4)
    pb.line(0, 650, -62, 650, stroke="#334155", sw=2.4)
    px_w, py_w1 = pb.p(0, 518)
    _, py_w2 = pb.p(0, 650)
    pb.path(f"M {px_w - 62:.1f} {py_w1:.1f} A 62 62 0 0 0 {px_w:.1f} {py_w1 + 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w - 62:.1f} {py_w2:.1f} A 62 62 0 0 1 {px_w:.1f} {py_w2 - 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.double_terrace_door_h(rx, tl - wo / 2, 150, wall_t=wo, swing_down=False)

    # --- WINDOWS ---
    pb.window_h(295, 405, wo / 2, wo)
    pb.window_v(wo / 2, 100, 220, wo)
    pb.window_v(wo / 2, 308, 363, wo)
    pb.window_v(wo / 2, 795, 915, wo)
    pb.window_v(wo / 2, 975, 1095, wo)
    pb.window_h(85, 205, tl - wo / 2, wo)
    pb.window_h(661, 781, tl - wo / 2, wo)
    pb.window_v(866 - wo / 2, 220 - 62, 220 + 62, wo)
    pb.window_v(866 - wo / 2, 495, 495 + 62, wo)
    pb.window_v(866 - wo / 2, 710 - 62, 710 + 62, wo)
    pb.window_v(866 - wo / 2, 990 - 62, 990 + 62, wo)

    # --- STAIRS CONTINUING UP TO ATTIC ---
    pb.stairs_u(27, 27, 212, 212, floor=2)
    pb.line(130, 27, 195, 126, stroke="#0f172a", sw=2.0, dash="5,4")
    pb.text(192, 45, "OPP LOFT", size=10.5, weight="800", fill="#0369a1")
    pb.text(192, 232, "NED 1.etg", size=10, weight="800", fill="#b45309")

    pb.washer_dryer(30, 262, count=2, vertical=False)
    pb.wardrobe(30, 366, 178, 46, "Benk / Skap 1,78 m")
    pb.wardrobe(160, 262, 114, 44, "Skap")

    pb.double_bed(628, 34, w=180, h=200, head="top")
    pb.wardrobe(468, 32, 58, 225, "Skap")
    pb.line(462, 366, 843, 366, stroke="#047857", sw=1.3)
    pb.line(462, 358, 462, 374, stroke="#047857", sw=1.3)
    pb.line(843, 358, 843, 374, stroke="#047857", sw=1.3)
    pb.text(652, 359, "Indre bredde: 3 855 mm", size=11, weight="800", fill="#047857")

    pb.rect(742, 398, 94, 94, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(742, 398, 836, 492, stroke="#60a5fa", sw=1.2)
    pb.line(836, 398, 742, 492, stroke="#60a5fa", sw=1.2)
    pb.rect(548, 400, 156, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(572, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(638, 408, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(476, 400, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.wardrobe(558, 534, 175, 44, "Skap")

    pb.single_bed(636, 610, w=200, h=108, head="right")
    pb.wardrobe(444, 700, 56, 118, "Skap")
    pb.rect(596, 742, 236, 74, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(714, 774, "Alternativt kjøkken", size=10.5, weight="800", fill="#c2410c")
    pb.text(714, 790, "(rør vegg-i-vegg m/ Bad!)", size=9.5, weight="600", fill="#c2410c")

    pb.single_bed(636, 850, w=200, h=108, head="right")
    pb.rect(662, 1076, 164, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(744, 1107, "Skrivepult", size=11.5, weight="600", fill="#475569")
    pb.wardrobe(s3x + 10, 976, 56, 152, "Skap")

    cx, cy, cw_p, ch_p = 135, 720, 95, 55
    pb.rect(cx, cy, cw_p, ch_p, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw_p / 2, cy - 8, "Orig. pipe 95×55 (ingen peis)", size=10, weight="700", fill="#9a3412")

    pb.wardrobe(56, 433, 185, 36, "Skjenk / Buffet")
    pb.dining_table(204, 594, 200, 95, seats=8)

    pb.line(23, 698, 417, 698, stroke="#047857", sw=1.3)
    pb.line(23, 690, 23, 706, stroke="#047857", sw=1.3)
    pb.line(417, 690, 417, 706, stroke="#047857", sw=1.3)
    pb.text(220, 691, "Vestvegg → senter bærevegg: 3 980 mm", size=10.5, weight="800", fill="#047857")

    pb.tv_bench(38, 784, 192, 36)
    pb.rect(52, 1004, 250, 80, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(52, 916, 76, 168, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(52, 1062, 250, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.rect(52, 916, 22, 168, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(150, 922, 118, 56)

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(116, 345, "Bod / Vask 4,1 m²", size=12.5, weight="800", fill="#0f172a")
    pb.room_label(346, 118, "Hall / Repos", "4,5 m²", "(åpen mot trapp)")
    pb.room_label(685, 290, "Hovedsoverom", "14,0 m²")
    pb.room_label(640, 492, "Bad 2.etg", "7,7 m²")
    pb.room_label(578, 668, "Sov 2", "9,4 m²")
    pb.room_label(722, 1012, "Soverom 3", "9,6 m²")
    pb.text(196, 496, "SPISESTUE ~12,9 m²", size=15.5, weight="800", fill="#854d0e")
    pb.text(204, 868, "TV-STUE / SOFA ~18,4 m²", size=16, weight="800", fill="#059669")
    pb.text(204, 886, "(TV på romdeler/pipe • fri akse til sentrert dør)", size=10, weight="600", fill="#047857")

    pb.dim_h(0, 866, -150, "8,66 m (100 % rett hovedkropp i 2. etg!)", bold=True)
    pb.dim_h(0, rx, -104, "4,33 m (vest — 3 980 mm innv.)", color="#047857", bold=True)
    pb.dim_h(rx, 866, -104, "4,33 m (øst — 4 110 mm / 3 855 mm)", color="#047857", bold=True)
    pb.dim_h(-wd, 0, -150, "2,80 m vest-veranda", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 55, "3,90 m (9,0 m² syd-veranda — sentrert)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "3,18 m (speilet)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "5,30 m (100 % sentrert!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "3,18 m (speilet)", color="#059669", bold=True)
    pb.dim_v(925, wo, 390, "3,69 m", text_offset=24)
    pb.dim_v(925, 390, 590, "2,00 m", text_offset=24)
    pb.dim_v(925, 590, 830, "2,40 m", text_offset=24)
    pb.dim_v(925, 830, tl - wo, "3,15 m", text_offset=24)
    pb.dim_v(1015, 0, tl, "11,66 m (0 m syd-tilbygg i 2. etg!)", bold=True, text_offset=24)
    pb.dim_v(sv_x + sv_w + 45, tl, tl + sv_d, "2,30 m", color="#059669", text_offset=22)


def write_combined_sheet():
    """Complete side-by-side 1. etg + 2. etg Konsolidering sheet (3360 × 2380)."""
    W, H = 3360, 2380
    pb1 = PlanBuilder(ox=480, oy=560)
    pb2 = PlanBuilder(ox=2180, oy=560)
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
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (1. ETASJE + 2. ETASJE): KOMPLETT PLANLØSNING")}</text>',
        f'<text x="64" y="106" font-size="21" font-weight="500" fill="#cbd5e1">{esc("0 m nord-tilbygg (kun tak over inngang + åpen kjellertrapp) • Alt 1 skifer & Bad/WC/Sov • KB sko/garderobe • Alt 2 Stue (lukket peis)/Spisestue/Kjøkken • Låst 2. etg")}</text>',
        f'<g transform="translate({W - 115}, 71)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 10,14 0,6 -10,14" fill="#ffffff"/>'
        '<text x="0" y="29" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="860" y="198" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (Utkast 1) — 0 m nord-tilbygg • Alt 1 skifer &amp; Bad/WC/Sov • Lukket peisstue</text>',
        f'<text x="2550" y="198" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (Låst Rev 5) — 100 % rett saltak • 2 verandaer • Rør rett ned til 1.etg Bad</text>',
        f'<line x1="1685" y1="168" x2="1685" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="64" y="{H - 118}" width="{W - 128}" height="88" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="96" y="{H - 80}" font-size="18" font-weight="800" fill="#047857">{esc("Konsolidering 1. + 2. etg (vertikal sammenheng):")}</text>')
    svg.append(f'<text x="580" y="{H - 80}" font-size="16" font-weight="600" fill="#1e293b">{esc("• Rørsjakt [R] går rett fra NV på Bad 2.etg -> Bad 1.etg -> kjeller  • Trapp (2,12×2,12 m) stabler rett fra kjeller -> 1.etg -> 2.etg -> loft")}</text>')
    svg.append(f'<text x="96" y="{H - 46}" font-size="16" font-weight="600" fill="#1e293b">{esc("• 1.etg vest-tilbygg (5,30×2,80 m) bærer 14,8 m² vest-veranda i 2.etg  • Lukket vegg v/ pipe skjermer Stue fra Spisestue (0 rundkjøring!)  • 4,4 lm sko/garderobe uten nord-tilbygg")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def write_floor2_only():
    """Keep single-page 2. etg sheet updated with matching [R] plumbing shaft marker."""
    W, H = 1920, 2140
    pb2 = PlanBuilder(ox=530, oy=385)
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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 5): 2. ETASJE")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#cbd5e1">{esc("3 980 | 150 | 4 110 mm • Hovedsov 3 855 mm • Spisestue nord + Sofa/TV sør • Bad/Sov 2-dører v/ fellesvegg • Trapp til loft • Rørsjakt [R]")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — 11,66 × 8,66 m (Eksakte 1946-mål • Spisestue v/ vest-veranda • TV-stue v/ syd-veranda)</text>',
    ]
    svg.extend(pb2.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 84}" font-size="17" font-weight="800" fill="#047857">{esc("Konsolidering 2. etg (Rev 5):")}</text>')
    svg.append(f'<text x="360" y="{H - 84}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Vestvegg→bærevegg = 3 980 mm • Hovedsov = 3 855 mm • Bad & Sov 2-dører samlet v/ fellesvegg • Rørsjakt [R] NV på Bad")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Spisestue nord (rett ut på vest-veranda) + TV-stue/L-sofa sør • Åpen Hall/Repos mot trapp til loft • Nordvindu i Hall • Smalt 55 cm vindu i Bod/Vask")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def main():
    write_combined_sheet()
    write_floor2_only()


if __name__ == "__main__":
    main()
