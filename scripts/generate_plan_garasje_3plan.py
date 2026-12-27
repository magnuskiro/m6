#!/usr/bin/env python3
"""
Genererer skalert arkitekttegning (1:100) for fremtidig garasje (6,90 × 9,90 m, BYA 68,3 m²)
på Myrteveien 6 (Gnr 140 / Bnr 371, 3152 Tolvsrød, Tønsberg kommune) — ALLE 3 PLAN PÅ ÉN TEGNING:
  1. Kjeller / Underetasje (OK gulv +23,25 NN2000 • H = 2,35 m • Kjellerport NØ)
  2. 1. etasje / Hovedplan (OK gulv +25,85 NN2000 • H = 2,65 m • 2× 5m SUV + arbeidsbenk Ø + sykkelbod m/ dør SV)
  3. Loft / 2. etasje      (OK gulv +28,75 NN2000 • 32,7° tak lik hovedhus • Mønehøyde 2,44 m)
  + Tverrsnitt Vest → Øst (ekte DTM1-terrengfall) & teknisk nøkkeltabell.

Utdata:
  - assets/images/drawings/plan_garasje_alle3_plan.svg
  - assets/images/drawings/plan_garasje_alle3_plan.png
  - assets/images/drawings/plan_garasje_alle3_plan.pdf
"""

import math
import os
import subprocess

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

# Canvas (widescreen A3-proporsjon)
W, H = 2400, 1560

