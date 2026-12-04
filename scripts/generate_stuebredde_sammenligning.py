#!/usr/bin/env python3
"""Visual 2x2 architectural plan comparison of West Wing (Stue) width options:
  0. REFERANSE — I DAG (Konsolidering):  4,07 m mur -> 3,65 m innv. (Y=4,15..8,22, 32,7°)
  A. ALT A — Utvide +65 cm NORDover:     4,72 m mur -> 4,30 m innv. (Y=3,50..8,22, 32,7°)
  B. ALT B — Sentrert 5,00 m (25° tak):  5,00 m mur -> 4,58 m innv. (Y=3,33..8,33, 25°)
  C. ALT C — Utvide +45 cm SØRover:      4,52 m mur -> 4,10 m innv. (Y=4,15..8,67, 25°)

Shows exact 1:1 furniture, +20 cm exterior insulation envelope, existing 1946 foundation/walls,
projected roof valley vs. original brick chimney clearance, Walk-in Garderobe impact,
and remaining clearance to Spisestue west window (Y=9,20..10,40).

Does NOT modify any locked Konsolidering master drawings.

Outputs:
  - assets/images/drawings/sammenligning_stuebredde_vest.svg
  - assets/images/drawings/sammenligning_stuebredde_vest.png
"""

import math
import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
A_MAIN = math.radians(32.7)


