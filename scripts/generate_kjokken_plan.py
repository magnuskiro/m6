#!/usr/bin/env python3
"""Generate dedicated 1:25 architectural kitchen plan + North & East wall elevations
showing 100 % reuse of all 13 existing 2020 Sigdal modules (9 base/tall + 4 upper)
in Myrteveien 6 1. etasje (~16,8 m², 410 × 413 cm).

Outputs:
  - assets/images/drawings/plan_kjokken_sigdal_gjenbruk.{svg,png,pdf}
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


def build_plan_panel(d: Draw):
    """PANEL 1 (Left): 1:25 Kitchen Plan — X = 0..410 cm (435..845), Y = 0..413 cm (732..1145)."""
    W_K, H_K = 410.0, 413.0
    wt = 18.0

    # Background room fill
    d.rect(0, 0, W_K, H_K, fill="#fffdf7", stroke="none")
    # Subtle 50 cm grid
    for gx in range(50, int(W_K), 50):
        d.line(gx, 0, gx, H_K, stroke="#e2e8f0", sw=0.8)
    for gy in range(50, int(H_K), 50):
        d.line(0, gy, W_K, gy, stroke="#e2e8f0", sw=0.8)

    # Walls: North bearing wall (Y=-14..0), East outer wall (X=410..431), South outer wall (Y=413..434)
    # West side is OPEN toward Spisestue (X=0)!
    d.rect(0, -14, W_K + 21, 14, fill="#1e293b", stroke="#0f172a", sw=2.0)         # Nordvegg (mot Sov/Kontor)
    d.rect(W_K, -14, 21, H_K + 35, fill="#334155", stroke="#0f172a", sw=2.2)      # Øst yttervegg
    d.rect(-90, H_K, W_K + 90 + 21, 21, fill="#334155", stroke="#0f172a", sw=2.2) # Sør yttervegg

    # Windows & South M20x23 veranda door peek on west side!
    # East Window #4: Y_house = 906..1026 -> Y_k = 174..294 (exact center Y_k = 234!)
    d.rect(W_K, 174, 21, 120, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.line(W_K + 10.5, 174, W_K + 10.5, 294, stroke="#0284c7", sw=3.2)
    d.text(W_K + 34, 234, "ØSTVINDU #4 (120×140)", size=11.0, weight="800", fill="#0369a1", rotate=-90)

    # South Window East: X_house = 661..781 -> X_k = 226..346
    d.rect(226, H_K, 120, 21, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.line(226, H_K + 10.5, 346, H_K + 10.5, stroke="#0284c7", sw=3.2)
    d.text(286, H_K + 36, "Sørvindu (120×140)", size=11.0, weight="800", fill="#0369a1")

    # South M20x23 door east edge: X_house = 333..533 -> X_k = -102..98
    d.rect(-90, H_K, 188, 21, fill="#ffffff", stroke="#0f172a", sw=1.8)
    d.line(-90, H_K + 10.5, 98, H_K + 10.5, stroke="#0284c7", sw=3.4)
    d.text(4, H_K + 36, "← Verandadør S (M20×23)", size=10.5, weight="800", fill="#0369a1")

    # Open transition west to Spisestue
    d.line(0, 0, 0, H_K, stroke="#94a3b8", sw=1.5, dash="7,5")
    d.text(-46, 200, "← Åpent mot Spisestue (12-pers langbord)", size=11.5, weight="800", fill="#64748b", rotate=-90)

    # =========================================================================
    # 1. NORTH WALL BASE/TALL CABINETS (Y = 0..60 cm, X = 3..410 cm = 407 cm)
    # =========================================================================
    # 3..63: 60 Kjøl (Sigdal)
    d.rect(3, 0, 60, 60, fill="#dcfce7", stroke="#047857", sw=2.0)
    d.text(33, 25, "60 KJØL", size=11.0, weight="800", fill="#065f46")
    d.text(33, 41, "Høyskap", size=9.5, weight="700", fill="#047857")
    d.text(33, 53, "(Sigdal #1)", size=8.5, weight="600", fill="#059669")
    # Fridge door swing dashed
    d.line(3, 60, 3, 118, stroke="#059669", sw=1.1, dash="4,3")

    # 63..123: 60 Frys / Apparatskap (NYTT*)
    d.rect(63, 0, 60, 60, fill="#fef3c7", stroke="#d97706", sw=2.0, dash="6,3")
    d.text(93, 22, "60 FRYS +", size=10.5, weight="800", fill="#92400e")
    d.text(93, 36, "APPARAT*", size=10.5, weight="800", fill="#92400e")
    d.text(93, 51, "(Nytt høyskap)", size=8.5, weight="700", fill="#b45309")

    # 123..203: 80 Skuff-i-skuff #1 (Sigdal)
    d.rect(123, 0, 80, 60, fill="#dcfce7", stroke="#047857", sw=2.0)
    d.text(163, 24, "80 SKUFF #1", size=11.0, weight="800", fill="#065f46")
    d.text(163, 39, "skuff-i-skuff", size=9.2, weight="600", fill="#047857")
    d.text(163, 52, "(Sigdal #4)", size=8.5, weight="600", fill="#059669")

    # 203..263: 60 Platetopp + Stekeovn (Sigdal)
    d.rect(203, 0, 60, 60, fill="#1e293b", stroke="#0f172a", sw=2.2)
    for bx, by in [(220, 18), (246, 18), (220, 42), (246, 42)]:
        d.circle(bx, by, 8.5, fill="none", stroke="#94a3b8", sw=1.4)
    d.text(233, 76, "60 Platetopp + Ovn (Sigdal #8)", size=9.8, weight="800", fill="#0f172a")

    # 263..343: 80 Skuff-i-skuff #2 (Sigdal)
    d.rect(263, 0, 80, 60, fill="#dcfce7", stroke="#047857", sw=2.0)
    d.text(303, 24, "80 SKUFF #2", size=11.0, weight="800", fill="#065f46")
    d.text(303, 39, "skuff-i-skuff", size=9.2, weight="600", fill="#047857")
    d.text(303, 52, "(Sigdal #5)", size=8.5, weight="600", fill="#059669")

    # 343..410: NØ-hjørne — 7 cm foring (343..350) + LeMans 125×60 blinddel (350..410, Y=0..60) under kaffehjørnet!
    d.rect(343, 0, 7, 60, fill="#e2e8f0", stroke="#64748b", sw=1.0)
    # Unified 125×60 LeMans corner cabinet running ALL THE WAY to north wall (Y = 0..127)!
    # Blind section inside corner: X=350..410, Y=0..60 (under kaffehjørne countertop)
    # Corner filler: Y=60..67 (7 cm) + 60 cm LeMans door: Y=67..127 + 7 cm filler: Y=127..134
    d.rect(350, 0, 60, 127, fill="#fef3c7", stroke="#d97706", sw=2.0, dash="6,3")
    d.line(350, 60, 410, 60, stroke="#b45309", sw=1.3, dash="4,3")
    d.line(350, 67, 410, 67, stroke="#d97706", sw=1.3)
    # Schematic kidney/LeMans shelf curve inside blind corner Y=6..56
    d.circle(380, 30, 18, fill="none", stroke="#d97706", sw=1.2, dash="3,2")
    d.text(380, 26, "LeMans", size=9.2, weight="800", fill="#92400e")
    d.text(380, 39, "blinddel", size=8.0, weight="700", fill="#b45309")
    d.text(380, 51, "(kaffehjørne)", size=7.2, weight="600", fill="#64748b")
    d.text(380, 88, "LeMans", size=9.8, weight="800", fill="#92400e")
    d.text(380, 102, "60 dør*", size=9.0, weight="800", fill="#b45309")
    d.text(380, 115, "(125×60)", size=7.8, weight="700", fill="#b45309")
    # 7 cm filler Y=127..134 before dishwasher
    d.rect(350, 127, 60, 7, fill="#e2e8f0", stroke="#64748b", sw=1.0)

    # DASHED BLUE OVERHEAD: UPPER CABINETS ON NORTH WALL (35 cm deep, Y = 0..35 cm!)
    # 123..203: Overskap #1 (80) | 203..263: Røros VEGA 60 (GJENBRUK!) | 263..343: Overskap #2 (80) | 347..407: Mikrohylle (60)
    for ox1, ow in [(123, 80), (203, 60), (263, 80), (347, 60)]:
        d.rect(ox1, 0, ow, 35, fill="none", stroke="#0284c7", sw=2.0, dash="6,4")
    d.text(163, -24, "Overskap #1 (80)", size=10.0, weight="800", fill="#0284c7")
    d.text(233, -24, "Røros VEGA 60", size=9.6, weight="800", fill="#047857")
    d.text(303, -24, "Overskap #2 (80)", size=10.0, weight="800", fill="#0284c7")
    d.text(377, -24, "Mikro 60", size=10.0, weight="800", fill="#0284c7")

    # =========================================================================
    # 2. EAST WALL BASE CABINETS (X = 350..410 cm, Y = 0..413 cm — 0 cm dødt rom!)
    #    (Y = 0..134 drawn above as unified 125×60 LeMans corner cabinet + fillers!)
    # =========================================================================

    # 134..194 (60 cm): Oppvaskmaskin (Sigdal #2)
    d.rect(350, 134, 60, 60, fill="#dcfce7", stroke="#047857", sw=2.0)
    d.text(380, 158, "60 OPPV.", size=10.0, weight="800", fill="#065f46")
    d.text(380, 173, "(Sigdal #2)", size=8.5, weight="600", fill="#059669")
    # Dishwasher open flap dashed
    d.rect(290, 136, 60, 56, fill="#dcfce7", stroke="#059669", sw=1.1, dash="4,3", opacity=0.30)
    d.text(320, 167, "Dør åpen", size=8.2, weight="700", fill="#047857")

    # 194..274 (80 cm): 80 Vaskeskap (Sigdal #3) — EXACT CENTER Y=234 = Østvindu #4 (174..294)!
    d.rect(350, 194, 60, 80, fill="#dcfce7", stroke="#047857", sw=2.2)
    d.rect(358, 204, 42, 60, fill="#e0f2fe", stroke="#0284c7", sw=1.8, rx=4)
    d.circle(394, 234, 4, fill="#0284c7", stroke="#ffffff", sw=1.0)
    d.text(334, 234, "80 VASK (Sigdal #3 • senter vindu!)", size=9.6, weight="800", fill="#0369a1", rotate=-90)

    # 274..304 (30 cm): 30 Vinskap (Sigdal #9)
    d.rect(350, 274, 60, 30, fill="#fce7f3", stroke="#be185d", sw=2.0)
    d.text(380, 293, "30 VIN (#9)", size=9.2, weight="800", fill="#9d174d")

    # 304..384 (80 cm): 80 Benkeskap (NYTT* #B)
    d.rect(350, 304, 60, 80, fill="#fef3c7", stroke="#d97706", sw=2.0, dash="6,3")
    d.text(392, 338, "80 SKAP*", size=9.5, weight="800", fill="#92400e")
    d.text(392, 353, "(Nytt #B)", size=8.0, weight="700", fill="#b45309")
    # 384..404 (20 cm): 20 cm uttrekksskap for stekebrett/fjøler/olje + 9 cm foring mot sørvegg!
    d.rect(350, 384, 60, 20, fill="#fef3c7", stroke="#d97706", sw=1.8, dash="5,3")
    d.text(380, 397, "20 UTTREKK*", size=7.6, weight="800", fill="#92400e")
    d.rect(350, 404, 60, 9, fill="#e2e8f0", stroke="#64748b", sw=1.2)
    # Overhead dashed: Overskap #3 (80 • 2 dører, Y=304..384) + 20 cm åpen flaskehylle (Y=384..404) + 9 cm foring!
    d.rect(375, 304, 35, 80, fill="none", stroke="#0284c7", sw=2.0, dash="6,4")
    d.rect(375, 384, 35, 20, fill="none", stroke="#d97706", sw=1.8, dash="5,3")
    d.text(444, 354, "↑ Overskap #3 (80) + 20 hylle*", size=9.2, weight="800", fill="#0284c7", rotate=-90)

    # =========================================================================
    # 3. KITCHEN ISLAND (160 × 100 cm: X = 120..220, Y = 163..323)
    #    100 % REUSE: 2 × 80 cm Sigdal skuff-i-skuff (#6 + #7) + 40 cm overhang west w/ 3 barstools!
    # =========================================================================
    ix, iy, iw, ih = 120.0, 163.0, 100.0, 160.0
    d.rect(ix, iy, iw, ih, fill="#dcfce7", stroke="#047857", sw=2.4, rx=4)
    # Base cabinets (60 cm deep on east side X=160..220)
    d.rect(ix + 40, iy + 2, 58, 77, fill="#ffffff", stroke="#059669", sw=1.5, rx=2)
    d.rect(ix + 40, iy + 81, 58, 77, fill="#ffffff", stroke="#059669", sw=1.5, rx=2)
    d.line(ix + 40, iy, ix + 40, iy + ih, stroke="#059669", sw=1.8, dash="6,4")
    d.text(ix + 69, iy + 36, "80 SKUFF #3", size=10.0, weight="800", fill="#065f46")
    d.text(ix + 69, iy + 50, "(Sigdal #6)", size=8.5, weight="600", fill="#059669")
    d.text(ix + 69, iy + 116, "80 SKUFF #4", size=10.0, weight="800", fill="#065f46")
    d.text(ix + 69, iy + 130, "(Sigdal #7)", size=8.5, weight="600", fill="#059669")
    d.text(ix + 20, iy + 80, "40 cm overheng", size=9.2, weight="800", fill="#047857", rotate=-90)
    # 3 barstools on west side
    for sy_b in [iy + 32, iy + 80, iy + 128]:
        d.circle(ix - 18, sy_b, 16, fill="#ffffff", stroke="#475569", sw=1.6)
        d.circle(ix - 18, sy_b, 10, fill="#f1f5f9", stroke="#94a3b8", sw=1.0)
    d.text(ix + 50, iy + ih + 18, "KJØKKENØY 160 × 100 cm (100 % Sigdal 2×80!)", size=10.2, weight="800", fill="#047857")

    # =========================================================================
    # 4. WORK TRIANGLE + CLEAR WALKWAY DIMENSIONS
    # =========================================================================
    # Golden work triangle: Kjøl (33,60) -> Platetopp (233,60) -> Vask (350,234)
    p1 = d.p(33, 66)
    p2 = d.p(233, 66)
    p3 = d.p(346, 234)
    d.path(f"M {p1[0]:.1f} {p1[1]:.1f} L {p2[0]:.1f} {p2[1]:.1f} L {p3[0]:.1f} {p3[1]:.1f} Z",
           fill="none", stroke="#f59e0b", sw=1.8, dash="7,5")
    d.text(248, 128, "Arbeidstrekant ~6,2 m (ideell!)", size=9.6, weight="800", fill="#b45309")

    # Clearance dimensions
    d.dim_v(155, 60, iy, "103 cm", color="#059669", bold=True, left=True)
    d.dim_h(ix + iw, 350, 250, "130 cm fri", color="#059669", bold=True, above=True)
    d.dim_v(170, iy + ih, H_K, "90 cm", color="#059669", bold=True, left=True)

    # Outer room dimensions
    d.dim_h(0, W_K, -48, "410 cm innvendig nordvegg (X=4,35–8,45 m)", color="#0f172a", bold=True, above=True)
    d.dim_v(W_K + 54, 0, H_K, "413 cm innvendig østvegg (Y=7,32–11,45 m)", color="#0f172a", bold=True, left=False)


def draw_cabinet_doors(d: Draw, x, y, w, h, n_doors=2, drawers=False, fill="#dcfce7", stroke="#047857"):
    d.rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.8)
    if drawers:
        # 2 tall outer fronts (skuff-i-skuffen!)
        d.line(x + 2, y + h * 0.5, x + w - 2, y + h * 0.5, stroke=stroke, sw=1.3)
        d.line(x + w * 0.38, y + h * 0.14, x + w * 0.62, y + h * 0.14, stroke="#475569", sw=2.0)
        d.line(x + w * 0.38, y + h * 0.64, x + w * 0.62, y + h * 0.64, stroke="#475569", sw=2.0)
    elif n_doors == 2:
        mid = x + w / 2.0
        d.line(mid, y + 2, mid, y + h - 2, stroke=stroke, sw=1.3)
        # Subtle handles near center bottom
        d.line(mid - 6, y + h - 18, mid - 6, y + h - 8, stroke="#475569", sw=2.0)
        d.line(mid + 6, y + h - 18, mid + 6, y + h - 8, stroke="#475569", sw=2.0)
    elif n_doors == 1:
        d.line(x + w - 8, y + h * 0.44, x + w - 8, y + h * 0.56, stroke="#475569", sw=2.0)


def build_north_elevation(d: Draw):
    """PANEL 2 (Top-Right): 1:25 North Wall Elevation (410 cm wide × 245 cm ceiling height)."""
    W_K, H_CEIL = 410.0, 245.0
    # Room elevation background + ceiling & floor lines
    d.rect(0, 0, W_K, H_CEIL, fill="#ffffff", stroke="#0f172a", sw=2.2)
    # Ceiling filler/crown molding zone (Z = 225..245 = 20 cm foring til tak -> null støvsamling!)
    d.rect(3, 0, 404, 20, fill="#f1f5f9", stroke="#94a3b8", sw=1.2, dash="5,3")
    d.text(205, 14, "Foring / taklist til 245 cm (null støvsamler • rør lagt SKJULT I TAKET for fremtidige takhøye skap!)", size=8.8, weight="700", fill="#475569")
    # Hidden exhaust duct ABOVE ceiling (in 20 cm floor joists running E-W -> zero joist cutting!)
    d.line(233, 20, 233, -12, stroke="#0284c7", sw=2.6, dash="5,3")
    d.line(233, -12, 410, -12, stroke="#0284c7", sw=2.6, dash="6,3")
    d.text(322, -18, "Ø160 / flatt avtrekksrør i bjelkelag (Ø–V) → ut østvegg", size=8.4, weight="800", fill="#0284c7")

    # Plinth (sokkel Z = 0..15 cm -> y = 230..245) & Countertop (Z = 87..90 cm -> y = 155..158)
    y_top_hi = 20.0     # Z = 225 cm
    y_up_bot = 95.0     # Z = 150 cm (upper cab height = 75 cm -> 60 cm backsplash!)
    y_cnt = 155.0       # Z = 90 cm (countertop)
    y_sok = 230.0       # Z = 15 cm (sokkel)

    # Tall cabinets (X = 3..63 Kjøl, X = 63..123 Frys/Apparat*)
    draw_cabinet_doors(d, 3, y_top_hi, 60, y_sok - y_top_hi, n_doors=1, fill="#dcfce7", stroke="#047857")
    d.text(33, 108, "60 KJØL", size=10.5, weight="800", fill="#065f46")
    d.text(33, 123, "(Sigdal #1)", size=8.6, weight="600", fill="#059669")

    draw_cabinet_doors(d, 63, y_top_hi, 60, y_sok - y_top_hi, n_doors=1, fill="#fef3c7", stroke="#d97706")
    d.line(65, y_cnt, 121, y_cnt, stroke="#d97706", sw=1.4, dash="4,3")
    d.text(93, 92, "APPARAT-", size=9.5, weight="800", fill="#92400e")
    d.text(93, 106, "SKAP*", size=9.5, weight="800", fill="#92400e")
    d.text(93, 119, "(lommedør)", size=8.0, weight="600", fill="#b45309")
    d.text(93, 192, "60 FRYS*", size=9.8, weight="800", fill="#92400e")
    d.text(93, 206, "(Nytt #A)", size=8.2, weight="600", fill="#b45309")

    # Base cabinets (X = 123..343 + east bench profile 343..410)
    draw_cabinet_doors(d, 123, y_cnt + 3, 80, y_sok - (y_cnt + 3), drawers=True, fill="#dcfce7", stroke="#047857")
    d.text(163, 186, "80 Skuff #1", size=9.8, weight="800", fill="#065f46")
    d.text(163, 214, "(skuff-i-skuff)", size=8.2, weight="600", fill="#059669")

    # 60 Oven + induction cooktop
    d.rect(203, y_cnt + 3, 60, y_sok - (y_cnt + 3), fill="#1e293b", stroke="#0f172a", sw=1.8)
    d.rect(210, y_cnt + 14, 46, 36, fill="#334155", stroke="#94a3b8", sw=1.2, rx=2)
    d.line(214, y_cnt + 19, 252, y_cnt + 19, stroke="#e2e8f0", sw=2.2)
    d.text(233, 214, "60 Ovn (#8)", size=8.8, weight="800", fill="#ffffff")

    draw_cabinet_doors(d, 263, y_cnt + 3, 80, y_sok - (y_cnt + 3), drawers=True, fill="#dcfce7", stroke="#047857")
    d.text(303, 186, "80 Skuff #2", size=9.8, weight="800", fill="#065f46")
    d.text(303, 214, "(skuff-i-skuff)", size=8.2, weight="600", fill="#059669")

    # East counter cut profile in NE corner (X = 343..410)
    d.rect(343, y_cnt + 3, 67, y_sok - (y_cnt + 3), fill="#f1f5f9", stroke="#64748b", sw=1.6)
    d.text(376.5, 196, "Østbenk", size=9.0, weight="700", fill="#475569")
    d.text(376.5, 210, "(snitt)", size=8.0, weight="600", fill="#64748b")

    # Countertop slab (3 cm thick) + sokkel
    d.rect(123, y_cnt, 287, 3.5, fill="#334155", stroke="#0f172a", sw=1.2)
    d.rect(3, y_sok, 407, 15, fill="#334155", stroke="#0f172a", sw=1.4)

    # UPPER CABINETS (100 % REUSE!): 80 #1 | 60 Ventilator | 80 #2 | 60 Mikrohylle!
    draw_cabinet_doors(d, 123, y_top_hi, 80, y_up_bot - y_top_hi, n_doors=2, fill="#dcfce7", stroke="#047857")
    d.text(163, 52, "80 OVERSKAP #1", size=9.4, weight="800", fill="#065f46")
    d.text(163, 66, "2 dører (Sigdal #11)", size=8.2, weight="600", fill="#059669")

    # Røros Hette VEGA 60 Stål (100 % GJENBRUK fra 2020-ordre #19542! Kan kobles rett på Ø160 ut øst!)
    d.rect(203, y_top_hi, 60, y_up_bot - y_top_hi - 8, fill="#dcfce7", stroke="#047857", sw=1.8)
    d.line(212, y_up_bot - 14, 254, y_up_bot - 14, stroke="#0f172a", sw=2.4)
    d.text(233, 46, "RØROS VEGA 60", size=8.4, weight="800", fill="#065f46")
    d.text(233, 59, "(Gjenbruk #14!)", size=7.8, weight="700", fill="#047857")
    d.text(233, 71, "Ø160 i tak → øst", size=7.4, weight="700", fill="#0284c7")

    draw_cabinet_doors(d, 263, y_top_hi, 80, y_up_bot - y_top_hi, n_doors=2, fill="#dcfce7", stroke="#047857")
    d.text(303, 52, "80 OVERSKAP #2", size=9.4, weight="800", fill="#065f46")
    d.text(303, 66, "2 dører (Sigdal #12)", size=8.2, weight="600", fill="#059669")

    # 60 Mikrohylle (Sigdal #10) at X=347..407
    d.rect(347, y_top_hi, 60, y_up_bot - y_top_hi, fill="#dcfce7", stroke="#047857", sw=1.8)
    d.rect(351, y_up_bot - 36, 52, 32, fill="#1e293b", stroke="#0f172a", sw=1.3, rx=2)
    d.text(377, y_up_bot - 16, "MIKRO", size=8.4, weight="800", fill="#ffffff")
    d.text(377, 42, "60 HYLLE", size=8.8, weight="800", fill="#065f46")
    d.text(377, 54, "(Sigdal #10)", size=7.6, weight="600", fill="#059669")

    # Backsplash height label
    d.text(377, 130, "Kaffemaskin", size=8.2, weight="700", fill="#64748b")
    d.dim_v(-22, 0, H_CEIL, "245 cm", color="#0f172a", bold=True, left=True)
    d.dim_v(W_K + 18, y_up_bot, y_cnt, "60 cm", color="#0369a1", bold=False, left=False)
    d.dim_h(3, 63, H_CEIL + 24, "60", above=False)
    d.dim_h(63, 123, H_CEIL + 24, "60*", color="#b45309", above=False)
    d.dim_h(123, 203, H_CEIL + 24, "80", color="#047857", above=False)
    d.dim_h(203, 263, H_CEIL + 24, "60", above=False)
    d.dim_h(263, 343, H_CEIL + 24, "80", color="#047857", above=False)
    d.dim_h(343, 410, H_CEIL + 24, "67", above=False)


def build_east_elevation(d: Draw):
    """PANEL 3 (Bottom-Right): 1:25 East Wall Elevation (413 cm wide × 245 cm ceiling height)."""
    W_E, H_CEIL = 413.0, 245.0
    d.rect(0, 0, W_E, H_CEIL, fill="#ffffff", stroke="#0f172a", sw=2.2)

    y_top_hi = 20.0
    y_up_bot = 95.0
    y_cnt = 155.0
    y_sok = 230.0

    # North upper cab side profile (Y = 0..35)
    d.rect(0, y_top_hi, 35, y_up_bot - y_top_hi, fill="#dcfce7", stroke="#047857", sw=1.6)
    d.text(17.5, 58, "Mikro", size=7.8, weight="700", fill="#065f46", rotate=-90)

    # EAST WINDOW #4 (Y = 174..294 = 120 cm wide, Z = 90..230 cm -> y = 15..155!)
    d.rect(174, 15, 120, 140, fill="#e0f2fe", stroke="#0f172a", sw=2.2)
    d.line(234, 15, 234, 155, stroke="#ffffff", sw=3.6)       # Korspost vertikal
    d.line(174, 62, 294, 62, stroke="#ffffff", sw=3.6)        # Korspost 1:2 horisontal
    d.rect(174, 15, 120, 140, fill="none", stroke="#0f172a", sw=2.0)
    d.text(234, 108, "ØSTVINDU #4 (120×140)", size=9.6, weight="800", fill="#0369a1")

    # Open oak shelves above dishwasher (Y = 66..162, Z = 150 & 185 -> airy & zero corner clash!)
    for sy_s in [62, 102]:
        d.rect(68, sy_s, 94, 4, fill="#d6b084", stroke="#78350f", sw=1.2)
    d.text(115, 86, "2 åpne eikehyller", size=8.4, weight="700", fill="#78350f")
    d.text(115, 120, "(kopper/glass over oppv.)", size=7.6, weight="600", fill="#64748b")

    # Base cabinets along East wall (Y = 0..413 — 0 cm dødt rom!)
    # UNIFIED 125×60 LeMans corner cabinet: runs ALL THE WAY to north wall (Y = 0..127)!
    # Y = 0..60: blind section behind North bench (dashed amber inside light snitt!)
    d.rect(0, y_cnt + 3, 60, y_sok - (y_cnt + 3), fill="#fef9c3", stroke="#64748b", sw=1.4, opacity=0.75)
    d.rect(2, y_cnt + 5, 58, y_sok - (y_cnt + 7), fill="none", stroke="#d97706", sw=1.6, dash="5,3")
    d.text(30, 186, "LeMans", size=8.2, weight="800", fill="#92400e")
    d.text(30, 198, "blinddel", size=7.6, weight="700", fill="#b45309")
    d.text(30, 212, "(bak nordbenk)", size=6.8, weight="600", fill="#64748b")
    # Y = 60..67: 7 cm corner filler + Y = 67..127: 60 cm LeMans door + Y = 127..134: 7 cm filler
    d.rect(60, y_cnt + 3, 7, y_sok - (y_cnt + 3), fill="#e2e8f0", stroke="#64748b", sw=1.0)
    draw_cabinet_doors(d, 67, y_cnt + 3, 60, y_sok - (y_cnt + 3), n_doors=1, fill="#fef3c7", stroke="#d97706")
    d.text(97, 190, "LeMans*", size=9.0, weight="800", fill="#92400e")
    d.text(97, 204, "60 dør", size=8.2, weight="700", fill="#b45309")
    d.rect(127, y_cnt + 3, 7, y_sok - (y_cnt + 3), fill="#e2e8f0", stroke="#64748b", sw=1.0)

    draw_cabinet_doors(d, 134, y_cnt + 3, 60, y_sok - (y_cnt + 3), n_doors=1, fill="#dcfce7", stroke="#047857")
    d.text(164, 190, "60 OPPV.", size=9.2, weight="800", fill="#065f46")
    d.text(164, 204, "(Sigdal #2)", size=8.0, weight="600", fill="#059669")

    draw_cabinet_doors(d, 194, y_cnt + 3, 80, y_sok - (y_cnt + 3), n_doors=2, fill="#dcfce7", stroke="#047857")
    # Tap rising above sink centered at Y=234!
    d.line(234, y_cnt, 234, y_cnt - 24, stroke="#334155", sw=2.6)
    d.line(234, y_cnt - 24, 246, y_cnt - 20, stroke="#334155", sw=2.2)
    d.text(234, 190, "80 VASK", size=9.6, weight="800", fill="#065f46")
    d.text(234, 204, "(Sigdal #3)", size=8.2, weight="600", fill="#059669")

    # 30 cm Vinskap (Sigdal #9)
    d.rect(274, y_cnt + 3, 30, y_sok - (y_cnt + 3), fill="#1e293b", stroke="#be185d", sw=1.8)
    for wy_r in range(int(y_cnt + 16), int(y_sok - 8), 11):
        d.line(278, wy_r, 300, wy_r, stroke="#f472b6", sw=1.0)
    d.text(289, 196, "30 Vin", size=8.0, weight="800", fill="#fbcfe8", rotate=-90)

    # 80 cm Benkeskap (NYTT* #B) at Y = 304..384 + 20 cm uttrekksskap (384..404) + 9 cm foring mot sørvegg!
    draw_cabinet_doors(d, 304, y_cnt + 3, 80, y_sok - (y_cnt + 3), drawers=True, fill="#fef3c7", stroke="#d97706")
    d.text(344, 186, "80 Skap*", size=9.6, weight="800", fill="#92400e")
    d.text(344, 214, "(Nytt #B)", size=8.2, weight="600", fill="#b45309")

    d.rect(384, y_cnt + 3, 20, y_sok - (y_cnt + 3), fill="#fef3c7", stroke="#d97706", sw=1.6, dash="4,2")
    d.text(394, 196, "20*", size=8.2, weight="800", fill="#92400e")
    d.rect(404, y_cnt + 3, 9, y_sok - (y_cnt + 3), fill="#e2e8f0", stroke="#64748b", sw=1.2)

    # 80 cm OVERSKAP #3 (Sigdal #13 — 2 doors!) + 20 cm åpen flaskehylle* (Y=384..404) + 9 cm foring (Y=404..413)!
    d.rect(304, 0, 109, 20, fill="#f1f5f9", stroke="#94a3b8", sw=1.2, dash="5,3")
    draw_cabinet_doors(d, 304, y_top_hi, 80, y_up_bot - y_top_hi, n_doors=2, fill="#dcfce7", stroke="#047857")
    d.text(344, 52, "80 OVERSKAP #3", size=9.2, weight="800", fill="#065f46")
    d.text(344, 66, "2 dører (Sigdal #13)", size=8.0, weight="600", fill="#059669")
    # 20 cm open bottle/spice shelf directly aligned over 20 cm pull-out base cabinet!
    d.rect(384, y_top_hi, 20, y_up_bot - y_top_hi, fill="#fef3c7", stroke="#d97706", sw=1.6, dash="4,2")
    for hy_f in [y_top_hi + 15, y_top_hi + 30, y_top_hi + 45, y_top_hi + 60]:
        d.line(385, hy_f, 403, hy_f, stroke="#b45309", sw=1.3)
    d.text(394, 58, "20 hylle*", size=7.2, weight="800", fill="#92400e", rotate=-90)
    d.rect(404, y_top_hi, 9, y_up_bot - y_top_hi, fill="#e2e8f0", stroke="#64748b", sw=1.2)

    # Countertop + sokkel (all the way to Y=413!)
    d.rect(0, y_cnt, 413, 3.5, fill="#334155", stroke="#0f172a", sw=1.2)
    d.rect(0, y_sok, 413, 15, fill="#334155", stroke="#0f172a", sw=1.4)

    d.dim_v(-22, 0, H_CEIL, "245 cm", color="#0f172a", bold=True, left=True)
    d.dim_h(0, 60, H_CEIL + 24, "60 (blind)", color="#b45309", above=False)
    d.dim_h(60, 134, H_CEIL + 24, "60 dør + for.", color="#b45309", above=False)
    d.dim_h(134, 194, H_CEIL + 24, "60", color="#047857", above=False)
    d.dim_h(194, 274, H_CEIL + 24, "80 (senter)", color="#0369a1", bold=True, above=False)
    d.dim_h(274, 304, H_CEIL + 24, "30", color="#be185d", above=False)
    d.dim_h(304, 384, H_CEIL + 24, "80*", color="#b45309", above=False)
    d.dim_h(384, 404, H_CEIL + 24, "20*", color="#b45309", above=False)
    d.dim_h(404, 413, H_CEIL + 24, "9", above=False)


def main():
    W, H = 2640, 1840
    s_plan = 2.42
    s_elev = 2.35

    d_plan = Draw(ox=155, oy=375, scale=s_plan)
    d_nord = Draw(ox=1495, oy=245, scale=s_elev)
    d_ost = Draw(ox=1495, oy=990, scale=s_elev)

    build_plan_panel(d_plan)
    build_north_elevation(d_nord)
    build_east_elevation(d_ost)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="128" fill="#0f172a"/>',
        f'<rect x="0" y="122" width="{W}" height="6" fill="#059669"/>',
        f'<text x="54" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("MYRTEVEIEN 6 — DETALJPLAN KJØKKEN 1. ETG (100 % GJENBRUK AV 2020 SIGDAL-KJØKKEN)")}</text>',
        f'<text x="54" y="96" font-size="18.0" font-weight="500" fill="#a7f3d0">{esc("2020 Sigdal Scala Klassisk Hvit (14/14 deler: 13 skap + Røros VEGA 60 + sokkel gjenbrukes 100 %) • Låst Alt 1: 125×60 LeMans + 60 Frys + 80 Skuff + 20 Uttrekk • M ≈ 1:25")}</text>',

        # Section headers
        f'<text x="660" y="180" font-size="22" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("1. PLANTEGNING KJØKKEN (~16,8 m² • 410 × 413 cm)")}</text>',
        f'<text x="1985" y="180" font-size="21" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("2. OPPRISS NORDVEGG (410 × 245 cm) — 2×80 Overskap + 60 Mikro + 60 Kjøl")}</text>',
        f'<text x="1985" y="948" font-size="21" font-weight="800" fill="#0f172a" text-anchor="middle">{esc("3. OPPRISS ØSTVEGG (413 × 245 cm) — 80 Vask senter vindu + 30 Vin + 80 Overskap #3")}</text>',
        f'<line x1="1365" y1="158" x2="1365" y2="{H - 190}" stroke="#cbd5e1" stroke-width="2.2" stroke-dasharray="10,8"/>',
    ]

    svg.extend(d_plan.els)
    svg.extend(d_nord.els)
    svg.extend(d_ost.els)

    # Bottom summary & shopping list box
    by = H - 170
    svg.append(f'<rect x="54" y="{by}" width="{W - 108}" height="142" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>')
    # Legend pills
    svg.append(f'<rect x="82" y="{by + 20}" width="22" height="16" fill="#dcfce7" stroke="#047857" stroke-width="2"/>')
    svg.append(f'<text x="114" y="{by + 33}" font-size="14.5" font-weight="800" fill="#065f46">{esc("GRØNN = 100 % GJENBRUK 2020 (lev. 11.09.2020 • 14/14 deler: 13 Sigdal Scala-skap + Røros Hette VEGA 60 Stål + ~6,1 lm sokkel!)")}</text>')
    svg.append(f'<rect x="82" y="{by + 52}" width="22" height="16" fill="#fef3c7" stroke="#d97706" stroke-width="2" stroke-dasharray="5,2"/>')
    svg.append(f'<text x="114" y="{by + 65}" font-size="14.5" font-weight="800" fill="#92400e">{esc("GUL* = LÅST ALT 1 KOMPLETTERING: 60 Høyskap (frys/apparat) + 125×60 LeMans (NØ) + 80 Skuff + 20 Uttrekk + 20 Flaskehylle overskap (SØ)")}</text>')
    svg.append(f'<text x="82" y="{by + 98}" font-size="14.2" font-weight="700" fill="#1e293b">{esc("• Røros Hette VEGA 60 (fra 2020!) kobles på Ø160/flatt rør SKJULT I TAKET (bjelkelag Ø–V → ut østvegg) — klargjort for fremtidige takhøye skap! • Eksist. ~6,1 lm sokkel gjenbrukes.")}</text>')
    svg.append(f'<text x="82" y="{by + 126}" font-size="14.5" font-weight="800" fill="#047857">{esc("• Komplettering via Studio Sigdal Tønsberg (Halfdan Wilhelmsens allé 46) el. snekker (oppr. lev. 11.09.2020 / ref. Gulli 19542) • Kontrollmål skroghøyde før bestilling • ~200–250 k spart!")}</text>')
    svg.append("</svg>")

    out_svg = os.path.join(OUT_DIR, "plan_kjokken_sigdal_gjenbruk.svg")
    out_png = os.path.join(OUT_DIR, "plan_kjokken_sigdal_gjenbruk.png")
    out_pdf = os.path.join(OUT_DIR, "plan_kjokken_sigdal_gjenbruk.pdf")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    subprocess.run(["inkscape", out_svg, "--export-type=png", f"--export-filename={out_png}", "--export-width=2400"], check=True)
    subprocess.run(["inkscape", out_svg, "--export-type=pdf", f"--export-filename={out_pdf}"], check=True)
    print(f"Wrote {out_svg}, {out_png}, and {out_pdf}")


if __name__ == "__main__":
    main()
