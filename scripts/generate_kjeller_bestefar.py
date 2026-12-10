#!/usr/bin/env python3
"""100 % trofast digitalisering av bestefars opprinnelige kjellerplan (side_06.jpg):
- Ytre mål grunnflate: 8,55 m (N/S) × 11,50 m (Ø/V)
- Vestside: 4,10 m (nord) + 4,00 m (vest-utstikk, 2,40 m dypt) + 3,40 m (sør) = 11,50 m
- Alle eksisterende vegger, rom, pipe, 2 sluk, gammel trapp, 2,40 m utvendig vesttrapp,
  samt statusnotat for 2023-utgraving av NØ (4,00 m gl. oljetankrom) og SØ (2,65 m gl. blindrom).
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def draw_circle(pb: PlanBuilder, cx, cy, r, fill="none", stroke="#0284c7", sw=1.4, dash=None):
    px, py = pb.p(cx, cy)
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')


def draw_bestefar_kjeller(pb: PlanBuilder):
    # Outer foundation: 8,55 × 11,50 m (X = 0..855, Y = 0..1150, 38 cm concrete outer walls)
    W_M, L_M = 855, 1150
    WT = 38
    IX0, IX1 = WT, W_M - WT     # 38..817 (779 cm)
    IY0, IY1 = WT, L_M - WT     # 38..1112 (1074 cm)

    # West bump-out: 4,00 m N-S (Y = 410..810) × 2,40 m W (X = -240..0)
    WY1, WY2, WD = 410, 810, 240

    # =========================================================================
    # 1. OUTER CONCRETE SHELL (8,55 × 11,50 m + 2,40 × 4,00 m VEST-UTSTIKK)
    # =========================================================================
    pb.rect(0, 0, W_M, L_M, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(-WD, WY1, WD + WT, WY2 - WY1, fill="#475569", stroke="#0f172a", sw=2.6)

    # Interior cavity
    pb.rect(IX0, IY0, IX1 - IX0, IY1 - IY0, fill="#f8fafc", stroke="none")
    pb.rect(-WD + WT, WY1 + WT, WD + 10, (WY2 - WY1) - 2 * WT, fill="#f1f5f9", stroke="none")

    # Old exterior steps just south of west bump-out (2,40 m long: X=-240..0, Y=810..895)
    pb.rect(-WD, WY2, WD, 85, fill="#e2e8f0", stroke="#475569", sw=1.8)
    for sx in range(-210, 0, 26):
        pb.line(sx, WY2, sx, WY2 + 85, stroke="#64748b", sw=1.2)
    pb.text(-120, WY2 + 48, "Gl. utv. trapp (2,40 m)", size=8.4, weight="700", fill="#334155")

    # Small oil-tank hatch / recess at NE north wall (from bestefar's drawing)
    pb.rect(680, -45, 175, 45, fill="#f1f5f9", stroke="#475569", sw=1.4, dash="5,4")
    pb.text(767, -18, "Gl. luke/dør", size=7.6, weight="700", fill="#64748b")

    # =========================================================================
    # 2. ROOM FILLS (EXACT LAYOUT FROM BESTEFARS TEGNING)
    # =========================================================================
    # North row (Y = 38..410)
    pb.rect(38, 38, 197, 372, fill="#f1f5f9", opacity=0.95)         # Ved og koks bod
    pb.rect(245, 38, 210, 372, fill="#fefce8", opacity=0.90)        # Ved og diverse
    pb.rect(485, 38, 195, 400, fill="#ecfdf5", opacity=0.90)        # Mat bod (4,00 m)
    pb.rect(692, 38, 125, 400, fill="#fff7ed", opacity=0.92)        # Gl. Oljetank 3000 L (utgravd/åpnet 2023)

    # Middle zone (Y = 410..760)
    # Center Teknisk rom / Gjennomgang (no north wall — open to E-W passage all the way from west bump-out to X=455!)
    pb.rect(38, 420, 417, 296, fill="#e0f2fe", opacity=0.72)        # Teknisk rom / Gjennomgang (m/ SLUK)
    pb.rect(485, 448, 125, 252, fill="#fffbeb", opacity=0.92)       # N-S midtgang
    pb.rect(620, 448, 197, 252, fill="#f1f5f9", opacity=0.95)       # Rote rom

    # South zone (Y = 760..1112)
    pb.rect(38, 770, 407, 342, fill="#e0f2fe", opacity=0.72)        # Fyr-rum oljefyr
    pb.rect(457, 700, 223, 412, fill="#fefce8", opacity=0.75)       # Midt-sør rom (fryseboks)
    pb.rect(692, 847, 125, 265, fill="#fff7ed", opacity=0.92)       # Gl. Blind rom 2,65 m (utgravd/åpnet 2023)

    # =========================================================================
    # 3. EXISTING INTERIOR WALLS (100 % FAITHFUL TO BESTEFARS TEGNING!)
    # =========================================================================
    wc, ws = "#475569", "#0f172a"

    # --- North row vertical walls ---
    # 1) Ved og koks / Ved og diverse (thin wall X=235..245, Y=38..410)
    pb.rect(235, 38, 10, 372, fill=wc, stroke=ws, sw=1.2)
    # 2) MAIN N-S BEARING WALL: Ved og diverse + Fyr-rum / Mat bod + Midtgang (thick 30 cm: X=455..485, Y=38..716)
    pb.rect(455, 38, 30, 678, fill=wc, stroke=ws, sw=1.6)
    # 3) Mat bod / Oljetankrom wall (X=680..692, Y=38..448 — dashed/noted opened 2023)
    pb.rect(680, 38, 12, 410, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")

    # --- Horizontal walls around middle hallway ---
    # 4) South wall of Ved og koks + Ved og diverse (Y=410..420, X=38..455)
    pb.rect(38, 410, 417, 10, fill=wc, stroke=ws, sw=1.2)
    # 5) South wall of Mat bod + Oljetankrom (Y=438..448, X=485..817)
    pb.rect(485, 438, 332, 10, fill=wc, stroke=ws, sw=1.2)
    # 6) West wall of Rote rom (X=610..620, Y=448..700) + South wall of Rote rom (Y=690..700, X=610..817)
    pb.rect(610, 448, 10, 252, fill=wc, stroke=ws, sw=1.2)
    pb.rect(610, 690, 207, 10, fill=wc, stroke=ws, sw=1.2)

    # --- Boiler room & old stairwell walls ---
    # 7) Wall between west stair room and Teknisk rom (X=148..160, Y=506..770) — north wall REMOVED (open walkthrough!)
    pb.rect(148, 506, 12, 264, fill=wc, stroke=ws, sw=1.4)
    # 9) Thick E-W wall at chimney south side (Y=750..772, X=38..485)
    pb.rect(38, 750, 447, 22, fill=wc, stroke=ws, sw=1.6)

    # --- South zone walls ---
    # 10) Partition between Fyr-rum oljefyr and mid-south room (X=445..457, Y=772..1112)
    pb.rect(445, 772, 12, 340, fill=wc, stroke=ws, sw=1.2)
    # 11) Gl. Blind rom 2,65 m walls (X=680..692, Y=847..1112 & Y=835..847, X=680..817 — opened 2023!)
    pb.rect(680, 847, 12, 265, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")
    pb.rect(680, 835, 137, 12, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")

    # =========================================================================
    # 4. EXACT 95 × 55 cm CHIMNEY + CONTROL MEASUREMENTS, ANGLED STAIR, DRAINS & FREEZERS
    # =========================================================================
    # Original 2-flue chimney — EXACT 95 × 55 cm (X=135..230, Y=715..770, matches 1.etg/2.etg/3D!)
    PX1, PX2, PY1, PY2 = 135, 230, 715, 770
    pb.rect(PX1, PY1, PX2 - PX1, PY2 - PY1, fill="#b45309", stroke="#78350f", sw=2.2)
    pb.rect(PX1 + 14, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.rect(PX1 + 54, PY1 + 14, 26, 27, fill="#fef3c7", stroke="#78350f", sw=1.5)
    pb.text((PX1 + PX2) / 2, PY1 - 9, "PIPE 95 × 55 cm", size=8.4, weight="800", fill="#9a3412")

    # Control-measurement lines around chimney (for tape-measure verification in basement!)
    cm_col = "#b91c1c"
    # 1) West distance: inner west wall X=38 -> chimney west face X=135 (97 cm; 135 cm from outer wall)
    pb.line(38, 742, PX1, 742, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text(86, 736, "97 cm", size=7.8, weight="800", fill=cm_col)
    # 2) East distance: chimney east face X=230 -> center bearing wall X=455 (225 cm)
    pb.line(PX2, 735, 455, 735, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text(342, 728, "225 cm til bærevegg øst", size=7.8, weight="800", fill=cm_col)
    # 3) North distance: south face of Ved og diverse wall Y=420 -> chimney north face Y=715 (295 cm)
    pb.line(182, 420, 182, PY1, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text(174, 568, "295 cm til nordvegg", size=7.8, weight="800", fill=cm_col, rotate=-90)
    # 4) South distance: chimney south face Y=770 -> inner south wall Y=1112 (342 cm)
    pb.line(182, PY2, 182, 1112, stroke=cm_col, sw=1.5, dash="4,3")
    pb.text(174, 945, "342 cm til sørmur", size=7.8, weight="800", fill=cm_col, rotate=-90)

    # Ny fyrkjel (south of chimney) — gammel vedkjele nord for pipa fjernet
    pb.rect(245, 784, 72, 86, fill="#e2e8f0", stroke="#334155", sw=1.5, rx=3)
    pb.text(281, 830, "Oljefyr", size=7.6, weight="700", fill="#334155")

    # Both exact SLUK (floor drains) from bestefar's drawing
    draw_circle(pb, 336, 462, 14, fill="#ffffff", stroke="#0284c7", sw=1.6)
    pb.text(364, 466, "SLUK", size=7.8, weight="800", fill="#0369a1", anchor="start")
    draw_circle(pb, 355, 895, 16, fill="#ffffff", stroke="#0284c7", sw=1.6)
    pb.text(355, 924, "SLUK", size=7.8, weight="800", fill="#0369a1")

    # Exact angled basement stair (vinkeltrapp) inside west bump-out + west window!
    pb.poly([(-115, 692), (48, 692), (48, 565), (132, 565), (132, 772), (-115, 772)],
            fill="#dbeafe", stroke="#1e40af", sw=1.8)
    for sy in [588, 610, 632, 654, 676]:
        pb.line(48, sy, 132, sy, stroke="#475569", sw=1.2)
    for wx, wy in [(132, 716), (132, 772), (76, 772)]:
        pb.line(48, 692, wx, wy, stroke="#475569", sw=1.2)
    for sx in [22, -4, -30, -56, -82]:
        pb.line(sx, 692, sx, 772, stroke="#475569", sw=1.2)
    pb.line(-105, 732, 90, 732, stroke="#1d4ed8", sw=2.0)
    pb.line(90, 732, 90, 578, stroke="#1d4ed8", sw=2.0)
    pb.poly([(90, 573), (84, 584), (96, 584)], fill="#1d4ed8", stroke="none")
    pb.text(-80, 680, "Gl. vinkeltrapp", size=7.8, weight="800", fill="#1d4ed8")
    # Existing basement window on west wall of west bump-out
    pb.window_v(-221, 560, 658, 38)

    # Freezers (Fryseboks) on both sides of south partition wall
    pb.rect(390, 930, 48, 145, fill="#ffffff", stroke="#64748b", sw=1.2, rx=2)
    pb.text(414, 1002, "Fryseboks", size=7.0, weight="600", fill="#64748b", rotate=-90)
    pb.rect(468, 930, 48, 145, fill="#ffffff", stroke="#64748b", sw=1.2, rx=2)
    pb.text(492, 1002, "Fryseboks", size=7.0, weight="600", fill="#64748b", rotate=-90)

    # =========================================================================
    # 5. EXISTING DOORS (FROM BESTEFARS TEGNING)
    # =========================================================================
    pb.door(110, 415, 80, "h_right_up", wall_t=12)              # Gang -> Ved og koks
    pb.door(285, 415, 80, "h_right_up", wall_t=12)              # Gang -> Ved og diverse
    pb.door(470, 440, 80, "v_down_right", wall_t=30)            # Ø-V gang -> Midtgang
    pb.door(550, 443, 80, "h_right_up", wall_t=12)              # Midtgang -> Mat bod
    pb.door(615, 510, 80, "v_down_right", wall_t=12)            # Midtgang -> Rote rom
    # (Østdør i fyrrommet FJERNET — hel bærevegg X=455..485!)
    pb.door(470, 790, 80, "v_down_left", wall_t=12)             # Midt-sør -> Fyr-rum oljefyr
    pb.door(19, 892, 82, "v_up_right", wall_t=38)               # Utv. vesttrapp -> Fyr-rum oljefyr

    # =========================================================================
    # 5b. EXACT 5 RED LOAD-BEARING REFERENCE POINTS FROM 1. & 2. ETG!
    # =========================================================================
    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 7, ry_c - 7, 14, 14, fill="#dc2626", stroke="#7f1d1d", sw=1.4)

    # =========================================================================
    # 6. ROOM LABELS & EXACT PRINTED DIMENSIONS FROM BESTEFARS TEGNING
    # =========================================================================
    pb.room_label(136, 220, "Ved og koks bod", "", "(NV)")
    pb.room_label(350, 220, "Ved og diverse", "", "(N-midt)")
    pb.room_label(582, 235, "Mat bod", "4,00 m", "(NØ-midt)")
    pb.room_label(754, 235, "Gl. Oljetank", "3000 L", "(utgravd 2023!)")
    pb.room_label(300, 585, "Teknisk rom", "(gjennomgang i dag)", "gl. fyrrom — åpen nord")
    pb.room_label(718, 575, "Rote rom", "", "(Øst-midt)")
    pb.room_label(220, 965, "Fyr-rum", "oljefyr", "(SV)")
    pb.room_label(575, 920, "Kjellerrom", "midt-sør", "")
    pb.room_label(754, 980, "Gl. Blind rom", "2,65 m", "(utgravd 2023!)")
    pb.room_label(-105, 565, "Vest-utstikk", "4,00 × 2,40 m", "(gl. trapperom)")

    # Exact printed dimensions from bestefar's drawing!
    pb.dim_h(0, W_M, -105, "8,55 m (ytre mål nord — bestefars tegning)", bold=True)
    pb.dim_h(-WD, 0, -105, "2,40 m", color="#475569", bold=True)
    pb.dim_h(0, W_M, L_M + 65, "8,55 m (ytre mål sør)", bold=True)

    pb.dim_v(-305, 0, WY1, "4,10 m", color="#475569", bold=True, text_offset=-24)
    pb.dim_v(-305, WY1, WY2, "4,00 m", color="#475569", bold=True, text_offset=-24)
    pb.dim_v(-305, WY2, L_M, "3,40 m", color="#475569", bold=True, text_offset=-24)
    pb.dim_v(-365, 0, L_M, "11,50 m (4,10 + 4,00 + 3,40 m vest)", bold=True, text_offset=-24)

    pb.dim_v(W_M + 55, 0, 438, "4,00 m (NØ)", color="#ea580c", text_offset=24)
    pb.dim_v(W_M + 55, 847, L_M, "2,65 m (SØ)", color="#ea580c", text_offset=24)
    pb.dim_v(W_M + 125, 0, L_M, "11,50 m (ytre mål øst)", bold=True, text_offset=24)


def main():
    W, H = 1880, 1980
    pb = PlanBuilder(ox=520, oy=360)
    draw_bestefar_kjeller(pb)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/>'
        '</pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.6"/>',
        f'<rect x="0" y="0" width="{W}" height="140" fill="#0f172a"/>',
        f'<rect x="0" y="134" width="{W}" height="6" fill="#059669"/>',
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — KJELLERGRUNNLAG (REN DIGITALISERING AV BESTEFARS TEGNING)")}</text>',
        f'<text x="58" y="102" font-size="19" font-weight="500" fill="#cbd5e1">{esc("Steg 1: 100 % trofast eksisterende 1946-grunnmur (8,55 × 11,50 m) før nye endringer legges inn • 2023-utgravde hjørner merket")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 102}" width="{W - 116}" height="74" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 68}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• Utgangspunkt fra bestefars tegning: 8,55 × 11,50 m grunnmur, 4,00 × 2,40 m vest-utstikk, hoved-bærevegg i midten, pipe + 2 sluk")}</text>')
    svg.append(f'<text x="90" y="{H - 40}" font-size="15" font-weight="600" fill="#475569">{esc("• Røde stiplede linjer = kontrollmål rundt pipe (95×55 cm: 97 V • 225 Ø • 295 N • 342 S) • Røde firkanter = bærepunkter fra 1./2. etg")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "plan_kjeller_grunnlag_bestefar.svg")
    out_png = os.path.join(OUT_DIR, "plan_kjeller_grunnlag_bestefar.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out_svg}")
    subprocess.run(
        ["/usr/bin/inkscape", "--export-type=png", "--export-width=1800", f"--export-filename={out_png}", out_svg],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"Exported {out_png}")


if __name__ == "__main__":
    main()
