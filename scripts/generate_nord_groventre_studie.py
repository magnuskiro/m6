#!/usr/bin/env python3
"""
Genererer to skalerte, 100 % kalibrerte arkitektur- og situasjonsstudier for utvidet nord-tilbygg (5,95 x 3,10 m):
  1. studie_nord_groventre_1etg_kjeller.{svg,png}:
     - 1. ETG NORD: 100 % ren herskapelig hovedportal vest (KUN 1,5-hoveddor!) + kombinert biinngang/grovinngang ost
       (-0,36 m, 2 smaa trinn ned fra ost) -> felles innv. fordelingsrepos -> lasbar M9-dor opp 4 trinn til
       varm Barne-Groventre (~5,1 m2) m/ skyvedor til utvidet hovedsluse, ELLER rett ned 9 trinn til kjeller U.01!
     - KJELLER NORD: L-formet kjeller (U.01 Arbeidsklaer ~4,2 m2 + Sykkel-/Sportsbod ~5,5 m2) + NV-portal paa pilarer
       som beskytter BH1? og holder 3,37 m klaring til hele R=6,0 m boke-rotsonen!
  2. studie_nord_groventre_uteplass.{svg,png}:
     - Zoomed 1:150 presisjonsplan pa EKTE kalibrert Vestfoldkart 1:500 + KB Arkitekter A-001 koordinater!
     - Viser eksakte maalte avstander fra hus/tilbygg/kjeller til bok (-5,22,-16,03), R=6,0 m rotsone,
       fremtidig 7x10 garasje (+1,0 m nord), 4,07 m henger-lomme, stort tre ost, BH1?/BH2? og Myrteveien!
"""

