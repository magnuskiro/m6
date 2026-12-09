#!/usr/bin/env python3
"""Egen plantegningssett: MØBLERING, BOKHYLLER & ÅPNE VEGGER (IKEA-MODULER + EKSAKTE CM-MÅL)
Basert på ALT B (2-etg innebygd vest-fløy: 3×100 over 80+160+80, rett 27,5 m² Stue, 210×80 Hall-skap).

Outputs:
  - assets/images/drawings/plan_moblering_bokhyller_1etg.{svg,png}
  - assets/images/drawings/plan_moblering_bokhyller_2etg.{svg,png}
  - assets/images/drawings/plan_moblering_bokhyller_oversikt.{svg,png}
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
import generate_konsolidering as gk

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# Color palette for furniture categories
CAT = {
    "billy": ("#ede9fe", "#7c3aed", "#5b21b6"),   # Bokhyller (BILLY / KALLAX)
    "besta": ("#e0f2fe", "#0284c7", "#0369a1"),   # Skjenk / TV-benk / Vitrine (BESTÅ / HAVSTA)
    "pax":   ("#d1fae5", "#059669", "#047857"),   # Garderobe / Kommode (PAX / MALM)
    "sofa":  ("#fef3c7", "#d97706", "#92400e"),   # Sofa / Bord / Seng
}


def draw_module(pb: PlanBuilder, x, y, w, h, cat, code, label, sub="", vertical=False):
    fill, stroke, tcol = CAT[cat]
    pb.rect(x, y, w, h, fill=fill, stroke=stroke, sw=2.0, rx=3)
    cx, cy = x + w / 2.0, y + h / 2.0
    if vertical:
        pb.text(cx - (4 if sub else 0), cy, f"{code}: {label}", size=8.0, weight="800", fill=tcol, rotate=-90)
        if sub:
            pb.text(cx + 6, cy, sub, size=7.0, weight="700", fill="#334155", rotate=-90)
    else:
        pb.text(cx, cy - (4 if sub else -3), f"{code}: {label}", size=8.0, weight="800", fill=tcol)
        if sub:
            pb.text(cx, cy + 7, sub, size=7.0, weight="700", fill="#334155")


def draw_clearance_h(pb: PlanBuilder, x1, x2, y, label, color="#dc2626"):
    pb.line(x1, y, x2, y, stroke=color, sw=1.5)
    pb.line(x1, y - 6, x1, y + 6, stroke=color, sw=1.5)
    pb.line(x2, y - 6, x2, y + 6, stroke=color, sw=1.5)
    pb.text((x1 + x2) / 2.0, y - 5, label, size=7.8, weight="800", fill=color)


def draw_clearance_v(pb: PlanBuilder, x, y1, y2, label, color="#dc2626", dx=-7):
    pb.line(x, y1, x, y2, stroke=color, sw=1.5)
    pb.line(x - 6, y1, x + 6, y1, stroke=color, sw=1.5)
    pb.line(x - 6, y2, x + 6, y2, stroke=color, sw=1.5)
    pb.text(x + dx, (y1 + y2) / 2.0, label, size=7.8, weight="800", fill=color, rotate=-90)


def draw_wall_highlight_h(pb: PlanBuilder, x1, x2, y, label, color="#7c3aed", dy=-8):
    pb.line(x1, y, x2, y, stroke=color, sw=4.0, opacity=0.85)
    pb.text((x1 + x2) / 2.0, y + dy, label, size=8.2, weight="800", fill=color)


def draw_wall_highlight_v(pb: PlanBuilder, x, y1, y2, label, color="#7c3aed", dx=-9):
    pb.line(x, y1, x, y2, stroke=color, sw=4.0, opacity=0.85)
    pb.text(x + dx, (y1 + y2) / 2.0, label, size=8.2, weight="800", fill=color, rotate=-90)


# =============================================================================
# 1. ETASJE — MØBLERING & BOKHYLLE-OVERSIKT (ALT B)
# =============================================================================
def draw_floor1_moblering(pb: PlanBuilder):
    # Clean base floor plan
    gk.draw_konsolidering_floor1(pb)

    wy1, wy2, wd, wo = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D, gk.WALL_OUT  # 345, 822, 300, 21
    # Update 1F west wall openings to ALT B (80 + 160 door + 80)
    pb.rect(-wd, wy1 + wo, wo, (wy2 - wy1) - 2 * wo, fill="#334155", stroke="#0f172a", sw=2.2)
    pb.window_v(-wd + wo / 2, 407.5, 487.5, wo)
    pb.window_v(-wd + wo / 2, 679.5, 759.5, wo)
    pb.rect(-wd - 2, 503.5, wo + 4, 160, fill="#fffbeb", stroke="none", sw=0)
    pb.line(-wd + wo / 2, 503.5, -wd + wo / 2, 663.5, stroke="#0284c7", sw=3.0)

    # --- ÅPNE VEGGER & IKEA-MODULER I 1. ETG ---
    # V1: Stue østvegg (X=419,5, Y=491..725 = 234 cm fri vegg!) -> 2×BILLY 80 + 1×BILLY 40 = 200×28 cm (eller 3×80=240!)
    draw_module(pb, 391, 504, 28, 200, "billy", "V1", "2×BILLY 80+40", "200×28 (vegg 234)", vertical=True)
    draw_clearance_h(pb, 268, 391, 610, "123 cm fri gang", color="#047857")

    # V2: Stue nordvegg / TV-vegg (Y=366, X=21..156 = 135–156 cm) -> BESTÅ TV-benk 120×40 (65" TV!)
    draw_module(pb, 24, 368, 128, 40, "besta", "V2", "BESTÅ 120×40", "65\" TV (vegg 156)")

    # V3a: Stue bakvegg mot 210×80 Hall-skap (X=156, Y=366..484 = 118 cm) -> BILLY 80×28!
    draw_module(pb, 128, 402, 28, 80, "billy", "V3a", "BILLY 80", "80×28 (118)", vertical=True)
    # V3b: Stue vest for glassdøra (sørgavl av 210×80 Hall-skap, Y=491, X=162..275 = 113 cm!) -> BILLY 80×28!
    draw_module(pb, 178, 492, 80, 28, "billy", "V3b", "BILLY 80", "113 cm (V dør)")

    # V4: Stue vest-fløy — TREKK SOFAENE UT 30 cm FRA VEGGENE -> BOKHYLLER BAK BEGGE SOFAER!
    # Cover base wall-hugging sofas cleanly with warm floor tint, then draw pulled-out sofas + bookshelves behind!
    pb.rect(-277, 368, 286, 431, fill="#fffbeb", stroke="none", sw=0)
    # Nordvegg vest-fløy (Y=366..394, 279 cm): BILLY 40 + lav BILLY 120 (under vindu) + BILLY 80 = 240×28 cm!
    draw_module(pb, -270, 367, 56, 28, "billy", "V4a", "40", "", vertical=False)
    draw_module(pb, -210, 367, 120, 28, "billy", "V4a", "Lav BILLY 120", "h=106 (u/vindu)")
    draw_module(pb, -86, 367, 80, 28, "billy", "V4a", "BILLY 80", "28 dyp")
    # Sørvegg vest-fløy (Y=773..801, 300 cm): BILLY 40 + lav BILLY 120 (under vindu) + BILLY 80 = 240×28 cm!
    draw_module(pb, -270, 773, 56, 28, "billy", "V4b", "40", "", vertical=False)
    draw_module(pb, -210, 773, 120, 28, "billy", "V4b", "Lav BILLY 120", "h=106 (u/vindu)")
    draw_module(pb, -86, 773, 80, 28, "billy", "V4b", "BILLY 80", "28 dyp")
    # Pulled-out sofas (30 cm from walls!) + existing 180×100 stuebord -> 52 cm benplass på begge sider!
    draw_module(pb, -182, 400, 178, 82, "sofa", "Sofa", "2-seter 180×82", "(34 cm fra vegg)")
    draw_module(pb, -182, 534, 180, 100, "sofa", "Bord", "Eksist. 180×100", "")
    draw_module(pb, -202, 686, 210, 84, "sofa", "Sofa", "3-seter 210×84", "(31 cm fra vegg)")
    draw_clearance_v(pb, -100, 482, 534, "52 cm", color="#dc2626", dx=-8)
    draw_clearance_v(pb, -100, 634, 686, "52 cm", color="#dc2626", dx=-8)
    draw_clearance_h(pb, -279, -182, 584, "97 cm til dør", color="#047857")

    # V5: Privat Hall — 210×80 skyvedørsskap -> 2×PAX 100×58 (200 cm!) + STÄLL skoskap 96×17
    draw_module(pb, 174, 268, 76, 200, "pax", "V5", "2×PAX 100×58", "200 cm (+10 foring)", vertical=True)
    draw_module(pb, 434, 148, 28, 96, "pax", "V6", "STÄLL 96", "96×17", vertical=True)

    # V7a: Spisestue nordvegg mot murvegg SV (Y=822, X=21..138 = 117 cm) -> HAVSTA 81×36 (X=54..135, 100 % klar av V8a!)
    draw_module(pb, 54, 824, 81, 36, "besta", "V7a", "HAVSTA 81", "vegg 117 cm")
    # V7b: Sørsiden av pipa (X=140..228 = 88 cm) -> Ubrennbar metall/glasshylle (VITTSJÖ/FJÄLLBO 80×32 — NB brannkrav pipe!)
    draw_module(pb, 144, 782, 82, 32, "billy", "V7b", "Metall 80", "pipe (brannkrav)")

    # V8: Spisestue vestvegg (nord for vindu Y=822..920 = 98 cm, sør Y=1040..1145 = 105 cm) -> 2×BILLY 80×28!
    draw_module(pb, 22, 832, 28, 80, "billy", "V8a", "BILLY 80", "98 cm", vertical=True)
    draw_module(pb, 22, 1052, 28, 80, "billy", "V8b", "BILLY 80", "105 cm", vertical=True)

    # V9: Spisestue sørvegg mellom vindu & dør (Y=1145, X=205..353 = 148 cm) -> BESTÅ skjenk 120×40
    draw_module(pb, 218, 1104, 120, 40, "besta", "V9", "BESTÅ 120×40", "vegg 148 cm")
    draw_clearance_v(pb, 278, 1018, 1104, "86 cm", color="#047857", dx=10)

    # V12: Kjøkken sørvegg øst for verandadøra (Y=1145, X=513..661 = 148 cm, speiler V9!) -> BILLY 120×28 kokebokhylle/vitrine
    draw_module(pb, 526, 1116, 120, 28, "billy", "V12", "BILLY 120×28", "vegg 148 (øy -25cm)")

    # V10: Sov / Kontor 1.etg vestvegg (X=435, Y=442..718 = 276 cm) -> 2×PAX 100 + PAX 50 = 250×58!
    draw_module(pb, 436, 452, 58, 250, "pax", "V10", "PAX 250×58", "2×100+50 (vegg 276)", vertical=True)
    # V11: Sov / Kontor nord-nisje (Y=368, X=610..845 = 235 cm) -> MICKE/ALEX pult 140×50 + BILLY 80×28
    draw_module(pb, 616, 368, 136, 50, "besta", "V11", "ALEX 140×50", "nisje 235 cm")
    draw_module(pb, 760, 368, 80, 28, "billy", "V11b", "BILLY 80", "28 dyp")

    # K1–K3: KJØKKEN 1. ETG (IKEA METOD / BODBYN + HAVSEN)
    draw_module(pb, 444, 738, 394, 52, "besta", "K1", "METOD/BODBYN 390 cm", "60 kjøl+60 ovn+90 komf+60 skaf+60 frys+60 kaffe")
    draw_module(pb, 784, 802, 56, 332, "besta", "K2", "METOD 280 + HAVSEN 82", "vask + 60 oppv + 80 skuff", vertical=True)
    draw_module(pb, 550, 912, 104, 156, "besta", "K3", "2×METOD 80", "3×INGOLF", vertical=True)

    # B1–B2: BAD 1. ETG & WC (IKEA TÄNNFORSEN / FAXÄLVEN / NYSJÖN)
    draw_module(pb, 698, 309, 98, 48, "pax", "B1a", "TÄNNFORSEN", "100×48 + FAXÄLVEN")
    draw_module(pb, 798, 309, 44, 48, "pax", "B1b", "40×35", "høy")
    draw_module(pb, 544, 96, 50, 32, "pax", "B2", "NYSJÖN", "40×27")


# =============================================================================
# 2. ETASJE — MØBLERING & BOKHYLLE-OVERSIKT (ALT B INNEBYGD VEST-FLØY)
# =============================================================================
def draw_floor2_moblering(pb: PlanBuilder):
    gk.draw_konsolidering_floor2(pb)

    wy1, wy2, wd, wo = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D, gk.WALL_OUT  # 345, 822, 300, 21
    # Replace veranda with ALT B solid walls + 3×100 west + 1×120 N/S
    outer_v = [(-wd, wy1), (0, wy1), (0, wy2), (-wd, wy2)]
    inner_v = [(-wd + wo, wy1 + wo), (0, wy1 + wo), (0, wy2 - wo), (-wd + wo, wy2 - wo)]
    pb.poly(outer_v, fill="#334155", stroke="#0f172a", sw=2.8)
    pb.poly(inner_v, fill="#fffbeb", stroke="#334155", sw=1.8)
    for y1, y2 in [(407.5, 507.5), (533.5, 633.5), (659.5, 759.5)]:
        pb.window_v(-wd + wo / 2, y1, y2, wo)
    pb.window_h(-210, -90, wy1 + wo / 2, wo)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)

    # --- ÅPNE VEGGER & IKEA-MODULER I 2. ETG ---
    # O1 & O2: Innebygd vest-fløy østvegg på hver side av 160-dør (Y=366..503,5 = 137 cm & Y=663,5..801 = 137 cm!)
    draw_module(pb, -30, 374, 28, 120, "billy", "O1", "BILLY 120", "80+40 (137)", vertical=True)
    draw_module(pb, -30, 672, 28, 120, "billy", "O2", "BILLY 120", "80+40 (137)", vertical=True)
    # Innebygd vest-fløy møblering (279 × 435 cm = 12,1 m²): 2-seter nord + 2×STRANDMON sør + bord!
    draw_module(pb, -258, 376, 180, 82, "sofa", "O3a", "2-seter 180×85", "under N-vindu")
    draw_module(pb, -254, 704, 82, 86, "sofa", "O3b", "Stol", "82×86")
    draw_module(pb, -152, 704, 82, 86, "sofa", "O3c", "Stol", "82×86")
    draw_clearance_h(pb, -279, -30, 584, "249 cm fri dybde", color="#047857")

    # O4: Spisestue 2.etg nordvegg mot Bod/Vask (Y=442, X=21..307 = 286 cm SAMMENHENGENDE LANGVEGG!)
    draw_module(pb, 26, 444, 240, 36, "billy", "O4", "3×BILLY 80 (240×28) / BESTÅ 240×40", "Fri vegg: 286 cm!")
    draw_clearance_v(pb, 200, 480, 586, "106 cm til bord", color="#047857", dx=10)

    # O5–O7: TV-stue 2.etg — TREKK HJØRNESOFAEN UT FRA VEST- & SØRVEGG -> 4,8 m BOKHYLLER BAK SOFAEN!
    # Cover base wall-hugging corner sofa cleanly with warm floor tint, then draw pulled-out sofa + bookshelves behind!
    pb.rect(22, 840, 320, 303, fill="#fffbeb", stroke="none", sw=0)
    # O5a/b: Begge sider av romdeleren ved pipa (Y=748):
    #   - Nordsiden (Spisestue, X=21..135 = 114 cm): BILLY 80×28! (Klar av pipa X=135..230!)
    #   - Sørsiden (TV-stue, X=50..230 = 180 cm klar av O6a): BESTÅ TV-benk 180×40 (eller 120×40)!
    draw_module(pb, 26, 712, 80, 28, "billy", "O5b", "BILLY 80", "114 cm (N)")
    draw_module(pb, 52, 780, 178, 40, "besta", "O5a", "BESTÅ TV 180×40", "romdeler+pipe (S)")

    # O6a–c: Hel bokhyllevegg langs vestveggen (360 cm!): 2×BILLY 80 (N) + lav BILLY 120 (u/vindu) + BILLY 80 (S)!
    draw_module(pb, 22, 760, 28, 158, "billy", "O6a", "2×BILLY 80", "160×28 (N)", vertical=True)
    draw_module(pb, 22, 920, 28, 120, "billy", "O6b", "Lav 120", "u/vindu", vertical=True)
    draw_module(pb, 22, 1044, 28, 80, "billy", "O6c", "BILLY 80", "80×28 (S)", vertical=True)
    # O6d: Sørvegg øst for sørvindu (X=205..353 = 148 cm) -> BILLY 120 (80+40) × 28!
    draw_module(pb, 212, 1115, 120, 28, "billy", "O6d", "BILLY 120×28", "sørvegg 148 cm")

    # Pulled-out L-sofa (65 cm fra vestvegg / 65 cm fra sørvegg -> 42 cm passasje til hyller, 160 cm til TV!)
    pb.rect(92, 995, 240, 78, fill="#fef3c7", stroke="#d97706", sw=2.0, rx=5)
    pb.rect(92, 905, 76, 168, fill="#fef3c7", stroke="#d97706", sw=2.0, rx=5)
    pb.text(218, 1038, "Sofa trukket ut (240×168)", size=8.4, weight="800", fill="#92400e")
    draw_module(pb, 192, 912, 110, 54, "sofa", "Bord", "110×54", "")
    draw_clearance_h(pb, 50, 92, 960, "42", color="#dc2626")
    draw_clearance_v(pb, 250, 1073, 1115, "42", color="#dc2626", dx=9)
    draw_clearance_v(pb, 150, 820, 905, "85 cm", color="#047857", dx=10)

    # O7a: Veggen mot Sov 2 (X=419,5, Y=677..833 = 156 cm sør for Sov 2-dør!) -> BILLY 120 (80+40) × 28 (161 cm fri passasje til pipe!)
    draw_module(pb, 391, 692, 28, 132, "billy", "O7a", "BILLY 120", "120×28 (156)", vertical=True)
    draw_clearance_h(pb, 230, 391, 750, "161 cm til pipe", color="#047857")

    # O7b: Veggen mot Soverom 3 (X=522, Y=929..1145 = 216 cm sør for Sov 3-dør!) -> 2×BILLY 80 = 160×28
    draw_module(pb, 493, 942, 28, 160, "billy", "O7b", "2×BILLY 80", "160×28 (216)", vertical=True)
    draw_clearance_h(pb, 332, 493, 1020, "161 cm fri passasje", color="#047857")

    # O8 & O9: Hovedsoverom (13,0 m²): Vestvegg 254 cm -> PAX 250×58 + Sørvegg 368 cm -> MALM 160×48 + BILLY 80×28!
    draw_module(pb, 478, 28, 58, 250, "pax", "O8", "PAX 250×58", "2×100+50 (254)", vertical=True)
    draw_module(pb, 560, 324, 160, 48, "pax", "O9a", "MALM 160×48", "sørvegg 368 cm")
    draw_module(pb, 732, 344, 80, 28, "billy", "O9b", "BILLY 80", "28 dyp")
    draw_clearance_v(pb, 680, 234, 324, "90 cm", color="#047857", dx=10)

    # O10: Sov 2 (9,8 m²): Vestvegg 143 cm -> PAX 125×58 + Nordvegg 410 cm -> MICKE 142×50 + BILLY 80×28
    draw_module(pb, 436, 690, 58, 125, "pax", "O10a", "PAX 125", "75+50 (143)", vertical=True)
    draw_module(pb, 540, 592, 142, 50, "besta", "O10b", "MICKE 142×50", "nordvegg 410 cm")
    draw_module(pb, 692, 592, 80, 28, "billy", "O10c", "BILLY 80", "28 dyp")

    # O12 & O13: Hall / Repos 2.etg (4,4 m²):
    #   - Østvegg mot Hovedsov (X=463, Y=21..252 = 231 cm helt fri vegg!): 2×BILLY 80 + 40 = 200×28 cm (130 cm fri til loftstrapp!)
    #   - Nordvegg øst for nordvindu (Y=21, X=250..435 = 185 cm): BILLY 120×28 / STÄLL skoskap
    draw_module(pb, 435, 36, 28, 200, "billy", "O12", "2×80+40 BILLY", "200×28 (231)", vertical=True)
    draw_clearance_h(pb, 305, 435, 190, "130 cm til trapp", color="#047857")
    draw_module(pb, 295, 22, 120, 28, "billy", "O13", "BILLY 120×28", "nordvegg 185 cm")

    # B3–B4: BAD 2. ETG & BOD/VASK (IKEA TÄNNFORSEN / PAX 150×35 / METOD)
    draw_module(pb, 548, 388, 158, 48, "pax", "B3a", "TÄNNFORSEN 160", "2×80 + 2×FAXÄLVEN")
    draw_module(pb, 558, 534, 172, 38, "pax", "B3b", "PAX 150×35 / 2×80", "linskap (175 cm)")
    draw_module(pb, 158, 266, 86, 48, "pax", "B4a", "METOD 80", "høyskap")
    draw_module(pb, 28, 384, 178, 42, "pax", "B4b", "2×METOD 80", "EKBACKEN 180")

    # O11: Soverom 3 (9,8 m²): Vestvegg 210 cm -> 2×PAX 100 = 200×58 + Nordvegg 311 cm -> ALEX 160×50 + BILLY 80
    draw_module(pb, 536, 940, 58, 200, "pax", "O11a", "2×PAX 100", "200×58 (210)", vertical=True)
    draw_module(pb, 598, 842, 160, 50, "besta", "O11b", "ALEX 160×50", "nordvegg 311 cm")
    draw_module(pb, 764, 842, 80, 28, "billy", "O11c", "BILLY 80", "28 dyp")


# =============================================================================
# SUMMARY TABLE DATA
# =============================================================================
ROWS_1F = [
    ("V1", "Stue — østvegg", "234 cm", "2×BILLY 80 + 1×40 (200×28)", "123 cm fri gang"),
    ("V2", "Stue — TV-vegg N", "156 cm", "BESTÅ TV-benk 120×40 (65\" TV)", "Rett overfor sofa"),
    ("V3a/b", "Stue — bak skap + V for dør", "118 + 113 cm", "2 × BILLY 80×28 (hjørne rundt Hall-skap!)", "100 % klar av glassdør"),
    ("V4a/b", "Stue — bak trukket sofa N/S", "240 + 240 cm", "2× (40 + lav 120 u/vindu + 80) = 480 cm", "52 cm benplass til bord!"),
    ("V5/6", "Privat Hall", "210 + 100 cm", "2×PAX 100×58 + STÄLL 96×17", "Ø 1,50 m fri snu"),
    ("V7/8", "Spisestue — pipe/mur + vest", "88 + 117 + 203", "Metall 80 (pipe) + HAVSTA 81 + 2×BILLY 80", "NB: brannkrav teglpipe"),
    ("V9/12", "Sørvegg V & Ø for dør", "148 + 148 cm", "BESTÅ 120×40 (V) + BILLY 120×28 (Kjøkken Ø)", "Skyv øy 25 cm N -> 82 cm"),
    ("V10/11", "Sov / Kontor 1.etg", "276 + 235 cm", "PAX 250×58 + ALEX 140 + BILLY 80", "Full kontor-nisje"),
    ("K1–K3", "Kjøkken 1.etg (16,8 m²)", "402 + 288 cm", "METOD/BODBYN + HAVSEN 82 + 2×80 øy", "3×INGOLF barkrakker"),
    ("B1/B2", "Bad 1.etg (9,1) + WC", "144 + 48 cm", "TÄNNFORSEN 100 + 40 høy + NYSJÖN WC", "FAXÄLVEN 100 speil"),
]

ROWS_2F = [
    ("O1/O2", "Vest-fløy 2.etg — øst", "137 + 137 cm", "2 × BILLY 120×28 (80+40 på hver side)", "249 cm fri dybde"),
    ("O4", "Spisestue 2.etg — nord", "286 cm", "3×BILLY 80 (240×28) el. BESTÅ 240×40", "106 cm til bord"),
    ("O5a/b", "Romdeler ved pipe (N & S)", "114 N + 180 S", "BILLY 80×28 (N) + BESTÅ TV 180×40 (S)", "Klar av pipe & O6a"),
    ("O6a–c", "TV-stue — hel vestvegg", "360 cm", "2×80 + lav 120 u/vindu + 80 (360×28)", "42 cm bak trukket sofa"),
    ("O6d", "TV-stue — sørvegg Ø", "148 cm", "BILLY 120×28 (80+40 bak sofa)", "42 cm bak trukket sofa"),
    ("O7a/b", "Vegg mot Sov 2 & Sov 3", "156 + 216 cm", "BILLY 120 (Sov 2) + 2×BILLY 80 (Sov 3)", "161 cm fri passasje!"),
    ("O8/O9", "Hovedsoverom (13,0 m²)", "254 + 368 cm", "PAX 250×58 + MALM 160×48 + BILLY 80", "90 cm til seng"),
    ("O10/11", "Sov 2 & Sov 3 (9,8 m² × 2)", "353 + 721 cm", "PAX 125/200 + MICKE/ALEX + 2×BILLY 80", "Klar av dør/vindu"),
    ("O12/13", "Hall / Repos 2.etg (4,4 m²)", "231 Ø + 185 N", "BILLY 200×28 (Ø) + BILLY 120×28 (N)", "130 cm til loftstrapp!"),
    ("B3/B4", "Bad 2.etg + Bod/Vask", "156+175 / 178", "TÄNNFORSEN 160 + PAX 150×35 + METOD", "2×FAXÄLVEN + EKBACKEN"),
]


def render_table(svg, x, y, w, title, rows):
    rh = 36
    h = 46 + len(rows) * rh + 12
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="42" fill="#0f172a" rx="10"/>')
    svg.append(f'<rect x="{x}" y="{y + 28}" width="{w}" height="14" fill="#0f172a"/>')
    svg.append(f'<text x="{x + 18}" y="{y + 27}" font-size="17" font-weight="800" fill="#ffffff">{esc(title)}</text>')
    cols = [18, 95, 345, 495, 920]
    for i, (code, room, length, ikea, clr) in enumerate(rows):
        ry = y + 44 + i * rh
        if i % 2 == 1:
            svg.append(f'<rect x="{x + 2}" y="{ry}" width="{w - 4}" height="{rh}" fill="#f8fafc"/>')
        ty = ry + 24
        svg.append(f'<text x="{x + cols[0]}" y="{ty}" font-size="14.5" font-weight="800" fill="#7c3aed">{esc(code)}</text>')
        svg.append(f'<text x="{x + cols[1]}" y="{ty}" font-size="14.5" font-weight="700" fill="#0f172a">{esc(room)}</text>')
        svg.append(f'<text x="{x + cols[2]}" y="{ty}" font-size="14.5" font-weight="800" fill="#047857">{esc(length)}</text>')
        svg.append(f'<text x="{x + cols[3]}" y="{ty}" font-size="14.5" font-weight="700" fill="#0369a1">{esc(ikea)}</text>')
        svg.append(f'<text x="{x + cols[4]}" y="{ty}" font-size="13.5" font-weight="600" fill="#475569">{esc(clr)}</text>')


def render_legend(svg, x, y):
    items = [
        ("billy", "Bokhyller (BILLY 80/40×28 • KALLAX)", 385),
        ("besta", "TV-benk / Skjenk / Pult (BESTÅ • HAVSTA • ALEX)", 465),
        ("pax",   "Garderobe / Kommode (PAX 100/75/50×58 • MALM)", 480),
        ("sofa",  "Sittegruppe / Bord / Seng", 260),
    ]
    cx = x
    for key, label, step in items:
        fill, stroke, tcol = CAT[key]
        svg.append(f'<rect x="{cx}" y="{y}" width="24" height="18" fill="{fill}" stroke="{stroke}" stroke-width="2" rx="3"/>')
        svg.append(f'<text x="{cx + 32}" y="{y + 14}" font-size="15" font-weight="700" fill="#0f172a">{esc(label)}</text>')
        cx += step


def build_single_floor(floor: int):
    W, H = 1920, 2760
    pb = PlanBuilder(ox=550, oy=560)
    if floor == 1:
        draw_floor1_moblering(pb)
        title = "M6 (#50) — 1. ETASJE: MØBLERING, BOKHYLLER & ÅPNE VEGGER (IKEA-MÅL)"
        sub = "Inkl. trukket sofa (+4,8 m), V for glassdør (V3b), pipe (V7b) & kjøkken Ø for dør (V12) • Total bokhylleplass 1. etg: ~13,6 løpemeter!"
        rows = ROWS_1F
        tbl_title = "1. ETASJE — OVERSIKT ÅPNE VEGGER & STANDARD IKEA-MODULER"
        out = os.path.join(OUT_DIR, "plan_moblering_bokhyller_1etg.svg")
    else:
        draw_floor2_moblering(pb)
        title = "M6 (#50) — 2. ETASJE (ALT B): MØBLERING, BOKHYLLER & ÅPNE VEGGER (IKEA-MÅL)"
        sub = "Inkl. Hall/Repos (+3,2 m), romdeler ved pipe (N & S) og vegg mot Sov 2 & 3! • Total bokhylleplass 2. etg: ~18,8 løpemeter!"
        rows = ROWS_2F
        tbl_title = "2. ETASJE — OVERSIKT ÅPNE VEGGER & STANDARD IKEA-MODULER"
        out = os.path.join(OUT_DIR, "plan_moblering_bokhyller_2etg.svg")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="132" fill="#0f172a"/>',
        f'<rect x="0" y="126" width="{W}" height="6" fill="#7c3aed"/>',
        f'<text x="54" y="56" font-size="31" font-weight="800" fill="#ffffff">{esc(title)}</text>',
        f'<text x="54" y="98" font-size="18" font-weight="500" fill="#ddd6fe">{esc(sub)}</text>',
    ]
    render_legend(svg, 54, 152)
    svg.extend(pb.els)
    render_table(svg, 54, H - 455, W - 108, tbl_title, rows)
    svg.append("</svg>")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


def build_combined_overview():
    W, H = 3360, 2860
    pb1 = PlanBuilder(ox=545, oy=610)
    pb2 = PlanBuilder(ox=2175, oy=610)
    draw_floor1_moblering(pb1)
    draw_floor2_moblering(pb2)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="138" fill="#0f172a"/>',
        f'<rect x="0" y="132" width="{W}" height="6" fill="#7c3aed"/>',
        f'<text x="60" y="58" font-size="36" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KOMPLETT MØBLERINGS- & BOKHYLLEPLAN (1. + 2. ETASJE • IKEA-MODULER)")}</text>',
        f'<text x="60" y="102" font-size="20" font-weight="500" fill="#ddd6fe">{esc("Inkl. trukket sofa + Hall/Repos + V for glassdør + pipe + Kjøkken Ø for dør • Totalt ~32,4 løpemeter bokhyller + ~10,25 m PAX!")}</text>',
        f'<text x="860" y="226" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE — ~13,6 m BILLY/hyller • 4,5 m PAX • 2,4 m BESTÅ</text>',
        f'<text x="2550" y="226" font-size="25" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (ALT B) — ~18,8 m BILLY/bokhyller • 5,75 m PAX • 1,8 m BESTÅ</text>',
        f'<line x1="1680" y1="196" x2="1680" y2="{H - 395}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    render_legend(svg, 60, 156)
    svg.extend(pb1.els)
    svg.extend(pb2.els)
    render_table(svg, 60, H - 455, 1590, "1. ETASJE — ÅPNE VEGGER, KJØKKEN, BAD & IKEA-MODULER", ROWS_1F)
    render_table(svg, 1710, H - 455, 1590, "2. ETASJE (ALT B) — ÅPNE VEGGER, BAD, VASK & IKEA-MODULER", ROWS_2F)
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_moblering_bokhyller_oversikt.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")
    return out


def main():
    svgs = [
        (build_single_floor(1), 2200),
        (build_single_floor(2), 2200),
        (build_combined_overview(), 2800),
    ]
    for svg_path, width in svgs:
        png_path = svg_path.replace(".svg", ".png")
        subprocess.run(
            ["/usr/bin/inkscape", "--export-type=png", f"--export-width={width}", f"--export-filename={png_path}", svg_path],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        print(f"Exported {png_path}")


if __name__ == "__main__":
    main()
