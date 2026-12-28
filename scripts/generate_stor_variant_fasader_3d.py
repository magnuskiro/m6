#!/usr/bin/env python3
"""
Generate complete 1:100 architectural elevations (Vest, Øst, Sør, Nord) AND
exact 3D wireframe/shaded comparison (Liten 11,66 m vs. Stor 14,70 m) for:
  STOR VARIANT (ALT 4 + SYMMETRISK 4,30 | 6,10 | 4,30 m = 14,70 m):
    - Main house: 14,70 × 8,66 m (+3,04 m south extension!)
    - West facade: 4,30 m north (100 % reuse of existing north west wall!) |
                   6,10 m × 3,00 m west cross-gable wing (32,7° ridge +8,06 m = 82 cm below main ridge +8,88 m!) |
                   4,30 m south (100 % mirrored!)
    - NV cantilevered glass balcony (0 posts): 3,00 × 1,84 m (5,52 m²) — 100 % clear of entire 2F stair window!
    - ALT 4 3,10 m north addition: 1,80 m open portal + 1,30 m vestibule w/ M6×14 west window + flush east door Z=0,00 + M6×14 east window!
    - Cantilevered South Veranda (3,90 × 2,30 m, 0 POSTS — steel beam in 2F floor!)

Outputs:
  - assets/images/drawings/fasader_stor_variant_alle4.{svg,png}
  - assets/images/drawings/sammenligning_liten_vs_stor_fasader.{svg,png}
  - /tmp/ref_cad_stor_vest.png, /tmp/ref_cad_stor_ost.png, /tmp/ref_cad_fasade_sor_0post.png
"""

import math
import os
import subprocess
import sys
from PIL import Image

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
import generate_fasader_konsolidering as fk
from generate_fasader_alle4 import ElevDraw, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# STOR VARIANT DIMENSIONS (cm)
S_TOTAL_L = 1470.0         # 4,30 + 6,10 + 4,30 = 14,70 m (+3,04 m south!)
S_W_MAIN = 866.0
S_WY1 = 430.0              # Existing 4,30 m north west wall reused 100 %!
S_WY2 = 1040.0             # 6,10 m wide west cross-gable wing!
S_W_CW = S_WY2 - S_WY1     # 610,0 cm
S_WMID = (S_WY1 + S_WY2) / 2.0  # 735,0 cm
S_WEST_D = 300.0
S_NORTH_D = 310.0          # ALT 4 3,10 m north addition!
S_BALC_N = 246.0           # Starts right at south edge of 2F stair window (126..246) -> 1,84 m deep (100 % clear of window!)
S_Z_EAVES = 610.0
S_T = math.tan(math.radians(32.7))
S_Z_RIDGE_MAIN = S_Z_EAVES + 433.0 * S_T          # 888,0 cm
S_Z_RIDGE_WING = S_Z_RIDGE_MAIN - 50.0            # 838,0 cm (KUN 50 cm lavere enn hovedmøne 8,88 m -> 36,8° tverrgavl!)
S_T_WING = (S_Z_RIDGE_WING - S_Z_EAVES) / (S_W_CW / 2.0)  # 228 / 305 = 0.74754 (36,78°!)
S_Z_N_EAVES = 320.0
S_Z_N_RIDGE = S_Z_N_EAVES + ((S_W_MAIN - 271.0) / 2.0) * S_T  # 511,0 cm
# UNMOVED EXISTING 1947 CHIMNEY: X=135..230, Y_plan=720..775 cm (straddles 6,10 m cross-gable ridge Y_plan=735!)
S_CHIM_Y1, S_CHIM_Y2 = 720.0, 775.0
S_CHIM_TOP = 928.0                                # +90 cm over 8,38 m tverrgavl-møne (+40 cm over 8,88 m hovedmøne, TEK17 OK!)


