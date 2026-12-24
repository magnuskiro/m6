#!/usr/bin/env python3
"""
Genererer to skalerte arkitektur- og situasjonsstudier for utvidet nord-tilbygg (5,95 x 3,10 m)
med varm barne-groventre pa 1. etg-niva + arbeidsklaer-groventre i kjeller (U.01)
og oppdatert uteplass/piazza/garasje-gap pa nordsiden av Myrteveien 6.

Utdata:
  - assets/images/drawings/studie_nord_groventre_1etg_kjeller.{svg,png}
  - assets/images/drawings/studie_nord_groventre_uteplass.{svg,png}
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
def build_plan_studie():
    W, H = 2400, 1400
    els = []

    # Background + header
    els.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f8fafc"/>')
    els.append(f'<rect x="0" y="0" width="{W}" height="96" fill="#0f172a"/>')
    els.append(
        '<text x="42" y="42" font-size="28" font-weight="800" fill="#ffffff">'
        'M6 — STUDIE: UTVIDET NORD-TILBYGG (5,95 × 3,10 m) MED VARM BARNE-GROVENTRÉ I 1. ETG &amp; KJELLER U.01</text>'
    )
    els.append(
        '<text x="42" y="74" font-size="16" font-weight="500" fill="#94a3b8">'
        'Skalert 1:50-studie (+1,00 m dybde nordover fra 2,10 m → 3,10 m) • 0 endring i WC, Bad 1.etg, bærevegger, 2. etg vinduer eller mønehøyde (5,11 m) • Portal på pilarer beskytter BH1?</text>'
    )

    # Panel frames
    panels = [
        ("1. ETASJE NORD — Varm Barne-Groventré (~5,8 m²) + Utvidet Hovedsluse + Siktlinje N→S", 36, 120, 1146, 1130),
        ("KJELLER NORD (U. ETG) — L-formet kjeller: U.01 Arbeidsklær + Sykkelbod + BH1? fri under portal", 1218, 120, 1146, 1130),
    ]
    for title, x, y, w, h in panels:
        els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
        els.append(f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="12" fill="#1e293b"/>')
        els.append(f'<rect x="{x}" y="{y+30}" width="{w}" height="16" fill="#1e293b"/>')
        els.append(f'<text x="{x+20}" y="{y+30}" font-size="17" font-weight="800" fill="#ffffff">{esc(title)}</text>')

    # Coordinate helper for each panel (cm -> px)
    # Show X = -40..1080 cm (1120 cm), Y = -380..530 cm (910 cm)
    # Panel inner box: w=1146, h=1084 -> scale = 0.94 px/cm (100 cm = 94 px)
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
            # white pill behind label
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
            # Clear opening in wall
            x0 = x_hinge if "right" in swing_dir else x_hinge - w_cm
            rect(x0, y_mid - wall_t / 2 - 2, w_cm, wall_t + 4, fill="#ffffff", stroke="none")
            # Leaf + arc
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
    # PANEL 1: 1. ETASJE NORD (X=0..866, Y=-310..500)
    # =========================================================================
    p, rect, line, text, circle, dim_h, dim_v, door_h, door_v, win_h, win_v = make_tf(56, 195)

    # Subtle grid every 100 cm
    for gx in range(0, 1050, 100):
        line(gx, -350, gx, 495, stroke="#f1f5f9", sw=1.0)
    for gy in range(-300, 500, 100):
        line(-30, gy, 1060, gy, stroke="#f1f5f9", sw=1.0)

    # 1) Main 1947 house north half (Y=0..480)
    rect(0, 0, 866, 480, fill="#334155", stroke="#0f172a", sw=2.6)
    rect(21, 21, 824, 459, fill="#f8fafc", stroke="none")

    # Room fills in 1. etg
    rect(21, 21, 231, 237, fill="#e2e8f0", opacity=0.75)           # Trapp NV (4,8 m2)
    rect(252, 21, 218, 119, fill="#ffedd5", opacity=0.85)          # Eksist. Sluse (2,3 m2)
    rect(470, 21, 134, 119, fill="#e0f2fe", opacity=0.85)          # WC (1,4 m2)
    rect(604, 21, 241, 344, fill="#dbeafe", opacity=0.82)          # Bad 1.etg (9,1 m2)
    rect(470, 140, 134, 225, fill="#dcfce7", opacity=0.65)         # Skofri Sov/Bad 121 cm
    rect(252, 140, 218, 295, fill="#f1f5f9", opacity=0.90)         # Privat Hall (9,3 m2)
    rect(21, 258, 231, 177, fill="#f8fafc", opacity=0.95)          # Garderobe / Kott
    rect(470, 365, 375, 115, fill="#fefce8", opacity=0.85)         # Sov / Kontor (13,0 m2, nord-del)
    rect(21, 435, 449, 45, fill="#fffbeb", opacity=0.90)           # Stue nordkant

    # Existing interior walls 1F
    rect(252, 21, 12, 414, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(470, 21, 14, 119, fill="#475569", stroke="#0f172a", sw=1.4)   # WC west wall
    rect(470, 358, 14, 122, fill="#475569", stroke="#0f172a", sw=1.4)  # Privacy screen + Sov wall
    rect(604, 21, 12, 344, fill="#475569", stroke="#0f172a", sw=1.2)   # Bad west wall
    rect(252, 140, 352, 12, fill="#475569", stroke="#0f172a", sw=1.2)  # Sluse / WC south wall (EI60 klar)
    rect(21, 258, 231, 12, fill="#475569", stroke="#0f172a", sw=1.2)   # Stair south wall
    rect(604, 365, 241, 12, fill="#475569", stroke="#0f172a", sw=1.2)  # Bad / Sov wall
    rect(21, 435, 295, 14, fill="#475569", stroke="#0f172a", sw=1.4)   # Hall / Stue wall (west of glass door)
    rect(455, 435, 29, 14, fill="#475569", stroke="#0f172a", sw=1.4)

    # 2) NEW 5,95 x 3,10 m NORTH EXTENSION (X=271..866, Y=-310..0)
    # 2a) West: Overbygd Portal (X=271..526, Y=-310..-115 = 2,55 x 1,95 m) on PILLARS!
    rect(271, -310, 255, 195, fill="#f1f5f9", stroke="#334155", sw=2.2)
    rect(277, -304, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2.0)  # NV pillar
    rect(277, -135, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2.0)  # Mid-west pillar
    circle(415, -212, 75, fill="none", stroke="#0284c7", sw=1.5, dash="6,4")
    rect(290, -280, 56, 98, fill="#ffffff", stroke="#0284c7", sw=1.4, rx=8)
    text(318, -228, "Vogn", size=10, weight="800", fill="#0369a1", rotate=-90)
    text(415, -208, "Ø 1,50 m", size=11, weight="800", fill="#0284c7")
    text(398, -292, "PORTAL 2,55 × 1,95 m", size=11, weight="800", fill="#0369a1")
    text(398, -130, "(på pilarer over BH1?)", size=9.5, weight="700", fill="#64748b")

    # 2b) West-South: UTVIDET VARM HOVEDSLUSE (X=271..526, Y=-115..0 -> +2,5 m2 = ~4,8 m2 sammenhengende!)
    rect(271, -115, 255, 115, fill="#334155", stroke="#0f172a", sw=2.4)
    rect(289, -97, 219, 97, fill="#ffedd5", stroke="none")
    # Open old north wall at existing door X=345..465 so Sluse is 100% open & continuous!
    rect(345, -2, 120, 25, fill="#ffedd5", stroke="none")
    line(345, 0, 345, 21, stroke="#0f172a", sw=2.0)
    line(465, 0, 465, 21, stroke="#0f172a", sw=2.0)
    # 1,5-ytterdør moved north to Y=-115 (X=340..478 = M14x23!)
    door_h(474, -106, 96, "up_left", wall_t=20)
    rect(338, -115, 40, 18, fill="#e0f2fe", stroke="#0284c7", sw=1.6)  # 42 cm side leaf w/ glass!
    text(398, -46, "UTVIDET HOVEDSLUSE", size=11, weight="800", fill="#c2410c")
    text(398, -30, "~4,8 m² (varm, lys, ryddig!)", size=10, weight="700", fill="#9a3412")

    # 2c) East: 3,40 x 3,10 m (X=526..866, Y=-310..0)
    rect(526, -310, 340, 310, fill="#334155", stroke="#0f172a", sw=2.6)
    # North strip: Overbygd kjellernedgang (Y=-292..-205 -> 92 cm innv.)
    rect(544, -292, 304, 87, fill="#e2e8f0", stroke="none")
    # South main zone: VARM BARNE-GROVENTRE / MUDROOM (Y=-193..0 -> 193 x 304 cm = 5,8 m2!)
    rect(544, -193, 304, 193, fill="#dcfce7", stroke="none")
    # Separating insulated wall between stairwell & mudroom (Y=-205..-193)
    rect(526, -205, 340, 12, fill="#334155", stroke="#0f172a", sw=1.8)

    # Basement stairs inside north strip (Ø -> V, 8 steps down)
    for i in range(9):
        sx = 562 + i * 26
        line(sx, -292, sx, -205, stroke="#475569", sw=1.4)
    line(765, -248, 578, -248, stroke="#0f172a", sw=2.0)
    # Arrow head left
    p_tip = p(572, -248)
    els.append(f'<polygon points="{p_tip[0]:.1f},{p_tip[1]:.1f} {p_tip[0]+10:.1f},{p_tip[1]-5:.1f} {p_tip[0]+10:.1f},{p_tip[1]+5:.1f}" fill="#0f172a"/>')
    text(672, -262, "8 trinn ned (Ø→V)", size=10.5, weight="800", fill="#1e293b")
    text(810, -245, "Repos", size=9.5, weight="700", fill="#475569")

    # Sunken exterior east stairwell FLUSH with Y=-310! (Repos X=866..990, Y=-310..-185; 3 steps from EAST X=990..1065!)
    rect(866, -310, 124, 125, fill="#cbd5e1", stroke="#334155", sw=2.0)
    rect(990, -310, 75, 125, fill="#f1f5f9", stroke="#475569", sw=1.8)
    line(1015, -310, 1015, -185, stroke="#64748b", sw=1.3)
    line(1040, -310, 1040, -185, stroke="#64748b", sw=1.3)
    # Arrow west down steps
    line(1056, -248, 998, -248, stroke="#0369a1", sw=2.0)
    p_at = p(993, -248)
    els.append(f'<polygon points="{p_at[0]:.1f},{p_at[1]:.1f} {p_at[0]+9:.1f},{p_at[1]-4.5:.1f} {p_at[0]+9:.1f},{p_at[1]+4.5:.1f}" fill="#0369a1"/>')
    circle(970, -205, 7, fill="#475569", stroke="#0f172a", sw=1.2)
    text(928, -256, "Repos -0,54 m", size=10, weight="800", fill="#0f172a")
    text(928, -240, "flukter nord!", size=9, weight="700", fill="#0369a1")
    text(1027, -320, "3 trinn NED (fra øst)", size=9.5, weight="800", fill="#0369a1")
    # 110/210 cellar door on east wall at Y=-295..-195
    door_v(857, -200, 92, "right_up", wall_t=20)

    # Barne-Groventre doors & furniture!
    # 1) Trinnfri M9 ytterdør fra overbygd portal (X=526, Y=-195..-115!)
    door_v(535, -193, 82, "right_down", wall_t=20)
    text(588, -176, "Trinnfri M9", size=9.5, weight="800", fill="#047857")
    text(588, -163, "fra portal!", size=9, weight="700", fill="#047857")
    # 2) Innvendig skyvedør rett inn i Utvidet Hovedsluse (X=526, Y=-96..-12!)
    rect(524, -95, 22, 82, fill="#ffffff", stroke="none")
    line(535, -95, 535, -13, stroke="#059669", sw=3.5, dash="7,3")
    text(506, -54, "Skyvedør", size=9.5, weight="800", fill="#047857", rotate=-90)
    # 3) East window in Barne-Groventre (M10x14 or M12x14) + North window in stairwell
    win_v(857, -145, -45, wall_t=18)
    win_h(640, 760, -301, wall_t=18)

    # Furniture inside 5,8 m2 Varm Barne-Groventre:
    # South wall (against Bad 1F -> easy plumbing!): Utslagsvask/støvelspyler + Tørkeskap + Benk/Knagger!
    rect(755, -58, 86, 54, fill="#bae6fd", stroke="#0284c7", sw=1.6, rx=3)
    text(798, -28, "Vask/Spyl", size=9.5, weight="800", fill="#0369a1")
    rect(688, -58, 62, 54, fill="#fde68a", stroke="#b45309", sw=1.6, rx=3)
    text(719, -28, "Tørkeskap", size=9, weight="800", fill="#92400e")
    rect(558, -50, 125, 46, fill="#ffffff", stroke="#059669", sw=1.6, rx=3)
    text(620, -24, "Benk + Skotørker", size=9.5, weight="800", fill="#047857")
    # North wall of mudroom: Knagger / Jakker (1,9 m!)
    rect(630, -189, 185, 34, fill="#ffffff", stroke="#059669", sw=1.4, rx=3)
    text(722, -168, "Knagger / Parkdresser (1,85 m)", size=9.5, weight="800", fill="#047857")
    circle(720, -110, 7, fill="#0284c7", stroke="#ffffff", sw=1.4)
    text(720, -92, "Sluk", size=8.5, weight="800", fill="#0369a1")

    text(695, -130, "VARM BARNE-GROVENTRÉ", size=13, weight="900", fill="#065f46")
    text(695, -114, "~5,8 m² (1. etg-nivå!)", size=11, weight="800", fill="#047857")

    # Old 2,10 m reference line (dashed red!)
    line(255, -210, 885, -210, stroke="#dc2626", sw=2.0, dash="8,5")
    text(192, -206, "Gl. 2,10 m →", size=10, weight="800", fill="#dc2626", anchor="end")

    # Existing 1F windows & interior elements
    win_h(80, 195, 10, wall_t=21)
    win_v(855, 120, 240, wall_t=21)
    win_v(855, 390, 470, wall_t=21)
    # Bad 1F fixtures
    rect(774, 30, 68, 165, fill="#ffffff", stroke="#0284c7", sw=1.5, rx=8)
    text(808, 115, "Badekar", size=9.5, weight="700", fill="#0369a1", rotate=-90)
    rect(698, 28, 60, 60, fill="#ffffff", stroke="#475569", sw=1.4)
    text(728, 62, "V/T", size=10, weight="800", fill="#334155")
    rect(632, 28, 42, 54, fill="#ffffff", stroke="#475569", sw=1.4, rx=6)
    text(653, 59, "WC", size=9.5, weight="800", fill="#334155")
    rect(616, 152, 92, 118, fill="#e0f2fe", stroke="#0284c7", sw=1.4, dash="4,3")
    text(662, 215, "Dusj 90×120", size=9.5, weight="700", fill="#0369a1")
    text(755, 270, "Bad 1.etg", size=13, weight="800", fill="#1e3a8a")
    text(755, 287, "9,1 m² (UENDRET!)", size=10.5, weight="700", fill="#1d4ed8")
    text(537, 84, "WC 1,4 m²", size=10.5, weight="800", fill="#0369a1")
    text(537, 98, "(UENDRET)", size=8.5, weight="700", fill="#0284c7")

    # Stair 1F
    for sy in range(45, 250, 24):
        line(28, sy, 130, sy, stroke="#64748b", sw=1.2)
        line(142, sy, 246, sy, stroke="#64748b", sw=1.2)
    text(136, 148, "Trapp 4,8 m²", size=11, weight="800", fill="#334155")
    text(365, 265, "Privat Hall", size=13, weight="800", fill="#1e293b")
    text(365, 283, "9,3 m²", size=11, weight="700", fill="#475569")
    text(660, 428, "Sov / Kontor 13,0 m²", size=12, weight="800", fill="#854d0e")
    text(210, 466, "← Stue 27,5 m²", size=11.5, weight="800", fill="#92400e")

    # Double French glass door (140 cm) at Y=435 + GREEN SIGHTLINE ARROW N -> S!
    rect(316, 433, 139, 18, fill="#dcfce7", stroke="#059669", sw=2.0)
    text(385, 425, "Dobbel glassdør 140 cm", size=10, weight="800", fill="#047857")
    line(412, -260, 412, 488, stroke="#16a34a", sw=3.2, dash="10,6")
    p_s = p(412, 495)
    els.append(f'<polygon points="{p_s[0]:.1f},{p_s[1]:.1f} {p_s[0]-7:.1f},{p_s[1]-13:.1f} {p_s[0]+7:.1f},{p_s[1]-13:.1f}" fill="#16a34a"/>')
    px_sl, py_sl = p(412, 180)
    els.append(f'<rect x="{px_sl-68:.1f}" y="{py_sl-12:.1f}" width="136" height="22" rx="5" fill="#dcfce7" stroke="#16a34a" stroke-width="1.4"/>')
    text(412, 184, "Siktlinje 14,6 m → Sør!", size=10.5, weight="800", fill="#15803d")

    # Dimensions Panel 1
    dim_h(271, 526, -345, "2,55 m Portal/Sluse", "#0369a1")
    dim_h(526, 866, -345, "3,40 m Groventré/Kjeller", "#047857")
    dim_v(242, -310, 0, "3,10 m (+1,00 m)", "#dc2626", offset_x=-14)
    dim_v(888, -205, 0, "2,05 m", "#047857", offset_x=16)

    # =========================================================================
    # PANEL 2: KJELLER NORD (U. ETG) — L-FORMET KJELLER + BH1? BESKYTTET!
    # =========================================================================
    p, rect, line, text, circle, dim_h, dim_v, door_h, door_v, win_h, win_v = make_tf(1238, 195)

    for gx in range(0, 1050, 100):
        line(gx, -350, gx, 495, stroke="#f1f5f9", sw=1.0)
    for gy in range(-300, 500, 100):
        line(-30, gy, 1060, gy, stroke="#f1f5f9", sw=1.0)

    # 1) Main 1947 basement north half (8,50 m wide, FX0=8..858, Y=8..480)
    rect(8, 8, 850, 472, fill="#475569", stroke="#0f172a", sw=2.6)
    rect(47, 47, 773, 433, fill="#f8fafc", stroke="none")
    # Basement north room fills (exact laser coords)
    rect(47, 47, 396, 373, fill="#fffbeb", opacity=0.92)     # U.02 / U.12 Gang & Trapp
    rect(461, 47, 205, 411, fill="#fefce8", opacity=0.92)    # U.03 Kjøkken (205 cm)
    rect(681, 47, 139, 411, fill="#e0f2fe", opacity=0.88)    # U.04 Bad (138 cm)
    # Concrete interior walls
    rect(443, 47, 18, 411, fill="#475569", stroke="#0f172a", sw=1.4)
    rect(666, 47, 15, 411, fill="#0284c7", stroke="#0f172a", sw=1.5)  # 15 cm Leca
    rect(47, 420, 396, 13, fill="#475569", stroke="#0f172a", sw=1.2)
    rect(47, 433, 372, 47, fill="#e0f2fe", opacity=0.72)     # U.11 Teknisk nordkant

    # 2) NEW L-SHAPED BASEMENT UNDER NORTH EXTENSION!
    #    - Full basement under EAST (X=526..866, Y=-310..8) -> Stair + Sykkelbod/Sportsbod (~5,5 m2)
    #    - Basement under WEST-SOUTH (X=271..526, Y=-155..8) -> U.01 Arbeidsklær-Groventré (~4,2 m2) connecting to M10 door!
    #    - OPEN PILLAR ZONE in NW (X=271..526, Y=-310..-155) -> ZERO deep digging, PROTECTS BH1? & Beech root zone!
    # Open pillar portal footprint (dashed)
    rect(271, -310, 255, 155, fill="#f1f5f9", stroke="#64748b", sw=1.8, dash="7,4")
    rect(277, -304, 18, 18, fill="#ffffff", stroke="#0f172a", sw=2.0)
    # BH1? borehole marker safely under open pillar portal!
    circle(335, -252, 20, fill="#fee2e2", stroke="#dc2626", sw=2.2, dash="5,3")
    circle(335, -252, 6, fill="#dc2626", stroke="#ffffff", sw=1.5)
    text(398, -288, "ÅPEN PORTAL PÅ PILARER", size=10.5, weight="800", fill="#475569")
    text(422, -250, "BH1? (2018)", size=10.5, weight="900", fill="#dc2626")
    text(398, -190, "Inspeksjonsluke i dekke", size=9.5, weight="700", fill="#991b1b")
    text(398, -173, "0 dyp graving mot NV-fjell/bøk!", size=9.5, weight="700", fill="#047857")

    # L-shaped 30 cm insulated basement shell
    # Outer polygon of L-shaped basement:
    pts_l = [p(271, -155), p(526, -155), p(526, -310), p(866, -310), p(866, 8), p(271, 8)]
    els.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts_l)}" fill="#475569" stroke="#0f172a" stroke-width="2.6" stroke-linejoin="miter"/>')
    # Inner L-shaped warm basement cavity (30 cm walls):
    pts_in = [p(301, -125), p(556, -125), p(556, -280), p(836, -280), p(836, 8), p(301, 8)]
    els.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts_in)}" fill="#ecfdf5" stroke="#334155" stroke-width="1.5"/>')

    # Zone fills inside new basement
    rect(556, -280, 280, 82, fill="#e2e8f0", opacity=0.90)   # Stair well north
    rect(556, -198, 280, 206, fill="#fefce8", opacity=0.90)  # Sykkel- & Sportsbod (~5,5 m2)
    rect(301, -125, 255, 133, fill="#d1fae5", opacity=0.85)  # U.01 Arbeidsklær-groventré (~4,2 m2)
    line(556, -198, 836, -198, stroke="#475569", sw=2.0)

    # 8 steps down (Ø -> V) along north wall (Y=-280..-198)
    for i in range(9):
        sx = 562 + i * 26
        line(sx, -280, sx, -198, stroke="#475569", sw=1.4)
    line(765, -239, 578, -239, stroke="#0f172a", sw=2.0)
    p_tip2 = p(572, -239)
    els.append(f'<polygon points="{p_tip2[0]:.1f},{p_tip2[1]:.1f} {p_tip2[0]+10:.1f},{p_tip2[1]-5:.1f} {p_tip2[0]+10:.1f},{p_tip2[1]+5:.1f}" fill="#0f172a"/>')
    text(672, -252, "8 trinn ned (Ø→V)", size=10, weight="800", fill="#1e293b")
    # Clean open walk-through from foot of stairs (X=556..636, Y=-198) south into Sykkelbod & west into U.01!
    rect(556, -200, 82, 6, fill="#ecfdf5", stroke="none")
    line(588, -238, 588, -80, stroke="#059669", sw=2.2, dash="6,4")
    line(588, -80, 505, -80, stroke="#059669", sw=2.2, dash="6,4")
    p_u1 = p(498, -80)
    els.append(f'<polygon points="{p_u1[0]:.1f},{p_u1[1]:.1f} {p_u1[0]+9:.1f},{p_u1[1]-4.5:.1f} {p_u1[0]+9:.1f},{p_u1[1]+4.5:.1f}" fill="#059669"/>')
    text(708, -112, "SYKKEL- & SPORTSBOD", size=12, weight="800", fill="#854d0e")
    text(708, -94, "~5,5 m² (under barne-groventré)", size=10, weight="700", fill="#a16207")
    text(708, -76, "Sykler, ski, dekk, arbeidsbenk", size=9.5, weight="600", fill="#713f12")

    # U.01 Arbeidsklær-Groventré
    rect(310, -118, 175, 38, fill="#ffffff", stroke="#059669", sw=1.4, rx=3)
    text(397, -95, "Arbeidsklær / Støvler", size=9.5, weight="800", fill="#047857")
    text(428, -42, "U.01 GROVENTRÉ", size=12, weight="900", fill="#065f46")
    text(428, -25, "~4,2 m² (arbeidsklær)", size=10, weight="800", fill="#047857")

    # M10 door into U.02 Gang (X=330..420, Y=8..47)
    door_h(330, 27, 90, "down_right", wall_t=42)
    text(375, 134, "M10 dør → U.02 Gang", size=10.5, weight="800", fill="#047857")

    # Sunken exterior east stairwell (flush Y=-310!)
    rect(866, -310, 124, 125, fill="#cbd5e1", stroke="#334155", sw=2.0)
    rect(990, -310, 75, 125, fill="#f1f5f9", stroke="#475569", sw=1.8)
    line(1015, -310, 1015, -185, stroke="#64748b", sw=1.3)
    line(1040, -310, 1040, -185, stroke="#64748b", sw=1.3)
    door_v(852, -200, 90, "right_up", wall_t=32)
    text(945, -264, "Repos -0,54 m", size=9.5, weight="800", fill="#0f172a")
    text(945, -248, "0 cm ut i nord!", size=8.8, weight="700", fill="#0369a1")

    # Interior basement stair & rooms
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

    # Old 2,10 m reference line
    line(255, -210, 885, -210, stroke="#dc2626", sw=2.0, dash="8,5")
    text(192, -206, "Gl. 2,10 m →", size=10, weight="800", fill="#dc2626", anchor="end")

    # Dimensions Panel 2
    dim_h(271, 526, -345, "2,55 m (NV på pilarer)", "#64748b")
    dim_h(526, 866, -345, "3,40 m full kjeller", "#047857")
    dim_v(242, -155, 8, "1,63 m kjeller", "#047857", offset_x=-14)
    dim_v(888, -310, 8, "3,18 m", "#dc2626", offset_x=16)

    # Bottom summary strip across full width (clean 2-line wrap!)
    els.append(f'<rect x="36" y="1264" width="{W-72}" height="114" rx="10" fill="#0f172a"/>')
    cards = [
        ("1. BARNE-GROVENTRÉ (1. ETG)", "~5,8 m² varm & trinnfri fra portal • skyvedør til sluse", "Utslagsvask, tørkeskap, benk & sluk rett fra Bad 1F", "#10b981", 56),
        ("2. HOVEDINNGANG & SIKTLINJE", "Utvidet ~4,8 m² lys, ryddig hovedsluse", "Ubrutt 14,6 m siktlinje rett ut på sør-plattingen!", "#38bdf8", 636),
        ("3. KJELLER U.01 & BH1?-VERN", "~4,2 m² arbeidsklær + ~5,5 m² sykkel-/sportsbod", "NV-portal på pilarer beskytter BH1?, fjell & bøketre!", "#f59e0b", 1216),
        ("4. TAK, %BYA & PRISESTIMAT", "Uendret 5,11 m møne • +4–5 m² ekstra kott i 2. etg", "+5,95 m² BYA (5,7 % tot.) • ca. +100–140 k brutto", "#c084fc", 1796),
    ]
    for head, sub1, sub2, col, cx in cards:
        els.append(f'<rect x="{cx}" y="1278" width="550" height="86" rx="8" fill="#1e293b" stroke="{col}" stroke-width="1.6"/>')
        els.append(f'<text x="{cx+14}" y="1302" font-size="13.5" font-weight="800" fill="{col}">{esc(head)}</text>')
        els.append(f'<text x="{cx+14}" y="1325" font-size="12" font-weight="600" fill="#e2e8f0">{esc(sub1)}</text>')
        els.append(f'<text x="{cx+14}" y="1346" font-size="12" font-weight="600" fill="#cbd5e1">{esc(sub2)}</text>')

    svg_path = os.path.join(OUT_DIR, "studie_nord_groventre_1etg_kjeller.svg")
    png_path = os.path.join(OUT_DIR, "studie_nord_groventre_1etg_kjeller.png")
    svg = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'font-family="DejaVu Sans, Arial, sans-serif">\n'
        + "\n".join(els)
        + "\n</svg>\n"
    )
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    render_png(svg_path, png_path, W)
    print("WROTE:", png_path)


# =============================================================================
# TEGNING 2: SKALERT UTEPLASS / PIAZZA / GARASJE-GAP (KALIBRERT VESTFOLDKART)
# =============================================================================
def build_uteplass_studie():
    # Exact calibration from generate_innkjoring_modell.py
    BASE_PPM = 23.62205
    ANG = 17.9
    RAD = math.radians(ANG)
    C, S = math.cos(RAD), math.sin(RAD)
    HCX, HCY = 883.39, 976.00
    RCX = HCX * C - HCY * S
    RCY = HCX * S + HCY * C

    CROP_X0, CROP_Y0 = 140, 55
    CROP_X1, CROP_Y1 = 1360, 1275
    CROP_W = CROP_X1 - CROP_X0
    W, H = 2280, 1440
    MAP_OX, MAP_OY = 36, 114
    MAP_W, MAP_H = 1280, 1280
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

    def draw_dim(els, p1_m, p2_m, label, color="#dc2626", offset_px=(0, -14)):
        x1, y1 = hpt(*p1_m)
        x2, y2 = hpt(*p2_m)
        mx, my = (x1 + x2) / 2.0 + offset_px[0], (y1 + y2) / 2.0 + offset_px[1]
        els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="2.6" stroke-dasharray="7,4"/>')
        els.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="4.2" fill="{color}"/>')
        els.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.2" fill="{color}"/>')
        bw = max(70, len(label) * 8.2 + 16)
        els.append(f'<rect x="{mx-bw/2:.1f}" y="{my-13:.1f}" width="{bw:.1f}" height="22" rx="5" fill="#ffffff" fill-opacity="0.94" stroke="{color}" stroke-width="1.3"/>')
        els.append(f'<text x="{mx:.1f}" y="{my+3:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="{color}">{esc(label)}</text>')

    def draw_car(els, cx, cy, length=4.6, width=1.82, angle_deg=0.0, fill="#0f766e", label=None):
        a = math.radians(angle_deg)
        ca, sa = math.cos(a), math.sin(a)
        def loc(u, v):
            return hpt(cx + u * ca - v * sa, cy + u * sa + v * ca)
        hl, hw = length / 2.0, width / 2.0
        body = [loc(-hl, -hw), loc(hl, -hw), loc(hl, hw), loc(-hl, hw)]
        els.append(f'<polygon points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in body)}" fill="{fill}" fill-opacity="0.80" stroke="#ffffff" stroke-width="1.8"/>')
        if label:
            pc = hpt(cx, cy)
            els.append(f'<text x="{pc[0]:.1f}" y="{pc[1]+4:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">{esc(label)}</text>')

    # Crop & base64-encode calibrated Vestfoldkart background (keep map contours crisp!)
    im = Image.open(BASE_PNG).crop((CROP_X0, CROP_Y0, CROP_X1, CROP_Y1)).convert("RGBA")
    white = Image.new("RGBA", im.size, (255, 255, 255, 42))
    im = Image.alpha_composite(im, white)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")

    els = []
    els.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f8fafc"/>')
    els.append(f'<rect x="0" y="0" width="{W}" height="92" fill="#0f172a"/>')
    els.append(
        '<text x="40" y="40" font-size="27" font-weight="800" fill="#ffffff">'
        'M6 — UTEPLASS &amp; PIAZZA MED 3,10 m NORD-TILBYGG (+1,00 m BARNE-GROVENTRÉ)</text>'
    )
    els.append(
        '<text x="40" y="70" font-size="15.5" font-weight="500" fill="#94a3b8">'
        'Kalibrert 1:200 Vestfoldkart • Fremtidig 7×10 garasje flyttes +1,0 m nord (10,5 m til vei!) → full 4,1 m henger-lomme, R=6 m bøketre og BH1? bevares 100 %!</text>'
    )

    # Map panel
    els.append(f'<clipPath id="mapClip"><rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="10"/></clipPath>')
    els.append(f'<rect x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
    els.append('<g clip-path="url(#mapClip)">')
    els.append(f'<image x="{MAP_OX}" y="{MAP_OY}" width="{MAP_W}" height="{MAP_H}" href="data:image/png;base64,{b64}"/>')

    # Road label at top
    pr = hpt(-2.5, -36.5)
    els.append(f'<text x="{pr[0]:.1f}" y="{pr[1]:.1f}" text-anchor="middle" font-size="14" font-weight="900" fill="#334155">MYRTEVEIEN (4,75 m asfalt)</text>')

    # East delivery trumpet + clean clockwise driveway + piazza
    east_trumpet = [(1.6, -31.5), (2.4, -33.2), (4.2, -34.2), (6.8, -34.9), (1.4, -35.3)]
    els.append(f'<polygon points="{poly_pts(east_trumpet)}" fill="#fed7aa" fill-opacity="0.68" stroke="#ea580c" stroke-width="2.2" stroke-dasharray="6,4"/>')

    driveway_poly = [
        (-7.5, -33.8), (-4.6, -31.5), (1.6, -31.5), (2.4, -28.0),
        (4.8, -24.5), (10.0, -23.0), (10.0, -13.0), (9.5, -13.0), (9.5, -9.2),
        (4.33, -9.2), (4.33, -10.8), (-2.2, -10.8), (-2.5, -14.8), (-4.8, -19.2),
        (-5.8, -24.0), (-5.2, -31.5),
    ]
    els.append(f'<polygon points="{poly_pts(driveway_poly)}" fill="#e2e8f0" fill-opacity="0.72" stroke="#475569" stroke-width="2.2"/>')

    # Italian Piazza / Portrom (~6,6 x 11,0 m!)
    piazza_poly = [(-2.3, -21.8), (4.33, -21.8), (4.33, -10.8), (-2.3, -10.8)]
    els.append(f'<polygon points="{poly_pts(piazza_poly)}" fill="#fef3c7" fill-opacity="0.60" stroke="#d97706" stroke-width="2.2" stroke-dasharray="7,4"/>')
    pp = hpt(0.2, -15.8)
    els.append(f'<rect x="{pp[0]-104:.1f}" y="{pp[1]-20:.1f}" width="208" height="38" rx="6" fill="#fffbeb" fill-opacity="0.93" stroke="#d97706" stroke-width="1.2"/>')
    els.append(f'<text x="{pp[0]:.1f}" y="{pp[1]-3:.1f}" text-anchor="middle" font-size="13" font-weight="900" fill="#92400e">ITALIENSK PIAZZA</text>')
    els.append(f'<text x="{pp[0]:.1f}" y="{pp[1]+12:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">~6,6 × 11,0 m portrom</text>')

    # 4,1 m trailer backing pocket (y=-13.0..-9.2!)
    pocket_poly = [(4.33, -13.0), (9.5, -13.0), (9.5, -9.2), (4.33, -9.2)]
    els.append(f'<polygon points="{poly_pts(pocket_poly)}" fill="#f3e8ff" fill-opacity="0.72" stroke="#7c3aed" stroke-width="2.0" stroke-dasharray="6,4"/>')
    pk = hpt(7.2, -11.1)
    els.append(f'<text x="{pk[0]:.1f}" y="{pk[1]-3:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#6d28d9">5+5 m Henger-lomme</text>')
    els.append(f'<text x="{pk[0]:.1f}" y="{pk[1]+12:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#7c3aed">(slakt planert grus/gress)</text>')

    # Beech tree (old cherished bøk at (-8.3, -10.0), R=6.0 m root zone!)
    tb = hpt(-8.3, -10.0)
    els.append(f'<circle cx="{tb[0]:.1f}" cy="{tb[1]:.1f}" r="{6.0*PPM:.1f}" fill="#bbf7d0" fill-opacity="0.34" stroke="#15803d" stroke-width="2.6" stroke-dasharray="8,5"/>')
    els.append(f'<circle cx="{tb[0]:.1f}" cy="{tb[1]:.1f}" r="{2.4*PPM:.1f}" fill="#4ade80" fill-opacity="0.58" stroke="#166534" stroke-width="2.0"/>')
    els.append(f'<text x="{tb[0]:.1f}" y="{tb[1]+2:.1f}" text-anchor="middle" font-size="13" font-weight="900" fill="#14532d">BØK (VERNES)</text>')
    els.append(f'<text x="{tb[0]:.1f}" y="{tb[1]+18:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#166534">R=6,0 m gravefri</text>')

    # Existing garage G1 (dashed grey — removed later)
    els.append(f'<polygon points="{poly_pts(rect_m(-10.8, -22.2, -6.2, -16.8))}" fill="#94a3b8" fill-opacity="0.32" stroke="#64748b" stroke-width="2.0" stroke-dasharray="6,4"/>')
    pg1 = hpt(-8.5, -19.5)
    els.append(f'<text x="{pg1[0]:.1f}" y="{pg1[1]+4:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#475569">Gl. garasje (rives)</text>')

    # Future 7x10 m garage shifted +1.0 m NORTH (y=-23.0..-13.0, x=+4.33..+11.33)!
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -22.0, 11.33, -12.0))}" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4,4"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -23.0, 11.33, -13.0))}" fill="#dbeafe" fill-opacity="0.72" stroke="#1d4ed8" stroke-width="3.0"/>')
    draw_car(els, 7.2, -19.7, angle_deg=0, fill="#0f766e", label="B1")
    draw_car(els, 7.2, -16.3, angle_deg=0, fill="#0f766e", label="B2")
    # Garage label pill cleanly ABOVE the garage footprint (zero overlap with B1/B2/BH2/dim!)
    pg_lbl = hpt(5.5, -25.4)
    els.append(f'<rect x="{pg_lbl[0]-135:.1f}" y="{pg_lbl[1]-20:.1f}" width="270" height="40" rx="6" fill="#eff6ff" fill-opacity="0.96" stroke="#1d4ed8" stroke-width="1.6"/>')
    els.append(f'<text x="{pg_lbl[0]:.1f}" y="{pg_lbl[1]-3:.1f}" text-anchor="middle" font-size="13" font-weight="900" fill="#1e3a8a">FREMTIDIG GARASJE 7 × 10 m</text>')
    els.append(f'<text x="{pg_lbl[0]:.1f}" y="{pg_lbl[1]+13:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">Flyttet +1,0 m nord • 2 porter vest + NØ kjellerport</text>')

    # Main house (x=-4.33..+4.33, y=-5.83..+5.83)
    els.append(f'<polygon points="{poly_pts(rect_m(-4.33, -5.83, 4.33, 5.83))}" fill="#fde68a" fill-opacity="0.78" stroke="#0f172a" stroke-width="3.0"/>')
    ph = hpt(0.0, 0.2)
    els.append(f'<text x="{ph[0]:.1f}" y="{ph[1]:.1f}" text-anchor="middle" font-size="17" font-weight="900" fill="#0f172a">MYRTEVEIEN 6 (1947)</text>')

    # West wing
    els.append(f'<polygon points="{poly_pts(rect_m(-7.33, -2.38, -4.33, 2.39))}" fill="#fef08a" fill-opacity="0.78" stroke="#0f172a" stroke-width="2.4"/>')

    # OLD 2,10 m north extension dashed line (y=-7.93)
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -7.93, 4.33, -5.83))}" fill="none" stroke="#64748b" stroke-width="2.0" stroke-dasharray="5,4"/>')

    # NEW 3,10 m NORTH EXTENSION (x=-1.62..+4.33, y=-8.93..-5.83)
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -8.93, 0.93, -6.98))}" fill="#e0f2fe" fill-opacity="0.88" stroke="#0284c7" stroke-width="2.6"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(-1.62, -6.98, 0.93, -5.83))}" fill="#fed7aa" fill-opacity="0.92" stroke="#c2410c" stroke-width="2.6"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(0.93, -7.88, 4.33, -5.83))}" fill="#86efac" fill-opacity="0.92" stroke="#15803d" stroke-width="2.8"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(0.93, -8.93, 4.33, -7.88))}" fill="#cbd5e1" fill-opacity="0.92" stroke="#334155" stroke-width="2.4"/>')
    els.append(f'<polygon points="{poly_pts(rect_m(4.33, -8.93, 6.32, -7.68))}" fill="#fb923c" fill-opacity="0.78" stroke="#c2410c" stroke-width="2.2"/>')

    p_gr = hpt(2.63, -6.85)
    els.append(f'<text x="{p_gr[0]:.1f}" y="{p_gr[1]+4:.1f}" text-anchor="middle" font-size="11" font-weight="900" fill="#14532d">Groventré</text>')
    p_po = hpt(-0.35, -7.95)
    els.append(f'<text x="{p_po[0]:.1f}" y="{p_po[1]+4:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0369a1">Portal</text>')
    p_st = hpt(5.32, -8.30)
    els.append(f'<text x="{p_st[0]:.1f}" y="{p_st[1]+4:.1f}" text-anchor="middle" font-size="10" font-weight="800" fill="#7c2d12">Trapp</text>')

    # Boreholes BH1? & BH2? with clean non-overlapping leader callouts!
    pbh1 = hpt(-1.05, -8.25)
    els.append(f'<circle cx="{pbh1[0]:.1f}" cy="{pbh1[1]:.1f}" r="8" fill="#fee2e2" stroke="#dc2626" stroke-width="2.2"/>')
    els.append(f'<circle cx="{pbh1[0]:.1f}" cy="{pbh1[1]:.1f}" r="3.2" fill="#dc2626"/>')
    pbh1_txt = hpt(1.5, -11.5)
    els.append(f'<line x1="{pbh1[0]:.1f}" y1="{pbh1[1]:.1f}" x2="{pbh1_txt[0]:.1f}" y2="{pbh1_txt[1]+8:.1f}" stroke="#dc2626" stroke-width="1.6"/>')
    els.append(f'<rect x="{pbh1_txt[0]-88:.1f}" y="{pbh1_txt[1]-12:.1f}" width="176" height="20" rx="4" fill="#fef2f2" stroke="#dc2626" stroke-width="1.2"/>')
    els.append(f'<text x="{pbh1_txt[0]:.1f}" y="{pbh1_txt[1]+2:.1f}" text-anchor="middle" font-size="11" font-weight="900" fill="#dc2626">BH1? (fri under portal!)</text>')

    pbh2 = hpt(4.0, -18.8)
    els.append(f'<circle cx="{pbh2[0]:.1f}" cy="{pbh2[1]:.1f}" r="7.5" fill="#fee2e2" stroke="#dc2626" stroke-width="2.0"/>')
    els.append(f'<circle cx="{pbh2[0]:.1f}" cy="{pbh2[1]:.1f}" r="3" fill="#dc2626"/>')
    els.append(f'<rect x="{pbh2[0]-54:.1f}" y="{pbh2[1]-9:.1f}" width="42" height="18" rx="4" fill="#fef2f2" stroke="#dc2626" stroke-width="1.1"/>')
    els.append(f'<text x="{pbh2[0]-33:.1f}" y="{pbh2[1]+4:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#dc2626">BH2?</text>')

    # Lamppost marker on Myrteveien
    plp = hpt(4.5, -35.8)
    els.append(f'<circle cx="{plp[0]:.1f}" cy="{plp[1]:.1f}" r="7" fill="#f59e0b" stroke="#78350f" stroke-width="2.0"/>')
    els.append(f'<text x="{plp[0]+12:.1f}" y="{plp[1]+4:.1f}" font-size="11.5" font-weight="800" fill="#92400e">Lyktestolpe</text>')

    # Key dimension callouts in guaranteed clean whitespace!
    draw_dim(els, (10.2, -8.93), (10.2, -13.0), "4,07 m gap (uendret!)", "#7c3aed", offset_px=(92, 0))
    draw_dim(els, (12.2, -23.0), (12.2, -33.5), "10,5 m til Myrteveien", "#1d4ed8", offset_px=(96, 0))
    draw_dim(els, (-2.3, -12.6), (-1.62, -7.2), "2,5 m klar av R=6 m!", "#15803d", offset_px=(-122, -42))
    draw_dim(els, (-1.62, -5.83), (-1.62, -8.93), "3,10 m (+1,0 m)", "#dc2626", offset_px=(-90, 56))

    els.append('</g>')

    # Right info column
    RX = 1344
    RW = W - RX - 36
    els.append(f'<rect x="{RX}" y="{MAP_OY}" width="{RW}" height="{MAP_H}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')
    els.append(f'<rect x="{RX}" y="{MAP_OY}" width="{RW}" height="50" rx="12" fill="#1e293b"/>')
    els.append(f'<rect x="{RX}" y="{MAP_OY+32}" width="{RW}" height="18" fill="#1e293b"/>')
    els.append(f'<text x="{RX+22}" y="{MAP_OY+32}" font-size="18" font-weight="800" fill="#ffffff">KONSEKVENSANALYSE PÅ UTEPLASSEN (+1,00 m NORD)</text>')

    blocks = [
        (
            "1. Hva skjer med gårdsplass & italiensk piazza?",
            "#059669",
            [
                "• Nord-tilbygget stikker +1,00 m lenger nord (fra y=-7,93 til y=-8,93).",
                "• Ved å legge de 3 utetrinnene til kjelleren fra ØST (fluktende med",
                "  nordveggen y=-8,93!) stikker kjellertrappen 0 cm ekstra ut i tunet!",
                "• Piazza/portrom mellom bøk, portal og garasjeporter er fortsatt hele",
                "  ~6,6 × 11,0 m — føles faktisk enda lunere og mer innrammet!",
            ],
        ),
        (
            "2. Garasje 7×10 m & 5+5 m henger-ryggelomme",
            "#1d4ed8",
            [
                "• Fremtidig 7×10 garasje skyves enkelt +1,0 m nordover (y=-23..-13).",
                "• Avstand til Myrteveien blir fortsatt 10,5 m (over dobbelt av 5 m krav!).",
                "• Gapet mellom hus/trapp og garasjevegg forblir EKSAKT 4,07 m (~4,1 m),",
                "  så ryggelommen for 5+5 m bil+henger fungerer 100 % likt som før!",
            ],
        ),
        (
            "3. Bøketre (R=6,0 m) & borehull BH1? (2018)",
            "#dc2626",
            [
                "• NV-delen av portalen (2,55 × 1,55 m) bygges på PILARER (ingen kjeller).",
                "• Det holder all dyp graving >2,5 m klar av hele R=6,0 m bøke-rotsonen",
                "  OG unngår kjent fjell i NV-hjørnet (sparer betong og pigging!).",
                "• Borehull BH1? (hvis det ligger ved y≈-8,3) forblir 100 % tilgjengelig",
                "  via enkel inspeksjonsluke i det åpne portaldekket!",
            ],
        ),
        (
            "4. Hverdagsflyt: Gjester vs. Unger vs. Arbeidsklær",
            "#7c3aed",
            [
                "• GJESTER: Rett inn 1,5-hoveddøren → lys ~4,8 m² hovedsluse → 14,6 m",
                "  ubrutt siktlinje rett gjennom huset ut til sør-terrassen!",
                "• UNGENE: Tørrskodd under samme portaltak → trinnfri dør til høyre inn i",
                "  varm 5,8 m² Barne-Groventré (tørkeskap, benk, vask, sluk) → skyvedør!",
                "• MAGNUS: Rett inn øst-trapp → overbygd kjellernedgang → U.01",
                "  arbeidsklær-groventré (~4,2 m²) + ~5,5 m² sykkelbod → U.08 Verksted!",
            ],
        ),
        (
            "5. Byggesak, tak & budsjett (nøkternt anslag)",
            "#b45309",
            [
                "• Tak: Parallelt 32,7° saltak → uendret 5,11 m møne, 0 konflikt 2. etg.",
                "• Bonus i 2. etg: Kott/Loft Nord vokser med +4–5 m² lagringsplass!",
                "• %BYA øker kun +5,95 m² (5,5 % → 5,7 %) — fortsatt 0 dispensasjoner.",
                "• Merkostnad (med portal på pilarer): ca. +100 000 – 140 000 kr brutto.",
            ],
        ),
    ]

    cy = MAP_OY + 72
    for title, col, lines in blocks:
        bh = 44 + len(lines) * 24 + 14
        els.append(f'<rect x="{RX+20}" y="{cy}" width="{RW-40}" height="{bh}" rx="9" fill="#f8fafc" stroke="{col}" stroke-width="1.8"/>')
        els.append(f'<rect x="{RX+20}" y="{cy}" width="8" height="{bh}" rx="4" fill="{col}"/>')
        els.append(f'<text x="{RX+40}" y="{cy+28}" font-size="15.5" font-weight="800" fill="{col}">{esc(title)}</text>')
        ly = cy + 54
        for ln in lines:
            els.append(f'<text x="{RX+40}" y="{ly}" font-size="13.2" font-weight="600" fill="#1e293b">{esc(ln)}</text>')
            ly += 24
        cy += bh + 16

    svg_path = os.path.join(OUT_DIR, "studie_nord_groventre_uteplass.svg")
    png_path = os.path.join(OUT_DIR, "studie_nord_groventre_uteplass.png")
    svg = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'font-family="DejaVu Sans, Arial, sans-serif">\n'
        + "\n".join(els)
        + "\n</svg>\n"
    )
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    render_png(svg_path, png_path, W)
    print("WROTE:", png_path)


if __name__ == "__main__":
    build_plan_studie()
    build_uteplass_studie()
