#!/usr/bin/env python3
"""
Generate building-permit-ready architectural sections (Snitt A-A Øst-Vest & Snitt B-B Nord-Sør)
for Myrteveien 6 (Gnr 140 / Bnr 371, Tønsberg kommune) — LÅST KONSOLIDERING (ALT B, 1:100):
  - Snitt A-A (Øst-Vest): 3,00 m 2-etg vestfløy + 8,66 m hovedkropp + 75 cm øst lysgrav m/ 120×80 rømningsvindu
  - Snitt B-B (Nord-Sør): 2,10 m nord-tilbygg m/ full kjeller (32,7°, møne +5,11) + 11,66 m hovedkropp + 2,30 m syd-veranda (0 m syd-tilbygg!)
  - Exact ceiling heights & elevation markers: Kjeller 2,23 m (TEK17 § 1-2 (8) ≥ 2,00 m!), 1F 2,45 m, 2F 2,40 m, Loft 2,38 m hanebjelke, Gesims +6,10, Møne +8,88 (32,7°)
  - Existing (dashed) vs. new terrain (solid), graphic 1:100 scale bar & SAK10 § 5-4 title block.

Outputs:
  - assets/images/drawings/snitt_konsolidering_ab.svg
  - assets/images/drawings/snitt_konsolidering_ab.png
  - assets/images/drawings/byggesak_snitt_1_100.pdf
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# Vertical coordinates in cm relative to finished exterior grade (Z = 0)
Z_BSMT_FLOOR = -210.0   # OK kjellergulv = -2,10 m under terreng (= -2,50 m under OK 1F gulv!)
Z_BSMT_CEIL  = 13.0     # UK 1F bjelkelag -> 223 cm fri romhøyde i kjeller!
Z_F1_FLOOR   = 40.0     # OK 1F gulv (+0,40 over terreng / ±0,00 intern ref)
Z_F1_CEIL    = 285.0    # UK 2F bjelkelag -> 245 cm fri romhøyde 1F
Z_F2_FLOOR   = 320.0    # OK 2F gulv
Z_F2_CEIL    = 560.0    # UK loftsbjelkelag -> 240 cm fri romhøyde 2F
Z_LOFT_FLOOR = 595.0    # OK loftsgulv
Z_EAVES      = 610.0    # Gesims
Z_LOFT_CEIL  = 833.0    # UK hanebjelke -> 238 cm fri romhøyde på loft!
T_MAIN       = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN  # 888,0 cm
Z_RIDGE_WING = Z_EAVES + 238.5 * T_MAIN  # 763,0 cm
Z_NORTH_RIDGE = 511.0


def draw_kote(d: ElevDraw, x, z_cm, label, right=False):
    y = -z_cm
    dx = -14 if right else 14
    d.line(x, y, x + dx * 4.2, y, stroke="#0f172a", sw=1.1)
    d.poly([(x, y), (x + (6 if right else -6), y - 7), (x + (12 if right else -12), y)],
           fill="#0f172a", stroke="#0f172a", sw=0.8)
    d.text(x + dx * 4.6, y - 4, label, size=8.6, weight="700", fill="#0f172a")


def draw_section_aa(d: ElevDraw):
    """SNITT A-A (VEST -> ØST): x = -300..0 (Vestfløy 2-etg) + x = 0..866 (Hovedkropp) + x = 866..941 (Øst lysgrav)."""
    # Sky & earth backdrop
    d.rect(-460, -980, 1600, 980, fill="#f0f9ff", opacity=0.35)
    d.rect(-460, 0, 1600, 290, fill="#e7e5e4", opacity=0.55)
    # Existing terrain (dashed) vs. new terrain (solid)
    d.line(-460, 5, 1140, 5, stroke="#92400e", sw=1.6, dash="10,6")
    d.line(-460, 0, 1140, 0, stroke="#15803d", sw=2.6)

    # --- WEST WING (x = -300..0): ringmur vest + 1F Stue + 2F Hagestue + 32,7° cross-gable roof ---
    # Ringmur vest (crawl/slab on grade)
    d.rect(-300, -Z_F1_FLOOR, 300, 120, fill="#94a3b8", stroke="#1e293b", sw=2.0)
    d.rect(-270, -Z_F1_FLOOR + 25, 240, 80, fill="#e2e8f0", stroke="#64748b", sw=1.0)
    d.text(-150, 26, "Ringmur vest (+76 cm)", size=8.0, weight="700", fill="#334155")
    # 1F Stue vest interior
    d.rect(-275, -Z_F1_CEIL, 275, Z_F1_CEIL - Z_F1_FLOOR, fill="#ffffff", stroke="none")
    d.text(-140, -165, "1F Stue (vestfløy)", size=9.6, weight="800", fill="#0f172a")
    d.text(-140, -142, "Fri høyde 2,45 m", size=8.4, weight="600", fill="#475569")
    # 2F Hagestue vest interior
    d.rect(-275, -Z_F2_CEIL, 275, Z_F2_CEIL - Z_F2_FLOOR, fill="#ffffff", stroke="none")
    d.text(-140, -445, "2F Hagestue (ALT B)", size=9.6, weight="800", fill="#047857")
    d.text(-140, -422, "Fri høyde 2,40 m", size=8.4, weight="600", fill="#475569")
    # West wing outer wall (25 cm insulated) & floor slab
    d.rect(-300, -Z_EAVES, 25, Z_EAVES - Z_F1_FLOOR, fill="#475569", stroke="#0f172a", sw=1.8)
    d.rect(-300, -Z_F2_FLOOR, 300, Z_F2_FLOOR - Z_F1_CEIL, fill="#64748b", stroke="#0f172a", sw=1.6)
    # West wing roof slope (32,7°, ridge +7,63)
    d.poly([(-350, -585), (-350, -Z_RIDGE_WING), (238, -Z_RIDGE_WING), (0, -585)],
           fill="#334155", stroke="#0f172a", sw=2.2)

    # --- MAIN HOUSE (x = 0..866) ---
    # Basement structural box (concrete walls 30 cm + insulated slab + radon)
    d.rect(0, -Z_F1_FLOOR, 866, Z_F1_FLOOR - Z_BSMT_FLOOR + 30, fill="#475569", stroke="#0f172a", sw=2.2)
    # Basement interior rooms (x = 30..836, Z = -210..+13 = 223 cm clear height!)
    d.rect(30, -Z_BSMT_CEIL, 806, Z_BSMT_CEIL - Z_BSMT_FLOOR, fill="#f8fafc", stroke="#1e293b", sw=1.4)
    # Interior concrete load-bearing walls in basement (x=374, x=505)
    d.rect(374, -Z_BSMT_CEIL, 16, Z_BSMT_CEIL - Z_BSMT_FLOOR, fill="#475569", stroke="#0f172a", sw=1.4)
    d.rect(505, -Z_BSMT_CEIL, 16, Z_BSMT_CEIL - Z_BSMT_FLOOR, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(200, 108, "U.11 Teknisk / U.08", size=9.2, weight="800", fill="#0f172a")
    d.text(675, 92, "Kjeller Øst (Boder / Tilleggsdel)", size=9.4, weight="800", fill="#0369a1")
    d.text(675, 118, "Eksist. fri høyde 2,23 m", size=9.0, weight="700", fill="#475569")
    d.text(675, 140, "(Forblir tilleggsdel / boder)", size=8.0, weight="700", fill="#64748b")

    # EAST 75 cm CONCRETE LIGHTWELL + 120×80 BASEMENT WINDOW (x = 866..941, Z = 0..-75)
    d.rect(866, 0, 75, 78, fill="#f8fafc", stroke="#0f172a", sw=2.0)
    d.rect(866, 78, 75, 14, fill="#64748b", stroke="#0f172a", sw=1.4)  # drained bottom
    d.rect(941, -10, 14, 102, fill="#64748b", stroke="#0f172a", sw=1.4)  # outer concrete curb
    # 120×80 basement window cut through east foundation wall (Z = +15..-65)
    d.rect(836, -15, 30, 80, fill="#bae6fd", stroke="#0284c7", sw=2.0)
    d.text(905, -24, "Lysgrav 75 cm", size=8.0, weight="800", fill="#0369a1")
    d.text(955, 42, "120×80 vindu", size=7.8, weight="700", fill="#0284c7")

    # 1st Floor interior (x = 25..841, Z = 40..285 = 245 cm)
    d.rect(25, -Z_F1_CEIL, 816, Z_F1_CEIL - Z_F1_FLOOR, fill="#ffffff", stroke="#1e293b", sw=1.4)
    d.rect(460, -Z_F1_CEIL, 14, Z_F1_CEIL - Z_F1_FLOOR, fill="#94a3b8", stroke="#334155", sw=1.2)
    d.text(245, -165, "1F Stue / Spisestue", size=10.0, weight="800", fill="#0f172a")
    d.text(245, -142, "Fri høyde 2,45 m", size=8.5, weight="600", fill="#475569")
    d.text(655, -165, "1F Kjøkken / Sov / Bad", size=10.0, weight="800", fill="#0f172a")

    # 2nd Floor interior (x = 25..841, Z = 320..560 = 240 cm)
    d.rect(25, -Z_F2_CEIL, 816, Z_F2_CEIL - Z_F2_FLOOR, fill="#ffffff", stroke="#1e293b", sw=1.4)
    d.rect(460, -Z_F2_CEIL, 14, Z_F2_CEIL - Z_F2_FLOOR, fill="#94a3b8", stroke="#334155", sw=1.2)
    d.text(245, -445, "2F Sofastue / Hall", size=10.0, weight="800", fill="#0f172a")
    d.text(245, -422, "Fri høyde 2,40 m", size=8.5, weight="600", fill="#475569")
    d.text(655, -445, "2F Sov / Bad 2.etg", size=10.0, weight="800", fill="#0f172a")

    # Floor joist slabs (1F, 2F, Loft) & outer insulated walls (200 mm Rockwool)
    d.rect(0, -Z_F1_FLOOR, 866, Z_F1_FLOOR - Z_BSMT_CEIL, fill="#64748b", stroke="#0f172a", sw=1.6)
    d.rect(0, -Z_F2_FLOOR, 866, Z_F2_FLOOR - Z_F1_CEIL, fill="#64748b", stroke="#0f172a", sw=1.6)
    d.rect(0, -Z_LOFT_FLOOR, 866, Z_LOFT_FLOOR - Z_F2_CEIL, fill="#64748b", stroke="#0f172a", sw=1.6)
    d.rect(841, -Z_EAVES, 25, Z_EAVES - Z_F1_FLOOR, fill="#475569", stroke="#0f172a", sw=1.8)

    # LOFT & 32,7° MAIN ROOF (350 mm insulated rafters + kneveggskott vest/øst + hanebjelke 2,38 m!)
    d.poly([(-60, -(Z_EAVES - 60 * T_MAIN)), (433, -Z_RIDGE_MAIN - 20), (926, -(Z_EAVES - 60 * T_MAIN)),
            (912, -(Z_EAVES - 60 * T_MAIN) + 28), (433, -Z_RIDGE_MAIN + 22), (-46, -(Z_EAVES - 60 * T_MAIN) + 28)],
           fill="#1e293b", stroke="#0f172a", sw=2.2)
    # Loft interior triangle + hanebjelke at Z = 833 (238 cm clear!)
    d.poly([(35, -Z_LOFT_FLOOR), (433, -Z_RIDGE_MAIN + 24), (831, -Z_LOFT_FLOOR)],
           fill="#ffffff", stroke="#334155", sw=1.2)
    # Knevegger (4,32 m clear width -> x = 217..649)
    d.rect(210, -722, 12, 722 - Z_LOFT_FLOOR, fill="#64748b", stroke="#0f172a", sw=1.3)
    d.rect(644, -722, 12, 722 - Z_LOFT_FLOOR, fill="#64748b", stroke="#0f172a", sw=1.3)
    # Hanebjelke (collar beam at Z = 833 -> 238 cm clear!)
    d.rect(340, -Z_LOFT_CEIL - 16, 186, 16, fill="#64748b", stroke="#0f172a", sw=1.3)
    d.text(433, -715, "LOFT (BRA ~37,5 m²)", size=9.8, weight="800", fill="#0f172a")
    d.text(433, -690, "Hanebjelke: 2,38 m fri høyde", size=8.6, weight="700", fill="#059669")
    d.text(433, -666, "Takvinkel 32,7° (350 mm isol.)", size=8.2, weight="600", fill="#475569")
    d.text(122, -622, "Skott V (Vent)", size=7.6, weight="700", fill="#0284c7")
    d.text(742, -622, "Skott Ø (Luft/Vann)", size=7.6, weight="700", fill="#0284c7")

    # Black 2-flue chimney (x = 135..230)
    d.rect(135, -905, 95, 905 - Z_BSMT_FLOOR, fill="#cbd5e1", opacity=0.45, stroke="#334155", sw=1.4, dash="6,4")
    d.rect(135, -905, 95, 160, fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.rect(126, -932, 113, 6, fill="#0f172a", stroke="#334155", sw=1.3)

    # Exact NN2000 elevation markers (Planert terreng = C+26,4!)
    draw_kote(d, -425, Z_RIDGE_MAIN, "Møne C+35,3 (8,9 m)", right=False)
    draw_kote(d, -425, Z_LOFT_CEIL, "Hanebjelke C+34,7", right=False)
    draw_kote(d, -425, Z_EAVES, "Gesims C+32,5 (6,1 m)", right=False)
    draw_kote(d, -425, Z_LOFT_FLOOR, "Loft C+32,3", right=False)
    draw_kote(d, -425, Z_F2_FLOOR, "2F C+29,6", right=False)
    draw_kote(d, -425, Z_F1_FLOOR, "1F C+26,8", right=False)
    draw_kote(d, -425, 0.0, "Planert C+26,4", right=False)
    draw_kote(d, -425, Z_BSMT_FLOOR, "Kjeller C+24,4", right=False)

    d.dim_h(-300, 0, 270, "3,00 m vestfløy", color="#059669", bold=True)
    d.dim_h(0, 866, 270, "8,66 m hovedkropp (32,7° saltak)", color="#0f172a", bold=True)
    d.dim_h(866, 941, 270, "0,75 m", color="#0284c7", bold=True)
    d.text(320, -1015, "SNITT A–A (VEST – ØST) — NYTT TILTAK (1:100)", size=22, weight="800", fill="#0f172a")
    d.text(320, -985, "Kjeller 2,23 m fri høyde + 120×80 rømningsvindu/lysgrav øst • 1F 2,45 m • 2F 2,40 m • Loft 2,38 m hanebjelke", size=11.5, weight="600", fill="#059669")


def draw_section_bb(d: ElevDraw):
    """SNITT B-B (NORD -> SØR): x = -210..0 (Nord-tilbygg m/ full kjeller) + x = 0..1166 (Hovedkropp) + x = 1166..1396 (Syd-veranda)."""
    d.rect(-340, -980, 1920, 980, fill="#f0f9ff", opacity=0.35)
    d.rect(-340, 0, 1920, 290, fill="#e7e5e4", opacity=0.55)
    d.line(-340, 5, 1580, 5, stroke="#92400e", sw=1.6, dash="10,6")
    d.line(-340, 0, 1580, 0, stroke="#15803d", sw=2.6)

    # --- NORTH EXTENSION + FULL NORTH BASEMENT (x = -210..0) ---
    d.rect(-210, -Z_F1_FLOOR, 210, Z_F1_FLOOR - Z_BSMT_FLOOR + 30, fill="#475569", stroke="#0f172a", sw=2.2)
    d.rect(-180, -Z_BSMT_CEIL, 180, Z_BSMT_CEIL - Z_BSMT_FLOOR, fill="#f8fafc", stroke="#1e293b", sw=1.4)
    d.text(-90, 96, "Ny nord-kjeller", size=8.6, weight="800", fill="#ea580c")
    d.text(-90, 118, "2,23 m høyde", size=8.0, weight="700", fill="#059669")
    # 1F North overbygg (Inngang / Kjellertrapp / Bod)
    d.rect(-210, -Z_F2_FLOOR, 210, Z_F2_FLOOR - Z_F1_FLOOR, fill="#ffffff", stroke="#0f172a", sw=2.0)
    d.rect(-210, -Z_F2_FLOOR, 25, Z_F2_FLOOR - Z_F1_FLOOR, fill="#475569", stroke="#0f172a", sw=1.6)
    d.text(-95, -165, "1F Nord-portal", size=8.8, weight="800", fill="#0369a1")
    d.text(-95, -142, "/ Bod (2,10 m)", size=8.2, weight="600", fill="#475569")
    # 32,7° parallel north gable roof (møne +5,11)
    d.poly([(-240, -Z_F2_FLOOR), (0, -Z_F2_FLOOR), (0, -Z_NORTH_RIDGE), (-240, -Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.text(-115, -Z_NORTH_RIDGE - 18, "Nord-tak +5,11 (32,7°)", size=8.6, weight="700", fill="#ea580c")

    # --- MAIN HOUSE (x = 0..1166) ---
    d.rect(0, -Z_F1_FLOOR, 1166, Z_F1_FLOOR - Z_BSMT_FLOOR + 30, fill="#475569", stroke="#0f172a", sw=2.2)
    d.rect(30, -Z_BSMT_CEIL, 1106, Z_BSMT_CEIL - Z_BSMT_FLOOR, fill="#f8fafc", stroke="#1e293b", sw=1.4)
    # Existing laser-measured concrete cross-walls (Y = 411, 684)
    d.rect(411, -Z_BSMT_CEIL, 25, Z_BSMT_CEIL - Z_BSMT_FLOOR, fill="#475569", stroke="#0f172a", sw=1.4)
    d.rect(684, -Z_BSMT_CEIL, 25, Z_BSMT_CEIL - Z_BSMT_FLOOR, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(220, 108, "U.03 / U.04 Boder", size=9.2, weight="800", fill="#0f172a")
    d.text(555, 108, "U.05 Bod / U.11 Tekn.", size=9.2, weight="800", fill="#0f172a")
    d.text(920, 108, "U.06/07 Bod SØ (2,23 m)", size=9.2, weight="800", fill="#475569")

    # 1st Floor (x = 25..1141)
    d.rect(25, -Z_F1_CEIL, 1116, Z_F1_CEIL - Z_F1_FLOOR, fill="#ffffff", stroke="#1e293b", sw=1.4)
    d.text(220, -165, "1F Gang / Bad", size=9.6, weight="800", fill="#0f172a")
    d.text(580, -165, "1F Kjøkken / Hall (2,45 m)", size=9.6, weight="800", fill="#0f172a")
    d.text(950, -165, "1F Spisestue / Stue", size=9.6, weight="800", fill="#0f172a")

    # 2nd Floor (x = 25..1141)
    d.rect(25, -Z_F2_CEIL, 1116, Z_F2_CEIL - Z_F2_FLOOR, fill="#ffffff", stroke="#1e293b", sw=1.4)
    d.text(220, -445, "2F Hovedsov / Hall", size=9.6, weight="800", fill="#0f172a")
    d.text(580, -445, "2F Bad / Sov 2 (2,40 m)", size=9.6, weight="800", fill="#0f172a")
    d.text(950, -445, "2F Sov 3 / Sofastue", size=9.6, weight="800", fill="#0f172a")

    # Loft (x = 25..1141, Z = 595..833 = 238 cm under hanebjelke!)
    d.rect(25, -Z_LOFT_CEIL, 1116, Z_LOFT_CEIL - Z_LOFT_FLOOR, fill="#ffffff", stroke="#1e293b", sw=1.4)
    # Loftstrapp Løsning A schematically shown rising from 2F to Loft (x = 120..305)
    d.line(120, -Z_F2_FLOOR, 305, -Z_LOFT_FLOOR, stroke="#0284c7", sw=3.0)
    d.text(215, -695, "Loftstrapp A", size=8.6, weight="800", fill="#0284c7")
    d.text(620, -715, "Loftsstue / Kontor / Loftsrom Sør (Hanebjelke 2,38 m)", size=9.8, weight="800", fill="#0f172a")

    # Slabs, outer walls & main roof ridge (+8,88)
    d.rect(0, -Z_F1_FLOOR, 1166, Z_F1_FLOOR - Z_BSMT_CEIL, fill="#64748b", stroke="#0f172a", sw=1.6)
    d.rect(0, -Z_F2_FLOOR, 1166, Z_F2_FLOOR - Z_F1_CEIL, fill="#64748b", stroke="#0f172a", sw=1.6)
    d.rect(0, -Z_LOFT_FLOOR, 1166, Z_LOFT_FLOOR - Z_F2_CEIL, fill="#64748b", stroke="#0f172a", sw=1.6)
    d.rect(0, -Z_LOFT_CEIL - 16, 1166, 16, fill="#64748b", stroke="#0f172a", sw=1.4)
    d.rect(1141, -Z_LOFT_CEIL, 25, Z_LOFT_CEIL - Z_F1_FLOOR, fill="#475569", stroke="#0f172a", sw=1.8)
    d.rect(-60, -Z_RIDGE_MAIN - 16, 1286, Z_RIDGE_MAIN - Z_LOFT_CEIL, fill="#1e293b", stroke="#0f172a", sw=2.2)

    # South Veranda (2,30 m) + South Slate Terrace (4,00 m) — 0 m south heated extension!
    d.rect(1166, -Z_F2_FLOOR, 230, 20, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.rect(1376, -Z_F2_FLOOR + 20, 14, Z_F2_FLOOR - 42, fill="#ffffff", stroke="#334155", sw=1.5)
    d.rect(1166, -422, 230, 102, fill="none", stroke="#334155", sw=1.4)
    d.text(1281, -438, "Syd-veranda 2,30 m", size=9.0, weight="800", fill="#047857")
    d.rect(1166, -22, 390, 22, fill="#64748b", opacity=0.75, stroke="#334155", sw=1.5)
    d.text(1360, -6, "Skiferterrasse sør (4,0 m)", size=8.4, weight="700", fill="#ffffff")

    d.dim_h(-210, 0, 270, "2,10 m nord", color="#ea580c", bold=True)
    d.dim_h(0, 1166, 270, "11,66 m eksisterende hovedkropp (0 m syd-tilbygg!)", color="#0f172a", bold=True)
    d.dim_h(1166, 1396, 270, "2,30 m", color="#059669", bold=True)
    d.text(580, -1015, "SNITT B–B (NORD – SØR) — NYTT TILTAK (1:100)", size=22, weight="800", fill="#0f172a")
    d.text(580, -985, "Full nord-kjeller + 32,7° nord-overbygg (+5,11) • Eksist. 11,66 m kropp • Loftstrapp A • 2,30 m syd-veranda", size=11.5, weight="600", fill="#059669")


def main():
    W, H = 3160, 1430
    s = 0.72
    d_aa = ElevDraw(ox=410, oy=920, scale=s)
    d_bb = ElevDraw(ox=1820, oy=920, scale=s)

    draw_section_aa(d_aa)
    draw_section_bb(d_bb)

    # Graphic 1:100 scale bar
    sb_x, sb_y, sb_1m = 2580, H - 72, 72
    scale_bar = [
        f'<text x="{sb_x}" y="{sb_y - 10}" font-size="13" font-weight="800" fill="#0f172a">MÅLESTOKK 1:100 (A3)</text>',
    ]
    for i in range(5):
        fill = "#0f172a" if i % 2 == 0 else "#ffffff"
        scale_bar.append(f'<rect x="{sb_x + i * sb_1m}" y="{sb_y}" width="{sb_1m}" height="10" fill="{fill}" stroke="#0f172a" stroke-width="1.2"/>')
        scale_bar.append(f'<text x="{sb_x + i * sb_1m}" y="{sb_y + 24}" font-size="11" font-weight="700" fill="#334155">{i} m</text>')
    scale_bar.append(f'<text x="{sb_x + 5 * sb_1m}" y="{sb_y + 24}" font-size="11" font-weight="700" fill="#334155">5 m</text>')

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="118" fill="#0f172a"/>',
        f'<rect x="0" y="112" width="{W}" height="6" fill="#059669"/>',
        f'<text x="58" y="52" font-size="34" font-weight="800" fill="#ffffff">{esc("BYGGESAKSTEGNING: SNITT A–A & SNITT B–B — NYTT TILTAK")}</text>',
        f'<text x="58" y="92" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • Romhøyder 1F/2F/Loft, takvinkel 32,7° & kjeller tilleggsdel")}</text>',
        f'<line x1="1460" y1="140" x2="1460" y2="{H - 125}" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
    ]
    svg.extend(d_aa.els)
    svg.extend(d_bb.els)

    svg.append(f'<rect x="58" y="{H - 108}" width="{W - 116}" height="82" fill="#ffffff" stroke="#0f172a" stroke-width="2" rx="6"/>')
    svg.append(f'<text x="82" y="{H - 74}" font-size="16" font-weight="800" fill="#0f172a">{esc("TITTELFELT (SAK10 § 5-4): Myrteveien 6 • Gnr 140 / Bnr 371 • Tønsberg kommune • Tegningsnr: A-301 Snitt A-A & B-B Nytt")}</text>')
    svg.append(f'<text x="82" y="{H - 44}" font-size="14" font-weight="600" fill="#334155">{esc("NN2000 (Planert C+26,4): Kjeller C+24,4 (2,23 m, tilleggsdel) • 1F C+26,8 (2,45 m) • 2F C+29,6 (2,40 m) • Loft C+32,3 (2,38 m) • Gesims C+32,5 (6,1 m ≤ 8,0) • Møne C+35,3 (8,9 m ≤ 9,0)")}</text>')
    svg.extend(scale_bar)
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "snitt_konsolidering_ab.svg")
    out_png = os.path.join(OUT_DIR, "snitt_konsolidering_ab.png")
    out_pdf = os.path.join(OUT_DIR, "byggesak_snitt_1_100.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Wrote {out_svg}, {out_png}, and {out_pdf}")


if __name__ == "__main__":
    main()
