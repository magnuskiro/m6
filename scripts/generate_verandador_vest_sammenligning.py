#!/usr/bin/env python3
"""Side-by-side architectural comparison:
  I DAG (Låst): Verandadør NV på nordveggen av tverrfløyen (Y=4,15) + 3-fags vestvindu (60+120+60)
  FORSLAG:      Sentrert 60 + 120 dobbel glassdør + 60 på vestveggen (X=-3,00) + 120×140 vindu på nordveggen

Shows zoomed 1. etg Stue/Vest-fløy floor plans (top) and Vest- + Nordfasade excerpts (bottom).
Does NOT modify any locked Konsolidering master files.

Output:
  - assets/images/drawings/sammenligning_verandador_vest.svg
"""

import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
from generate_fasader_konsolidering import (
    ElevDraw, draw_picket_railing,
    Z_EAVES, Z_RIDGE_WING, T_MAIN, WY1, WY2, W_CW, WMID, WEST_D,
)

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_stue_excerpt(pb: PlanBuilder, door_on_west: bool):
    """Zoomed 1. etg plan of Stue, Vest-fløy (X=-300..0, Y=415..822), NV/SV slate terraces, TV wall & chimney."""
    wo = 21
    wy1, wy2, wd = 415, 822, 300

    # --- Slate terraces around west wing ---
    # NV slate patio (X=-300..0, Y=240..415 excerpt)
    pb.rect(-300, 260, 300, 155, fill="#e2e8f0", stroke="#64748b", sw=1.6)
    pb.text(-150, 318, "SKIFERPLATTING NV", size=11, weight="800", fill="#334155")
    # SV sun nook (X=-300..0, Y=822..960 excerpt)
    pb.rect(-300, 822, 300, 145, fill="#e2e8f0", stroke="#64748b", sw=1.6)
    pb.text(-150, 902, "SOLKROK SV (skifer)", size=11, weight="800", fill="#334155")
    if door_on_west:
        # Continuous 1,80 m wide west slate patio linking NV & SV directly outside west French doors!
        pb.rect(-480, 260, 180, 707, fill="#dbeafe", stroke="#0284c7", sw=1.8)
        for gy in range(300, 960, 60):
            pb.line(-480, gy, -300, gy, stroke="#93c5fd", sw=0.9)
        for gx in range(-420, -300, 60):
            pb.line(gx, 260, gx, 967, stroke="#93c5fd", sw=0.9)
        pb.text(-440, 618, "NY vest-skiferplatting (1,80 m)", size=10.0, weight="800", fill="#0369a1", rotate=-90)
        pb.text(-422, 618, "(binder sammen NV + SV!)", size=8.8, weight="700", fill="#0284c7", rotate=-90)
    else:
        pb.text(-405, 618, "Plen / naturtomt vest", size=10.5, weight="700", fill="#15803d", rotate=-90)

    # --- House shell excerpt (X=-300..427, Y=260..960) ---
    # North interior zone above Stue (Walk-in Garderobe + Hall excerpt, Y=260..435)
    pb.rect(0, 260, 427, 175, fill="#f8fafc", stroke="#94a3b8", sw=1.5)
    pb.rect(wo, 260, 231, 168, fill="#ecfdf5", opacity=0.75)
    pb.text(136, 355, "Walk-in Garderobe", size=10.5, weight="700", fill="#047857")
    pb.text(335, 355, "Privat Hall", size=10.5, weight="700", fill="#475569")
    pb.wall_v(252, 260, 435, 12)

    # South interior zone below Stue (Spisestue excerpt, Y=815..960)
    pb.rect(0, 815, 427, 150, fill="#fefce8", stroke="#94a3b8", sw=1.5)
    pb.text(240, 905, "Spisestue (~14,0 m²)", size=11, weight="700", fill="#854d0e")

    # Main outer walls & West wing shell
    outer_pts = [
        (0, 260), (0, wy1), (-wd, wy1), (-wd, wy2), (0, wy2), (0, 965),
        (wo, 965), (wo, wy2 - wo), (-wd + wo, wy2 - wo), (-wd + wo, wy1 + wo), (wo, wy1 + wo), (wo, 260),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=2.6)

    # Stue interior floor tint
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.95)
    pb.rect(wo, 435, 406, 380, fill="#fffbeb", opacity=0.95)

    # Passage 120 cm along east bookcase wall
    pb.rect(268, 435, 118, 340, fill="#f1f5f9", opacity=0.80)
    pb.line(268, 435, 268, 775, stroke="#94a3b8", sw=1.5, dash="6,6")
    pb.text(327, 600, "Passasje 120 cm", size=10.5, weight="700", fill="#64748b", rotate=-90)
    pb.wardrobe(388, 450, 30, 268, "Bokhylle 2,7 m")

    # Straight existing wall Y=435 (TV wall + Glass door) & east wall X=427
    pb.wall_h(wo, 427, 435, 14, fill="#1e293b")
    pb.wall_v(427, 260, 965, 14, fill="#1e293b")
    pb.wall_h(wo, 138, 815, 14, fill="#1e293b")
    # Glass door from Privat Hall to Stue
    pb.rect(262, 427, 135, 16, fill="#e0f2fe", stroke="#0284c7", sw=1.5)
    pb.text(329, 419, "Glassdør 135 cm", size=9.0, weight="700", fill="#0369a1")

    # TV-vegg (unchanged in both!)
    pb.tv_bench(62, 446, 180, 34)

    # Original chimney + H2O fireplace (unchanged in both!)
    cx, cy = 135, 720
    pb.rect(79 - 95, 720 - 18, 95, 92, fill="#ef4444", opacity=0.09, stroke="#dc2626", sw=1.4, dash="6,4")
    pb.text(32, 748, "100 cm", size=9.5, weight="700", fill="#dc2626")
    pb.text(32, 761, "brannsone", size=8.8, weight="600", fill="#dc2626")
    pb.rect(79, 722, 56, 76, fill="#334155", stroke="#0f172a", sw=2.0, rx=2)
    pb.rect(87, 731, 40, 56, fill="#f97316", stroke="#9a3412", sw=1.4, rx=2)
    pb.text(107, 762, "PEIS", size=9.5, weight="800", fill="#ffffff")
    pb.rect(cx, cy, 95, 55, fill="#b45309", stroke="#78350f", sw=2.6)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.8)
    pb.text(cx + 47, cy - 8, "Orig. pipe", size=9.5, weight="700", fill="#9a3412")

    # Existing south window of west wing (M12×14: X=-210..-90, Y=822 — unchanged in both!)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)
    # Main wall west windows (Garderobe M6×14 & Spisestue M12×14 excerpt)
    pb.window_v(wo / 2, 305, 365, wo)
    pb.window_v(wo / 2, 880, 955, wo)

    # --- DIFFERENCES: DOORS, WINDOWS & FURNITURE ---
    if not door_on_west:
        # CURRENT: 3-bay window on west wall (475..535, 559..679, 703..763) + Verandadør NV on north wall (-185..-85)
        pb.window_v(-wd + wo / 2, 475, 535, wo)
        pb.window_v(-wd + wo / 2, 559, 679, wo)
        pb.window_v(-wd + wo / 2, 703, 763, wo)
        pb.door(-185, wy1 + wo / 2, 100, "h_right_up", wall_t=wo)
        pb.text(-135, 294, "Verandadør NV (100 cm)", size=9.5, weight="800", fill="#0369a1")

        # Current 3+2+2 furniture
        # 3-seter along west wall
        pb.rect(-268, 492, 80, 210, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
        pb.rect(-268, 492, 22, 210, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
        pb.text(-218, 597, "3-seter", size=10, weight="700", fill="#475569", rotate=-90)
        # 2-seter along south wall
        pb.rect(-194, 712, 160, 80, fill="#ffffff", stroke="#475569", sw=2.0, rx=6)
        pb.rect(-194, 770, 160, 22, fill="#e2e8f0", stroke="#64748b", sw=1.4, rx=3)
        pb.text(-114, 746, "2-seter", size=10, weight="700", fill="#475569")
        # 2 chairs + coffee table
        pb.rect(-90, 524, 68, 68, fill="#ffffff", stroke="#475569", sw=1.8, rx=8)
        pb.rect(-90, 524, 68, 17, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=4)
        pb.text(-56, 569, "Stol", size=9.0, weight="700", fill="#475569")
        pb.rect(48, 594, 68, 68, fill="#ffffff", stroke="#475569", sw=1.8, rx=8)
        pb.rect(99, 594, 17, 68, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=4)
        pb.text(74, 631, "Stol", size=9.0, weight="700", fill="#475569")
        pb.coffee_table(-146, 612, 110, 60)

        # Flow path to north door
        pts = [(266, 554), (46, 554), (-30, 480), (-135, 480), (-135, 436)]
        d_str = " ".join([f"M {pb.p(*pts[0])[0]:.1f} {pb.p(*pts[0])[1]:.1f}"] +
                         [f"L {pb.p(*pt)[0]:.1f} {pb.p(*pt)[1]:.1f}" for pt in pts[1:]])
        pb.path(d_str, stroke="#0d9488", sw=2.0, dash="6,4")
        ax, ay = pb.p(-135, 436)
        pb.path(f"M {ax - 6:.1f} {ay + 9:.1f} L {ax:.1f} {ay:.1f} L {ax + 6:.1f} {ay + 9:.1f}", stroke="#0d9488", sw=2.0)
        pb.text(-28, 470, "Passasje NV (~90 cm)", size=8.5, weight="700", fill="#0f766e")

    else:
        # PROPOSED: Centered 60 + 120 DOUBLE FRENCH DOOR + 60 on west wall (X=-300) + symmetric 120×140 window on north wall!
        pb.window_v(-wd + wo / 2, 475, 535, wo)
        pb.window_v(-wd + wo / 2, 703, 763, wo)
        # Double outward-swinging French door (120 cm: Y=559..679 -> two 60 cm leaves swinging outward west!)
        pb.rect(-wd - 2, 559, wo + 4, 120, fill="#ffffff", stroke="#0284c7", sw=1.6)
        # Upper leaf (hinged at Y=559, swings outward west to X=-360)
        pb.line(-wd, 559, -wd - 60, 559, stroke="#0284c7", sw=3.0)
        p1x, p1y = pb.p(-wd - 60, 559)
        p2x, p2y = pb.p(-wd, 619)
        pb.path(f"M {p1x:.1f} {p1y:.1f} A 60 60 0 0 0 {p2x:.1f} {p2y:.1f}", stroke="#0284c7", sw=1.6, dash="5,4")
        # Lower leaf (hinged at Y=679, swings outward west to X=-360)
        pb.line(-wd, 679, -wd - 60, 679, stroke="#0284c7", sw=3.0)
        p3x, p3y = pb.p(-wd - 60, 679)
        pb.path(f"M {p3x:.1f} {p3y:.1f} A 60 60 0 0 1 {p2x:.1f} {p2y:.1f}", stroke="#0284c7", sw=1.6, dash="5,4")
        pb.text(-342, 536, "NY dobbeldør", size=8.6, weight="800", fill="#0369a1")
        pb.text(-342, 549, "120 × 230 cm", size=8.0, weight="700", fill="#0284c7")

        # Symmetric M12×14 window on north wall of west wing (X=-210..-90, mirrors south wall 100 %!)
        pb.window_h(-210, -90, wy1 + wo / 2, wo)
        pb.text(-150, 392, "NYTT 120×140 vindu (speiler sør!)", size=9.2, weight="800", fill="#047857")

        # REVISED FURNITURE LAYOUT (3-seter sør + 2-seter langs helt fri nordvegg + 2 stoler øst -> rett siktlinje & ganglinje mot vestdøra!)
        # 3-seter sofa (210×80) langs SØRVEGGEN (X=-258..-48, Y=712..792 — 24 cm klar av brannsone!)
        pb.rect(-258, 712, 210, 80, fill="#ffffff", stroke="#047857", sw=2.0, rx=6)
        pb.rect(-258, 770, 210, 22, fill="#d1fae5", stroke="#059669", sw=1.4, rx=3)
        pb.line(-188, 712, -188, 770, stroke="#a7f3d0", sw=1.2)
        pb.line(-118, 712, -118, 770, stroke="#a7f3d0", sw=1.2)
        pb.text(-153, 746, "3-seter (2,10 m)", size=10, weight="800", fill="#065f46")

        # 2-seter sofa (168×78) langs den nå HELT FRIE NORDVEGGEN av vest-fløyen (X=-258..-90, Y=446..524)!
        pb.rect(-258, 446, 168, 78, fill="#ffffff", stroke="#047857", sw=2.0, rx=6)
        pb.rect(-258, 446, 168, 22, fill="#d1fae5", stroke="#059669", sw=1.4, rx=3)
        pb.line(-174, 468, -174, 524, stroke="#a7f3d0", sw=1.2)
        pb.text(-174, 496, "2-seter (nordvegg fri!)", size=9.5, weight="800", fill="#065f46")

        # 2 lenestoler (68×68) på østsiden (vendt vest mot kveldssola/døra + peis!)
        pb.rect(60, 510, 68, 68, fill="#ffffff", stroke="#475569", sw=1.8, rx=8)
        pb.rect(111, 510, 17, 68, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=4)
        pb.text(85, 548, "Stol", size=9.0, weight="700", fill="#475569")
        pb.rect(60, 650, 68, 68, fill="#ffffff", stroke="#475569", sw=1.8, rx=8)
        pb.rect(111, 650, 17, 68, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=4)
        pb.text(85, 688, "Stol", size=9.0, weight="700", fill="#475569")

        # Sofabord (100×58) sentrert litt øst så 105 cm fri sone rett foran vestdøra!
        pb.coffee_table(-128, 590, 100, 58)

        # Straight dramatic sightline & passage from Hall/Kjøkken -> West French door!
        s1x, s1y = pb.p(266, 619)
        s2x, s2y = pb.p(-20, 619)
        s3x, s3y = pb.p(-140, 560)
        s4x, s4y = pb.p(-296, 619)
        pb.path(f"M {s1x:.1f} {s1y:.1f} L {s2x:.1f} {s2y:.1f}", stroke="#0284c7", sw=2.0, dash="6,4")
        pb.path(f"M {s2x:.1f} {s2y:.1f} Q {s3x:.1f} {s3y:.1f} {s4x:.1f} {s4y:.1f}", stroke="#0284c7", sw=2.0, dash="6,4")
        pb.path(f"M {s4x + 9:.1f} {s4y - 6:.1f} L {s4x:.1f} {s4y:.1f} L {s4x + 9:.1f} {s4y + 6:.1f}", stroke="#0284c7", sw=2.0)
        pb.text(-162, 550, "Rett ut mot kveldssol vest!", size=8.6, weight="800", fill="#0369a1")


def draw_west_wing_elev(d: ElevDraw, door_on_west: bool):
    """Zoomed Vestfasade excerpt centered on the 32,7° West Cross-Gable (Y=280..950)."""
    d.rect(260, -820, 700, 820, fill="#f0f9ff", opacity=0.45)
    d.rect(260, 0, 700, 34, fill="#dcfce7", opacity=0.8)
    d.line(260, 0, 960, 0, stroke="#15803d", sw=3)

    # Background main wall & dark roof
    d.rect(280, -Z_EAVES, 660, Z_EAVES, fill="#ffffff", stroke="#334155", sw=2.0)
    d.siding(280, -Z_EAVES, 660, Z_EAVES - 40)
    d.rect(280, -40, 660, 40, fill="#475569", stroke="#1e293b", sw=1.4)
    d.rect(280, -805, 660, 805 - Z_EAVES, fill="#1e293b", stroke="#0f172a", sw=2.0)
    # Chimney behind valley
    d.rect(720, -805, 55, 100, fill="#7c2d12", stroke="#431407", sw=2.0)
    # Neighboring main-wall windows (Garderobe M6×14 left, Spisestue/Sofastue M12×14 right)
    d.kors_win(305, -270, 60, 140, single=True)
    d.kors_win(305, -550, 60, 140, single=True)
    d.kors_win(860, -270, 60, 140, single=True)   # partial crop hint
    d.kors_win(860, -550, 60, 140, single=True)

    # 1F West wing wall (Y=415..822)
    d.rect(WY1, -320, W_CW, 320, fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(WY1, -320, W_CW, 280)
    d.rect(WY1, -40, W_CW, 40, fill="#475569", stroke="#1e293b", sw=1.5)

    # 1F West openings: 60 + 120 WINDOW + 60 vs 60 + 120 DOUBLE FRENCH DOOR + 60!
    d.kors_win(475, -270, 60, 140, single=True)
    d.kors_win(703, -270, 60, 140, single=True)
    if not door_on_west:
        d.kors_win(559, -270, 120, 140, single=False)
        d.text(WMID, -92, "3-fags vindu (60 + 120 + 60)", size=11, weight="800", fill="#475569")
    else:
        d.french_door_kors(559, -270, 120, 228)
        d.rect(WY1 - 15, -22, W_CW + 30, 22, fill="#64748b", stroke="#334155", sw=1.4)
        d.text(WMID, -7, "Sammenhengende skiferplatting langs vestveggen", size=9.5, weight="700", fill="#ffffff")
        d.text(WMID, 24, "60 + 120 dobbeldør + 60 (100 % linjert m/ 2.etg!)", size=10.5, weight="800", fill="#0369a1")

    # 2F Covered West veranda (100 % identical in both!)
    d.rect(WY1, -Z_EAVES, W_CW, Z_EAVES - 320, fill="#e2e8f0", opacity=0.38, stroke="#334155", sw=1.2)
    d.french_door_kors(554, -550, 130, 228)
    d.rect(WY1 - 4, -320, W_CW + 8, 22, fill="#ffffff", stroke="#0f172a", sw=2.0)
    d.rect(WY1 + 4, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(WY2 - 22, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, WY1 + 22, WY2 - 22, 320, 102)

    # 32,7° West cross-gable triangle
    z_rw = -Z_RIDGE_WING
    z_ov_w = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(WY1 - 60, z_ov_w), (WMID, z_rw), (WY2 + 60, z_ov_w)], fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.poly([(WY1 - 64, z_ov_w + 2), (WMID, z_rw - 15), (WY2 + 64, z_ov_w + 2),
            (WY2 + 52, z_ov_w + 12), (WMID, z_rw + 4), (WY1 - 52, z_ov_w + 12)],
           fill="#1e293b", stroke="#0f172a", sw=2)


def draw_north_wing_elev(d: ElevDraw, door_on_west: bool):
    """Zoomed Nordfasade excerpt of the 3,00 m projecting West wing (left side of north facade)."""
    d.rect(-40, -680, 440, 680, fill="#f0f9ff", opacity=0.45)
    d.rect(-40, 0, 440, 34, fill="#dcfce7", opacity=0.8)
    d.line(-40, 0, 400, 0, stroke="#15803d", sw=3)

    # West wing roof slope seen from North (X=0..300)
    z_rw = -Z_RIDGE_WING
    z_ov_w = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(0, -Z_EAVES), (300 + 60, -Z_EAVES), (300 + 60, z_ov_w), (0, z_ov_w)], fill="#1e293b", stroke="#0f172a", sw=2.0)
    # 1F North side wall of west wing (X=0..300)
    d.rect(0, -320, WEST_D, 320, fill="#ffffff", stroke="#0f172a", sw=2.6)
    d.siding(0, -320, WEST_D, 280)
    d.rect(0, -40, WEST_D, 40, fill="#475569", stroke="#1e293b", sw=1.4)
    # 2F Covered veranda open north side
    d.rect(0, -Z_EAVES, WEST_D, Z_EAVES - 320, fill="#e2e8f0", opacity=0.35, stroke="#334155", sw=1.2)
    d.rect(-4, -320, WEST_D + 8, 22, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.rect(WEST_D - 22, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, 0, WEST_D - 22, 320, 102)
    # Slate NV patio on ground
    d.rect(0, -20, WEST_D + (60 if door_on_west else 0), 20, fill="#64748b", stroke="#334155", sw=1.2)

    if not door_on_west:
        # Current: Verandadør NV (100 cm) on north wall of wing
        d.solid_door(100, -270, 100, 230, glass_top=True)
        d.text(150, 24, "Verandadør NV (100 cm)", size=10.5, weight="800", fill="#0369a1")
    else:
        # Proposed: Symmetric M12×14 korspost window on north wall of wing!
        d.kors_win(90, -270, 120, 140, single=False)
        d.text(150, 24, "NYTT 120×140 vindu (speiler sør!)", size=10.2, weight="800", fill="#047857")


def main():
    W, H = 2640, 1860
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="120" fill="#0f172a"/>',
        f'<rect x="0" y="114" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="48" y="52" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — SAMMENLIGNING: VERANDADØR PÅ NORDVEGG VS. VESTVEGG (TVERRFLØY)")}</text>',
        f'<text x="48" y="92" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Vurdering av å flytte verandadøra fra nordveggen (NV) til sentrert 60 + 120 dobbeldør + 60 på vestveggen • Plan 1. etg + Vest- & Nordfasade")}</text>',

        # Column headers
        f'<rect x="40" y="142" width="1250" height="54" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="2" rx="8"/>',
        f'<text x="665" y="177" font-size="22" font-weight="800" fill="#334155" text-anchor="middle">{esc("I DAG (LÅST): Verandadør på nordvegg + 3-fags vindu i vest")}</text>',
        f'<rect x="1350" y="142" width="1250" height="54" fill="#ecfdf5" stroke="#059669" stroke-width="2" rx="8"/>',
        f'<text x="1975" y="177" font-size="22" font-weight="800" fill="#065f46" text-anchor="middle">{esc("FORSLAG: Sentrert 60 + 120 dobbeldør + 60 i vest + 120×140 vindu nord")}</text>',
        f'<line x1="1320" y1="142" x2="1320" y2="1740" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]

    # Top row: Zoomed 1. etg plans (scale 1.0 = 1 px/cm -> X=-480..427 fits in 907 px!)
    pb_l = PlanBuilder(ox=680, oy=50)
    draw_stue_excerpt(pb_l, door_on_west=False)
    svg.extend(pb_l.els)

    pb_r = PlanBuilder(ox=2010, oy=50)
    draw_stue_excerpt(pb_r, door_on_west=True)
    svg.extend(pb_r.els)

    # Bottom row headers
    svg.append(f'<text x="485" y="1090" font-size="16" font-weight="800" fill="#334155" text-anchor="middle">FASADE VEST — Tverrgavl (I dag)</text>')
    svg.append(f'<text x="1085" y="1090" font-size="16" font-weight="800" fill="#334155" text-anchor="middle">FASADE NORD — Vest-fløy</text>')
    svg.append(f'<text x="1795" y="1090" font-size="16" font-weight="800" fill="#065f46" text-anchor="middle">FASADE VEST — Tverrgavl (Forslag: 60+120 dør+60)</text>')
    svg.append(f'<text x="2395" y="1090" font-size="16" font-weight="800" fill="#065f46" text-anchor="middle">FASADE NORD — Vest-fløy</text>')

    # Bottom row: West & North facade excerpts (scale 0.72)
    el_wl = ElevDraw(ox=40, oy=1695, scale=0.72)
    draw_west_wing_elev(el_wl, door_on_west=False)
    svg.extend(el_wl.els)

    el_nl = ElevDraw(ox=920, oy=1695, scale=0.72)
    draw_north_wing_elev(el_nl, door_on_west=False)
    svg.extend(el_nl.els)

    el_wr = ElevDraw(ox=1350, oy=1695, scale=0.72)
    draw_west_wing_elev(el_wr, door_on_west=True)
    svg.extend(el_wr.els)

    el_nr = ElevDraw(ox=2230, oy=1695, scale=0.72)
    draw_north_wing_elev(el_nr, door_on_west=True)
    svg.extend(el_nr.els)

    # Bottom comparison summary bar
    svg.append(f'<rect x="40" y="1750" width="2560" height="86" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="70" y="1784" font-size="16" font-weight="700" fill="#1e293b">{esc("• I DAG: 3-seter fritt langs vestvindu + 2-seter sør + 2 stoler (null trafikk gjennom sofasonen) • Verandadør rett ut på NV-platting.")}</text>')
    svg.append(f'<text x="70" y="1814" font-size="16" font-weight="700" fill="#065f46">{esc("• FORSLAG: Dobbeldør 120×230 rett under 2.etg verandadør + rett siktlinje mot kveldssola i vest • Nordvegg i fløyen blir 100 % fri til 2-seter + nytt 120×140 vindu (speiler sør) • Sammenhengende skiferplatting rundt hele vest- og sørsiden.")}</text>')
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "sammenligning_verandador_vest.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
