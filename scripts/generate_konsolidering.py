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
EX_Y435 = 435           # Existing north cross load-bearing wall (Y=435)
SOV_SOUTH_Y = 775       # Enlarged Sov / Kontor south wall (3,28 m clear N-S -> 180 bed + 2x50 cm nightstands!)
SOV3_X = 528            # Soverom 3 west wall in 2.etg stepped east of centered 150 cm south door (X=358..508)

# West wing (1F Stue) & matching West Veranda (2F): 4,07 × 2,80 m (Y=415..822 -> REUSES BOTH existing west foundations!)
WEST_Y1 = 415
WEST_Y2 = 822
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


def draw_existing_walls_overlay(pb: PlanBuilder, floor=1):
    """Draw exact 1946 existing interior & west-bumpout walls as orange dashed overlay (from survey 10e/11e)."""
    col = "#ea580c"
    sw = 2.4
    dash = "9,5"
    op = 0.78
    segs = [
        (20, 435, 846, 435),     # Existing north cross wall (Y=435)
        (230, 725, 846, 725),    # Existing south cross wall (Y=725, meets chimney!)
        (470, 20, 470, 435),     # Existing N-S wall north (1.07/2.05 Sov west wall)
        (427, 435, 427, 725),    # Existing center ridge wall (1.08/2.06 Kjøkken west wall)
        (252, 20, 252, 435),     # Existing NW wall (1.04/2.02 Sov east wall)
        (20, 202, 252, 202),     # Existing old Bad south wall (1.06/2.04 Bad)
        (138, 435, 138, 815),    # Existing wall west of chimney / old Trapperom
        (20, 815, 138, 815),     # Existing south wall of old Trapperom (meets chimney corner!)
        (20, 562, 138, 562),     # Old Gang / Bod / Stair divider
    ]
    if floor == 1:
        pb.line(-228, 415, 0, 415, stroke=col, sw=sw, dash=dash, opacity=op)
        pb.line(-228, 415, -228, 822, stroke=col, sw=sw, dash=dash, opacity=op)
        pb.line(-228, 822, 0, 822, stroke=col, sw=sw, dash=dash, opacity=op)
        pb.text(-114, 404, "Eksist. vest-mur (Y=4,15..8,22 m gjenbrukt!)", size=9.2, weight="700", fill="#c2410c")

    for x1, y1, x2, y2 in segs:
        pb.line(x1, y1, x2, y2, stroke=col, sw=sw, dash=dash, opacity=op)

    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 6, ry_c - 6, 12, 12, fill="#dc2626", stroke="#7f1d1d", sw=1.2)