def draw_panel_plan(pb: PlanBuilder, cfg: dict):
    """Draw zoomed 1. etg Stue + Vest-fløy + Garderobe + Spisestue excerpt in 1:1 cm coordinates."""
    wo = 21
    wd = 300
    wy1 = cfg["wy1"]
    wy2 = cfg["wy2"]
    deg = cfg["deg"]
    W = wy2 - wy1
    yc = (wy1 + wy2) / 2.0
    innv = W - 2 * wo
    ext_iso = 20  # 20 cm utvendig etterisolering + kledning utenpå stamme

    # Clip region coordinates: X in [-470, 440], Y in [245, 1065]
    y_top = 248
    y_bot = 1065

    # --- 1. Slate terraces around west wing ---
    # Continuous 1,50 m west slate patio
    pb.rect(-450, y_top, 150, y_bot - y_top, fill="#e2e8f0", stroke="#94a3b8", sw=1.4)
    for gy in range(y_top + 48, y_bot, 56):
        pb.line(-450, gy, -300, gy, stroke="#cbd5e1", sw=0.8)
    pb.text(-422, yc, "Skifer vest (1,50 m)", size=9.2, weight="700", fill="#475569", rotate=-90)

    # NV slate patio
    pb.rect(-300, y_top, 300, wy1 - y_top, fill="#e2e8f0", stroke="#94a3b8", sw=1.4)
    if wy1 - y_top >= 85:
        pb.text(-150, (y_top + wy1) / 2 - 4, "SKIFER NV", size=10.5, weight="800", fill="#475569")

    # SV sun nook
    pb.rect(-300, wy2, 300, y_bot - wy2, fill="#e2e8f0", stroke="#94a3b8", sw=1.4)
    pb.text(-150, (wy2 + y_bot) / 2 + 18, "SOLKROK SV", size=10.5, weight="800", fill="#475569")

    # --- 2. Interior base zones ---
    # North zone above Stue (Garderobe + Privat Hall)
    stue_ny = cfg["stue_ny"]  # Interior north wall of Stue (centerline)
    jog_x = cfg.get("jog_x", None)  # Optional L-step back to Y=435 at X=jog_x (keeps L-shaped Walk-in!)
    pb.rect(0, y_top, 427, stue_ny - y_top, fill="#f8fafc", stroke="#94a3b8", sw=1.2)
    pb.rect(wo, 258, 231, stue_ny - 258, fill="#ecfdf5", opacity=0.88)
    if jog_x is not None:
        pb.rect(jog_x, stue_ny, 252 - jog_x, 435 - stue_ny, fill="#ecfdf5", opacity=0.88)
    pb.rect(252, y_top, 175, 435 - y_top, fill="#f8fafc", opacity=0.92)

    # Spisestue south zone
    pb.rect(0, 775, 427, y_bot - 775, fill="#fefce8", stroke="#94a3b8", sw=1.2)
    pb.text(255, 975, "Spisestue (~14,0 m²)", size=11, weight="700", fill="#854d0e")
    # Dining table excerpt (just north end for scale)
    pb.rect(146, 912, 168, 86, fill="#ffffff", stroke="#a16207", sw=1.5, rx=4)
    pb.text(230, 959, "Spisebord 8 pers.", size=9.2, weight="700", fill="#854d0e")

    # Stue interior floor
    pb.rect(-wd + wo, wy1 + wo, wd, (wy2 - wo) - (wy1 + wo), fill="#fffbeb", opacity=0.96)
    if jog_x is not None:
        pb.rect(wo, stue_ny, jog_x - wo, max(wy2 - wo, 815) - stue_ny, fill="#fffbeb", opacity=0.96)
        pb.rect(jog_x, 435, 252 - jog_x, max(wy2 - wo, 815) - 435, fill="#fffbeb", opacity=0.96)
    else:
        pb.rect(wo, stue_ny, 252 - wo, max(wy2 - wo, 815) - stue_ny, fill="#fffbeb", opacity=0.96)
    pb.rect(252, 435, 427 - 252, 775 - 435, fill="#fffbeb", opacity=0.96)

    # Passage 120 cm along east bookcase wall
    pb.rect(268, 435, 118, 340, fill="#f1f5f9", opacity=0.78)
    pb.line(268, 435, 268, 775, stroke="#94a3b8", sw=1.4, dash="6,6")
    pb.text(327, 602, "Passasje 120 cm", size=10.0, weight="700", fill="#64748b", rotate=-90)
    pb.wardrobe(388, 450, 30, 268, "Bokhylle 2,7 m")

    # --- 3. +20 cm Exterior Insulation Envelope (cyan dashed OUTSIDE frame!) ---
    iso_pts = [
        (-ext_iso, y_top),
        (-ext_iso, wy1 - ext_iso),
        (-wd - ext_iso, wy1 - ext_iso),
        (-wd - ext_iso, wy2 + ext_iso),
        (-ext_iso, wy2 + ext_iso),
        (-ext_iso, y_bot),
    ]
    d_iso = " ".join(
        [f"M {pb.p(*iso_pts[0])[0]:.1f} {pb.p(*iso_pts[0])[1]:.1f}"]
        + [f"L {pb.p(*pt)[0]:.1f} {pb.p(*pt)[1]:.1f}" for pt in iso_pts[1:]]
    )
    pb.path(d_iso, stroke="#0284c7", sw=2.2, dash="7,5")
    # Label exterior insulation on west-south corner
    pb.text(-wd - 24, wy2 + 36, "+20 cm utv. isol.", size=8.4, weight="800", fill="#0369a1", anchor="start")

    # --- 4. Main outer walls (timber frame / foundation edge) ---
    outer_pts = [
        (0, y_top), (0, wy1), (-wd, wy1), (-wd, wy2), (0, wy2), (0, y_bot),
        (wo, y_bot), (wo, wy2 - wo), (-wd + wo, wy2 - wo), (-wd + wo, wy1 + wo), (wo, wy1 + wo), (wo, y_top),
    ]
    pb.poly(outer_pts, fill="#334155", stroke="#0f172a", sw=2.4)

    # --- 5. Existing 1946 foundation & wall overlay (orange dashed) ---
    # Existing 1946 west bump-out foundation: X=-228..0, Y=415..822
    pb.line(-228, 415, 0, 415, stroke="#ea580c", sw=2.1, dash="8,4", opacity=0.85)
    pb.line(-228, 415, -228, 822, stroke="#ea580c", sw=2.1, dash="8,4", opacity=0.85)
    pb.line(-228, 822, 0, 822, stroke="#ea580c", sw=2.1, dash="8,4", opacity=0.85)
    # Existing Y=435 load-bearing wall
    pb.line(wo, 435, 427, 435, stroke="#ea580c", sw=1.9, dash="8,4", opacity=0.75)

    # --- 6. Interior walls & Garderobe impact ---
    pb.wall_h(wo, 252, 258, 12)  # Stair south wall (Y=258)
    pb.wall_v(252, y_top, 435, 12)  # Hall / Garderobe wall
    pb.wall_v(427, y_top, y_bot, 14, fill="#1e293b")  # Center ridge wall

    if jog_x is not None:
        # USER PROPOSAL (L-step at X=1,00 m): north wall continues east at stue_ny only to jog_x, then steps south to kept Y=435!
        pb.wall_h(wo, jog_x, stue_ny, 14, fill="#1e293b")
        pb.wall_v(jog_x, stue_ny, 435, 14, fill="#1e293b")
        pb.wall_h(jog_x, 427, 435, 14, fill="#1e293b")
        # Show clean 100 cm entrance opening from Privat Hall (Y=266..366, clear north of 58 cm wardrobe!)
        pb.rect(252 - 6, 266, 12, 100, fill="#f8fafc")
        pb.line(252, 266, 252, 366, stroke="#059669", sw=2.0, dash="5,4")
        pb.text(266, 316, "Åpning 100 cm", size=7.6, weight="800", fill="#047857", rotate=-90)
        # Short steel beam only across X=21..jog_x (only ~0,8 m span!)
        pb.line(wo, 435, jog_x, 435, stroke="#7c3aed", sw=2.4, dash="5,4")
        pb.text((wo + jog_x) / 2, 428, f"Drager {(jog_x-wo)/100:.1f} m", size=7.4, weight="800", fill="#6d28d9")
        # L-shaped Walk-in Garderobe (~3,2 m²): 24 cm hooks/shoes north + 135×58 cm wardrobe SE behind TV + 82 cm walking floor!
        pb.rect(28, 265, 210, 24, fill="#f8fafc", stroke="#64748b", sw=1.2, rx=2)
        pb.text(133, 280, "Knagger / grunne skohyller (2,1 m)", size=7.6, weight="700", fill="#475569")
        pb.rect(28, 294, 38, 60, fill="#ffffff", stroke="#475569", sw=1.3, rx=3)
        pb.text(47, 324, "Benk", size=7.4, weight="700", fill="#475569", rotate=-90)
        skap_w = 244 - (jog_x + 9)
        pb.wardrobe(jog_x + 9, 370, skap_w, 58, f"Skap {skap_w:.0f} × 58 cm")
        pb.text(154, 322, "L-formet Walk-in ~3,2 m²", size=8.4, weight="800", fill="#047857")
        pb.text(154, 336, "(82 cm fri gang foran skap)", size=7.6, weight="700", fill="#059669")
        # Full 144 cm TV bench centered on kept 152 cm Y=435 wall (fits 65" TV!)
        tv_w = min(144, 244 - jog_x)
        pb.tv_bench(jog_x + (250 - jog_x - tv_w) / 2, 446, tv_w, 32)
        pb.text(jog_x + (250 - jog_x) / 2, 491, '1,52 m vegg (65" TV)', size=7.6, weight="800", fill="#0f172a")
    elif cfg["north_moved"]:
        # TV wall moved north to flush with new wy1 + 14 (straight north wall of Stue!)
        pb.wall_h(wo, 252, stue_ny, 14, fill="#1e293b")
        # Steel beam across X=0..252 at old Y=435 (dashed purple)
        pb.line(wo, 435, 252, 435, stroke="#7c3aed", sw=2.4, dash="5,4")
        pb.text(136, 428, "Ståldrager (bæring)", size=8.0, weight="800", fill="#6d28d9")
        g_depth = stue_ny - 266
        g_m2 = (stue_ny - 258) / 100.0 * 2.25
        if g_depth >= 115:
            # Compact WALK-IN Garderobe (2,9 m² — 54 cm wardrobe + 68 cm floor + west bench!)
            pb.wardrobe(28, stue_ny - 61, 208, 52, "Garderobeskap 2,1 m")
            pb.rect(28, 266, 38, stue_ny - 331, fill="#ffffff", stroke="#475569", sw=1.3, rx=3)
            pb.text(47, (266 + stue_ny - 65) / 2, "Benk", size=7.6, weight="700", fill="#475569", rotate=-90)
            pb.text(154, 294, f"Kompakt Walk-in {g_m2:.1f} m²", size=8.6, weight="800", fill="#047857")
            pb.text(154, 308, "(1,31 × 2,25 m • uten vindu)", size=7.6, weight="700", fill="#059669")
        else:
            # Built-in wardrobe niche opening east into Hall
            pb.wardrobe(32, 270, 206, max(54, g_depth - 16), f"Garderobenisje {g_m2:.1f} m² (mot Hall)")
        # Hall south wall / Glass door stays at Y=435 from X=252..427
        pb.wall_h(252, 427, 435, 14, fill="#1e293b")
        # Short return wall connecting X=252 from stue_ny down to 435 is already wall_v(252)
        pb.tv_bench(62, stue_ny + 11, 178, 32)
    else:
        # Original straight Y=435 wall + full 3,7 m² Walk-in Garderobe preserved 100 %!
        pb.wall_h(wo, 427, 435, 14, fill="#1e293b")
        pb.wardrobe(28, 368, 208, 56, "Garderobeskap 2,1 m")
        pb.rect(28, 268, 42, 94, fill="#ffffff", stroke="#475569", sw=1.3, rx=3)
        pb.text(49, 315, "Benk", size=8.0, weight="700", fill="#475569", rotate=-90)
        pb.text(154, 326, "Walk-in Garderobe", size=9.2, weight="800", fill="#047857")
        pb.text(154, 341, "3,7 m² (URØRT!)", size=8.6, weight="800", fill="#059669")
        # Garderobe west window (M6×14: Y=305..365) preserved!
        pb.window_v(wo / 2, 305, 365, wo)
        pb.tv_bench(62, stue_ny + 11, 178, 32)

    # Privat Hall label + Glass door
    pb.text(338, 345, "Privat Hall", size=9.8, weight="700", fill="#475569")
    pb.rect(275, 428, 136, 14, fill="#e0f2fe", stroke="#0284c7", sw=1.5)
    pb.text(343, 420, "Glassdør 135", size=8.4, weight="700", fill="#0369a1")

    # South SW masonry wall next to chimney
    if wy2 <= 835:
        pb.wall_v(138, 775, 815, 14, fill="#334155")
        pb.wall_h(wo, 138, 815, 14, fill="#334155")
    else:
        # In Alt C (wy2=867), old Y=815 masonry wall is removed so Stue opens cleanly south!
        pb.line(wo, 815, 138, 815, stroke="#ea580c", sw=1.6, dash="5,4", opacity=0.7)
        pb.text(78, 834, "Fjernet mur (åpner!)", size=7.8, weight="700", fill="#c2410c")

    # --- 7. Original chimney + H2O fireplace ---
    cx, cy = 135, 720
    pb.rect(79 - 95, 720 - 18, 95, 92, fill="#ef4444", opacity=0.08, stroke="#dc2626", sw=1.2, dash="5,4")
    pb.rect(79, 722, 56, 76, fill="#334155", stroke="#0f172a", sw=1.8, rx=2)
    pb.rect(87, 731, 40, 56, fill="#f97316", stroke="#9a3412", sw=1.2, rx=2)
    pb.text(107, 763, "PEIS", size=9.0, weight="800", fill="#ffffff")
    pb.rect(cx, cy, 95, 55, fill="#b45309", stroke="#78350f", sw=2.4)
    pb.rect(cx + 12, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(cx + 54, cy + 12, 28, 31, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.text(cx + 48, cy + 69, "Orig. pipe", size=9.0, weight="800", fill="#9a3412")

    # --- 8. Projected Roof Valley (kilrenne) & Ridge over plan (dashed royal blue!) ---
    a_wing = math.radians(deg)
    x_stop = (W / 2.0) * math.tan(a_wing) / math.tan(A_MAIN)
    # Cross-gable ridge + 2 valleys
    pb.line(-wd, yc, x_stop, yc, stroke="#2563eb", sw=1.8, dash="10,5", opacity=0.80)
    pb.line(0, wy1, x_stop, yc, stroke="#2563eb", sw=2.2, dash="7,4", opacity=0.90)
    pb.line(0, wy2, x_stop, yc, stroke="#2563eb", sw=2.2, dash="7,4", opacity=0.90)
    # Annotate roof pitch & pipe clearance right by south valley
    pb.text(x_stop - 8, yc - 10, f"Møne {deg:.1f}°" if deg != 25.0 else "Møne 25°", size=8.2, weight="800", fill="#1d4ed8", anchor="end")
    # Clearance callout between south valley and chimney NW corner (135, 720)
    yv_pipe = wy2 - min(135, x_stop) * (math.tan(A_MAIN) / math.tan(a_wing))
    pb.line(135, yv_pipe, 135, 720, stroke="#059669", sw=2.2)
    pb.rect(142, (yv_pipe + 720) / 2 - 9, 80, 17, fill="#ffffff", stroke="#059669", sw=1.1, rx=4)
    pb.text(182, (yv_pipe + 720) / 2 + 3, f"Pipe: +{cfg['pipe_cm']} cm", size=8.4, weight="800", fill="#047857")

    # --- 9. Doors & Windows (4 like M16×23 = 160 cm centered on west wing!) ---
    d_y1 = yc - 80
    d_y2 = yc + 80
    # 160 cm double veranda door on west wall
    pb.rect(-wd, d_y1, wo, 160, fill="#ffffff", stroke="#334155", sw=1.8)
    pb.line(-wd + wo / 2, d_y1, -wd + wo / 2, d_y2, stroke="#0284c7", sw=2.8)
    pb.line(-wd, d_y1, -wd - 78, d_y1, stroke="#334155", sw=2.2)
    pb.line(-wd, d_y2, -wd - 78, d_y2, stroke="#334155", sw=2.2)
    px_d, py_d1 = pb.p(-wd, d_y1)
    _, py_d2 = pb.p(-wd, d_y2)
    pb.path(f"M {px_d - 78:.1f} {py_d1:.1f} A 78 78 0 0 0 {px_d:.1f} {py_d1 + 78:.1f}", stroke="#64748b", sw=1.3, dash="4,4")
    pb.path(f"M {px_d - 78:.1f} {py_d2:.1f} A 78 78 0 0 1 {px_d:.1f} {py_d2 - 78:.1f}", stroke="#64748b", sw=1.3, dash="4,4")
    pb.text(-wd - 48, d_y1 - 14, "M16×23", size=8.2, weight="800", fill="#0369a1")

    # Side windows (M6×14 = 60 cm each, 16 cm post from 160 cm door — or slightly wider spacing on 4,7–5,0 m wings!)
    post = 16 if W <= 420 else (24 if W <= 480 else 30)
    pb.window_v(-wd + wo / 2, d_y1 - post - 60, d_y1 - post, wo)
    pb.window_v(-wd + wo / 2, d_y2 + post, d_y2 + post + 60, wo)

    # Symmetric 120×140 north & south windows of west wing
    pb.window_h(-210, -90, wy1 + wo / 2, wo)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)

    # Spisestue west window (FIXED 1947 position: Y = 920..1040!)
    pb.window_v(wo / 2, 920, 1040, wo)
    pb.text(28, 980, "SV-vindu", size=8.2, weight="700", fill="#334155", anchor="start")
    pb.text(28, 992, "(Y=9,20)", size=7.6, weight="600", fill="#64748b", anchor="start")

    # Explicit clearance callout from exterior-insulated south corner (wy2 + 20) to SV window (920)!
    sv_iso_gap = 920 - (wy2 + ext_iso)
    gap_col = "#dc2626" if sv_iso_gap < 45 else "#059669"
    pb.line(-38, wy2 + ext_iso, -38, 920, stroke=gap_col, sw=2.2)
    pb.line(-46, wy2 + ext_iso, -30, wy2 + ext_iso, stroke=gap_col, sw=2.0)
    pb.line(-46, 920, -30, 920, stroke=gap_col, sw=2.0)
    pb.text(-52, (wy2 + ext_iso + 920) / 2 + 3, f"{sv_iso_gap:.0f} cm", size=9.2, weight="800", fill=gap_col, anchor="end")

    # --- 10. IDENTICAL 1:1 FURNITURE (so width difference is VISUALLY OBVIOUS!) ---
    # 3-seter sofa (210×80) along SOUTH wall of west wing
    s3_y = wy2 - wo - 10 - 80
    pb.rect(-258, s3_y, 210, 80, fill="#ffffff", stroke="#334155", sw=1.8, rx=6)
    pb.rect(-258, s3_y + 58, 210, 22, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=3)
    pb.line(-188, s3_y, -188, s3_y + 58, stroke="#cbd5e1", sw=1.1)
    pb.line(-118, s3_y, -118, s3_y + 58, stroke="#cbd5e1", sw=1.1)
    pb.text(-153, s3_y + 34, "3-seter (2,10 m)", size=9.2, weight="700", fill="#334155")

    # 2-seter sofa (168×78) along NORTH wall of west wing
    s2_y = wy1 + wo + 10
    pb.rect(-258, s2_y, 168, 78, fill="#ffffff", stroke="#334155", sw=1.8, rx=6)
    pb.rect(-258, s2_y, 168, 22, fill="#e2e8f0", stroke="#64748b", sw=1.3, rx=3)
    pb.line(-174, s2_y + 22, -174, s2_y + 78, stroke="#cbd5e1", sw=1.1)
    pb.text(-174, s2_y + 52, "2-seter (1,68 m)", size=9.2, weight="700", fill="#334155")

    # Coffee table (110×60) centered in bay (shifted slightly west so green inner width pill has clean air!)
    ct_y = yc - 30
    pb.coffee_table(-175, ct_y, 110, 60)

    # Free gap between sofas & coffee table (explicit visual indicator with clean white pill!)
    free_between_sofas = s3_y - (s2_y + 78)
    pb.line(-215, s2_y + 78, -215, s3_y, stroke="#059669", sw=1.8, dash="4,3")
    pb.rect(-246, yc - 9, 62, 18, fill="#ffffff", stroke="#059669", sw=1.1, rx=4)
    pb.text(-215, yc + 3.5, f"{free_between_sofas/100:.2f} m fri", size=8.2, weight="800", fill="#047857")

    # 2 chairs east of coffee table
    pb.rect(48, yc - 102, 66, 66, fill="#ffffff", stroke="#475569", sw=1.6, rx=8)
    pb.rect(98, yc - 102, 16, 66, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=4)
    pb.text(74, yc - 65, "Stol", size=8.6, weight="700", fill="#475569")

    pb.rect(48, yc + 36, 66, 66, fill="#ffffff", stroke="#475569", sw=1.6, rx=8)
    pb.rect(98, yc + 36, 16, 66, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=4)
    pb.text(74, yc + 73, "Stol", size=8.6, weight="700", fill="#475569")

    # Room title & area stamp inside Stue (clean, high-visibility above chairs/passasje!)
    stue_m2 = cfg["stue_m2"]
    delta_txt = cfg["stue_delta"]
    pb.rect(142, 520, 118, 34, fill="#ffffff", stroke="#b45309", sw=1.4, rx=6, opacity=0.94)
    pb.text(201, 535, f"STUE {stue_m2}", size=10.2, weight="800", fill="#92400e")
    pb.text(201, 548, delta_txt, size=7.8, weight="700", fill="#059669" if "+" in delta_txt else "#64748b")

    # --- 11. BIG BOLD DIMENSION LINES (Innvendig bredde + Utvendig mur + Utv. m/ isol.) ---
    # Inner width green arrow inside west wing at X = -18
    dim_x = -18
    pb.line(dim_x, wy1 + wo, dim_x, wy2 - wo, stroke="#059669", sw=2.6)
    pb.line(dim_x - 8, wy1 + wo, dim_x + 8, wy1 + wo, stroke="#059669", sw=2.4)
    pb.line(dim_x - 8, wy2 - wo, dim_x + 8, wy2 - wo, stroke="#059669", sw=2.4)
    # White pill behind inner width label
    pb.rect(dim_x - 42, yc - 16, 84, 32, fill="#ffffff", stroke="#059669", sw=1.8, rx=6)
    pb.text(dim_x, yc - 2, f"{innv/100:.2f} m", size=11.5, weight="800", fill="#047857")
    pb.text(dim_x, yc + 11, "innvendig", size=7.8, weight="700", fill="#059669")

    # Outer frame width along far left (X = -382)
    ox = -382
    pb.line(ox, wy1, ox, wy2, stroke="#0f172a", sw=2.0)
    pb.line(ox - 7, wy1, ox + 7, wy1, stroke="#0f172a", sw=1.8)
    pb.line(ox - 7, wy2, ox + 7, wy2, stroke="#0f172a", sw=1.8)
    pb.text(ox - 10, yc, f"Stamme: {W/100:.2f} m (m/ isol: {(W+40)/100:.2f} m)", size=8.4, weight="800", fill="#0f172a", rotate=-90)


def build_comparison():
    W_CANVAS, H_CANVAS = 2460, 2120
    els = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_CANVAS} {H_CANVAS}" width="{W_CANVAS}" height="{H_CANVAS}">',
        '<defs><style>text { font-family: "Inter", "Segoe UI", system-ui, sans-serif; }</style></defs>',
        f'<rect width="{W_CANVAS}" height="{H_CANVAS}" fill="#f1f5f9"/>',
    ]

    # Top Banner
    els.append(f'<rect x="0" y="0" width="{W_CANVAS}" height="122" fill="#0f172a"/>')
    els.append('<text x="48" y="48" font-size="30" font-weight="800" fill="#ffffff">Myrteveien 6 — Visuell sammenligning av bredde på Vest-fløy / Stue (1. etg)</text>')
    els.append('<text x="48" y="82" font-size="16" font-weight="600" fill="#cbd5e1">1:1 sammenligning m/ identiske møbler (3-seter 2,10 m + 2-seter 1,68 m + bord 1,10 m + 160 cm verandadør) · 20 cm utvendig etterisolering · Pipeklaring · SV-vindu</text>')
    # Legend bar in banner
    leg_items = [
        ("#059669", "Grønn = Innvendig stuebredde"),
        ("#0284c7", "Stiplet blå = +20 cm utvendig etterisolering"),
        ("#ea580c", "Stiplet oransje = Eksisterende 1946-mur/vegg"),
        ("#2563eb", "Stiplet kongeblå = Tverrgavl-møne &amp; kilrenne mot orig. pipe"),
    ]
    lx = 48
    for col, lbl in leg_items:
        els.append(f'<rect x="{lx}" y="97" width="16" height="10" rx="2" fill="{col}"/>')
        els.append(f'<text x="{lx + 22}" y="107" font-size="13" font-weight="700" fill="#e2e8f0">{lbl}</text>')
        lx += 480 if lx < 1400 else 520

    configs = [
        {
            "id": "REF",
            "title": "REFERANSE — I DAG (Konsolidering)",
            "badge": "Stue 25,4 m² · 3,65 m innv.",
            "badge_bg": "#475569",
            "wy1": 415, "wy2": 822, "deg": 32.7, "stue_ny": 435,
            "north_moved": False, "pipe_cm": 23,
            "stue_m2": "25,4 m²", "stue_delta": "(referanse)",
            "metrics": "Stue: 25,4 m² (tilbygg 11,0 m²)  ·  Fasade vest (stamme): 4,15 | 4,07 | 3,44 m  ·  M/ isol.: 3,95 | 4,47 | 3,24 m  ·  Møne: 7,41 m (32,7°)  ·  Veranda 2.etg: 12,2 m²",
            "bullets": [
                "+ 100 % gjenbruk av begge 1946-grunnmurer & 3,7 m² Walk-in Garderobe urørt",
                "+ 32,7° takvinkel (lik hovedtak), +23 cm pipeklaring i plan (+33 cm langs tak), 78 cm til SV-vindu",
                "− Kun 3,65 m innvendig (1,87 m mellom sofaene — trang passasje rundt sofabordet)",
            ],
            "px": 36, "py": 146,
        },
        {
            "id": "A",
            "title": "ALT A — Utvide +65 cm NORDover (beholder 32,7°)",
            "badge": "Stue 29,0 m² (+3,6) · 4,30 m innv.",
            "badge_bg": "#0284c7",
            "wy1": 350, "wy2": 822, "deg": 32.7, "stue_ny": 364,
            "north_moved": True, "pipe_cm": 23,
            "stue_m2": "29,0 m²", "stue_delta": "(+3,6 m²)",
            "metrics": "Stue: 29,0 m² (+3,6 m² • tilbygg 12,9 m²)  ·  Fasade vest (stamme): 3,50 | 4,72 | 3,44 m  ·  M/ isol.: 3,30 | 5,12 | 3,24 m  ·  Møne: 7,62 m (32,7°)  ·  Veranda: 14,2 m²",
            "bullets": [
                "+ Hele 4,30 m innv. stue (+65 cm!) — beholder 32,7° tak, +23 cm pipeklaring og 78 cm til SV-vindu!",
                "+ Beholder eksisterende sør-mur (Y=8,22) & peismur helt uendret",
                "− Krever ståldrager ved gammel Y=4,35 + Walk-in blir 2,4 m² garderobenisje mot Hall (mister 60×140 vestvindu)",
            ],
            "px": 1244, "py": 146,
        },
        {
            "id": "B",
            "title": "ALT B — Ditt forslag (X=1,00 m): +65 cm NORD + L-Walk-in!",
            "badge": "Stue 27,9 m² (+2,5) · 4,30 m innv.",
            "badge_bg": "#059669",
            "wy1": 350, "wy2": 822, "deg": 32.7, "stue_ny": 364,
            "north_moved": True, "jog_x": 100, "pipe_cm": 23,
            "stue_m2": "27,9 m²", "stue_delta": "(+2,5 m²)",
            "metrics": "Stue: 27,9 m² (+2,5 m² • tilbygg 12,9 m²)  ·  Fasade vest (stamme): 3,50 | 4,72 | 3,44 m  ·  M/ isol.: 3,30 | 5,12 | 3,24 m  ·  Møne: 7,62 m (32,7°)  ·  Veranda: 14,2 m²",
            "bullets": [
                "+ Full 4,30 m innv. stue (+65 cm!) + nesten 100 % symmetrisk 32,7° vestfasade (3,50 | 4,72 | 3,44 m), +33 cm pipeklaring!",
                "+ Ekte ~3,2 m² L-formet Walk-in: 135×58 cm skap bak TV (139 cm nisje) + 2,1 m knagger/sko + benk + 100 cm åpning fra Hall",
                "+ 1,52 m TV-vegg på Y=4,35 (plass til 65\" TV!) + minimal ståldrager (kun 0,8 m spenn i vestre hjørne!)",
            ],
            "px": 36, "py": 1126,
        },
        {
            "id": "C",
            "title": "ALT C — Utvide +40 cm NORDover (kompakt Walk-in beholdt!)",
            "badge": "Stue 27,7 m² (+2,3) · 4,05 m innv.",
            "badge_bg": "#d97706",
            "wy1": 375, "wy2": 822, "deg": 32.7, "stue_ny": 389,
            "north_moved": True, "pipe_cm": 23,
            "stue_m2": "27,7 m²", "stue_delta": "(+2,3 m²)",
            "metrics": "Stue: 27,7 m² (+2,3 m² • tilbygg 12,2 m²)  ·  Fasade vest (stamme): 3,75 | 4,47 | 3,44 m  ·  M/ isol.: 3,55 | 4,87 | 3,24 m  ·  Møne: 7,53 m (32,7°)  ·  Veranda: 13,4 m²",
            "bullets": [
                "+ 4,05 m innv. stue (+40 cm, 2,27 m mellom sofaene!) — beholder 32,7° tak, +23 cm pipeklaring & 78 cm til SV-vindu!",
                "+ Beholder kompakt 2,9 m² Walk-in Garderobe (1,31 × 2,25 m) + eksist. sør-mur (Y=8,22) & peismur uendret",
                "− Krever ståldrager ved gammel Y=4,35 + Walk-in mister 60×140 vestvinduet (men gir roligere vestfasade!)",
            ],
            "px": 1244, "py": 1126,
        },
    ]

    CARD_W, CARD_H = 1180, 956
    for cfg in configs:
        px, py = cfg["px"], cfg["py"]
        # Card container
        els.append(f'<rect x="{px}" y="{py}" width="{CARD_W}" height="{CARD_H}" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
        # Card header
        els.append(f'<path d="M {px+14} {py} L {px+CARD_W-14} {py} Q {px+CARD_W} {py} {px+CARD_W} {py+14} L {px+CARD_W} {py+54} L {px} {py+54} L {px} {py+14} Q {px} {py} {px+14} {py} Z" fill="#f8fafc"/>')
        els.append(f'<line x1="{px}" y1="{py+54}" x2="{px+CARD_W}" y2="{py+54}" stroke="#e2e8f0" stroke-width="1.2"/>')
        els.append(f'<text x="{px+22}" y="{py+35}" font-size="19.5" font-weight="800" fill="#0f172a">{esc(cfg["title"])}</text>')
        # Badge
        bw = max(235, int(len(cfg["badge"]) * 8.1 + 36))
        els.append(f'<rect x="{px+CARD_W-bw-18}" y="{py+11}" width="{bw}" height="32" rx="16" fill="{cfg["badge_bg"]}"/>')
        els.append(f'<text x="{px+CARD_W-bw/2-18}" y="{py+32}" font-size="13.5" font-weight="800" fill="#ffffff" text-anchor="middle">{esc(cfg["badge"])}</text>')

        # Key metrics bar (m² Stue + exact West Facade dimensions + roof ridge + 2F veranda!)
        els.append(f'<rect x="{px+18}" y="{py+62}" width="{CARD_W-36}" height="30" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.2"/>')
        els.append(f'<text x="{px+CARD_W/2}" y="{py+82}" font-size="12.5" font-weight="800" fill="#1e3a8a" text-anchor="middle">{esc(cfg["metrics"])}</text>')

        # Plan viewport inside card: X in [-470, 440] (910 cm), Y in [245, 1065] (820 cm)
        scale = 0.89
        ox = px + 590 + 15 * scale
        oy = py + 102 - 245 * scale
        clip_id = f'clip_{cfg["id"]}'
        els.append(f'<clipPath id="{clip_id}"><rect x="{px+18}" y="{py+98}" width="{CARD_W-36}" height="740" rx="8"/></clipPath>')
        els.append(f'<rect x="{px+18}" y="{py+98}" width="{CARD_W-36}" height="740" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.2"/>')

        pb = PlanBuilder(ox=0, oy=0)
        draw_panel_plan(pb, cfg)
        els.append(f'<g clip-path="url(#{clip_id})"><g transform="translate({ox:.1f}, {oy:.1f}) scale({scale:.3f})">')
        els.extend(pb.els)
        els.append('</g></g>')

        # Summary bullet box at bottom of card
        by = py + 846
        els.append(f'<rect x="{px+18}" y="{by}" width="{CARD_W-36}" height="96" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.2"/>')
        for i, b in enumerate(cfg["bullets"]):
            bcol = "#047857" if b.startswith("+") else "#b91c1c"
            els.append(f'<text x="{px+32}" y="{by + 25 + i * 28}" font-size="13.5" font-weight="700" fill="{bcol}">{esc(b)}</text>')

    els.append("</svg>")
    svg_path = os.path.join(OUT_DIR, "sammenligning_stuebredde_vest.svg")
    png_path = os.path.join(OUT_DIR, "sammenligning_stuebredde_vest.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(els))
    print(f"Wrote {svg_path}")

    subprocess.run(
        ["inkscape", "--export-type=png", "--export-width=2460", f"--export-filename={png_path}", svg_path],
        check=True,
    )
    print(f"Wrote {png_path}")


if __name__ == "__main__":
    build_comparison()
