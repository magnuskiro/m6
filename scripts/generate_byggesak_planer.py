#!/usr/bin/env python3
"""
Generate building-permit-ready A-102 (1. etg), A-103 (2. etg ALT B + NV glassbalkong)
and A-104 (Loft) in exact M = 1:100 (A3) with SAK10 § 5-4 title blocks, NN2000 floor
elevations, north arrow, and graphic 1:100 scale bar for Myrteveien 6 (Gnr 140 / Bnr 371).

Outputs:
  - assets/images/drawings/byggesak_plan_1etg_1_100.{svg,png,pdf}
  - assets/images/drawings/byggesak_plan_2etg_1_100.{svg,png,pdf}
  - assets/images/drawings/byggesak_plan_loft_1_100.{svg,png,pdf}
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
import generate_konsolidering as gk
import generate_kjeller_og_loft as gkl

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def wrap_sak10_sheet(pb: PlanBuilder, W, H, code, title_top, subtitle_top, floor_heading, footer_l1, footer_l2, out_stem):
    sb_x, sb_y, sb_1m = W - 620, H - 88, 100  # 1 px = 1 cm -> 100 px = 1 m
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
        f'<text x="58" y="56" font-size="33" font-weight="800" fill="#ffffff">{esc(title_top)}</text>',
        f'<text x="58" y="98" font-size="18" font-weight="500" fill="#cbd5e1">{esc(subtitle_top)}</text>',
        f'<g transform="translate({W - 105}, 66)">'
        '<circle cx="0" cy="0" r="34" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-20 9,12 0,5 -9,12" fill="#ffffff"/>'
        '<text x="0" y="25" font-size="12" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="{W / 2}" y="180" font-size="22" font-weight="800" fill="#0f172a" text-anchor="middle">{esc(floor_heading)}</text>',
    ]
    svg.extend(pb.els)

    svg.append(f'<rect x="58" y="{H - 138}" width="{W - 116}" height="108" fill="#ffffff" stroke="#0f172a" stroke-width="2.2" rx="6"/>')
    svg.append(f'<text x="84" y="{H - 100}" font-size="18" font-weight="800" fill="#0f172a">{esc(f"TITTELFELT (SAK10 § 5-4): {code} — MYRTEVEIEN 6 • GNR 140 / BNR 371 • TØNSBERG KOMMUNE")}</text>')
    svg.append(f'<text x="84" y="{H - 70}" font-size="15" font-weight="600" fill="#334155">{esc(footer_l1)}</text>')
    svg.append(f'<text x="84" y="{H - 42}" font-size="14.5" font-weight="600" fill="#475569">{esc(footer_l2)}</text>')
    svg.extend(scale_bar)
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, f"{out_stem}.svg")
    out_png = os.path.join(OUT_DIR, f"{out_stem}.png")
    out_pdf = os.path.join(OUT_DIR, f"{out_stem}.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2000"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Wrote {out_svg}, {out_png}, and {out_pdf}")


def build_a102_floor1():
    W, H = 1980, 2400
    pb = PlanBuilder(ox=580, oy=560)
    gk.draw_konsolidering_floor1(pb)
    wrap_sak10_sheet(
        pb, W, H,
        code="A-102 PLAN 1. ETASJE (NYTT TILTAK)",
        title_top="BYGGESAKSTEGNING: PLAN 1. ETASJE (A-102) — NYTT TILTAK",
        subtitle_top="Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • OK gulv 1. etg = C+26,8 (NN2000)",
        floor_heading="PLAN 1. ETASJE (OK gulv C+26,8 • fri høyde 2,45 m) — Nord-overbygg 5,95×2,10 m • Vestfløy 4,77×3,00 m • 0 m syd-tilbygg",
        footer_l1="OK gulv 1. etg: C+26,8 (planert terreng C+26,4) • Fri romhøyde: 2,45 m • Eksisterende 1946-hovedkropp (11,66 × 8,66 m) beholdes",
        footer_l2="Tilbygg nord (1,5-ytterdør M14×23 + innebygd kjellernedgang), vestfløy (4,77 × 3,00 m), skiferterrasse sør (4,0 m) • Eksist. arkivtegninger vedlegges",
        out_stem="byggesak_plan_1etg_1_100",
    )


def build_a103_floor2():
    W, H = 1980, 2360
    pb = PlanBuilder(ox=560, oy=560)
    gk.draw_konsolidering_floor2(pb)
    # Clean up legacy veranda labels & hide internal "Alternativt kjøkken" note on official permit sheet A-103
    cleaned = []
    for el in pb.els:
        if "Alternativt kjøkken" in el or "rør rett mot Bad-vegg" in el or "#fef3c7" in el and 'stroke="#f59e0b"' in el:
            continue
        el = el.replace("3,00 m vest-veranda", "3,00 m vestfløy")
        el = el.replace("4,77 m (14,3 m² Vest-veranda!)", "4,77 m (Vestfløy ALT B)")
        cleaned.append(el)
    pb.els = cleaned

    # Apply locked ALT B enclosed 2F Hagestue + cantilevered 3,00 × 1,59 m NV glass balcony (0 posts!)
    wy1, wy2, wd, wo = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D, gk.WALL_OUT
    wmid = (wy1 + wy2) / 2.0
    outer_v = [(-wd, wy1), (0, wy1), (0, wy2), (-wd, wy2)]
    inner_v = [(-wd + wo, wy1 + wo), (0, wy1 + wo), (0, wy2 - wo), (-wd + wo, wy2 - wo)]
    pb.poly(outer_v, fill="#334155", stroke="#0f172a", sw=2.8)
    pb.poly(inner_v, fill="#fffbeb", stroke="#334155", sw=1.8)
    for y1, y2 in [(407.5, 507.5), (533.5, 633.5), (659.5, 759.5)]:
        pb.window_v(-wd + wo / 2, y1, y2, wo)
    pb.window_h(-210, -90, wy2 - wo / 2, wo)

    by_n = 186.0  # Aligned with center mullion of 2F stair window (126..246)
    bd = wy1 - by_n
    pb.rect(-wd, by_n, wd, bd, fill="#fef3c7", stroke="#334155", sw=2.4, opacity=0.85)
    pb.line(-wd + 3, wy1, -wd + 3, by_n + 3, stroke="#334155", sw=4.0)
    pb.line(-wd + 3, by_n + 3, -3, by_n + 3, stroke="#334155", sw=4.0)
    pb.line(-wd + 3, wy1, -wd + 3, by_n + 3, stroke="#ffffff", sw=1.8)
    pb.line(-wd + 3, by_n + 3, -3, by_n + 3, stroke="#ffffff", sw=1.8)
    pb.double_terrace_door_h(-150, wy1 + wo / 2, 120, wall_t=wo, swing_down=False)

    pb.dim_h(-wd, 0, by_n - 26, "3,00 m (NV spilebalkong, 0 søyler)", color="#059669", bold=True)
    pb.dim_v(-wd - 36, by_n, wy1, "1,59 m", color="#059669", bold=True)
    pb.text(-150, by_n + 86, "Utkraget NV spilebalkong", size=9.2, weight="800", fill="#059669")
    pb.text(-150, by_n + 104, "4,77 m² (hvitt spilerekkverk ≥ 1,0 m)", size=8.0, weight="700", fill="#047857")
    pb.text(-18, 152, "Fastkarm", size=7.8, weight="800", fill="#059669", rotate=-90)
    pb.room_label(-wd / 2, wmid, "Hagestue 2. etg", "~12,1 m²", "(ALT B: 3×100 vest • 1×120 sør)")

    wrap_sak10_sheet(
        pb, W, H,
        code="A-103 PLAN 2. ETASJE (NYTT TILTAK — ALT B)",
        title_top="BYGGESAKSTEGNING: PLAN 2. ETASJE (A-103) — NYTT TILTAK",
        subtitle_top="Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • OK gulv 2. etg = C+29,6 (NN2000)",
        floor_heading="PLAN 2. ETASJE (OK gulv C+29,6 • fri høyde 2,40 m) — 2-etg Vestfløy ALT B + Fritthengende NV spilebalkong + Syd-veranda",
        footer_l1="OK gulv 2. etg: C+29,6 • Fri romhøyde: 2,40 m • Utkraget NV spilebalkong (3,00 × 1,59 m, 0 søyler, hvitt spilerekkverk ≥ 1,0 m lik syd-veranda)",
        footer_l2="Eksisterende bærevegg X=4,70 beholdes • Overbygd syd-veranda (3,90 × 2,30 m, 2 søyler) • Loftstrapp Løsning A • 4 sentrerte østvinduer",
        out_stem="byggesak_plan_2etg_1_100",
    )


def build_a104_loft():
    W, H = 1980, 2180
    pb = PlanBuilder(ox=560, oy=520)
    gkl.draw_konsolidering_loft(pb)
    wrap_sak10_sheet(
        pb, W, H,
        code="A-104 PLAN LOFT (NYTT TILTAK)",
        title_top="BYGGESAKSTEGNING: PLAN LOFT (A-104) — NYTT TILTAK",
        subtitle_top="Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • OK gulv Loft = C+32,3 (NN2000)",
        floor_heading="PLAN LOFT (OK gulv C+32,3 • hanebjelke 2,38 m / C+34,7) — ~37,5 m² BRA • 7 Velux takvinduer • Loftstrapp A",
        footer_l1="OK gulv Loft: C+32,3 • Hanebjelke: 2,38 m fri høyde (C+34,7) • Møne: C+35,3 (8,9 m ≤ 9,0 m over planert C+26,4) • Takvinkel 32,7°",
        footer_l2="NS 3940 BRA: ~37,5 m² (3,34 m bredde) • 7 stk 120 cm Velux takvinduer (4 øst + 1 vest + 1 dobbelt kombi over loftstrapp) + 2 gavlvinduer 120×110",
        out_stem="byggesak_plan_loft_1_100",
    )


if __name__ == "__main__":
    build_a102_floor1()
    build_a103_floor2()
    build_a104_loft()
