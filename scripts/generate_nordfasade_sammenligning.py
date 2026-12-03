#!/usr/bin/env python3
"""
Generate a dedicated visual comparison sheet for 3 architectural roof & golden-ratio
solutions on FASADE NORD (Myrteveien 6 — Konsolidering):

  ALT 1 — Lavt symmetrisk saltak (18°, 5,85 m bredt: 67,6 % / 32,4 % på hovedgavl, møne 3,85 m)
  ALT 2 — Klassisk valmtak (22°, 6,16 m bredt: bod/portal 63,6 % / 36,4 % gylne snitt, møne 3,75 m)
  ALT 3 — Stramt pulttak mot nord (15°, 6,16 m bredt: bod/portal 63,6 % / 36,4 %, topp 3,42 m)

All 3 shift the aligned 1F/2F north stair windows west to 85 cm from the west corner
(mirroring the south gable!) so there is generous breathing room between roof & windows,
while keeping the stroller nook under the roof west of the front door.

Output:
  - assets/images/drawings/sammenligning_nordfasade.svg
"""

import math
import os
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_fasader_alle4 import ElevDraw, esc
from generate_fasader_konsolidering import (
    W_MAIN, WEST_D, NORTH_D, Z_EAVES, Z_RIDGE_MAIN, Z_RIDGE_WING,
    X_STOP, T_MAIN, draw_picket_railing,
)

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_north_base(d: ElevDraw):
    """Shared main north gable (8,66 m) + 3,00 m west wing + shifted Trapp windows (85 cm from west corner!)."""
    d.rect(-80, -960, 1340, 960, fill="#f0f9ff", opacity=0.45)
    d.rect(-80, 0, 1340, 38, fill="#dcfce7", opacity=0.8)
    d.line(-80, 0, 1260, 0, stroke="#15803d", sw=3)

    # 3,00 m WEST WING on RIGHT (x_plot = 866..1166)
    d.rect(W_MAIN, -320, WEST_D, 320, fill="#f8fafc", stroke="#1e293b", sw=2.4)
    d.siding(W_MAIN, -320, WEST_D, 280)
    d.rect(W_MAIN, -40, WEST_D, 40, fill="#64748b", stroke="#334155", sw=1.5)
    d.solid_door(951, -270, 100, 230, glass_top=True)
    d.rect(961, -254, 80, 146, fill="#dbeafe", stroke="#475569", sw=1.2)
    d.line(961, -198, 1041, -198, stroke="#ffffff", sw=3.0)
    d.text(1001, -284, "Verandadør NV", size=9.2, weight="800", fill="#0369a1")
    d.rect(W_MAIN, -320, WEST_D, 22, fill="#ffffff", stroke="#1e293b", sw=1.8)
    d.rect(W_MAIN + WEST_D - 24, -Z_EAVES + 14, 18, Z_EAVES - 334, fill="#ffffff", stroke="#1e293b", sw=1.8)
    draw_picket_railing(d, W_MAIN, W_MAIN + WEST_D - 24, 320, 102)
    d.poly([(W_MAIN - X_STOP, -Z_RIDGE_WING), (W_MAIN + WEST_D + 60, -Z_RIDGE_WING),
            (W_MAIN + WEST_D + 60, -595), (W_MAIN, -595)], fill="#1e293b", stroke="#0f172a", sw=2.1)
    for ry in range(int(-Z_RIDGE_WING) + 24, -595, 28):
        d.line(W_MAIN, ry, W_MAIN + WEST_D + 56, ry, stroke="#334155", sw=0.9)

    # Original chimney behind north gable
    d.rect(636, -905, 95, 195, fill="#7c2d12", stroke="#431407", sw=2.1)
    d.rect(630, -915, 107, 11, fill="#475569", stroke="#0f172a", sw=1.4)

    # Main 8,66 m NORTH GABLE (x_plot = 0..866)
    d.poly([(0, 0), (W_MAIN, 0), (W_MAIN, -Z_EAVES), (433, -Z_RIDGE_MAIN), (0, -Z_EAVES)],
           fill="#ffffff", stroke="#0f172a", sw=2.8)
    d.siding(0, -Z_EAVES, W_MAIN, Z_EAVES - 40)
    d.rect(0, -40, W_MAIN, 40, fill="#64748b", stroke="#334155", sw=1.5)
    z_ov_m = -(Z_EAVES - 60.0 * T_MAIN)
    d.poly([(-60, z_ov_m), (433, -Z_RIDGE_MAIN - 16), (W_MAIN + 60, z_ov_m),
            (W_MAIN + 46, z_ov_m + 12), (433, -Z_RIDGE_MAIN + 6), (-46, z_ov_m + 12)],
           fill="#1e293b", stroke="#0f172a", sw=1.9)

    # SHIFTED NORTH STAIR WINDOWS — 85 cm from west corner (EXACT mirror of south gable!)
    # 2F Hall/Trapp M12×14: x_plot = 661..781 (X_plan = 85..205)
    # 1F Trapp M6×14:       x_plot = 721..781 (X_plan = 85..145) — 100 % flush under right half & center mullion!
    d.kors_win(721, -270, 60, 140, single=True)
    d.text(751, -95, "Trapp (85 cm)", size=8.8, weight="700", fill="#047857")
    d.kors_win(661, -550, 120, 140, single=False)
    d.text(721, -568, "Hall / Trapp 2.etg", size=9.2, weight="700", fill="#047857")
    d.kors_win(373, -768, 120, 110, single=False)

    # Dashed golden-ratio reference guide on 8,66 m main gable (61,8 % = 535 cm)
    d.line(535, -605, 535, 18, stroke="#d97706", sw=1.4, dash="7,5")
    d.text(535, -616, "φ = 61,8 % (5,35 m)", size=8.6, weight="800", fill="#d97706")

    # Slate patio NV
    d.rect(W_MAIN, -22, WEST_D, 22, fill="#64748b", opacity=0.72, stroke="#334155", sw=1.4)
    d.text(W_MAIN + WEST_D / 2, -6, "Skiferplatting NV", size=8.8, weight="700", fill="#ffffff")


