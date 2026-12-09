#!/usr/bin/env python3
"""2x2 visual comparison of 4 window/door rhythms for the 2-story enclosed West Wing (4,77 m).
All 4 options keep the standard 160 cm (M16x23) double veranda door matching the south doors,
seamless continuous white clapboard gable (no 2F/loft seam), and 100 % flush outer edges 1F = 2F:

  ALT A (392 cm span, 42,5 cm corners): 2F 3x 120x140  | 1F 100 + 160 dor + 100
  ALT B (352 cm span, 62,5 cm corners): 2F 3x 100x140  | 1F  80 + 160 dor +  80
  ALT C (328 cm span, 74,5 cm corners): 2F 60+160+60   | 1F  60 + 160 dor +  60
  ALT D (328 cm span, 74,5 cm corners): 2F 2x 120x140  | 1F  60 + 160 dor +  60
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import esc
import generate_fasader_konsolidering as gf
from generate_fasader_alle4 import ElevDraw

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

OPTIONS = [
    {
        "id": "ALT A",
        "title": "ALT A — Maks glass: 3 × 120 over 100 + 160 dør + 100",
        "badge": "392 cm • 42,5 cm hjørner",
        "badge_bg": "#0284c7",
        "sub": "2.etg: 42,5 | 120 | 16 | 120 | 16 | 120 | 42,5  •  1.etg: 42,5 | 100 | 16 | 160 dør | 16 | 100 | 42,5",
        "note": "Størst utsyn & dagslys • Kun standard moduler (M12, M10, M16) • Smale hjørner (42,5 cm)",
        "w2": [(387.5, 120, False), (523.5, 120, False), (659.5, 120, False)],
        "w1": [(387.5, 100, False), (679.5, 100, False)],
        "door": (503.5, 160),
    },
    {
        "id": "ALT B",
        "title": "ALT B — Balansert 3-fags: 3 × 100 over 80 + 160 dør + 80",
        "badge": "352 cm • 62,5 cm hjørner",
        "badge_bg": "#059669",
        "sub": "2.etg: 62,5 | 100 | 26 | 100 | 26 | 100 | 62,5  •  1.etg: 62,5 | 80 | 16 | 160 dør | 16 | 80 | 62,5",
        "note": "3 vinduer oppe + roligere hjørner (62,5 cm) • Slankere 1-rammers sidefelt nede • Standard M10/M8/M16",
        "w2": [(407.5, 100, False), (533.5, 100, False), (659.5, 100, False)],
        "w1": [(407.5, 80, True), (679.5, 80, True)],
        "door": (503.5, 160),
    },
    {
        "id": "ALT C",
        "title": "ALT C — 100 % lik rytme: 60 + 160 + 60 over 60 + 160 dør + 60",
        "badge": "328 cm • 74,5 cm hjørner",
        "badge_bg": "#7c3aed",
        "sub": "2.etg: 74,5 | 60 | 24 | 160 | 24 | 60 | 74,5  •  1.etg: 74,5 | 60 | 24 | 160 dør | 24 | 60 | 74,5",
        "note": "Hver eneste stolpe og karm flukter 100 % vertikalt • Romslige, klassiske hjørner (74,5 cm)",
        "w2": [(419.5, 60, True), (503.5, 160, False), (687.5, 60, True)],
        "w1": [(419.5, 60, True), (687.5, 60, True)],
        "door": (503.5, 160),
    },
    {
        "id": "ALT D",
        "title": "ALT D — Klassisk 2-fags gavl: 2 × 120 over 60 + 160 dør + 60",
        "badge": "328 cm • 74,5 cm hjørner",
        "badge_bg": "#b45309",
        "sub": "2.etg: 74,5 | 120 | 88 | 120 | 74,5  •  1.etg: 74,5 | 60 | 24 | 160 dør | 24 | 60 | 74,5",
        "note": "Tradisjonell kystvilla-rytme lik resten av huset • Flukter 100 % i ytterkant (328 cm) • Kun standard M12/M6/M16",
        "w2": [(419.5, 120, False), (627.5, 120, False)],
        "w1": [(419.5, 60, True), (687.5, 60, True)],
        "door": (503.5, 160),
    },
]


def draw_west_option(opt, ox, oy, scale):
    d = ElevDraw(ox=ox, oy=oy, scale=scale)
    orig_picket = gf.draw_picket_railing
    def picket_south_only(ed, x1, x2, z_floor=320.0, h=102.0):
        if x1 >= 1000:
            orig_picket(ed, x1, x2, z_floor, h)
    gf.draw_picket_railing = picket_south_only
    try:
        gf.draw_west_konsolidering(d)
    finally:
        gf.draw_picket_railing = orig_picket

    # Remove the bottom dimension text clutter from base west elevation by keeping clean frame,
    # then draw the seamless continuous white gable pentagon (Z=40 -> eaves -> 32,7° ridge, NO 2F/loft seam!)
    z_rw = -gf.Z_RIDGE_WING
    z_ov_w = -(gf.Z_EAVES - 60.0 * gf.T_MAIN)
    d.poly([
        (gf.WY1, -40), (gf.WY2, -40), (gf.WY2, -gf.Z_EAVES),
        (gf.WMID, z_rw), (gf.WY1, -gf.Z_EAVES),
    ], fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(gf.WY1, -gf.Z_EAVES, gf.W_CW, gf.Z_EAVES - 40)
    for sy in range(-628, int(z_rw) + 8, -22):
        frac = (-sy - gf.Z_EAVES) / (gf.Z_RIDGE_WING - gf.Z_EAVES)
        hw = (gf.W_CW / 2.0) * (1.0 - frac) - 4
        if hw > 14:
            d.line(gf.WMID - hw, sy, gf.WMID + hw, sy, stroke="#e2e8f0", sw=0.85)

    # 1F side windows + 160 door
    for x, w, single in opt["w1"]:
        d.kors_win(x, -270, w, 140, single=single)
    dx, dw = opt["door"]
    d.french_door_kors(dx, -270, dw, 228)

    # 2F windows
    for x, w, single in opt["w2"]:
        d.kors_win(x, -550, w, 140, single=single)

    # Dark 32,7° gable verge
    d.poly([
        (gf.WY1 - 60, z_ov_w), (gf.WMID, z_rw - 15), (gf.WY2 + 60, z_ov_w),
        (gf.WY2 + 48, z_ov_w + 11), (gf.WMID, z_rw + 4), (gf.WY1 - 48, z_ov_w + 11),
    ], fill="#1e293b", stroke="#0f172a", sw=2.0)

    return d.els


def main():
    W, H = 3040, 2120
    card_w, card_h = 1460, 930
    positions = [(40, 148), (1540, 148), (40, 1118), (1540, 1118)]

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#f1f5f9"/>',
        f'<rect x="0" y="0" width="{W}" height="118" fill="#0f172a"/>',
        f'<rect x="0" y="112" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="52" y="52" font-size="34" font-weight="800" fill="#ffffff">{esc("SAMMENLIGNING — FASADE VEST (4 LØSNINGER FOR 2-ETG VEST-FLØY)")}</text>',
        f'<text x="52" y="92" font-size="19" font-weight="500" fill="#bae6fd">{esc("Alle 4 beholder standard 160 cm verandadør (lik sørfasaden), hel ubrutt vestgavl uten etasjeskille og 100 % fluktende ytterkanter oppe/nede")}</text>',
    ]

    for idx, (opt, (cx, cy)) in enumerate(zip(OPTIONS, positions)):
        clip_id = f"clip_card_{idx}"
        svg.append(f'<defs><clipPath id="{clip_id}"><rect x="{cx}" y="{cy + 98}" width="{card_w}" height="{card_h - 144}" rx="0"/></clipPath></defs>')
        # Card shell
        svg.append(f'<rect x="{cx}" y="{cy}" width="{card_w}" height="{card_h}" fill="#faf9f6" stroke="#cbd5e1" stroke-width="2" rx="14"/>')
        # Card header bar
        svg.append(f'<rect x="{cx}" y="{cy}" width="{card_w}" height="96" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5" rx="14"/>')
        svg.append(f'<rect x="{cx}" y="{cy + 78}" width="{card_w}" height="18" fill="#ffffff"/>')
        svg.append(f'<line x1="{cx}" y1="{cy + 96}" x2="{cx + card_w}" y2="{cy + 96}" stroke="#e2e8f0" stroke-width="1.5"/>')
        svg.append(f'<text x="{cx + 26}" y="{cy + 40}" font-size="24" font-weight="800" fill="#0f172a">{esc(opt["title"])}</text>')
        svg.append(f'<text x="{cx + 26}" y="{cy + 74}" font-size="15.5" font-weight="600" fill="#475569">{esc(opt["sub"])}</text>')
        # Pill badge
        bw = 264
        svg.append(f'<rect x="{cx + card_w - bw - 22}" y="{cy + 16}" width="{bw}" height="34" fill="{opt["badge_bg"]}" rx="17"/>')
        svg.append(f'<text x="{cx + card_w - bw / 2 - 22}" y="{cy + 39}" font-size="15" font-weight="800" fill="#ffffff" text-anchor="middle">{esc(opt["badge"])}</text>')

        # Elevation inside clipped body
        # West facade X spans roughly -210..1396 (total ~1606 cm). At scale=0.72 -> ~1156 px wide; center inside card_w=1460
        scale = 0.70
        ox = cx + 275
        oy = cy + 795
        els = draw_west_option(opt, ox, oy, scale)
        svg.append(f'<g clip-path="url(#{clip_id})">')
        svg.extend(els)
        svg.append('</g>')

        # Card footer note
        svg.append(f'<line x1="{cx}" y1="{cy + card_h - 46}" x2="{cx + card_w}" y2="{cy + card_h - 46}" stroke="#e2e8f0" stroke-width="1.5"/>')
        svg.append(f'<text x="{cx + 26}" y="{cy + card_h - 17}" font-size="15.5" font-weight="700" fill="#334155">{esc(opt["note"])}</text>')

    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "sammenligning_fasade_vest_4alt.svg")
    out_png = os.path.join(OUT_DIR, "sammenligning_fasade_vest_4alt.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_svg}")
    subprocess.run(
        ["/usr/bin/inkscape", "--export-type=png", "--export-width=2600", f"--export-filename={out_png}", out_svg],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"Exported {out_png}")


if __name__ == "__main__":
    main()
