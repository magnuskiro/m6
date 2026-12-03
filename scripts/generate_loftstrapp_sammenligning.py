#!/usr/bin/env python3
"""
Generate an exact 1:50 architectural comparison sheet for the 2. etg -> Loft staircase
in Myrteveien 6 (Konsolidering), comparing:
  - LØSNING A: Arkitektens U-svingtrapp i NV (utvidet øvre utstigning til X=3,05 m + dobbelt Velux takvindu)
  - LØSNING B: 90° L-svingtrapp i Hall / Repos 2.etg (X=2,40..4,63 m rett opp under mønet X=4,33 m)

Includes exact plan views (2. etg) AND exact trigonometric West->East cross-sections (32,7° roof,
35 cm insulated rafter build-up, 2,38 m ridge ceiling per Snitt A, 2,70 m floor-to-floor 2F->Loft).

Output:
  - assets/images/drawings/sammenligning_loftstrapp.svg
"""

import math
import os

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"
T_MAIN = math.tan(math.radians(32.7))

# Exact elevations from Snitt A (cm relative to terreng C+26.4 = 0):
Z_2F = 320.0          # C+29.6
Z_LOFT = 590.0        # C+32.3 (floor-to-floor 2F -> Loft = 270 cm!)
Z_EAVES = 612.0       # Outer eaves at X=0 (ridge at X=433 -> 890,0 cm = C+35.3)
Z_RIDGE_OUT = 890.0
Z_CEIL_RIDGE = 828.0  # Snitt A: 238 cm above Loft floor (590 + 238 = 828)
ROOF_VERT = 41.6      # 35 cm perpendicular insulated roof / cos(32.7°)
VELUX_GAIN = 36.0     # Recessed Velux skylight well vertical headroom boost


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def z_out(x: float) -> float:
    dx = abs(433.0 - x)
    return Z_RIDGE_OUT - dx * T_MAIN


def z_in(x: float) -> float:
    dx = abs(433.0 - x)
    return min(Z_CEIL_RIDGE, (Z_RIDGE_OUT - ROOF_VERT) - dx * T_MAIN)


def z_velux(x: float) -> float:
    dx = abs(433.0 - x)
    return min(Z_CEIL_RIDGE, (Z_RIDGE_OUT - ROOF_VERT + VELUX_GAIN) - dx * T_MAIN)


class Draw:
    def __init__(self):
        self.els = []

    def add(self, s: str):
        self.els.append(s)

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=1, dash=None, rx=0, opacity=1.0):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        r = f' rx="{rx}"' if rx else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{r}{op}/>')

    def line(self, x1, y1, x2, y2, stroke="#0f172a", sw=1.5, dash=None, opacity=1.0):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}{op}/>')

    def poly(self, pts, fill="none", stroke="#0f172a", sw=1.5, dash=None, opacity=1.0):
        pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.add(f'<polygon points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{op}/>')

    def path(self, d_str, fill="none", stroke="#0f172a", sw=1.5, dash=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d_str}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')

    def text(self, x, y, txt, size=14, weight="700", fill="#0f172a", anchor="middle", rotate=0):
        rot = f' transform="rotate({rotate} {x:.1f} {y:.1f})"' if rotate else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{rot}>{esc(txt)}</text>')

    def dim_v(self, x, y1, y2, label, color="#0f172a", side="right"):
        self.line(x, y1, x, y2, stroke=color, sw=1.8)
        self.line(x - 6, y1, x + 6, y1, stroke=color, sw=1.8)
        self.line(x - 6, y2, x + 6, y2, stroke=color, sw=1.8)
        ym = (y1 + y2) / 2.0
        dx = 10 if side == "right" else -10
        anc = "start" if side == "right" else "end"
        self.rect(x + (4 if side == "right" else -92), ym - 11, 88, 22, fill="#ffffff", stroke=color, sw=1.0, rx=4, opacity=0.92)
        self.text(x + (48 if side == "right" else -48), ym + 4, label, size=11.5, weight="800", fill=color)

    def dim_h(self, x1, x2, y, label, color="#0f172a"):
        self.line(x1, y, x2, y, stroke=color, sw=1.6)
        self.line(x1, y - 6, x1, y + 6, stroke=color, sw=1.6)
        self.line(x2, y - 6, x2, y + 6, stroke=color, sw=1.6)
        self.text((x1 + x2) / 2.0, y - 7, label, size=11.5, weight="800", fill=color)


