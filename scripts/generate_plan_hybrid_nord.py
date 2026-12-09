#!/usr/bin/env python3
"""Komplett planløsning (1. + 2. etasje) for #2 HYBRID NORD + LÅST ALT B VEST:
- 1. etasje nord (5,95 × 2,10 m under 32,7° parallelt saltak på 3 slanke søyler):
    * Vest (2,55 m): Åpen overbygd inngangsportal (barnevogn + Ø 1,50 m + ytterdør m/ sideglass)
    * Øst (3,40 m): Åpen, tørr & snøfri overbygd kjellernedgang m/ hvitt spilerekkverk (0 lukket bodvegg!)
    * Nytt 120×140 nordvindu på Bad 1. etg rett ut under svalgangen (likt Fasader bolig 300!)
- 1. etasje vest: Låst ALT B (80 + 160 dør + 80 = 352 cm) + 12-pers spisebord (300×100 cm)
- 2. etasje: Låst ALT B innebygd vest-fløy (12,1 m², 3×100 vest + 1×120 N/S) + beholder hele 10,5 m² Kott/Loft Nord m/ 70×140 kottdør!

Outputs:
  - assets/images/drawings/plan_hybrid_nord_1etg_2etg.{svg,png}
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
import generate_konsolidering as gk

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def build_plan_hybrid():
    W, H = 3360, 2380
    pb1 = PlanBuilder(ox=555, oy=560)
    pb2 = PlanBuilder(ox=2180, oy=560)
    gk.draw_konsolidering_floor1(pb1)
    gk.draw_konsolidering_floor2(pb2)

    wy1, wy2, wd, wo = gk.WEST_Y1, gk.WEST_Y2, gk.WEST_D, gk.WALL_OUT  # 345, 822, 300, 21
    wmid = (wy1 + wy2) / 2.0

    # =========================================================================
    # 1. ETASJE OVERLAY: #2 HYBRID OPEN COVERED NORTH PORCH + BASEMENT STAIR + ALT B WEST
    # =========================================================================
    # A) Update 1F west wall to ALT B (80 + 160 door + 80)
    pb1.rect(-wd, wy1 + wo, wo, (wy2 - wy1) - 2 * wo, fill="#334155", stroke="#0f172a", sw=2.2)
    pb1.window_v(-wd + wo / 2, 407.5, 487.5, wo)
    pb1.window_v(-wd + wo / 2, 679.5, 759.5, wo)
    pb1.rect(-wd - 2, 503.5, wo + 4, 160, fill="#fffbeb", stroke="none", sw=0)
    pb1.line(-wd + wo / 2, 503.5, -wd + wo / 2, 663.5, stroke="#0284c7", sw=3.2)
    pb1.text(-wd - 24, wmid, "ALT B: 80 + 160 dør + 80 (352 cm)", size=9.0, weight="800", fill="#059669", rotate=-90)

    # B) Replace enclosed north bod/kjeller & east landing (X=520..1030, Y=-250..0) with #2 HYBRID open covered porch!
    pb1.rect(520, -255, 515, 255, fill="#faf9f6", stroke="none", sw=0)
    # Clean open covered basement stair recess (X=526..866, Y=-210..0) under the 32,7° parallel roof!
    pb1.rect(526, -210, 340, 210, fill="#e2e8f0", stroke="#334155", sw=1.8, opacity=0.88)
    # Open basement stair treads going down East -> West (towards existing U.05 basement entry!)
    pb1.rect(542, -112, 306, 98, fill="#f1f5f9", stroke="#475569", sw=1.6)
    for tx in range(568, 836, 26):
        pb1.line(tx, -112, tx, -14, stroke="#64748b", sw=1.2)
    # Downward arrow (East -> West)
    pb1.line(832, -63, 558, -63, stroke="#0f172a", sw=2.0)
    pb1.poly([(552, -63), (566, -69), (566, -57)], fill="#0f172a", stroke="none")
    pb1.text(695, -146, "ÅPEN OVERBYGD KJELLERNEDGANG", size=9.4, weight="800", fill="#047857")
    pb1.text(695, -130, "(tørr & snøfri under 32,7° tak • spilerekkverk)", size=8.0, weight="700", fill="#334155")
    pb1.text(695, -45, "NED KJELLER (Ø → V)", size=8.4, weight="800", fill="#0f172a")

    # White vertical picket railing along north & east edge of open basement stair (dashed white/slate line)
    pb1.line(526, -206, 866, -206, stroke="#059669", sw=3.2, dash="8,4")
    pb1.line(862, -206, 862, -4, stroke="#059669", sw=3.2, dash="8,4")
    pb1.text(695, -190, "Hvitt spilerekkverk (åpent under svalgang-tak)", size=7.8, weight="800", fill="#047857")

    # 3 slim white square columns supporting the full 5,95 × 2,10 m 32,7° roof (X=271, X=526, X=866 at Y=-210!)
    for cx_col in (271, 518, 850):
        pb1.rect(cx_col, -210, 16, 16, fill="#ffffff", stroke="#0f172a", sw=2.0)
    # Mask old north roof label cleanly, then draw blue dashed 32,7° parallel roof contour over FULL 5,95 × 2,10 m porch!
    pb1.rect(250, -268, 660, 26, fill="#faf9f6", stroke="none", sw=0)
    pb1.rect(271 - 20, -240, (866 + 20) - (271 - 20), 240, fill="none", stroke="#0284c7", sw=2.0, dash="10,5", opacity=0.88)
    pb1.line(568.5, -240, 568.5, 0, stroke="#0284c7", sw=2.0, dash="10,5", opacity=0.88)
    pb1.text(568.5, -250, "HYBRID #2: Åpent 32,7° parallelt tak på 3 søyler (5,95 × 2,10 m • møne 5,11 m)", size=9.4, weight="800", fill="#0369a1")

    # BONUS: New 120×140 north window on Bad 1.etg (X=636..756 on Y=0 — matching Fasader bolig 300!)
    pb1.window_h(636, 756, wo / 2, wo)
    pb1.text(696, -8, "Nytt 120×140 N-vindu Bad", size=7.6, weight="800", fill="#0369a1")

    # =========================================================================
    # 2. ETASJE OVERLAY: LÅST ALT B INNEBYGD VEST-FLØY (Kott/Loft Nord 100 % BEHOLDT!)
    # =========================================================================
    outer_v = [(-wd, wy1), (0, wy1), (0, wy2), (-wd, wy2)]
    inner_v = [(-wd + wo, wy1 + wo), (0, wy1 + wo), (0, wy2 - wo), (-wd + wo, wy2 - wo)]
    pb2.poly(outer_v, fill="#334155", stroke="#0f172a", sw=2.8)
    pb2.poly(inner_v, fill="#fffbeb", stroke="#334155", sw=1.8)

    pb2.rect(-wd + 42, wy1 + 36, 178, 66, fill="#ffffff", stroke="#475569", sw=1.5, rx=6)
    pb2.rect(-wd + 42, wy1 + 36, 178, 18, fill="#e2e8f0", stroke="#64748b", sw=1.2, rx=3)
    pb2.rect(-wd + 76, wy1 + 122, 110, 48, fill="#ffffff", stroke="#475569", sw=1.4, rx=4)
    pb2.rect(-wd + 46, wy2 - 104, 64, 64, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)
    pb2.rect(-wd + 148, wy2 - 104, 64, 64, fill="#ffffff", stroke="#475569", sw=1.4, rx=8)

    for y1, y2 in [(407.5, 507.5), (533.5, 633.5), (659.5, 759.5)]:
        pb2.window_v(-wd + wo / 2, y1, y2, wo)
    pb2.window_h(-210, -90, wy1 + wo / 2, wo)
    pb2.window_h(-210, -90, wy2 - wo / 2, wo)

    pb2.text(-wd - 20, wmid, "ALT B: 3 × 100×140 (352 cm)", size=9.2, weight="800", fill="#059669", rotate=-90)
    pb2.text(-wd / 2, wy1 - 14, "1 × 120×140 (likt 1. etg)", size=8.8, weight="800", fill="#0369a1")
    pb2.text(-wd / 2, wy2 + 20, "1 × 120×140 (likt 1. etg)", size=8.8, weight="800", fill="#0369a1")

    pb2.rect(-wd + 28, wmid - 44, wd - 56, 84, fill="#ffffff", stroke="#059669", sw=1.9, rx=8, opacity=0.95)
    pb2.text(-wd / 2, wmid - 19, "INNEBYGD STUE / VERANDA", size=12.0, weight="800", fill="#047857")
    pb2.text(-wd / 2, wmid - 1, "12,1 m² innv. (14,3 m² BTA • 4,77×3,00 m)", size=10.0, weight="700", fill="#0f172a")
    pb2.text(-wd / 2, wmid + 16, "ALT B: 3×100 vest • 1×120 nord • 1×120 sør", size=8.4, weight="700", fill="#059669")
    pb2.text(-wd / 2, wmid + 31, "(hel ubrutt vestgavl • 62,5 cm hjørner)", size=8.2, weight="600", fill="#475569")

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="142" fill="#0f172a"/>',
        f'<rect x="0" y="136" width="{W}" height="6" fill="#059669"/>',
        f'<text x="64" y="60" font-size="38" font-weight="800" fill="#ffffff">{esc("M6 (#50) — HYBRID #2 NORD + ALT B VEST: KOMPLETT PLANLØSNING (1. + 2. ETG)")}</text>',
        f'<text x="64" y="106" font-size="20.5" font-weight="500" fill="#a7f3d0">{esc("Åpent 32,7° svalgang-tak på 3 søyler (tørr kjellertrapp m/ spilerekkverk + 2,55 m portal + nytt Bad-vindu N) • Beholder 10,5 m² Kott/Loft Nord • 12-pers langbord")}</text>',
        f'<g transform="translate({W - 115}, 71)">'
        '<circle cx="0" cy="0" r="38" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-24 10,14 0,6 -10,14" fill="#ffffff"/>'
        '<text x="0" y="29" font-size="14" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
        f'<text x="860" y="198" font-size="24.5" font-weight="800" fill="#0f172a" text-anchor="middle">1. ETASJE — Åpen overbygd kjellertrapp + 2,55 m portal (3 søyler) • Nytt N-vindu Bad • 12-pers bord</text>',
        f'<text x="2550" y="198" font-size="24.5" font-weight="800" fill="#0f172a" text-anchor="middle">2. ETASJE — Innebygd ALT B vest-fløy (12,1 m²) • Beholder 10,5 m² Kott/Loft Nord (70×140 kottdør)</text>',
        f'<line x1="1685" y1="168" x2="1685" y2="{H - 135}" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="10,8"/>',
    ]
    svg.extend(pb1.els)
    svg.extend(pb2.els)

    svg.append(f'<rect x="64" y="{H - 118}" width="{W - 128}" height="88" fill="#ffffff" stroke="#a7f3d0" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="96" y="{H - 80}" font-size="16" font-weight="800" fill="#047857">{esc("• HYBRID #2 NORD: Ingen lukket bodvegg -> luftig kyst-svalgang på 3 søyler, tørr & snøfri kjellernedgang m/ hvitt spilerekkverk, nytt 120×140 nordvindu i Bad 1.etg og lavere byggekostnad!")}</text>')
    svg.append(f'<text x="96" y="{H - 46}" font-size="15.5" font-weight="600" fill="#1e293b">{esc("• 2. ETASJE: Beholder hele 10,5 m² Kott / Loft Nord under det 32,7° parallelle taket (70×140 kottdør fra Hovedsoverom) + 12,1 m² innebygd ALT B vest-fløy (3×100 vest + 1×120 N/S)!")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "plan_hybrid_nord_1etg_2etg.svg")
    out_png = os.path.join(OUT_DIR, "plan_hybrid_nord_1etg_2etg.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_svg}")
    subprocess.run(
        ["/usr/bin/inkscape", "--export-type=png", "--export-width=2800", f"--export-filename={out_png}", out_svg],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"Exported {out_png}")


if __name__ == "__main__":
    build_plan_hybrid()
