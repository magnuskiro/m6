#!/usr/bin/env python3
"""
Generate 1:50 architectural floor plan for Myrteveien 6 —
UTKAST «KONSOLIDERING» — 1. ETASJE (Rev 2, fokusert enkeltside):

Nord-opprydding & nye grep (Rev 2):
  - 0 m nord-tilbygg: Kun overbygd inngang (tak over inngangsdør 2,30 × 1,90 m, Ø 1,50 m snusirkel)
    + åpen utvendig kjellertrapp (1,10 m langs nordveggen mot øst, uten tak/bod)!
  - Innvendig trapp (4,8 m², 2,12 × 2,12 m — rett under 2.etg-trappen):
      * Åpen inngang OPP 2.etg i NØ (Y=32..126) rett ved forberedt 2-mannsbolig felles sluse (Y=148)
      * FIKSET dør til kjellertrapp (80 cm, Y=158..236) på 1. etg sin private side av slusen (NED KJELLER)!
  - Rør fra 2. etg går diskré i møneveggen (X=426.5) -> rett ned til kjeller (lett å legge rør i gulvet -> frihet i 1.etg!)
  - Bad 1. etg (8,9 m², 4,11 × 2,16 m — i Gangen fra Alt 1):
      * BÅDE badekar (175 × 78 cm ved østvindu) OG trinnfri dusj (100 × 95 cm m/ svingdører)!
      * 1,50 m dobbel servant + vegghengt WC + full Ø 1,50 m rullestol-snusirkel + M10 (90 cm) dør!
  - WC (2,2 m²) i NØ + 4,4 lm Sko/Benk/Garderobe (KB-inspirert 2,55 m rett innenfor ytterdør + 1,85 m indre skap)
  - Sov / Kontor (13,1 m², Alt 1) — M10 dør i den skjermede Gangen bak 125 cm dobbel glassdør (0 dører i stuen!)
  - Stue (~25,0 m², Alt 2) — LUKKET mot Spisestue v/ pipa (Y=775, 0 rundkjøring!) + vannkappepeis i peishjørne + innfelt TV-vegg
  - Spisestue (~13,6 m²) + Kjøkken (~14,8 m²) fra Alt 2 + 100 % sentrert dobbel terrassedør (under 2.etg-døren!)
  - Store uteplasser med skifer fra Alt 1: 4,00 m Skiferterrasse Sør + Lun SV-skiferkrok (8,9 m²) + Skiferplatting NV (8,9 m²) + trinnfri sti!

Output: assets/images/drawings/plan_konsolidering_1etg.svg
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
WEST_Y1 = 318           # 100 % CENTERED 5,30 × 2,80 m west wing (supports 2.etg 14,8 m² west veranda directly!)
WEST_Y2 = 848
WEST_D = 280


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
    pb.rect(px1 + 8, py1 + 8, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(px2 - 22, py1 + 8, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    draw_circle(pb, (px1 + px2) / 2, py1 / 2 + 12, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text((px1 + px2) / 2, py1 - 16, "Kun tak over inngangsdør (2,30 × 1,90 m)", size=11.5, weight="800", fill="#0369a1")
    pb.text((px1 + px2) / 2, py1 / 2 + 16, "Ø 1,50 m", size=10, weight="700", fill="#0284c7")

    # Belagt trinnfri sti vestover fra overbygd inngang -> (a) nord til innkjøring, (b) vest til Trollheggveien
    pb.rect(-340, -150, px1 + 340, 100, fill="#e0f2fe", stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.80)
    pb.rect(-235, -225, 110, 75, fill="#e0f2fe", stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.80)
    pb.text(-70, -104, "Belagt trinnfri sti vestover", size=10.5, weight="800", fill="#0369a1")
    pb.text(-70, -88, "(følger naturlig terreng V→Ø)", size=9.5, weight="600", fill="#0284c7")
    pb.text(-180, -234, "↑ Nordover til innkjøring", size=9.5, weight="700", fill="#0369a1")
    pb.text(-286, -32, "← Trollheggveien (post/søppel)", size=9.5, weight="700", fill="#0369a1")

    # ÅPEN UTVENDIG KJELLERTRAPP langs nordveggen mot øst (uten tak/bod — som KB!)
    pb.rect(px2, -112, 866 - px2, 112, fill="#f8fafc", stroke="#475569", sw=1.8)
    draw_basement_stairs_east(pb, px2 + 18, -106, 275, 100)
    pb.text(814, -56, "Repos", size=9.5, weight="700", fill="#64748b")
    pb.text(814, -42, "kjeller", size=9.5, weight="700", fill="#64748b")
    pb.text((px2 + 866) / 2, -126, "Åpen utv. kjellertrapp (1,10 m • uten tak/nord-tilbygg)", size=11, weight="800", fill="#334155")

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
    pb.rect(248, wo, 705 - 248, 195 - wo, fill="#f8fafc", opacity=0.95)
    pb.rect(248, 195, (cw - 7.5) - 248, 525 - 195, fill="#f8fafc", opacity=0.92)
    # Recessed TV/media niche south of stairs (Y=250..318 -> flush w/ Stue!)
    pb.rect(wo, 250, 248 - wo, wy1 - 250, fill="#e2e8f0", opacity=0.80)

    # East wet & bedroom wing (Alt 1 — Bad expanded slightly north to Y=195 -> 8,9 m² w/ BOTH shower & bathtub!)
    pb.rect(705, wo, (866 - wo) - 705, 195 - wo, fill="#eff6ff", opacity=0.92)            # WC (2,2 m² — i gangen!)
    pb.rect(cw + 7.5, 195, (866 - wo) - (cw + 7.5), 423 - 195, fill="#eff6ff", opacity=0.88)  # Bad 1.etg (8,9 m² — dusj + badekar!)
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

    # WC walls in NE (2,2 m² — right in Gang!)
    pb.wall_v(705, wo, 195, 12)

    # Center load-bearing ridge wall (150 mm, X=419..434 -> EXACT 3 980 | 150 | 4 110 mm — pipes from 2.etg run inside wall!)
    pb.wall_v(cw, 195, 755, 15, fill="#1e293b")
    for sy in [195, 423, 755]:
        pb.rect(cw - 6, sy - 6, 12, 12, fill="#dc2626", stroke="#7f1d1d", sw=1.2)
    # Discreet pipe-in-wall note (pipes from 2.etg run inside ridge wall -> kjeller; free floor routing in 1.etg!)
    pb.rect(cw - 6, 386, 12, 18, fill="#0284c7", stroke="#ffffff", sw=1.2, rx=2)
    pb.text(cw - 14, 398, "Rør i mønevegg → kjeller", size=8.8, weight="700", fill="#0369a1", anchor="end")

    # East room dividers
    pb.wall_h(cw, 866 - wo, 195, 12)            # Gang / WC & Bad 1.etg (clean straight wall all the way across!)
    pb.wall_h(cw, 866 - wo, 423, 14)            # Bad 1.etg / Sov-Kontor (1946 existing 4,23 m load-bearing wall!)
    pb.wall_h(cw, 866 - wo, 755, 12)            # Sov-Kontor / Kjøkken

    # CLOSED DIVIDER WALL BETWEEN STUE & SPISESTUE (NO ROUNDABOUT AROUND CHIMNEY!)
    pb.wall_h(wo, 135, 775, 14, fill="#334155")
    pb.wall_v(wo, 775, wy2 - wo, 14, fill="#334155")
    pb.text(122, 798, "Lukket vegg (0 rundkjøring)", size=10, weight="800", fill="#334155")

    # =========================================================================
    # 5. DOORS (M10 / 90 cm LIVSLØPSSTANDARD + FIXED BASEMENT STAIR DOOR!)
    # =========================================================================
    # Main entrance door (140/210, HC <= 2,5 cm)
    pb.door(325, wo / 2, 100, "h_right_down", wall_t=wo)
    pb.window_h(280, 325, wo / 2, wo)           # Sidefelt ved ytterdør
    # Prepared 2-mannsbolig shared vestibule (Felles sluse at Y=148 -> keeps basement stair door 100 % PRIVATE to 1.etg!)
    pb.line(248, 148, 435, 148, stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(345, 141, "Klargjort felles sluse (2-mannsbolig)", size=9.5, weight="700", fill="#c2410c")
    # Clean open access into stair NE -> OPP 2.etg
    pb.rect(248 - 7, 32, 14, 96, fill="#f8fafc")
    # FIXED: Interior door to basement stair (80 cm, Y=158..238, right under rising south flight -> private to 1.etg!)
    pb.door(248, 236, 78, "v_up_right", wall_t=12)
    pb.text(300, 254, "Dør til kjellertrapp", size=9.5, weight="800", fill="#b45309")

    # WC door (in Gang — swings cleanly out into Gang for spacious WC interior!)
    pb.door(705, 106, 76, "v_down_left", wall_t=12)
    # Bad 1.etg door (M10 = 90 cm, in Gang — swings inward toward north wall, clears Ø 1,50 m circle!)
    pb.door(cw, 212, 90, "v_down_right", wall_t=15)
    # Sov / Kontor door (M10 = 90 cm, in Gang — ZERO doors in Stue!)
    pb.door(cw, 432, 90, "v_down_right", wall_t=15)
    # Wide double glass door (125 cm) separating shielded Gang from Stue!
    pb.rect(280, 525 - 7, 126, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.line(280, 525, 406, 525, stroke="#0284c7", sw=3)
    pb.text(343, 514, "Glassdør 125 cm", size=9.5, weight="700", fill="#0369a1")

    # Terrace doors (HC-terskel <= 2,5 cm):
    # 1. SOUTH double terrace door — 100 % CENTERED on south gable (X=358..508, aligned vertically with 2.etg!)
    pb.double_terrace_door_h(rx, tl - wo / 2, 150, wall_t=wo, swing_down=True)
    # 2. WEST double terrace door from Stue
    pb.rect(-wd, 520, wo, 130, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + wo / 2, 520, -wd + wo / 2, 650, stroke="#0284c7", sw=3)
    pb.text(-wd - 28, 585, "HC <=2,5", size=9.5, weight="700", fill="#0284c7", rotate=-90)

    # =========================================================================
    # 6. WINDOWS (ALIGNED VERTICALLY WITH 2.ETG!)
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
    pb.window_v(866 - wo / 2, 68, 128, wo)      # WC øst (smalt 60 cm)
    pb.window_v(866 - wo / 2, 268, 348, wo)     # Bad 1.etg øst (over badekar!)
    pb.window_v(866 - wo / 2, 535, 655, wo)     # Sov / Kontor øst
    pb.window_v(866 - wo / 2, 870, 1060, wo)    # Kjøkken øst (bredt benkevindu)

    # =========================================================================
    # 7. FIXTURES & FURNITURE
    # =========================================================================
    # Trapp (exact match to 2.etg: OPP 2.etg + NED KJELLER!)
    pb.stairs_u(27, 27, 212, 212, floor=1)

    # Garderobe & Sko i Gangen (KB-inspirert: 2,52 m rett innenfor ytterdøren + 1,85 m ekstra skoskap!)
    pb.wardrobe(445, 26, 252, 52, "SKO + BENK + GARDEROBE 2,52 m")
    pb.wardrobe(254, 326, 46, 182, "Sko / Skap")

    # WC (2,2 m² — i gangen!)
    pb.rect(794, 30, 42, 54, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)   # WC
    pb.rect(780, 150, 56, 34, fill="#ffffff", stroke="#475569", sw=1.4, rx=3)  # Håndvask
    pb.rect(794, 156, 28, 22, fill="#e0f2fe", stroke="#0284c7", sw=1.1, rx=4)

    # BAD 1. ETG (8,9 m² — 4,11 × 2,16 m: BÅDE BADEKAR OG TRINNFRI DUSJ + Ø 1,50 m SNUSIRKEL!)
    # 1. Badekar (175 × 78 cm) langs østveggen under baderomsvinduet!
    pb.rect(760, 214, 78, 175, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=16)
    pb.rect(769, 224, 60, 155, fill="#eff6ff", stroke="#38bdf8", sw=1.3, rx=14)
    pb.text(799, 304, "Badekar", size=10, weight="800", fill="#0369a1", rotate=-90)
    # 2. Trinnfri dusj (100 × 95 cm) rett ved siden av badekaret mot nordveggen (svingbare glassdører!)
    pb.rect(640, 204, 100, 95, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(640, 204, 740, 299, stroke="#60a5fa", sw=1.2)
    pb.line(740, 204, 640, 299, stroke="#60a5fa", sw=1.2)
    pb.text(690, 255, "Trinnfri dusj", size=9.5, weight="800", fill="#0369a1")
    pb.text(690, 268, "100×95", size=8.5, weight="700", fill="#0284c7")
    # 3. Dobbel servant (1,50 m) på sørveggen (75 cm fri adkomst bort til badekaret!)
    pb.rect(535, 366, 150, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(558, 374, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(622, 374, 42, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    # 4. Vegghengt WC på sørveggen mot vest (rett ved møneveggen / rør!)
    pb.rect(456, 358, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    # 5. Full Ø 1,50 m rullestol-snusirkel midt i fri gulvflate!
    draw_circle(pb, 540, 284, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text(540, 236, "Ø 1,50 m", size=9.5, weight="700", fill="#0284c7")

    # Sov / Kontor (13,1 m² — Alt 1!)
    pb.double_bed(635, 535, w=200, h=180, head="right")
    pb.wardrobe(442, 540, 56, 200, "Skyvedørskap 2,0 m")
    pb.rect(665, 434, 168, 52, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(749, 464, "Skrivepult", size=11.5, weight="600", fill="#475569")

    # Bokhylle på stuesiden av Sov/Kontor-veggen (Alt 2!)
    pb.wardrobe(388, 535, 30, 212, "Bokhylle")

    # STUE (Alt 2 møblering + innfelt TV-vegg + LUKKET peishjørne uten rundkjøring!)
    pb.tv_bench(36, 272, 200, 38)
    pb.text(136, 265, "Innfelt TV-nisje", size=9.5, weight="700", fill="#475569")
    pb.rect(-238, 430, 82, 280, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-238, 665, 212, 82, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-238, 430, 22, 317, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.rect(-238, 725, 212, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.rect(-210, 348, 64, 64, fill="#ffffff", stroke="#475569", sw=1.6, rx=8)
    pb.coffee_table(-126, 515, 118, 64)

    # ORIGINAL CHIMNEY + H2O FIREPLACE INTEGRATED IN CLOSED CORNER (ZERO ROUNDABOUT!)
    cx, cy, cw_p, ch_p = 135, 720, 95, 55
    pb.rect(79 - 95, 697 - 24, 95, 102, fill="#ef4444", opacity=0.09, stroke="#dc2626", sw=1.5, dash="6,4")
    pb.text(32, 726, "100 cm", size=10.5, weight="700", fill="#dc2626")
    pb.text(32, 740, "brannsone", size=9.5, weight="600", fill="#dc2626")
    pb.rect(25, 742, 50, 28, fill="#fef3c7", stroke="#b45309", sw=1.3, rx=2)
    pb.text(50, 760, "Ved", size=9.5, weight="700", fill="#92400e")
    pb.rect(79, 697, 56, 78, fill="#334155", stroke="#0f172a", sw=2.2, rx=2)
    pb.rect(87, 706, 40, 58, fill="#f97316", stroke="#9a3412", sw=1.5, rx=2)
    pb.rect(79, 710, 8, 48, fill="#fef08a", stroke="#b45309", sw=1.3)
    pb.rect(85, 697, 42, 8, fill="#fef08a", stroke="#b45309", sw=1.3)
    pb.text(107, 731, "H2O", size=11, weight="800", fill="#ffffff")
    pb.text(107, 745, "PEIS", size=10, weight="800", fill="#ffffff")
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
    pb.rect(794, 920, 38, 74, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=4)
    pb.rect(794, 1055, 38, 55, fill="#1e293b", stroke="#0f172a", sw=1.4, rx=3)
    pb.rect(520, 895, 100, 200, fill="#ffffff", stroke="#334155", sw=2.0, rx=4)
    pb.text(570, 990, "Kjøkkenøy", size=12.5, weight="800", fill="#334155")
    pb.text(570, 1008, "2,0 × 1,0 m", size=10.5, weight="600", fill="#64748b")

    # =========================================================================
    # 8. ROOM LABELS
    # =========================================================================
    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.room_label(528, 120, "Gang / Garderobe", "~10,8 m²", "(KB sko + 4,4 lm skap)")
    pb.room_label(752, 102, "WC", "2,2 m²")
    pb.room_label(545, 296, "Bad 1.etg", "8,9 m²")
    pb.room_label(562, 622, "Sov / Kontor", "13,1 m²")
    pb.text(-18, 456, "STUE ~25,0 m²", size=17, weight="800", fill="#059669")
    pb.text(-18, 476, "(lukket mot Spisestue • peis i hjørne)", size=10.5, weight="600", fill="#047857")
    pb.text(225, 862, "SPISESTUE ~13,6 m²", size=16, weight="800", fill="#854d0e")
    pb.text(685, 862, "KJØKKEN ~14,8 m²", size=16, weight="800", fill="#854d0e")

    # =========================================================================
    # 9. DIMENSIONS
    # =========================================================================
    pb.dim_h(0, 866, -280, "8,66 m (0 m nord-tilbygg • kun tak over inngang!)", bold=True)
    pb.dim_h(-wd, 0, -280, "2,80 m vest (1.etg)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "3,18 m (NV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "5,30 m (under 2.etg veranda!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "3,18 m (SV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, tl, tl + 400, "4,00 m skifer sør", color="#475569", bold=True)
    pb.dim_v(925, 0, tl, "11,66 m (eksisterende huslengde • 0 m syd-tilbygg!)", bold=True, text_offset=24)


def write_floor1_only():
    """Dedicated high-res single-page 1. etasje Konsolidering sheet (1920 × 2380)."""
    W, H = 1920, 2380
    pb1 = PlanBuilder(ox=540, oy=560)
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
        f'<text x="58" y="58" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 2): 1. ETASJE")}</text>',
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Ryddet nordende (dør til kjellertrapp • 0 m nord-tilbygg • åpen utv. kjellertrapp) • 8,9 m² Bad m/ dusj + badekar • Lukket peisstue • Alt 1 skifer")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE — 11,66 × 8,66 m + 5,30 × 2,80 m vest (støtter 2.etg veranda • 0 m nord/syd-tilbygg)</text>',
    ]
    svg.extend(pb1.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 84}" font-size="17" font-weight="800" fill="#047857">{esc("Konsolidering 1. etg (Rev 2):")}</text>')
    svg.append(f'<text x="360" y="{H - 84}" font-size="15" font-weight="600" fill="#1e293b">{esc("• Fikset innvendig dør til kjellertrapp (privat side av 2-mannsbolig-slusen) • Rør fra 2.etg går i møneveggen -> kjeller (fri plan i 1.etg!)")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• 8,9 m² Bad m/ BÅDE badekar (175×78) & trinnfri dusj (100×95) + Ø 1,50 m snusirkel • 4,4 lm KB sko/garderobe • Lukket peisstue (0 rundkjøring)")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_1etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def main():
    write_floor1_only()


if __name__ == "__main__":
    main()
