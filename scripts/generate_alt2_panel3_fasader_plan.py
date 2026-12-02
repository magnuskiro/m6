#!/usr/bin/env python3
"""
Generate synchronized 1:50 floor plan + all 4 architectural facades for
Myrteveien 6 — ALTERNATIV 2 PANEL 3 (100% centered 3,63 | 4,40 | 3,63 m = 11,66 m, 0 m south ext):
  - Main house: exact original 11,66 x 8,66 m (0 m south extension -> ~1,2–1,5M kr saved + optimal tax!)
  - West cross-wing: 4,40 x 2,80 m centered at Y = 363..803 (WMID = 583), PARALLEL 32,7° saltak
    (ridge Z = 7,51 m = -1,37 m below main ridge, X_STOP = 220 cm -> south valley clears chimney by +40 cm 3D!)
  - Veranda door WEST ONLY centered in 1F cross-wing (132 cm) flanked by 100 cm windows; 3 aligned windows in 2F
  - North end: 2,50 m 1-story north extension (4,15 m enclosed 7,8 m² Vaskerom/Grovinngang off Grand Hall +
    stately 2,30 x 2,50 m covered entry portal w/ 156 cm outward-swinging grand door & symmetric sidelights!)
  - East facade: 4 clean vertical kors-sprosse axes + 3 BALANCED SKYLIGHTS on east loft +
    shifted external 12° east basement stair (1,43 m clear wall before Sov/Pult window!)

Outputs:
  1. assets/images/drawings/plan_alt2_symmetrisk_vest.svg
  2. assets/images/drawings/fasader_alt2_alle4.svg
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
from generate_fasader_alle4 import ElevDraw

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

TOTAL_L = 1166.0     # 3,44 + 4,78 + 3,44 m = 11,66 m (0 m sydutvidelse + 100 % gjenbruk av eksist. søndre grunnmur!)
FLANK = 344.0
WY1 = 344.0
WY2 = 822.0          # Eksisterende søndre tverrfløy-grunnmur beholdt (Y = 8,22 m) -> 4,78 m sentrert tverrfløy (WMID = 583)!
WMID = 583.0
CW = 478.0
WEST_D = 280.0
ND = 250.0           # 2,50 m north extension (7,8 m² Vaskerom + 2,30x2,50 m stately entry portal!)
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RIDGE_MAIN = Z_EAVES + 433.0 * T_MAIN    # 888.0 cm
Z_RIDGE_WING = Z_EAVES + (CW / 2.0) * T_MAIN  # 763.4 cm (-124,6 cm, parallelt 32,7°!)
X_STOP = CW / 2.0                          # 239.0 cm (exact 45° valleys in plan -> +33 cm plan / +25 cm 3D clear NORTH of chimney!)


# =============================================================================
# 1. FLOOR PLANS 1:50 (1. ETG & 2. ETG) -> plan_alt2_symmetrisk_vest.svg
# =============================================================================
def draw_outer_shell_alt2(pb: PlanBuilder, north_ext: bool = True):
    wd, wy1, wy2, tl, nd = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L), int(ND)
    if north_ext:
        outer_pts = [
            (0, 0), (451, 0), (451, -nd), (866, -nd),
            (866, tl), (0, tl), (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1),
        ]
        inner_pts = [
            (30, 30), (481, 30), (481, -nd + 30), (836, -nd + 30),
            (836, tl - 30), (30, tl - 30), (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
        ]
    else:
        outer_pts = [
            (0, 0), (866, 0), (866, tl), (0, tl),
            (0, wy2), (-wd, wy2), (-wd, wy1), (0, wy1),
        ]
        inner_pts = [
            (30, 30), (836, 30), (836, tl - 30), (30, tl - 30),
            (30, wy2 - 30), (-wd + 30, wy2 - 30), (-wd + 30, wy1 + 30), (30, wy1 + 30),
        ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=3)
    pb.poly(inner_pts, fill="#ffffff", stroke="#334155", sw=2)

    if north_ext:
        # Stately 2,30 x 2,50 m covered entry portal (X = 221..451, Y = -250..0)
        pb.rect(221, -nd, 230, nd, fill="#f1f5f9", stroke="#64748b", sw=2, dash="10,6", opacity=0.92)
        pb.rect(233, -nd - 65, 206, 65, fill="#cbd5e1", stroke="#475569", sw=1.6)
        pb.line(233, -nd - 33, 439, -nd - 33, stroke="#475569", sw=1.4)
        # Paved step-free path WESTWARD from portal (natural W->E slope), forking NORTH down to driveway + WEST to Trollheggveien (mailbox & waste)!
        # Main paved path west from portal (X=-320..221, Y=-195..-85 -> 1,10-1,20 m wide) + north sweep branch (X=-215..-105, Y=-305..-195)
        sti_pts = [
            (221, -85), (-320, -85), (-320, -195),
            (-215, -195), (-215, -300), (-105, -300),
            (-105, -195), (221, -195),
        ]
        pb.poly(sti_pts, fill="#e0f2fe", stroke="#0284c7", sw=1.8, opacity=0.72)
        # Subtle paving joint lines
        for gx in range(-280, 200, 60):
            pb.line(gx, -195, gx, -85, stroke="#7dd3fc", sw=1.0, opacity=0.7)
        for gy in range(-275, -200, 35):
            pb.line(-215, gy, -105, gy, stroke="#7dd3fc", sw=1.0, opacity=0.7)
        # Directional flow arrows (west to Trollheggveien & north down to driveway)
        pb.line(185, -140, -302, -140, stroke="#0369a1", sw=1.8, dash="6,4", opacity=0.85)
        pb.poly([(-314, -140), (-298, -147), (-298, -133)], fill="#0369a1", stroke="none")
        pb.line(-160, -140, -160, -284, stroke="#0369a1", sw=1.8, dash="6,4", opacity=0.85)
        pb.poly([(-160, -296), (-167, -280), (-153, -280)], fill="#0369a1", stroke="none")
        pb.text(42, -152, "Belagt trinnfri sti vestover", size=11, weight="700", fill="#0369a1")
        pb.text(42, -124, "(følger naturlig terreng V → Ø)", size=9.5, weight="600", fill="#0369a1")
        pb.text(-160, -310, "Nordover ned til innkjøring (slak helling)", size=10, weight="700", fill="#0369a1")
        pb.text(-248, -66, "← Vestover til Trollheggveien (postkasse & søppel)", size=10, weight="700", fill="#0369a1")
        # 1,50 m turning circle (Ø 150 cm) inside covered entry portal!
        px_c, py_c = pb.p(336, -135)
        pb.add(f'<circle cx="{px_c:.1f}" cy="{py_c:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="7,5" opacity="0.75"/>')
        pb.text(336, -131, "Ø 1,50 m snusirkel", size=10.5, weight="700", fill="#6d28d9")
        pb.rect(221, -nd, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.rect(433, -nd, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2)
        pb.text(336, -nd + 28, "Herskapelig portal", size=13.5, weight="700", fill="#059669")
        pb.text(336, -nd + 46, "2,30 × 2,50 m (under tak)", size=11.5, weight="600", fill="#475569")
        pb.line(451, 0, 866, 0, stroke="#ea580c", sw=2.6, dash="12,8")
    else:
        pb.rect(221, -nd, 645, nd, fill="#f1f5f9", stroke="#94a3b8", sw=2, dash="10,6", opacity=0.55)
        pb.line(543.5, -nd, 543.5, 0, stroke="#94a3b8", sw=1.6, dash="8,6")
        pb.text(543.5, -nd / 2 + 5, "32,7° parallelt saltak over 1-etg nord-tilbygg + 2,30 m portal", size=14.5, weight="600", fill="#64748b")

    # Orange dashed reference showing old 2,28 x 4,07 m west bump-out (south wall Y=822 REUSED 100%!)
    ex_pts = [(0, 415), (-228, 415), (-228, 822), (0, 822)]
    d = "M " + " L ".join(f"{pb.ox + x:.1f} {pb.oy + y:.1f}" for x, y in ex_pts)
    pb.path(d, stroke="#ea580c", sw=2.6, dash="12,8", opacity=0.78)
    if north_ext:
        pb.text(-136, 845, "Eksist. sør-grunnmur (Y=8,22) gjenbrukt!", size=10.5, weight="800", fill="#c2410c")


def draw_terraces_alt2(pb: PlanBuilder):
    wd, wy1, wy2, tl = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L)
    # Neat slate landing outside centered west veranda door (Y = 505..661)
    pb.rect(-wd - 85, 502, 85, 162, fill="#cbd5e1", stroke="#475569", sw=1.8, opacity=0.82)
    pb.text(-wd - 42, 583, "Skifer", size=11, weight="700", fill="#334155", rotate=-90)

    # 4,00 m L-shaped south/SW slate terrace wrapping 3,63 m around SW corner to cross-wing
    pts = [(-wd, wy2), (0, wy2), (0, tl), (866, tl), (866, tl + 400), (-wd, tl + 400)]
    pb.poly(pts, fill="#cbd5e1", stroke="#475569", sw=2.4, opacity=0.72)
    for gx in range(-wd + 80, 866, 80):
        y_top = wy2 if gx < 0 else tl
        pb.line(gx, y_top, gx, tl + 400, stroke="#94a3b8", sw=1.0, opacity=0.55)
    for gy in range(wy2 + 80, tl + 400, 80):
        x_right = 0 if gy < tl else 866
        pb.line(-wd, gy, x_right, gy, stroke="#94a3b8", sw=1.0, opacity=0.55)
    pb.rect(243, tl, 380, 215, fill="none", stroke="#64748b", sw=1.8, dash="10,7")
    pb.rect(248, tl + 198, 14, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.rect(604, tl + 198, 14, 14, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.text(433, tl + 185, "Overbygd balkong 2.etg (2 søyler)", size=12, weight="700", fill="#475569")
    pb.text(-wd / 2, (wy2 + tl) / 2 - 8, "Lun SV-krok", size=13, weight="700", fill="#334155")
    pb.text(-wd / 2, (wy2 + tl) / 2 + 10, "(2,80 × 3,44 m)", size=11, weight="600", fill="#475569")
    pb.text(433, tl + 286, "SKIFERTERRASSE SØR — 4,00 m dyp (i plan m/ 1.etg)", size=15.5, weight="800", fill="#334155")
    pb.text(433, tl + 308, "(HC-terskel ≤ 2,5 cm + drensrist • går 3,44 m rundt SV-hjørnet til eksist. tverrfløy-mur!)", size=12, weight="600", fill="#475569")


def draw_wide_u_stair_with_wardrobe(pb: PlanBuilder, x=36, y=36, w=214, h=295, floor=1):
    """Expanded 2,14 x 2,95 m U-stair (90 cm flights, 16 straight treads, 0 winders)
    wrapping around a full-height built-in Garderobeskap (105 x 115 cm) in the center core!"""
    fl = 90          # 90 cm clear flight & west landing width
    y_c1 = y + fl    # 126 (north edge of center core)
    y_c2 = y + h - fl  # 241 (south edge of center core -> 115 cm tall!)
    x_c1 = x + fl    # 126 (west edge of center core -> 124 cm deep!)

    # Stair tread background (C-shape around center core)
    pb.rect(x, y, w, h, fill="#e2e8f0", stroke="#64748b", sw=2.0)

    # North flight: 5 straight treads (X = 126..250, Y = 36..126)
    n_steps = 5
    sw_x = (w - fl) / n_steps
    for i in range(n_steps):
        sx = x_c1 + i * sw_x
        pb.line(sx, y, sx, y_c1, stroke="#64748b", sw=1.4)
        pb.line(sx, y_c2, sx, y + h, stroke="#64748b", sw=1.4)

    # West middle flight between NW & SW 90x90 landings: 4 straight treads (Y = 126..241)
    m_steps = 4
    sw_y = (y_c2 - y_c1) / m_steps
    for i in range(m_steps + 1):
        sy = y_c1 + i * sw_y
        pb.line(x, sy, x_c1, sy, stroke="#64748b", sw=1.4)

    # Direction arrow (UP): NE -> west -> south along west window -> east to SE
    ax1, ay1 = pb.p(x + w - 14, y + fl * 0.5)
    ax2, ay2 = pb.p(x + fl * 0.5, y + fl * 0.5)
    ax3, ay3 = pb.p(x + fl * 0.5, y + h - fl * 0.5)
    ax4, ay4 = pb.p(x + w - 16, y + h - fl * 0.5)
    pb.path(f"M {ax1:.1f} {ay1:.1f} L {ax2:.1f} {ay2:.1f} L {ax3:.1f} {ay3:.1f} L {ax4:.1f} {ay4:.1f}", stroke="#334155", sw=2.4)
    pb.path(f"M {ax4 - 11:.1f} {ay4 - 9:.1f} L {ax4:.1f} {ay4:.1f} L {ax4 - 11:.1f} {ay4 + 9:.1f}", stroke="#334155", sw=2.4)

    if floor == 1:
        # Diagonal break line on rising south flight showing basement stair door underneath
        pb.line(x_c1 + 22, y + h, x + w - 26, y_c2, stroke="#0f172a", sw=2.2, dash="5,4")
        pb.text(x + w - 48, y + 22, "OPP 2.etg", size=11, weight="700", fill="#0369a1")
        pb.text(x + w - 52, y + h - 12, "NED KJELLER", size=10, weight="800", fill="#b45309")

    # CENTER CORE: Full-height built-in Garderobeskap (X = 126..250, Y = 126..241) opening into Hall!
    pb.rect(x_c1, y_c1, w - fl, y_c2 - y_c1, fill="#ffffff", stroke="#334155", sw=2.6)
    pb.rect(x_c1 + 6, y_c1 + 6, w - fl - 10, y_c2 - y_c1 - 12, fill="#f0fdf4", stroke="#059669", sw=1.4)
    # Divider showing 60 cm front wardrobe (rod + doors to Hall) + 55 cm deep back storage/tek
    pb.line(x_c1 + 58, y_c1 + 6, x_c1 + 58, y_c2 - 6, stroke="#94a3b8", sw=1.2, dash="4,3")
    # Hanging rod indicator in front wardrobe
    pb.line(x + w - 34, y_c1 + 14, x + w - 34, y_c2 - 14, stroke="#64748b", sw=1.3, dash="6,4")
    # Double wardrobe doors opening east into Hall (in 1.etg placed south of Y=150 2-mannsbolig split!)
    door_y1 = y_c1 + 30 if floor == 1 else y_c1 + 10
    pb.line(x + w, door_y1, x + w, y_c2 - 8, stroke="#059669", sw=2.8)
    label_top = "Garderobe-" if floor == 1 else "Garderobe /"
    label_bot = "skap (midt)" if floor == 1 else "Kott (midt)"
    pb.text(x_c1 + (w - fl) / 2, (y_c1 + y_c2) / 2 - 10, label_top, size=11, weight="800", fill="#047857")
    pb.text(x_c1 + (w - fl) / 2, (y_c1 + y_c2) / 2 + 5, label_bot, size=11, weight="800", fill="#047857")
    pb.text(x_c1 + (w - fl) / 2, (y_c1 + y_c2) / 2 + 20, "1,05 × 1,20 m", size=9.5, weight="600", fill="#475569")

    # Compact stair label pill on west landing
    pb.rect(x + 8, (y_c1 + y_c2) / 2 - 22, 74, 44, fill="#ffffff", stroke="#cbd5e1", sw=1.2, rx=5, opacity=0.94)
    pb.text(x + 45, (y_c1 + y_c2) / 2 - 4, "Trapp", size=12, weight="800", fill="#0f172a")
    pb.text(x + 45, (y_c1 + y_c2) / 2 + 11, "5,2 m²", size=10.5, weight="600", fill="#475569")


def build_alt2_floor1(pb: PlanBuilder):
    wd, wy1, wy2, tl, nd = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L), int(ND)
    ni = nd - 30  # 220 cm interior depth
    draw_terraces_alt2(pb)
    draw_outer_shell_alt2(pb, north_ext=True)

    # External Alt 2 covered east basement stair (shifted 1,35 m north: Y = -75..+290, X = 866..981 -> 1,43 m clear before Sov window!)
    pb.rect(866, -75, 115, 365, fill="#e2e8f0", stroke="#334155", sw=2.0)
    for sy in range(-50, 225, 25):
        pb.line(872, sy, 975, sy, stroke="#64748b", sw=1.3)
    pb.rect(866, 0, 125, 292, fill="none", stroke="#059669", sw=2.0, dash="8,5")
    pb.text(924, 145, "Kjellertrapp (12° tak)", size=12, weight="700", fill="#047857", rotate=-90)
    pb.text(924, -42, "3 åpne", size=10, weight="700", fill="#475569")

    # --- ZONE TINTS (ALIGNED TO EXISTING 1946 LOAD-BEARING WALLS: X=464, Y=423, Y=775!) ---
    # 4,15 x 2,50 m enclosed north extension = FULL 7,8 m² Vaskerom / Grovinngang right off Hall & Bad!
    pb.rect(481, -ni, 355, ni, fill="#ecfdf5", opacity=0.92)
    pb.rect(580, 30, 256, 393, fill="#eff6ff", opacity=0.85)     # Bad 1. etg (9,7 m² — rent rektangel på eksist. bærevegg Y=423!)
    pb.rect(464, 288, 116, 135, fill="#eff6ff", opacity=0.88)    # WC (1,5 m² — 100 % i flukt m/ X=464, X=580 og Y=423!)
    pb.rect(464, 423, 372, 352, fill="#f0fdf4", opacity=0.72)    # Sov / Kontor (12,4 m² — eksakt mellom bærevegg Y=423 & pipe Y=775!)
    pb.rect(464, 775, 372, 361, fill="#fef3c7", opacity=0.58)    # Kjøkken (13,0 m²)

    # Grand Hall (X=256..580 in Y=30..288, X=256..464 in Y=288..423) -> ~11,2 m²
    pb.rect(256, 30, 324, 258, fill="#f8fafc", opacity=0.92)
    pb.rect(256, 288, 208, 135, fill="#f8fafc", opacity=0.92)

    # Social zones: Stue (~23,3 m² net, 4,78 x 2,80 m wing!) + Spisestue (~12,8 m²)
    pb.rect(-wd + 30, 344, (wd - 30) + 308, 401, fill="#fffbeb", opacity=0.85)
    pb.rect(-wd + 30, 745, (wd - 30) + 30, 47, fill="#fffbeb", opacity=0.85)
    pb.rect(308, 423, 120, 352, fill="#f1f5f9", opacity=0.92)
    pb.line(308, 423, 308, 775, stroke="#94a3b8", sw=2.0, dash="6,6")
    pb.text(368, 599, "Gangpassasje 120 cm", size=13, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 745, 428, 391, fill="#fefce8", opacity=0.75)     # Spisestue (~12,8 m²)
    pb.rect(-wd + 34, 348, (wd - 34) + 130, 440, fill="none", stroke="#059669", sw=3.0, dash="12,8")
    pb.rect(134, 348, 170, 368, fill="none", stroke="#059669", sw=2.2, dash="8,6")

    # --- INTERIOR WALLS (RYDDIG BÆREVEGGSGRID: X=464, X=580, Y=423, Y=775 — NULL HAKK!) ---
    pb.wall_h(451, 836, 15, 30, fill="#334155")
    pb.wall_v(256, 30, 344, 12)
    pb.wall_h(30, 256, 338, 14)   # TV wall aligned with 3,44 m north flank (full 3,00 m wide U-stair!)

    pb.wall_v(580, 30, 423, 12)   # Bad west wall — ONE straight line from north wall to Y=423!
    pb.wall_v(464, 288, 775, 14)  # Existing N-S load-bearing wall — straight through WC & Sov!
    pb.wall_h(464, 580, 288, 12)  # WC north wall (clean square flush with X=464 & X=580)
    pb.wall_h(464, 836, 423, 14)  # Existing E-W load-bearing wall #1 (4,23 m!) — straight across WC, Bad & Sov!
    pb.wall_h(464, 836, 775, 14)  # Existing E-W load-bearing wall #2 (aligned w/ chimney south face!)

    # Subtle structural bearing-line reference + PREPARED 2-MANNSBOLIG HORIZONTAL SPLIT (1.etg vs OPP 2.etg!)
    # Today: completely open grand Hall. Later: add 1,20 m wall at X=464 (Y=30..150) + 2,08 m wall w/ M10 EI60 door at Y=150!
    pb.rect(256, 30, 208, 120, fill="#fff7ed", opacity=0.45)
    pb.line(464, 30, 464, 150, stroke="#ea580c", sw=2.4, dash="7,5")
    pb.line(256, 150, 315, 150, stroke="#ea580c", sw=2.4, dash="7,5")
    pb.line(405, 150, 464, 150, stroke="#ea580c", sw=2.4, dash="7,5")
    # Dashed prepared M10 (90 cm) EI60 apartment entry door at Y=150 (X=315..405, swings inward south into 1.etg!)
    pb.line(315, 150, 315, 232, stroke="#ea580c", sw=1.8, dash="5,4")
    px_d1, py_d1 = pb.p(315, 232)
    px_d2, py_d2 = pb.p(405, 150)
    pb.path(f"M {px_d1:.1f} {py_d1:.1f} A 85 85 0 0 0 {px_d2:.1f} {py_d2:.1f}", stroke="#ea580c", sw=1.5, dash="5,4")
    pb.text(360, 88, "Felles sluse (2-mannsbolig)", size=10, weight="800", fill="#c2410c")
    pb.text(360, 103, "→ OPP 2.etg / dør 1.etg", size=9.5, weight="600", fill="#c2410c")
    pb.text(360, 143, "Klargjort EI60 delevegg + M10", size=9, weight="700", fill="#c2410c")
    pb.line(170, 338, 170, 720, stroke="#94a3b8", sw=2.4, dash="8,8")
    pb.line(230, 775, 464, 775, stroke="#94a3b8", sw=2.4, dash="8,8")

    # --- DOORS (1. ETG LIVSLØPSSTANDARD: M10 >= 90 cm lysåpning + HC-terskler <= 2,5 cm!) ---
    # 1. Stately 156 x 210 cm outward-swinging grand entry door w/ sidelights on main north wall (HC-terskel <= 2,5 cm!)
    pb.rect(266, 0, 156, 30, fill="#ffffff", stroke="#0f172a", sw=2)
    pb.rect(268, 8, 24, 14, fill="#bae6fd", stroke="#334155", sw=1.3)
    pb.rect(396, 8, 24, 14, fill="#bae6fd", stroke="#334155", sw=1.3)
    pb.door(294, 15, 98, "h_right_up", wall_t=30)
    pb.text(344, 48, "156/210 • HC ≤2,5 cm", size=10.5, weight="700", fill="#059669")

    # 2. Direct internal M10 (90 cm) door from Grand Hall into 7,8 m² Vaskerom/Grovinngang
    pb.door(480, 15, 90, "h_right_up", wall_t=30)
    pb.text(525, -16, "M10", size=10, weight="800", fill="#6d28d9")
    # 3. Wide U-stair openings: OPP 2.etg (north Y=36..126 -> inside Felles sluse!), built-in center wardrobe (Y=156..236 -> private 1.etg!), NED KJELLER (Y=246..326 -> private 1.etg!)
    pb.rect(249, 36, 14, 90, fill="#ffffff")
    pb.rect(249, 156, 14, 80, fill="#f0fdf4")
    pb.door(256, 246, 80, "v_down_right", wall_t=12)
    # 4. Bad 1.etg M10 (90 cm) door (X=580, south of Y=150 split -> private 1.etg!), WC door (X=464), Sov/Kontor M10 (90 cm) door on WEST wall (X=464, direct to hallway!)
    pb.door(580, 158, 90, "v_down_right", wall_t=12)
    pb.text(562, 208, "M10", size=10, weight="800", fill="#6d28d9")
    pb.door(464, 315, 74, "v_down_left", wall_t=12)
    pb.door(464, 438, 90, "v_down_right", wall_t=14)
    pb.text(446, 488, "M10", size=10, weight="800", fill="#6d28d9")

    # 5. Veranda doors w/ HC-terskel <= 2,5 cm: WEST centered (Y=517..649), SOUTH centered (X=353..513)
    pb.rect(-wd, 517, 30, 132, fill="#ffffff", stroke="#334155", sw=2)
    pb.line(-wd + 15, 517, -wd + 15, 649, stroke="#0284c7", sw=3)
    pb.line(-wd, 517, -wd - 64, 517, stroke="#334155", sw=2.6)
    pb.line(-wd, 649, -wd - 64, 649, stroke="#334155", sw=2.6)
    px_w, py_w1 = pb.p(-wd, 517)
    _, py_w2 = pb.p(-wd, 649)
    pb.path(f"M {px_w - 64:.1f} {py_w1:.1f} A 64 64 0 0 0 {px_w:.1f} {py_w1 + 64:.1f}", stroke="#64748b", sw=1.6, dash="5,4")
    pb.path(f"M {px_w - 64:.1f} {py_w2:.1f} A 64 64 0 0 1 {px_w:.1f} {py_w2 - 64:.1f}", stroke="#64748b", sw=1.6, dash="5,4")
    pb.text(-wd - 46, 486, "HC ≤2,5", size=9.5, weight="700", fill="#6d28d9")
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=True)
    pb.text(433, tl - 36, "HC-terskel ≤ 2,5 cm", size=10, weight="700", fill="#6d28d9")

    # --- WINDOWS (100% SYNCED WITH ALL 4 FACADES!) ---
    pb.window_h(128, 190, 15, 30)
    pb.window_h(519, 651, -nd + 15, 30)
    pb.window_h(736, 808, -nd + 15, 30)
    # West facade (100% mirrored 3,44 m flanks + 4,78 m cross-wing flanking 115 cm windows + symmetric N/S wing windows)
    pb.window_v(15, 107, 237, 30)          # Trapp vest (100% speilet m/ 3,44 m sørflanke!)
    pb.window_v(-wd + 15, 380, 495, 30)    # Tverrfløy vest nord (115 cm)
    pb.window_v(-wd + 15, 671, 786, 30)    # Tverrfløy vest sør (115 cm)
    pb.window_h(-205, -75, wy1 + 15, 30)   # Tverrfløy nord (vindu — kun verandadør vest!)
    pb.window_h(-205, -75, wy2 - 15, 30)   # Tverrfløy sør (eksist. sør-grunnmur Y=8,22!)
    pb.window_v(15, 929, 1059, 30)         # Spisestue vest (100% speilet i 3,44 m sørflanke!)
    # South gable flanking windows
    pb.window_h(105, 235, tl - 15, 30)
    pb.window_h(631, 761, tl - 15, 30)
    # East facade — 4 exact axes (Y = 220, 495, 710, 990)
    for cy_e in [220, 495, 710, 990]:
        pb.window_v(851, cy_e - 62, cy_e + 62, 30)

    # --- FIXTURES & FURNITURE ---
    draw_wide_u_stair_with_wardrobe(pb, 36, 36, 214, 295, floor=1)
    # Vaskerom / Grovinngang (7,8 m²) in north extension!
    pb.washer_dryer(700, -210, count=2, vertical=False)
    pb.wardrobe(492, -210, 175, 52, "Benk / Skap")
    pb.wardrobe(774, -120, 54, 110, "Skap")
    pb.room_label(648, -110, "Vaskerom / Grovinng.", "7,8 m²", "(rett ved Bad & Hall)")

    # Private 1.etg hallway Bokhylle south of Sov M10 door (keeps X=464..580 corridor 100% open to Vaskerom & Bad!)
    pb.wardrobe(428, 540, 30, 225, "Bokhylle 30 cm")

    # Bad 1. etg (9,7 m² rent rektangel på eksist. bærevegg Y=423 — trinnfri 100x100 dusj + Ø 1,50 m snusirkel!)
    pb.rect(592, 40, 100, 100, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(592, 40, 692, 140, stroke="#60a5fa", sw=1.2)
    pb.line(692, 40, 592, 140, stroke="#60a5fa", sw=1.2)
    pb.text(642, 134, "Trinnfri dusj", size=9.5, weight="700", fill="#0369a1")
    pb.rect(752, 46, 76, 175, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=16)
    pb.rect(594, 344, 46, 58, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(658, 364, 168, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(682, 372, 44, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=6)
    pb.rect(758, 372, 44, 32, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=6)
    px_b, py_b = pb.p(686, 250)
    pb.add(f'<circle cx="{px_b:.1f}" cy="{py_b:.1f}" r="75" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="6,5" opacity="0.72"/>')
    pb.text(686, 232, "Ø 1,50 m", size=10, weight="700", fill="#6d28d9")

    # WC (1,5 m² — 100 % i flukt m/ X=464, X=580 og bærevegg Y=423; rygg-mot-rygg rør m/ Bad!)
    pb.rect(512, 366, 44, 48, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.rect(544, 298, 28, 38, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)

    # Sov / Kontor 1. etg (12,4 m² — eksakt mellom eksist. bærevegger Y=423 & Y=775; M10-dør rett ut til gang!)
    pb.rect(655, 436, 155, 52, fill="#ffffff", stroke="#64748b", sw=1.8, rx=3)
    pb.text(732, 467, "Skrivepult", size=12.5, weight="600", fill="#475569")
    pb.double_bed(618, 558, w=200, h=176, head="right")
    pb.wardrobe(474, 542, 58, 220, "Skyvedørskap")

    # Kjøkken (13,0 m² — Y=775..1136)
    pb.rect(474, 785, 352, 56, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.text(650, 818, "Høyskapvegg (kjøl / frys / ovn)", size=13, weight="600", fill="#475569")
    pb.rect(766, 843, 62, 280, fill="#ffffff", stroke="#64748b", sw=1.8)
    pb.rect(778, 905, 40, 62, fill="#e0f2fe", stroke="#0284c7", sw=1.4, rx=4)
    pb.rect(776, 1028, 44, 66, fill="#1e293b", stroke="#0f172a", sw=1.5, rx=3)
    pb.rect(558, 905, 104, 185, fill="#ffffff", stroke="#334155", sw=2.2, rx=4)
    pb.text(610, 996, "Kjøkkenøy", size=14, weight="700", fill="#334155")
    pb.text(610, 1014, "2,0 × 1,0 m", size=11, weight="600", fill="#64748b")

    # Stue & Spisestue furniture (fireplace on NORTH of chimney -> full 360° walk-around + spacious west sofa lounge!)
    pb.tv_bench(-40, 349, 190, 40)
    # 2 armchairs in NW lounge facing fireplace & sofa (keeping Y=517..649 wide open out west veranda door!)
    pb.armchair(-232, 412, 76, 76)
    pb.armchair(-132, 412, 76, 76)
    pb.armchair(22, 448, 74, 74)
    # Spacious 3-seater sofa along south wing facing TV (north) & fireplace (east), with 145 cm walk-around west of chimney!
    pb.rect(-232, 696, 215, 82, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
    pb.rect(-232, 756, 215, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
    pb.coffee_table(-182, 626, 112, 52)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="north_insert")
    pb.dining_table(195, 955, 210, 92, seats=8)

    # Exact 3D parallel 32,7° RIDGE & SOUTH VALLEY overlay (+33 cm plan / +25 cm 3D clear NORTH of chimney!)
    pb.line(-wd, WMID, X_STOP, WMID, stroke="#059669", sw=2.2, dash="8,5", opacity=0.75)
    pb.line(0, wy1, X_STOP, WMID, stroke="#0284c7", sw=1.8, dash="6,6", opacity=0.6)
    pb.line(0, wy2, X_STOP, WMID, stroke="#0284c7", sw=2.0, dash="6,6", opacity=0.75)
    pb.text(72, 570, "Møne 32,7° (-1,25 m)", size=10.5, weight="800", fill="#047857")
    pb.text(165, 835, "Kilrenne +33 cm plan (+25 cm 3D) klar!", size=10, weight="800", fill="#0284c7")
    # Walk-around flow callout west of chimney
    pb.text(74, 756, "135 cm fri", size=9.5, weight="700", fill="#047857")
    pb.text(74, 770, "rundgang", size=9.5, weight="700", fill="#047857")

    # Room labels (Trapp + center wardrobe already labeled inside draw_wide_u_stair_with_wardrobe!)
    pb.room_label(392, 232, "Hall / Gard.", "11,2 m²", "(privat 1.etg)")
    pb.text(522, 108, "Privat gang", size=9.5, weight="700", fill="#047857", rotate=-90)
    pb.room_label(505, 326, "WC", "1,5 m²")
    pb.room_label(708, 272, "Bad", "9,7 m²")
    pb.room_label(648, 526, "Sov / Kontor", "12,4 m²")
    pb.room_label(610, 875, "Kjøkken", "13,0 m²")
    pb.text(610, 442, "Bærevegg 4,23 m", size=9.5, weight="700", fill="#475569")
    pb.text(-115, 540, "STUE ~23,3 m²", size=19, weight="800", fill="#059669")
    pb.text(-115, 560, "(netto ekskl. bokhylle + gang)", size=11.5, weight="700", fill="#047857")
    pb.text(225, 885, "SPISESTUE ~12,8 m²", size=17, weight="800", fill="#854d0e")

    # Dimensions
    pb.dim_h(0, 866, -360, "8,66 m (eksist. hovedbredde)", bold=True)
    pb.dim_h(-wd, 0, -360, "2,80 m vest", color="#059669", bold=True)
    pb.dim_h(221, 451, -325, "2,30 m portal", color="#059669", bold=True)
    pb.dim_h(451, 866, -325, "4,15 m (7,8 m² Vaskerom)", color="#ea580c", bold=True)
    pb.dim_v(1040, -nd, 0, "2,50 m nord", color="#ea580c", bold=True, text_offset=26)
    pb.dim_v(1040, 0, tl, "11,66 m (0 m sydutvidelse!)", bold=True, text_offset=26)
    pb.dim_v(-wd - 95, 0, wy1, "3,44 m (speilet nord)", color="#059669", bold=True)
    pb.dim_v(-wd - 95, wy1, wy2, "4,78 m (sentrert • eksist. sør!)", color="#0f172a", bold=True)
    pb.dim_v(-wd - 95, wy2, tl, "3,44 m (eksist. grunnmur!)", color="#c2410c", bold=True)


def build_alt2_floor2(pb: PlanBuilder):
    wd, wy1, wy2, tl, nd = int(WEST_D), int(WY1), int(WY2), int(TOTAL_L), int(ND)
    draw_outer_shell_alt2(pb, north_ext=False)

    # Social & room tints
    pb.rect(-wd + 30, 344, (wd - 30) + 338, 401, fill="#fffbeb", opacity=0.85)
    pb.rect(-wd + 30, 745, (wd - 30) + 30, 47, fill="#fffbeb", opacity=0.85)
    pb.rect(338, 363, 120, 440, fill="#f1f5f9", opacity=0.92)
    pb.line(338, 363, 338, 803, stroke="#94a3b8", sw=2.0, dash="6,6")
    pb.text(398, 583, "Gangpassasje 120 cm", size=13, weight="700", fill="#64748b", rotate=-90)
    pb.rect(30, 745, 428, 391, fill="#fefce8", opacity=0.75)
    pb.rect(-wd + 34, 348, (wd - 34) + 130, 440, fill="none", stroke="#059669", sw=3.0, dash="12,8")
    pb.rect(134, 348, 200, 368, fill="none", stroke="#059669", sw=2.2, dash="8,6")

    pb.rect(256, 30, 208, 314, fill="#f8fafc", opacity=0.92)     # Hall 2. etg (6,5 m² — 2-mannsbolig, flukter m/ TV-vegg Y=344!)

    # East side 2. etg: aligned cleanly over existing E-W load-bearing wall Y=423!
    pb.rect(464, 30, 372, 393, fill="#f0fdf4", opacity=0.78)     # Hovedsoverom (14,2 m² — rett over bærevegg Y=423!)
    pb.rect(464, 423, 372, 182, fill="#eff6ff", opacity=0.88)    # Bad 2.etg (6,6 m²)
    pb.rect(464, 605, 372, 240, fill="#f0fdf4", opacity=0.74)    # Soverom 2 (8,8 m²)
    pb.rect(464, 845, 372, 291, fill="#fef3c7", opacity=0.62)    # Soverom 3 / Kjøkken-opsjon (10,5 m²)

    # Walls
    pb.wall_v(256, 30, 344, 12)
    pb.wall_h(30, 256, 338, 14)
    pb.wall_h(256, 464, 338, 12)   # 2-mannsbolig skillevegg flukter rett med TV-vegg!
    pb.wall_v(464, 30, tl - 30, 14)
    pb.wall_h(464, 836, 423, 14)   # Rett over eksist. bærevegg Y=423!
    pb.wall_h(464, 836, 605, 12)
    pb.wall_h(464, 836, 845, 12)

    pb.line(170, 338, 170, 720, stroke="#94a3b8", sw=2.4, dash="8,8")
    pb.line(230, 775, 464, 775, stroke="#94a3b8", sw=2.4, dash="8,8")

    # Doors (2. etg: built-in wardrobe in stair core Y=132..235 + stair arrival door Y=246..328 + 2-mannsbolig door Y=338)
    pb.rect(249, 132, 14, 103, fill="#f0fdf4")
    pb.door(256, 246, 82, "v_down_right", wall_t=12)
    pb.door(310, 338, 90, "h_right_down", wall_t=12)
    pb.door(464, 170, 82, "v_down_right", wall_t=12)
    pb.door(464, 470, 80, "v_down_right", wall_t=12)
    pb.door(464, 650, 82, "v_down_right", wall_t=12)
    pb.door(464, 886, 82, "v_down_right", wall_t=12)

    # Windows (100% synced!)
    pb.window_h(128, 252, 15, 30)
    pb.window_v(15, 107, 237, 30)
    pb.window_v(-wd + 15, 380, 495, 30)
    pb.window_v(-wd + 15, 517, 649, 30)
    pb.window_v(-wd + 15, 671, 786, 30)
    pb.window_h(-205, -75, wy1 + 15, 30)
    pb.window_h(-205, -75, wy2 - 15, 30)
    pb.window_v(15, 929, 1059, 30)
    pb.window_h(105, 235, tl - 15, 30)
    pb.double_terrace_door_h(433, tl - 15, 160, wall_t=30, swing_down=False)
    pb.window_h(631, 761, tl - 15, 30)
    # East 4 axes (Y = 220, 495 [62 cm narrow Bad 2.etg: 495..557], 710, 990)
    pb.window_v(851, 220 - 62, 220 + 62, 30)
    pb.window_v(851, 495, 495 + 62, 30)
    pb.window_v(851, 710 - 62, 710 + 62, 30)
    pb.window_v(851, 990 - 62, 990 + 62, 30)

    # 3,80 x 2,15 m south balcony (glass railing)
    pb.rect(243, tl, 380, 215, fill="#fef3c7", stroke="#334155", sw=2.6, opacity=0.72)
    for bx in range(263, 623, 20):
        pb.line(bx, tl + 2, bx, tl + 213, stroke="#d97706", sw=0.8, opacity=0.45)
    pb.rect(247, tl + 4, 372, 207, fill="none", stroke="#0284c7", sw=1.6, dash="6,4")
    pb.rect(248, tl + 196, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(604, tl + 196, 14, 14, fill="#ffffff", stroke="#0f172a", sw=1.8)
    pb.rect(363, tl + 78, 140, 80, fill="#ffffff", stroke="#475569", sw=1.6, rx=4)
    for cx_c in [385, 455]:
        pb.rect(cx_c, tl + 46, 42, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
        pb.rect(cx_c, tl + 164, 42, 26, fill="#e0f2fe", stroke="#0284c7", sw=1.3, rx=4)
    pb.text(433, tl + 30, "Balkong 8,2 m² (3,80 × 2,15 m • glassrekkverk)", size=12, weight="700", fill="#047857")

    # Fixtures & furniture 2. etg
    draw_wide_u_stair_with_wardrobe(pb, 36, 36, 214, 295, floor=2)
    pb.double_bed(618, 42, w=180, h=200, head="top")
    pb.wardrobe(474, 268, 58, 145, "Skap")
    pb.rect(734, 431, 92, 92, fill="#dbeafe", stroke="#0284c7", sw=1.8, rx=4)
    pb.line(734, 431, 826, 523, stroke="#60a5fa", sw=1.2)
    pb.line(826, 431, 734, 523, stroke="#60a5fa", sw=1.2)
    pb.rect(558, 433, 145, 48, fill="#ffffff", stroke="#475569", sw=1.6, rx=3)
    pb.rect(476, 433, 44, 56, fill="#ffffff", stroke="#475569", sw=1.5, rx=8)
    pb.single_bed(620, 622, w=200, h=108, head="right")
    pb.wardrobe(530, 782, 170, 50, "Skap")
    pb.single_bed(620, 865, w=200, h=108, head="right")
    pb.rect(520, 1055, 290, 68, fill="none", stroke="#ea580c", sw=1.8, dash="6,5")
    pb.text(665, 1093, "Klargjort rør/avløp (kjøkken-opsjon)", size=11, weight="700", fill="#c2410c")

    # Loftstue & Spise-/Lesestue
    pb.tv_bench(-55, 349, 190, 40)
    pb.sofa_l(-238, 495, w_horiz=220, h_vert=240, depth=86, corner="bl")
    pb.coffee_table(-122, 540, 110, 66)
    pb.armchair(18, 445, 74, 74)
    pb.dining_table(205, 955, 195, 88, seats=6)
    pb.chimney_and_fireplace(135, 720, 95, 55, mode="north_stove")

    # Labels (Trapp + center wardrobe already labeled inside draw_wide_u_stair_with_wardrobe!)
    pb.room_label(360, 142, "Hall", "6,5 m²", "(2-mannsbolig)")
    pb.room_label(685, 316, "Hovedsoverom", "14,2 m²")
    pb.room_label(640, 556, "Bad 2.etg", "6,6 m²")
    pb.room_label(640, 754, "Soverom 2", "8,8 m²")
    pb.room_label(640, 1012, "Sov 3 / Kjøkken", "10,5 m²")
    pb.text(-115, 442, "LOFTSTUE ~24,3 m²", size=19, weight="800", fill="#059669")
    pb.text(-115, 464, "(4,78 × 2,80 m vest • eksist. sør-grunnmur!)", size=11, weight="700", fill="#047857")
    pb.text(205, 885, "SPISE- / LESESTUE ~12,5 m²", size=16.5, weight="700", fill="#854d0e")

    pb.dim_h(0, 866, -360, "8,66 m", bold=True)
    pb.dim_h(-wd, 0, -360, "2,80 m (innbygd 2. etg)", color="#059669", bold=True)
    pb.dim_v(925, 30, 423, "3,93 m (bærevegg!)", text_offset=24)
    pb.dim_v(925, 423, 605, "1,82 m", text_offset=24)
    pb.dim_v(925, 605, 845, "2,40 m", text_offset=24)
    pb.dim_v(925, 845, 1136, "2,91 m", text_offset=24)


def build_alt2_plan_sheet():
    W, H = 3280, 2320
    pb1 = PlanBuilder(ox=485, oy=605)
    pb2 = PlanBuilder(ox=2115, oy=605)
    build_alt2_floor1(pb1)
    build_alt2_floor2(pb2)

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
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — ALTERNATIV 2 (100 % sentrert + eksist. sør-grunnmur): 3,44 | 4,78 | 3,44 m = 11,66 m")}</text>',
        f'<text x="64" y="103" font-size="22" font-weight="500" fill="#cbd5e1">{esc("0 m sydutvidelse • 100 % gjenbruk av eksist. søndre tverrfløy-grunnmur (Y=8,22 m) • Parallelt 32,7° saltak (+33 cm plan / +25 cm 3D klar av pipe) • 2,30 m portal")}</text>',
        f'<g transform="translate({W - 140}, 68)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 11,14 0,6 -11,14" fill="#ffffff"/>'
        '<text x="0" y="28" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{485 + 310}" y="180" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE (0 m syd • 2,30 m portal + 7,8 m² Vaskerom + 4,78 m vest på eksist. sør-mur)</text>',
        f'<text x="{2115 + 310}" y="180" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE (3 soverom + Bad + Loftstue + 8,2 m² sydbalkong • 4 soverom totalt)</text>',
        f'<line x1="{W / 2}" y1="160" x2="{W / 2}" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="12,10"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="60" y="{H - 122}" width="{W - 120}" height="92" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="95" y="{H - 84}" font-size="18.5" font-weight="800" fill="#0f172a">{esc("Alt 2 (eksist. sør-mur) + Livsløpsstandard:")}</text>')
    svg.append(f'<text x="565" y="{H - 84}" font-size="17.5" font-weight="600" fill="#1e293b">{esc("• 3,44 | 4,78 | 3,44 m = 11,66 m  • M10 (≥90 cm) dører i 1.etg  • Terskelfri / HC-terskel ≤2,5 cm  • Ø 1,50 m snusirkel i portal & bad  • Trinnfri dusj")}</text>')
    svg.append(f'<text x="95" y="{H - 48}" font-size="16.5" font-weight="600" fill="#047857">{esc("• 32,7° parallelt (+33 cm plan / +25 cm 3D klar; 28–30° gir 35–43 cm)  • 12 mm rupanel + fibergips  • Belagt trinnfri sti V → innkjøring + Trollheggveien")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "plan_alt2_symmetrisk_vest.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


# =============================================================================
# 2. ALL 4 ARCHITECTURAL FACADES -> fasader_alt2_alle4.svg
# =============================================================================
def draw_west_alt2_p3(d: ElevDraw):
    d.rect(-290, -1030, 1610, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-290, 0, 1610, 42, fill="#dcfce7", opacity=0.8)
    d.line(-290, 0, 1320, 0, stroke="#15803d", sw=3)

    # 2,50 m north extension + stately covered portal (left, y = -250..0)
    d.rect(-ND, -290, ND, 290, fill="#f1f5f9", stroke="#334155", sw=2)
    d.siding(-ND, -290, ND, 250)
    d.rect(-ND + 18, -285, ND - 18, 245, fill="#cbd5e1", opacity=0.22)
    d.rect(-ND, -40, ND, 40, fill="#94a3b8", stroke="#334155", sw=1.5)
    d.rect(-195, -24, 170, 12, fill="#cbd5e1", stroke="#475569", sw=1.2)
    d.rect(-180, -12, 140, 12, fill="#e2e8f0", stroke="#475569", sw=1.2)
    d.rect(-ND + 12, -285, 16, 245, fill="#ffffff", stroke="#334155", sw=1.6)
    d.poly([(-ND - 18, -285), (0, -285), (0, -497), (-ND - 18, -497)], fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(-470, -285, 30):
        d.line(-ND - 15, ry, -2, ry, stroke="#334155", sw=1)
    d.text(-ND / 2, -514, "Inngang på nordvegg", size=10, weight="700", fill="#ea580c")

    # Main wall (0..1166)
    d.rect(0, -610, TOTAL_L, 610, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -610, TOTAL_L, 570)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main roof (32,7°, ridge -888) + 2 mirrored skylights centered over 3,63 m flanks
    d.poly([(-35, -600), (TOTAL_L + 35, -600), (TOTAL_L + 35, -888), (-35, -888)], fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-32, ry, TOTAL_L + 32, ry, stroke="#334155", sw=1)
    d.rect(126, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)
    d.rect(TOTAL_L - 236, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)

    # Original chimney (y=720..775 -> COMPLETELY FREE on main west roof slope, +40 cm 3D clear of south valley!)
    d.rect(720, -968, 55, 220, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(714, -978, 67, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(748, -996, "Orig. pipe (+40 cm 3D klar av kilrenne • 100 % standard pipebeslag!)", size=11.5, weight="700", fill="#9a3412")

    # 100% MIRRORED FLANK WINDOWS across both 3,63 m flanks!
    d.kors_win(116, -248, 130, 145, single=False)
    d.kors_win(116, -528, 130, 145, single=False)
    d.text(181, -75, "Trapp", size=10, weight="700", fill="#64748b")
    d.kors_win(920, -248, 130, 145, single=False)
    d.kors_win(920, -528, 130, 145, single=False)
    d.text(985, -75, "Spisestue", size=10, weight="700", fill="#64748b")

    # 4,40 m CENTERED WEST CROSS-WING (Y = 363..803, WMID = 583, PARALLEL 32,7° SALTAK -> Z = 751 = -137 cm!)
    d.rect(WY2, -605, 20, 605, fill="#94a3b8", opacity=0.35)
    d.rect(WY1, -610, CW, 610, fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(WY1, -610, CW, 570)
    d.rect(WY1, -40, CW, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # 1F: flanking 100 cm windows + centered 132 cm veranda door; 2F: 3 crisp aligned windows!
    d.kors_win(397, -255, 100, 155, single=False)
    d.french_door_kors(517, -255, 132, 215)
    d.kors_win(669, -255, 100, 155, single=False)
    d.kors_win(397, -530, 100, 150, single=False)
    d.kors_win(517, -530, 132, 150, single=False)
    d.kors_win(669, -530, 100, 150, single=False)

    # Parallel 32,7° gable triangle (peak -751 = -137 cm below main ridge -888)
    z_rw = -Z_RIDGE_WING
    d.poly([(WY1 - 24, -595), (WMID, z_rw), (WY2 + 24, -595)], fill="#ffffff", stroke="#0f172a", sw=3)
    for sy in range(-620, int(z_rw) + 8, -24):
        frac = (-sy - 595) / (Z_RIDGE_WING - 595.0)
        hw = (CW / 2.0 + 24) * (1.0 - frac) - 10
        if hw > 20:
            d.line(WMID - hw, sy, WMID + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(WY1 - 34, -589), (WMID, z_rw - 14), (WY2 + 34, -589), (WY2 + 20, -580), (WMID, z_rw + 5), (WY1 - 20, -580)], fill="#1e293b", stroke="#0f172a", sw=2)

    # -1,37 m ridge drop callout on right
    d.line(WMID, z_rw, TOTAL_L + 60, z_rw, stroke="#059669", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 35, -888, TOTAL_L + 60, -888, stroke="#059669", sw=1.2, dash="5,4", opacity=0.8)
    d.line(TOTAL_L + 60, -888, TOTAL_L + 60, z_rw, stroke="#059669", sw=1.8)
    d.text(TOTAL_L + 72, (-888 + z_rw) / 2 + 4, "-1,37 m (32,7°)", size=12, weight="700", fill="#059669", anchor="start")

    # Slate step under west door + 4,0 m SV/sør slate terrace
    d.rect(502, -20, 162, 20, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(WMID, -5, "Skifertrinn", size=9, weight="700", fill="#ffffff")
    d.rect(WY2, -22, FLANK + 100, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.5)
    d.text(WY2 + FLANK / 2, -6, "Skiferterrasse SV/sør (3,63 m + 4,0 m)", size=9.5, weight="700", fill="#ffffff")

    d.dim_h(-ND, 0, 70, "2,50 m", color="#ea580c", bold=True)
    d.dim_h(0, WY1, 70, "3,63 m (nord)", color="#059669", bold=True)
    d.dim_h(WY1, WY2, 70, "4,40 m (sentrert • 32,7°)", color="#0f172a", bold=True)
    d.dim_h(WY2, TOTAL_L, 70, "3,63 m (speilet sør)", color="#059669", bold=True)
    d.dim_h(0, TOTAL_L, 120, "11,66 m eksisterende hovedlengde (0 m sydutvidelse • 100 % symmetrisk vestfasade • +40 cm 3D klar av pipa!)", color="#059669", bold=True)
    d.dim_v(-295, -888, 0, "8,9 m møne", bold=True, dx=-20)
    d.text(500, -1065, "FASADE VEST — ALT 2 PANEL 3 (3,63 | 4,40 | 3,63 m = 11,66 m)", size=22, weight="800", fill="#0f172a")
    d.text(500, -1032, "100 % sentrert tverrfløy m/ parallelt 32,7° saltak • Verandadør kun vest 1. etg • 3 vinduer 2. etg • Pipa fritt på hovedtak!", size=12, weight="600", fill="#059669")


def draw_east_alt2_p3(d: ElevDraw):
    """FASADE ØST — 4 vertical axes + 3 BALANCED SKYLIGHTS (176, 564, 946) + shifted 12° east basement stair!"""
    d.rect(-80, -1030, 1580, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-80, 0, 1580, 42, fill="#dcfce7", opacity=0.8)
    d.line(-80, 0, 1500, 0, stroke="#15803d", sw=3)

    # Chimney top (+80 cm above ridge = -968)
    d.rect(391, -968, 55, 82, fill="#7c2d12", stroke="#431407", sw=2)
    d.rect(386, -978, 65, 10, fill="#475569", stroke="#0f172a", sw=1.3)
    d.text(418, -994, "Pipetopp (+80 cm over møne)", size=12, weight="700", fill="#9a3412")

    d.rect(0, -610, TOTAL_L, 610, fill="#ffffff", stroke="#1e293b", sw=2.5)
    d.siding(0, -610, TOTAL_L, 570)
    d.rect(0, -40, TOTAL_L, 40, fill="#64748b", stroke="#334155", sw=1.5)

    # Main roof + 3 BALANCED SKYLIGHTS across 11,66 m (x_plot = 176, 564, 946 -> equal 3,85 m spacing!)
    d.poly([(-35, -600), (TOTAL_L + 35, -600), (TOTAL_L + 35, -888), (-35, -888)], fill="#1e293b", stroke="#0f172a", sw=2.5)
    for ry in range(-860, -600, 34):
        d.line(-32, ry, TOTAL_L + 32, ry, stroke="#334155", sw=1)
    for sx in [176, 564, 946]:
        d.rect(sx - 55, -825, 110, 135, fill="#93c5fd", stroke="#0f172a", sw=2.2)

    axes = [
        (176, "Kjøkken", "Sov 3"),
        (456, "Sov (1.etg)", "Sov 2"),
        (671, "Sov/Pult", "Bad 2.etg"),
        (946, "Bad 1.etg", "Hovedsov"),
    ]
    for cx, lbl1, lbl2 in axes:
        if cx == 946:
            d.top_third_win(cx - 62, -248, 124, 50)
            d.text(cx, -264, "Bad (øvre 1/3 vindu)", size=10, weight="700", fill="#059669")
        else:
            d.kors_win(cx - 62, -248, 124, 145, single=False)
            d.text(cx, -75, lbl1, size=11, weight="700", fill="#64748b")
        if cx == 671:
            d.kors_win(cx - 62, -528, 62, 145, single=True)
            d.text(cx - 31, -355, lbl2, size=11, weight="700", fill="#64748b")
        else:
            d.kors_win(cx - 62, -528, 124, 145, single=False)
            d.text(cx, -355, lbl2, size=11, weight="700", fill="#64748b")

    # Flush 2,50 m 1-story north extension (blank east wall, parallel 32,7° saltak)
    d.rect(TOTAL_L, -290, ND, 290, fill="#ffffff", stroke="#0f172a", sw=2.5)
    d.siding(TOTAL_L, -290, ND, 250)
    d.rect(TOTAL_L, -40, ND, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.poly([(TOTAL_L, -285), (TOTAL_L + ND + 19, -285), (TOTAL_L + ND + 19, -497), (TOTAL_L, -497)], fill="#1e293b", stroke="#0f172a", sw=2)
    for ry in range(-470, -285, 30):
        d.line(TOTAL_L + 2, ry, TOTAL_L + ND + 16, ry, stroke="#334155", sw=1)

    # Shifted 3,65 m external east basement stair (1,43 m clear before Sov/Pult window!)
    d.poly([(876, 0), (1241, 0), (1241, -58), (876, -58)], fill="#cbd5e1", stroke="#334155", sw=1.6)
    d.poly([(876, 0), (1241, 0), (1241, 15), (981, 195), (876, 195)], fill="#94a3b8", opacity=0.22, stroke="#64748b", sw=1.3, dash="5,4")
    d.text(930, 115, "Bunn-repos (-1,95 m)", size=10, weight="700", fill="#475569")
    for px_p in [1154, 1018, 880]:
        d.rect(px_p, -159, 12, 159, fill="#ffffff", stroke="#334155", sw=1.5)
    d.poly([(872, -159), (1168, -159), (1168, -186), (872, -186)], fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.text(1020, -110, "Lavt horisontalt tak (12° øst)", size=10, weight="700", fill="#059669")
    d.text(1204, -76, "3 åpne trinn", size=9, weight="600", fill="#475569")
    d.dim_h(733, 876, -115, "1,43 m fri", color="#059669", bold=True, dy=-8)
    d.dim_h(876, 1241, 225, "3,65 m kjellertrapp (flyttet nord -> 1,43 m klar av soveromsvindu!)", color="#0284c7", bold=True, dy=18)

    d.rect(-80, -22, 80, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.6)
    d.text(-40, -6, "Skifer", size=10, weight="700", fill="#ffffff")

    d.dim_h(0, TOTAL_L, 70, "11,66 m (eksisterende lengde)", bold=True)
    d.dim_h(TOTAL_L, TOTAL_L + ND, 70, "2,50 m nord", color="#ea580c", bold=True)
    d.text(650, -1065, "FASADE ØST — ALT 2 PANEL 3 (3 balanserte takvinduer på loft)", size=22, weight="800", fill="#0f172a")
    d.text(650, -1032, "4 stramme vindusakser + 3 balanserte takvinduer • 100 % fluktende østvegg • Flyttet 12° kjellertrapp (1,43 m fri)", size=12.5, weight="600", fill="#059669")


def draw_south_alt2_p3(d: ElevDraw):
    d.rect(-400, -1030, 1380, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-400, 0, 1380, 42, fill="#dcfce7", opacity=0.8)
    d.line(-400, 0, 980, 0, stroke="#15803d", sw=3)

    d.rect(-WEST_D, -610, WEST_D, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(-WEST_D, -610, WEST_D, 570)
    d.rect(-WEST_D, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.kors_win(-205, -248, 130, 145, single=False)
    d.kors_win(-205, -528, 130, 145, single=False)
    d.poly([(-WEST_D - 25, -595), (-WEST_D - 25, -Z_RIDGE_WING), (X_STOP, -Z_RIDGE_WING), (0, -595)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    d.rect(135, -968, 95, 250, fill="#7c2d12", stroke="#431407", sw=2.5)
    d.rect(128, -978, 109, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(182, -996, "Orig. pipe 95 cm (+40 cm 3D klar sør for tverrfløy!)", size=12, weight="700", fill="#9a3412")

    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)

    d.kors_win(105, -248, 130, 145, single=False)
    d.french_door_kors(353, -250, 160, 210)
    d.kors_win(631, -248, 130, 145, single=False)
    d.kors_win(105, -528, 130, 145, single=False)
    d.french_door_kors(353, -530, 160, 208)
    d.rect(249, -302, 14, 280, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(603, -302, 14, 280, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(243, -322, 380, 20, fill="#ffffff", stroke="#1e293b", sw=2.0)
    d.rect(245, -420, 376, 94, fill="#bae6fd", opacity=0.32, stroke="#475569", sw=1.2)
    d.rect(243, -424, 380, 5, fill="#1e293b")
    for gx in [338, 433, 528]:
        d.line(gx, -419, gx, -326, stroke="#64748b", sw=1.1, opacity=0.7)
    d.text(433, -545, "Moderne sydbalkong 8,2 m² (3,80 × 2,15 m • glassrekkverk)", size=10, weight="700", fill="#047857")
    d.kors_win(631, -528, 130, 145, single=False)
    d.kors_win(375, -768, 116, 115, single=False)

    d.rect(-WEST_D, -22, WEST_D + 866, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.8)
    d.text((866 - WEST_D) / 2, -6, "Skiferterrasse sør — 4,0 m dyp (går 3,63 m rundt SV-hjørnet til tverrfløy!)", size=12, weight="700", fill="#ffffff")

    d.dim_h(-WEST_D, 0, 70, "2,80 m vest", color="#059669", bold=True)
    d.dim_h(0, 866, 70, "8,66 m (eksist. bredde)", bold=True)
    d.text(275, -1065, "FASADE SØR — ALT 2 PANEL 3 (uten syd-tilbygg)", size=22, weight="800", fill="#0f172a")
    d.text(275, -1032, "Parallelt 32,7° saltak (-1,37 m) • Pipa fritt på hovedtaket (+40 cm 3D klar) • 8,2 m² sydbalkong", size=12.5, weight="600", fill="#059669")


def draw_north_alt2_p3(d: ElevDraw):
    """FASADE NORD — Stately 2,30 x 2,50 m covered entry portal + 4,15 m Vaskerom + parallel 32,7° saltak!"""
    d.rect(-135, -1030, 1435, 1030, fill="#f0f9ff", opacity=0.45)
    d.rect(-135, 0, 1435, 42, fill="#dcfce7", opacity=0.8)
    d.line(-135, 0, 1300, 0, stroke="#15803d", sw=3)

    # 2,80 m west cross-wing on RIGHT (x_plot = 866..1146) — symmetric kors-sprosse windows 1F & 2F (veranda door WEST ONLY!)
    d.rect(866, -610, WEST_D, 610, fill="#f8fafc", stroke="#1e293b", sw=2.5)
    d.siding(866, -610, WEST_D, 570)
    d.rect(866, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    dc = 866 + WEST_D / 2.0
    d.kors_win(dc - 65, -248, 130, 145, single=False)
    d.kors_win(dc - 65, -528, 130, 145, single=False)
    d.poly([(866 - X_STOP, -Z_RIDGE_WING), (866 + WEST_D + 25, -Z_RIDGE_WING), (866 + WEST_D + 25, -595), (866, -595)], fill="#1e293b", stroke="#0f172a", sw=2.2)

    # Original chimney behind north gable (+80 cm above ridge)
    d.rect(636, -968, 95, 250, fill="#7c2d12", stroke="#431407", sw=2.2)
    d.rect(630, -978, 107, 12, fill="#475569", stroke="#0f172a", sw=1.4)
    d.text(683, -996, "Orig. pipe (+80 cm over møne)", size=11.5, weight="700", fill="#9a3412")

    # Main north gable (0..866)
    d.poly([(0, 0), (866, 0), (866, -610), (433, -888), (0, -610)], fill="#ffffff", stroke="#0f172a", sw=3)
    d.siding(0, -610, 866, 570)
    d.rect(0, -40, 866, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.poly([(-35, -588), (433, -906), (901, -588), (885, -578), (433, -885), (-19, -578)], fill="#1e293b", stroke="#0f172a", sw=2)
    d.kors_win(676, -248, 62, 145, single=True)
    d.kors_win(614, -528, 124, 145, single=False)
    d.kors_win(375, -768, 116, 115, single=False)

    # Recessed side view of low 12° east basement stair roof on far left
    d.rect(-115, -65, 115, 65, fill="#cbd5e1", stroke="#475569", sw=1.4, opacity=0.85)
    d.rect(-112, -163, 12, 98, fill="#f8fafc", stroke="#475569", sw=1.3)
    d.poly([(-124, -161), (0, -186), (0, -176), (-124, -151)], fill="#1e293b", stroke="#0f172a", sw=1.6)
    d.text(-68, -206, "Kjellertak", size=10, weight="700", fill="#059669")
    d.text(-68, -193, "(12° øst, bak)", size=9, weight="600", fill="#475569")

    # 4,15 m enclosed Vaskerom/Grovinngang + 2,30 m STATELY COVERED ENTRY PORTAL!
    d.rect(0, -290, 415, 290, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -290, 415, 250)
    d.rect(0, -40, 415, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.kors_win(58, -238, 72, 132, single=True)
    d.kors_win(215, -242, 132, 140, single=False)
    d.text(207, -72, "Vaskerom / Grovinngang (7,8 m²)", size=11, weight="700", fill="#059669")

    # 2,30 m stately covered entry portal (x_plot = 415..645, center 530)
    d.rect(415, -285, 230, 245, fill="#e2e8f0", opacity=0.35)
    d.rect(444, -256, 172, 216, fill="#ffffff", stroke="#334155", sw=1.6)
    d.rect(438, -264, 184, 9, fill="#f1f5f9", stroke="#1e293b", sw=1.4)
    for sx in [452, 582]:
        d.rect(sx, -248, 26, 208, fill="#f8fafc", stroke="#334155", sw=1.3)
        d.rect(sx + 4, -238, 18, 125, fill="#dbeafe", stroke="#475569", sw=1.1)
        d.line(sx + 4, -196, sx + 22, -196, stroke="#ffffff", sw=2.6)
        d.line(sx + 4, -156, sx + 22, -156, stroke="#ffffff", sw=2.6)
        d.rect(sx + 4, -104, 18, 56, fill="none", stroke="#94a3b8", sw=1.0)
    d.rect(480, -248, 100, 208, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(496, -234, 68, 72, fill="#dbeafe", stroke="#475569", sw=1.3)
    d.line(530, -234, 530, -162, stroke="#ffffff", sw=3.2)
    d.line(496, -198, 564, -198, stroke="#ffffff", sw=3.2)
    d.rect(496, -148, 68, 92, fill="none", stroke="#94a3b8", sw=1.3)
    for lx in [436, 616]:
        d.rect(lx, -214, 8, 16, fill="#fbbf24", stroke="#1e293b", sw=1.2)
        d.rect(lx - 2, -218, 12, 4, fill="#1e293b")
    d.text(530, -270, "Inngang 156/210 (m/ sideglass)", size=8.5, weight="700", fill="#059669")

    d.rect(415, -40, 230, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.rect(425, -26, 210, 13, fill="#94a3b8", stroke="#334155", sw=1.2)
    d.rect(438, -13, 184, 13, fill="#cbd5e1", stroke="#475569", sw=1.2)
    for cx_col in [415, 627]:
        d.rect(cx_col, -285, 18, 245, fill="#ffffff", stroke="#334155", sw=1.8)
        d.rect(cx_col - 3, -54, 24, 14, fill="#f8fafc", stroke="#334155", sw=1.3)
        d.rect(cx_col - 3, -290, 24, 12, fill="#f8fafc", stroke="#334155", sw=1.3)
    d.rect(415, -294, 230, 14, fill="#ffffff", stroke="#1e293b", sw=1.6)

    # Parallel 32,7° saltak gable (x = 0..645, peak Z = 497 -> 60+ cm clear below 2F Trapp window!)
    d.poly([(0, -290), (322.5, -497), (645, -290)], fill="#ffffff", stroke="#0f172a", sw=2.6)
    for sy in [-318, -346, -374, -402, -430, -458]:
        frac = (-sy - 290) / 207.0
        hw = 322.5 * (1.0 - frac) - 10
        if hw > 20:
            d.line(322.5 - hw, sy, 322.5 + hw, sy, stroke="#e2e8f0", sw=0.9)
    d.poly([(-28, -272), (322.5, -511), (673, -272), (658, -262), (322.5, -491), (-13, -262)], fill="#1e293b", stroke="#0f172a", sw=2)
    d.text(322.5, -527, "32,7° parallelt saltak (2,50 m nord • 2,30 m herskapelig portal!)", size=12, weight="700", fill="#ea580c")

    d.dim_h(0, 415, 70, "4,15 m (7,8 m² Vaskerom)", color="#ea580c", bold=True)
    d.dim_h(415, 645, 70, "2,30 m (inngangsportal)", color="#059669", bold=True)
    d.dim_h(645, 866, 70, "2,21 m", color="#475569")
    d.dim_h(866, 866 + WEST_D, 70, "2,80 m vest", color="#059669", bold=True)
    d.text(560, -1065, "FASADE NORD — ALT 2 PANEL 3 (2,30 m herskapelig inngangsportal)", size=22, weight="800", fill="#0f172a")
    d.text(560, -1032, "Parallelt 32,7° saltak på BÅDE nord- og vest-tilbygg • 2,30 × 2,50 m overbygd portal m/ 156 cm dør & sideglass", size=12, weight="600", fill="#ea580c")


def build_alt2_facades_sheet():
    W, H = 2660, 2020
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="135" fill="#0f172a"/>',
        f'<rect x="0" y="129" width="{W}" height="6" fill="#059669"/>',
        f'<text x="60" y="60" font-size="37" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Alle 4 fasader: ALTERNATIV 2 PANEL 3 (3,63 | 4,40 | 3,63 m = 11,66 m)")}</text>',
        f'<text x="60" y="102" font-size="21" font-weight="500" fill="#cbd5e1">{esc("0 m sydutvidelse • Parallelt 32,7° saltak over hele huset (+40 cm 3D klar av pipe!) • 3 takvinduer øst • 2,30 m herskapelig portal")}</text>',
    ]
    d1 = ElevDraw(ox=285, oy=955, scale=0.67); draw_west_alt2_p3(d1); svg.extend(d1.els)
    d2 = ElevDraw(ox=1510, oy=955, scale=0.67); draw_east_alt2_p3(d2); svg.extend(d2.els)
    d3 = ElevDraw(ox=375, oy=1900, scale=0.68); draw_south_alt2_p3(d3); svg.extend(d3.els)
    d4 = ElevDraw(ox=1555, oy=1900, scale=0.68); draw_north_alt2_p3(d4); svg.extend(d4.els)
    svg.append("</svg>")
    out = os.path.join(OUT_DIR, "fasader_alt2_alle4.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


def main():
    build_alt2_plan_sheet()
    build_alt2_facades_sheet()


if __name__ == "__main__":
    main()