# Felles målestokk for alle 3 plan: 0,80 px/cm = 80 px/m!
# Garasje 6,90 m (552 px) × 9,90 m (792 px) — 3 planer ved siden av hverandre med god luft!
S = 0.80  # px per cm
GW = 690.0  # utv bredde V-Ø (cm)
GL = 990.0  # utv lengde N-S (cm)
WT = 25.0   # yttervegg tykkelse (cm)
DIV_Y = 725.0  # skillevegg nord-kant (cm fra nord); 20 cm tykk -> 725..745 cm! (44,8 m² garasje + 14,1 m² sykkelbod)
DIV_T = 20.0   # bærende skillevegg tykkelse (cm)


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class PlanDraw:
    def __init__(self, ox, oy, scale=S):
        self.ox = ox
        self.oy = oy
        self.s = scale
        self.els = []

    def px(self, x):
        return self.ox + x * self.s

    def py(self, y):
        return self.oy + y * self.s

    def add(self, raw):
        self.els.append(raw)

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=1.5, rx=0, dash=None, opacity=1.0):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' fill-opacity="{opacity}"' if opacity < 1.0 else ""
        rxa = f' rx="{rx}"' if rx else ""
        self.add(
            f'<rect x="{self.px(x):.1f}" y="{self.py(y):.1f}" width="{w*self.s:.1f}" height="{h*self.s:.1f}" '
            f'fill="{fill}"{op} stroke="{stroke}" stroke-width="{sw}"{da}{rxa}/>'
        )

    def line(self, x1, y1, x2, y2, stroke="#0f172a", sw=1.5, dash=None, opacity=1.0):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' stroke-opacity="{opacity}"' if opacity < 1.0 else ""
        self.add(
            f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" y2="{self.py(y2):.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}"{da}{op}/>'
        )

    def poly(self, pts, fill="none", stroke="none", sw=1.5, opacity=1.0, dash=None):
        pstr = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in pts)
        op = f' fill-opacity="{opacity}"' if opacity < 1.0 else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<polygon points="{pstr}" fill="{fill}"{op} stroke="{stroke}" stroke-width="{sw}"{da}/>')

    def circle(self, cx, cy, r, fill="none", stroke="#0f172a", sw=1.5, opacity=1.0):
        op = f' fill-opacity="{opacity}"' if opacity < 1.0 else ""
        self.add(f'<circle cx="{self.px(cx):.1f}" cy="{self.py(cy):.1f}" r="{r*self.s:.1f}" fill="{fill}"{op} stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, txt, size=12, weight="700", fill="#0f172a", anchor="middle", rot=0):
        tr = f' transform="rotate({rot} {self.px(x):.1f} {self.py(y):.1f})"' if rot else ""
        self.add(
            f'<text x="{self.px(x):.1f}" y="{self.py(y):.1f}" text-anchor="{anchor}" '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}"{tr}>{esc(txt)}</text>'
        )

    def dim_h(self, x1, x2, y, label, color="#334155"):
        self.line(x1, y, x2, y, stroke=color, sw=1.3)
        self.line(x1, y - 8, x1, y + 8, stroke=color, sw=1.5)
        self.line(x2, y - 8, x2, y + 8, stroke=color, sw=1.5)
        self.text((x1 + x2) / 2.0, y - 7, label, size=11.5, weight="800", fill=color)

    def dim_v(self, x, y1, y2, label, color="#334155", right=False):
        self.line(x, y1, x, y2, stroke=color, sw=1.3)
        self.line(x - 8, y1, x + 8, y1, stroke=color, sw=1.5)
        self.line(x - 8, y2, x + 8, y2, stroke=color, sw=1.5)
        tx = x + (16 if right else -12)
        self.text(tx, (y1 + y2) / 2.0, label, size=11.5, weight="800", fill=color, rot=-90)

    def win_v(self, x_wall, y1, y2, thick=WT):
        """Vindu i vertikal vegg (vest/øst)."""
        self.rect(x_wall, y1, thick, y2 - y1, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
        self.line(x_wall + thick / 2.0, y1, x_wall + thick / 2.0, y2, stroke="#0369a1", sw=1.8)

    def win_h(self, x1, x2, y_wall, thick=WT):
        """Vindu i horisontal vegg (nord/sør)."""
        self.rect(x1, y_wall, x2 - x1, thick, fill="#e0f2fe", stroke="#0284c7", sw=1.8)
        self.line(x1, y_wall + thick / 2.0, x2, y_wall + thick / 2.0, stroke="#0369a1", sw=1.8)

    def door_h(self, x1, x2, y_wall, thick, swing_dir="down", hinge="left", color="#0f172a"):
        """Slagdør i horisontal vegg (nord/sør)."""
        w = x2 - x1
        self.rect(x1, y_wall, w, thick, fill="#ffffff", stroke="none")
        hx = x1 if hinge == "left" else x2
        ox = x2 if hinge == "left" else x1
        hy = y_wall + thick if swing_dir == "down" else y_wall
        dy = w if swing_dir == "down" else -w
        self.line(hx, hy, hx, hy + dy, stroke=color, sw=2.6)
        # Swing arc
        pts = []
        for i in range(13):
            a = (math.pi / 2.0) * (i / 12.0)
            ax = hx + (w * math.cos(a) if hinge == "left" else -w * math.cos(a))
            ay = hy + (w * math.sin(a) if swing_dir == "down" else -w * math.sin(a))
            pts.append(f"{self.px(ax):.1f},{self.py(ay):.1f}")
        self.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="1.2" stroke-dasharray="4,3"/>')

    def garage_port_v(self, x_wall, y1, y2, thick=WT, color="#1d4ed8", label=None):
        """Isolert garasjeport i vest/øst-vegg."""
        self.rect(x_wall, y1, thick, y2 - y1, fill="#eff6ff", stroke=color, sw=2.2)
        self.line(x_wall + thick / 2.0, y1, x_wall + thick / 2.0, y2, stroke=color, sw=3.2)
        if label:
            self.text(x_wall - 14, (y1 + y2) / 2.0, label, size=10.2, weight="800", fill=color, rot=-90)

    def garage_port_h(self, x1, x2, y_wall, thick=WT, color="#ea580c", label=None, dash=None):
        """Isolert garasjeport i nord/sør-vegg."""
        self.rect(x1, y_wall, x2 - x1, thick, fill="#fff7ed", stroke=color, sw=2.2, dash=dash)
        self.line(x1, y_wall + thick / 2.0, x2, y_wall + thick / 2.0, stroke=color, sw=3.2, dash=dash)
        if label:
            self.text((x1 + x2) / 2.0, y_wall - 12, label, size=10.5, weight="800", fill=color)

    def draw_suv(self, cx, cy, length=500.0, width=200.0, open_doors=True, label="5,0 × 2,0 m SUV"):
        """Tegner skalert 5,00 × 2,00 m SUV (peker østover inn i garasjen) + åpne bildører!"""
        x0, y0 = cx - length / 2.0, cy - width / 2.0
        # Open doors (70 cm swing out on both sides!)
        if open_doors:
            # Front doors pivot near front-mid
            dx_p = x0 + length * 0.62
            # Left/North front door open 55 deg (~68 cm swing)
            self.poly([(dx_p, y0), (dx_p - 66, y0 - 62), (dx_p - 76, y0 - 54), (dx_p - 12, y0)],
                      fill="#bbf7d0", stroke="#059669", sw=1.3, opacity=0.80)
            # Right/South front door open 55 deg (~68 cm swing)
            self.poly([(dx_p, y0 + width), (dx_p - 66, y0 + width + 62), (dx_p - 76, y0 + width + 54), (dx_p - 12, y0 + width)],
                      fill="#bbf7d0", stroke="#059669", sw=1.3, opacity=0.80)
        # Main car body
        self.rect(x0, y0, length, width, fill="#ccfbf1", stroke="#0f766e", sw=2.2, rx=18)
        # Windshield & rear window (car faces East -> front at x0+length)
        self.poly([
            (x0 + length * 0.60, y0 + 18), (x0 + length * 0.74, y0 + 24),
            (x0 + length * 0.74, y0 + width - 24), (x0 + length * 0.60, y0 + width - 18)
        ], fill="#bae6fd", stroke="#0369a1", sw=1.2)
        self.poly([
            (x0 + length * 0.14, y0 + 24), (x0 + length * 0.25, y0 + 20),
            (x0 + length * 0.25, y0 + width - 20), (x0 + length * 0.14, y0 + width - 24)
        ], fill="#bae6fd", stroke="#0369a1", sw=1.2)
        # Side mirrors (+8 cm each side -> 2,16 m total)
        self.rect(x0 + length * 0.66, y0 - 9, 18, 9, fill="#0f766e", stroke="#0f766e", sw=1)
        self.rect(x0 + length * 0.66, y0 + width, 18, 9, fill="#0f766e", stroke="#0f766e", sw=1)
        self.text(cx - 20, cy + 4, label, size=11.0, weight="800", fill="#115e59")

    def draw_stair_h(self, x1, x2, y1, y2, steps=14, arrow_dir="left", label="OPP"):
        """Horisontal rett trapp med trinnlinjer og ganglinje-pil."""
        self.rect(x1, y1, x2 - x1, y2 - y1, fill="#fef3c7", stroke="#92400e", sw=1.8)
        dx = (x2 - x1) / float(steps)
        for i in range(1, steps):
            sx = x1 + i * dx
            self.line(sx, y1, sx, y2, stroke="#b45309", sw=1.0)
        ym = (y1 + y2) / 2.0
        self.line(x1 + 18, ym, x2 - 18, ym, stroke="#92400e", sw=2.0)
        if arrow_dir == "left":
            self.poly([(x1 + 14, ym), (x1 + 32, ym - 9), (x1 + 32, ym + 9)], fill="#92400e")
        else:
            self.poly([(x2 - 14, ym), (x2 - 32, ym - 9), (x2 - 32, ym + 9)], fill="#92400e")
        bw = max(96.0, len(label) * 7.8 + 18.0)
        self.rect((x1 + x2) / 2.0 - bw / 2.0, ym - 12, bw, 24, fill="#ffffff", stroke="#b45309", sw=1.1, rx=4)
        self.text((x1 + x2) / 2.0, ym + 4, label, size=9.4, weight="800", fill="#92400e")


def draw_shell(d: PlanDraw, wall_fill="#334155", div_wall=True, floor_north="#f8fafc", floor_south="#f1f5f9"):
    """Tegner yttervegger 690 × 990 cm + bærende skillevegg (Y=670..690)."""
    # Floor fills
    d.rect(WT, WT, GW - 2 * WT, DIV_Y - WT, fill=floor_north, stroke="none")
    d.rect(WT, DIV_Y + (DIV_T if div_wall else 0), GW - 2 * WT, GL - WT - (DIV_Y + (DIV_T if div_wall else 0)), fill=floor_south, stroke="none")
    # Outer walls (4 rects)
    d.rect(0, 0, GW, WT, fill=wall_fill, stroke="#0f172a", sw=1.6)              # Nord
    d.rect(0, GL - WT, GW, WT, fill=wall_fill, stroke="#0f172a", sw=1.6)        # Sør
    d.rect(0, 0, WT, GL, fill=wall_fill, stroke="#0f172a", sw=1.6)              # Vest
    d.rect(GW - WT, 0, WT, GL, fill=wall_fill, stroke="#0f172a", sw=1.6)        # Øst
    if div_wall:
        d.rect(WT, DIV_Y, GW - 2 * WT, DIV_T, fill="#475569", stroke="#0f172a", sw=1.5)


def build_kjeller(ox, oy):
    d = PlanDraw(ox, oy)
    # Title banner above plan
    d.rect(-45, -112, GW + 105, 58, fill="#0f172a", rx=8)
    d.rect(-45, -58, GW + 105, 5, fill="#ea580c")
    d.text(GW / 2.0 + 8, -87, "1. KJELLER / UNDERETASJE (1:100)", size=16.5, weight="800", fill="#ffffff")
    d.text(GW / 2.0 + 8, -68, "OK gulv +23,70 NN2000 • Fri takhøyde 2,35 m • BRA ~58 m² • 3,00 m port NØ", size=11.0, weight="600", fill="#fed7aa")

    # Earth-retaining shading outside west & south walls + half-buried east slope hiding basement!
    d.rect(-28, 0, 28, GL + 28, fill="#d6d3d1", opacity=0.55)
    d.rect(0, GL, GW, 28, fill="#d6d3d1", opacity=0.55)
    d.text(-14, GL / 2.0, "Motfylt terreng V (+25,8)", size=9.8, weight="700", fill="#57534e", rot=-90)

    draw_shell(d, wall_fill="#1e293b", div_wall=True, floor_north="#f8fafc", floor_south="#f1f5f9")

    # Anbefalt 3,00 × 2,15 m bred henger-kjellerport på NORDGAVLEN i NØ-hjørnet (X=355..655) + klargjort utsparing Ø!
    d.garage_port_h(355, 655, 0, thick=WT, color="#ea580c", label="Anbefalt: 3,00×2,15 m NØ-port (henger!)")
    d.garage_port_v(GW - WT, 45, 305, thick=WT, color="#94a3b8", label=None)
    d.text(GW + 16, 175, "Klargjort bjelke (økt skjuling Ø)", size=9.2, weight="700", fill="#64748b", rot=-90)

    # Østvinduer over terreng (østplen +23,25!)
    d.win_v(GW - WT, 460, 580)
    d.win_v(GW - WT, 850, 945)

    # DIREKTE DØR U.01 <-> TRAPPEN I ØST (X=575..665, Y=725..745) — 0 METER OMVEI GJENNOM U.02 BOD!
    d.door_h(575, 665, DIV_Y, DIV_T, swing_dir="up", hinge="right", color="#059669")

    # Trapp fra 1. etg Bod NED til flatt repos (X=575..665) rett ved døra inn til U.01 Garasjekjeller!
    # Trappeløp X=285 (topp i 1.etg) -> X=575 (bunn i kjeller, 14 opptrinn), flatt 90×95 cm repos X=575..665!
    d.draw_stair_h(285, 575, DIV_Y + DIV_T, DIV_Y + DIV_T + 90, steps=14, arrow_dir="left", label="OPP → 1. etg")
    # Flatt trapperepos / forstue rett ved døra inn i U.01 (X=575..665, Y=745..845)
    d.rect(575, DIV_Y + DIV_T, 90, 95, fill="#dcfce7", stroke="#15803d", sw=1.6, dash="4,3")
    d.text(620, DIV_Y + DIV_T + 46, "Repos", size=9.2, weight="800", fill="#166534")
    d.text(620, DIV_Y + DIV_T + 60, "0 m → U.01!", size=8.6, weight="800", fill="#059669")
    # Skillevegg/åpning mot lukket U.02 bod i vest (valgfri lettvegg/dør ved X=575, Y=835..965!)
    d.line(575, DIV_Y + DIV_T + 95, 575, GL - WT, stroke="#64748b", sw=1.4, dash="5,4")

    # U.01 innhold: tilhenger / traktor / lagerreoler + sluk m/ sandfang
    d.rect(28, 55, 62, 635, fill="#e2e8f0", stroke="#64748b", sw=1.4)
    d.text(59, 372, "Dekk- / materialreoler (60 cm)", size=9.6, weight="700", fill="#475569", rot=-90)
    d.rect(410, 90, 200, 420, fill="#ffedd5", stroke="#c2410c", sw=1.8, rx=10, dash="6,4")
    d.text(510, 285, "Tilhenger / båt /", size=10.5, weight="800", fill="#9a3412")
    d.text(510, 304, "hagetraktor / 3. bil", size=10.2, weight="700", fill="#c2410c")
    d.circle(475, 585, 14, fill="#bae6fd", stroke="#0284c7", sw=2.0)
    d.line(489, 585, GW + 25, 585, stroke="#0284c7", sw=2.2, dash="5,4")
    d.text(465, 618, "Sluk + grav.dren Ø (<+23,0)", size=9.5, weight="700", fill="#0369a1")
    # Grønn ganglinje fra repos rett inn i U.01 mot NØ-porten
    d.line(620, DIV_Y + DIV_T + 15, 620, 560, stroke="#059669", sw=2.0, dash="5,4")

    # Romtekst U.01
    d.text(245, 310, "U.01 GARASJEKJELLER", size=13.0, weight="800", fill="#0f172a")
    d.text(245, 332, "44,8 m² • 6,40 × 7,00 m", size=11.0, weight="700", fill="#475569")
    d.text(245, 352, "H = 2,35 m (under 250 mm dekke)", size=10.2, weight="600", fill="#64748b")

    # Romtekst U.02 (nå 100 % fri for gjennomgangstrafikk!)
    d.text(260, 888, "U.02 SØR-KJELLER / HOBBY (0 gjennomgang!)", size=11.0, weight="800", fill="#0f172a")
    d.text(260, 908, "12,5 m² skjermet bod • 5,45 × 2,20 m", size=10.0, weight="700", fill="#475569")
    d.text(260, 926, "Inngang rett fra trapperepos i øst", size=9.4, weight="600", fill="#64748b")

    # Målsettinger
    d.dim_h(0, GW, GL + 52, "6,90 m (utv.) • 6,40 m (innv.)", color="#0f172a")
    d.dim_v(-52, 0, DIV_Y, "7,25 m", color="#334155")
    d.dim_v(-52, DIV_Y, GL, "2,65 m", color="#334155")
    return d.els


def build_1etg(ox, oy):
    d = PlanDraw(ox, oy)
    d.rect(-45, -112, GW + 105, 58, fill="#0f172a", rx=8)
    d.rect(-45, -58, GW + 105, 5, fill="#10b981")
    d.text(GW / 2.0 + 8, -87, "2. 1. ETASJE — HOVEDPLAN (1:100)", size=16.5, weight="800", fill="#ffffff")
    d.text(GW / 2.0 + 8, -68, "OK gulv +26,30 NN2000 • H = 2,65 m • 2× 5m SUV + benk SØR + sykkelbod SV", size=11.0, weight="600", fill="#a7f3d0")

    draw_shell(d, wall_fill="#334155", div_wall=True, floor_north="#ffffff", floor_south="#f0fdf4")

    # 2 × 2,75 m brede × 2,40 m høye isolerte SUV-porter mot VEST — skjøvet nordover for 1,50 m arbeidsbenk-sone mot sør!
    # Nord-port P1: Y=40..315 (2,75 m); Midtpilar: Y=315..350 (0,35 m); Sør-port P2: Y=350..625 (2,75 m)!
    d.garage_port_v(0, 40, 315, thick=WT, color="#1d4ed8", label="Port P1: 2,75×2,40 m")
    d.garage_port_v(0, 350, 625, thick=WT, color="#1d4ed8", label="Port P2: 2,75×2,40 m")

    # Nordvinduer (2 × 120×140 som arkitektens fasade nordvest!) + dagslysvindu øst over verkstedsone!
    d.win_h(140, 260, 0)
    d.win_h(410, 530, 0)
    d.win_v(GW - WT, 540, 660)

    # Bod-vinduer (vest 120×140 mot tunet + øst 100×140!)
    d.win_v(0, 795, 915)
    d.win_v(GW - WT, 830, 930)

    # YTTERDØR BOD: HELT VEST PÅ SØRVEGGEN (X=48..148, Y=965..990) — rett inn i bod og videre rett inn i garasje!
    d.door_h(48, 148, GL - WT, WT, swing_dir="down", hinge="left", color="#059669")
    d.text(165, GL + 32, "← Dør SV: 4,0 m rett til grovinngang", size=10.5, weight="800", fill="#059669", anchor="start")

    # Innvendig dør 1.01 Garasje <-> 1.02 Bod flyttet 1,0 m øst (X=160..250) -> 1,35 m vegg rett innenfor Port P2 til slange/luft/støvsuger!
    d.door_h(160, 250, DIV_Y, DIV_T, swing_dir="down", hinge="left", color="#0f172a")

    # Veggstasjon rett innenfor Port P2 (X=30..152, Y=690..725): hageslange, trykkluft & vegghengt støvsuger!
    d.rect(30, DIV_Y - 35, 122, 35, fill="#e0f2fe", stroke="#0284c7", sw=1.6, rx=3)
    d.text(91, DIV_Y - 14, "Slange/luft/støvs.", size=8.6, weight="800", fill="#0369a1")

    # 0,65 m dyp ARBEIDSBENK MOT SØRVEGGEN AV BILDELEN (X=265..660, Y=660..725 = 3,95 m lang!) + skap/ladevegg Ø!
    d.rect(265, DIV_Y - 65, 395, 65, fill="#fde68a", stroke="#b45309", sw=2.0)
    d.text(462, DIV_Y - 28, "ARBEIDSBENK & VERKTØYVEGG (3,95 m × 65 cm)", size=10.2, weight="800", fill="#92400e")

    # Smale veggskap/ladere på østvegg (X=635..663) — fortsatt >1,05 m fri gang/arbeidsplass bak bilene!
    d.rect(635, 115, 28, 410, fill="#f1f5f9", stroke="#64748b", sw=1.3, dash="4,3")
    d.text(649, 320, "Skap / ladevegg Ø", size=9.0, weight="700", fill="#475569", rot=-90)
    d.rect(616, 165, 16, 26, fill="#10b981", stroke="#065f46", sw=1.2)
    d.rect(616, 465, 16, 26, fill="#10b981", stroke="#065f46", sw=1.2)

    # 2 fulle 5,00 × 2,00 m SUV-biler med åpne bildører!
    # Bil-lengde 500 cm: X = 55..555 (30 cm fra port, hele 1,10 m fri arbeids-/gangplass mot østveggen!)
    # P1 senter Y = 177,5 (52,5 cm fra nordvegg), P2 senter Y = 477,5 (1,00 m mellom bilene, 82,5 cm arbeidsplass foran 65 cm sørbenk!)
    d.draw_suv(305, 177.5, length=500.0, width=200.0, open_doors=True, label="P1: 5,0 × 2,0 m SUV")
    d.draw_suv(305, 477.5, length=500.0, width=200.0, open_doors=True, label="P2: 5,0 × 2,0 m SUV")

    # Klaring-notater (rene hvite piller)
    d.rect(92, 315, 256, 23, fill="#ffffff", stroke="#a7f3d0", sw=1.2, rx=4, opacity=0.96)
    d.text(220, 331, "1,00 m mellom biler — full døråpning!", size=10.0, weight="800", fill="#047857")
    d.rect(250, 616, 275, 22, fill="#ffffff", stroke="#fde68a", sw=1.2, rx=4, opacity=0.96)
    d.text(388, 631, "82 cm fri ståplass foran benk (m/ 2 biler inne!)", size=9.6, weight="800", fill="#92400e")
    d.text(596, 328, "1,10 m fri bak biler", size=9.6, weight="800", fill="#0369a1", rot=-90)

    # Stablet trapp i 1.02 Bod:
    #   - NED til Kjeller starter ved X=285 (kun 1,3 m rett fra SV-døra!) -> lander ved repos + direkte U.01-dør i øst!
    #   - OPP til Loft starter ved X=655 (SØ-hjørne) -> går rett over kjellertrappen opp til 2,44 m møne ved X=340!
    d.draw_stair_h(285, 655, DIV_Y + DIV_T, DIV_Y + DIV_T + 90, steps=16, arrow_dir="right", label="NED Kj. (→) / OPP Loft (←)")
    # Diskret ganglinje fra SV-dør (X=105) -> innvendig garasjedør (X=205) og rett til kjellertrapp (X=285)
    d.line(105, GL - WT - 10, 105, 848, stroke="#059669", sw=1.8, dash="4,3")
    d.line(105, 848, 205, 848, stroke="#059669", sw=1.8, dash="4,3")
    d.line(205, 848, 205, DIV_Y + 20, stroke="#059669", sw=1.8, dash="4,3")
    d.line(205, 800, 280, 800, stroke="#ea580c", sw=1.8, dash="4,3")

    # Sykkelstativer / ski / barnevogn langs sørvegg midt (X=340..560 — SØ-hjørnet fritt til loftstrapp!)
    d.rect(340, 912, 230, 48, fill="#dbeafe", stroke="#1d4ed8", sw=1.4, rx=4)
    d.text(455, 940, "Sykler (5–6) / ski / vogn", size=9.6, weight="700", fill="#1e3a8a")

    # Romtekst 1.02 Bod (helt rent i åpent felt under ganglinjen!)
    d.text(200, 882, "1.02 SYKKEL- & UTSTYRSBOD", size=10.8, weight="800", fill="#065f46")
    d.text(200, 901, "14,1 m² • 6,40 × 2,20 m", size=9.8, weight="700", fill="#047857")
    d.text(200, 919, "1,3 m til kjellertrapp • rett til bil", size=9.0, weight="600", fill="#065f46")

    # Målsettinger
    d.dim_h(0, GW, GL + 64, "6,90 m (utv.) • 6,40 m (5 m bil + 1,10 m fri sone Ø)", color="#0f172a")
    d.dim_v(GW + 42, 0, DIV_Y, "7,25 m (Garasje 44,8 m²)", color="#1d4ed8", right=True)
    d.dim_v(GW + 42, DIV_Y, GL, "2,65 m (Bod 14,1 m²)", color="#059669", right=True)
    return d.els


def build_loft(ox, oy):
    d = PlanDraw(ox, oy)
    d.rect(-45, -112, GW + 105, 58, fill="#0f172a", rx=8)
    d.rect(-45, -58, GW + 105, 5, fill="#3b82f6")
    d.text(GW / 2.0 + 8, -87, "3. LOFT / 2. ETASJE — A-TAKSTOLER (1:100)", size=16.5, weight="800", fill="#ffffff")
    d.text(GW / 2.0 + 8, -68, "OK gulv +29,20 • 32,7° tak (lik hovedhus) + 55 cm knevegg • Møne 2,44 m", size=11.0, weight="600", fill="#bfdbfe")

    # Outer roof silhouette (dashed overhang 35 cm)
    d.rect(-35, -35, GW + 70, GL + 70, fill="none", stroke="#94a3b8", sw=1.4, dash="7,5")

    draw_shell(d, wall_fill="#475569", div_wall=False, floor_north="#f8fafc", floor_south="#f8fafc")

    # Kott bak knevegger (A-takstoler: brukbart gulvrom X = 165..525 = 3,60 m bredde × 9,40 m = 33,8 m²!)
    KX1, KX2 = 165.0, 525.0
    d.rect(WT, WT, KX1 - WT, GL - 2 * WT, fill="#e2e8f0", stroke="#64748b", sw=1.6)
    d.rect(KX2, WT, GW - WT - KX2, GL - 2 * WT, fill="#e2e8f0", stroke="#64748b", sw=1.6)
    d.text((WT + KX1) / 2.0, GL / 2.0, "Kott / kaldt sidefelt (H < 1,25 m)", size=9.8, weight="700", fill="#475569", rot=-90)
    d.text((KX2 + GW - WT) / 2.0, GL / 2.0, "Kott / kaldt sidefelt (H < 1,25 m)", size=9.8, weight="700", fill="#475569", rot=-90)

    # H = 1,90 m ståhøyde-linjer (X = 261..429 = 1,68 m bredde i midten) + mønelinje (X = 345)
    d.line(261, WT, 261, GL - WT, stroke="#2563eb", sw=1.5, dash="6,4")
    d.line(429, WT, 429, GL - WT, stroke="#2563eb", sw=1.5, dash="6,4")
    d.line(345, WT, 345, GL - WT, stroke="#dc2626", sw=1.3, dash="10,4,2,4")
    d.text(345, 55, "Mønelinje (H = 2,44 m)", size=9.8, weight="800", fill="#dc2626")
    d.text(255, 210, "H=1,90", size=9.2, weight="700", fill="#2563eb", anchor="end")
    d.text(435, 210, "H=1,90", size=9.2, weight="700", fill="#2563eb", anchor="start")

    # Gavl-vinduer i nord & sør (120×110, sentrert under mønet!)
    d.win_h(285, 405, 0)
    d.win_h(285, 405, GL - WT)

    # 2 stk Velux takvinduer i takflate (vest & øst) for dagslys
    d.rect(180, 260, 72, 118, fill="#bae6fd", stroke="#0284c7", sw=1.8, dash="4,3")
    d.text(216, 323, "Velux", size=9.2, weight="800", fill="#0369a1")
    d.rect(438, 260, 72, 118, fill="#bae6fd", stroke="#0284c7", sw=1.8, dash="4,3")
    d.text(474, 323, "Velux", size=9.2, weight="800", fill="#0369a1")

    # Trappeåpning (X=340..585, Y=745..835 — rett over trappen i 1. etg Bod!) + rekkverk
    d.draw_stair_h(340, 585, DIV_Y + DIV_T, DIV_Y + DIV_T + 90, steps=12, arrow_dir="right", label="NED → 1. etg")
    d.line(340, DIV_Y + DIV_T - 2, 525, DIV_Y + DIV_T - 2, stroke="#0f172a", sw=2.6)
    d.line(340, DIV_Y + DIV_T + 92, 525, DIV_Y + DIV_T + 92, stroke="#0f172a", sw=2.6)

    # Eksempelmøblering: hjemmekontor / hobby / sesonglager
    d.rect(250, 95, 190, 70, fill="#dbeafe", stroke="#1d4ed8", sw=1.4, rx=5)
    d.text(345, 134, "Arbeidsbord / hjemmekontor", size=9.6, weight="700", fill="#1e3a8a")

    d.rect(210, 420, 270, 145, fill="#f1f5f9", stroke="#64748b", sw=1.4, rx=6, dash="5,4")
    d.text(345, 480, "L.01 LOFT / HOBBY / LAGER", size=12.5, weight="800", fill="#0f172a")
    d.text(345, 502, "33,8 m² gulv (3,60 × 9,40 m)", size=10.6, weight="700", fill="#334155")
    d.text(345, 522, "Måleverdig BRA ≥1,90 m: ~15,8 m²", size=10.0, weight="700", fill="#2563eb")
    d.text(345, 542, "Fullt isolerbart • 32,7° A-takstoler", size=9.6, weight="600", fill="#64748b")

    # Målsettinger
    d.dim_h(KX1, KX2, GL + 52, "3,60 m brukbart loftsrom (1,68 m ≥ 1,90 m)", color="#2563eb")
    d.dim_v(GW + 42, 0, GL, "9,90 m (utv. lengde)", color="#0f172a", right=True)
    return d.els


def build_section_and_notes():
    """Nederste rad: Tverrsnitt Vest -> Øst (ekte DTM1-koter) + Nøkkeltall & Byggteknisk oppsett."""
    els = []

    # --- VENSTRE HALVDEL: TVERRSNITT VEST -> ØST (x = 40..1240, y = 1135..1520) ---
    sx0, sy0, sw, sh = 40, 1135, 1200, 385
    els.append(f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="40" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{sx0}" y="{sy0+30}" width="{sw}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{sx0+18}" y="{sy0+26}" font-size="14.5" font-weight="800" fill="#ffffff">{esc("TVERRSNITT VEST → ØST (SKJEMATISK • EKTE DTM1-TERRENGFALL +25,8 → +23,25)")}</text>')

    # Coordinate helper for section: X_m in [-4..+11] (0..6.9 = garage), Z_m in [22.5..32.5]
    sc_x = 64.0  # px/m
    sc_z = 28.0  # px/m
    ox = sx0 + 340.0
    oz = sy0 + 362.0  # Z = 22.5 m

    def pt(xm, zm):
        return (ox + xm * sc_x, oz - (zm - 22.5) * sc_z)

    def poly_s(pts, fill, stroke="#0f172a", sw=1.6, op=1.0, dash=None):
        pstr = " ".join(f"{pt(x, z)[0]:.1f},{pt(x, z)[1]:.1f}" for x, z in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        els.append(f'<polygon points="{pstr}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    def line_s(x1, z1, x2, z2, stroke="#0f172a", sw=1.6, dash=None):
        p1, p2 = pt(x1, z1), pt(x2, z2)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    def txt_s(xm, zm, t, sz=10.5, w="700", fill="#0f172a", anc="middle"):
        p = pt(xm, zm)
        els.append(f'<text x="{p[0]:.1f}" y="{p[1]:.1f}" text-anchor="{anc}" font-size="{sz}" font-weight="{w}" fill="{fill}">{esc(t)}</text>')

    # Sky & terrain fill
    # Existing terrain sloping W->E: (-4.5, 26.0) -> (0, 25.8) -> (6.9, 23.8) -> (11.5, 23.0)
    poly_s([(-4.5, 22.5), (-4.5, 25.95), (0.0, 25.80), (0.0, 23.25), (6.9, 23.25), (11.5, 23.05), (11.5, 22.5)],
           "#dcfce7", stroke="none", op=0.65)
    # Gravel piazza west of garage
    line_s(-4.5, 25.95, 0.0, 25.80, stroke="#64748b", sw=3.0)
    txt_s(-2.3, 26.25, "Tunet / Piazza (+25,8)", sz=10.5, w="800", fill="#475569")
    # East lawn & NØ apron
    line_s(6.9, 23.25, 11.5, 23.05, stroke="#15803d", sw=2.6)
    txt_s(9.3, 23.60, "Østplen / NØ (+23,25)", sz=10.5, w="800", fill="#15803d")

    # Basement concrete structure (Z = 23.25 floor, 25.60 ceiling, 25.85 1F floor!)
    poly_s([(0.0, 23.0), (6.9, 23.0), (6.9, 25.85), (0.0, 25.85)], "#e2e8f0", stroke="#1e293b", sw=2.0)
    poly_s([(0.25, 23.25), (6.65, 23.25), (6.65, 25.60), (0.25, 25.60)], "#ffffff", stroke="#334155", sw=1.4)
    # 1. etg frame (Z = 25.85..28.75) + 55 cm knevegg (28.75..29.30) + 32.7 deg roof (ridge at 29.30 + 3.45*0.642 = 31.51!)
    Z_1F = 25.85
    Z_LOFT = 28.75
    Z_EAV = 29.30   # +3,45 m over 1. etg!
    Z_RID = 31.51   # +5,66 m over 1. etg!
    poly_s([(0.0, Z_1F), (6.9, Z_1F), (6.9, Z_EAV), (3.45, Z_RID), (0.0, Z_EAV)], "#ffffff", stroke="#0f172a", sw=2.0)
    # 1. etg floor/ceiling lines
    poly_s([(0.0, Z_LOFT - 0.25), (6.9, Z_LOFT - 0.25), (6.9, Z_LOFT), (0.0, Z_LOFT)], "#cbd5e1", stroke="#334155", sw=1.3)
    # Dark roof shell (+35 cm overhang)
    t_r = math.tan(math.radians(32.7))
    z_ov = Z_EAV - 0.35 * t_r
    poly_s([(-0.35, z_ov), (3.45, Z_RID), (7.25, z_ov), (7.25, z_ov + 0.30), (3.45, Z_RID + 0.30), (-0.35, z_ov + 0.30)],
           "#1e293b", stroke="#0f172a", sw=1.8)
    # A-takstol knee walls on loft (X=1.65 and X=5.25)
    line_s(1.65, Z_LOFT, 1.65, Z_LOFT + 1.28, stroke="#475569", sw=1.6)
    line_s(5.25, Z_LOFT, 5.25, Z_LOFT + 1.28, stroke="#475569", sw=1.6)
    # 2,40 m tall SUV garage door on West wall (X=0, Z=25.85..28.25)
    line_s(0.0, Z_1F, 0.0, Z_1F + 2.40, stroke="#1d4ed8", sw=4.2)
    txt_s(-0.25, Z_1F + 1.25, "Port 2,40 m", sz=9.8, w="800", fill="#1d4ed8", anc="end")
    # 2,15 m basement port indication on East/NE
    line_s(6.9, 23.25, 6.9, 25.40, stroke="#ea580c", sw=4.0, dash="5,3")
    txt_s(7.2, 24.45, "Kjellerport NØ (2,15 m)", sz=9.8, w="800", fill="#c2410c", anc="start")
    # Wall cabinets / EV chargers on east wall 1F (workbench is along south wall!)
    poly_s([(6.35, Z_1F + 1.10), (6.65, Z_1F + 1.10), (6.65, Z_1F + 2.15), (6.35, Z_1F + 2.15)], "#f1f5f9", stroke="#64748b", sw=1.2)

    # Labels inside section rooms
    txt_s(3.45, 24.55, "KJELLER • H = 2,35 m (+23,70)", sz=11.0, w="800", fill="#1e293b")
    txt_s(3.15, 27.35, "1. ETG GARASJE • H = 2,65 m (+26,30)", sz=11.0, w="800", fill="#065f46")
    txt_s(3.45, 29.85, "LOFT • Møne H = 2,44 m", sz=10.8, w="800", fill="#1d4ed8")
    txt_s(3.45, 32.05, "Møne +5,66 m (32,7° — lik hovedhuset, >3,2 m lavere!)", sz=10.5, w="800", fill="#0f172a")
    txt_s(7.35, Z_EAV + 0.10, "Gesims +3,45 m", sz=9.8, w="700", fill="#475569", anc="start")

    # --- HØYRE HALVDEL: NØKKELTALL & KONSTRUKSJON (x = 1265..2360, y = 1135..1520) ---
    nx0, ny0, nw, nh = 1265, 1135, 1095, 385
    els.append(f'<rect x="{nx0}" y="{ny0}" width="{nw}" height="{nh}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
    els.append(f'<rect x="{nx0}" y="{ny0}" width="{nw}" height="40" rx="10" fill="#0f172a"/>')
    els.append(f'<rect x="{nx0}" y="{ny0+30}" width="{nw}" height="10" fill="#0f172a"/>')
    els.append(f'<text x="{nx0+18}" y="{ny0+26}" font-size="14.5" font-weight="800" fill="#ffffff">{esc("NØKKELTALL, KONSTRUKSJON & PRAKTISKE FORDELER (6,90 × 9,90 m)")}</text>')

    rows = [
        ("AREAL & BYA:", "#0f172a", "Fotavtrykk 6,90 × 9,90 m = 68,3 m² BYA • Samlet gulvareal ca. 151 m² (Kjeller 58 + 1. etg 59 + Loft 34 m²)."),
        ("PLASSERING:", "#1d4ed8", "Vestvegg på linje med husets østvegg • 4,07 m fri klaring til ALT 4 (5,07 m til 2,10 m) • ~10,3 m til Myrteveien."),
        ("5 m SUV-BILER:", "#059669", "44,8 m² bil-/verksteddel • 2× 2,75×2,40 m isol. porter • 1,00 m mellom biler + 1,10 m fri bak bilene!"),
        ("BENK & SV-SONE:", "#b45309", "3,95 m × 65 cm sørbenk (82 cm ståplass) + 1,35 m vegg rett innenfor port P2 (hageslange, trykkluft, støvsuger)."),
        ("SYKKELBOD SV:", "#047857", "14,1 m² isolert bod mot sør m/ ytterdør SV + rett-frem boddør (kun 4,0 m til husets grovinngang!)."),
        ("STABLET TRAPP:", "#7c3aed", "Kjellertrapp starter 1,3 m fra SV-dør → lander på repos RETT ved dør inn i U.01 (0 m gjennom kjellerbod!)."),
        ("KJELLER & NØ:", "#ea580c", "250 mm betong/thermomur + 250 mm dekke • Anbefalt 3,00×2,15 m port i NORDGAVL NØ (0 m² på NØ-tomt + skjult Ø!)."),
        ("TAK & LOFT:", "#2563eb", "32,7° A-takstoler (eksakt lik hovedhuset!) + 55 cm knevegg → 2,44 m mønehøyde inne, 33,8 m² loftsrom, møne +5,66 m."),
        ("BYGGEFASE:", "#475569", "Kjeller + betongdekke tas i DP02 (grunnarbeid/stordriftsfordel) — treverk over dekke kan bygges selv i neste etappe!"),
    ]
    for i, (k, col, val) in enumerate(rows):
        ry = ny0 + 62 + i * 34.5
        els.append(f'<rect x="{nx0+18}" y="{ry-14}" width="138" height="22" rx="4" fill="{col}"/>')
        els.append(f'<text x="{nx0+87}" y="{ry+1}" text-anchor="middle" font-size="10.6" font-weight="800" fill="#ffffff">{esc(k)}</text>')
        els.append(f'<text x="{nx0+170}" y="{ry+1}" font-size="12.0" font-weight="600" fill="#1e293b">{esc(val)}</text>')

    return els


def main():
    els = []

    # Top header banner
    els.append(f'<rect x="0" y="0" width="{W}" height="96" fill="#0f172a"/>')
    els.append(f'<rect x="0" y="90" width="{W}" height="6" fill="#10b981"/>')
    els.append(f'<text x="40" y="46" font-size="30" font-weight="800" fill="#ffffff">{esc("FREMTIDIG GARASJE (6,90 × 9,90 m) — ALLE 3 PLAN + TVERRSNITT (1:100)")}</text>')
    els.append(f'<text x="40" y="76" font-size="15.5" font-weight="500" fill="#cbd5e1">{esc("Myrteveien 6 (Gnr 140 / Bnr 371, Tolvsrød) • Kjeller m/ NØ-port + 1. etg (44,8 m² bil/verksted m/ 3,95 m sørbenk & slange/luft-sone + 14,1 m² bod) + 32,7° loft")}</text>')

    # North Arrow top-right of banner
    nx, ny = W - 64, 48
    els.append(f'<circle cx="{nx}" cy="{ny}" r="26" fill="#1e293b" stroke="#94a3b8" stroke-width="1.8"/>')
    els.append(f'<polygon points="{nx},{ny-18} {nx+8},{ny+7} {nx},{ny+1} {nx-8},{ny+7}" fill="#ffffff"/>')
    els.append(f'<text x="{nx}" y="{ny+20}" text-anchor="middle" font-size="11" font-weight="800" fill="#38bdf8">N</text>')

    # 3 floor plans side by side (Nord OPP på alle 3!)
    # Plan width = 552 px, spacing = 780 px -> ox = 125, 920, 1715
    OY = 225
    els.extend(build_kjeller(125, OY))
    els.extend(build_1etg(920, OY))
    els.extend(build_loft(1715, OY))

    # Bottom row: Section + Engineering summary
    els.extend(build_section_and_notes())

    # Footer
    els.append(f'<text x="40" y="{H - 14}" font-size="12.2" font-weight="600" fill="#64748b">{esc("Myrteveien 6 • Garasje 6,90 × 9,90 m (BYA 68,3 m²) • Målestokk planer 1:100 • Nord = OPP • 4,07 m klaring til ALT 4 nordtilbygg • Koordineres med DP02")}</text>')

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">\n'
        f'  <rect width="{W}" height="{H}" fill="#f8fafc"/>\n'
        + "\n".join("  " + e for e in els)
        + "\n</svg>\n"
    )

    svg_path = os.path.join(OUT_DIR, "plan_garasje_alle3_plan.svg")
    png_path = os.path.join(OUT_DIR, "plan_garasje_alle3_plan.png")
    pdf_path = os.path.join(OUT_DIR, "plan_garasje_alle3_plan.pdf")

    with open(svg_path, "w") as f:
        f.write(svg)

    subprocess.run(["inkscape", svg_path, "--export-type=png", f"--export-filename={png_path}", f"--export-width={W}"], check=True)
    subprocess.run(["inkscape", svg_path, "--export-type=pdf", f"--export-filename={pdf_path}"], check=True)
    print(f"Generated:\n  {svg_path}\n  {png_path}\n  {pdf_path}")


if __name__ == "__main__":
    main()