def draw_annex_walls_and_portal(d: ElevDraw, px_l: float, px_r: float, z_eaves: float, has_sidefelt: bool):
    """Draw the 3,92 m enclosed bod/kjeller + open portal (px_l..px_r) with door & stroller space."""
    # Enclosed 3,92 m Kjeller + Utebod (x_plot = 0..px_l)
    d.rect(0, -z_eaves, px_l, z_eaves, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(0, -z_eaves, px_l, z_eaves - 40)
    d.rect(0, -40, px_l, 40, fill="#475569", stroke="#1e293b", sw=1.5)
    d.kors_win(136, -264, 120, 140, single=False)
    d.text(196, -72, "Kjeller + Utebod (3,92 m)", size=9.4, weight="700", fill="#475569")

    # Open covered entrance portal (px_l..px_r)
    d.rect(px_l, -z_eaves, px_r - px_l, z_eaves - 22, fill="#e2e8f0", opacity=0.30)
    if has_sidefelt:
        # Door + 34 cm sidefelt shifted slightly east toward X=470 -> X_plan = 328..462 -> x_plot = 404..538
        d.rect(404, -264, 34, 224, fill="#f8fafc", stroke="#334155", sw=1.3)
        d.rect(409, -252, 24, 144, fill="#dbeafe", stroke="#475569", sw=1.0)
        d.line(409, -204, 433, -204, stroke="#ffffff", sw=2.2)
        d.line(409, -158, 433, -158, stroke="#ffffff", sw=2.2)
        d.solid_door(442, -264, 100, 224, glass_top=True)
        # Subtle stroller silhouette icon west of door (x_plot = 552..598)
        d.rect(552, -128, 46, 86, fill="#e0f2fe", stroke="#0284c7", sw=1.2)
        d.text(575, -84, "Vogn", size=7.8, weight="800", fill="#0369a1")
    else:
        # 100 cm paneled glass door (no separate sidefelt -> X_plan = 368..468 -> x_plot = 398..498 -> 72 cm net stroller nook!)
        d.solid_door(408, -264, 100, 224, glass_top=True)
        d.rect(518, -128, 48, 86, fill="#e0f2fe", stroke="#0284c7", sw=1.2)
        d.text(542, -84, "Vogn", size=7.8, weight="800", fill="#0369a1")

    # Portal columns, horizontal header beam & slab
    d.rect(px_l, -z_eaves, 15, z_eaves - 22, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d.rect(px_r - 15, -z_eaves, 15, z_eaves - 22, fill="#ffffff", stroke="#1e293b", sw=1.7)
    d.rect(px_l, -z_eaves, px_r - px_l, 14, fill="#ffffff", stroke="#1e293b", sw=1.5)
    d.rect(px_l, -22, px_r - px_l, 22, fill="#94a3b8", stroke="#334155", sw=1.5)


def draw_side_profile_snippet(d: ElevDraw, roof_type: str, z_eaves: float, z_top: float, pitch_deg: float, accent: str):
    """Draw a compact side-elevation snippet (FASADE ØST north end) showing the annex roof profile next to the 2-story house."""
    d.rect(-40, -680, 560, 680, fill="#f0f9ff", opacity=0.40)
    d.rect(-40, 0, 560, 32, fill="#dcfce7", opacity=0.8)
    d.line(-40, 0, 520, 0, stroke="#15803d", sw=2.6)

    # North end of main house east facade (x = 0..220)
    d.rect(0, -Z_EAVES, 220, Z_EAVES, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(0, -Z_EAVES, 220, Z_EAVES - 40)
    d.rect(0, -40, 220, 40, fill="#64748b", stroke="#334155", sw=1.4)
    # Bad 1.etg & Hovedsov windows (140 cm from north edge = x = 40..160 in snippet)
    d.kors_win(20, -270, 120, 140, single=False)
    d.kors_win(20, -550, 120, 140, single=False)
    # Main roof eaves edge
    d.rect(-20, -645, 250, 55, fill="#1e293b", stroke="#0f172a", sw=1.8)

    # 2,10 m north annex side wall (x = 220..430) + 100/210 Kjeller/Bod door
    d.rect(220, -z_eaves, NORTH_D, z_eaves, fill="#ffffff", stroke="#0f172a", sw=2.4)
    d.siding(220, -z_eaves, NORTH_D, z_eaves - 40)
    d.rect(220, -40, NORTH_D, 40, fill="#475569", stroke="#1e293b", sw=1.4)
    d.solid_door(290, -252, 100, 212, glass_top=True)

    # Annex roof side profile
    ov_n = 30.0
    if roof_type == "gable":
        # Saltak seen from east: rectangle from z_eaves up to z_top
        d.rect(220, -z_top, NORTH_D + ov_n, z_top - z_eaves + 10, fill="#1e293b", stroke="#0f172a", sw=2.0)
        for ry in range(int(-z_top) + 22, int(-z_eaves) + 4, 24):
            d.line(224, ry, 220 + NORTH_D + ov_n - 4, ry, stroke="#334155", sw=0.9)
    elif roof_type == "hip":
        # Valmtak seen from east: trapezoidal/sloped roof falling toward north!
        d.poly([(220, -z_top), (220, -z_eaves + 10), (220 + NORTH_D + ov_n, -z_eaves + 10),
                (220, -z_top)], fill="#1e293b", stroke="#0f172a", sw=2.0)
        # Actually from east, a hip roof shows the triangular/sloped east hip slope + north hip edge!
        d.poly([(220, -z_top), (220 + NORTH_D + ov_n, -z_eaves + 10), (220, -z_eaves + 10)],
               fill="#1e293b", stroke="#0f172a", sw=2.0)
    elif roof_type == "shed":
        # Pulttak seen from east: crisp slim sloped roof profile (20 cm thick fascia)
        d.poly([(220, -z_top), (220 + NORTH_D + ov_n, -z_eaves),
                (220 + NORTH_D + ov_n, -z_eaves + 16), (220, -z_top + 16)],
               fill="#1e293b", stroke="#0f172a", sw=2.0)
        # White siding triangle under shed roof
        d.poly([(220, -z_top + 16), (220 + NORTH_D, -z_eaves + 16), (220, -z_eaves + 16)],
               fill="#ffffff", stroke="#1e293b", sw=1.4)

    # Dashed 2F window sill reference line (Z = 410)
    d.line(145, -410, 470, -410, stroke="#059669", sw=1.2, dash="5,4")
    d.text(355, -418, "Underkant 2.etg vindu (4,10 m)", size=8.0, weight="700", fill="#047857")

    # Height marker for annex roof top
    d.line(472, 0, 472, -z_top, stroke=accent, sw=1.6)
    d.line(465, 0, 479, 0, stroke=accent, sw=1.6)
    d.line(465, -z_top, 479, -z_top, stroke=accent, sw=1.6)
    d.text(482, -z_top / 2, f"{z_top/100:.2f} m", size=9.5, weight="800", fill=accent, anchor="start")
    d.text(240, -662, f"SIDEPROFIL ØST ({pitch_deg:.0f}°)", size=11.5, weight="800", fill="#0f172a")


def draw_option_row(svg_els, oy: float, badge: str, title: str, subtitle: str,
                    roof_type: str, px_r: float, pitch_deg: float, z_eaves: float,
                    has_sidefelt: bool, accent: str, pros: list):
    s = 0.62
    d_n = ElevDraw(ox=120, oy=oy, scale=s)
    d_e = ElevDraw(ox=1050, oy=oy, scale=s)

    draw_north_base(d_n)
    px_l = 392.0
    draw_annex_walls_and_portal(d_n, px_l, px_r, z_eaves, has_sidefelt=has_sidefelt)

    t_p = math.tan(math.radians(pitch_deg))
    nx_mid = px_r / 2.0

    if roof_type == "gable":
        z_top = z_eaves + nx_mid * t_p
        ov = 22.0
        z_ov = -(z_eaves - ov * t_p)
        d_n.poly([(0, -z_eaves), (nx_mid, -z_top), (px_r, -z_eaves)], fill="#ffffff", stroke="#0f172a", sw=2.2)
        for sy in range(int(-z_eaves) - 24, int(-z_top) + 10, -24):
            frac = (-sy - z_eaves) / (z_top - z_eaves)
            hw = nx_mid * (1.0 - frac) - 8
            if hw > 14:
                d_n.line(nx_mid - hw, sy, nx_mid + hw, sy, stroke="#e2e8f0", sw=0.85)
        d_n.poly([(-ov, z_ov), (nx_mid, -z_top - 13), (px_r + ov, z_ov),
                  (px_r + ov - 9, z_ov + 9), (nx_mid, -z_top + 4), (-ov + 9, z_ov + 9)],
                 fill="#1e293b", stroke="#0f172a", sw=1.8)
        d_n.text(nx_mid - 35, -z_top - 24, f"{pitch_deg:.0f}° lavt saltak — møne {z_top/100:.2f} m", size=9.6, weight="800", fill=accent)
    elif roof_type == "hip":
        # 22° valmtak: 2,10 m dybde + 30 cm utstikk = 2,40 m -> rise = 240 * tan(22°) = 97 cm -> z_top = 382 cm!
        run_n = NORTH_D + 30.0
        rise = run_n * t_p
        z_top = z_eaves + rise
        ov = 22.0
        z_ov = z_eaves - ov * t_p
        # Hip ridge runs horizontally at z_top from x = run_n to x = px_r - run_n (both slopes 22°!)
        rx1 = min(nx_mid - 20, run_n - ov)
        rx2 = max(nx_mid + 20, px_r - (run_n - ov))
        d_n.poly([(-ov, -z_ov), (rx1, -z_top), (rx2, -z_top), (px_r + ov, -z_ov)],
                 fill="#1e293b", stroke="#0f172a", sw=2.0)
        for ry in range(int(-z_top) + 20, int(-z_ov) - 6, 22):
            frac = (-ry - z_ov) / (z_top - z_ov)
            lx = -ov + (rx1 + ov) * frac
            rx = (px_r + ov) - ((px_r + ov) - rx2) * frac
            d_n.line(lx + 6, ry, rx - 6, ry, stroke="#334155", sw=0.85)
        # Subtle white fascia board under eaves
        d_n.rect(-ov, -z_ov, px_r + 2 * ov, 10, fill="#ffffff", stroke="#1e293b", sw=1.3)
        d_n.text(nx_mid - 40, -z_top - 18, f"{pitch_deg:.0f}° valmtak — møne {z_top/100:.2f} m (31 cm under 2F vindu!)", size=9.6, weight="800", fill=accent)
    elif roof_type == "shed":
        # 15° pulttak mot nord: 2,10 m + 30 cm utstikk = 2,40 m -> rise = 240 * tan(15°) = 64 cm -> z_top = 344 cm!
        run_n = NORTH_D + 30.0
        z_top = z_eaves + run_n * t_p
        ov = 22.0
        d_n.poly([(-ov, -z_eaves), (-ov, -z_top), (px_r + ov, -z_top), (px_r + ov, -z_eaves)],
                 fill="#1e293b", stroke="#0f172a", sw=2.0)
        for ry in range(int(-z_top) + 18, int(-z_eaves) - 6, 18):
            d_n.line(-ov + 6, ry, px_r + ov - 6, ry, stroke="#334155", sw=0.85)
        d_n.rect(-ov, -z_eaves, px_r + 2 * ov, 10, fill="#ffffff", stroke="#1e293b", sw=1.3)
        d_n.text(nx_mid - 40, -z_top - 18, f"{pitch_deg:.0f}° pulttak — topp {z_top/100:.2f} m (68 cm under 2F vindu!)", size=9.6, weight="800", fill=accent)

    # Clear window gap dimension arrow (between portal column px_r and 1F Trapp window x=721!)
    gap_cm = 721 - px_r
    d_n.line(px_r + 4, -180, 717, -180, stroke="#059669", sw=1.8)
    d_n.line(px_r + 4, -188, px_r + 4, -172, stroke="#059669", sw=1.8)
    d_n.line(717, -188, 717, -172, stroke="#059669", sw=1.8)
    d_n.text((px_r + 721) / 2, -190, f"{gap_cm:.0f} cm fri", size=8.6, weight="800", fill="#047857")

    # Bottom dimensions + Golden Ratio percentages
    pct_ann = 100.0 * px_r / W_MAIN
    pct_free = 100.0 - pct_ann
    pct_bod = 100.0 * px_l / px_r
    pct_port = 100.0 - pct_bod
    d_n.dim_h(0, px_l, 56, f"3,92 m ({pct_bod:.0f}%)", color="#ea580c", bold=True)
    d_n.dim_h(px_l, px_r, 56, f"{(px_r-px_l)/100:.2f} m ({pct_port:.0f}%)", color="#0369a1", bold=True)
    d_n.dim_h(px_r, W_MAIN, 56, f"{(W_MAIN-px_r)/100:.2f} m ({pct_free:.0f}%)", color="#047857", bold=True)
    d_n.dim_h(W_MAIN, W_MAIN + WEST_D, 56, "3,00 m vest", color="#475569")
    d_n.dim_h(0, px_r, 98, f"Tilbygg: {px_r/100:.2f} m = {pct_ann:.1f} % av 8,66 m gavl", color=accent, bold=True)

    draw_side_profile_snippet(d_e, roof_type, z_eaves, z_top, pitch_deg, accent)

    # Row header banner + summary card on right
    top_y = oy - 655
    svg_els.append(f'<rect x="44" y="{top_y}" width="2112" height="58" fill="#ffffff" stroke="{accent}" stroke-width="2.5" rx="10"/>')
    svg_els.append(f'<rect x="44" y="{top_y}" width="118" height="58" fill="{accent}" rx="10"/>')
    svg_els.append(f'<text x="103" y="{top_y + 37}" font-size="22" font-weight="800" fill="#ffffff" text-anchor="middle">{esc(badge)}</text>')
    svg_els.append(f'<text x="182" y="{top_y + 27}" font-size="21" font-weight="800" fill="#0f172a">{esc(title)}</text>')
    svg_els.append(f'<text x="182" y="{top_y + 49}" font-size="14" font-weight="600" fill="#475569">{esc(subtitle)}</text>')

    svg_els.extend(d_n.els)
    svg_els.extend(d_e.els)

    # Right-side bullet card
    cx, cy = 1435, oy - 425
    svg_els.append(f'<rect x="{cx}" y="{cy}" width="720" height="430" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="12"/>')
    svg_els.append(f'<rect x="{cx}" y="{cy}" width="720" height="42" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" rx="12"/>')
    svg_els.append(f'<text x="{cx + 22}" y="{cy + 28}" font-size="16" font-weight="800" fill="{accent}">{esc("Proporsjoner, vindusklaring og funksjon")}</text>')
    py = cy + 78
    for lbl, desc in pros:
        svg_els.append(f'<text x="{cx + 22}" y="{py}" font-size="15" font-weight="800" fill="#0f172a">{esc("• " + lbl)}</text>')
        svg_els.append(f'<text x="{cx + 36}" y="{py + 21}" font-size="12.8" font-weight="500" fill="#334155">{esc(desc)}</text>')
        py += 62


def main():
    W, H = 2200, 2460
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="128" fill="#0f172a"/>',
        f'<rect x="0" y="122" width="{W}" height="6" fill="#059669"/>',
        f'<text x="48" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — SAMMENLIGNING NORDFASADE: TAKFORM, VINDUER & GYLNE SNITT")}</text>',
        f'<text x="48" y="96" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Alle 3 flytter trappevinduene vestover til 85 cm fra hjørnet (speilet m/ sørgavl -> 100 % fri av tak!) og gjør nord-taket 1,1–1,6 m lavere enn dagens 32,7°")}</text>',
    ]

    # ALT 1: Lavt 18° saltak, 5,85 m bredt
    draw_option_row(
        svg, oy=820,
        badge="ALT 1",
        title="Lavt, stramt saltak (18°) — smalere tilbygg (5,85 m = 67,6 % / 32,4 %)",
        subtitle="Nærmest gylne snitt på 8,66 m hovedgavl uten å flytte innevegger • Møne 3,85 m (1,21 m lavere enn i dag!)",
        roof_type="gable", px_r=585.0, pitch_deg=18.0, z_eaves=290.0,
        has_sidefelt=False, accent="#0369a1",
        pros=[
            ("Gylne snitt på hovedgavlen (67,6 % / 32,4 %):", "Minst mulig bredde (5,85 m) med full barnevognplass vest for døra (uten å flytte innvendige vegger)."),
            ("1,21 m lavere møne (3,85 m vs. 5,06 m):", "Takmønet holder seg 25 cm UNDER underkant av 2. etg vindu — mye lettere på både nord-, øst- og vestfasade!"),
            ("136 cm fri vegg til 1. etg trappevindu:", "2. etg og 1. etg trappevindu står helt fritt og luftig med 85 cm til vesthjørnet (eksakt som sørgavlen)."),
            ("Inngangsdør & barnevogn:", "100 cm ytterdør med stort glassfelt (uten eget sidefelt) gir 72 cm netto nisje til barnevogn under tak."),
            ("Stiluttrykk:", "Beholder klassisk gavl-form over inngangen, men strammere og underordnet hovedtaket."),
        ],
    )

    # ALT 2: Klassisk 22° valmtak, 6,16 m bredt
    draw_option_row(
        svg, oy=1600,
        badge="ALT 2",
        title="Klassisk valmtak (22°) — bod/portal i eksakt gylne snitt (6,16 m = 64 % / 36 %)",
        subtitle="Taket faller innover fra alle 3 sider • Møne kun 3,79 m (31 cm under 2F vindu!) • Beholder sidefelt + barnevogn!",
        roof_type="hip", px_r=616.0, pitch_deg=22.0, z_eaves=282.0,
        has_sidefelt=True, accent="#047857",
        pros=[
            ("Halvert visuelt takvolum fra alle vinkler:", "Valmingen skråner bort fra både 2. etg-vinduet og sidefasadene — superlett profil fra både øst, vest og nord!"),
            ("Gylne snitt i selve tilbygget (63,6 % / 36,4 %):", "3,92 m bod + 2,24 m portal (6,16 m totalt) — harmonisk 1940/50-talls norsk inngangsparti."),
            ("Beholder BÅDE sidefelt OG barnevogn:", "100 cm ytterdør + 34 cm sidefelt i slusen + 65–70 cm lun nisje til barnevogn vest for døra."),
            ("105 cm fri vegg til 1. etg trappevindu:", "Null konflikt mellom takkant og vinduer — skråtaket trekker seg innover bort fra 2. etg-vinduet."),
            ("Anbefaling for helhet:", "Veldig typisk og elegant løsning på eldre norske eneboliger/tomannsboliger med saltak på hovedkroppen."),
        ],
    )

    # ALT 3: Stramt 15° pulttak mot nord, 6,16 m bredt
    draw_option_row(
        svg, oy=2360,
        badge="ALT 3",
        title="Stramt pulttak mot nord (15°) — lavest og roligst fasade (topp 3,42 m)",
        subtitle="68 cm under 2. etg vindu • Helt horisontal gesims — viser maks av den opprinnelige nordgavlen!",
        roof_type="shed", px_r=616.0, pitch_deg=15.0, z_eaves=278.0,
        has_sidefelt=True, accent="#b45309",
        pros=[
            ("Minst tak på nord- og sidefasader (topp 3,42 m):", "1,64 m lavere enn dagens 32,7°-tak! Hele 2. etasje og hovedgavlen puster helt fritt over tilbygget."),
            ("Ingen skrå takkant mot vest eller øst:", "Taket faller kun mot nord -> helt vannrett, rolig gesimslinje som aldri kommer nær trappevinduene."),
            ("Beholder BÅDE sidefelt OG barnevogn:", "Full 2,24 m portal med 100 cm ytterdør, 34 cm sidefelt og lun plass til barnevogn vest for døra."),
            ("Enklest og rimeligst å bygge:", "Rett takflate rett inn i hovedveggen uten gradrenner eller komplekse valmsperrer (god snøavrenning mot nord)."),
            ("Stiluttrykk:", "Klassisk, nøkternt og tidløst (veldig vanlig på 1940-tallshus) — hovedhuset beholder all oppmerksomhet."),
        ],
    )

    svg.append("</svg>")
    out = os.path.join(OUT_DIR, "sammenligning_nordfasade.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