def draw_konsolidering_floor1(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D
    sy_sov = SOV_SOUTH_Y

    SLUSE_X = 445       # East EI60 wall of Felles sluse (clean straight separation from WC!)
    SLUSE_Y = 165       # South EI60 wall of Felles sluse (1,85 × 1,37 m = 2,5 m² -> clean 1F/2F split!)
    WC_X2 = 572         # Compact functional WC: 1,15 × 1,37 m = 1,6 m² (room for workwear / helping a 3-yr-old!)
    BAD_X = 618         # Recessed clean linen/guest cabinet alcove (X=572..618) -> 9,4 m² Bad w/ bath + shower!

    # =========================================================================
    # 1. OUTDOOR SLATE TERRACES (ALT 1) + ACCESSIBLE PATH + PORCH + OPEN BASEMENT STAIR
    # =========================================================================
    pb.rect(-wd, 0, wd, wy1, fill="#e2e8f0", stroke="#64748b", sw=1.8)
    for gy in range(44, wy1, 46):
        pb.line(-wd, gy, 0, gy, stroke="#cbd5e1", sw=1.0)
    for gx in range(-wd + 56, 0, 56):
        pb.line(gx, 0, gx, wy1, stroke="#cbd5e1", sw=1.0)
    pb.text(-wd / 2, wy1 / 2 - 12, "SKIFERPLATTING NV", size=12.5, weight="800", fill="#475569")
    pb.text(-wd / 2, wy1 / 2 + 8, "(2,80 × 4,15 m = 11,6 m²)", size=10.5, weight="600", fill="#64748b")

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
    pb.text(-wd / 2, (wy2 + tl) / 2 + 10, "(2,80 × 3,44 m = 9,6 m²)", size=10.5, weight="600", fill="#64748b")
    pb.text(433, tl + 286, "SKIFERTERRASSE SØR — 4,00 m dyp (i plan m/ 1.etg • Alt 1)", size=14.5, weight="800", fill="#334155")
    pb.text(433, tl + 310, "(HC-terskel <= 2,5 cm + drensrist • går rundt SV-hjørnet til eksist. grunnmur Y=8,22 m!)", size=11.5, weight="600", fill="#64748b")

    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)   # 238..628
    pb.rect(sv_x, tl, sv_w, sv_d, fill="none", stroke="#475569", sw=1.8, dash="8,5")
    pb.rect(sv_x + 8, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(sv_x + sv_w - 22, tl + sv_d - 22, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.text(rx, tl + 195, "Overbygd 9,0 m² syd-veranda 2.etg (2 søyler)", size=11.5, weight="700", fill="#475569")

    # Overbygd inngang / KUN TAK OVER INNGANGSDØR (2,30 × 1,90 m, 0 m nord-tilbygg!)
    px1, px2, py1 = 244, 474, -190
    pb.rect(px1, py1, px2 - px1, -py1, fill="#f1f5f9", stroke="#334155", sw=2.2)
    pb.rect(px1 + 6, py1 + 6, px2 - px1 - 12, -py1 - 12, fill="none", stroke="#0284c7", sw=1.4, dash="6,4")
    pb.rect(px1 + 8, py1 + 8, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(px2 - 22, py1 + 8, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    draw_circle(pb, (px1 + px2) / 2, py1 / 2 + 12, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text((px1 + px2) / 2, py1 - 16, "Kun tak over inngangsdør (2,30 × 1,90 m)", size=11.5, weight="800", fill="#0369a1")
    pb.text((px1 + px2) / 2, py1 / 2 + 16, "Ø 1,50 m", size=10, weight="700", fill="#0284c7")

    # Belagt trinnfri sti vestover
    pb.rect(-340, -150, px1 + 340, 100, fill="#e0f2fe", stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.80)
    pb.rect(-235, -225, 110, 75, fill="#e0f2fe", stroke="#0284c7", sw=1.5, dash="6,4", opacity=0.80)
    pb.text(-70, -104, "Belagt trinnfri sti vestover", size=10.5, weight="800", fill="#0369a1")
    pb.text(-70, -88, "(følger naturlig terreng V→Ø)", size=9.5, weight="600", fill="#0284c7")
    pb.text(-180, -234, "↑ Nordover til innkjøring", size=9.5, weight="700", fill="#0369a1")
    pb.text(-286, -32, "← Trollheggveien (post/søppel)", size=9.5, weight="700", fill="#0369a1")

    # ÅPEN UTVENDIG KJELLERTRAPP langs nordveggen mot øst (uten tak/bod — som KB!)
    pb.rect(px2, -112, 866 - px2, 112, fill="#f8fafc", stroke="#475569", sw=1.8)
    draw_basement_stairs_east(pb, px2 + 18, -106, 272, 100)
    pb.text(814, -56, "Repos", size=9.5, weight="700", fill="#64748b")
    pb.text(814, -42, "kjeller", size=9.5, weight="700", fill="#64748b")
    pb.text((px2 + 866) / 2, -126, "Åpen utv. kjellertrapp (1,10 m • uten tak/nord-tilbygg)", size=11, weight="800", fill="#334155")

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
    # 3. ZONE TINTS — CLEAN 2-MANNSBOLIG + SHOE-FREE SOV/BAD CORNER + 3,4 m² GARDEROBE/VASK!
    # =========================================================================
    # Felles inngangssluse (2,5 m² — shared 1F + 2F vestibule!)
    pb.rect(EX_252, wo, SLUSE_X - EX_252, SLUSE_Y - wo, fill="#ffedd5", opacity=0.72)
    # 1. etg PRIVATE Hall (~10,1 m², wide 3,55 × 2,64 m — shoes kept on WEST side, clean shoe-free EAST corner for Sov+Bad!)
    pb.rect(EX_252, SLUSE_Y, BAD_X - EX_252, EX_Y435 - SLUSE_Y, fill="#f8fafc", opacity=0.95)
    # Built-in Garderobe / Vask / Sko (3,4 m² — 2,25 × 1,52 m south of stair, BEFORE glass door! Replaces TV niche!)
    pb.rect(wo, 250, EX_252 - wo, wy1 - 250, fill="#ecfdf5", opacity=0.92)
    # Subtle shoe-free private Sov+Bad transition tint in SE corner of Hall
    pb.rect(500, 325, BAD_X - 500, EX_Y435 - 325, fill="#f0fdf4", opacity=0.65)
    pb.text(558, 344, "Skofri Sov/Bad-sone", size=8.5, weight="700", fill="#047857")

    # East private rooms
    pb.rect(SLUSE_X, wo, WC_X2 - SLUSE_X, SLUSE_Y - wo, fill="#eff6ff", opacity=0.92)              # Compact WC (1,6 m²!)
    pb.rect(WC_X2, wo, (866 - wo) - WC_X2, SLUSE_Y - wo, fill="#eff6ff", opacity=0.88)             # Bad north bay
    pb.rect(BAD_X, SLUSE_Y, (866 - wo) - BAD_X, EX_Y435 - SLUSE_Y, fill="#eff6ff", opacity=0.88)   # Bad main bay (9,4 m²!)
    pb.rect(cw + 7.5, EX_Y435, (866 - wo) - (cw + 7.5), sy_sov - EX_Y435, fill="#f0fdf4", opacity=0.78)  # Enlarged Sov / Kontor (13,5 m²!)
    pb.rect(cw + 7.5, sy_sov, (866 - wo) - (cw + 7.5), (tl - wo) - sy_sov, fill="#fefce8", opacity=0.85)  # Kjøkken (15,0 m²!)

    # Stue (~24,0 m² — 4,07 × 2,80 m west wing reusing BOTH Y=415 & Y=822! Closed flush at Y=788!)
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.90)
    pb.rect(wo, wy1 + wo, EX_252 - wo, 788 - (wy1 + wo), fill="#fffbeb", opacity=0.90)
    pb.rect(EX_252, EX_Y435, (cw - 7.5) - EX_252, 788 - EX_Y435, fill="#fffbeb", opacity=0.90)

    # Spisestue (~13,6 m² — south of closed peis wall Y=788, open east to Kjøkken!)
    pb.rect(wo, 788, (cw + 7.5) - wo, (tl - wo) - 788, fill="#fefce8", opacity=0.86)

    # Gangpassasje (120 cm along bokhylle/Sov wall from glass door Y=435 to Spisestue)
    pb.rect(268, EX_Y435, 118, 788 - EX_Y435, fill="#f1f5f9", opacity=0.78)
    pb.line(268, EX_Y435, 268, 788, stroke="#94a3b8", sw=1.6, dash="6,6")
    pb.text(327, 610, "Passasje 120 cm", size=11.5, weight="700", fill="#64748b", rotate=-90)

    # =========================================================================
    # 4. NEW / REUSED INTERIOR WALLS
    # =========================================================================
    pb.wall_v(EX_252, wo, EX_Y435, 12)                      # REUSED existing X=252 stair & Garderobe/Hall wall!
    pb.wall_h(wo, EX_252, 250, 12)                          # Stair south wall
    pb.wall_h(wo, EX_252, wy1, 14)                          # Clean straight TV wall / Garderobe-Vask south wall (Y=415!)

    # 100 % CLEAN 2-MANNSBOLIG SEPARATION WALLS (Felles sluse vs 1.etg private apartment):
    pb.wall_v(SLUSE_X, wo, SLUSE_Y, 14, fill="#c2410c")     # Solid EI60 wall separating Felles sluse from WC!
    pb.wall_h(EX_252, BAD_X, SLUSE_Y, 14, fill="#c2410c")   # Solid EI60 wall separating Felles sluse + WC from 1.etg Hall!
    pb.wall_v(WC_X2, wo, SLUSE_Y, 12)                       # East wall of compact 1,6 m² WC
    pb.wall_v(BAD_X, SLUSE_Y, EX_Y435, 12)                  # Stepped Bad west wall -> recessed cabinet alcove!

    # REUSED EXISTING STRUCTURAL WALLS:
    pb.wall_v(cw, EX_Y435, sy_sov, 15, fill="#1e293b")      # REUSED existing X=427 center ridge wall (Sov/Kontor!)
    pb.wall_h(EX_252, 866 - wo, EX_Y435, 14, fill="#1e293b")  # REUSED existing Y=435 load-bearing wall (Hall/Bad/Sov/Stue!)
    pb.wall_h(cw, 866 - wo, sy_sov, 12)                     # Enlarged Sov / Kontor south wall (Y=775 -> room for 2 nightstands!)

    # Discreet pipe-in-wall note on center ridge wall
    pb.rect(cw - 6, 456, 12, 18, fill="#0284c7", stroke="#ffffff", sw=1.2, rx=2)
    pb.text(382, 468, "Rør i mønevegg → kjeller", size=8.8, weight="700", fill="#0369a1", anchor="end")

    # CLOSED DIVIDER WALL BETWEEN STUE & SPISESTUE (FLUSH WITH EXISTING SOUTH WALL Y=801 -> CHIMNEY Y=775!)
    pb.wall_h(wo, 135, 788, 26, fill="#334155")
    pb.text(28, 816, "Lukket peisvegg (flukter m/ eksist. mur Y=8,22 • 0 rundkjøring)", size=9.5, weight="800", fill="#334155", anchor="start")

    # =========================================================================
    # 5. DOORS (M10 / 90 cm LIVSLØPSSTANDARD + ZERO CLASH W/ GLASS DOOR!)
    # =========================================================================
    pb.door(326, wo / 2, 100, "h_right_down", wall_t=wo)
    pb.window_h(280, 326, wo / 2, wo)                       # Sidefelt ved ytterdør
    pb.rect(EX_252 - 7, 32, 14, 96, fill="#ffedd5")         # Open access from Felles sluse into Trapp OPP 2.etg
    # 1. ETG'S OWN PRIVATE APARTMENT ENTRY DOOR (M10 = 90 cm, EI60-ready!)
    pb.door(332, SLUSE_Y, 90, "h_right_down", wall_t=14)
    pb.text(377, SLUSE_Y - 12, "EI60 dør 1.etg (M10)", size=9.2, weight="800", fill="#c2410c")

    # Private door to basement stair (76 cm, Y=170..246 — 100 % inside 1.etg's private Hall!)
    pb.door(EX_252, 246, 76, "v_up_right", wall_t=12)
    pb.text(308, 260, "Dør til kjellertrapp", size=9.5, weight="800", fill="#b45309")

    # Wide pocket/open entrance (115 cm) into built-in Garderobe / Vask / Sko (3,4 m²) BEFORE the glass door!
    pb.rect(EX_252 - 7, 276, 14, 114, fill="#f8fafc")
    pb.line(EX_252, 276, EX_252, 390, stroke="#059669", sw=2.0, dash="6,4")
    pb.text(266, 333, "Skyvedør / åpen 115 cm", size=8.5, weight="700", fill="#047857", rotate=-90)

    # Private WC door (74 cm, opens OUT into Hall)
    pb.door(470, SLUSE_Y, 74, "h_right_down", wall_t=14)
    # Private Bad 1.etg door (M10 = 90 cm, in clean shoe-free SE corner of Hall!)
    pb.door(BAD_X, 420, 90, "v_up_right", wall_t=12)
    # Private Sov / Kontor door (M10 = 90 cm, tucked EAST right next to Bad door -> 1 step Sov↔Bad, shielded from entry!)
    pb.door(608, EX_Y435, 90, "h_left_down", wall_t=14)

    # Wide 135 cm double glass door at Y=435 — 100 % CLEAR of any wardrobe!
    pb.rect(275, EX_Y435 - 7, 136, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.line(275, EX_Y435, 411, EX_Y435, stroke="#0284c7", sw=3)
    pb.text(335, EX_Y435 + 19, "Glassdør 135 cm", size=9.5, weight="700", fill="#0369a1")

    # Terrace doors (HC-terskel <= 2,5 cm):
    pb.double_terrace_door_h(rx, tl - wo / 2, 150, wall_t=wo, swing_down=True)
    pb.rect(-wd, 555, wo, 130, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + wo / 2, 555, -wd + wo / 2, 685, stroke="#0284c7", sw=3)
    pb.text(-wd - 28, 620, "HC <=2,5", size=9.5, weight="700", fill="#0284c7", rotate=-90)

    # =========================================================================
    # 6. WINDOWS
    # =========================================================================
    pb.window_h(480, 536, wo / 2, wo)           # WC nordvindu (smalt 56 cm)
    pb.window_v(wo / 2, 100, 220, wo)           # Trapp vest
    pb.window_v(wo / 2, 308, 363, wo)           # Garderobe / Vask vest (smalt 55 cm — rett under 2.etg Bod/Vask!)
    pb.window_h(-215, -75, wy1 + wo / 2, wo)    # Vest-tilbygg nordvindu
    pb.window_v(-wd + wo / 2, 448, 530, wo)     # Stue vest nord
    pb.window_v(-wd + wo / 2, 708, 790, wo)     # Stue vest sør
    pb.window_h(-215, -75, wy2 - wo / 2, wo)    # Vest-tilbygg sørvindu
    pb.window_v(wo / 2, 915, 1045, wo)          # Spisestue vest
    pb.window_h(85, 205, tl - wo / 2, wo)       # Sørgavl vest (speilet m/ 2.etg!)
    pb.window_h(661, 781, tl - wo / 2, wo)      # Sørgavl øst — Kjøkken (speilet m/ 2.etg!)
    # East windows
    pb.window_v(866 - wo / 2, 165, 265, wo)     # Bad 1.etg øst
    pb.window_v(866 - wo / 2, 545, 665, wo)     # Sov / Kontor øst
    pb.window_v(866 - wo / 2, 895, 1075, wo)    # Kjøkken øst

    # =========================================================================
    # 7. FIXTURES & FURNITURE
    # =========================================================================
    pb.stairs_u(27, 27, 212, 212, floor=1)

    # BUILT-IN GARDEROBE / VASK / SKO (3,4 m² — 2,25 × 1,52 m south of stair, BEFORE glass door!)
    # Combo washer/dryer + utility sink on north wall (right below 2.etg Bod/Vask!)
    pb.rect(28, 258, 60, 60, fill="#ffffff", stroke="#334155", sw=1.6, rx=4)
    pb.text(58, 286, "Kombi", size=9.5, weight="800", fill="#0369a1")
    pb.text(58, 299, "V/T", size=9.5, weight="800", fill="#0369a1")
    pb.rect(90, 258, 56, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=3)
    pb.rect(98, 266, 40, 38, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=4)
    pb.text(118, 288, "Kum", size=8.5, weight="700", fill="#0369a1")
    pb.wardrobe(148, 258, 96, 52, "Skap")
    # 1,85 m Sko + Sittebenk + Yttertøy along south wall (away from Sov/Bad!)
    pb.wardrobe(28, 360, 192, 46, "Sko + Benk + Jakker 1,9 m")
    # Explicit dimension lines inside Garderobe / Vask / Sko (2,25 × 1,52 m)
    pb.line(26, 336, 244, 336, stroke="#047857", sw=1.2)
    pb.line(26, 330, 26, 342, stroke="#047857", sw=1.2)
    pb.line(244, 330, 244, 342, stroke="#047857", sw=1.2)
    pb.text(135, 331, "2,25 × 1,52 m = 3,4 m²", size=10, weight="800", fill="#047857")

    # Recessed clean guest/linen wardrobe in NE Hall alcove (flush into Bad west wall — shoe-free!)
    pb.wardrobe(564, 174, 48, 138, "Garderobe 1,4 m")
    draw_circle(pb, 412, 312, 72, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text(412, 262, "Ø 1,50 m", size=9.5, weight="700", fill="#0284c7")

    # COMPACT FUNCTIONAL WC (1,6 m² — 1,15 × 1,37 m)
    pb.rect(518, 28, 42, 52, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(456, 32, 32, 46, fill="#ffffff", stroke="#475569", sw=1.4, rx=3)
    pb.rect(461, 42, 22, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.1, rx=4)

    # BAD 1. ETG (9,4 m² — BÅDE 176×76 BADEKAR OG 100×100 TRINNFRI DUSJ + Ø 1,50 m!)
    pb.rect(662, 28, 176, 76, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=16)
    pb.rect(672, 37, 156, 58, fill="#eff6ff", stroke="#38bdf8", sw=1.3, rx=14)
    pb.text(750, 70, "Badekar 176×76", size=10, weight="800", fill="#0369a1")
    pb.rect(790, 142, 48, 150, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(798, 162, 32, 42, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(798, 228, 32, 42, fill="#e0f2fe", stroke="#0284c7", sw=1.2, rx=5)
    pb.rect(738, 328, 100, 100, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(738, 328, 838, 428, stroke="#60a5fa", sw=1.2)
    pb.line(838, 328, 738, 428, stroke="#60a5fa", sw=1.2)
    pb.text(788, 378, "Trinnfri dusj", size=9.5, weight="800", fill="#0369a1")
    pb.text(788, 391, "100×100", size=8.5, weight="700", fill="#0284c7")
    pb.rect(582, 92, 54, 44, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.wardrobe(625, 178, 40, 110, "Skap")
    draw_circle(pb, 712, 232, 68, fill="none", stroke="#0284c7", sw=1.3, dash="5,4")
    pb.text(712, 186, "Ø 1,50 m", size=9.5, weight="700", fill="#0284c7")

    # ENLARGED SOV / KONTOR (13,5 m² — 4,11 × 3,28 m: 180×200 bed + TWO 50×42 cm NIGHTSTANDS + 2,2 m wardrobe + desk!)
    pb.double_bed(638, 515, w=200, h=180, head="right")
    # Nightstand #1 (north of bed, 50 × 44 cm)
    pb.rect(790, 456, 48, 46, fill="#ffffff", stroke="#475569", sw=1.5, rx=4)
    pb.text(814, 483, "NB", size=9.5, weight="700", fill="#64748b")
    # Nightstand #2 (south of bed, 50 × 44 cm)
    pb.rect(790, 710, 48, 46, fill="#ffffff", stroke="#475569", sw=1.5, rx=4)
    pb.text(814, 737, "NB", size=9.5, weight="700", fill="#64748b")
    # Wardrobe (2,20 m along west wall) + Desk (north-west or south-west)
    pb.wardrobe(442, 542, 56, 222, "Skyvedørskap 2,2 m")
    pb.rect(620, 450, 145, 48, fill="#ffffff", stroke="#64748b", sw=1.5, rx=3)
    pb.text(692, 478, "Skrivepult", size=11, weight="600", fill="#475569")

    # Hel 3,20 m bokhylle på stuesiden av Sov/Kontor-veggen (0 dører på hele stueveggen!)
    pb.wardrobe(388, 450, 30, 315, "Bokhylle 3,2 m (0 dører!)")

    # STUE (~24,0 m² — clean straight TV wall on Y=415 + L-sofa + closed peis corner!)
    pb.tv_bench(38, 426, 198, 36)
    pb.rect(-238, 465, 82, 280, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-238, 665, 205, 80, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-238, 465, 22, 280, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.rect(-238, 723, 205, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(-128, 545, 118, 62)

    # ORIGINAL CHIMNEY + H2O FIREPLACE INTEGRATED IN CLOSED CORNER (FLUSH WITH EX. WALL Y=822!)
    cx, cy, cw_p, ch_p = 135, 720, 95, 55
    pb.rect(79 - 95, 700 - 20, 95, 96, fill="#ef4444", opacity=0.09, stroke="#dc2626", sw=1.5, dash="6,4")
    pb.text(32, 726, "100 cm", size=10.5, weight="700", fill="#dc2626")
    pb.text(32, 740, "brannsone", size=9.5, weight="600", fill="#dc2626")
    pb.rect(25, 748, 50, 26, fill="#fef3c7", stroke="#b45309", sw=1.3, rx=2)
    pb.text(50, 765, "Ved", size=9.5, weight="700", fill="#92400e")
    pb.rect(79, 700, 56, 76, fill="#334155", stroke="#0f172a", sw=2.2, rx=2)
    pb.rect(87, 709, 40, 56, fill="#f97316", stroke="#9a3412", sw=1.5, rx=2)
    pb.rect(79, 712, 8, 46, fill="#fef08a", stroke="#b45309", sw=1.3)
    pb.rect(85, 700, 42, 8, fill="#fef08a", stroke="#b45309", sw=1.3)
    pb.text(107, 733, "H2O", size=11, weight="800", fill="#ffffff")
    pb.text(107, 747, "PEIS", size=10, weight="800", fill="#ffffff")
    pb.rect(cx, cy, cw_p, ch_p, fill="#b45309", stroke="#78350f", sw=3)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=2)
    pb.text(cx + cw_p / 2, cy - 8, "Orig. pipe 95×55", size=10, weight="700", fill="#9a3412")

    # SPISESTUE & KJØKKEN (15,0 m² south of Y=775!)
    pb.dining_table(225, 968, 210, 96, seats=8)
    pb.rect(442, 782, 400, 58, fill="#ffffff", stroke="#475569", sw=1.6)
    pb.text(642, 816, "Høyskapvegg (kjøl / frys / ovn)", size=12, weight="700", fill="#475569")
    pb.rect(784, 840, 58, 300, fill="#ffffff", stroke="#475569", sw=1.6)
    pb.rect(794, 935, 38, 74, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=4)
    pb.rect(794, 1060, 38, 55, fill="#1e293b", stroke="#0f172a", sw=1.4, rx=3)
    pb.rect(520, 912, 100, 195, fill="#ffffff", stroke="#334155", sw=2.0, rx=4)
    pb.text(570, 1004, "Kjøkkenøy", size=12.5, weight="800", fill="#334155")
    pb.text(570, 1022, "2,0 × 1,0 m", size=10.5, weight="600", fill="#64748b")

    # =========================================================================
    # 8. EXISTING 1946 WALLS OVERLAY (ORANGE DASHED)
    # =========================================================================
    draw_existing_walls_overlay(pb, floor=1)

    # =========================================================================
    # 9. ROOM LABELS
    # =========================================================================
    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(135, 353, "Garderobe / Vask / Sko", size=11, weight="800", fill="#0f172a")
    pb.text(352, 88, "FELLES SLUSE", size=11.5, weight="800", fill="#c2410c")
    pb.text(352, 104, "2,5 m² (1F + 2F)", size=9.5, weight="700", fill="#9a3412")
    pb.room_label(412, 316, "Privat Hall", "10,1 m²", "(0 skap i glassdør)")
    pb.text(508, 108, "WC", size=13, weight="800", fill="#0f172a")
    pb.text(508, 124, "1,6 m²", size=11, weight="700", fill="#475569")
    pb.text(508, 138, "(1,15×1,37)", size=8.5, weight="600", fill="#64748b")
    pb.room_label(712, 238, "Bad 1.etg", "9,4 m²")
    pb.room_label(566, 616, "Sov / Kontor", "13,5 m²", "(plass til 2× NB!)")
    pb.text(-28, 504, "STUE ~24,0 m²", size=17, weight="800", fill="#059669")
    pb.text(-28, 524, "(gjenbruker både Y=4,15 & Y=8,22 • lukket peis)", size=10, weight="600", fill="#047857")
    pb.text(225, 868, "SPISESTUE ~13,6 m²", size=16, weight="800", fill="#854d0e")
    pb.text(685, 878, "KJØKKEN ~15,0 m²", size=16, weight="800", fill="#854d0e")

    # =========================================================================
    # 10. DIMENSIONS
    # =========================================================================
    pb.dim_h(0, 866, -280, "8,66 m (0 m nord-tilbygg • kun tak over inngang!)", bold=True)
    pb.dim_h(-wd, 0, -280, "2,80 m vest (1.etg)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "4,15 m (NV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "4,07 m (eksist. nord+sør mur!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "3,44 m (SV-skifer)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, tl, tl + 400, "4,00 m skifer sør", color="#475569", bold=True)
    pb.dim_v(925, 0, tl, "11,66 m (eksisterende huslengde • 0 m syd-tilbygg!)", bold=True, text_offset=24)


def draw_konsolidering_floor2(pb: PlanBuilder):
    tl = TOTAL_L
    wo = WALL_OUT
    rx = RIDGE_X
    cw = CX_WALL
    hs_x = 452.5
    s3x = SOV3_X
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D   # 4,07 × 2,80 m = 11,4 m² — directly on 1.etg Stue roof!

    outer_pts = [(0, 0), (866, 0), (866, tl), (0, tl)]
    inner_pts = [(wo, wo), (866 - wo, wo), (866 - wo, tl - wo), (wo, tl - wo)]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    # WEST VERANDA (DRIVEN BY 1.ETG STUE ROOF: 4,07 × 2,80 m = 11,4 m²!)
    pb.rect(-wd, wy1, wd, wy2 - wy1, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.76)
    for by in range(wy1 + 22, wy2, 22):
        pb.line(-wd + 2, by, -2, by, stroke="#d97706", sw=0.85, opacity=0.45)
    pb.rect(-wd + 6, wy1 + 6, wd - 12, wy2 - wy1 - 12, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    pb.rect(-wd + 42, wy1 + 32, 165, 56, fill="#ffffff", stroke="#64748b", sw=1.4, rx=5, opacity=0.88)
    pb.rect(-wd + 76, wy1 + 102, 95, 38, fill="#ffffff", stroke="#64748b", sw=1.3, rx=4, opacity=0.88)
    pb.rect(-wd + 48, wy2 - 94, 58, 58, fill="#ffffff", stroke="#64748b", sw=1.3, rx=6, opacity=0.88)
    pb.rect(-wd + 144, wy2 - 94, 58, 58, fill="#ffffff", stroke="#64748b", sw=1.3, rx=6, opacity=0.88)
    pb.text(-wd / 2, (wy1 + wy2) / 2 - 10, "VEST-VERANDA", size=15.5, weight="800", fill="#047857")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 12, "11,4 m² (4,07 × 2,80 m)", size=12, weight="700", fill="#334155")
    pb.text(-wd / 2, (wy1 + wy2) / 2 + 30, "(følger 1.etg stuetak Y=4,15..8,22)", size=10, weight="600", fill="#475569")

    sv_w, sv_d = 390, 230
    sv_x = int(rx - sv_w / 2)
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

    # North-west core in 2.etg (3,8 m² Bod/Vask + 1,75 m built-in family/seasonal wardrobe opening east!)
    pb.rect(wo, 250, EX_252 - wo, EX_Y435 - 250, fill="#ecfdf5", opacity=0.92)
    pb.rect(EX_252, 250, 55, EX_Y435 - 250, fill="#fef3c7", opacity=0.82)
    pb.rect(239, wo, (hs_x - 7.5) - 239, 250 - wo, fill="#f8fafc", opacity=0.94)
    pb.rect(307, 250, (hs_x - 7.5) - 307, 140, fill="#f8fafc", opacity=0.76)
    pb.rect(307, 390, (cw - 7.5) - 307, EX_Y435 - 390, fill="#f8fafc", opacity=0.76)

    pb.rect(hs_x + 7.5, wo, (866 - wo) - (hs_x + 7.5), 390 - wo, fill="#f0fdf4", opacity=0.78)
    pb.rect(cw + 7.5, 390, (866 - wo) - (cw + 7.5), 200, fill="#eff6ff", opacity=0.88)
    pb.rect(cw + 7.5, 590, (866 - wo) - (cw + 7.5), 240, fill="#fef3c7", opacity=0.65)
    pb.rect(s3x + 6, 830, (866 - wo) - (s3x + 6), (tl - wo) - 830, fill="#f0fdf4", opacity=0.74)

    pb.rect(wo, EX_Y435, (cw - 7.5) - wo, 748 - EX_Y435, fill="#fefce8", opacity=0.88)
    pb.rect(wo, 748, (cw - 7.5) - wo, 82, fill="#fffbeb", opacity=0.90)
    pb.rect(wo, 830, (s3x - 6) - wo, (tl - wo) - 830, fill="#fffbeb", opacity=0.90)

    pb.rect(309, EX_Y435, 110, 830 - EX_Y435, fill="#f1f5f9", opacity=0.80)
    pb.line(309, EX_Y435, 309, 830, stroke="#94a3b8", sw=1.8, dash="6,6")
    pb.text(364, 575, "Gangpassasje 110 cm", size=12, weight="700", fill="#64748b", rotate=-90)

    pb.wall_h(wo, hs_x, 250, 12)
    pb.wall_v(EX_252, 250, EX_Y435, 12)
    pb.wall_h(wo, 307, EX_Y435, 14)
    pb.wall_v(hs_x, wo, 390, 15, fill="#334155")
    pb.wall_v(cw, 390, 830, 15, fill="#1e293b")
    pb.line(rx, -45, rx, tl + 10, stroke="#059669", sw=2.2, dash="10,6", opacity=0.86)
    pb.text(rx, -58, "Hovedmøne 32,7° = bærevegg Bad & Sov 2 (3 980 | 150 | 4 110 mm)", size=13, weight="800", fill="#047857")
    pb.rect(cw - 6, 398, 12, 18, fill="#0284c7", stroke="#ffffff", sw=1.2, rx=2)
    pb.text(rx + 14, 985, "Mønebjelke i tak (3,15 m spenn)", size=10, weight="700", fill="#047857", rotate=-90)
    pb.wall_h(cw, 866 - wo, 390, 12)
    pb.wall_h(cw, 866 - wo, 590, 12)
    pb.wall_h(cw, 866 - wo, 830, 12)
    pb.wall_v(s3x, 830, tl - wo, 12)
    pb.wall_h(wo, 135, 748, 14, fill="#334155")
    pb.text(78, 738, "Romdeler", size=10, weight="800", fill="#334155")

    pb.door(326, 250, 90, "h_right_down", wall_t=12)
    pb.door(238, EX_Y435, 76, "h_left_up", wall_t=14)
    pb.door(hs_x, 282, 82, "v_down_right", wall_t=15)
    pb.door(cw, 580, 80, "v_up_right", wall_t=15)
    pb.door(cw, 600, 82, "v_down_right", wall_t=15)
    pb.door(s3x, 850, 80, "v_down_right", wall_t=12)

    pb.rect(0, 540, wo, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(wo / 2, 540, wo / 2, 672, stroke="#0284c7", sw=3)
    pb.line(0, 540, -62, 540, stroke="#334155", sw=2.4)
    pb.line(0, 672, -62, 672, stroke="#334155", sw=2.4)
    px_w, py_w1 = pb.p(0, 540)
    _, py_w2 = pb.p(0, 672)
    pb.path(f"M {px_w - 62:.1f} {py_w1:.1f} A 62 62 0 0 0 {px_w:.1f} {py_w1 + 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.path(f"M {px_w - 62:.1f} {py_w2:.1f} A 62 62 0 0 1 {px_w:.1f} {py_w2 - 62:.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    pb.double_terrace_door_h(rx, tl - wo / 2, 150, wall_t=wo, swing_down=False)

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

    pb.stairs_u(27, 27, 212, 212, floor=2)
    pb.line(130, 27, 195, 126, stroke="#0f172a", sw=2.0, dash="5,4")
    pb.text(192, 45, "OPP LOFT", size=10.5, weight="800", fill="#0369a1")
    pb.text(192, 232, "NED 1.etg", size=10, weight="800", fill="#b45309")

    pb.washer_dryer(28, 260, count=2, vertical=False)
    pb.wardrobe(158, 260, 86, 48, "Skap")
    pb.wardrobe(28, 384, 124, 42, "Benk 1,25 m")
    # Built-in 1,75 m family/seasonal wardrobe opening EAST into entry hall!
    pb.wardrobe(258, 258, 50, 170, "Garderobe / Sesong 1,75 m")
    pb.line(308, 264, 308, 422, stroke="#0284c7", sw=2.2, dash="14,4")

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

    pb.wardrobe(32, 444, 124, 34, "Skjenk")
    pb.dining_table(204, 598, 200, 95, seats=8)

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

    draw_existing_walls_overlay(pb, floor=2)

    pb.room_label(94, 134, "Trapp", "4,8 m²")
    pb.text(100, 352, "Bod / Vask 3,8 m²", size=12, weight="800", fill="#0f172a")
    pb.room_label(346, 118, "Hall / Repos", "4,5 m²", "(åpen mot trapp)")
    pb.room_label(685, 290, "Hovedsoverom", "14,0 m²")
    pb.room_label(640, 492, "Bad 2.etg", "7,7 m²")
    pb.room_label(578, 668, "Sov 2", "9,4 m²")
    pb.room_label(722, 1012, "Soverom 3", "9,6 m²")
    pb.text(196, 502, "SPISESTUE ~12,9 m²", size=15.5, weight="800", fill="#854d0e")
    pb.text(204, 868, "TV-STUE / SOFA ~18,4 m²", size=16, weight="800", fill="#059669")
    pb.text(204, 886, "(TV på romdeler/pipe • fri akse til sentrert dør)", size=10, weight="600", fill="#047857")

    pb.dim_h(0, 866, -150, "8,66 m (100 % rett hovedkropp i 2. etg!)", bold=True)
    pb.dim_h(0, rx, -104, "4,33 m (vest — 3 980 mm innv.)", color="#047857", bold=True)
    pb.dim_h(rx, 866, -104, "4,33 m (øst — 4 110 mm / 3 855 mm)", color="#047857", bold=True)
    pb.dim_h(-wd, 0, -150, "2,80 m vest-veranda", color="#059669", bold=True)
    pb.dim_h(sv_x, sv_x + sv_w, tl + sv_d + 55, "3,90 m (9,0 m² syd-veranda — sentrert)", color="#059669", bold=True)
    pb.dim_v(-wd - 75, 0, wy1, "4,15 m", color="#059669", bold=True)
    pb.dim_v(-wd - 75, wy1, wy2, "4,07 m (følger 1.etg!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 75, wy2, tl, "3,44 m", color="#059669", bold=True)
    pb.dim_v(925, wo, 390, "3,69 m", text_offset=24)
    pb.dim_v(925, 390, 590, "2,00 m", text_offset=24)
    pb.dim_v(925, 590, 830, "2,40 m", text_offset=24)
    pb.dim_v(925, 830, tl - wo, "3,15 m", text_offset=24)
    pb.dim_v(1015, 0, tl, "11,66 m (0 m syd-tilbygg i 2. etg!)", bold=True, text_offset=24)
    pb.dim_v(sv_x + sv_w + 45, tl, tl + sv_d, "2,30 m", color="#059669", text_offset=22)


def write_floor1_only():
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
        f'<text x="58" y="58" font-size="35" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 6): 1. ETASJE")}</text>',
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("3,4 m² Garderobe/Vask/Sko (før glassdør) • 13,5 m² Sov (2× nattbord) • Skofri Sov↔Bad-sone • 1,6 m² WC • 9,4 m² Bad • 2,5 m² Sluse")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="192" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE — 4,07 × 2,80 m vest (Gjenbruker BÅDE Y=4,15 &amp; Y=8,22 • Skofri Sov+Bad • 3,4 m² Vask/Garderobe)</text>',
    ]
    svg.extend(pb1.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<line x1="90" y1="{H - 90}" x2="150" y2="{H - 90}" stroke="#ea580c" stroke-width="3" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="165" y="{H - 84}" font-size="16" font-weight="800" fill="#c2410c">{esc("Eksisterende 1946-vegger (10e)")}</text>')
    svg.append(f'<text x="445" y="{H - 84}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• 3,4 m² Garderobe/Vask/Sko (2,25×1,52 m, kombi V/T + kum + 1,9 m sko/jakker) FØR glassdøra -> 0 skap i glassdør!")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• 13,5 m² Sov (180 seng + 2× nattbord + pult) åpner øst rett ved Bad 1.etg (skofri Sov↔Bad!) • 1,6 m² WC • 9,4 m² Bad (badekar+dusj) • 2,5 m² Felles sluse")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_1etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def write_floor2_only():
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
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (Utkast 8): 2. ETASJE")}</text>',
        f'<text x="58" y="99" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Plassbygd 1,75 m familie-/sesonggarderobe mot gang + 3,8 m² Bod/Vask • 11,4 m² vest-veranda (følger 1.etg) • Eksist. vegger stiplet inn")}</text>',
        f'<g transform="translate({W - 115}, 68)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="24" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — 11,66 × 8,66 m (Plassbygd 1,75 m garderobe mot gang • 11,4 m² vest-veranda følger 1.etg)</text>',
    ]
    svg.extend(pb2.els)

    svg.append(f'<rect x="58" y="{H - 122}" width="{W - 116}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<line x1="90" y1="{H - 90}" x2="150" y2="{H - 90}" stroke="#ea580c" stroke-width="3" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="165" y="{H - 84}" font-size="16" font-weight="800" fill="#c2410c">{esc("Eksisterende 1946-vegger (11e)")}</text>')
    svg.append(f'<text x="460" y="{H - 84}" font-size="15.5" font-weight="600" fill="#1e293b">{esc("• Plassbygd 1,75 m familie-/sesonggarderobe mot gang (avlaster 1.etg som enebolig & klar for utleiefamilie!) • 3,8 m² Bod/Vask")}</text>')
    svg.append(f'<text x="90" y="{H - 48}" font-size="15" font-weight="600" fill="#1e293b">{esc("• 11,4 m² vest-veranda (4,07×2,80 m) følger 1.etg stuetak • 9,0 m² sentrert syd-veranda • Bad/Sov 2-dører samlet v/ fellesvegg • Trapp til loft")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering_2etg.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def write_combined_sheet():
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
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KONSOLIDERING (1. + 2. ETASJE): KOMPLETT PLANLØSNING")}</text>',
        f'<text x="64" y="106" font-size="21" font-weight="500" fill="#cbd5e1">{esc("3,4 m² Garderobe/Vask/Sko i 1.etg + 1,75 m sesonggarderobe i 2.etg • 13,5 m² Sov (2× NB) • Skofri Sov↔Bad • 1,6 m² WC • Gjenbruker eksist. vest-murer Y=4,15..8,22")}</text>',
        f'<g transform="translate({W - 115}, 71)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 10,14 0,6 -10,14" fill="#ffffff"/>'
        '<text x="0" y="29" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="860" y="198" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (Utkast 6) — 3,4 m² Garderobe/Vask • 13,5 m² Sov (2× NB) • Skofri Sov↔Bad</text>',
        f'<text x="2550" y="198" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (Utkast 8) — Plassbygd 1,75 m sesonggarderobe • 11,4 m² vest-veranda</text>',
        f'<line x1="1685" y1="168" x2="1685" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="64" y="{H - 118}" width="{W - 128}" height="88" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<line x1="96" y1="{H - 86}" x2="160" y2="{H - 86}" stroke="#ea580c" stroke-width="3" stroke-dasharray="9,5"/>')
    svg.append(f'<text x="175" y="{H - 80}" font-size="17" font-weight="800" fill="#c2410c">{esc("Stiplet oransje = eksisterende 1946-vegger (10e/11e)")}</text>')
    svg.append(f'<text x="665" y="{H - 80}" font-size="16" font-weight="600" fill="#1e293b">{esc("• 3,4 m² Garderobe/Vask/Sko (kombi V/T + sko) rett under 2.etg Bod/Vask  • 13,5 m² Sov (2× NB) 1 steg fra 9,4 m² Bad (badekar+dusj)")}</text>')
    svg.append(f'<text x="96" y="{H - 46}" font-size="16" font-weight="600" fill="#1e293b">{esc("• 4,07×2,80 m vest-tilbygg gjenbruker BÅDE Y=4,15 & Y=8,22-grunnmurene og gir 11,4 m² vest-veranda i 2.etg  • Ren 2,5 m² Felles sluse + 1,6 m² WC")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_konsolidering.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def main():
    write_floor1_only()
    write_floor2_only()
    write_combined_sheet()


if __name__ == "__main__":
    main()