import base64
import io
import math
import os
import subprocess
from PIL import Image

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
BASE_PNG = os.path.join(OUT_DIR, "vestfoldkart_base_1_500.png")


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render_png(svg_path, png_path, width):
    subprocess.run(
        ["inkscape", svg_path, "--export-type=png", f"--export-filename={png_path}", f"--export-width={width}"],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


# =============================================================================
# TEGNING 1: SKALERT PLANTEGNING — 1. ETASJE NORD & KJELLER NORD (5,95 x 3,10 m)
# =============================================================================
def build_plan_studie(alt4=False):
    W, H = 2400, 1400
    els = []

    els.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f8fafc"/>')
    els.append(f'<rect x="0" y="0" width="{W}" height="96" fill="#0f172a"/>')
    if alt4:
        els.append(
            '<text x="42" y="42" font-size="26.5" font-weight="800" fill="#ffffff">'
            'M6 — PLANLØSNING ALT 4: GLASS-BISLAG (M6×14 VESTVINDU + BENK/SKOHYLLE) • 5,95 × 3,10 m</text>'
        )
        els.append(
            '<text x="42" y="74" font-size="15.5" font-weight="500" fill="#94a3b8">'
            '1,30 m lyst vindfang m/ M6×14 (60×140) vestvindu &amp; 110×42 sittebenk • 1,80 m ren portal • Flatt biinngang øst (Z=0,00) → ~5,6 m² Groventré • Full kjeller</text>'
        )
        p1_title = "1. ETASJE NORD (ALT 4) — Glass-bislag m/ M6×14 vestvindu + 1,80 m portal + Flatt Biinngang Øst → Groventré (~5,6 m²)"
    else:
        els.append(
            '<text x="42" y="42" font-size="26.5" font-weight="800" fill="#ffffff">'
            'M6 — REV 3: FLATT BIINNGANG ØST (Z=0,00 • 0 UTETRINN • KUN 2 TRINN OPP TIL GROVENTRÉ!)</text>'
        )
        els.append(
            '<text x="42" y="74" font-size="15.5" font-weight="500" fill="#94a3b8">'
            '5,95 × 3,10 m nord-tilbygg • Ren hovedportal vest m/ 110×60 gjesteskap • Flatt bi-repos øst (sparer betonggrop &amp; snøsmelting!) • Låsbar 1F/kjeller • Full kjeller m/ BH1?-kum</text>'
        )
        p1_title = "1. ETASJE NORD — Ren Hovedportal + Flatt Biinngang Øst (Z=0,00) → 2 trinn opp til Groventré (~5,6 m²)"

    panels = [
        (p1_title, 36, 120, 1146, 1130),
        ("KJELLER NORD (U. ETG) — Full 5,95 × 3,10 m kjeller: 10 trinn ned (20/24 cm) → U.01 (~7,5 m²) + Sykkelbod", 1218, 120, 1146, 1130),
    ]
    for title, x, y, w, h in panels:
        els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
        els.append(f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="12" fill="#1e293b"/>')
        els.append(f'<rect x="{x}" y="{y+30}" width="{w}" height="16" fill="#1e293b"/>')
        els.append(f'<text x="{x+20}" y="{y+30}" font-size="16.5" font-weight="800" fill="#ffffff">{esc(title)}</text>')

    SC = 0.94

    def make_tf(ox, oy):
        def p(x_cm, y_cm):
            return (ox + (x_cm + 55) * SC, oy + (y_cm + 395) * SC)

        def rect(x, y, w, h, fill="none", stroke="none", sw=1.5, dash=None, opacity=1.0, rx=0):
            px, py = p(x, y)
            d = f' stroke-dasharray="{dash}"' if dash else ""
            r = f' rx="{rx}"' if rx else ""
            els.append(
                f'<rect x="{px:.1f}" y="{py:.1f}" width="{w*SC:.1f}" height="{h*SC:.1f}" '
                f'fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"{d}{r}/>'
            )

        def line(x1, y1, x2, y2, stroke="#0f172a", sw=2.0, dash=None):
            p1, p2 = p(x1, y1), p(x2, y2)
            d = f' stroke-dasharray="{dash}"' if dash else ""
            els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

        def text(x, y, txt, size=13, weight="700", fill="#0f172a", anchor="middle", rotate=0):
            px, py = p(x, y)
            rot = f' transform="rotate({rotate} {px:.1f} {py:.1f})"' if rotate else ""
            els.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{rot}>{esc(txt)}</text>')

        def circle(cx, cy, r_cm, fill="none", stroke="#0284c7", sw=1.6, dash=None, opacity=1.0):
            px, py = p(cx, cy)
            d = f' stroke-dasharray="{dash}"' if dash else ""
            els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r_cm*SC:.1f}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

        def dim_h(x1, x2, y, label, color="#dc2626"):
            line(x1, y, x2, y, stroke=color, sw=1.8)
            line(x1, y - 10, x1, y + 10, stroke=color, sw=1.8)
            line(x2, y - 10, x2, y + 10, stroke=color, sw=1.8)
            mx = (x1 + x2) / 2.0
            bw = max(60, len(label) * 7.5 + 16)
            px, py = p(mx, y)
            els.append(f'<rect x="{px-bw/2:.1f}" y="{py-11:.1f}" width="{bw:.1f}" height="20" rx="4" fill="#ffffff" fill-opacity="0.92"/>')
            text(mx, y + 4, label, size=12, weight="800", fill=color)

        def dim_v(x, y1, y2, label, color="#dc2626", offset_x=-14):
            line(x, y1, x, y2, stroke=color, sw=1.8)
            line(x - 10, y1, x + 10, y1, stroke=color, sw=1.8)
            line(x - 10, y2, x + 10, y2, stroke=color, sw=1.8)
            my = (y1 + y2) / 2.0
            text(x + offset_x, my + 4, label, size=12, weight="800", fill=color, rotate=-90)

        def door_h(x_hinge, y_mid, w_cm, swing_dir="down_right", wall_t=20):
            x0 = x_hinge if "right" in swing_dir else x_hinge - w_cm
            rect(x0, y_mid - wall_t / 2 - 2, w_cm, wall_t + 4, fill="#ffffff", stroke="none")
            x_end = x_hinge + w_cm if "right" in swing_dir else x_hinge - w_cm
            y_open = y_mid + w_cm if "down" in swing_dir else y_mid - w_cm
            line(x_hinge, y_mid, x_hinge, y_open, stroke="#0f172a", sw=2.6)
            p_open = p(x_hinge, y_open)
            p_closed = p(x_end, y_mid)
            sweep = 0 if (swing_dir in ("down_right", "up_left")) else 1
            els.append(f'<path d="M {p_open[0]:.1f} {p_open[1]:.1f} A {w_cm*SC:.1f} {w_cm*SC:.1f} 0 0 {sweep} {p_closed[0]:.1f} {p_closed[1]:.1f}" fill="none" stroke="#475569" stroke-width="1.3" stroke-dasharray="5,4"/>')

        def door_v(x_mid, y_hinge, w_cm, swing_dir="right_down", wall_t=18):
            y0 = y_hinge if "down" in swing_dir else y_hinge - w_cm
            rect(x_mid - wall_t / 2 - 2, y0, wall_t + 4, w_cm, fill="#ffffff", stroke="none")
            y_end = y_hinge + w_cm if "down" in swing_dir else y_hinge - w_cm
            x_open = x_mid + w_cm if "right" in swing_dir else x_mid - w_cm
            line(x_mid, y_hinge, x_open, y_hinge, stroke="#0f172a", sw=2.6)
            p_open = p(x_open, y_hinge)
            p_closed = p(x_mid, y_end)
            sweep = 1 if (swing_dir in ("right_down", "left_up")) else 0
            els.append(f'<path d="M {p_open[0]:.1f} {p_open[1]:.1f} A {w_cm*SC:.1f} {w_cm*SC:.1f} 0 0 {sweep} {p_closed[0]:.1f} {p_closed[1]:.1f}" fill="none" stroke="#475569" stroke-width="1.3" stroke-dasharray="5,4"/>')

        def win_h(x1, x2, y_mid, wall_t=21):
            rect(x1, y_mid - wall_t / 2, x2 - x1, wall_t, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
            line(x1, y_mid, x2, y_mid, stroke="#0369a1", sw=1.5)

        def win_v(x_mid, y1, y2, wall_t=21):
            rect(x_mid - wall_t / 2, y1, wall_t, y2 - y1, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
            line(x_mid, y1, x_mid, y2, stroke="#0369a1", sw=1.5)

        return p, rect, line, text, circle, dim_h, dim_v, door_h, door_v, win_h, win_v

    # =========================================================================
    # PANEL 1: 1. ETASJE NORD — REN HOVEDPORTAL + KOMBINERT BIINNGANG ØST!
    # =========================================================================
    p, rect, line, text, circle, dim_h, dim_v, door_h, door_v, win_h, win_v = make_tf(56, 195)

    for gx in range(0, 1050, 100):
        line(gx, -350, gx, 495, stroke="#f1f5f9", sw=1.0)
    for gy in range(-300, 500, 100):
        line(-30, gy, 1060, gy, stroke="#f1f5f9", sw=1.0)

    # 1) Main 1947 house north half (Y=0..480)
    rect(0, 0, 866, 480, fill="#334155", stroke="#0f172a", sw=2.6)
    rect(21, 21, 824, 459, fill="#f8fafc", stroke="none")
    rect(21, 21, 231, 237, fill="#e2e8f0", opacity=0.75)           # Trapp NV
    rect(252, 21, 218, 119, fill="#ffedd5", opacity=0.85)          # Eksist. Sluse
    rect(470, 21, 134, 119, fill="#e0f2fe", opacity=0.85)          # WC (1,4 m2)
    rect(604, 21, 241, 344, fill="#dbeafe", opacity=0.82)          # Bad 1.etg (9,1 m2)
    rect(470, 140, 134, 225, fill="#dcfce7", opacity=0.65)         # Skofri Sov/Bad 121 cm
    rect(252, 140, 218, 295, fill="#f1f5f9", opacity=0.90)         # Privat Hall
    rect(21, 258, 231, 177, fill="#f8fafc", opacity=0.95)          # Garderobe / Kott
    rect(470, 365, 375, 115, fill="#fefce8", opacity=0.85)         # Sov / Kontor
    rect(21, 435, 449, 45, fill="#fffbeb", opacity=0.90)           # Stue nordkant

    rect(252, 21, 12, 414, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(470, 21, 14, 119, fill="#475569", stroke="#0f172a", sw=1.4)
    rect(470, 358, 14, 122, fill="#475569", stroke="#0f172a", sw=1.4)
    rect(604, 21, 12, 344, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(252, 140, 352, 12, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(21, 258, 231, 12, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(604, 365, 241, 12, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(21, 435, 295, 14, fill="#475569", stroke="#0f172a", sw=1.4)
    rect(455, 435, 29, 14, fill="#475569", stroke="#0f172a", sw=1.4)

    # 2a) West: 100 % REN HERSKAPELIG PORTAL (X=271..526, Y=-310..-130 = 2,55 x 1,80 m) — KUN 1,5-HOVEDDØR!
    rect(271, -310, 255, 180, fill="#f1f5f9", stroke="#334155", sw=2.2)
    rect(277, -304, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2.0)
    rect(277, -150, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2.0)
    circle(422, -220, 75, fill="none", stroke="#0284c7", sw=1.5, dash="6,4")
    rect(290, -280, 54, 96, fill="#ffffff", stroke="#0284c7", sw=1.4, rx=8)
    text(317, -230, "Vogn", size=9.8, weight="800", fill="#0369a1", rotate=-90)
    text(422, -216, "Ø 1,50 m", size=11, weight="800", fill="#0284c7")
    text(398, -292, "REN HOVEDPORTAL (2,55 × 1,80 m)", size=10.2, weight="800", fill="#0369a1")
    text(398, -142, "(KUN 1,5-hoveddør! Full kjeller under)", size=9.2, weight="700", fill="#64748b")
    # Utekran på ren, hel østvegg i portalen
    circle(520, -268, 5, fill="#0284c7", stroke="#ffffff", sw=1.2)
    text(510, -264, "Utekran", size=8.2, weight="800", fill="#0369a1", anchor="end")

    # 2b) West-South: UTVIDET VARM HOVEDSLUSE / VINDFANG (X=271..526, Y=-130..0 -> ~5,0 m2 m/ 110x60 cm GJESTESKAP VEST!)
    rect(271, -130, 255, 130, fill="#334155", stroke="#0f172a", sw=2.4)
    rect(289, -112, 219, 112, fill="#ffedd5", stroke="none")
    rect(352, -2, 118, 25, fill="#ffedd5", stroke="none")
    line(352, 0, 352, 21, stroke="#0f172a", sw=2.0)
    line(470, 0, 470, 21, stroke="#0f172a", sw=2.0)
    # 1,5-ytterdør M14x23 at Y=-130, X=362..500 (12 cm clear of 60 cm deep guest closet on west wall!)
    door_h(498, -121, 96, "up_left", wall_t=20)
    rect(362, -130, 40, 18, fill="#e0f2fe", stroke="#0284c7", sw=1.6)
    if alt4:
        # ALT 4: Standard M6×14 (60×140) vestvindu sentrert i 1,30 m bislag-vegg (Y=-95..-35) + 110×42 cm lav sittebenk/skohylle under!
        win_v(280, -95, -35, wall_t=18)
        text(224, -68, "M6×14", size=8.4, weight="900", fill="#0369a1", anchor="end")
        text(224, -56, "(60×140)", size=7.6, weight="700", fill="#475569", anchor="end")
        rect(291, -110, 42, 108, fill="#ffffff", stroke="#d97706", sw=1.8, rx=3)
        text(312, -56, "Benk + sko", size=8.4, weight="900", fill="#92400e", rotate=-90)
        text(324, -56, "110×42 cm", size=7.6, weight="700", fill="#b45309", rotate=-90)
        text(426, -62, "LYST VINDFANG", size=10.8, weight="800", fill="#c2410c")
        text(426, -46, "176 cm fri bredde!", size=9.5, weight="700", fill="#9a3412")
        text(426, -32, "(~5,0 m² • dagslys vest)", size=8.8, weight="700", fill="#9a3412")
    else:
        # FULL-DEPTH 60 cm x 110 cm BUILT-IN GUEST WARDROBE on west wall (X=289..349, Y=-112..-2 -> 158 cm free width!)
        rect(291, -110, 58, 108, fill="#ffffff", stroke="#c2410c", sw=1.8, rx=3)
        line(349, -110, 349, -2, stroke="#c2410c", sw=2.2)
        text(320, -56, "Gjesteskap", size=9.2, weight="900", fill="#9a3412", rotate=-90)
        text(333, -56, "110×60 cm", size=8.4, weight="700", fill="#c2410c", rotate=-90)
        text(432, -62, "VINDFANG / SLUSE", size=10.8, weight="800", fill="#c2410c")
        text(432, -46, "158 cm fri bredde!", size=9.5, weight="700", fill="#9a3412")
        text(432, -32, "(~5,0 m² samlet)", size=9.2, weight="700", fill="#9a3412")

    # 2c) East: 3,40 x 3,10 m (X=526..866, Y=-310..0) — FLATT BIINNGANG ØST (Z=0,00 m! 0 utetrinn ned!)
    rect(526, -310, 340, 310, fill="#334155", stroke="#0f172a", sw=2.6)
    # North strip: Kjellertrapp Ø->V (10 opptrinn x 20 cm, 9 inntrinn x 24 cm = 216 cm: X=758 -> 542!) + flatt bi-repos (X=758..848, Z=0,00!)
    rect(544, -292, 304, 94, fill="#e2e8f0", stroke="none")
    rect(758, -292, 90, 94, fill="#dbeafe", stroke="none")   # Flatt bi-repos (Z=0,00 m — 0 utetrinn!)
    # ONLY 2 STEPS UP south from flatt repos (X=758..848, Y=-198..-148 = 50 cm!) to 1F (+0,40 m)!
    rect(758, -198, 90, 50, fill="#e0f2fe", stroke="none")
    # VARM BARNE-GROVENTRE (~5,6 m2 flatt varmt gulv på 1. etg-nivå +0,40 m!)
    rect(544, -192, 206, 192, fill="#dcfce7", stroke="none")
    rect(750, -148, 98, 148, fill="#dcfce7", stroke="none")
    # Insulated walls separating stair zones from warm Barne-Groventre!
    rect(526, -200, 232, 12, fill="#334155", stroke="#0f172a", sw=1.6)
    rect(748, -200, 10, 54, fill="#334155", stroke="#0f172a", sw=1.6)
    rect(748, -152, 100, 12, fill="#334155", stroke="#0f172a", sw=1.6)  # Lockable M9 door wall at TOP of ONLY 2 steps!

    # 10 risers DOWN to kjeller (9 treads x 24 cm = 216 cm: X=758 -> 542, Z=0,00 -> -2,00 m!)
    for i in range(10):
        sx = 544 + i * 23.8
        line(sx, -292, sx, -200, stroke="#475569", sw=1.3)
    line(754, -246, 558, -246, stroke="#0f172a", sw=2.0)
    p_tip = p(551, -246)
    els.append(f'<polygon points="{p_tip[0]:.1f},{p_tip[1]:.1f} {p_tip[0]+10:.1f},{p_tip[1]-5:.1f} {p_tip[0]+10:.1f},{p_tip[1]+5:.1f}" fill="#0f172a"/>')
    text(650, -260, "10 trinn NED (20/24 cm)", size=9.6, weight="800", fill="#1e293b")

    # ONLY 2 STEPS UP south from flatt repos (Z=0,00 -> +0,40 m, Y=-198 -> -152!)
    line(758, -175, 848, -175, stroke="#0369a1", sw=1.5)
    line(803, -196, 803, -158, stroke="#059669", sw=2.0)
    p_up = p(803, -153)
    els.append(f'<polygon points="{p_up[0]:.1f},{p_up[1]:.1f} {p_up[0]-5:.1f},{p_up[1]-8:.1f} {p_up[0]+5:.1f},{p_up[1]-8:.1f}" fill="#059669"/>')
    text(803, -178, "KUN 2 TRINN", size=8.0, weight="900", fill="#047857")

    # LÅSBAR M9-dør øverst i 2-trinnstrappen (Y=-146, X=760..844 -> slår sør mot østveggen!)
    door_h(844, -146, 82, "down_left", wall_t=14)
    text(798, -124, "Låsbar M9", size=8.5, weight="900", fill="#dc2626")
    text(798, -112, "(stenger 1F!)", size=8.0, weight="800", fill="#dc2626")

    # Flatt innv. bi-repos label
    text(803, -252, "BI-REPOS", size=9.5, weight="900", fill="#1e3a8a")
    text(803, -238, "Z = 0,00 m", size=8.8, weight="900", fill="#15803d")
    text(803, -225, "(flatt!)", size=8.2, weight="700", fill="#0369a1")

    # FLAT EXTERIOR EAST ENTRY (Z=0,00 — ZERO outdoor steps, ZERO concrete pit, ZERO snowmelt needed!)
    rect(866, -310, 162, 118, fill="#f0fdf4", stroke="#15803d", sw=2.0, dash="6,4")
    text(958, -264, "FLATT BAKKENIVÅ", size=8.8, weight="900", fill="#15803d")
    text(958, -249, "Z = 0,00 m (0 trinn!)", size=8.4, weight="800", fill="#047857")
    text(958, -234, "Ingen grop / snøsmelt!", size=7.8, weight="700", fill="#0369a1")
    text(958, -219, "(30 cm takutstikk over)", size=7.6, weight="600", fill="#475569")
    # 100/210 combined biinngang door on east wall (Y=-295..-200, swings OUT north/east!)
    door_v(857, -204, 90, "right_up", wall_t=20)

    # Innvendig skyvedør fra Barne-Groventré til Utvidet Hovedsluse (X=526, Y=-105..-15)
    rect(524, -104, 22, 88, fill="#ffffff", stroke="none")
    line(535, -104, 535, -16, stroke="#059669", sw=3.5, dash="7,3")
    text(508, -60, "Skyvedør", size=9.5, weight="800", fill="#047857", rotate=-90)
    # Windows: Standard M6×14 (60×140 cm, lik Bad 2.etg øst!) på østvegg (Y=-128..-68 -> 68 cm klar av sør-knaggvegg!)
    win_v(857, -128, -68, wall_t=18)
    text(888, -101, "M6×14", size=8.4, weight="900", fill="#0369a1", anchor="start")
    text(888, -89, "(60×140)", size=7.6, weight="700", fill="#475569", anchor="start")
    win_h(635, 745, -301, wall_t=18)

    # Furniture inside ~5,6 m2 Varm Barne-Groventre — BYTTET OM (60 cm vaskebenk nord + HEL 3,0 m knagg-/hyllevegg sør!)
    # North wall (204 x 60 cm wet/laundry counter under 60 cm bench!):
    rect(546, -190, 62, 58, fill="#fde68a", stroke="#b45309", sw=1.5, rx=2)
    text(577, -158, "Vaskem.", size=8.4, weight="800", fill="#92400e")
    rect(610, -190, 62, 58, fill="#fef3c7", stroke="#b45309", sw=1.5, rx=2)
    text(641, -158, "Tørk/Skap", size=8.0, weight="800", fill="#92400e")
    rect(674, -190, 72, 58, fill="#bae6fd", stroke="#0284c7", sw=1.6, rx=2)
    text(710, -158, "Vask/Spyl", size=8.4, weight="800", fill="#0369a1")
    text(646, -177, "60 cm benkeplate (2,04 m)", size=7.8, weight="800", fill="#78350f")

    # South wall: HEL 3,00 m sammenhengende knagger, benk & hyller (38 cm dyp -> 24 cm klar av M9-dørblad & ~95 cm fri gulvpassasje!)
    rect(548, -40, 296, 38, fill="#ffffff", stroke="#059669", sw=1.6, rx=3)
    text(696, -18, "HEL 3,0 m: Knagger, benk, skotørk & hyller (38 cm)", size=8.2, weight="800", fill="#047857")

    circle(660, -86, 6.5, fill="#0284c7", stroke="#ffffff", sw=1.4)
    text(660, -68, "Sluk (~95 cm passasje)", size=8.2, weight="800", fill="#0369a1")
    text(650, -112, "VARM BARNE-GROVENTRÉ", size=11.0, weight="900", fill="#065f46")
    text(650, -99, "~5,6 m² (Vaskerom + Groventré!)", size=9.2, weight="800", fill="#047857")

    # Old 2,10 m reference line
    line(255, -210, 885, -210, stroke="#dc2626", sw=2.0, dash="8,5")
    text(192, -206, "Gl. 2,10 m →", size=10, weight="800", fill="#dc2626", anchor="end")

    # Existing 1F windows & rooms
    win_h(80, 195, 10, wall_t=21)
    win_v(855, 120, 240, wall_t=21)
    win_v(855, 390, 470, wall_t=21)
    rect(774, 30, 68, 165, fill="#ffffff", stroke="#0284c7", sw=1.5, rx=8)
    text(808, 115, "Badekar", size=9.5, weight="700", fill="#0369a1", rotate=-90)
    rect(698, 28, 60, 60, fill="#f0fdf4", stroke="#15803d", sw=1.3, dash="4,3")
    text(728, 55, "Fri plass!", size=8.2, weight="800", fill="#15803d")
    text(728, 68, "(V/T flyttet)", size=7.2, weight="700", fill="#047857")
    rect(632, 28, 42, 54, fill="#ffffff", stroke="#475569", sw=1.4, rx=6)
    text(653, 59, "WC", size=9.5, weight="800", fill="#334155")
    rect(616, 152, 92, 118, fill="#e0f2fe", stroke="#0284c7", sw=1.4, dash="4,3")
    text(662, 215, "Dusj 90×120", size=9.5, weight="700", fill="#0369a1")
    text(755, 270, "Bad 1.etg", size=13, weight="800", fill="#1e3a8a")
    text(755, 287, "9,1 m² (UENDRET!)", size=10.5, weight="700", fill="#1d4ed8")
    text(537, 84, "WC 1,4 m²", size=10.5, weight="800", fill="#0369a1")
    text(537, 98, "(UENDRET)", size=8.5, weight="700", fill="#0284c7")

    for sy in range(45, 250, 24):
        line(28, sy, 130, sy, stroke="#64748b", sw=1.2)
        line(142, sy, 246, sy, stroke="#64748b", sw=1.2)
    text(136, 148, "Trapp 4,8 m²", size=11, weight="800", fill="#334155")
    text(365, 265, "Privat Hall", size=13, weight="800", fill="#1e293b")
    text(365, 283, "9,3 m²", size=11, weight="700", fill="#475569")
    text(660, 428, "Sov / Kontor 13,0 m²", size=12, weight="800", fill="#854d0e")
    text(210, 466, "← Stue 27,5 m²", size=11.5, weight="800", fill="#92400e")

    rect(316, 433, 139, 18, fill="#dcfce7", stroke="#059669", sw=2.0)
    text(385, 425, "Dobbel glassdør 140 cm", size=10, weight="800", fill="#047857")
    line(412, -260, 412, 488, stroke="#16a34a", sw=3.2, dash="10,6")
    p_s = p(412, 495)
    els.append(f'<polygon points="{p_s[0]:.1f},{p_s[1]:.1f} {p_s[0]-7:.1f},{p_s[1]-13:.1f} {p_s[0]+7:.1f},{p_s[1]-13:.1f}" fill="#16a34a"/>')
    px_sl, py_sl = p(412, 180)
    els.append(f'<rect x="{px_sl-68:.1f}" y="{py_sl-12:.1f}" width="136" height="22" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.4"/>')
    text(412, 184, "Siktlinje 14,6 m → Sør!", size=10.5, weight="800", fill="#15803d")

    dim_h(271, 526, -345, "2,55 m Ren Portal", "#0369a1")
    dim_h(526, 866, -345, "3,40 m Groventré + Biinngang", "#047857")
    dim_v(242, -310, 0, "3,10 m (+1,00 m)", "#dc2626", offset_x=-14)
    dim_v(960, -200, 0, "2,00 m", "#047857", offset_x=16)

    # =========================================================================
    # PANEL 2: KJELLER NORD (U. ETG) — L-FORMET KJELLER + LÅSBAR AVSTENGING!
    # =========================================================================
    p, rect, line, text, circle, dim_h, dim_v, door_h, door_v, win_h, win_v = make_tf(1238, 195)

    for gx in range(0, 1050, 100):
        line(gx, -350, gx, 495, stroke="#f1f5f9", sw=1.0)
    for gy in range(-300, 500, 100):
        line(-30, gy, 1060, gy, stroke="#f1f5f9", sw=1.0)

    rect(8, 8, 850, 472, fill="#475569", stroke="#0f172a", sw=2.6)
    rect(47, 47, 773, 433, fill="#f8fafc", stroke="none")
    rect(47, 47, 396, 373, fill="#fffbeb", opacity=0.92)
    rect(461, 47, 205, 411, fill="#fefce8", opacity=0.92)
    rect(681, 47, 139, 411, fill="#e0f2fe", opacity=0.88)
    rect(443, 47, 18, 411, fill="#475569", stroke="#0f172a", sw=1.4)
    rect(666, 47, 15, 411, fill="#0284c7", stroke="#0f172a", sw=1.5)
    rect(47, 420, 396, 13, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(47, 433, 372, 47, fill="#e0f2fe", opacity=0.72)

    # FULL RECTANGULAR 5,95 x 3,10 m BASEMENT (30 cm insulated walls!) — clean formwork, max space, indoor BH1? well pit!
    rect(271, -310, 595, 318, fill="#475569", stroke="#0f172a", sw=2.6)
    rect(301, -280, 535, 288, fill="#ecfdf5", stroke="#334155", sw=1.5)

    # Zone fills inside full 5,95 x 3,10 m basement (~13,0 m2 flat floor + stair!)
    rect(556, -280, 280, 82, fill="#e2e8f0", opacity=0.90)   # Stair well north
    rect(556, -198, 280, 206, fill="#fefce8", opacity=0.90)  # Sykkel- & Sportsbod (~5,5 m2)
    rect(301, -280, 255, 288, fill="#d1fae5", opacity=0.82)  # U.01 Arbeidsklær-Groventré + Brønnkum (~7,5 m2!)
    line(556, -198, 836, -198, stroke="#475569", sw=2.0)

    # Indoor watertight & radon-tight BH1? well pit (Ø 700 mm) flush in basement floor!
    circle(355, -238, 34, fill="#fee2e2", stroke="#dc2626", sw=2.4)
    circle(355, -238, 22, fill="#ffffff", stroke="#dc2626", sw=1.6, dash="5,3")
    circle(355, -238, 7, fill="#dc2626", stroke="#ffffff", sw=1.5)
    text(398, -255, "INNV. BRØNNKUM BH1?", size=9.8, weight="900", fill="#dc2626", anchor="start")
    text(398, -240, "Ø700 tett + radonsperre", size=9.0, weight="800", fill="#991b1b", anchor="start")
    text(398, -225, "Gasstett lokk i gulvnivå!", size=8.8, weight="700", fill="#991b1b", anchor="start")

    # 10 risers down (Ø->V: 9 treads x 23,8 cm = 214 cm, Z=0,00 -> -2,00 m!)
    for i in range(10):
        sx = 556 + i * 23.0
        line(sx, -280, sx, -198, stroke="#475569", sw=1.3)
    line(762, -239, 568, -239, stroke="#0f172a", sw=2.0)
    p_tip2 = p(560, -239)
    els.append(f'<polygon points="{p_tip2[0]:.1f},{p_tip2[1]:.1f} {p_tip2[0]+10:.1f},{p_tip2[1]-5:.1f} {p_tip2[0]+10:.1f},{p_tip2[1]+5:.1f}" fill="#0f172a"/>')
    text(662, -252, "10 trinn NED (Z=-2,00 m)", size=9.6, weight="800", fill="#1e293b")

    # Lockable cellar door at foot of stairs (Y=-198, X=560..640)
    rect(556, -200, 88, 6, fill="#ecfdf5", stroke="none")
    door_h(562, -198, 80, "down_right", wall_t=10)
    text(672, -172, "Låsbar kjellerdør (valgfritt)", size=8.5, weight="800", fill="#dc2626")

    # Walking path into U.01
    line(592, -236, 592, -80, stroke="#059669", sw=2.0, dash="6,4")
    line(592, -80, 505, -80, stroke="#059669", sw=2.0, dash="6,4")
    p_u1 = p(498, -80)
    els.append(f'<polygon points="{p_u1[0]:.1f},{p_u1[1]:.1f} {p_u1[0]+9:.1f},{p_u1[1]-4.5:.1f} {p_u1[0]+9:.1f},{p_u1[1]+4.5:.1f}" fill="#059669"/>')

    text(712, -110, "SYKKEL- & SPORTSBOD", size=12, weight="800", fill="#854d0e")
    text(712, -92, "~5,5 m² (under barne-groventré)", size=10, weight="700", fill="#a16207")
    text(712, -74, "Sykler, ski, dekk, arbeidsbenk", size=9.5, weight="600", fill="#713f12")

    # Workwear wardrobe along west wall (X=306..352, Y=-160..-10) -> plenty of space in 7,5 m2 U.01!
    rect(306, -155, 52, 145, fill="#ffffff", stroke="#059669", sw=1.5, rx=3)
    text(332, -82, "Arbeidsklær / Støvler", size=9.2, weight="800", fill="#047857", rotate=-90)
    text(452, -135, "U.01 GROVENTRÉ", size=12.5, weight="900", fill="#065f46")
    text(452, -118, "~7,5 m² (arbeidsklær + kum)", size=9.8, weight="800", fill="#047857")
    text(452, -45, "Frostsikkert & romslig!", size=9.5, weight="700", fill="#059669")

    door_h(330, 27, 90, "down_right", wall_t=42)
    text(375, 134, "M10 dør → U.02 Gang", size=10.5, weight="800", fill="#047857")

    # Flat exterior east biinngang (Z=0,00 — ZERO pit, ZERO outdoor steps!)
    rect(866, -310, 125, 118, fill="#f0fdf4", stroke="#15803d", sw=2.0, dash="6,4")
    door_v(852, -204, 90, "right_up", wall_t=32)
    text(940, -264, "Flatt Z=0,00 m", size=9.2, weight="800", fill="#15803d")
    text(940, -249, "0 grop / 0 trinn!", size=8.6, weight="700", fill="#0369a1")

    for sy in range(60, 235, 22):
        line(55, sy, 145, sy, stroke="#64748b", sw=1.1)
        line(155, sy, 240, sy, stroke="#64748b", sw=1.1)
    text(148, 152, "Innv. trapp 1F", size=10, weight="800", fill="#334155")
    text(285, 290, "U.02 / U.12 Gang", size=12.5, weight="800", fill="#92400e")
    text(285, 308, "(14,4 m² • rett sør til U.08 Verksted!)", size=10, weight="700", fill="#b45309")
    text(563, 250, "U.03 Kjøkken", size=11.5, weight="800", fill="#854d0e")
    text(563, 267, "(8,4 m²)", size=10, weight="700", fill="#a16207")
    text(750, 250, "U.04 Bad", size=11, weight="800", fill="#0369a1")
    text(750, 267, "(5,7 m²)", size=10, weight="700", fill="#0284c7")
    text(230, 464, "U.11 Teknisk (bergvarme)", size=10.5, weight="800", fill="#1e3a8a")

    line(255, -210, 885, -210, stroke="#dc2626", sw=2.0, dash="8,5")
    text(192, -206, "Gl. 2,10 m →", size=10, weight="800", fill="#dc2626", anchor="end")

    dim_h(271, 526, -345, "2,55 m full kjeller (U.01 + kum)", "#047857")
    dim_h(526, 866, -345, "3,40 m full kjeller (trapp + bod)", "#047857")
    dim_v(242, -310, 8, "3,18 m full kjeller", "#047857", offset_x=-14)
    dim_v(888, -310, 8, "3,18 m", "#dc2626", offset_x=16)

    # Bottom summary cards
    els.append(f'<rect x="36" y="1264" width="{W-72}" height="114" rx="10" fill="#0f172a"/>')
    card1 = (
        ("1. GLASS-BISLAG (M6×14 VESTVINDU)", "Standard M6×14 (60×140) i vestvegg + 110×42 cm sittebenk/skohylle under", "176 cm fri bredde i lyst vindfang + 14,6 m ubrutt siktlinje → Sør!", "#f59e0b", 56)
        if alt4 else
        ("1. REN HOVEDPORTAL + GJESTESKAP", "KUN 1,5-hoveddør ute • 110×60 cm gjesteskap mot vest i vindfang", "158 cm fri bredde i vindfang + 14,6 m ubrutt siktlinje → Sør!", "#38bdf8", 56)
    )
    cards = [
        card1,
        ("2. FLATT BIINNGANG ØST (Z=0,00!)", "0 utetrinn ned • sparer ~35–50 k på betonggrop, sluk & snøsmelting!", "KUN 2 trinn OPP bak låsbar M9 → ~5,6 m² varm Barne-Groventré!", "#10b981", 636),
        ("3. FULL KJELLER + INNV. BH1?-KUM", "10 trinn NED (20/24 cm = 64 cm formel) → full 2,15 m frihøyde i U.01!", "~7,5 m² U.01 m/ Ø700 radon-/gasstett BH1?-kum + ~5,5 m² sykkelbod", "#f59e0b", 1216),
        ("4. BØK, TAK, %BYA & NETTO PRIS", "Full 3,10 m kjeller NV er 7,96 m fra bøk (1,96 m klar R=6 m!)", "Uendret 5,11 m møne • +5,95 m² BYA (5,7 %) • netto ca. +95–135 k*", "#c084fc", 1796),
    ]
    for head, sub1, sub2, col, cx in cards:
        els.append(f'<rect x="{cx}" y="1278" width="550" height="86" rx="8" fill="#1e293b" stroke="{col}" stroke-width="1.6"/>')
        els.append(f'<text x="{cx+14}" y="1302" font-size="13.5" font-weight="800" fill="{col}">{esc(head)}</text>')
        els.append(f'<text x="{cx+14}" y="1325" font-size="12" font-weight="600" fill="#e2e8f0">{esc(sub1)}</text>')
        els.append(f'<text x="{cx+14}" y="1346" font-size="12" font-weight="600" fill="#cbd5e1">{esc(sub2)}</text>')

    stem = "studie_nord_alt4_plan" if alt4 else "studie_nord_groventre_1etg_kjeller"
    svg_path = os.path.join(OUT_DIR, f"{stem}.svg")
    png_path = os.path.join(OUT_DIR, f"{stem}.png")
    svg = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">\n'
        + "\n".join(els)
        + "\n</svg>\n"
    )
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    render_png(svg_path, png_path, W)
    print("WROTE:", png_path)


# =============================================================================
# TEGNING 2: PRESIS 1:150 UTEPLASS-STUDIE PÅ EKTE KALIBRERT VESTFOLDKART + A-001
# =============================================================================
def build_uteplass_studie():
    # EXACT calibration from generate_innkjoring_modell.py (Vestfoldkart 19/12-2026 + KB A-001!)
    BASE_PPM = 23.62205
    ANG = 17.9
    RAD = math.radians(ANG)
    C, S = math.cos(RAD), math.sin(RAD)
    HCX, HCY = 883.39, 976.00
    RCX = HCX * C - HCY * S
    RCY = HCX * S + HCY * C

    # Tighter zoomed crop focused on House + Beech Tree + Courtyard + Garage + Myrteveien!
    # (~39 m x 39 m instead of 51.6 m -> MUCH sharper detail & exact distances!)
    CROP_X0, CROP_Y0 = 260, 120
    CROP_X1, CROP_Y1 = 1220, 1080  # 960 x 960 px (~40.6 m x 40.6 m)
    CROP_W = CROP_X1 - CROP_X0

    W, H = 2340, 1460
    MAP_OX, MAP_OY = 36, 114
    MAP_W, MAP_H = 1300, 1300  # scale = 1300/960 = 1.354 -> 31.99 px/m (~1:120 zoom!)
    SCALE = MAP_W / float(CROP_W)
    PPM = BASE_PPM * SCALE

    def house_to_base_px(xm, ym):
        rx = RCX + xm * BASE_PPM
        ry = RCY + ym * BASE_PPM
        return (rx * C + ry * S, -rx * S + ry * C)

    def hpt(xm, ym):
        bx, by = house_to_base_px(xm, ym)
        return (MAP_OX + (bx - CROP_X0) * SCALE, MAP_OY + (by - CROP_Y0) * SCALE)

    def poly_pts(corners_m):
        return " ".join(f"{hpt(x, y)[0]:.1f},{hpt(x, y)[1]:.1f}" for x, y in corners_m)

    def rect_m(x1, y1, x2, y2):
        return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]

    def draw_dim_exact(els, p1_m, p2_m, label, color="#dc2626", pill_xy_m=None, sw=2.6):
        x1, y1 = hpt(*p1_m)
        x2, y2 = hpt(*p2_m)
        els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}" stroke-dasharray="7,4"/>')
        els.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="4.5" fill="{color}" stroke="#ffffff" stroke-width="1.3"/>')
        els.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.5" fill="{color}" stroke="#ffffff" stroke-width="1.3"/>')
        if pill_xy_m:
            mx, my = hpt(*pill_xy_m)
            midx, midy = (x1 + x2) / 2.0, (y1 + y2) / 2.0
            els.append(f'<line x1="{midx:.1f}" y1="{midy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{color}" stroke-width="1.5" stroke-opacity="0.7"/>')
        else:
            mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
        bw = max(72, len(label) * 7.8 + 16)
        els.append(f'<rect x="{mx-bw/2:.1f}" y="{my-12:.1f}" width="{bw:.1f}" height="22" rx="5" fill="#ffffff" fill-opacity="0.96" stroke="{color}" stroke-width="1.4"/>')
        els.append(f'<text x="{mx:.1f}" y="{my+3:.1f}" text-anchor="middle" font-size="12.5" font-weight="900" fill="{color}">{esc(label)}</text>')

    def draw_car(els, cx, cy, length=4.6, width=1.82, angle_deg=0.0, fill="#0f766e", label=None):
        a = math.radians(angle_deg)
        ca, sa = math.cos(a), math.sin(a)
        def loc(u, v):
            return hpt(cx + u * ca - v * sa, cy + u * sa + v * ca)
        hl, hw = length / 2.0, width / 2.0
        body = [loc(-hl, -hw), loc(hl, -hw), loc(hl, hw), loc(-hl, hw)]
        els.append(f'<polygon points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in body)}" fill="{fill}" fill-opacity="0.82" stroke="#ffffff" stroke-width="1.8"/>')
        if label:
            pc = hpt(cx, cy)
            els.append(f'<text x="{pc[0]:.1f}" y="{pc[1]+4:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">{esc(label)}</text>')

    # Embed crisp cropped Vestfoldkart 1:500 base map!
    im = Image.open(BASE_PNG).convert("RGB").crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1))
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")

    els = []
    els.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f8fafc"/>')
    els.append(f'<rect x="0" y="0" width="{W}" height="92" fill="#0f172a"/>')
    els.append(
        '<text x="40" y="40" font-size="27" font-weight="800" fill="#ffffff">'
        'M6 — PRESIS 1:150 UTEPLASS-STUDIE: EKSAKTE AVSTANDER HUS ↔ BØK ↔ PIAZZA ↔ GARASJE</text>'
    )
    els.append(
        '<text x="40" y="70" font-size="15.5" font-weight="500" fill="#94a3b8">'
        '100 % kalibrert på Vestfoldkart 1:500 (19/12-2026) &amp; KB Arkitekter A-001 • Full 5,95 × 3,10 m kjeller m/ innv. BH1?-kum og kombinert øst-biinngang (-0,36 m)</text>'
    )

    els.append(f'<defs><clipPath id="mapClip"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="10"/></clipPath></defs>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
    els.append('<g clip-path="url(#mapClip)">')
    # Real Vestfoldkart map background rendered via xlink:href + href!
    els.append(f'<image xlink:href="data:image/png;base64,{b64}" href="data:image/png;base64,{b64}" x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" opacity="0.86"/>')

    # Subtle 5 m coordinate grid aligned with house axes for instant scale reading!
    for xm in range(-15, 20, 5):
        p1, p2 = hpt(xm, -36), hpt(xm, 8)
        els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#0f172a" stroke-opacity="0.09" stroke-width="1"/>')
    for ym in range(-35, 10, 5):
        p1, p2 = hpt(-16, ym), hpt(18, ym)
        els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#0f172a" stroke-opacity="0.09" stroke-width="1"/>')

    # 1) Driveway & East Trumpet
    east_trumpet = [(1.6, -31.5), (2.4, -33.2), (4.2, -34.2), (6.8, -34.9), (1.4, -35.3)]
    els.append(f'<polygon points="{poly_pts(east_trumpet)}" fill="#fed7aa" fill-opacity="0.60" stroke="#ea580c" stroke-width="2.2" stroke-dasharray="6,4"/>')

    driveway_poly = [
        (-7.4, -36.0), (6.8, -34.9), (4.2, -34.2), (2.4, -33.2), (1.6, -31.5),
        (2.4, -28.0), (4.8, -24.5), (10.0, -23.0), (10.0, -13.0), (9.5, -13.0),
        (9.5, -9.2), (4.33, -9.2), (4.33, -10.8), (-2.2, -10.8), (-2.6, -13.5),
        (-2.5, -18.5), (-5.0, -18.8), (-5.4, -22.8), (-4.6, -31.5), (-5.4, -33.8),
    ]
    els.append(f'<polygon points="{poly_pts(driveway_poly)}" fill="#e2e8f0" fill-opacity="0.68" stroke="#475569" stroke-width="2.2"/>')

    # 2) Italian Piazza / Portrom & 4,07 m Trailer Backing Pocket
    piazza_poly = [(-2.4, -22.5), (4.2, -22.5), (4.2, -10.8), (-2.2, -10.8)]
    els.append(f'<polygon points="{poly_pts(piazza_poly)}" fill="#fef3c7" fill-opacity="0.48" stroke="#b45309" stroke-width="2.0" stroke-dasharray="7,4"/>')
    pp = hpt(0.7, -17.5)
    els.append(f'<rect x="{pp[0]-92:.1f}" y="{pp[1]-19:.1f}" width="184" height="36" rx="6" fill="#fffbeb" fill-opacity="0.93" stroke="#b45309" stroke-width="1.3"/>')
    els.append(f'<text x="{pp[0]:.1f}" y="{pp[1]-2:.1f}" text-anchor="middle" font-size="13" font-weight="900" fill="#92400e">ITALIENSK PIAZZA</text>')
    els.append(f'<text x="{pp[0]:.1f}" y="{pp[1]+12:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">~6,6 × 11,7 m portrom</text>')

    pocket_poly = [(4.33, -13.0), (9.5, -13.0), (9.5, -9.2), (4.33, -9.2)]
    els.append(f'<polygon points="{poly_pts(pocket_poly)}" fill="#f3e8ff" fill-opacity="0.68" stroke="#7c3aed" stroke-width="2.0" stroke-dasharray="6,4"/>')
    pk = hpt(7.2, -11.1)
    els.append(f'<text x="{pk[0]:.1f}" y="{pk[1]-2:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#6d28d9">5+5 m Henger-lomme</text>')
    els.append(f'<text x="{pk[0]:.1f}" y="{pk[1]+12:.1f}" text-anchor="middle" font-size="10.2" font-weight="700" fill="#7c3aed">(4,07 m gap bevart!)</text>')

    # 3) Existing Garage G1 (EXACT calibrated corners from Vestfoldkart!)
    gar_poly = [(-13.15, -21.31), (-5.60, -22.32), (-5.04, -18.04), (-12.59, -17.04)]
    els.append(f'<polygon points="{poly_pts(gar_poly)}" fill="#fb923c" fill-opacity="0.52" stroke="#9a3412" stroke-width="2.2" stroke-dasharray="7,4"/>')
    pg1 = hpt(-9.2, -19.8)
    els.append(f'<text x="{pg1[0]:.1f}" y="{pg1[1]+4:.1f}" text-anchor="middle" font-size="12" font-weight="900" fill="#7c2d12">Gl. garasje G1</text>')

    # 4) Future 7x10 m Garage shifted +1,0 m north (y=-23.0..-13.0, x=4.33..11.33)
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -22.0, 11.33, -12.0))}" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4,4"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -23.0, 11.33, -13.0))}" fill="#dbeafe" fill-opacity="0.65" stroke="#1d4ed8" stroke-width="3.0"/>')
    draw_car(els, 7.2, -19.7, angle_deg=0, fill="#0f766e", label="B1")
    draw_car(els, 7.2, -16.3, angle_deg=0, fill="#0f766e", label="B2")
    pg_lbl = hpt(7.8, -25.0)
    els.append(f'<rect x="{pg_lbl[0]-136:.1f}" y="{pg_lbl[1]-19:.1f}" width="272" height="38" rx="6" fill="#eff6ff" fill-opacity="0.96" stroke="#1d4ed8" stroke-width="1.6"/>')
    els.append(f'<text x="{pg_lbl[0]:.1f}" y="{pg_lbl[1]-2:.1f}" text-anchor="middle" font-size="12.5" font-weight="900" fill="#1e3a8a">FREMTIDIG GARASJE 7 × 10 m</text>')
    els.append(f'<text x="{pg_lbl[0]:.1f}" y="{pg_lbl[1]+13:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1d4ed8">Flyttet +1,0 m nord • 2 porter V + NØ kjellerport</text>')

    # 5) Main House + West Wing + NEW 3,10 m North Extension + Flush East Biinngang
    els.append(f'<polygon points="{poly_pts(rect_m(-4.33, -5.83, 4.33, 5.83))}" fill="#fde68a" fill-opacity="0.78" stroke="#0f172a" stroke-width="3.0"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-7.33, -2.38, -4.33, 2.39))}" fill="#fef08a" fill-opacity="0.78" stroke="#0f172a" stroke-width="2.4"/>')
    ph = hpt(0.0, -0.8)
    els.append(f'<text x="{ph[0]:.1f}" y="{ph[1]:.1f}" text-anchor="middle" font-size="17" font-weight="900" fill="#0f172a">MYRTEVEIEN 6 (1947)</text>')
    els.append(f'<text x="{ph[0]:.1f}" y="{ph[1]+18:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#475569">8,66 × 11,66 m hovedkropp</text>')

    # Old 2,10 m extension reference line
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -7.93, 4.33, -5.83))}" fill="none" stroke="#64748b" stroke-width="2.0" stroke-dasharray="5,4"/>')

    # New 3,10 m extension (x=-1.62..+4.33, y=-8.93..-5.83)
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -8.93, 0.93, -6.98))}" fill="#e0f2fe" fill-opacity="0.90" stroke="#0284c7" stroke-width="2.6"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -6.98, 0.93, -5.83))}" fill="#fed7aa" fill-opacity="0.92" stroke="#c2410c" stroke-width="2.6"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(0.93, -7.83, 4.33, -5.83))}" fill="#86efac" fill-opacity="0.92" stroke="#15803d" stroke-width="2.8"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(0.93, -8.93, 4.33, -7.83))}" fill="#cbd5e1" fill-opacity="0.92" stroke="#334155" stroke-width="2.4"/>')
    # Flush east biinngang (only 1.71 m east, 0 cm protrusion north!)
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -8.93, 6.04, -7.75))}" fill="#fb923c" fill-opacity="0.80" stroke="#c2410c" stroke-width="2.2"/>')

    # Labels inside extension
    p_gr = hpt(2.63, -6.82)
    els.append(f'<text x="{p_gr[0]:.1f}" y="{p_gr[1]+4:.1f}" text-anchor="middle" font-size="11" font-weight="900" fill="#14532d">Groventré 1F</text>')
    p_po = hpt(-0.05, -7.85)
    els.append(f'<text x="{p_po[0]:.1f}" y="{p_po[1]+4:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0369a1">Portal</text>')
    p_st = hpt(5.18, -8.35)
    els.append(f'<text x="{p_st[0]:.1f}" y="{p_st[1]+4:.1f}" text-anchor="middle" font-size="9.5" font-weight="900" fill="#7c2d12">Biinn.</text>')

    # 6) THE BEECH TREE (EXACT KB A-001 POSITION: x=-5.22, y=-16.03!) + R=6.0 m NO-DIG + R=4.0 m CROWN!
    tx, ty = hpt(-5.22, -16.03)
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{6.0 * PPM:.1f}" fill="#fef3c7" fill-opacity="0.30" stroke="#dc2626" stroke-width="2.8" stroke-dasharray="9,5"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{4.0 * PPM:.1f}" fill="#16a34a" fill-opacity="0.38" stroke="#15803d" stroke-width="2.4"/>')
    els.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="8" fill="#78350f" stroke="#ffffff" stroke-width="2.2"/>')
    els.append(f'<rect x="{tx-72:.1f}" y="{ty-24:.1f}" width="144" height="36" rx="6" fill="#ffffff" fill-opacity="0.94" stroke="#15803d" stroke-width="1.6"/>')
    els.append(f'<text x="{tx:.1f}" y="{ty-7:.1f}" text-anchor="middle" font-size="12" font-weight="900" fill="#14532d">GAMMEL BØK</text>')
    els.append(f'<text x="{tx:.1f}" y="{ty+8:.1f}" text-anchor="middle" font-size="10.2" font-weight="800" fill="#dc2626">R=6,0 m gravefri</text>')

    # Big east tree (EXACT KB A-001: x=+13.66, y=-11.56!)
    etx, ety = hpt(13.66, -11.56)
    els.append(f'<circle cx="{etx:.1f}" cy="{ety:.1f}" r="{3.6 * PPM:.1f}" fill="#16a34a" fill-opacity="0.32" stroke="#15803d" stroke-width="2.0"/>')
    els.append(f'<circle cx="{etx:.1f}" cy="{ety:.1f}" r="6" fill="#78350f" stroke="#ffffff" stroke-width="1.8"/>')
    els.append(f'<text x="{etx:.1f}" y="{ety+22:.1f}" text-anchor="middle" font-size="11.5" font-weight="900" fill="#14532d">Stort tre Ø</text>')

    # Boreholes BH1? & BH2?
    pbh1 = hpt(-1.05, -8.25)
    els.append(f'<circle cx="{pbh1[0]:.1f}" cy="{pbh1[1]:.1f}" r="8" fill="#fee2e2" stroke="#dc2626" stroke-width="2.2"/>')
    els.append(f'<circle cx="{pbh1[0]:.1f}" cy="{pbh1[1]:.1f}" r="3.2" fill="#dc2626"/>')
    pbh1_l = hpt(1.9, -11.4)
    els.append(f'<line x1="{pbh1[0]:.1f}" y1="{pbh1[1]:.1f}" x2="{pbh1_l[0]:.1f}" y2="{pbh1_l[1]+6:.1f}" stroke="#dc2626" stroke-width="1.5"/>')
    els.append(f'<rect x="{pbh1_l[0]-82:.1f}" y="{pbh1_l[1]-11:.1f}" width="164" height="20" rx="4" fill="#fef2f2" stroke="#dc2626" stroke-width="1.2"/>')
    els.append(f'<text x="{pbh1_l[0]:.1f}" y="{pbh1_l[1]+3:.1f}" text-anchor="middle" font-size="10.8" font-weight="900" fill="#dc2626">BH1? (innv. kum i U.01!)</text>')

    pbh2 = hpt(4.0, -18.8)
    els.append(f'<circle cx="{pbh2[0]:.1f}" cy="{pbh2[1]:.1f}" r="7.5" fill="#fee2e2" stroke="#dc2626" stroke-width="2.0"/>')
    els.append(f'<circle cx="{pbh2[0]:.1f}" cy="{pbh2[1]:.1f}" r="3" fill="#dc2626"/>')
    els.append(f'<rect x="{pbh2[0]-54:.1f}" y="{pbh2[1]-9:.1f}" width="42" height="18" rx="4" fill="#fef2f2" stroke="#dc2626" stroke-width="1.1"/>')
    els.append(f'<text x="{pbh2[0]-33:.1f}" y="{pbh2[1]+4:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#dc2626">BH2?</text>')

    # Lamppost (EXACT x=+3.06, y=-32.36!)
    lpx, lpy = hpt(3.06, -32.36)
    els.append(f'<circle cx="{lpx:.1f}" cy="{lpy:.1f}" r="8" fill="#facc15" stroke="#0f172a" stroke-width="2.2"/>')
    els.append(f'<text x="{lpx+14:.1f}" y="{lpy+4:.1f}" font-size="11.5" font-weight="800" fill="#0f172a">Lyktestolpe</text>')

    # =========================================================================
    # EXAKTE MÅLSATTE AVSTANDSLINJER PÅ KARTET (KALIBRERT TIL 0,05 m!)
    # =========================================================================
    # 1) Bøk stamme (-5.22,-16.03) -> Hus NV-hjørne (-4.33,-5.83) = 10,24 m
    draw_dim_exact(els, (-5.22, -16.03), (-4.33, -5.83), "10,24 m (Bøk → Hus NV)", "#0f172a", pill_xy_m=(-9.2, -9.2))
    # 2) Bøk stamme (-5.22,-16.03) -> Ny full 3,10 m kjeller/portal NV (-1.62,-8.93) = 7,96 m (1,96 m klar av R=6 m!)
    draw_dim_exact(els, (-5.22, -16.03), (-1.62, -8.93), "7,96 m (Bøk → 3,10 m Kjeller NV • 1,96 m klar R=6 m)", "#dc2626", pill_xy_m=(-8.2, -5.0))
    # 3) Bøk stamme (-5.22,-16.03) -> Gl. 2,10 m tilbygg NV (-1.62,-7.93) = 8,86 m
    draw_dim_exact(els, (-5.22, -16.03), (-1.62, -7.93), "8,86 m (Gl. 2,10 m tilbygg NV)", "#64748b", pill_xy_m=(-8.6, -1.8), sw=1.8)
    # 4) Bøk stamme (-5.22,-16.03) -> Fremt. garasje vestvegg (4.33,-16.03) = 9,55 m
    draw_dim_exact(els, (-5.22, -16.03), (4.33, -16.03), "9,55 m (Bøk → Garasjeport)", "#b45309", pill_xy_m=(0.0, -21.2))
    # 5) 4,07 m gap mellom ny garasje (-13.0) og 3,10 m tilbygg (-8.93)
    draw_dim_exact(els, (9.8, -8.93), (9.8, -13.0), "4,07 m gap", "#7c3aed", pill_xy_m=(12.2, -14.8))
    # 6) 3,10 m tilbygg NØ (4.33,-8.93) -> Stort tre Ø (13.66,-11.56) = 9,69 m
    draw_dim_exact(els, (4.33, -8.93), (13.66, -11.56), "9,69 m → Tre Ø", "#047857", pill_xy_m=(11.2, -7.5))
    # 7) 10,5 m fra ny garasje til Myrteveien
    draw_dim_exact(els, (11.33, -23.0), (11.33, -33.5), "10,5 m → Vei", "#1d4ed8", pill_xy_m=(14.0, -28.2))

    # Scale bar (10 m exact!)
    sb1, sb2 = hpt(-14.5, 4.5), hpt(-4.5, 4.5)
    sb_len = math.hypot(sb2[0] - sb1[0], sb2[1] - sb1[1])
    sx0, sy0 = MAP_OX + 24, MAP_OY + MAP_H - 36
    els.append(f'<rect x="{sx0-12}" y="{sy0-24}" width="{sb_len+24:.1f}" height="40" rx="6" fill="#ffffff" fill-opacity="0.94" stroke="#334155" stroke-width="1.4"/>')
    els.append(f'<line x1="{sx0}" y1="{sy0}" x2="{sx0+sb_len:.1f}" y2="{sy0}" stroke="#0f172a" stroke-width="4"/>')
    els.append(f'<line x1="{sx0}" y1="{sy0-7}" x2="{sx0}" y2="{sy0+7}" stroke="#0f172a" stroke-width="2.2"/>')
    els.append(f'<line x1="{sx0+sb_len/2:.1f}" y1="{sy0-5}" x2="{sx0+sb_len/2:.1f}" y2="{sy0+5}" stroke="#0f172a" stroke-width="1.8"/>')
    els.append(f'<line x1="{sx0+sb_len:.1f}" y1="{sy0-7}" x2="{sx0+sb_len:.1f}" y2="{sy0+7}" stroke="#0f172a" stroke-width="2.2"/>')
    els.append(f'<text x="{sx0+sb_len/2:.1f}" y="{sy0-10}" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0f172a">Målestokk: 0 — 5 — 10 meter (1:150)</text>')

    els.append('</g>')

    # Right column: EXACT DISTANCE TABLE + ANALYSIS!
    RX = 1364
    RW = W - RX - 36
    els.append(f'<rect x="{RX}" y="{MAP_OY}" width="{RW}" height="{MAP_H}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
    els.append(f'<rect x="{RX}" y="{MAP_OY}" width="{RW}" height="50" rx="12" fill="#1e293b"/>')
    els.append(f'<rect x="{RX}" y="{MAP_OY+32}" width="{RW}" height="18" fill="#1e293b"/>')
    els.append(f'<text x="{RX+22}" y="{MAP_OY+32}" font-size="18" font-weight="800" fill="#ffffff">EKSAKTE AVSTANDER (KALIBRERT VESTFOLDKART / A-001)</text>')

    # Distance table
    ty0 = MAP_OY + 70
    els.append(f'<rect x="{RX+20}" y="{ty0}" width="{RW-40}" height="34" rx="6" fill="#0f172a"/>')
    els.append(f'<text x="{RX+34}" y="{ty0+22}" font-size="12.5" font-weight="800" fill="#ffffff">MÅLT STREKNING</text>')
    els.append(f'<text x="{RX+RW-245}" y="{ty0+22}" font-size="12.5" font-weight="800" fill="#38bdf8" text-anchor="end">EKSAKT MÅL</text>')
    els.append(f'<text x="{RX+RW-34}" y="{ty0+22}" font-size="12.5" font-weight="800" fill="#4ade80" text-anchor="end">KLARING / STATUS</text>')

    rows = [
        ("Bøk stamme → Eksist. hus NV-hjørne", "10,24 m", "4,24 m klar av R=6 m"),
        ("Bøk stamme → Gl. 2,10 m tilbygg NV", "8,86 m", "2,86 m klar av R=6 m"),
        ("Bøk stamme → FULL 3,10 m Kjeller NV", "7,96 m", "1,96 m klar av R=6 m!"),
        ("Bøk stamme → Ø-kjeller NV (+0,93,-8,93)", "9,39 m", "3,39 m klar av R=6 m!"),
        ("Bøk stamme → Fremt. garasjeport (vest)", "9,55 m", "5,55 m fra R=4 m krone"),
        ("Bøk stamme → Fremt. garasje SV-hjørne", "10,02 m", "Romslig piazza-åpning"),
        ("3,10 m tilbygg → Fremt. garasje sørvegg", "4,07 m", "Full 5+5 m henger-lomme"),
        ("3,10 m tilbygg NØ → Stort tre øst", "9,69 m", "Rikelig arbeidsrom øst"),
        ("Fremt. garasje nord → Myrteveien asfalt", "10,50 m", ">2× minstekravet (5 m)"),
    ]
    ry = ty0 + 40
    for idx, (lbl, mval, status) in enumerate(rows):
        bg = "#f8fafc" if idx % 2 == 0 else "#ffffff"
        hi = idx in (2, 6)
        if hi:
            bg = "#f0fdf4"
        els.append(f'<rect x="{RX+20}" y="{ry}" width="{RW-40}" height="32" fill="{bg}" stroke="#e2e8f0" stroke-width="0.9"/>')
        els.append(f'<text x="{RX+32}" y="{ry+21}" font-size="12.2" font-weight="{"800" if hi else "600"}" fill="#0f172a">{esc(lbl)}</text>')
        els.append(f'<text x="{RX+RW-245}" y="{ry+21}" font-size="12.8" font-weight="900" fill="#0369a1" text-anchor="end">{esc(mval)}</text>')
        els.append(f'<text x="{RX+RW-32}" y="{ry+21}" font-size="11.8" font-weight="700" fill="#15803d" text-anchor="end">{esc(status)}</text>')
        ry += 32

    # Key takeaways below table
    blocks = [
        (
            "1. Full 5,95 × 3,10 m kjeller + innvendig brønnkum (BH1?)",
            "#dc2626",
            [
                "• Full rektangulær kjeller gir enklere støp og hele ~13 m² flatt kjellerareal!",
                "• NV-grøften (7,96 m fra bøk) er fortsatt 1,96 m klar av hele R=6,0 m rotsonen.",
                "• KRITISK FOR BH1?: Avklar med brønnborer i DP00 (kapping av stålfôringsrør +",
                "  vanntett Ø700 kum med heltrukket radonsperre, gasstett pakningslokk i gulv",
                "  og stenge-/luftenippler frostfritt inne i U.01!).",
            ],
        ),
        (
            "2. Ren herskapelig hovedinngang + diskret kombinert biinngang øst",
            "#0369a1",
            [
                "• Hovedportalen vest (mot piazzaen) har KUN den pene 1,5-hoveddøren — ingen",
                "  rar ekstra dør på samme platting!",
                "• Biinngangen øst (110/210-dør på -0,36 m, kun 2 trinn ned fra øst, 0 cm ut",
                "  i nord!) fungerer for BÅDE ungenes 1F Barne-Groventré (+4 trinn opp bak",
                "  låsbar M9-dør) OG Magnus' kjeller-groventré/verksted (-9 trinn ned)!",
            ],
        ),
        (
            "3. Piazza, garasje & bil/henger-flyt er 100 % intakt",
            "#7c3aed",
            [
                "• Mellom bøketreets stamme og fremtidig garasjeport er det hele 9,55 m",
                "  (5,55 m åpent selv utenfor 8 m krone!), og piazzaen er ~6,6 × 11,7 m.",
                "• Fremtidig 7×10 garasje skyves +1,0 m nord (10,5 m til Myrteveien) →",
                "  full 4,07 m henger-lomme bevares rett foran øst-biinngangen!",
            ],
        ),
    ]
    cy = ry + 22
    for title, col, lines in blocks:
        bh = 40 + len(lines) * 23 + 12
        els.append(f'<rect x="{RX+20}" y="{cy}" width="{RW-40}" height="{bh}" rx="9" fill="#f8fafc" stroke="{col}" stroke-width="1.8"/>')
        els.append(f'<rect x="{RX+20}" y="{cy}" width="8" height="{bh}" rx="4" fill="{col}"/>')
        els.append(f'<text x="{RX+40}" y="{cy+26}" font-size="14.5" font-weight="800" fill="{col}">{esc(title)}</text>')
        ly = cy + 50
        for ln in lines:
            els.append(f'<text x="{RX+40}" y="{ly}" font-size="12.6" font-weight="600" fill="#1e293b">{esc(ln)}</text>')
            ly += 23
        cy += bh + 16

    svg_path = os.path.join(OUT_DIR, "studie_nord_groventre_uteplass.svg")
    png_path = os.path.join(OUT_DIR, "studie_nord_groventre_uteplass.png")
    svg = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">\n'
        + "\n".join(els)
        + "\n</svg>\n"
    )
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    render_png(svg_path, png_path, W)
    print("WROTE:", png_path)


if __name__ == "__main__":
    build_plan_studie(alt4=False)
    build_plan_studie(alt4=True)
    build_uteplass_studie()
