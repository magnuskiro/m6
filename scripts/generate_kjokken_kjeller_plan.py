#!/usr/bin/env python3
"""Generate dedicated 1:25 architectural kitchen plan + North & East wall elevations
for the basement apartment kitchen U.03 (~8,4 m², 205 × 411 cm, ceiling height 223 cm)
in Myrteveien 6, matching exact laser-measured geometry and the 15 cm Leca wet wall
toward U.04 Bad.

Outputs:
  - assets/images/drawings/plan_kjokken_kjeller.{svg,png,pdf}
"""

import os
import subprocess

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def esc(t: str) -> str:
    return (
        str(t)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


class Draw:
    def __init__(self, ox=0.0, oy=0.0, scale=1.0):
        self.ox = ox
        self.oy = oy
        self.s = scale
        self.els = []

    def p(self, x, y):
        return self.ox + x * self.s, self.oy + y * self.s

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=1.5, dash=None, opacity=1.0, rx=0):
        px, py = self.p(x, y)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        rxa = f' rx="{rx}"' if rx else ""
        self.els.append(
            f'<rect x="{px:.1f}" y="{py:.1f}" width="{w * self.s:.1f}" height="{h * self.s:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}{op}{rxa}/>'
        )

    def line(self, x1, y1, x2, y2, stroke="#0f172a", sw=1.6, dash=None, opacity=1.0):
        px1, py1 = self.p(x1, y1)
        px2, py2 = self.p(x2, y2)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.els.append(
            f'<line x1="{px1:.1f}" y1="{py1:.1f}" x2="{px2:.1f}" y2="{py2:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}"{da}{op}/>'
        )

    def circle(self, cx, cy, r, fill="none", stroke="#0f172a", sw=1.5, dash=None):
        px, py = self.p(cx, cy)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.els.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r * self.s:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )

    def path(self, d_str, fill="none", stroke="#0f172a", sw=1.5, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.els.append(f'<path d="{d_str}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    def text(self, x, y, txt, size=13, weight="700", fill="#0f172a", anchor="middle", rotate=0):
        px, py = self.p(x, y)
        rot = f' transform="rotate({rotate} {px:.1f} {py:.1f})"' if rotate else ""
        self.els.append(
            f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{rot}>{esc(txt)}</text>'
        )

    def dim_h(self, x1, x2, y, label, color="#334155", bold=False, above=True):
        self.line(x1, y, x2, y, stroke=color, sw=1.4)
        self.line(x1, y - 6, x1, y + 6, stroke=color, sw=1.4)
        self.line(x2, y - 6, x2, y + 6, stroke=color, sw=1.4)
        ty = y - 8 if above else y + 15
        self.text((x1 + x2) / 2, ty, label, size=12.0 if bold else 11.0, weight="800" if bold else "700", fill=color)

    def dim_v(self, x, y1, y2, label, color="#334155", bold=False, left=True):
        self.line(x, y1, x, y2, stroke=color, sw=1.4)
        self.line(x - 6, y1, x + 6, y1, stroke=color, sw=1.4)
        self.line(x - 6, y2, x + 6, y2, stroke=color, sw=1.4)
        tx = x - 11 if left else x + 15
        self.text(tx, (y1 + y2) / 2, label, size=12.0 if bold else 11.0, weight="800" if bold else "700", fill=color, rotate=-90)


def draw_cabinet_doors(d: Draw, x, y, w, h, n_doors=2, drawers=0, fill="#e0f2fe", stroke="#0284c7"):
    d.rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.8)
    if drawers == 3:
        # 3 drawers: top shallow (20%) + 2 deep (40% + 40%)
        y1 = y + h * 0.22
        y2 = y + h * 0.61
        d.line(x + 2, y1, x + w - 2, y1, stroke=stroke, sw=1.2)
        d.line(x + 2, y2, x + w - 2, y2, stroke=stroke, sw=1.2)
        for hy in [y + h * 0.11, y1 + (y2 - y1) * 0.22, y2 + (y + h - y2) * 0.22]:
            d.line(x + w * 0.36, hy, x + w * 0.64, hy, stroke="#475569", sw=2.0)
    elif drawers == 2:
        d.line(x + 2, y + h * 0.5, x + w - 2, y + h * 0.5, stroke=stroke, sw=1.3)
        d.line(x + w * 0.38, y + h * 0.16, x + w * 0.62, y + h * 0.16, stroke="#475569", sw=2.0)
        d.line(x + w * 0.38, y + h * 0.66, x + w * 0.62, y + h * 0.66, stroke="#475569", sw=2.0)
    elif n_doors == 2:
        mid = x + w / 2.0
        d.line(mid, y + 2, mid, y + h - 2, stroke=stroke, sw=1.1, opacity=0.40)
        d.line(mid - 5, y + h - 18, mid - 5, y + h - 8, stroke="#475569", sw=2.0)
        d.line(mid + 5, y + h - 18, mid + 5, y + h - 8, stroke="#475569", sw=2.0)
    elif n_doors == 1:
        d.line(x + w - 8, y + h * 0.44, x + w - 8, y + h * 0.56, stroke="#475569", sw=2.0)


def build_plan_panel(d: Draw):
    """PANEL 1 (Left): 1:25 Basement Kitchen Plan U.03 — X = 0..205 cm, Y = 0..411 cm (~8,4 m²)."""
    W_K, H_K = 205.0, 411.0

    # Background room fill
    d.rect(0, 0, W_K, H_K, fill="#fffdf7", stroke="none")
    # Subtle 50 cm grid
    for gx in range(50, int(W_K), 50):
        d.line(gx, 0, gx, H_K, stroke="#e2e8f0", sw=0.8)
    for gy in range(50, int(H_K), 50):
        d.line(0, gy, W_K, gy, stroke="#e2e8f0", sw=0.8)

    # =========================================================================
    # WALLS (Exact laser-measured geometry!)
    # =========================================================================
    # North outer foundation wall (39 cm concrete -> drawn 24 cm thick for clean scale)
    d.rect(-18, -24, W_K + 33, 24, fill="#334155", stroke="#0f172a", sw=2.2)
    d.text(W_K / 2, -9, "Eksisterende betonggrunnmur nord (mot U.01 Kjellerentré)", size=9.2, weight="700", fill="#f8fafc")

    # West bearing wall (18 cm concrete toward U.02 Gang) with NY M9 door at Y = 283..369!
    d.rect(-18, 0, 18, 283, fill="#475569", stroke="#0f172a", sw=2.0)
    d.rect(-18, 369, 18, H_K - 369, fill="#475569", stroke="#0f172a", sw=2.0)
    # NY M9 door swinging east & south into U.03 (hinged at X=0, Y=369 -> opens along X=0..86 or hinged at Y=283?)
    # Matches plan_konsolidering_kjeller: v_up_right hinged at Y=369 swinging up-right into U.03!
    d.rect(-18, 283, 18, 86, fill="#ffffff", stroke="#64748b", sw=1.0)
    d.line(0, 369, 86, 369, stroke="#0369a1", sw=2.4)
    p_d1 = d.p(0, 283)
    p_d2 = d.p(86, 369)
    r_d = 86 * d.s
    d.path(f"M {p_d1[0]:.1f} {p_d1[1]:.1f} A {r_d:.1f} {r_d:.1f} 0 0 1 {p_d2[0]:.1f} {p_d2[1]:.1f}",
           stroke="#0284c7", sw=1.4, dash="5,4")
    d.text(44, 344, "NY M9 dør", size=9.0, weight="800", fill="#0369a1")
    d.text(44, 357, "(fra U.02 Gang)", size=7.8, weight="600", fill="#0369a1")

    # East wall: NEW 15 cm Leca wet wall (Januar murer-runde) toward U.04 Bad, M9×20 door at Y = 311..397!
    d.rect(W_K, 0, 15, 311, fill="#dc2626", stroke="#7f1d1d", sw=2.0)
    d.rect(W_K, 397, 15, H_K - 397, fill="#dc2626", stroke="#7f1d1d", sw=2.0)
    d.text(W_K + 7.5, 165, "NY 15 cm Leca våtvegg (mot U.04 Bad)", size=8.4, weight="800", fill="#ffffff", rotate=-90)

    # S3 4" Soil + KV/VV vertical shaft in NE corner inside the 15 cm Leca wall!
    d.rect(W_K - 2, 0, 19, 20, fill="#0284c7", stroke="#ffffff", sw=1.8, rx=2)
    d.text(W_K + 7.5, 13, "S3", size=8.5, weight="900", fill="#ffffff")

    # M9×20 door into U.04 Bad (Y = 311..397, swings EAST into U.04 Bad -> zero swing in kitchen!)
    d.rect(W_K, 311, 15, 86, fill="#ffffff", stroke="#64748b", sw=1.0)
    d.line(W_K + 15, 397, W_K + 95, 397, stroke="#0369a1", sw=2.2)
    pb1 = d.p(W_K + 15, 311)
    pb2 = d.p(W_K + 95, 397)
    rb = 82 * d.s
    d.path(f"M {pb1[0]:.1f} {pb1[1]:.1f} A {rb:.1f} {rb:.1f} 0 0 1 {pb2[0]:.1f} {pb2[1]:.1f}",
           stroke="#0284c7", sw=1.3, dash="5,4")
    d.text(W_K + 56, 355, "M9 → U.04 Bad", size=8.6, weight="800", fill="#0369a1")
    d.text(W_K + 56, 369, "(slår inn i bad)", size=7.6, weight="600", fill="#64748b")

    # South opening (Y = 411): WIDE OPEN under steel beam into U.05 Stue!
    d.line(0, H_K, W_K, H_K, stroke="#0284c7", sw=2.6, dash="9,6")
    d.text(W_K / 2, H_K + 20, "↓ ÅPEN UNDER STÅLDRAGER INN I U.05 STUE (~9,0 m² → ~18 m² samlet!) ↓", size=9.6, weight="800", fill="#0369a1")

    # =========================================================================
    # 1. NORTH WALL CABINETS (Y = 0..60 cm, X = 0..205 cm)
    # =========================================================================
    # 0..3: 3 cm filler west
    d.rect(0, 0, 3, 60, fill="#e2e8f0", stroke="#64748b", sw=1.0)

    # 3..63: 60 cm Kjøl/Frys høyskap (208 cm tall)
    d.rect(3, 0, 60, 60, fill="#dcfce7", stroke="#047857", sw=2.0)
    d.text(33, 24, "60 KJØL /", size=9.8, weight="800", fill="#065f46")
    d.text(33, 37, "FRYS", size=9.8, weight="800", fill="#065f46")
    d.text(33, 51, "Høyskap 208", size=7.8, weight="600", fill="#059669")
    d.line(3, 60, 3, 118, stroke="#059669", sw=1.1, dash="4,3")

    # 63..123: 60 cm Induksjon + Stekeovn
    d.rect(63, 0, 60, 60, fill="#1e293b", stroke="#0f172a", sw=2.2)
    for bx, by in [(79, 18), (107, 18), (79, 42), (107, 42)]:
        d.circle(bx, by, 8.2, fill="none", stroke="#94a3b8", sw=1.3)
    d.text(93, 74, "60 Komfyr/Ovn", size=8.8, weight="800", fill="#0f172a")

    # 123..145: 22 cm zone between stove and east bench -> 15 cm open tray/bottle bay OR 20 cm narrow pull-out (with 2 cm clearance) -> 15 cm åpen brett/olje + 7 cm hjørneforing!
    d.rect(123, 0, 15, 60, fill="#fef3c7", stroke="#d97706", sw=1.5)
    d.text(130.5, 30, "15 brett", size=7.4, weight="800", fill="#92400e", rotate=-90)
    d.rect(138, 0, 7, 60, fill="#e2e8f0", stroke="#64748b", sw=1.0)

    # =========================================================================
    # 2. EAST WALL CABINETS ALONG 15 cm LECA WET WALL (X = 145..205, Y = 0..311 cm!)
    # =========================================================================
    # Y = 0..128: UNIFIED 128×68 Corner cabinet (60 blinddel Y=0..60 + 8 foring Y=60..68 + 60 dør Y=68..128)
    d.rect(145, 0, 60, 128, fill="#fef3c7", stroke="#d97706", sw=2.0, dash="6,3")
    d.line(145, 60, 205, 60, stroke="#b45309", sw=1.2, dash="4,3")
    d.line(145, 68, 205, 68, stroke="#d97706", sw=1.3)
    d.circle(175, 30, 17, fill="none", stroke="#d97706", sw=1.2, dash="3,2")
    d.text(175, 27, "Hjørne", size=8.6, weight="800", fill="#92400e")
    d.text(175, 39, "blinddel", size=7.6, weight="700", fill="#b45309")
    d.text(175, 51, "(kaffehjørne)", size=6.8, weight="600", fill="#64748b")
    d.text(187, 92, "128×68", size=8.6, weight="800", fill="#92400e")
    d.text(187, 105, "60 dør", size=8.0, weight="700", fill="#b45309")
    d.text(187, 118, "(karusell)", size=7.0, weight="600", fill="#b45309")

    # Y = 128..188: 60 cm Vaskeskap + kum + kildesortering (rett på S3/soil i Leca-veggen!)
    d.rect(145, 128, 60, 60, fill="#e0f2fe", stroke="#0284c7", sw=2.2)
    d.rect(153, 136, 42, 44, fill="#ffffff", stroke="#0284c7", sw=1.6, rx=4)
    d.circle(190, 158, 3.8, fill="#0284c7", stroke="#ffffff", sw=1.0)
    d.text(132, 158, "60 VASK (rett på S3/soil!)", size=8.4, weight="800", fill="#0369a1", rotate=-90)
    # Blue plumbing arrow directly into Leca wet wall
    d.line(195, 158, 212, 158, stroke="#0284c7", sw=2.2)

    # Y = 188..248: 60 cm Full-size integrert oppvaskmaskin
    d.rect(145, 188, 60, 60, fill="#dcfce7", stroke="#047857", sw=2.0)
    d.text(187, 213, "60 OPPV.", size=8.4, weight="800", fill="#065f46")
    d.text(187, 227, "(full-size)", size=7.2, weight="600", fill="#059669")
    # Open dishwasher flap dashed
    d.rect(87, 190, 58, 56, fill="#dcfce7", stroke="#059669", sw=1.0, dash="4,3", opacity=0.25)
    d.text(116, 221, "Dør åpen", size=7.5, weight="700", fill="#047857")

    # Y = 248..308: 60 cm Skuffeskap (3 skuffer — bestikk, redskaper & tørrvarer) + 3 cm foring Y=308..311
    d.rect(145, 248, 60, 60, fill="#e0f2fe", stroke="#0284c7", sw=2.0)
    d.text(187, 273, "60 SKUFF", size=8.4, weight="800", fill="#0369a1")
    d.text(187, 287, "(3 skuffer)", size=7.2, weight="600", fill="#0284c7")
    d.rect(145, 308, 60, 3, fill="#e2e8f0", stroke="#64748b", sw=0.9)

    # OVERHEAD DASHED UPPER CABINETS (35 cm deep + 68×68 NE corner wall cabinet!):
    # North: 60 Vifte (63..123) + 14 åpen krydderhylle (123..137) + 68×68 Hjørneoverskap (X=137..205, Y=0..68)!
    d.rect(63, 0, 60, 35, fill="none", stroke="#0284c7", sw=1.8, dash="6,4")
    d.rect(123, 0, 14, 35, fill="none", stroke="#d97706", sw=1.5, dash="4,3")
    # Diagonal 68×68 corner upper cabinet footprint in NE corner (exact L/chamfer polygon!)
    c_pts = [(137, 0), (205, 0), (205, 68), (170, 68), (137, 35)]
    c_path = "M " + " L ".join(f"{d.p(px, py)[0]:.1f} {d.p(px, py)[1]:.1f}" for px, py in c_pts) + " Z"
    d.path(c_path, fill="none", stroke="#0284c7", sw=2.1, dash="6,3")
    d.text(93, -34, "60 Vifte", size=9.0, weight="800", fill="#0284c7")
    d.text(171, -34, "68×68 Hjørne*", size=9.0, weight="800", fill="#0284c7")
    # East: 4 × 60 cm upper cabinets (Y = 68..128, 128..188, 188..248, 248..308) — 100 % aligned over base doors!
    for oy1, oh in [(68, 60), (128, 60), (188, 60), (248, 60)]:
        d.rect(170, oy1, 35, oh, fill="none", stroke="#0284c7", sw=1.8, dash="6,4")
    d.text(234, 178, "↑ Overskap øst: 68×68 Hjørne + 4×60 (100 % linjert!)", size=8.6, weight="800", fill="#0284c7", rotate=-90)

    # =========================================================================
    # 3. DINING TABLE ALONG WEST WALL (X = 0..56, Y = 118..228 -> 110×56 cm for 2–3 pers!)
    # =========================================================================
    d.rect(2, 122, 54, 110, fill="#ffffff", stroke="#b45309", sw=1.8, rx=5)
    d.text(29, 177, "Spisebord 110×55", size=8.6, weight="800", fill="#92400e", rotate=-90)
    # 2 chairs on east side of table
    for chy in [142, 192]:
        d.rect(58, chy, 18, 30, fill="#fef3c7", stroke="#b45309", sw=1.2, rx=3)
    d.text(46, 254, "48 cm klaring til dør!", size=7.8, weight="700", fill="#059669")

    # Work triangle: Kjøl (33, 64) -> Komfyr (93, 64) -> Vask (141, 158)
    p1 = d.p(33, 64)
    p2 = d.p(93, 64)
    p3 = d.p(141, 158)
    d.path(f"M {p1[0]:.1f} {p1[1]:.1f} L {p2[0]:.1f} {p2[1]:.1f} L {p3[0]:.1f} {p3[1]:.1f} Z",
           fill="none", stroke="#f59e0b", sw=1.6, dash="6,4")
    d.text(78, 102, "Trekant ~3,4 m", size=8.4, weight="800", fill="#b45309")

    # Clear floor dimensions (zero clash with door swing & sink label!)
    d.dim_h(0, 145, 272, "145 cm fri foran benk!", color="#059669", bold=True, above=True)
    d.dim_h(56, 122, 176, "89 cm fri", color="#059669", bold=False, above=True)

    # Outer room dimensions
    d.dim_h(0, W_K, -56, "205 cm innvendig bredde (100 % parallell)", color="#0f172a", bold=True, above=True)
    d.dim_v(-42, 0, H_K, "411 cm innvendig lengde (U.03 → åpen U.05)", color="#0f172a", bold=True, left=True)


def build_north_elevation(d: Draw):
    """PANEL 2 (Top-Right): 1:25 North Wall Elevation (205 cm wide × 213 cm finished basement ceiling height)."""
    W_K, H_CEIL = 205.0, 213.0
    d.rect(0, 0, W_K, H_CEIL, fill="#ffffff", stroke="#0f172a", sw=2.2)

    # Finished basement ceiling height after floor build-up = 213 cm!
    # Standard IKEA METOD 208 cm tall cabinet (200 skrog + 8 sokkel) -> ONLY 5 cm slim ceiling filler (Z = 208..213)!
    # Bench height Z = 91 cm (8 sokkel + 80 skrog + 3 benkeplate) -> 57 cm backsplash (Z = 91..148) -> 60 cm uppers (Z = 148..208)!
    y_top_hi = 5.0      # Z = 208 cm (top of tall & upper cabinets -> only 5 cm filler to 213 cm ceiling!)
    y_up_bot = 65.0     # Z = 148 cm (60 cm upper cabinets -> generous 57 cm backsplash!)
    y_cnt = 122.0       # Z = 91 cm (countertop)
    y_sok = 205.0       # Z = 8 cm (IKEA METOD plinth)

    # Slim 5 cm ceiling filler / crown trim (Z = 208..213)
    d.rect(3, 0, 200, y_top_hi, fill="#f1f5f9", stroke="#94a3b8", sw=1.1, dash="5,3")
    d.text(103, -8, "5 cm slank takforing / list (208 → 213 cm ferdig takhøyde!)", size=8.4, weight="700", fill="#475569")

    # 3..63: 60 Kjøl/Frys høyskap
    draw_cabinet_doors(d, 3, y_top_hi, 60, y_sok - y_top_hi, n_doors=1, fill="#dcfce7", stroke="#047857")
    d.line(5, y_cnt + 10, 61, y_cnt + 10, stroke="#047857", sw=1.3)
    d.text(33, 62, "60 KJØL", size=9.6, weight="800", fill="#065f46")
    d.text(33, 76, "(integrert)", size=8.0, weight="600", fill="#059669")
    d.text(33, 168, "FRYS", size=9.4, weight="800", fill="#065f46")

    # 63..123: 60 Stekeovn + induksjonstopp
    d.rect(63, y_cnt + 3, 60, y_sok - (y_cnt + 3), fill="#1e293b", stroke="#0f172a", sw=1.8)
    d.rect(70, y_cnt + 14, 46, 36, fill="#334155", stroke="#94a3b8", sw=1.2, rx=2)
    d.line(74, y_cnt + 19, 112, y_cnt + 19, stroke="#e2e8f0", sw=2.2)
    d.text(93, 190, "60 Ovn", size=8.8, weight="800", fill="#ffffff")

    # 123..138: 15 cm åpen brett/olje-nisje + 138..145: 7 cm foring + 145..205: Østbenk snitt
    d.rect(123, y_cnt + 3, 15, y_sok - (y_cnt + 3), fill="#fef3c7", stroke="#d97706", sw=1.4)
    d.text(130.5, 166, "15", size=8.0, weight="800", fill="#92400e")
    d.rect(138, y_cnt + 3, 7, y_sok - (y_cnt + 3), fill="#e2e8f0", stroke="#64748b", sw=1.0)
    d.rect(145, y_cnt + 3, 60, y_sok - (y_cnt + 3), fill="#f1f5f9", stroke="#64748b", sw=1.5)
    d.text(175, 164, "Østbenk", size=8.4, weight="700", fill="#475569")
    d.text(175, 178, "(snitt)", size=7.6, weight="600", fill="#64748b")

    # Countertop & plinth
    d.rect(63, y_cnt, 142, 3.5, fill="#334155", stroke="#0f172a", sw=1.2)
    d.rect(3, y_sok, 202, 8, fill="#334155", stroke="#0f172a", sw=1.3)

    # Upper cabinets (60 cm tall, Z = 148..208): 60 Vifteskap (63..123) + 14 krydderhylle + 68×68 Hjørneoverskap!
    d.rect(63, y_top_hi, 60, y_up_bot - y_top_hi, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
    d.line(71, y_up_bot - 6, 115, y_up_bot - 6, stroke="#0f172a", sw=2.4)
    d.text(93, 27, "60 VIFTE", size=8.8, weight="800", fill="#0369a1")
    d.text(93, 40, "(kullfilter /", size=7.4, weight="600", fill="#0284c7")
    d.text(93, 51, "ev. til U.01)", size=7.4, weight="600", fill="#0284c7")

    # 14 cm open spice/bottle shelf directly over 15 cm tray bay!
    d.rect(123, y_top_hi, 14, y_up_bot - y_top_hi, fill="#fef3c7", stroke="#d97706", sw=1.4)
    for hy_s in [y_top_hi + 15, y_top_hi + 30, y_top_hi + 45]:
        d.line(124, hy_s, 136, hy_s, stroke="#b45309", sw=1.1)
    d.text(130, 38, "14", size=7.2, weight="800", fill="#92400e")

    # 68×68 Diagonal/L Corner Upper Cabinet (X = 137..205 = 68 cm wide!)
    d.rect(137, y_top_hi, 68, y_up_bot - y_top_hi, fill="#dbeafe", stroke="#0284c7", sw=1.9)
    # Show angled front face edge at X=170 (33 cm diagonal door projection + 35 cm east side)
    d.line(170, y_top_hi, 170, y_up_bot, stroke="#0284c7", sw=1.1, dash="4,3", opacity=0.32)
    d.line(143, y_up_bot - 16, 143, y_up_bot - 6, stroke="#475569", sw=2.0)
    d.text(171, 29, "68×68", size=9.0, weight="800", fill="#0369a1")
    d.text(171, 41, "HJØRNE", size=8.4, weight="800", fill="#0369a1")
    d.text(171, 53, "(60 høy)", size=7.2, weight="600", fill="#0284c7")
    d.text(175, 108, "Kaffemaskin", size=7.8, weight="700", fill="#64748b")

    d.dim_v(-22, 0, H_CEIL, "213 cm", color="#0f172a", bold=True, left=True)
    d.dim_v(W_K + 18, y_up_bot, y_cnt, "57 cm", color="#0369a1", bold=True, left=False)
    d.dim_h(3, 63, H_CEIL + 24, "60", color="#047857", above=False)
    d.dim_h(63, 123, H_CEIL + 24, "60", above=False)
    d.dim_h(123, 145, H_CEIL + 24, "22", color="#b45309", above=False)
    d.dim_h(145, 205, H_CEIL + 24, "60", above=False)


def build_east_elevation(d: Draw):
    """PANEL 3 (Bottom-Right): 1:25 East Wall Elevation along 15 cm Leca wet wall (411 × 213 cm)."""
    W_E, H_CEIL = 411.0, 213.0
    d.rect(0, 0, W_E, H_CEIL, fill="#ffffff", stroke="#0f172a", sw=2.2)

    y_top_hi = 5.0      # Z = 208 cm (5 cm slim ceiling filler to 213 cm!)
    y_up_bot = 65.0     # Z = 148 cm (60 cm upper cabinets -> 57 cm backsplash!)
    y_cnt = 122.0       # Z = 91 cm (countertop)
    y_sok = 205.0       # Z = 8 cm (plinth)

    # Slim 5 cm ceiling filler above all upper cabinets (Y = 0..311)
    d.rect(0, 0, 311, y_top_hi, fill="#f1f5f9", stroke="#94a3b8", sw=1.1, dash="5,3")
    d.text(155, -8, "5 cm slank takforing (208 → 213 cm) • 60 cm overskap + 57 cm fri benkhøyde!", size=8.4, weight="700", fill="#475569")

    # 68×68 NE Corner Upper Cabinet (Y = 0..68 — aligns 100 % with 60 blind + 8 filler below!)
    d.rect(0, y_top_hi, 68, y_up_bot - y_top_hi, fill="#dbeafe", stroke="#0284c7", sw=1.9)
    d.line(35, y_top_hi, 35, y_up_bot, stroke="#0284c7", sw=1.1, dash="4,3", opacity=0.32)
    d.line(62, y_up_bot - 16, 62, y_up_bot - 6, stroke="#475569", sw=2.0)
    d.text(34, 29, "68×68", size=8.8, weight="800", fill="#0369a1")
    d.text(34, 41, "HJØRNE", size=8.2, weight="800", fill="#0369a1")
    d.text(34, 53, "(60 høy)", size=7.0, weight="600", fill="#0284c7")

    # UPPER CABINETS ON EAST WALL (100 % aligned over EVERY SINGLE 60 cm base cabinet!):
    # Y = 68..128: 60 #2 | 128..188: 60 #3 | 188..248: 60 #4 | 248..308: 60 #5 (Mikro/skap)
    draw_cabinet_doors(d, 68, y_top_hi, 60, y_up_bot - y_top_hi, n_doors=1, fill="#e0f2fe", stroke="#0284c7")
    d.text(98, 32, "60 #2", size=8.8, weight="800", fill="#0369a1")
    d.text(98, 45, "(tørrvarer)", size=7.4, weight="600", fill="#0284c7")

    draw_cabinet_doors(d, 128, y_top_hi, 60, y_up_bot - y_top_hi, n_doors=1, fill="#e0f2fe", stroke="#0284c7")
    d.text(158, 32, "60 #3", size=8.8, weight="800", fill="#0369a1")
    d.text(158, 45, "(glass)", size=7.6, weight="600", fill="#0284c7")

    draw_cabinet_doors(d, 188, y_top_hi, 60, y_up_bot - y_top_hi, n_doors=1, fill="#e0f2fe", stroke="#0284c7")
    d.text(218, 32, "60 #4", size=8.8, weight="800", fill="#0369a1")
    d.text(218, 45, "(servise)", size=7.6, weight="600", fill="#0284c7")

    # 60 #5 with built-in/shelf microwave slot at bottom
    d.rect(248, y_top_hi, 60, y_up_bot - y_top_hi, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
    d.rect(252, y_up_bot - 32, 52, 28, fill="#1e293b", stroke="#0f172a", sw=1.2, rx=2)
    d.text(278, y_up_bot - 14, "MIKRO", size=8.0, weight="800", fill="#ffffff")
    d.text(278, 22, "60 #5", size=8.4, weight="800", fill="#0369a1")
    d.rect(308, y_top_hi, 3, y_up_bot - y_top_hi, fill="#e2e8f0", stroke="#64748b", sw=0.8)

    # BASE CABINETS ON EAST WALL (Y = 0..311 — exact millimeter fit before M9 bath door!):
    # Y = 0..60: Corner cabinet blind section behind North bench
    d.rect(0, y_cnt + 3, 60, y_sok - (y_cnt + 3), fill="#fef9c3", stroke="#64748b", sw=1.4, opacity=0.75)
    d.rect(2, y_cnt + 5, 58, y_sok - (y_cnt + 7), fill="none", stroke="#d97706", sw=1.6, dash="5,3")
    d.text(30, 156, "Hjørne", size=8.2, weight="800", fill="#92400e")
    d.text(30, 168, "blinddel", size=7.6, weight="700", fill="#b45309")
    d.text(30, 182, "(bak nordbenk)", size=6.6, weight="600", fill="#64748b")

    # Y = 60..68: 8 cm corner filler + Y = 68..128: 60 cm Corner door
    d.rect(60, y_cnt + 3, 8, y_sok - (y_cnt + 3), fill="#e2e8f0", stroke="#64748b", sw=1.0)
    draw_cabinet_doors(d, 68, y_cnt + 3, 60, y_sok - (y_cnt + 3), n_doors=1, fill="#fef3c7", stroke="#d97706")
    d.text(98, 160, "128×68", size=8.8, weight="800", fill="#92400e")
    d.text(98, 174, "60 dør", size=8.0, weight="700", fill="#b45309")

    # Y = 128..188: 60 Vask (rett på S3/soil!)
    draw_cabinet_doors(d, 128, y_cnt + 3, 60, y_sok - (y_cnt + 3), n_doors=1, fill="#e0f2fe", stroke="#0284c7")
    d.line(158, y_cnt, 158, y_cnt - 24, stroke="#334155", sw=2.6)
    d.line(158, y_cnt - 24, 169, y_cnt - 20, stroke="#334155", sw=2.2)
    d.text(158, 160, "60 VASK", size=9.0, weight="800", fill="#0369a1")
    d.text(158, 174, "(avfall/rør)", size=7.6, weight="600", fill="#0284c7")

    # Y = 188..248: 60 Oppvaskmaskin
    draw_cabinet_doors(d, 188, y_cnt + 3, 60, y_sok - (y_cnt + 3), n_doors=1, fill="#dcfce7", stroke="#047857")
    d.text(218, 160, "60 OPPV.", size=9.0, weight="800", fill="#065f46")
    d.text(218, 174, "(full-size)", size=7.6, weight="600", fill="#059669")

    # Y = 248..308: 60 Skuffeskap (3 skuffer) + 3 cm foring
    draw_cabinet_doors(d, 248, y_cnt + 3, 60, y_sok - (y_cnt + 3), drawers=3, fill="#e0f2fe", stroke="#0284c7")
    d.text(278, 162, "60 Skuff", size=8.8, weight="800", fill="#0369a1")
    d.text(278, 188, "(3 skuffer)", size=7.6, weight="600", fill="#0284c7")
    d.rect(308, y_cnt + 3, 3, y_sok - (y_cnt + 3), fill="#e2e8f0", stroke="#64748b", sw=0.8)

    # Countertop + plinth (Y = 0..311)
    d.rect(0, y_cnt, 311, 3.5, fill="#334155", stroke="#0f172a", sw=1.2)
    d.rect(0, y_sok, 311, 8, fill="#334155", stroke="#0f172a", sw=1.3)

    # M9×20 DOOR TO U.04 BAD (Y = 311..397 = 86 cm wide, height 200 cm -> y = 13..213!)
    d.rect(311, 13, 86, 200, fill="#f8fafc", stroke="#0f172a", sw=2.0)
    d.rect(316, 18, 76, 195, fill="#ffffff", stroke="#475569", sw=1.3)
    d.circle(324, 118, 2.5, fill="#334155", stroke="none")
    d.text(354, 108, "M9×20 DØR", size=9.2, weight="800", fill="#0f172a")
    d.text(354, 122, "→ U.04 Bad", size=8.4, weight="700", fill="#0369a1")
    d.text(354, 136, "(slår inn i bad)", size=7.4, weight="600", fill="#64748b")

    d.dim_v(-22, 0, H_CEIL, "213 cm", color="#0f172a", bold=True, left=True)
    d.dim_h(0, 60, H_CEIL + 24, "60 (blind)", color="#b45309", above=False)
    d.dim_h(60, 128, H_CEIL + 24, "60 dør+8", color="#b45309", above=False)
    d.dim_h(128, 188, H_CEIL + 24, "60 Vask", color="#0369a1", bold=True, above=False)
    d.dim_h(188, 248, H_CEIL + 24, "60 Oppv.", color="#047857", above=False)
    d.dim_h(248, 311, H_CEIL + 24, "60+3", color="#0369a1", above=False)
    d.dim_h(311, 397, H_CEIL + 24, "M9 (86)", above=False)


def main():
    W, H = 2640, 1840
    s_plan = 2.65
    s_elev_n = 2.55
    s_elev_e = 2.50

    d_plan = Draw(ox=310, oy=375, scale=s_plan)
    d_nord = Draw(ox=1555, oy=265, scale=s_elev_n)
    d_ost = Draw(ox=1425, oy=1010, scale=s_elev_e)

    build_plan_panel(d_plan)
    build_north_elevation(d_nord)
    build_east_elevation(d_ost)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="128" fill="#0f172a"/>',
        f'<rect x="0" y="122" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="54" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("MYRTEVEIEN 6 — DETALJPLAN HYBELKJØKKEN KJELLER (U.03 • ~8,4 m²)")}</text>',
        f'<text x="54" y="96" font-size="18.0" font-weight="500" fill="#bae6fd">{esc("Komplett L-kjøkken langs nordvegg + ny 15 cm Leca-våtvegg (205 × 411 cm • ~213 cm ferdig takhøyde) • 100 % standard 60/68-moduler (IKEA METOD / Sigdal) • M ≈ 1:25")}</text>',

        # Section headers
        f'<text x="640" y="180" font-size="22" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("1. PLANTEGNING U.03 KJØKKEN (~8,4 m² • 205 × 411 cm)")}</text>',
        f'<text x="1930" y="180" font-size="21" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("2. OPPRISS NORDVEGG (205 × 213 cm) — 60 Kjøl + 60 Komfyr + 68×68 Hjørneoverskap")}</text>',
        f'<text x="1930" y="950" font-size="21" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("3. OPPRISS ØSTVEGG / 15 cm LECA VÅTVEGG (411 × 213 cm) — 57 cm sprutsone + 5 cm taklist")}</text>',
        f'<line x1="1295" y1="158" x2="1295" y2="{H - 190}" stroke="#cbd5e1" stroke-width="2.2" stroke-dasharray="10,8"/>',
    ]

    svg.extend(d_plan.els)
    svg.extend(d_nord.els)
    svg.extend(d_ost.els)

    # Bottom summary, explicit color legend & site-measurement warning!
    by = H - 170
    svg.append(f'<rect x="54" y="{by}" width="{W - 108}" height="142" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    # Color legend row (clear pills — everything in basement is NEW!)
    svg.append(f'<text x="82" y="{by + 28}" font-size="14.2" font-weight="800" fill="#0f172a">{esc("FARGEKODE (alt i kjeller er NYTT — 100 % standard IKEA METOD / Sigdal):")}</text>')
    lx = 690
    for fill_c, strk_c, lbl in [
        ("#e0f2fe", "#0284c7", "BLÅ = Benk-/overskap & vask"),
        ("#dcfce7", "#047857", "GRØNN = Hvitevarer (kjøl/oppv.)"),
        ("#fef3c7", "#d97706", "GUL = Hjørneskap / brett"),
        ("#dc2626", "#7f1d1d", "RØD = Ny 15 cm Leca-våtvegg"),
    ]:
        svg.append(f'<rect x="{lx}" y="{by + 15}" width="18" height="14" fill="{fill_c}" stroke="{strk_c}" stroke-width="1.8"/>')
        svg.append(f'<text x="{lx + 26}" y="{by + 27}" font-size="13.2" font-weight="700" fill="#1e293b">{esc(lbl)}</text>')
        lx += 330 if "Hvitevarer" in lbl else (310 if "Benk" in lbl else 285)
    svg.append(f'<text x="82" y="{by + 58}" font-size="14.0" font-weight="700" fill="#0369a1">{esc("• Høyder (~213 cm ferdig tak): 8 sokkel + 80 skrog + 3 benk (= 91 cm) + 57 cm fri sprutsone + 60 cm overskap (= 208 cm, flukter m/ kjøl!) + kun 5 cm slank taklist opp til 213 cm!")}</text>')
    svg.append(f'<text x="82" y="{by + 86}" font-size="14.0" font-weight="700" fill="#047857">{esc("• Østvegg / 15 cm Leca (311 cm): 128×68 hjørneskap (60 blind + 8 for. + 60 dør) + 60 Vask (rett på S3/soil!) + 60 Oppvask + 60 Skuff + 3 foring • Over: 68×68 + 4×60 (100 % linjert!).")}</text>')
    svg.append(f'<text x="82" y="{by + 116}" font-size="14.2" font-weight="800" fill="#b91c1c">{esc("• VIKTIG KONTROLLMÅL FØR BESTILLING: Mål eksakt ferdig pusset vegg nord → M9 baddør-karm (~311 cm) etter murerarbeid! (Under 308 cm → bruk 45 cm oppvask el. 40 cm skuff • Estimat IKEA: ~55–85 k)")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "plan_kjokken_kjeller.svg")
    out_png = os.path.join(OUT_DIR, "plan_kjokken_kjeller.png")
    out_pdf = os.path.join(OUT_DIR, "plan_kjokken_kjeller.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Wrote {out_svg}, {out_png}, and {out_pdf}")


if __name__ == "__main__":
    main()