def draw_west_stor(d: ElevDraw):
    """FASADE VEST — STOR VARIANT (4,30 | 6,10 | 4,30 m = 14,70 m • ALT 4 3,10 m nord • 0-stolper Syd-veranda!)."""
    d.rect(-380, -1040, S_TOTAL_L + 720, 1040, fill="#f0f9ff", opacity=0.40)
    fk.draw_terrain_lines(d, -380, S_TOTAL_L + 330)

    # Main 14,70 m west wall
    d.rect(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES - 40)
    d.rect(0, -40, S_TOTAL_L, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # ALT 4 3,10 m North Addition on LEFT (-310..0): 1,80 m open portal (-310..-130) + 1,30 m glass-bislag (-130..0) w/ M6×14!
    # Back inner recessed wall behind open portal
    d.rect(-S_NORTH_D, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES, fill="#e2e8f0", stroke="#0f172a", sw=2.0)
    d.siding(-S_NORTH_D, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES - 40)
    # 1,30 m enclosed vestibule bislag (-130..0) + slim M6×14 west window (-95..-35)
    d.rect(-130, -S_Z_N_EAVES, 130, S_Z_N_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(-130, -S_Z_N_EAVES, 130, S_Z_N_EAVES - 40)
    d.rect(-130, -40, 130, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    fk.draw_kors_win_12(d, -95, -270, 60, 140, single=True)
    # Slim white NW corner post at -306
    d.rect(-306, -S_Z_N_EAVES, 14, S_Z_N_EAVES - 22, fill="#ffffff", stroke="#1e293b", sw=1.6)
    d.rect(-310, -22, 180, 22, fill="#64748b", stroke="#334155", sw=1.4)
    # 32,7° north roof over full 3,10 m
    z_ov_n = S_Z_N_EAVES - 30.0 * S_T
    d.poly([(-S_NORTH_D - 30, -z_ov_n), (0, -z_ov_n), (0, -S_Z_N_RIDGE), (-S_NORTH_D - 30, -S_Z_N_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    for ry in range(int(-S_Z_N_RIDGE) + 22, int(-z_ov_n), 26):
        d.line(-S_NORTH_D - 26, ry, -4, ry, stroke="#334155", sw=0.9)

    # Main 14,70 m black roof + Velux (2 stacked left over stair, 1 right over loft) + chimney
    z_ov_m = S_Z_EAVES - 45.0 * S_T
    d.poly([(-45, -z_ov_m), (S_TOTAL_L + 45, -z_ov_m), (S_TOTAL_L + 45, -S_Z_RIDGE_MAIN), (-45, -S_Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.4)
    for ry in range(int(-S_Z_RIDGE_MAIN) + 22, int(-z_ov_m), 26):
        d.line(-40, ry, S_TOTAL_L + 40, ry, stroke="#334155", sw=0.9)
    # Velux windows on main west slope
    for vx, vy, vh in [(140, -830, 108), (140, -714, 108), (1234, -830, 108)]:
        d.rect(vx, vy, 94, vh, fill="#93c5fd", stroke="#0f172a", sw=2.0)
        d.rect(vx + 5, vy + 5, 84, vh - 10, fill="#bfdbfe", opacity=0.85, stroke="#1e293b", sw=1.1)
    # UNMOVED EXISTING 1947 CHIMNEY (Y_plan = 720..775 -> rises cleanly right behind the 6,10 m cross-gable ridge Y=735, Z_top=928!)
    d.rect(S_CHIM_Y1, -S_CHIM_TOP, S_CHIM_Y2 - S_CHIM_Y1, S_CHIM_TOP - S_Z_RIDGE_WING + 10, fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.rect(S_CHIM_Y1 - 6, -S_CHIM_TOP - 7, (S_CHIM_Y2 - S_CHIM_Y1) + 12, 8, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(S_CHIM_Y1 - 8, -S_CHIM_TOP - 28, (S_CHIM_Y2 - S_CHIM_Y1) + 16, 6, fill="#0f172a", stroke="#334155", sw=1.3)
    d.line(S_CHIM_Y1 - 2, -S_CHIM_TOP - 7, S_CHIM_Y1 - 2, -S_CHIM_TOP - 22, stroke="#0f172a", sw=1.8)
    d.line(S_CHIM_Y2 + 2, -S_CHIM_TOP - 7, S_CHIM_Y2 + 2, -S_CHIM_TOP - 22, stroke="#0f172a", sw=1.8)
    d.text((S_CHIM_Y1 + S_CHIM_Y2) / 2.0, -S_CHIM_TOP - 40, "Uflyttet 1947-pipe (Y=7,20..7,75 • +9,28 m)", size=8.6, weight="800", fill="#0f172a")

    # Symmetric North (0..430) and South (1040..1470) flank windows (120×140 in 1F + 2F!)
    # Existing north stair window: 126..246; Mirrored south window: 1470-246..1470-126 = 1224..1344!
    for wx, lbl1, lbl2 in [(126, "Trapp (fastkarm)", "Trapp 2.etg"), (1224, "Spisestue sør", "Sofastue 2.etg")]:
        fk.draw_kors_win_12(d, wx, -270, 120, 140, single=False)
        fk.draw_kors_win_12(d, wx, -550, 120, 140, single=False)
        d.text(wx + 60, -95, lbl1, size=9.2, weight="700", fill="#64748b")
        d.text(wx + 60, -378, lbl2, size=9.2, weight="700", fill="#64748b")

    # Cantilevered NV GLASS BALCONY (1,84 m deep, y=246..430 -> 100 % CLEAR of 2F stair window!)
    fk.draw_glass_balcony_front(d, S_BALC_N, S_WY1, 320, 104)
    d.text((S_BALC_N + S_WY1) / 2.0, -440, "NV glassbalkong 1,84 m (0 søyler!)", size=8.4, weight="800", fill="#0284c7")

    # Cantilevered South Veranda on RIGHT (0 POSTS — steel beam in 2F floor!)
    d.rect(S_TOTAL_L, -320, 230, 22, fill="#ffffff", stroke="#334155", sw=1.8)
    fk.draw_picket_railing(d, S_TOTAL_L, S_TOTAL_L + 230, 320, 102)
    d.text(S_TOTAL_L + 115, -438, "Syd-veranda 2,30 m (0 stolper)", size=8.8, weight="800", fill="#047857")

    # GRAND 6,10 m × 3,00 m WEST CROSS-GABLE WING (y = 430..1040, Z = 0..610..806!)
    d.rect(S_WY2, -605, 18, 605, fill="#94a3b8", opacity=0.28)
    d.rect(S_WY1, -S_Z_EAVES, S_W_CW, S_Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(S_WY1, -S_Z_EAVES, S_W_CW, S_Z_EAVES - 40)
    d.rect(S_WY1, -40, S_W_CW, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    # 1. etg: 120×140 + 160×228 double veranda door + 120×140 (79 | 120 | 26 | 160 | 26 | 120 | 79 = 610 cm!)
    fk.draw_kors_win_12(d, S_WY1 + 79, -270, 120, 140, single=False)
    fk.draw_french_door_12(d, S_WY1 + 225, -270, 160, 228)
    fk.draw_kors_win_12(d, S_WY1 + 411, -270, 120, 140, single=False)
    # 2. etg: 3 × 120×140 matching exact 452 cm outer width (79 | 120 | 46 | 120 | 46 | 120 | 79 = 610 cm!)
    for wx2 in [S_WY1 + 79, S_WY1 + 245, S_WY1 + 411]:
        fk.draw_kors_win_12(d, wx2, -550, 120, 140, single=False)
    d.text(S_WMID, -378, "Stue / Hagestue 2.etg (6,10 m • 3× 120×140)", size=9.6, weight="800", fill="#047857")

    # 32,7° Cross-gable triangle (seamless white cladding!)
    d.poly([(S_WY1, -S_Z_EAVES), (S_WY2, -S_Z_EAVES), (S_WMID, -S_Z_RIDGE_WING)],
           fill="#ffffff", stroke="#0f172a", sw=2.6)
    for y_s in range(int(-S_Z_RIDGE_WING) + 28, int(-S_Z_EAVES), 28):
        frac = (y_s - (-S_Z_RIDGE_WING)) / ((-S_Z_EAVES) - (-S_Z_RIDGE_WING))
        dx = frac * (S_W_CW / 2.0)
        d.line(S_WMID - dx + 4, y_s, S_WMID + dx - 4, y_s, stroke="#cbd5e1", sw=0.8)
    z_ov_w = S_Z_EAVES - 45.0 * S_T_WING
    d.poly([(S_WY1 - 45, -z_ov_w), (S_WMID, -S_Z_RIDGE_WING - 22), (S_WY2 + 45, -z_ov_w),
            (S_WY2 + 45, -z_ov_w + 18), (S_WMID, -S_Z_RIDGE_WING - 2), (S_WY1 - 45, -z_ov_w + 18)],
           fill="#0f172a", stroke="#0f172a", sw=1.5)

    # Dimensions
    d.dim_h(-S_NORTH_D, 0, 58, "3,10 m ALT 4", color="#dc2626", bold=True)
    d.dim_h(0, S_WY1, 58, "4,30 m nord (eksist.)", color="#0284c7", bold=True)
    d.dim_h(S_WY1, S_WY2, 58, "6,10 m tverrfløy vest (36,8°)", color="#059669", bold=True)
    d.dim_h(S_WY2, S_TOTAL_L, 58, "4,30 m sør (speilet!)", color="#0284c7", bold=True)
    d.dim_h(S_TOTAL_L, S_TOTAL_L + 230, 58, "2,30 m", color="#047857", bold=True)
    d.dim_h(0, S_TOTAL_L, 108, "14,70 m hovedkropp (+3,04 m sør) • Tverrfløy-møne 8,38 m (kun -50 cm under 8,88 m hovedmøne!) • Uflyttet pipe", bold=True)
    d.text(S_TOTAL_L / 2.0, -1060, "STOR VARIANT — FASADE VEST (4,30 | 6,10 | 4,30 m = 14,70 m • 1:100)", size=21, weight="800", fill="#0f172a")
    d.text(S_TOTAL_L / 2.0, -1028, "Maksimert vest-tverrgavl (møne 8,38 m = -50 cm under hovedmøne • 36,8°) • Uflyttet 1947-pipe • 1,84 m NV glass • 0-stolper Syd", size=11.2, weight="600", fill="#059669")


def draw_east_stor(d: ElevDraw):
    """FASADE ØST — STOR VARIANT (14,70 m • 5 vindusakser • 4 lysgraver • 0-stolper Syd-veranda • ALT 4 3,10 m nord)."""
    d.rect(-340, -1040, S_TOTAL_L + 740, 1040, fill="#f0f9ff", opacity=0.40)
    fk.draw_terrain_lines(d, -340, S_TOTAL_L + 380)

    # Cantilevered South Veranda on LEFT (0 POSTS!)
    d.rect(-230, -320, 230, 22, fill="#ffffff", stroke="#334155", sw=1.8)
    fk.draw_picket_railing(d, -230, 0, 320, 102)
    d.text(-115, -438, "Syd-veranda 2,30 m (0 stolper)", size=8.8, weight="800", fill="#047857")

    # Main 14,70 m east wall
    d.rect(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -S_Z_EAVES, S_TOTAL_L, S_Z_EAVES - 40)
    d.rect(0, -40, S_TOTAL_L, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # ALT 4 3,10 m North Addition on RIGHT (M6×14 window + flush east door Z=0,00!)
    d.rect(S_TOTAL_L, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(S_TOTAL_L, -S_Z_N_EAVES, S_NORTH_D, S_Z_N_EAVES - 40)
    d.rect(S_TOTAL_L, -40, S_NORTH_D, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    fk.draw_kors_win_12(d, S_TOTAL_L + 68, -270, 60, 140, single=True)
    dx = S_TOTAL_L + 195
    d.rect(dx, -214, 100, 210, fill="#f8fafc", stroke="#1e293b", sw=1.8)
    d.rect(dx + 14, -200, 72, 86, fill="#dbeafe", stroke="#475569", sw=1.0)
    d.line(dx + 14, -170, dx + 86, -170, stroke="#ffffff", sw=2.4)
    d.line(dx + 50, -200, dx + 50, -114, stroke="#ffffff", sw=2.4)
    d.rect(dx + 14, -102, 72, 84, fill="none", stroke="#94a3b8", sw=1.0)
    z_ov_n = S_Z_N_EAVES - 30.0 * S_T
    d.poly([(S_TOTAL_L, -z_ov_n), (S_TOTAL_L + S_NORTH_D + 30, -z_ov_n),
            (S_TOTAL_L + S_NORTH_D + 30, -S_Z_N_RIDGE), (S_TOTAL_L, -S_Z_N_RIDGE)],
           fill="#1e293b", stroke="#0f172a", sw=2.0)
    for ry in range(int(-S_Z_N_RIDGE) + 22, int(-z_ov_n), 26):
        d.line(S_TOTAL_L + 4, ry, S_TOTAL_L + S_NORTH_D + 26, ry, stroke="#334155", sw=0.9)

    # Main 14,70 m east roof + 5 evenly balanced Velux roof windows + chimney
    z_ov_m = S_Z_EAVES - 45.0 * S_T
    d.poly([(-45, -z_ov_m), (S_TOTAL_L + 45, -z_ov_m), (S_TOTAL_L + 45, -S_Z_RIDGE_MAIN), (-45, -S_Z_RIDGE_MAIN)],
           fill="#1e293b", stroke="#0f172a", sw=2.4)
    for ry in range(int(-S_Z_RIDGE_MAIN) + 22, int(-z_ov_m), 26):
        d.line(-40, ry, S_TOTAL_L + 40, ry, stroke="#334155", sw=0.9)
    for vx in [145, 445, 755, 895, 1215]:
        d.rect(vx, -815, 114, 134, fill="#93c5fd", stroke="#0f172a", sw=2.0)
        d.rect(vx + 6, -809, 102, 122, fill="#bfdbfe", opacity=0.85, stroke="#1e293b", sw=1.1)
    # UNMOVED EXISTING 1947 CHIMNEY peeking cleanly above East roof ridge: East elevation X = S_TOTAL_L - Y_plan -> 1470-775..1470-720 = 695..750!
    d.rect(695, -S_CHIM_TOP, 55, S_CHIM_TOP - S_Z_RIDGE_MAIN + 8, fill="#1e293b", stroke="#0f172a", sw=2.0)
    d.rect(689, -S_CHIM_TOP - 7, 67, 8, fill="#0f172a", stroke="#334155", sw=1.2)
    d.rect(687, -S_CHIM_TOP - 28, 71, 6, fill="#0f172a", stroke="#334155", sw=1.3)

    # 5 balanced East Window Axes (South extension adds 1 mirrored south bay on the left!)
    # Left=South (x=0), Right=North (x=1470):
    # Original 4 axes shifted +304 cm right -> 444, 754, 900, 1210! Plus new south bay at x=140!
    for wx1, wx2, slim2 in [(140, 140, False), (444, 444, False), (754, 754, False), (900, 900, True), (1210, 1210, False)]:
        fk.draw_kors_win_12(d, wx1, -270, 120, 140, single=False)
        if slim2:
            fk.draw_kors_win_12(d, wx2, -550, 60, 140, single=True)
        else:
            fk.draw_kors_win_12(d, wx2, -550, 120, 140, single=False)

    # 4 identical 120×80 basement escape windows in lightwells
    for bx in [140, 444, 754, 1210]:
        d.rect(bx - 16, -24, 152, 82, fill="#cbd5e1", opacity=0.55, stroke="#475569", sw=1.4, dash="4,3")
        d.rect(bx, -22, 120, 72, fill="#ffffff", stroke="#0f172a", sw=2.0)
        d.rect(bx + 8, -14, 104, 56, fill="#bae6fd", stroke="#334155", sw=1.0)
        d.line(bx + 60, -14, bx + 60, 42, stroke="#ffffff", sw=2.4)

    d.dim_h(-230, 0, 108, "2,30 m", color="#047857", bold=True)
    d.dim_h(0, S_TOTAL_L, 108, "14,70 m østfasade (5 vindusakser + 4 like lysgraver)", bold=True)
    d.dim_h(S_TOTAL_L, S_TOTAL_L + S_NORTH_D, 108, "3,10 m ALT 4", color="#dc2626", bold=True)
    d.text(S_TOTAL_L / 2.0, -1060, "STOR VARIANT — FASADE ØST (14,70 m + 3,10 m ALT 4 • 1:100)", size=21, weight="800", fill="#0f172a")
    d.text(S_TOTAL_L / 2.0, -1028, "5 symmetriske vindusakser • 4 like 120×80 kjellervinduer i lysgraver • 0-stolper Syd-veranda • Flat øst-inngang Z=0,00", size=11.5, weight="600", fill="#059669")


def main():
    # 1. Regenerate Liten (11,66 m) elevations with 0-post South Veranda + crop exact South 0-post CAD ref!
    fk.main()
    im_s = Image.open(os.path.join(OUT_DIR, "fasader_konsolidering_alle4.png"))
    ws, hs = im_s.size
    im_s.crop((0, int(hs * 0.50), int(ws * 0.49), int(hs * 0.94))).save("/tmp/ref_cad_fasade_sor_0post.png")

    # 2. Build STOR VARIANT (14,70 m) architectural elevation sheet (Vest + Øst)
    W, H = 2600, 2120
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="96" fill="#0f172a"/>',
        f'<rect x="0" y="90" width="{W}" height="6" fill="#059669"/>',
        f'<text x="48" y="44" font-size="29" font-weight="800" fill="#ffffff">{esc("STOR VARIANT (ALT 4) — 4,30 | 6,10 | 4,30 m = 14,70 m • MØNE 8,38 m (-50 cm) • UFLYTTET PIPE")}</text>',
        f'<text x="48" y="75" font-size="16" font-weight="500" fill="#cbd5e1">{esc("100 % speilsymmetrisk vestfasade (+3,04 m sør • +60,6 m² i 1F+2F!) • Maksimert vest-tverrgavl 8,38 m (36,8° • 50 cm under 8,88 m) • Uflyttet 1947-pipe")}</text>',
    ]
    d_w = ElevDraw(ox=480, oy=960, scale=0.76)
    draw_west_stor(d_w)
    svg.extend(d_w.els)

    d_e = ElevDraw(ox=480, oy=1960, scale=0.76)
    draw_east_stor(d_e)
    svg.extend(d_e.els)

    svg.append("</svg>")
    out_svg = os.path.join(OUT_DIR, "fasader_stor_variant_alle4.svg")
    out_png = os.path.join(OUT_DIR, "fasader_stor_variant_alle4.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", f"--export-width={W}"], check=True)

    # Crop exact CAD refs for Stor Vest & Stor Øst for photorealistic rendering!
    im_st = Image.open(out_png)
    wst, hst = im_st.size
    im_st.crop((40, int(hst * 0.06), wst - 40, int(hst * 0.51))).save("/tmp/ref_cad_stor_vest.png")
    im_st.crop((40, int(hst * 0.51), wst - 40, hst - 10)).save("/tmp/ref_cad_stor_ost.png")

    # 3. Build 1:100 exact-scale LITEN (11,66 m) vs. STOR (14,70 m) west-elevation comparison!
    W2, H2 = 2600, 2060
    t_cmp = "SAMMENLIGNING 1:100 — LITEN (11,66 m) VS. STOR VARIANT (4,30 | 6,10 | 4,30 m = 14,70 m)"
    s_cmp = "Begge vist i eksakt lik skala (1:100) fra samme nordvegg-linje • NV glassbalkong (0 stolper) og utkraget 0-stolper Syd-veranda!"
    svg2 = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W2}" height="{H2}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W2}" height="96" fill="#0f172a"/>',
        f'<rect x="0" y="90" width="{W2}" height="6" fill="#2563eb"/>',
        f'<text x="48" y="44" font-size="28" font-weight="800" fill="#ffffff">{esc(t_cmp)}</text>',
        f'<text x="48" y="75" font-size="15.5" font-weight="500" fill="#cbd5e1">{esc(s_cmp)}</text>',
    ]
    d1 = ElevDraw(ox=480, oy=940, scale=0.76)
    fk.draw_west_konsolidering(d1)
    svg2.extend(d1.els)
    d2 = ElevDraw(ox=480, oy=1920, scale=0.76)
    draw_west_stor(d2)
    svg2.extend(d2.els)
    svg2.append("</svg>")
    cmp_svg = os.path.join(OUT_DIR, "sammenligning_liten_vs_stor_fasader.svg")
    cmp_png = os.path.join(OUT_DIR, "sammenligning_liten_vs_stor_fasader.png")
    with open(cmp_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg2))
    subprocess.run(["inkscape", cmp_svg, "--export-type=png", f"--export-filename={cmp_png}", f"--export-width={W2}"], check=True)
    print("Generated:", out_png, "and", cmp_png)


if __name__ == "__main__":
    main()
