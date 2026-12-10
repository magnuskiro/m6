#!/usr/bin/env python3
"""100 % eksakt målsatt kjellergrunnlag — kombinerer eksakte oppmålte 1946-vegger & vinkeltrapp (10e)
med bestefars huslogg (romnavn, 2 sluk, 8,55×11,50 m kontrollmål, 4,00 m NØ oljetankrom & 2,65 m SØ blindrom åpnet 2023)
samt dagens faktiske situasjon (åpent Teknisk rom / gjennomgang i senter uten nordvegg eller ekstra østdør).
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
    # Exact 1946 foundation (8,50 / 8,55 × 11,50 m, 38 cm outer concrete walls)
    FX0, FX1 = 8, 858       # 850 cm (8,55 m i bestefars notat)
    FY0, FY1 = 8, 1158      # 1150 cm
    IX0, IX1 = 46, 820      # Inner faces (38 cm walls)
    IY0, IY1 = 46, 1120

    # Exact west bump-out (U.01 Trapperom: 2,32 × 3,94 m, X=-224..8, Y=425..819)
    WX0, WY1, WY2 = -224, 425, 819

    # =========================================================================
    # 1. OUTER CONCRETE SHELL + OLD EXTERIOR WEST STAIRS (10e + BESTEFAR)
    # =========================================================================
    pb.rect(FX0, FY0, FX1 - FX0, FY1 - FY0, fill="#475569", stroke="#0f172a", sw=2.6)
    pb.rect(WX0, WY1, 232 + 38, WY2 - WY1, fill="#475569", stroke="#0f172a", sw=2.6)

    # Clear main interior cavity
    pb.rect(IX0, IY0, IX1 - IX0, IY1 - IY0, fill="#f8fafc", stroke="none")

    # Old exterior steps south of west bump-out (1,35 m bredde fra 10e / 2,40 m lengde fra bestefar)
    pb.rect(WX0, WY2, 232, 135, fill="#e2e8f0", stroke="#475569", sw=1.6, dash="6,4")
    for sx in range(WX0 + 28, 0, 26):
        pb.line(sx, WY2 + 24, sx, WY2 + 112, stroke="#64748b", sw=1.1)
    pb.text(-108, WY2 + 72, "Gl. utv. trapp (1,35 × 2,40 m)", size=7.8, weight="700", fill="#475569")

    # Old NE oil-tank hatch at north wall
    pb.rect(674, -36, 184, 44, fill="#f1f5f9", stroke="#475569", sw=1.3, dash="5,4")
    pb.text(766, -12, "Gl. oljetank-luke", size=7.2, weight="700", fill="#64748b")

    # =========================================================================
    # 2. EXACT MEASURED 1946 ROOM FILLS (10e COORDINATES + 2023 EXCAVATIONS)
    # =========================================================================
    # NV: Ved og koks bod (U.03: X=46..231, Y=46..538 -> 185 × 492 cm = 9,1 m²)
    pb.rect(46, 46, 185, 492, fill="#f1f5f9", opacity=0.95)
    # N-midt: Ved og diverse (U.04: X=241..442/417, Y=46..538 = 9,6 m²)
    pb.poly([(241, 46), (442, 46), (442, 413), (417, 413), (417, 538), (241, 538)], fill="#fefce8", stroke="none", opacity=0.90)
    # NØ-midt: Mat bod (U.05: X=473..674, Y=46..434 -> 201 × 388 cm = 7,8 m²)
    pb.rect(473, 46, 201, 388, fill="#ecfdf5", opacity=0.90)
    # NØ-hjørne: Gl. Oljetank 3000 L (X=674..820, Y=46..485 -> 146 × 439 cm, utgravd & åpnet 2023!)
    pb.rect(674, 46, 146, 439, fill="#fff7ed", opacity=0.90)
    # Øst-midt: Rote rom (U.06: wraps under NØ oil tank room -> 9,7 m²)
    pb.poly([(448, 444), (674, 444), (674, 485), (820, 485), (820, 721), (448, 721)], fill="#f1f5f9", stroke="none", opacity=0.95)
    # Senter: Teknisk rom / Gjennomgang i dag (U.02: X=141..417, Y=548..721 -> 4,8 m², åpent nordover!)
    pb.rect(141, 548, 276, 173, fill="#e0f2fe", opacity=0.78)
    # Vest-utstikk: Trapperom m/ vinkeltrapp (U.01: 7,1 m², L-shaped cavity around NW concrete box!)
    pb.poly([(-73, 463), (8, 463), (8, 570), (115, 570), (115, 779), (-186, 779), (-186, 572), (-73, 572)], fill="#eff6ff", stroke="none", opacity=0.95)
    # SV: Fyr-rum oljefyr / Vaskerom (U.08: 10,0 m², m/ SLUK + vaskekum)
    pb.poly([(46, 819), (141, 819), (141, 769), (228, 769), (228, 753), (342, 753), (342, 1120), (46, 1120)], fill="#e0f2fe", stroke="none", opacity=0.65)
    pb.rect(46, 1017, 296, 103, fill="#ffffff", stroke="#94a3b8", sw=1.0)
    # SØ: Rulle-/tørkerom (U.07: 12,9 m²) + Gl. Blind rom SØ (2,65 m, utgravd & åpnet 2023!)
    pb.poly([(355, 753), (820, 753), (820, 842), (674, 842), (674, 1120), (355, 1120)], fill="#fefce8", stroke="none", opacity=0.75)
    pb.rect(674, 842, 146, 278, fill="#fff7ed", opacity=0.90)

    # U.01 NW concrete box (exact from 10e: X=-208..-90, Y=441..533)
    pb.rect(-208, 441, 118, 92, fill="#ffffff", stroke="#475569", sw=1.5)
    pb.text(-149, 491, "Eksist. sjakt", size=7.2, weight="600", fill="#64748b")

    # =========================================================================
    # 3. EXACT MEASURED 1946 INTERIOR CONCRETE WALLS (10e!)
    # =========================================================================
    wc, ws = "#475569", "#0f172a"
    # 1) Ved og koks / Ved og diverse tynn skillevegg (X=231..241, 10 cm, Y=46..538)
    pb.rect(231, 46, 10, 492, fill=wc, stroke=ws, sw=1.2)
    # 2) Hoved bæremur nord (X=442..473, 31 cm, Y=46..444)
    pb.rect(442, 46, 31, 398, fill=wc, stroke=ws, sw=1.6)
    # 3) Forskutt hoved bæremur midt (X=417..448, 31 cm, Y=413..721 — eksakt 25 cm sprang!)
    pb.rect(417, 413, 31, 308, fill=wc, stroke=ws, sw=1.6)
    pb.rect(442, 414, 7, 30, fill=wc, stroke="none")
    # 4) Mat bod / Rote rom skillevegg (Y=434..444, 10 cm, X=448..674)
    pb.rect(448, 434, 226, 10, fill=wc, stroke=ws, sw=1.2)
    # 5) Sørvegg Ved og koks / Ved og diverse (tykk stubbe X=8..141, Y=538..570 + 10 cm vegg X=141..417, Y=538..548)
    pb.rect(8, 538, 133, 32, fill=wc, stroke=ws, sw=1.6)
    pb.rect(141, 538, 276, 10, fill=wc, stroke=ws, sw=1.2)
    # 6) U.01 østvegg mot Teknisk rom & SV (X=115..141, 26 cm, Y=570..819) + U.01 sørvegg (X=46..141, Y=779..819, 40 cm)
    pb.rect(115, 570, 26, 249, fill=wc, stroke=ws, sw=1.6)
    pb.rect(46, 779, 95, 40, fill=wc, stroke=ws, sw=1.6)
    # Clean open west connection into U.01 (Y=570..779)
    pb.rect(6, 571, 42, 207, fill="#eff6ff", stroke="none")
    # 7) Tykk Ø-V bæremur ved pipe (Y=721..753, 32 cm, X=228..820)
    pb.rect(228, 721, 592, 32, fill=wc, stroke=ws, sw=1.6)
    # 8) Skillevegg SV / SØ (X=342..355, 13 cm, Y=753..1120)
    pb.rect(342, 753, 13, 367, fill=wc, stroke=ws, sw=1.2)

    # 2023-excavated corner walls (dashed = opened up to rest of basement in 2023!)
    pb.rect(674, 46, 12, 439, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")
    pb.rect(674, 475, 146, 10, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")
    pb.rect(674, 842, 12, 278, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")
    pb.rect(674, 842, 146, 10, fill="#94a3b8", stroke="#475569", sw=1.2, dash="6,4")

    # =========================================================================
    # 4. EXACT ANGLED STAIR IN VEST-UTSTIKK (U.01 — FROM 10e!) + PIPE + 2 SLUK
    # =========================================================================
    # Eksisterende vinkeltrapp i U.01 (går sørover langs østveggen X=35..115, svinger 90° vestover langs sørveggen Y=700..779!)
    pb.poly([(-105, 700), (35, 700), (35, 575), (115, 575), (115, 779), (-105, 779)],
            fill="#dbeafe", stroke="#1e40af", sw=1.8)
    # North-to-south steps along east wall of U.01 (X=35..115, Y=575..700)
    for sy in [598, 620, 642, 664, 686]:
        pb.line(35, sy, 115, sy, stroke="#475569", sw=1.2)
    # Corner winders in SE corner of U.01 (pivot at 35, 700)
    for wx, wy in [(115, 725), (115, 779), (62, 779)]:
        pb.line(35, 700, wx, wy, stroke="#475569", sw=1.2)
    # East-to-west steps along south wall of U.01 (X=-105..35, Y=700..779)
    for sx in [10, -14, -38, -62, -86]:
        pb.line(sx, 700, sx, 779, stroke="#475569", sw=1.2)
    # Walking arrow (UP to 1. etg: enters at X=-105, Y=740 -> goes EAST -> turns NORTH -> up to 1. etg!)
    pb.line(-98, 740, 75, 740, stroke="#1d4ed8", sw=2.0)
    pb.line(75, 740, 75, 586, stroke="#1d4ed8", sw=2.0)
    pb.poly([(75, 582), (69, 593), (81, 593)], fill="#1d4ed8", stroke="none")
    pb.text(-80, 688, "Gl. vinkeltrapp (10e)", size=7.8, weight="800", fill="#1d4ed8")

    # Original 2-flue chimney (EXACT 10e position: X=141..228, Y=721..769)
    pb.rect(141, 721, 87, 48, fill="#b45309", stroke="#78350f", sw=2.2)
    pb.rect(154, 733, 24, 24, fill="#fef3c7", stroke="#78350f", sw=1.6)
    pb.rect(191, 733, 24, 24, fill="#fef3c7", stroke="#78350f", sw=1.6)
    pb.text(184, 785, "Orig. 2-løps pipe", size=8.0, weight="800", fill="#9a3412")

    # Both exact SLUK (floor drains)
    draw_circle(pb, 290, 610, 13, fill="#ffffff", stroke="#0284c7", sw=1.5)
    pb.text(290, 636, "SLUK", size=7.2, weight="800", fill="#0369a1")
    draw_circle(pb, 195, 845, 15, fill="#ffffff", stroke="#0284c7", sw=1.5)
    pb.text(195, 873, "SLUK", size=7.4, weight="800", fill="#0369a1")

    # Existing double laundry tub in U.08 SV
    pb.rect(128, 1046, 141, 72, fill="#f8fafc", stroke="#475569", sw=1.4, rx=2)
    pb.rect(136, 1054, 60, 56, fill="#ffffff", stroke="#64748b", sw=1.1, rx=2)
    pb.rect(202, 1054, 60, 56, fill="#ffffff", stroke="#64748b", sw=1.1, rx=2)
    pb.text(198, 1036, "Eksist. vaskekum", size=7.2, weight="700", fill="#475569")

    # =========================================================================
    # 5. EXACT EXISTING DOORS & WINDOWS (10e!)
    # =========================================================================
    pb.door(228, 543, 87, "h_left_up", wall_t=12)              # Teknisk -> Ved og koks (U.03)
    pb.door(277, 543, 87, "h_right_up", wall_t=12)             # Teknisk -> Ved og diverse (U.04)
    pb.door(619, 439, 86, "h_left_up", wall_t=12)              # Rote rom (U.06) -> Mat bod (U.05)
    pb.door(128, 572, 88, "v_down_left", wall_t=28)            # Trapperom (U.01) -> Teknisk (U.02)
    pb.door(432, 675, 88, "v_up_left", wall_t=33)              # Teknisk (U.02) -> Rote rom (U.06)
    pb.door(249, 737, 88, "h_right_up", wall_t=34)             # Teknisk (U.02) -> Fyr-rum/Vask (U.08)
    pb.door(348, 978, 88, "v_up_left", wall_t=15)              # Vask (U.08) -> Rulle-/tørkerom (U.07)
    pb.door(27, 912, 88, "v_up_right", wall_t=40)              # Gl. utv. vestdør -> Vask (U.08)

    # Exact existing basement windows (10e)
    pb.window_h(66, 164, 27, 38)                               # U.03 nord
    pb.window_h(244, 346, 27, 38)                              # U.04 nord
    pb.window_h(492, 590, 27, 38)                              # U.05 nord
    pb.window_v(839, 182, 280, 38)                             # NØ øst
    pb.window_v(839, 614, 711, 38)                             # U.06 øst
    pb.window_v(-205, 627, 725, 38)                            # U.01 vest

    # =========================================================================
    # 5b. EXACT 5 RED LOAD-BEARING REFERENCE POINTS FROM 1. & 2. ETG!
    # =========================================================================
    for rx_c, ry_c in [(470, 28), (470, 435), (427, 435), (427, 725), (232, 725)]:
        pb.rect(rx_c - 7, ry_c - 7, 14, 14, fill="#dc2626", stroke="#7f1d1d", sw=1.4)

    # =========================================================================
    # 6. ROOM LABELS & EXACT MEASURED DIMENSIONS (10e + BESTEFAR)
    # =========================================================================
    pb.room_label(138, 280, "Ved og koks bod", "9,1 m² (U.03)", "(185 × 492 cm)")
    pb.room_label(342, 280, "Ved og diverse", "9,6 m² (U.04)", "(201 × 492 cm)")
    pb.room_label(574, 240, "Mat bod", "7,8 m² (U.05)", "(201 × 388 cm)")
    pb.room_label(747, 260, "Gl. Oljetank", "4,00 m (NØ)", "(utgravd 2023!)")
    pb.room_label(280, 668, "Teknisk rom (U.02)", "4,8 m²", "(gjennomgang i dag)")
    pb.room_label(620, 585, "Rote rom", "9,7 m² (U.06)", "(øst-midt)")
    pb.room_label(-85, 608, "Vest-utstikk", "7,1 m² (U.01)", "(vinkeltrapp)")
    pb.room_label(195, 955, "Vask / Fyr-rum", "10,0 m² (U.08)", "(eksist. sluk/kum)")
    pb.room_label(514, 920, "Rulle-/tørkerom", "12,9 m² (U.07)", "(midt-sør)")
    pb.room_label(747, 980, "Gl. Blind rom", "2,65 m (SØ)", "(utgravd 2023!)")

    # Exact dimensions (Top, Left matching 10e, Right)
    pb.dim_h(FX0, FX1, -90, "8,50 m oppmålt (8,55 m bestefar) — ytre grunnmur", bold=True)
    pb.dim_h(WX0, FX0, -90, "2,32 m vest", color="#475569", bold=True)
    pb.dim_h(FX0, FX1, FY1 + 65, "8,50 m (8,55 m) ytre mål sør", bold=True)

    pb.dim_v(-305, FY0, WY1, "4,17 m", color="#475569", bold=True, text_offset=-24)
    pb.dim_v(-305, WY1, WY2, "3,94 m", color="#475569", bold=True, text_offset=-24)
    pb.dim_v(-305, WY2, WY2 + 135, "1,35 m", color="#475569", text_offset=-24)
    pb.dim_v(-305, WY2 + 135, FY1, "2,04 m", color="#475569", text_offset=-24)
    pb.dim_v(-365, FY0, FY1, "11,50 m eksist. grunnmur (10e + bestefar)", bold=True, text_offset=-24)

    pb.dim_v(FX1 + 55, FY0, 485, "4,39 m (gl. oljetank)", color="#ea580c", text_offset=24)
    pb.dim_v(FX1 + 55, 842, FY1, "2,78 m (gl. blindrom)", color="#ea580c", text_offset=24)
    pb.dim_v(FX1 + 125, FY0, FY1, "11,50 m ytre mål øst", bold=True, text_offset=24)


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
        f'<text x="58" y="58" font-size="33" font-weight="800" fill="#ffffff">{esc("M6 (#50) — EKSISTERENDE KJELLERGRUNNLAG (10e + BESTEFARS HUSLOGG)")}</text>',
        f'<text x="58" y="102" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Eksakte oppmålte 1946-vegger & vinkeltrapp i U.01 • Åpent Teknisk rom i senter • 2023-utgravde hjørner (NØ & SØ) merket")}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
    ]
    svg.extend(pb.els)
    svg.append(f'<rect x="58" y="{H - 102}" width="{W - 116}" height="74" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    svg.append(f'<text x="90" y="{H - 68}" font-size="15.5" font-weight="700" fill="#1e293b">{esc("• 100 % eksakte oppmålte vegger (10e) + eksakt vinkeltrapp i vest-utstikk U.01 (7,1 m²) + pipe + begge sluk + alle eksisterende vinduer/dører")}</text>')
    svg.append(f'<text x="90" y="{H - 40}" font-size="15" font-weight="600" fill="#475569">{esc("• Stiplet vegg i NØ/SØ = åpnet 2023 • Røde firkanter = eksakte bærepunkter fra 1./2. etg (470,28 • 470,435 • 427,435 • 427,725 • 232,725)")}</text>')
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
