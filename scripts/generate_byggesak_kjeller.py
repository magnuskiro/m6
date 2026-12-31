#!/usr/bin/env python3
"""
Generate building-permit-ready A-101 Plan Kjeller (M = 1:100, SAK10 § 5-4)
for Myrteveien 6, 3152 Tolvsrød (Gnr 140 / Bnr 371, Tønsberg kommune) — SØKNAD 1:
  - Laser-measured existing 1946 concrete foundation walls (8 = 10,716 m, L = 7,739 m)
  - New full basement under 5,95 × 2,10 m north extension (Kjellernedgang / Bod) + sunken east stairwell (-0,54 m)
  - New ring beam west (+76 cm) under 2-story west wing
  - Facade modification east: 3 identical 120 × 80 cm basement windows in 75 cm drained lightwells
  - ALL basement rooms cleanly labeled as Tilleggsdel / Bod / Teknisk / Verksted (NO bruksendring, NO oppholdsrom, NO kitchen/bath/bedroom!)
  - Formal SAK10 § 5-4 title block, north arrow, and graphic 1:100 scale bar.

Outputs:
  - assets/images/drawings/byggesak_plan_kjeller_1_100.svg
  - assets/images/drawings/byggesak_plan_kjeller_1_100.png
  - assets/images/drawings/byggesak_plan_kjeller_1_100.pdf
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
from generate_konsolidering import TOTAL_L, WEST_Y1, WEST_Y2, WEST_D, draw_circle

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_byggesak_kjeller(pb: PlanBuilder):
    tl = TOTAL_L
    wy1, wy2, wd = WEST_Y1, WEST_Y2, WEST_D

    # Exact laser-measured outer & inner foundation boundaries (8,50 × 11,50 m -> inner L=7 739 mm, 8=10 716 mm)
    FX0, FX1 = 8.0, 858.0
    FY0, FY1 = 8.0, 1158.0
    WT_X, WT_Y = 38.05, 39.2
    IX0, IX1 = FX0 + WT_X, FX1 - WT_X
    IY0, IY1 = FY0 + WT_Y, FY1 - WT_Y

    YE1_N = IY0 + 411.4
    YE1_S = YE1_N + 30.9
    YE2_N = YE1_S + 241.8
    YE2_S = YE2_N + 30.9

    YW1_N = IY0 + 373.3
    YW1_S = YW1_N + 12.2
    YW2_N = YW1_S + 293.5
    YW2_S = YW2_N + 30.9

    XN_C2 = IX0 + 396.5
    XN_B1 = XN_C2 + 17.9
    XN_BAD_E = IX1 - 138.0
    XN_BAD_W = XN_BAD_E - 15.0

    XM_E1 = IX1 - 373.9
    XM_D2 = XM_E1 - 26.5
    XM_D1 = XM_D2 - 275.4
    XM_U10_E = XM_D1 - 26.0

    XS_J2 = IX0 + 374.3
    XS_K1 = XS_J2 - 271.9
    YS_7N = IY1 - 293.5
    XS_F1 = XS_J2 + 13.1

    WX0, WY1_EX, WY2_EX = -224.0, 425.0, YS_7N

    # 1. NEW NORTH BASEMENT EXTENSION — ALT 4 (6,00 × 3,30 m utv. / ~3,00 m innv.: X=266..866, Y=-330..8)
    px1, py1, ann_t = 266, -330, 30
    pb.rect(px1, py1, 866 - px1, -py1 + 8, fill="#b91c1c", stroke="#7f1d1d", sw=2.6)  # Red = new construction!
    pb.rect(px1 + ann_t, py1 + ann_t, 866 - px1 - 2 * ann_t, -py1 + 8 - ann_t, fill="#f8fafc", stroke="#334155", sw=1.5)
    pb.line(556, -190, 836, -190, stroke="#475569", sw=2.2)
    pb.basement_stairs_h(556, -300, 220, 110)
    pb.text(806, -248, "Flatt", size=7.8, weight="700", fill="#15803d")
    pb.text(696, -174, "10 trinn NED (Ø→V • 20/24)", size=7.8, weight="800", fill="#0f172a")
    pb.door(556, -206, 90, "v_up_left", wall_t=10)
    # Indoor BH1? well pit (Ø 700 mm)
    draw_circle(pb, 354, -248, 34, fill="#fee2e2", stroke="#dc2626", sw=2.0)
    pb.text(396, -254, "BH1? Brønnkum Ø700", size=7.4, weight="800", fill="#b91c1c", anchor="start")
    pb.text(396, -240, "(radon-/gasstett lokk)", size=6.8, weight="600", fill="#991b1b", anchor="start")
    pb.room_label(450, -118, "U.01 Kjellernedgang", "~7,8 m²", "(nytt ALT 4 tilbygg • tilleggsdel)")
    pb.room_label(696, -98, "Ny sykkel-/sportsbod", "~5,5 m²", "(tilleggsdel)")
    # Flat exterior entry east (Z=0,00, M11 110/210 door — ZERO concrete pit!)
    pb.rect(866, -326, 152, 186, fill="#f0fdf4", stroke="#15803d", sw=1.6, dash="6,4", opacity=0.88)
    pb.door(851, -190, 110, "v_up_right", wall_t=30)
    pb.text(942, -178, "Flatt Z=0,00", size=7.8, weight="800", fill="#15803d")
    pb.text(942, -163, "M11 (110/210) østdør", size=7.4, weight="800", fill="#0369a1")
    pb.text(942, -148, "(0 grop/utetrinn!)", size=7.2, weight="700", fill="#047857")
    pb.dim_h(px1, 866, -366, "6,00 m nytt ALT 4 nord-tilbygg kjeller (~3,00 m innv. • tilleggsdel / bod)", color="#b91c1c", bold=True)

    # 2. NEW RING BEAM WEST (+76 cm under 2-story west wing) + EXISTING 1946 CONCRETE SHELL
    pb.rect(-wd, wy1, 76, wy2 - wy1, fill="#fee2e2", stroke="#b91c1c", sw=1.8, dash="8,4")
    pb.text(-262, (wy1 + wy2) / 2, "Ny ringmur vest (+76 cm)", size=7.8, weight="800", fill="#b91c1c", rotate=-90)
    pb.rect(0, 0, 866, tl, fill="none", stroke="#94a3b8", sw=1.2, dash="6,4")

    pb.rect(FX0, FY0, FX1 - FX0, FY1 - FY0, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(WX0, WY1_EX, 232 + 38, WY2_EX - WY1_EX, fill="#475569", stroke="#0f172a", sw=2.6)

    # Clean neutral architectural room fills (Tilleggsdel / Teknisk / Boder)
    pb.rect(IX0, IY0, IX1 - IX0, IY1 - IY0, fill="#f8fafc", stroke="none")
    pb.rect(WX0 + 38, WY1_EX + 38, XM_U10_E - (WX0 + 38), (WY2_EX - WY1_EX) - 76, fill="#f8fafc", stroke="none")
    pb.rect(XM_D1, YW1_S, 275.4, 293.5, fill="#f1f5f9", stroke="none")

    # 3. EXISTING CONCRETE INTERIOR WALLS (0 LOAD-BEARING WALLS MOVED) + EXISTING 15 cm LECA PARTITION NØ
    wc, ws = "#475569", "#0f172a"
    pb.rect(XN_C2, IY0, 17.9, YE1_N - IY0, fill=wc, stroke=ws, sw=1.5)
    pb.rect(XN_BAD_W, IY0, 15.0, 411.4, fill="#64748b", stroke=ws, sw=1.5)
    pb.text(XN_BAD_W + 7.5, 225, "15 cm Leca-skillevegg", size=6.6, weight="700", fill="#ffffff", rotate=-90)

    pb.rect(XM_D2, YW1_N, 26.5, YW2_N - YW1_N, fill=wc, stroke=ws, sw=1.6)
    YU10_DOOR_S = YW2_N - 180.4
    pb.rect(XM_U10_E, YU10_DOOR_S, 26.0, YS_7N - YU10_DOOR_S, fill=wc, stroke=ws, sw=1.6)
    pb.rect(IX0, WY2_EX - 38, XM_D1 - IX0, 38.0, fill=wc, stroke=ws, sw=1.6)
    pb.rect(FX0 - 2, WY1_EX + 38, WT_X + 4, (WY2_EX - WY1_EX) - 76, fill="#f8fafc", stroke="none")

    pb.rect(XS_J2, YW2_S, 13.1, 361.7, fill=wc, stroke=ws, sw=1.2)
    pb.rect(IX0, YW1_N, XN_C2 - IX0, 12.2, fill=wc, stroke=ws, sw=1.2)
    pb.rect(660, YE1_N, IX1 - 660, 30.9, fill=wc, stroke=ws, sw=1.6)
    pb.line(XN_B1, YE1_N + 15, 660, YE1_N + 15, stroke="#0284c7", sw=1.8, dash="8,5")
    pb.text(560, YE1_N + 19, "Ståldrager (RIB)", size=7.2, weight="700", fill="#0369a1")
    pb.rect(XM_D1, YW2_N, XM_E1 - XM_D1, 30.9, fill=wc, stroke=ws, sw=1.6)
    pb.rect(XM_E1, YE2_N, IX1 - XM_E1, 30.9, fill=wc, stroke=ws, sw=1.6)

    # Angled door opening into U.10 Matbod
    pb.poly([(64, 433), (XM_D1, 433), (XM_D1, YU10_DOOR_S), (XM_U10_E, YU10_DOOR_S), (64, 463)], fill="#f1f5f9", stroke="none")
    pb.line(64, 463, XM_U10_E, YU10_DOOR_S, stroke="#334155", sw=2.4)

    # 4. DOORS
    pb.door(355, FY0 + 20, 96, "h_right_down", wall_t=40)       # U.01 -> U.02 Gang (M10)
    pb.door(XN_C2 + 9, 345, 86, "v_down_right", wall_t=18)      # U.02 -> U.03 Bod NØ
    pb.door(XN_BAD_W + 7, 345, 82, "v_down_right", wall_t=15)   # U.03 -> U.04 Bod Øst-Nord
    pb.door(XM_E1 + 10, YE2_N + 15, 86, "h_right_down", wall_t=31)  # U.05 -> U.06/07 Bod SØ
    pb.door(272, YW1_N + 6, 90, "h_right_up", wall_t=12)        # U.02 -> U.11 Teknisk
    pb.door(268, YW2_N + 15, 88, "h_right_down", wall_t=31)     # U.11 -> U.08 Verksted

    # 5. NEW INTERIOR STAIR (U.02/U.12) & ORIGINAL 95×55 CHIMNEY
    pb.rect(48, 48, 204, 210, fill="#dbeafe", stroke="#1e40af", sw=2.0)
    for tx_k in [126, 149, 172, 195, 218, 241]:
        pb.line(tx_k, 48, tx_k, 148, stroke="#475569", sw=1.2)
        pb.line(tx_k, 158, tx_k, 258, stroke="#475569", sw=1.2)
    pb.rect(126, 148, 126, 10, fill="#475569")
    for wx, wy in [(86, 48), (48, 88), (48, 153), (48, 218), (86, 258)]:
        pb.line(126, 153, wx, wy, stroke="#475569", sw=1.2)
    pb.text(150, 246, "Ny kjellertrapp (OPP 1F)", size=7.4, weight="800", fill="#1d4ed8")

    # Compact U.12 dry-technical under stair
    pb.rect(48, 258, 204, 68, fill="#e2e8f0", stroke="#334155", sw=1.4, rx=2)
    pb.text(150, 296, "U.12 Tørr-teknisk (El/Vent)", size=7.4, weight="700", fill="#334155")

    # Original 95 × 55 cm 2-flue chimney
    PX1, PX2, PY1, PY2 = 135.0, 230.0, 702.0, 757.0
    pb.rect(PX1, PY1, PX2 - PX1, PY2 - PY1, fill="#b45309", stroke="#78350f", sw=2.2)
    pb.rect(PX1 + 14, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(PX1 + 54, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.text((PX1 + PX2) / 2, PY1 - 9, "Eksist. pipe 95×55", size=7.6, weight="800", fill="#9a3412")

    # Existing floor drains (SLUK) in U.11 and U.08
    draw_circle(pb, 326, 540, 14, fill="#ffffff", stroke="#0284c7", sw=1.5)
    pb.text(326, 566, "SLUK", size=7.2, weight="800", fill="#0369a1")
    draw_circle(pb, 325, 895, 16, fill="#ffffff", stroke="#0284c7", sw=1.5)
    pb.text(325, 924, "SLUK", size=7.4, weight="800", fill="#0369a1")

    # 6. WINDOWS + 3 NEW 120×80 EAST LIGHTWELLS (75 cm deep)
    pb.window_v(WX0 + 19, 560, 658, 38)
    for wy_a, wy_b in [(140, 260), (545, 665), (906, 1026)]:
        pb.window_v(FX1 - 19, wy_a, wy_b, 38)
        # 75 cm concrete lightwell outside east wall
        pb.rect(FX1, wy_a - 10, 75, (wy_b - wy_a) + 20, fill="#dbeafe", opacity=0.72, stroke="#b91c1c", sw=1.6, dash="5,3")
        pb.text(FX1 + 38, (wy_a + wy_b) / 2 + 3, "Lysgrav", size=6.8, weight="800", fill="#b91c1c", rotate=-90)
        pb.text(FX1 - 46, (wy_a + wy_b) / 2 + 3, "Nytt 120×80", size=6.6, weight="800", fill="#0369a1", rotate=-90)

    # 7. CLEAN NEUTRAL TILLEGGSDEL ROOM LABELS (ZERO OPPHOLDSROM / ZERO BRUKSENDRING!)
    pb.room_label(350, 230, "U.02 Gang / Trapp", "~14,4 m²", "(Tilleggsdel)")
    pb.room_label(555, 225, "U.03 Bod NØ", "~8,4 m²", "(Tilleggsdel)")
    pb.room_label(751, 305, "U.04 Bod", "~5,7 m²", "(Tilleggsdel)")
    pb.room_label(282, 608, "U.11 Teknisk rom", "~8,1 m²", "(Bergvarme • VVB • Akk.)")
    pb.room_label(620, 605, "U.05 Bod Øst-Midt", "~9,0 m²", "(Tilleggsdel)")
    pb.room_label(-40, 625, "U.10 Matbod", "~9,5 m²", "(Tilleggsdel)")
    pb.room_label(230, 965, "U.08 Verksted / Bod", "~12,8 m²", "(Tilleggsdel)")
    pb.room_label(595, 935, "U.06/U.07 Bod SØ", "~13,8 m²", "(Tilleggsdel)")

    # 7B. NEW PREPARED +3,04 m SOUTH BASEMENT / FOUNDATION (U.13 Sør-kjeller / Terrassedekke — bærer 2 søyler for 11,9 m² Syd-veranda!)
    SY1, SY2 = FY1, FY1 + 304.0
    s_t = 30.0
    pb.rect(FX0, SY1, FX1 - FX0, SY2 - SY1, fill="#b91c1c", stroke="#7f1d1d", sw=2.6)  # Red = new construction!
    pb.rect(FX0 + s_t, SY1, (FX1 - FX0) - 2 * s_t, (SY2 - SY1) - s_t, fill="#f8fafc", stroke="#334155", sw=1.5)
    pb.door(268, FY1 - 19, 90, "h_right_down", wall_t=42)
    # KLARGJØRING I MUR (støpt overdekning, ikke åpnet nå!): 120×80 østvindu (Y=1210..1330) + M11 (110×210) kjellerdør SØ (X=700..810)
    pb.rect(FX1 - s_t, 1210, s_t, 120, fill="#fef3c7", stroke="#d97706", sw=1.8, dash="5,3")
    pb.text(FX1 + 14, 1270, "Klargjort 120×80 Ø (fremt.)", size=6.6, weight="800", fill="#b45309", rotate=-90)
    pb.rect(700, SY2 - s_t, 110, s_t, fill="#fef3c7", stroke="#d97706", sw=1.8, dash="5,3")
    pb.text(755, SY2 + 16, "Klargjort M11 dør SØ", size=7.2, weight="800", fill="#b45309")
    for sx_p in (246.0, 620.0):
        pb.rect(sx_p - 10, SY2 - 22, 20, 20, fill="#b91c1c", stroke="#ffffff", sw=1.6)
    pb.text(246, SY2 + 16, "Søyle V (Syd-veranda)", size=7.4, weight="800", fill="#b91c1c")
    pb.text(620, SY2 + 16, "Søyle Ø (Syd-veranda)", size=7.4, weight="800", fill="#b91c1c")
    pb.room_label(433, SY1 + 130, "U.13 Ny Sør-kjeller / Bod", "~21,6 m²", "(+3,04 m • klargjort 120×80 Ø + M11 dør SØ • tilleggsdel)")

    # 8. OUTER DIMENSIONS
    pb.dim_h(FX0, FX1, -416, "8,50 m hovedgrunnmur (innv. 7,739 m • +3,04 m ny sør-kjeller under terrasse)", bold=True)
    pb.dim_h(WX0, FX0, -416, "2,32 m vest", color="#475569", bold=True)
    pb.dim_h(-wd, WX0, -376, "+0,76", color="#b91c1c", bold=True)

    pb.dim_v(-335, IY0, YW1_N, "3,733 m", color="#475569", text_offset=-24)
    pb.dim_v(-335, YW1_S, YW2_N, "2,935 m", color="#475569", text_offset=-24)
    pb.dim_v(-335, YW2_S, IY1, "3,617 m", color="#475569", text_offset=-24)
    pb.dim_v(-335, SY1, SY2, "+3,04 m sør", color="#b91c1c", bold=True, text_offset=-24)
    pb.dim_v(-395, IY0, SY2, "14,54 m grunnmur total (11,50 m eksist. + 3,04 m ny sør-kjeller)", bold=True, text_offset=-24)

    pb.dim_v(1042, -330, 0, "3,30 m ALT 4 nord", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(1042, IY0, YE1_N, "4,114 m", color="#475569", text_offset=24)
    pb.dim_v(1042, YE1_S, YE2_N, "2,418 m", color="#475569", text_offset=24)
    pb.dim_v(1042, YE2_S, IY1, "3,566 m", color="#475569", text_offset=24)
    pb.dim_v(1042, SY1, SY2, "+3,04 m sør", color="#b91c1c", bold=True, text_offset=24)
    pb.dim_v(1110, -330, SY2, "17,92 m total (ALT 4 nord + eksist. + 3,04 m sør-kjeller)", bold=True, text_offset=24)


def main():
    W, H = 2000, 2440
    pb = PlanBuilder(ox=520, oy=650)
    draw_byggesak_kjeller(pb)

    # Graphic 1:100 scale bar (PlanBuilder uses 1 px = 1 cm -> 1 m = 100 px -> 5 m = 500 px)
    sb_x, sb_y, sb_1m = 1380, H - 90, 100
    scale_bar = [
        f'<text x="{sb_x}" y="{sb_y - 12}" font-size="15" font-weight="800" fill="#0f172a">MÅLESTOKK 1:100 (A3)</text>',
    ]
    for i in range(5):
        fill = "#0f172a" if i % 2 == 0 else "#ffffff"
        scale_bar.append(f'<rect x="{sb_x + i * sb_1m}" y="{sb_y}" width="{sb_1m}" height="12" fill="{fill}" stroke="#0f172a" stroke-width="1.4"/>')
        scale_bar.append(f'<text x="{sb_x + i * sb_1m}" y="{sb_y + 28}" font-size="13" font-weight="700" fill="#334155">{i} m</text>')
    scale_bar.append(f'<text x="{sb_x + 5 * sb_1m}" y="{sb_y + 28}" font-size="13" font-weight="700" fill="#334155">5 m</text>')

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="132" fill="#0f172a"/>',
        f'<rect x="0" y="126" width="{W}" height="6" fill="#059669"/>',
        f'<text x="58" y="56" font-size="34" font-weight="800" fill="#ffffff">{esc("BYGGESAKSTEGNING: PLAN KJELLER (A-101) — NYTT TILTAK")}</text>',
        f'<text x="58" y="98" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • Kjeller forblir tilleggsdel / teknisk / boder")}</text>',
        f'<g transform="translate({W - 105}, 66)">'
        '<circle cx="0" cy="0" r="34" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-20 9,12 0,5 -9,12" fill="#ffffff"/>'
        '<text x="0" y="25" font-size="12" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="182" font-size="22" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("PLAN KJELLER (U. ETG) — Nytt ALT 4 nord-tilbygg kjeller (6,00×3,30 m), ringmur vest (+76 cm) & 3 nye 120×80 lysvinduer øst")}</text>',
    ]
    svg.extend(pb.els)

    # Formal SAK10 § 5-4 Title Block
    svg.append(f'<rect x="58" y="{H - 140}" width="{W - 116}" height="110" fill="#ffffff" stroke="#0f172a" stroke-width="2.2" rx="6"/>')
    svg.append(f'<text x="84" y="{H - 102}" font-size="18" font-weight="800" fill="#0f172a">{esc("TITTELFELT (SAK10 § 5-4): A-101 PLAN KJELLER (NYTT TILTAK — TILLEGGSDEL)")}</text>')
    svg.append(f'<text x="84" y="{H - 72}" font-size="15" font-weight="600" fill="#334155">{esc("Eiendom: Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • Rød markering = nytt tiltak (nord-kjeller, ringmur vest, 3 lysgraver)")}</text>')
    svg.append(f'<text x="84" y="{H - 44}" font-size="14.5" font-weight="600" fill="#475569">{esc("Eksisterende 1946 hovedgrunnmur og innvendige bærevegger beholdes (fri høyde 2,23 m). Samtlige kjellerrom er tilleggsdel / teknisk / boder.")}</text>')
    svg.extend(scale_bar)
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "byggesak_plan_kjeller_1_100.svg")
    out_png = os.path.join(OUT_DIR, "byggesak_plan_kjeller_1_100.png")
    out_pdf = os.path.join(OUT_DIR, "byggesak_plan_kjeller_1_100.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2000"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Wrote {out_svg}, {out_png}, and {out_pdf}")


if __name__ == "__main__":
    main()
