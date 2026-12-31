#!/usr/bin/env python3
"""
Generate all 4 building-permit-ready architectural facade elevations (Vest, Øst, Sør, Nord)
for Myrteveien 6 (Gnr 140 / Bnr 371, Tønsberg kommune) — LÅST KONSOLIDERING (ALT B):
  - 11,66 × 8,66 m main footprint (0 m south heated ext!)
  - 2-story enclosed 4,77 × 3,00 m west wing (ALT B: 1F Stue + 2F Hagestue w/ 3× 100×140 '+' windows)
  - Cantilevered floating NV glass balcony (3,00 × 1,59 m, 0 posts, frameless glass aligned to center mullion of 2F stair window!)
  - 5,95 × 2,10 m 1-story north extension (32,7° parallel gable, M14×23 1,5-leaf entrance door + sunken east basement stair)
  - 3 identical 120 × 80 cm TEK17 basement escape windows + 75 cm lightwells on east facade (clearly separated from basement stair!)
  - Centered 9,0 m² South Veranda (3,90 × 2,30 m, 2 columns, white picket railing)
  - Matte black 2-flue standing-seam chimney w/ raised black rain cap on 4 corner brackets
  - Strict locked muntins: 4-pane '+' korspost on all 2-pane windows & double terrace doors; 1:2 horizontal-only on narrow 60×140
  - Building-permit additions (SAK10 § 5-4): Existing (dashed) vs. new terrain line, elevation markers (±0,00 / Gesims / Møne),
    graphic 1:100 scale bar, and formal title block (Gnr 140 / Bnr 371, Tønsberg kommune).

Outputs:
  - assets/images/drawings/fasader_konsolidering_alle4.svg
  - assets/images/drawings/fasader_konsolidering_alle4.png
  - assets/images/drawings/byggesak_fasader_1_100.pdf
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166.0
W_MAIN = 866.0
WY1 = 345.0                # West wing north wall (3,45 | 4,77 | 3,44 m)
WY2 = 822.0                # West wing south wall
WMID = (WY1 + WY2) / 2.0   # 583,5 cm
W_CW = WY2 - WY1           # 477,0 cm
WEST_D = 300.0             # 3,00 m west wing depth
BALC_N = 186.0             # NV cantilevered glass balcony north edge = center mullion of 2F stair window (126..246 -> 186)!
BALC_L = WY1 - BALC_N      # 159,0 cm
PORCH_X1 = 266.0              # 6,00 m bredde utvendig (X=266..866 = 3,40 m øst + 2,60 m vest portal/bislag!)
PORCH_X2 = 526.0
NORTH_D = 330.0               # ALT 4: 3,30 m utvendig (~3,00 m innvendig nordover + ny yttervegg/kledning!)
BISLAG_D = 150.0              # 1,50 m lukket glass-bislag/vindfang bak + 1,80 m åpen portal foran!
Z_FLOOR1 = 40.0            # OK gulv 1. etg = +40 cm over terreng (±0,00 intern referanse)
Z_FLOOR2 = 320.0
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
T_NORTH = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN        # 888,0 cm
Z_RIDGE_WING = Z_EAVES + (W_CW / 2.0) * T_MAIN # 763,0 cm
X_STOP = W_CW / 2.0                            # 238,5 cm
Z_NORTH_EAVES = 320.0
Z_NORTH_RIDGE = Z_NORTH_EAVES + ((W_MAIN - PORCH_X1) / 2.0) * T_NORTH  # 511,0 cm

EAST_WINS = [
    (140, 260, "Bad 1.etg", "Hovedsov"),
    (450, 570, "Sov #1", "Bad 2.etg"),
    (596, 716, "Sov #2", "Sov 2"),
    (906, 1026, "Kjøkken", "Soverom 3"),
]

# 3 identical 120×80 basement windows in drained lightwells on East facade (y_plan)
EAST_BSMT_WINS = [
    (140, 260, "U.04 Bod 120×80"),
    (450, 570, "U.05 Bod 120×80"),
    (906, 1026, "U.06/07 Bod 120×80"),
]


def draw_kors_win_12(d: ElevDraw, x, y_top, w, h, single=False):
    """Strict locked muntin window: 4-pane '+' korspost (single=False) or 1:2 horizontal-only (single=True)."""
    # Outer white casing + frame
    d.rect(x - 6, y_top - 6, w + 12, h + 12, fill="#ffffff", stroke="#334155", sw=1.1)
    d.rect(x, y_top, w, h, fill="#ffffff", stroke="#1e293b", sw=1.5)
    # Glass opening
    m = 8
    gx, gy, gw, gh = x + m, y_top + m, w - 2 * m, h - 2 * m
    d.rect(gx, gy, gw, gh, fill="#dbeafe", stroke="#475569", sw=1.0)
    # Subtle sky sheen
    d.rect(gx + 3, gy + 3, gw - 6, gh * 0.28, fill="#eff6ff", stroke="none", opacity=0.55)
    # Horizontal 1:2 transom at upper 1/3
    ty = gy + gh * 0.33
    d.line(gx, ty, gx + gw, ty, stroke="#ffffff", sw=3.2)
    d.line(gx, ty, gx + gw, ty, stroke="#94a3b8", sw=0.6)
    if not single:
        # Single vertical center mullion -> exact 4-pane '+' korspost (NEVER small panes in top glass!)
        cx = gx + gw / 2.0
        d.line(cx, gy, cx, gy + gh, stroke="#ffffff", sw=3.4)
        d.line(cx, gy, cx, gy + gh, stroke="#94a3b8", sw=0.6)


def draw_french_door_12(d: ElevDraw, x, y_top, w, h):
    """Strict 1:2 double terrace door (160×230): 4-pane '+' glass upper + solid panel lower (no extra small panes)."""
    d.rect(x - 6, y_top - 6, w + 12, h + 12, fill="#ffffff", stroke="#334155", sw=1.1)
    d.rect(x, y_top, w, h, fill="#ffffff", stroke="#1e293b", sw=1.6)
    # Two leaves
    lw = w / 2.0
    for i in range(2):
        lx = x + i * lw
        d.rect(lx + 2, y_top + 2, lw - 4, h - 4, fill="#f8fafc", stroke="#475569", sw=0.9)
        # Glass 68 % height, lower solid panel 24 % height
        gx, gy, gw, gh = lx + 9, y_top + 10, lw - 18, h * 0.65
        d.rect(gx, gy, gw, gh, fill="#dbeafe", stroke="#475569", sw=0.9)
        # Single 1:2 horizontal transom at upper 1/3 of glass (matches windows!)
        ty = gy + gh * 0.33
        d.line(gx, ty, gx + gw, ty, stroke="#ffffff", sw=3.0)
        d.line(gx, ty, gx + gw, ty, stroke="#94a3b8", sw=0.5)
        # Lower recessed solid panel
        py = gy + gh + 10
        ph = (y_top + h - 10) - py
        d.rect(gx, py, gw, ph, fill="#ffffff", stroke="#94a3b8", sw=0.9)


def draw_picket_railing(d: ElevDraw, x1, x2, z_floor=320.0, h=102.0):
    y_bot = -z_floor
    y_top = -(z_floor + h)
    d.rect(x1, y_top, x2 - x1, 8, fill="#ffffff", stroke="#334155", sw=1.3)
    d.rect(x1, y_bot - 12, x2 - x1, 7, fill="#ffffff", stroke="#334155", sw=1.2)
    px = int(x1 + 9)
    while px < x2 - 8:
        d.rect(px, y_top + 8, 6, h - 20, fill="#ffffff", stroke="#475569", sw=0.85)
        px += 15


def draw_glass_balcony_front(d: ElevDraw, x1, x2, z_floor=320.0, h=104.0):
    """Frameless cantilevered glass balcony (0 posts!) with slim dark slab fascia and top rail."""
    # Cantilevered slim dark slab (Z = 300..320)
    d.rect(x1, -z_floor, x2 - x1, 20, fill="#334155", stroke="#0f172a", sw=1.6)
    # Translucent frameless laminated glass panel
    d.rect(x1, -(z_floor + h), x2 - x1, h, fill="#bae6fd", opacity=0.38, stroke="#0284c7", sw=1.4)
    # Slim dark handrail cap + subtle vertical glass joint
    d.line(x1, -(z_floor + h), x2, -(z_floor + h), stroke="#0f172a", sw=2.2)
    mid = (x1 + x2) / 2.0
    d.line(mid, -(z_floor + h), mid, -z_floor, stroke="#64748b", sw=0.8)


def draw_spile_balcony_front(d: ElevDraw, x1, x2, z_floor=320.0, h=102.0):
    """LOCKED: Cantilevered 20 cm white balcony slab (0 posts!) + traditional white wooden picket railing (lik Syd-veranda!)."""
    # Cantilevered slim white fascia slab (Z = 300..320, 0 posts underneath!)
    d.rect(x1, -z_floor, x2 - x1, 20, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d.line(x1 + 2, -(z_floor - 5), x2 - 2, -(z_floor - 5), stroke="#cbd5e1", sw=1.0)
    # Traditional white wooden vertical picket railing matching South Veranda 100 %
    draw_picket_railing(d, x1, x2, z_floor=z_floor, h=h)
    # Slim white railing corner posts (only up to railing height — 0 posts below slab!)
    d.rect(x1, -(z_floor + h + 3), 8, h + 3, fill="#ffffff", stroke="#334155", sw=1.2)
    d.rect(x2 - 8, -(z_floor + h + 3), 8, h + 3, fill="#ffffff", stroke="#334155", sw=1.2)


def draw_kote(d: ElevDraw, x, z_cm, label, align_right=False):
    """Standard Norwegian architectural elevation marker (kote-pil)."""
    y = -z_cm
    dx = -14 if align_right else 14
    d.line(x, y, x + dx * 4.2, y, stroke="#0f172a", sw=1.0)
    # Small triangle marker
    d.poly([(x, y), (x + (6 if align_right else -6), y - 7), (x + (12 if align_right else -12), y)],
           fill="#0f172a", stroke="#0f172a", sw=0.8)
    tx = x + (dx * 4.5 if not align_right else dx * 4.5)
    d.text(tx, y - 5, label, size=8.6, weight="700", fill="#0f172a")


def draw_terrain_lines(d: ElevDraw, x1, x2):
    """Existing terrain (dashed brown/gray) vs. new/finished terrain (solid green/dark)."""
    d.rect(x1, 0, x2 - x1, 46, fill="#dcfce7", opacity=0.72)
    # Existing terrain (dashed, slightly higher/sloping to illustrate SAK10 convention)
    d.line(x1, 4, x2, 4, stroke="#92400e", sw=1.6, dash="10,6")
    # Finished new terrain (solid)
    d.line(x1, 0, x2, 0, stroke="#15803d", sw=2.8)


def draw_west_konsolidering(d: ElevDraw):
    """FASADE VEST — 11,66 m + 2-etg tett vestfløy (ALT B: 3× 100×140 '+' i 2F) + utkraget NV glassbalkong (0 søyler)!"""
    d.rect(-260, -1020, 1660, 1020, fill="#f0f9ff", opacity=0.40)
    draw_terrain_lines(d, -260, 1400)

    # ALT 4 6,00 × 3,30 m utv. (~3,00 m innv.) Nord-tilbygg peeking on LEFT:
    # 1,80 m åpen portal (-330..-150) foran + 1,50 m lukket glass-bislag (-150..0) m/ M6×14 vestvindu!
    d.rect(-NORTH_D, -Z_NORTH_EAVES, NORTH_D, Z_NORTH_EAVES - 22, fill="#e2e8f0", stroke="#475569", sw=1.4)
    d.siding(-NORTH_D, -Z_NORTH_EAVES, NORTH_D, Z_NORTH_EAVES - 40)
    d.rect(-NORTH_D, -40, NORTH_D, 18, fill="#64748b", stroke="#334155", sw=1.2)
    # 1,50 m enclosed glass-bislag / vindfang (-150..0) + centered M6×14 west window (-105..-45)
    d.rect(-BISLAG_D, -Z_NORTH_EAVES, BISLAG_D, Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.3)
    d.siding(-BISLAG_D, -Z_NORTH_EAVES, BISLAG_D, Z_NORTH_EAVES - 40)
    d.rect(-BISLAG_D, -40, BISLAG_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    draw_kors_win_12(d, -105, -270, 60, 140, single=True)
    # Front portal plane (X=266): 16 cm white corner post + 14 cm white header beam + 22 cm slate landing
    d.rect(-NORTH_D, -Z_NORTH_EAVES, NORTH_D - BISLAG_D, 14, fill="#ffffff", stroke="#1e293b", sw=1.5)
    d.rect(-NORTH_D, -Z_NORTH_EAVES, 16, Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.6)
    d.rect(-NORTH_D, -22, NORTH_D - BISLAG_D, 22, fill="#94a3b8", stroke="#334155", sw=1.4)
    z_ov_nw = Z_NORTH_EAVES - 30.0 * T_NORTH  # 300.7 cm (30 cm symmetric west roof overhang)
    d.poly([(-NORTH_D - 30, -z_ov_nw), (0, -z_ov_nw), (0, -Z_NORTH_RIDGE), (-NORTH_D - 30, -Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(int(-Z_NORTH_RIDGE) + 22, int(-z_ov_nw), 26):
        d.line(-NORTH_D - 26, ry, -2, ry, stroke="#334155", sw=0.9)
    d.text(-NORTH_D / 2 - 15, -Z_NORTH_RIDGE - 18, "ALT 4 6×3m (~3,30 utv.)", size=9.2, weight="800", fill="#0369a1")

    # Main 11,66 m west wall
    d.rect(0, -Z_EAVES, TOTAL_L, Z_EAVES, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -Z_EAVES, TOTAL_L, Z_EAVES - 40)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main roof (32,7°) + Velux skylights (double stacked over loft stair + single SV)
    d.poly([(-60, -600), (TOTAL_L + 60, -600), (TOTAL_L + 60, -Z_RIDGE_MAIN), (-60, -Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-56, ry, TOTAL_L + 56, ry, stroke="#334155", sw=1)
    d.rect(122, -829, 128, 185, fill="#0f172a", stroke="#334155", sw=1.5)
    d.rect(126, -825, 120, 86, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(126, -733, 120, 85, fill="#93c5fd", stroke="#1e293b", sw=1.6)
    d.rect(916, -829, 128, 143, fill="#0f172a", stroke="#334155", sw=1.4)
    d.rect(920, -825, 120, 135, fill="#93c5fd", stroke="#1e293b", sw=1.6)

    # Black 2-flue standing-seam chimney + raised rain cap
    d.rect(720, -905, 55, 195, fill="#1e293b", stroke="#0f172a", sw=2.2)
    d.line(747.5, -905, 747.5, -710, stroke="#475569", sw=1.0)
    d.rect(714, -911, 67, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(734, -924, 27, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(721, -911, 721, -928, stroke="#0f172a", sw=1.8)
    d.line(774, -911, 774, -928, stroke="#0f172a", sw=1.8)
    d.rect(711, -933, 73, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.text(748, -948, "Svart 2-løps pipe m/ pipehatt", size=10.5, weight="700", fill="#1e293b")

    # Main wall windows NORTH (Trapp fastkarm M12×14: 126..246) & SOUTH (Spisestue/Sofastue 920..1040)
    draw_kors_win_12(d, 126, -270, 120, 140, single=False)
    draw_kors_win_12(d, 126, -550, 120, 140, single=False)
    d.text(186, -95, "Trapp (fastkarm)", size=9.4, weight="700", fill="#64748b")
    draw_kors_win_12(d, 920, -270, 120, 140, single=False)
    d.text(980, -95, "Spisestue", size=9.8, weight="700", fill="#64748b")
    draw_kors_win_12(d, 920, -550, 120, 140, single=False)
    d.text(980, -376, "Sofastue 2.etg", size=9.8, weight="700", fill="#64748b")

    # CANTILEVERED NV SPILEBALKONG (y = 186..345 = 1,59 m, 0 posts! White picket railing matching South Veranda!)
    draw_glass_balcony_front(d, BALC_N, WY1, 320, 104)
    d.text((BALC_N + WY1) / 2.0, -438, "NV glassbalkong (0 søyler)", size=8.6, weight="800", fill="#0284c7")

    # South Veranda peeking on RIGHT (3,90 × 3,04 m = 11,9 m² • 2 columns landing directly on prepared +3,04 m south foundation!)
    d.rect(TOTAL_L, -320, 304, 22, fill="#ffffff", stroke="#334155", sw=1.8)
    d.rect(TOTAL_L + 282, -298, 16, 276, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, TOTAL_L, TOTAL_L + 304, 320, 102)
    d.text(TOTAL_L + 152, -438, "Syd-veranda 3,04 m (2 søyler)", size=9.0, weight="800", fill="#047857")

    # 2-STORY ENCLOSED WEST WING (ALT B: y = 345..822, Z = 0..610 seamless cladding!)
    d.rect(WY2, -605, 18, 605, fill="#94a3b8", opacity=0.30)
    d.rect(WY1, -Z_EAVES, W_CW, Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(WY1, -Z_EAVES, W_CW, Z_EAVES - 40)
    d.rect(WY1, -40, W_CW, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # 1.etg Stue: M6×14 + M16×23 dobbel verandadør (4-ruts '+') + M6×14
    draw_kors_win_12(d, 419.5, -270, 60, 140, single=True)
    draw_french_door_12(d, 503.5, -270, 160, 228)
    draw_kors_win_12(d, 687.5, -270, 60, 140, single=True)
    # 2.etg Hagestue (ALT B): 3× identical 100×140 4-pane '+' korspost windows!
    # 58 | 100 | 30 | 100 | 30 | 100 | 59 = 477 cm!
    draw_kors_win_12(d, WY1 + 58, -550, 100, 140, single=False)
    draw_kors_win_12(d, WY1 + 188, -550, 100, 140, single=False)
    draw_kors_win_12(d, WY1 + 318, -550, 100, 140, single=False)
    d.text(WMID, -376, "Hagestue 2.etg (3× 100×140 '+')", size=9.6, weight="800", fill="#047857")

    # 32,7° West cross-gable triangle (seamless cladding!)
    z_rw = -Z_RIDGE_WING
    z_ov_w = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(WY1 - 60, z_ov_w), (WMID, z_rw), (WY2 + 60, z_ov_w)], fill="#ffffff", stroke="#0f172a", sw=2.8)
    for sy in range(-615, int(z_rw) + 8, -22):
        frac = (-sy - (-z_ov_w)) / (Z_RIDGE_WING - (-z_ov_w))
        hw = (W_CW / 2.0 + 60) * (1.0 - frac) - 12
        if hw > 16:
            d.line(WMID - hw, sy, WMID + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(WY1 - 64, z_ov_w + 2), (WMID, z_rw - 15), (WY2 + 64, z_ov_w + 2),
            (WY2 + 52, z_ov_w + 12), (WMID, z_rw + 4), (WY1 - 52, z_ov_w + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2)

    # Slate terrace + prepared +3,04 m south basement foundation (under terrace)
    d.rect(0, -22, TOTAL_L + 340, 22, fill="#64748b", opacity=0.78, stroke="#334155", sw=1.4)
    d.rect(TOTAL_L, 0, 304, 90, fill="#e2e8f0", opacity=0.45, stroke="#dc2626", sw=1.4, dash="6,4")
    d.text(TOTAL_L + 152, 48, "Forberedt sør-kjeller (+3,04 m)", size=7.6, weight="800", fill="#dc2626")

    # Elevation markers (exact NN2000 koter from survey, planert terreng = C+26,4!)
    draw_kote(d, -195, Z_RIDGE_MAIN, "Møne C+35,3 (+8,9)", align_right=False)
    draw_kote(d, -195, Z_EAVES, "Gesims C+32,5 (+6,1)", align_right=False)
    draw_kote(d, -195, Z_FLOOR2, "2F C+29,6 (+3,2)", align_right=False)
    draw_kote(d, -195, Z_FLOOR1, "1F C+26,8 (+0,4)", align_right=False)
    draw_kote(d, -195, 0.0, "Planert C+26,4", align_right=False)

    d.dim_h(-NORTH_D, 0, 75, "3,30 m (~3m innv.)", color="#dc2626", bold=True)
    d.dim_h(0, BALC_N, 75, "1,86", color="#475569")
    d.dim_h(BALC_N, WY1, 75, "1,59 (Balk.)", color="#0284c7", bold=True)
    d.dim_h(WY1, WY2, 75, "4,77 m (2-etg Vestfløy ALT B)", color="#0f172a", bold=True)
    d.dim_h(WY2, TOTAL_L, 75, "3,44 m (SV)", color="#059669", bold=True)
    d.dim_h(0, TOTAL_L, 125, "11,66 m hovedkropp • Møne vestfløy 7,63 m • Hovedmøne 8,88 m (32,7°)", color="#1d4ed8", bold=True)
    d.text(560, -1055, "FASADE VEST — NYTT TILTAK (ALT B • 1:100)", size=22, weight="800", fill="#0f172a")
    d.text(560, -1024, "2-etg tett vestfløy (3× 100×140 '+') • Fritthengende NV glassbalkong (1,59 m, 0 søyler) • Fastkarm trappevinduer", size=11.5, weight="600", fill="#0284c7")


def draw_east_konsolidering(d: ElevDraw):
    """FASADE ØST — 4 østvindusakser + 3 like 120×80 kjeller rømningsvinduer/lysgraver + adskilt senket kjellernedgang nord!"""
    d.rect(-260, -1020, 1700, 1020, fill="#f0f9ff", opacity=0.40)
    draw_terrain_lines(d, -260, 1440)

    # Black 2-flue chimney peeking over ridge
    d.rect(391, -905, 55, 45, fill="#1e293b", stroke="#0f172a", sw=2)
    d.rect(386, -911, 65, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(405, -924, 27, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(392, -911, 392, -928, stroke="#0f172a", sw=1.8)
    d.line(445, -911, 445, -928, stroke="#0f172a", sw=1.8)
    d.rect(383, -933, 71, 6, fill="#0f172a", stroke="#334155", sw=1.3)

    # South Veranda on LEFT (3,90 × 3,04 m = 11,9 m² • 2 columns landing directly on prepared +3,04 m south foundation!)
    d.rect(-304, -320, 304, 22, fill="#ffffff", stroke="#334155", sw=1.8)
    d.rect(-298, -298, 16, 276, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, -304, 0, 320, 102)
    d.text(-152, -438, "Syd-veranda 3,04 m (2 søyler)", size=9.0, weight="800", fill="#047857")

    # ALT 4 6,00 × 3,30 m utv. (~3,00 m innv.) NORD-TILBYGG + M6×14 østvindu + FLAT østdør (100/210, Z=0,00!)
    d.rect(TOTAL_L, -Z_NORTH_EAVES, NORTH_D, Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(TOTAL_L, -Z_NORTH_EAVES, NORTH_D, Z_NORTH_EAVES - 40)
    d.rect(TOTAL_L, -40, NORTH_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # Slim M6×14 Groventré east window (TOTAL_L + 65..125) + flat ground-level M11 (110/210) east door (TOTAL_L + 200..310, Z=0,00!)
    draw_kors_win_12(d, TOTAL_L + 65, -270, 60, 140, single=True)
    d.rect(TOTAL_L + 200, -214, 110, 210, fill="#f8fafc", stroke="#1e293b", sw=1.8)
    d.rect(TOTAL_L + 215, -200, 80, 86, fill="#dbeafe", stroke="#475569", sw=1.0)
    d.line(TOTAL_L + 215, -168, TOTAL_L + 295, -168, stroke="#ffffff", sw=2.4)
    d.line(TOTAL_L + 255, -200, TOTAL_L + 255, -114, stroke="#ffffff", sw=2.4)
    d.rect(TOTAL_L + 215, -102, 80, 84, fill="none", stroke="#94a3b8", sw=1.0)
    d.text(TOTAL_L + 245, -230, "Biinngang M11 (110/210)", size=7.8, weight="800", fill="#0369a1")
    d.text(TOTAL_L + 255, 22, "Flatt Z=0,00 (0 grop!)", size=8.0, weight="800", fill="#15803d")
    # North extension 32,7° roof
    d.poly([(TOTAL_L, -Z_NORTH_EAVES), (TOTAL_L + NORTH_D + 30, -Z_NORTH_EAVES),
            (TOTAL_L + NORTH_D + 30, -Z_NORTH_RIDGE), (TOTAL_L, -Z_NORTH_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    for ry in range(int(-Z_NORTH_RIDGE) + 22, int(-Z_NORTH_EAVES), 24):
        d.line(TOTAL_L + 2, ry, TOTAL_L + NORTH_D + 26, ry, stroke="#334155", sw=1.0)

    # Main 11,66 m east wall
    d.rect(0, -Z_EAVES, TOTAL_L, Z_EAVES, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -Z_EAVES, TOTAL_L, Z_EAVES - 40)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main roof + 3 subordinate symmetrically balanced Velux skylights (underordnet 4 vinduer i 1F/2F & likt 3 lysgraver!)
    d.poly([(-60, -600), (TOTAL_L + 60, -600), (TOTAL_L + 60, -Z_RIDGE_MAIN), (-60, -Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-56, ry, TOTAL_L + 56, ry, stroke="#334155", sw=1)
    for y1, y2 in [(140, 260), (523, 643), (906, 1026)]:
        xa = TOTAL_L - y2
        wb = y2 - y1
        d.rect(xa - 4, -829, wb + 8, 143, fill="#0f172a", stroke="#334155", sw=1.4)
        d.rect(xa, -825, wb, 135, fill="#93c5fd", stroke="#1e293b", sw=1.6)

    # 4 ALIGNED EAST WINDOW AXES (strict 4-pane '+' on 120×140; 1:2 horizontal-only on 60×140 Bad 2.etg!)
    for y1, y2, lbl1, lbl2 in EAST_WINS:
        xa = TOTAL_L - y2
        wb = y2 - y1
        cx = xa + wb / 2.0
        draw_kors_win_12(d, xa, -270, wb, 140, single=False)
        d.text(cx, -95, lbl1, size=9.6, weight="700", fill="#64748b")
        if lbl2 == "Bad 2.etg":
            draw_kors_win_12(d, xa, -550, 60, 140, single=True)
            d.text(xa + 30, -375, lbl2, size=9.6, weight="700", fill="#64748b")
        else:
            draw_kors_win_12(d, xa, -550, wb, 140, single=False)
            d.text(cx, -375, lbl2, size=9.6, weight="700", fill="#64748b")

    # 3 IDENTICAL 120 × 80 cm TEK17 BASEMENT ESCAPE WINDOWS + 75 cm LIGHTWELLS (dashed underground outline!)
    for y1, y2, blbl in EAST_BSMT_WINS:
        xa = TOTAL_L - y2
        wb = y2 - y1
        cx = xa + wb / 2.0
        # 75 cm deep concrete lightwell below grade (Z = 0 down to -75)
        d.rect(xa - 12, 0, wb + 24, 75, fill="#cbd5e1", opacity=0.65, stroke="#475569", sw=1.4, dash="6,4")
        # 120 × 80 cm inward-opening escape window (Z = +15 down to -65)
        d.rect(xa, -15, wb, 80, fill="#ffffff", stroke="#0f172a", sw=1.6)
        d.rect(xa + 6, -9, wb - 12, 68, fill="#bae6fd", stroke="#334155", sw=1.0)
        d.line(cx, -9, cx, 59, stroke="#ffffff", sw=2.4)
        d.text(cx, 92, blbl, size=8.0, weight="800", fill="#0369a1")

    d.rect(-340, -22, 340, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.rect(-304, 0, 304, 90, fill="#e2e8f0", opacity=0.45, stroke="#dc2626", sw=1.4, dash="6,4")
    # KLARGJØRING I MUR (IKKE ÅPNET NÅ!): stiplet 120×80 overdekning i U.13 øst (Y_plan=1210..1330 -> x=-164..-44, fremt. Stor #4)
    d.rect(-164, 8, 120, 68, fill="#fef3c7", opacity=0.55, stroke="#d97706", sw=1.5, dash="5,3")
    d.text(-104, 46, "Klargj. 120×80", size=7.2, weight="800", fill="#b45309")
    d.text(-152, 108, "Forberedt U.13 (+3,04 m • 0 lysgrav nå)", size=7.4, weight="800", fill="#dc2626")
    d.dim_h(-304, 0, 142, "3,04 m (2 søyler)", color="#059669", bold=True)
    d.dim_h(0, TOTAL_L, 142, "11,66 m (4 vindusakser + 3 like 120×80 kjellervinduer i 75 cm lysgraver)", bold=True)
    d.dim_h(TOTAL_L, TOTAL_L + NORTH_D, 142, "3,30 m ALT 4", color="#dc2626", bold=True)
    d.text(583, -1055, "FASADE ØST — NYTT TILTAK (3 VELUX • 4 VINDUSAKSER • 3 LYSGRAVER • M11 ØST)", size=19.2, weight="800", fill="#0f172a")
    d.text(583, -1024, "3 symm. Velux • 3 like 120×80 lysgraver (U.13 kun klargjort i mur!) • 6×3 m ALT 4 flat M11 (110/210) øst-inngang", size=11.3, weight="600", fill="#059669")


def draw_south_konsolidering(d: ElevDraw):
    """FASADE SØR — 8,66 m sørgavl + 2-etg tett vestfløy (ALT B) + sentrert 9,0 m² syd-veranda!"""
    d.rect(-420, -1020, 1460, 1020, fill="#f0f9ff", opacity=0.40)
    draw_terrain_lines(d, -420, 1040)

    # 2-STORY ENCLOSED WEST WING on LEFT (x = -300..0, Z = 0..610 seamless cladding!)
    d.rect(-WEST_D, -Z_EAVES, WEST_D, Z_EAVES, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(-WEST_D, -Z_EAVES, WEST_D, Z_EAVES - 40)
    d.rect(-WEST_D, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    # 1F Stue sør & 2F Hagestue sør: matched 120×140 4-pane '+' windows!
    draw_kors_win_12(d, -210, -270, 120, 140, single=False)
    draw_kors_win_12(d, -210, -550, 120, 140, single=False)
    d.text(-150, -95, "Stue sør", size=9.6, weight="700", fill="#64748b")
    d.text(-150, -376, "Hagestue 2F", size=9.6, weight="700", fill="#047857")
    # 32,7° cross-gable roof slope
    d.poly([(-WEST_D - 60, -595), (-WEST_D - 60, -Z_RIDGE_WING), (X_STOP, -Z_RIDGE_WING), (0, -595)],
           fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-Z_RIDGE_WING) + 24, -595, 28):
        d.line(-WEST_D - 56, ry, 0, ry, stroke="#334155", sw=0.9)
    d.text(-WEST_D / 2, -Z_RIDGE_WING - 18, "32,7° vestfløy (+7,63)", size=10.0, weight="700", fill="#0369a1")

    # Black 2-flue chimney
    d.rect(135, -905, 95, 195, fill="#1e293b", stroke="#0f172a", sw=2.4)
    d.line(182.5, -905, 182.5, -710, stroke="#475569", sw=1.0)
    d.rect(129, -911, 107, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(148, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.rect(189, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(136, -911, 136, -928, stroke="#0f172a", sw=1.8)
    d.line(229, -911, 229, -928, stroke="#0f172a", sw=1.8)
    d.rect(126, -933, 113, 6, fill="#0f172a", stroke="#334155", sw=1.3)

    # Main 8,66 m south gable
    d.poly([(0, 0), (W_MAIN, 0), (W_MAIN, -Z_EAVES), (433, -Z_RIDGE_MAIN), (0, -Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -Z_EAVES, W_MAIN, Z_EAVES - 40)
    d.rect(0, -40, W_MAIN, 40, fill="#64748b", stroke="#334155", sw=1.5)
    z_ov_m = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(-60, z_ov_m), (433, -Z_RIDGE_MAIN - 16), (W_MAIN + 60, z_ov_m),
            (W_MAIN + 46, z_ov_m + 12), (433, -Z_RIDGE_MAIN + 6), (-46, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2)

    # Strict 4-pane '+' windows & classic tapered south center axis: 1F M20×23 (200 cm) -> 2F M16×23 (160 cm, clears Sov 3!) -> Loft M12×11 (120 cm)!
    draw_kors_win_12(d, 85, -270, 120, 140, single=False)
    draw_french_door_12(d, 333, -270, 200, 230)
    draw_kors_win_12(d, 661, -270, 120, 140, single=False)
    draw_kors_win_12(d, 85, -550, 120, 140, single=False)
    draw_french_door_12(d, 353, -550, 160, 228)
    draw_kors_win_12(d, 661, -550, 120, 140, single=False)
    draw_kors_win_12(d, 373, -768, 120, 110, single=False)

    # Underground dashed marker on U.13 SE corner: prepared M11 (110×210) cellar door opening (X=700..810, 70 cm clear of Column Ø!)
    d.rect(700, 4, 110, 76, fill="#fef3c7", opacity=0.60, stroke="#d97706", sw=1.5, dash="5,3")
    d.text(755, 48, "Klargj. M11 SØ", size=7.2, weight="800", fill="#b45309")

    # Centered 11,9 m² South Veranda (3,90 × 3,04 m — 2 slim 14×14 cm white columns landing squarely on prepared +3,04 m south foundation!)
    d.rect(238, -320, 390, 22, fill="#ffffff", stroke="#1e293b", sw=2.0)
    d.rect(244, -298, 16, 276, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(606, -298, 16, 276, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, 238, 628, 320, 102)
    d.text(433, -570, "Syd-veranda 11,9 m² (3,90 × 3,04 m • 2 søyler på forberedt sør-grunnmur)", size=9.4, weight="800", fill="#047857")

    d.rect(-WEST_D, -22, WEST_D + W_MAIN, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.8)
    d.dim_h(-WEST_D, 0, 75, "3,00 m vest", color="#059669", bold=True)
    d.dim_h(0, W_MAIN, 75, "8,66 m (100 % symmetrisk sørgavl • 0 m syd-tilbygg)", bold=True)
    d.text(283, -1055, "FASADE SØR — NYTT TILTAK (ALT B • 1:100)", size=22, weight="800", fill="#0f172a")
    d.text(283, -1024, "Speilsymmetrisk sørgavl + 2-etg tett vestfløy (ALT B) • 4-ruts '+' korspost på alle vinduer og doble verandadører", size=11.5, weight="600", fill="#059669")


def draw_north_konsolidering(d: ElevDraw):
    """FASADE NORD — 5,95×2,10 m nord-overbygg m/ 1,5-ytterdør + 2-etg vestfløy + utkraget NV glassbalkong (0 søyler)!"""
    d.rect(-140, -1020, 1500, 1020, fill="#f0f9ff", opacity=0.40)
    draw_terrain_lines(d, -140, 1360)

    # 2-STORY ENCLOSED WEST WING on RIGHT (x_plot = 866..1166, Z = 0..610!)
    d.rect(W_MAIN, -Z_EAVES, WEST_D, Z_EAVES, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(W_MAIN, -Z_EAVES, WEST_D, Z_EAVES - 40)
    d.rect(W_MAIN, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    # 1F Stue nord window (120×140 '+')
    draw_kors_win_12(d, 956, -270, 120, 140, single=False)
    d.text(1016, -95, "Stue nord (120×140)", size=9.4, weight="700", fill="#047857")
    # 2F Hagestue nord: Balkongdør ('+' glass) out onto cantilevered NV glass balcony (3,00 m wide, 0 posts!)
    d.rect(968, -550, 96, 228, fill="#f8fafc", stroke="#1e293b", sw=1.6)
    d.rect(978, -540, 76, 148, fill="#dbeafe", stroke="#475569", sw=1.0)
    d.line(978, -490, 1054, -490, stroke="#ffffff", sw=2.8)
    d.line(1016, -540, 1016, -392, stroke="#ffffff", sw=2.8)
    d.rect(978, -382, 76, 50, fill="#ffffff", stroke="#94a3b8", sw=1.0)
    # CANTILEVERED NV SPILEBALKONG (full 3,00 m width of west wing, 0 posts! White picket railing matching South Veranda!)
    draw_glass_balcony_front(d, W_MAIN, W_MAIN + WEST_D, 320, 104)
    d.text(W_MAIN + WEST_D / 2.0, -438, "Fritthengende NV glassbalkong (3,00 m • 0 søyler)", size=8.6, weight="800", fill="#0284c7")
    # 32,7° cross-gable roof north slope
    d.poly([(W_MAIN - X_STOP, -Z_RIDGE_WING), (W_MAIN + WEST_D + 60, -Z_RIDGE_WING),
            (W_MAIN + WEST_D + 60, -595), (W_MAIN, -595)], fill="#1e293b", stroke="#0f172a", sw=2.2)
    for ry in range(int(-Z_RIDGE_WING) + 24, -595, 28):
        d.line(W_MAIN, ry, W_MAIN + WEST_D + 56, ry, stroke="#334155", sw=0.9)

    # Black 2-flue chimney behind north gable
    d.rect(636, -905, 95, 195, fill="#1e293b", stroke="#0f172a", sw=2.2)
    d.line(683.5, -905, 683.5, -710, stroke="#475569", sw=1.0)
    d.rect(630, -911, 107, 7, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(649, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.rect(690, -924, 28, 13, fill="#334155", stroke="#020617", sw=1.1)
    d.line(637, -911, 637, -928, stroke="#0f172a", sw=1.8)
    d.line(730, -911, 730, -928, stroke="#0f172a", sw=1.8)
    d.rect(627, -933, 113, 6, fill="#0f172a", stroke="#334155", sw=1.3)

    # Main 8,66 m NORTH GABLE
    d.poly([(0, 0), (W_MAIN, 0), (W_MAIN, -Z_EAVES), (433, -Z_RIDGE_MAIN), (0, -Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -Z_EAVES, W_MAIN, Z_EAVES - 40)
    d.rect(0, -40, W_MAIN, 40, fill="#64748b", stroke="#334155", sw=1.5)
    z_ov_m = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(-60, z_ov_m), (433, -Z_RIDGE_MAIN - 16), (W_MAIN + 60, z_ov_m),
            (W_MAIN + 46, z_ov_m + 12), (433, -Z_RIDGE_MAIN + 6), (-46, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2)

    # North gable windows (strict 1:2 on 60×140, 4-pane '+' on 120×140 and 120×110)
    draw_kors_win_12(d, 676, -270, 60, 140, single=True)
    d.text(706, -95, "Trapp", size=9.4, weight="700", fill="#64748b")
    draw_kors_win_12(d, 616, -550, 120, 140, single=False)
    d.text(676, -568, "Hall / Trapp 2.etg", size=9.6, weight="700", fill="#64748b")
    draw_kors_win_12(d, 373, -768, 120, 110, single=False)

    # UNIFIED 1-STORY NORTH OVERBYGG (5,95 × 2,10 m • 32,7° parallel gable • M14×23 1,5-ytterdør!)
    px_l, px_r = W_MAIN - PORCH_X2, W_MAIN - PORCH_X1  # 340..595
    nx_mid = px_r / 2.0

    # Clean flat terrain on east side (Z=0,00 — ZERO concrete pit / railing!)
    d.text(-68, 22, "Flatt Z=0,00!", size=8.0, weight="800", fill="#15803d")

    # Left 3,40 m: Enclosed Kjeller + Bod
    d.rect(0, -Z_NORTH_EAVES, px_l, Z_NORTH_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -Z_NORTH_EAVES, px_l, Z_NORTH_EAVES - 40)
    d.rect(0, -40, px_l, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    draw_kors_win_12(d, 110, -268, 120, 140, single=False)
    d.text(170, -72, "Kjeller + Bod (3,40 m)", size=9.4, weight="700", fill="#475569")

    # Right 2,60 m: Open portal w/ M11 (110 cm) main leaf EAST (swings east!) + 54 cm FULL-GLASS sidefelt WEST (on N→S sightline!)
    d.rect(px_l, -Z_NORTH_EAVES, px_r - px_l, Z_NORTH_EAVES - 22, fill="#e2e8f0", opacity=0.30)
    d.rect(356, -274, 176, 234, fill="#ffffff", stroke="#334155", sw=1.4)
    # East/left (x=362..472): M11 (110 cm) main leaf swinging east
    d.rect(362, -268, 110, 228, fill="#f8fafc", stroke="#1e293b", sw=1.6)
    d.rect(377, -252, 80, 98, fill="#dbeafe", stroke="#475569", sw=1.2)
    d.line(377, -218, 457, -218, stroke="#ffffff", sw=2.6)
    d.line(417, -252, 417, -154, stroke="#ffffff", sw=2.6)
    d.rect(377, -138, 80, 82, fill="none", stroke="#94a3b8", sw=1.2)
    # West/right (x=472..526): 54 cm FULL-HEIGHT GLASS sidefelt (full daylight & N→S sightline!)
    d.rect(472, -268, 54, 228, fill="#f8fafc", stroke="#1e293b", sw=1.5)
    d.rect(480, -252, 38, 198, fill="#dbeafe", stroke="#475569", sw=1.2)
    d.line(480, -218, 518, -218, stroke="#ffffff", sw=2.6)
    d.line(480, -154, 518, -154, stroke="#ffffff", sw=2.0)
    d.rect(px_l, -Z_NORTH_EAVES, 16, Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(px_r - 16, -Z_NORTH_EAVES, 16, Z_NORTH_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(px_l, -Z_NORTH_EAVES, px_r - px_l, 14, fill="#ffffff", stroke="#1e293b", sw=1.6)
    d.rect(px_l, -22, px_r - px_l, 22, fill="#94a3b8", stroke="#334155", sw=1.5)
    d.text((px_l + px_r) / 2, -280, "M11 (slår Ø) + 54 cm helglass V", size=8.2, weight="800", fill="#0369a1")

    # 32,7° parallel north gable
    ov_n = 20.0
    z_ov_n = -(Z_NORTH_EAVES - ov_n * T_NORTH)
    d.poly([(0, -Z_NORTH_EAVES), (nx_mid, -Z_NORTH_RIDGE), (px_r, -Z_NORTH_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=2.4)
    for sy in range(-314, int(-Z_NORTH_RIDGE) + 12, -24):
        frac = (-sy - Z_NORTH_EAVES) / (Z_NORTH_RIDGE - Z_NORTH_EAVES)
        hw = nx_mid * (1.0 - frac) - 10
        if hw > 16:
            d.line(nx_mid - hw, sy, nx_mid + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(-ov_n, z_ov_n), (nx_mid, -Z_NORTH_RIDGE - 13), (px_r + ov_n, z_ov_n),
            (px_r + ov_n - 9, z_ov_n + 9), (nx_mid, -Z_NORTH_RIDGE + 4), (-ov_n + 9, z_ov_n + 9)],
           fill="#1e293b", stroke="#0f172a", sw=1.9)
    d.text(nx_mid, -Z_NORTH_RIDGE - 22, "32,7° parallelt saltak (6,00 m • møne +5,13)", size=9.6, weight="700", fill="#ea580c")

    d.rect(W_MAIN, -22, WEST_D, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.dim_h(0, px_l, 75, "3,40 m (Groventré/kj.)", color="#ea580c", bold=True)
    d.dim_h(px_l, px_r, 75, "2,60 m (Portal+bislag)", color="#0369a1", bold=True)
    d.dim_h(px_r, W_MAIN, 75, "2,66 m fri", color="#047857", bold=True)
    d.dim_h(W_MAIN, W_MAIN + WEST_D, 75, "3,00 m vestfløy + NV balkong", color="#0284c7", bold=True)
    d.text(583, -1055, "FASADE NORD — NYTT TILTAK (ALT 4 6×3 m + NV GLASSBALKONG • 1:100)", size=20.0, weight="800", fill="#0f172a")
    d.text(583, -1024, "6,00×3,30 m utv. (~3,00 m innv.) ALT 4 nord-tilbygg (møne 5,13 m) • 1,5-ytterdør M15×23 (M11+40) • Utkraget NV glassbalkong (0 søyler)", size=11.3, weight="600", fill="#ea580c")


def main():
    W, H = 3160, 2180
    s = 0.72
    d_vest = ElevDraw(ox=280, oy=945, scale=s)
    d_ost = ElevDraw(ox=1830, oy=945, scale=s)
    d_sor = ElevDraw(ox=410, oy=1895, scale=s)
    d_nord = ElevDraw(ox=1830, oy=1895, scale=s)

    draw_west_konsolidering(d_vest)
    draw_east_konsolidering(d_ost)
    draw_south_konsolidering(d_sor)
    draw_north_konsolidering(d_nord)

    # Graphic 1:100 scale bar (5,0 m = 500 cm * 0.72 = 360 px)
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
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#059669"/>',
        f'<text x="58" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("BYGGESAKSTEGNING: FASADER (VEST, ØST, SØR, NORD) — NYTT TILTAK")}</text>',
        f'<text x="58" y="95" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • Heltrukken = nytt terreng • Stiplet = eksisterende terreng")}</text>',
        f'<line x1="1580" y1="145" x2="1580" y2="{H - 125}" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
        f'<line x1="48" y1="1095" x2="{W - 48}" y2="1095" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="10,8"/>',
    ]
    svg.extend(d_vest.els)
    svg.extend(d_ost.els)
    svg.extend(d_sor.els)
    svg.extend(d_nord.els)

    # Formal SAK10 title block at bottom
    svg.append(f'<rect x="58" y="{H - 108}" width="{W - 116}" height="82" fill="#ffffff" stroke="#0f172a" stroke-width="2" rx="6"/>')
    svg.append(f'<text x="82" y="{H - 74}" font-size="16" font-weight="800" fill="#0f172a">{esc("TITTELFELT (SAK10 § 5-4): Myrteveien 6 • Gnr 140 / Bnr 371 • Tønsberg kommune • Tegningsnr: A-201 Fasader Nytt")}</text>')
    svg.append(f'<text x="82" y="{H - 44}" font-size="14" font-weight="600" fill="#334155">{esc("NN2000-koter (Planert terreng C+26,4 m/ oppfylling rundt lysgraver): 1F C+26,8 • 2F C+29,6 • Gesims C+32,5 (6,1 m ≤ 8,0) • Vestfløy C+34,0 (7,6 m) • Hovedmøne C+35,3 (8,9 m ≤ 9,0) • Nord C+31,5")}</text>')
    svg.extend(scale_bar)
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "fasader_konsolidering_alle4.svg")
    out_png = os.path.join(OUT_DIR, "fasader_konsolidering_alle4.png")
    out_pdf = os.path.join(OUT_DIR, "byggesak_fasader_1_100.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Wrote {out_svg}, {out_png}, and {out_pdf}")


if __name__ == "__main__":
    main()