def draw_plan_base(d: Draw, ox, oy, sc, title_sub):
    """Draw the exact NW+North corner of 2. etg (X=0..520, Y=0..445) at scale sc (px/cm)."""
    def px(x): return ox + x * sc
    def py(y): return oy + y * sc

    # Subtle room fills
    d.rect(px(21), py(21), 449 * sc, 229 * sc, fill="#f8fafc", stroke="none")              # Trapp + Hall/Repos
    d.rect(px(21), py(250), 286 * sc, 185 * sc, fill="#ecfdf5", stroke="none")             # Bod / Vask 4,3 m²
    d.rect(px(307), py(250), 163 * sc, 185 * sc, fill="#f1f5f9", stroke="none")            # Privat gang 2.etg
    d.rect(px(470), py(21), 85 * sc, 360 * sc, fill="#f0fdf4", stroke="none")              # Hovedsoverom (partial)

    # Outer walls (north Y=0..21, west X=0..21)
    d.rect(px(0), py(0), 555 * sc, 21 * sc, fill="#334155", stroke="#0f172a", sw=1.6)
    d.rect(px(0), py(0), 21 * sc, 445 * sc, fill="#334155", stroke="#0f172a", sw=1.6)
    # Interior walls (Bod/Vask Y=250, X=307, Y=435, Hovedsov X=470)
    d.rect(px(21), py(244), 292 * sc, 12 * sc, fill="#334155")
    d.rect(px(301), py(250), 12 * sc, 185 * sc, fill="#334155")
    d.rect(px(21), py(428), 292 * sc, 14 * sc, fill="#1e293b")
    d.rect(px(463), py(21), 14 * sc, 421 * sc, fill="#1e293b")
    d.rect(px(427), py(428), 50 * sc, 14 * sc, fill="#1e293b")

    # Existing north & west windows (M12×14: north 140..260, west Trapp 100..220, Bod 305..365)
    d.rect(px(140), py(3), 120 * sc, 15 * sc, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
    d.text(px(200), py(-10), "Nordvindu 120×140 (X=1,40..2,60)", size=10.5, weight="700", fill="#0369a1")
    d.rect(px(3), py(100), 15 * sc, 120 * sc, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
    d.rect(px(3), py(305), 15 * sc, 60 * sc, fill="#e0f2fe", stroke="#0284c7", sw=1.8)

    # Ridge centerline X=433 + 2,00 m headroom line X=342!
    d.line(px(433), py(-28), px(433), py(455), stroke="#0284c7", sw=2.0, dash="10,5")
    d.text(px(433), py(-35), "Møne X=4,33 (2,38 m loft)", size=10.5, weight="800", fill="#0369a1")
    d.line(px(342), py(0), px(342), py(455), stroke="#059669", sw=1.8, dash="6,4")
    d.text(px(342), py(468), "← 2,00 m fri loftshøyde starter her (X=3,42) →", size=10.5, weight="800", fill="#047857")

    # Room labels
    d.text(px(155), py(348), "Bod / Vask 4,3 m²", size=11.5, weight="700", fill="#475569")
    d.text(px(515), py(210), "Hovedsov", size=11, weight="700", fill="#475569", rotate=-90)
    d.text(px(388), py(348), "Gang 2.etg", size=11, weight="700", fill="#64748b")
    d.text(px(278), py(-48), title_sub, size=14, weight="800", fill="#0f172a")


def draw_plan_solution_a(d: Draw, ox, oy, sc):
    """LØSNING A: Arkitektens utvidede U-svingtrapp i NV (X=21..305) + dobbelt Velux takvindu (X=60..325)."""
    def px(x): return ox + x * sc
    def py(y): return oy + y * sc

    draw_plan_base(d, ox, oy, sc, "PLAN 2. ETG — Løsning A: U-svingtrapp i NV + dobbelt takvindu")

    # 1F->2F + 2F->Loft U-svingtrapp footprint (X=21..246 for 1F->2F, extended to X=305 on south run for Loft!)
    d.rect(px(21), py(21), 225 * sc, 223 * sc, fill="#e2e8f0", stroke="#334155", sw=1.8)
    # Extended upper loft run (X=246..305, Y=133..244)
    d.rect(px(246), py(133), 59 * sc, 111 * sc, fill="#fef3c7", stroke="#d97706", sw=2.0)

    # Draw 180° winder steps cleanly (north run + winder turn + extended south run to X=305)
    # North run (Y=21..126, X=115..246): 5 treads
    for x in [115, 141, 167, 193, 219]:
        d.line(px(x), py(21), px(x), py(126), stroke="#64748b", sw=1.2)
    # Center divider wall/balustrade (Y=126..136, X=115..246)
    d.rect(px(115), py(126), 131 * sc, 10 * sc, fill="#64748b")
    # Winder turn rays from center (115, 131) to west/north/south walls!
    cx_w, cy_w = 115, 131
    for tx, ty in [(65, 21), (21, 58), (21, 131), (21, 204), (65, 244)]:
        d.line(px(cx_w), py(cy_w), px(tx), py(ty), stroke="#64748b", sw=1.2)
    # South run (Y=136..244, X=115..305): 7 treads (incl. 2 extra east into Hall!)
    for x in [142, 169, 196, 223, 250, 277, 305]:
        d.line(px(x), py(136), px(x), py(244), stroke="#64748b", sw=1.2)

    # Walkline arrow (Start X=246 north -> West turn -> East exit at X=305!)
    d.path(f"M {px(246):.1f} {py(73):.1f} L {px(105):.1f} {py(73):.1f} A {58*sc:.1f} {58*sc:.1f} 0 0 0 {px(105):.1f} {py(190):.1f} L {px(302):.1f} {py(190):.1f}",
           stroke="#c2410c", sw=2.6)
    d.poly([(px(306), py(190)), (px(294), py(183)), (px(294), py(197))], fill="#c2410c", stroke="none")

    # Stacked DOUBLE VELUX SKYLIGHT footprint overhead (X=60..325, Y=21..244 — blue dashed!)
    d.rect(px(60), py(24), 265 * sc, 217 * sc, fill="#38bdf8", stroke="#0284c7", sw=2.4, dash="9,5", opacity=0.22)
    d.rect(px(60), py(24), 265 * sc, 217 * sc, fill="none", stroke="#0284c7", sw=2.2, dash="9,5")
    d.text(px(192), py(48), "DOBBELT TAKVINDU OVER TRAPP", size=10.5, weight="800", fill="#0369a1")
    d.text(px(192), py(62), "(Velux X=0,60..3,25 m → +36 cm høyde!)", size=9.5, weight="700", fill="#0369a1")

    # EI60 door on Y=250 (X=340..430)
    d.rect(px(305), py(244), 165 * sc, 12 * sc, fill="#c2410c")
    d.rect(px(340), py(243), 90 * sc, 14 * sc, fill="#ffffff")
    d.line(px(340), py(250), px(340), py(340), stroke="#334155", sw=2.2)
    d.path(f"M {px(340):.1f} {py(340):.1f} A {90*sc:.1f} {90*sc:.1f} 0 0 0 {px(430):.1f} {py(250):.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    d.text(px(385), py(236), "EI60 dør 2.etg", size=9.5, weight="800", fill="#c2410c")

    # Annotations
    d.text(px(276), py(155), "Utstikk", size=9.2, weight="800", fill="#b45309")
    d.text(px(276), py(169), "til X=3,05", size=9.2, weight="800", fill="#b45309")
    d.text(px(385), py(115), "Hall / Repos", size=12, weight="800", fill="#0f172a")
    d.text(px(385), py(132), "1,58 m bred øst", size=10, weight="700", fill="#475569")
    d.dim_h(px(21), px(305), py(280), "2,84 m øvre løp (ut til X=3,05)", color="#b45309")


def draw_plan_solution_b(d: Draw, ox, oy, sc):
    """LØSNING B: Egen 90° L-svingtrapp i Hall / Repos 2.etg (X=2,40..4,63 m -> rett under mønet X=4,33 m!)."""
    def px(x): return ox + x * sc
    def py(y): return oy + y * sc

    draw_plan_base(d, ox, oy, sc, "PLAN 2. ETG — Løsning B: 90° L-svingtrapp i Hall rett opp i mønet")

    # Main 1F->2F 180° U-svingtrapp (stays 100 % inside X=21..246, Y=21..244 — untouched!)
    d.rect(px(21), py(21), 225 * sc, 223 * sc, fill="#e2e8f0", stroke="#334155", sw=1.8)
    for x in [115, 141, 167, 193, 219]:
        d.line(px(x), py(21), px(x), py(126), stroke="#64748b", sw=1.1)
        d.line(px(x), py(136), px(x), py(244), stroke="#64748b", sw=1.1)
    d.rect(px(115), py(126), 131 * sc, 10 * sc, fill="#64748b")
    for tx, ty in [(65, 21), (21, 58), (21, 131), (21, 204), (65, 244)]:
        d.line(px(115), py(131), px(tx), py(ty), stroke="#64748b", sw=1.1)
    d.text(px(133), py(115), "180° svingtrapp", size=10.5, weight="800", fill="#334155")
    d.text(px(133), py(132), "1.etg ↔ 2.etg", size=10, weight="700", fill="#475569")
    d.text(px(185), py(212), "ANKOMST 2.etg →", size=9.2, weight="800", fill="#0369a1")

    # NEW 90° L-SVINGTRAPP OPP TIL LOFT in Hall / Repos (X=246..463, Y=21..244, flight width 90 cm!):
    # Run 1 along north wall (X=246..373, Y=21..111) + 90° winder NE (X=373..463, Y=21..111) + Run 2 south under ridge (X=373..463, Y=111..244)!
    d.poly([
        (px(246), py(21)), (px(463), py(21)), (px(463), py(244)),
        (px(373), py(244)), (px(373), py(111)), (px(246), py(111)),
    ], fill="#dcfce7", stroke="#059669", sw=2.2)
    # Run 1 treads (5 treads X=246..373)
    for x in [246, 271, 297, 322, 348, 373]:
        d.line(px(x), py(21), px(x), py(111), stroke="#047857", sw=1.2)
    # 90° winder turn (3 treads radiating from (373, 111))
    for tx, ty in [(415, 21), (463, 21), (463, 66)]:
        d.line(px(373), py(111), px(tx), py(ty), stroke="#047857", sw=1.2)
    # Run 2 treads (6 treads Y=111..244 directly under ridge X=433!)
    for y in [111, 133, 155, 178, 200, 222, 244]:
        d.line(px(373), py(y), px(463), py(y), stroke="#047857", sw=1.2)

    # Walkline arrow for L-stair
    d.path(f"M {px(248):.1f} {py(66):.1f} L {px(373):.1f} {py(66):.1f} A {45*sc:.1f} {45*sc:.1f} 0 0 1 {px(418):.1f} {py(111):.1f} L {px(418):.1f} {py(240):.1f}",
           stroke="#047857", sw=2.8)
    d.poly([(px(418), py(246)), (px(411), py(234)), (px(425), py(234))], fill="#047857", stroke="none")
    d.text(px(310), py(52), "OPP LOFT →", size=10.0, weight="800", fill="#047857")
    d.text(px(418), py(185), "UTSTIGNING", size=8.5, weight="800", fill="#065f46", rotate=-90)
    d.text(px(445), py(185), "MØNE (2,38 m!)", size=8.2, weight="800", fill="#047857", rotate=-90)

    # Free landing 134 × 133 cm (X=246..373, Y=111..244)
    d.rect(px(248), py(113), 123 * sc, 129 * sc, fill="#ffffff", stroke="#0284c7", sw=1.3, dash="5,4", opacity=0.75)
    d.text(px(310), py(168), "Fritt repos", size=11, weight="800", fill="#0369a1")
    d.text(px(310), py(184), "1,34 × 1,33 m", size=10, weight="700", fill="#0284c7")

    # EI60 door option 1 (Y=250 -> felles loft) + dashed option 2 (X=246 -> privat loft for 2.etg!)
    d.rect(px(313), py(244), 157 * sc, 12 * sc, fill="#c2410c")
    d.rect(px(270), py(243), 90 * sc, 14 * sc, fill="#ffffff")
    d.line(px(270), py(250), px(270), py(340), stroke="#334155", sw=2.2)
    d.path(f"M {px(270):.1f} {py(340):.1f} A {90*sc:.1f} {90*sc:.1f} 0 0 0 {px(360):.1f} {py(250):.1f}", stroke="#64748b", sw=1.4, dash="5,4")
    d.text(px(315), py(236), "EI60 (felles loft)", size=9.0, weight="800", fill="#c2410c")
    # Option 2 dashed line at X=246
    d.line(px(246), py(135), px(246), py(244), stroke="#ea580c", sw=2.5, dash="5,4")
    d.text(px(246), py(274), "Alt. EI60 her → privat loft 2.etg!", size=9.2, weight="800", fill="#ea580c")


def draw_section_base(d: Draw, ox, oy, sc, title_sub):
    """Draw exact West->East cross-section (X=0..520, Z=300..910) with 32,7° roof + 35 cm rafter build-up."""
    def sx(x): return ox + x * sc
    def sz(z): return oy - (z - 300.0) * sc

    # Sky & background grid
    d.rect(sx(-35), sz(915), 590 * sc, 625 * sc, fill="#f8fafc", stroke="#cbd5e1", sw=1.2)
    # Horizontal reference lines: 2F floor (320), Loft floor (590), 2,00 m above Loft (790), Ridge ceiling (828)
    d.line(sx(-25), sz(Z_2F), sx(545), sz(Z_2F), stroke="#94a3b8", sw=1.0, dash="4,4")
    d.line(sx(-25), sz(Z_LOFT), sx(545), sz(Z_LOFT), stroke="#94a3b8", sw=1.0, dash="4,4")
    d.line(sx(320), sz(Z_LOFT + 200), sx(545), sz(Z_LOFT + 200), stroke="#059669", sw=1.3, dash="6,4")
    d.text(sx(520), sz(Z_LOFT + 206), "2,00 m TEK17", size=9.5, weight="800", fill="#047857", anchor="end")

    # 2. etg floor slab (Z=290..320) & Loft floor slab (Z=560..590)
    d.rect(sx(0), sz(Z_2F), 540 * sc, 30 * sc, fill="#cbd5e1", stroke="#334155", sw=1.6)
    d.rect(sx(21), sz(Z_LOFT), 519 * sc, 30 * sc, fill="#cbd5e1", stroke="#334155", sw=1.6)
    # West outer wall (X=0..21, Z=300..612) & Hovedsov wall X=470 (Z=320..560)
    d.rect(sx(0), sz(Z_EAVES), 21 * sc, (Z_EAVES - 290) * sc, fill="#475569", stroke="#0f172a", sw=1.6)
    d.rect(sx(463), sz(560), 14 * sc, (560 - Z_2F) * sc, fill="#64748b", stroke="#334155", sw=1.2)
    d.text(sx(505), sz(440), "Hovedsov", size=10, weight="700", fill="#64748b")
    d.text(sx(505), sz(424), "2. etg", size=10, weight="700", fill="#64748b")

    # 32,7° ROOF ASSEMBLY (outer slope -40..433..545, inner sloped ceiling + flat 2,38 m collar beam!)
    roof_poly = [
        (sx(-35), sz(z_out(-35))),
        (sx(433), sz(Z_RIDGE_OUT)),
        (sx(545), sz(z_out(545))),
        (sx(545), sz(z_in(545))),
        (sx(470), sz(Z_CEIL_RIDGE)),
        (sx(396), sz(Z_CEIL_RIDGE)),
        (sx(21), sz(z_in(21))),
        (sx(0), sz(z_in(0))),
        (sx(-35), sz(z_out(-35) - 24)),
    ]
    d.poly(roof_poly, fill="#334155", stroke="#0f172a", sw=2.0)
    d.text(sx(433), sz(Z_RIDGE_OUT + 14), "Møne X=4,33 (C+35,3 • 32,7°)", size=11, weight="800", fill="#0f172a")
    d.text(sx(433), sz(Z_CEIL_RIDGE - 18), "Hanebjelke 2,38 m", size=10, weight="700", fill="#475569")

    # X=3,42 vertical 2,00 m headroom marker on loft
    d.line(sx(342), sz(Z_LOFT), sx(342), sz(Z_LOFT + 200), stroke="#059669", sw=1.5, dash="5,4")
    d.text(sx(342), sz(Z_LOFT - 46), "X=3,42", size=9.5, weight="800", fill="#047857")

    # Floor level labels
    d.text(sx(48), sz(Z_2F - 19), "2. etg gulv (C+29,6)", size=9.5, weight="800", fill="#1e293b", anchor="start")
    d.text(sx(536), sz(Z_LOFT + 8), "Loft (C+32,3)", size=9.5, weight="800", fill="#1e293b", anchor="end")
    d.text(sx(260), sz(930), title_sub, size=14, weight="800", fill="#0f172a")


def draw_section_solution_a(d: Draw, ox, oy, sc):
    """Exact West->East section of Løsning A showing U-stair + recessed double Velux skylight."""
    def sx(x): return ox + x * sc
    def sz(z): return oy - (z - 300.0) * sc

    draw_section_base(d, ox, oy, sc, "SNITT VEST → ØST — Løsning A: U-trapp i NV + dobbelt Velux takvindu")

    # Cut open Loft floor slab above stairwell (X=21..305)
    d.rect(sx(21), sz(Z_LOFT + 2), 284 * sc, 34 * sc, fill="#f8fafc", stroke="none")
    d.line(sx(305), sz(Z_LOFT), sx(305), sz(Z_LOFT - 30), stroke="#334155", sw=2.0)

    # RECESSED DOUBLE VELUX SKYLIGHT WELL (X=60..325 cut into the 35 cm roof!)
    d.poly([
        (sx(60), sz(z_in(60))),
        (sx(325), sz(z_in(325))),
        (sx(325), sz(z_velux(325))),
        (sx(60), sz(z_velux(60))),
    ], fill="#e0f2fe", stroke="#0284c7", sw=2.2)
    # Outer glass line
    d.line(sx(60), sz(z_velux(60) + 6), sx(325), sz(z_velux(325) + 6), stroke="#0284c7", sw=4.0)
    d.text(sx(150), sz(z_velux(150) + 52), "Dobbelt Velux takvindu (+36 cm høyde!)", size=11, weight="800", fill="#0369a1")

    # U-STAIR PROFILE:
    # Run 1 (background, lighter): X=246 (Z=320) going WEST up to X=85 (Z=445)
    pts_r1 = [(sx(246), sz(320))]
    for i in range(7):
        xa = 246 - i * 23.0
        xb = 246 - (i + 1) * 23.0
        za = 320 + i * 18.0
        zb = 320 + (i + 1) * 18.0
        pts_r1.extend([(sx(xa), sz(zb)), (sx(xb), sz(zb))])
    pts_r1.extend([(sx(21), sz(445)), (sx(21), sz(428)), (sx(85), sz(428)), (sx(246), sz(302))])
    d.poly(pts_r1, fill="#e2e8f0", stroke="#64748b", sw=1.4, opacity=0.85)
    d.text(sx(175), sz(342), "Løp 1 (bak, Ø→V)", size=9.5, weight="700", fill="#64748b")

    # Run 2 (foreground, bold orange): X=85 (Z=445) climbing EAST up to Loft exit X=305 (Z=590)!
    pts_r2 = [(sx(21), sz(445)), (sx(85), sz(445))]
    for i in range(8):
        xa = 85 + i * 27.5
        xb = 85 + (i + 1) * 27.5
        zb = 445 + (i + 1) * 18.125
        pts_r2.extend([(sx(xa), sz(zb)), (sx(xb), sz(zb))])
    pts_r2.extend([(sx(305), sz(570)), (sx(85), sz(425)), (sx(21), sz(425))])
    d.poly(pts_r2, fill="#fed7aa", stroke="#c2410c", sw=2.0)
    d.text(sx(198), sz(492), "Løp 2 (foran, V→Ø til X=3,05)", size=10, weight="800", fill="#9a3412")

    # EXACT HEADROOM CALLOUTS!
    # 1) At west turn X=85: 216 cm inside Velux (180 cm without!)
    d.dim_v(sx(85), sz(445), sz(z_velux(85)), "216 cm*", color="#0369a1", side="right")
    # 2) At mid return X=195: 214 cm inside Velux (178 cm without!)
    d.dim_v(sx(195), sz(518), sz(z_velux(195)), "214 cm*", color="#0369a1", side="right")
    # 3) At Loft exit X=305: 212 cm inside Velux (176 cm under normal roof!)
    d.dim_v(sx(305), sz(590), sz(z_velux(305)), "212 cm*", color="#d97706", side="right")
    # 4) Warning note for X=246 (unextended):
    d.text(sx(270), sz(312), "* Krever dobbelt Velux takvindu (uten takvindu er høyden kun 176–180 cm!).", size=10.5, weight="800", fill="#b45309")


def draw_section_solution_b(d: Draw, ox, oy, sc):
    """Exact West->East section of Løsning B showing 90° L-stair climbing straight under the ridge (X=4,33 m)."""
    def sx(x): return ox + x * sc
    def sz(z): return oy - (z - 300.0) * sc

    draw_section_base(d, ox, oy, sc, "SNITT VEST → ØST — Løsning B: 90° L-svingtrapp i Hall rett opp i mønet")

    # Cut open Loft floor slab ONLY over Hall/L-stair (X=246..463) — West stairwell stays closed on Loft (gives extra Loft storage!)
    d.rect(sx(246), sz(Z_LOFT + 2), 217 * sc, 34 * sc, fill="#f8fafc", stroke="none")
    d.line(sx(246), sz(Z_LOFT), sx(246), sz(Z_LOFT - 30), stroke="#334155", sw=2.0)
    d.line(sx(463), sz(Z_LOFT), sx(463), sz(Z_LOFT - 30), stroke="#334155", sw=2.0)

    # Note: Closed west loft floor above 1F->2F stairwell
    d.rect(sx(21), sz(Z_LOFT), 225 * sc, 30 * sc, fill="#cbd5e1", stroke="#334155", sw=1.6)
    d.text(sx(133), sz(445), "Hovedtrapp 1F ↔ 2F", size=10.5, weight="800", fill="#475569")
    d.text(sx(133), sz(428), "(slutter i 2. etg)", size=9.5, weight="600", fill="#64748b")
    d.text(sx(133), sz(610), "Kneloft / lagring", size=9.5, weight="700", fill="#64748b")

    # L-STAIR PROFILE:
    # Run 1 (along north wall, climbing EAST X=246 -> X=373, Z=320 -> 416):
    pts_b1 = [(sx(246), sz(320))]
    for i in range(5):
        xa = 246 + i * 25.4
        xb = 246 + (i + 1) * 25.4
        zb = 320 + (i + 1) * 19.3
        pts_b1.extend([(sx(xa), sz(zb)), (sx(xb), sz(zb))])
    pts_b1.extend([(sx(373), sz(398)), (sx(246), sz(302))])
    d.poly(pts_b1, fill="#bbf7d0", stroke="#059669", sw=1.8)
    d.text(sx(305), sz(342), "Løp 1 (V→Ø)", size=9.5, weight="800", fill="#065f46")

    # Run 2 (turning SOUTH under the ridge X=373..463, rising Z=416 -> 590 right toward viewer!):
    d.rect(sx(373), sz(590), 90 * sc, (590 - 416) * sc, fill="#86efac", stroke="#047857", sw=2.2)
    for k in range(1, 9):
        zy = 416 + k * 19.3
        if zy < 588:
            d.line(sx(373), sz(zy), sx(463), sz(zy), stroke="#047857", sw=1.1)
    d.text(sx(418), sz(505), "Løp 2", size=11, weight="800", fill="#064e3b")
    d.text(sx(418), sz(488), "(mot deg", size=9.2, weight="700", fill="#065f46")
    d.text(sx(418), sz(474), "under møne)", size=9.2, weight="700", fill="#065f46")

    # EXACT HEADROOM CALLOUTS (100 % UNDER NORMAL INSULATED ROOF — ZERO SPECIAL SKYLIGHT!):
    # 1) Start Run 1 (X=255): 408 cm!
    d.dim_v(sx(265), sz(335), sz(z_in(265)), "400 cm", color="#059669", side="left")
    # 2) Outer west edge of Loft exit (X=373): 220 cm!
    d.dim_v(sx(373), sz(590), sz(z_in(373)), "220 cm", color="#059669", side="left")
    # 3) Walkline center of Loft exit (X=418): 238 cm!
    d.dim_v(sx(428), sz(590), sz(z_in(428)), "238 cm!", color="#047857", side="right")

    d.text(sx(270), sz(312), "✓ Full TEK17-høyde (220–400 cm) under vanlig isolert tak — INGEN spesial-takvindu nødvendig!", size=10.5, weight="800", fill="#047857")


def main():
    W, H = 2640, 2280
    d = Draw()

    # Canvas & header
    d.rect(0, 0, W, H, fill="#faf9f6")
    d.rect(0, 0, W, 126, fill="#0f172a")
    d.rect(0, 120, W, 6, fill="#059669")
    d.text(58, 56, "M6 (#50) — KONTROLL OG SAMMENLIGNING AV LOFTSTRAPP (2. ETG → LOFT)", size=34, weight="800", fill="#ffffff", anchor="start")
    d.text(58, 96, "Eksakt trigonometrisk snittberegning mot 32,7°-taket (Snitt A: 2,70 m etasjehøyde • 35 cm takkonstruksjon • 2,38 m loftshøyde ved mønet)", size=18.5, weight="500", fill="#cbd5e1", anchor="start")

    # Vertical center divider
    d.line(W / 2, 148, W / 2, H - 245, stroke="#cbd5e1", sw=2.5, dash="10,8")

    # Left panel: Solution A
    d.rect(48, 150, 1236, 48, fill="#fff7ed", stroke="#fdba74", sw=1.8, rx=8)
    d.text(666, 181, "LØSNING A — Arkitektens U-svingtrapp i NV + dobbelt Velux takvindu (utstikk til X=3,05 m)", size=19, weight="800", fill="#9a3412")
    draw_plan_solution_a(d, ox=235, oy=315, sc=1.45)
    draw_section_solution_a(d, ox=265, oy=1965, sc=1.42)

    # Right panel: Solution B
    d.rect(1356, 150, 1236, 48, fill="#ecfdf5", stroke="#6ee7b7", sw=1.8, rx=8)
    d.text(1974, 181, "LØSNING B — 90° L-svingtrapp i Hall / Repos 2.etg (rett opp under mønet X=4,33 m)", size=19, weight="800", fill="#065f46")
    draw_plan_solution_b(d, ox=1545, oy=315, sc=1.45)
    draw_section_solution_b(d, ox=1575, oy=1965, sc=1.42)

    # Bottom comparison summary card
    y0 = H - 222
    d.rect(48, y0, W - 96, 186, fill="#ffffff", stroke="#cbd5e1", sw=2, rx=10)
    d.rect(48, y0, W - 96, 38, fill="#f1f5f9", stroke="#cbd5e1", sw=1.5, rx=10)
    d.text(72, y0 + 25, "SAMMENLIGNING AV LØSNINGENE (ALLE TALL KONTROLLREGNET MOT SNITT A & TEK17 § 12-14)", size=15.5, weight="800", fill="#0f172a", anchor="start")

    rows = [
        ("Fri takhøyde i loftstrappa",
         "212–216 cm KUN inne i dobbelt Velux takvindu (176–180 cm utenfor vindusnisjen!)",
         "220–400 cm under helt vanlig isolert 32,7°-tak — 238 cm rett ut på loftsgulvet!"),
        ("Påvirkning på fasade & tak",
         "Krever stort dobbelthøyt Velux takvindu på vesttaket over NV-trapperommet (endrer vesttaket)",
         "0 % fasadeendring — beholder eksakt 2 standard takvinduer vest + 4 øst & uendret nordvindu!"),
        ("Plassbruk i 2. etg & 1. etg",
         "Beholder 1,58 m bred øst-del av Hall/Repos, men øvre løp stikker 60 cm ut i Hall (X=3,05)",
         "Bruker nord/øst-hjørnet av Hall/Repos, beholder 1,34 × 1,33 m fritt repos foran 1F-trapp & 2F-dør"),
        ("2-mannsbolig (felles vs. privat loft)",
         "Loftet blir tilgjengelig direkte fra felles trappegang (kan ikke enkelt legges inni 2. etg-leilighet)",
         "Valgfritt: EI60 på Y=2,50 (felles loft) ELLER EI60 ved X=2,46 (100 % privat loft for 2. etg!)"),
    ]
    ry = y0 + 62
    for lbl, col_a, col_b in rows:
        d.text(72, ry, lbl + ":", size=14, weight="800", fill="#1e293b", anchor="start")
        d.text(395, ry, "A) " + col_a, size=13.5, weight="600", fill="#9a3412", anchor="start")
        d.text(1465, ry, "B) " + col_b, size=13.5, weight="700", fill="#065f46", anchor="start")
        ry += 32

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        *d.els,
        "</svg>",
    ]
    out = os.path.join(OUT_DIR, "sammenligning_loftstrapp.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
