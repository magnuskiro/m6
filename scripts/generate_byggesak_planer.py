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
    W, H = 2000, 2540
    pb = PlanBuilder(ox=580, oy=660)
    gk.draw_konsolidering_floor1(pb)
    wrap_sak10_sheet(
        pb, W, H,
        code="A-102 PLAN 1. ETASJE (NYTT TILTAK — ALT 4)",
        title_top="BYGGESAKSTEGNING: PLAN 1. ETASJE (A-102) — NYTT TILTAK (ALT 4)",
        subtitle_top="Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • OK gulv 1. etg = C+26,8 (NN2000)",
        floor_heading="PLAN 1. ETASJE (C+26,8 • fri høyde 2,45 m) — ALT 4 Nord 6,00×3,30 m • ALT B Vestfløy 4,77×3,00 m • 3,04 m Syd-veranda over",
        footer_l1="OK gulv 1. etg: C+26,8 (planert terreng C+26,4) • Fri romhøyde: 2,45 m • Eksist. 1946-hovedkropp (11,66 × 8,66 m) + 6,00 × 3,30 m ALT 4 nord-tilbygg",
        footer_l2="ALT 4 Nord (portal + glass-bislag + barne-groventré + flat øst-inngang Z=0,00), ALT B vestfløy (4,77×3,00 m), 4,0 m skifer sør over forberedt +3,04 m U.13",
        out_stem="byggesak_plan_1etg_1_100",
    )


def build_a103_floor2():
    W, H = 2000, 2540
    pb = PlanBuilder(ox=560, oy=660)
    gk.draw_konsolidering_floor2(pb)
    # Hide internal "Alternativt kjøkken" note on official permit sheet A-103
    cleaned = []
    for el in pb.els:
        if "Alternativt kjøkken" in el or "rør rett mot Bad-vegg" in el or ('stroke="#ea580c"' in el and 'width="236"' in el):
            continue
        cleaned.append(el)
    pb.els = cleaned

    wrap_sak10_sheet(
        pb, W, H,
        code="A-103 PLAN 2. ETASJE (NYTT TILTAK — ALT B + NV GLASS + 3,04 m SYD)",
        title_top="BYGGESAKSTEGNING: PLAN 2. ETASJE (A-103) — NYTT TILTAK",
        subtitle_top="Myrteveien 6, 3152 Tolvsrød • Gnr 140 / Bnr 371 • Tønsberg kommune • M = 1:100 (A3) • OK gulv 2. etg = C+29,6 (NN2000)",
        floor_heading="PLAN 2. ETASJE (C+29,6 • fri høyde 2,40 m) — ALT B Hagestue + NV Glassbalkong (0 søyler) + 11,9 m² (3,04 m) Syd-veranda (2 søyler)",
        footer_l1="OK gulv 2. etg: C+29,6 • Fri høyde: 2,40 m • Fritthengende NV glassbalkong (3,00 × 1,59 m, 0 søyler, rammeløst laminert glass ≥ 1,0 m) • 17,0 m² Kott Nord",
        footer_l2="Låst 11,9 m² (3,90 × 3,04 m) Syd-veranda på 2 hvite 14×14 søyler rett på forberedt +3,04 m sør-grunnmur (U.13) • HEB 220 i 20 cm gulv • Loftstrapp A",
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
        floor_heading="PLAN LOFT (OK gulv C+32,3 • hanebjelke 2,38 m / C+34,7) — ~37,5 m² BRA • 3 symm. Velux øst + dobbelt trapp-Velux • Loftstrapp A",
        footer_l1="OK gulv Loft: C+32,3 • Hanebjelke: 2,38 m fri høyde (C+34,7) • Møne: C+35,3 (8,9 m ≤ 9,0 m over planert C+26,4) • Takvinkel 32,7°",
        footer_l2="NS 3940 BRA: ~37,5 m² (3,34 m bredde) • 6 stk 120 cm Velux (3 symm. øst + 1 SV + dobbelt kombi over loftstrapp; 7 søkes samlet) + 2 gavlvinduer 120×110",
        out_stem="byggesak_plan_loft_1_100",
    )


if __name__ == "__main__":
    build_a102_floor1()
    build_a103_floor2()
    build_a104_loft()
