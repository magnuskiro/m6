#!/usr/bin/env python3
"""M6 (#50) — KOMPLETT TEKNISK FØRINGSSETT (VVS, AVLØP, VBV, BALANSERT VENTILASJON, 400V EL & NETTVERK)
For alle 4 etasjer (Kjeller, 1. etg, 2. etg, Loft) + samlet 2×2 oversikt:
  - assets/images/drawings/plan_teknisk_kjeller.{svg,png}
  - assets/images/drawings/plan_teknisk_1etg.{svg,png}
  - assets/images/drawings/plan_teknisk_2etg.{svg,png}
  - assets/images/drawings/plan_teknisk_loft.{svg,png}
  - assets/images/drawings/plan_teknisk_alle4.{svg,png}

Alle 5 vertikale sjakter/akser er 100 % koordinat-synkronisert gjennom alle 4 plan:
  S1 (81, 272)  — Tørr-teknisk sjakt (Balansert ventilasjon + 400V El + Cat6A/UniFi): U.12 -> 1F Kott -> 2F Bod/Vask -> Loft
  S2 (410, 466) — Hoved våt-sjakt (110 mm soil + lufting over tak + KV/VV + VBV): U.11 -> 1F mønevegg -> 2F Bad -> Loft/tak
  S3 (690, 140) — NØ våt-sjakt (15 cm Leca våtvegg #96: 110 mm soil + KV/VV): U.04 Bad/U.03 Kjøkken -> 1F Bad & WC
  S4 (805, 960) — Kjøkken 1F våt-stikk (75 mm avløp + KV/VV): 1F Belfast-vask -> U.06 himling -> hovedavløp NØ
  S5 (182, 730) — Vannkappe-peis (28 mm Cu tur/retur): 1F H2O Peis -> U.11 Akkumulatortank (ved 95×55 pipe)
"""

import os
import subprocess
import sys

sys.path.insert(0, "/home/kiro/repos/m6/scripts")
from generate_vest_alternativer import PlanBuilder, esc
import generate_konsolidering as gk
import generate_kjeller_og_loft as gkl

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


class TechPlanBuilder(PlanBuilder):
    """PlanBuilder for tekniske tegninger: skjuler løs møblering, beholder vegger, våtrom, kjøkken og teknikk."""
    tech_mode = True

    def double_bed(self, *a, **kw): pass
    def single_bed(self, *a, **kw): pass
    def desk(self, *a, **kw): pass
    def wardrobe(self, *a, **kw): pass
    def sofa_l(self, *a, **kw): pass
    def coffee_table(self, *a, **kw): pass
    def tv_bench(self, *a, **kw): pass
    def armchair(self, *a, **kw): pass
    def dining_table(self, *a, **kw): pass

# Standard engineering color palette (high contrast, clean architectural readability)
C_SOIL   = "#92400e"   # Avløp / Soil (110 / 75 / 50 mm) — mørk brun
C_WATER  = "#0284c7"   # Tappevann (KV/VV rør-i-rør) — blå
C_VBV    = "#ea580c"   # Vannbåren varme / H2O Peis — oransje
C_SUPPLY = "#059669"   # Ventilasjon Tilluft (soverom/stuer) — grønn
C_EXH    = "#7c3aed"   # Ventilasjon Avtrekk (bad/WC/kjøkken/vask) — lilla
C_EL     = "#ca8a04"   # Strøm 400V / El-føring — gull/gul
C_NET    = "#0891b2"   # Nettverk / UniFi AP (Cat6A) — cyan


def add_poly_line(pb: PlanBuilder, pts, color, sw=2.6, dash=None, opacity=0.92):
    d_pts = " ".join(f"{'M' if i == 0 else 'L'} {pb.p(x, y)[0]:.1f} {pb.p(x, y)[1]:.1f}" for i, (x, y) in enumerate(pts))
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    pb.els.append(
        f'<path d="{d_pts}" fill="none" stroke="{color}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"{ds}/>'
    )


def add_node(pb: PlanBuilder, x, y, r, fill, stroke="#ffffff", sw=1.5, label="", lcol=None, dx=0, dy=-12, size=7.2):
    px, py = pb.p(x, y)
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    if label:
        pb.text(x + dx, y + dy, label, size=size, weight="800", fill=lcol or fill)


def add_shaft_badge(pb: PlanBuilder, x, y, code, sub, color, w=48, h=26):
    pb.rect(x - w / 2, y - h / 2, w, h, fill=color, stroke="#ffffff", sw=1.6, rx=4)
    pb.text(x, y + 3, code, size=8.0, weight="900", fill="#ffffff")
    if sub:
        pb.text(x, y + h / 2 + 11, sub, size=6.6, weight="800", fill=color)


def add_vent_valve(pb: PlanBuilder, x, y, kind="supply", label=""):
    col = C_SUPPLY if kind == "supply" else C_EXH
    px, py = pb.p(x, y)
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7.5" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>')
    if kind == "supply":
        pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.0" fill="{col}"/>')
    else:
        pb.els.append(f'<line x1="{px - 4.5:.1f}" y1="{py - 4.5:.1f}" x2="{px + 4.5:.1f}" y2="{py + 4.5:.1f}" stroke="{col}" stroke-width="1.8"/>')
        pb.els.append(f'<line x1="{px - 4.5:.1f}" y1="{py + 4.5:.1f}" x2="{px + 4.5:.1f}" y2="{py - 4.5:.1f}" stroke="{col}" stroke-width="1.8"/>')
    if label:
        pb.text(x, y - 13, label, size=6.6, weight="800", fill=col)


def add_ap(pb: PlanBuilder, x, y, label="UniFi AP"):
    px, py = pb.p(x, y)
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="#ecfeff" stroke="{C_NET}" stroke-width="1.8" stroke-dasharray="3,2"/>')
    pb.els.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{C_NET}"/>')
    pb.text(x, y + 20, label, size=6.8, weight="800", fill=C_NET)


def add_manifold(pb: PlanBuilder, x, y, label="VBV-fordeler"):
    pb.rect(x - 36, y - 11, 72, 22, fill="#fff7ed", stroke=C_VBV, sw=1.8, rx=3)
    pb.text(x, y + 3, label, size=6.8, weight="800", fill="#c2410c")


# =============================================================================
# 1. KJELLER (U. ETG) — TEKNISKE FØRINGER
# =============================================================================
def draw_tech_kjeller(pb: PlanBuilder):
    gkl.draw_konsolidering_kjeller(pb)

    # --- A. AVLØP / SOIL — TILPASSET 100 % TIL EKSISTERENDE RØR FRA BESTEFARS TEGNING (side_08.jpg)! ---
    # 1) Eksisterende 4" SOILRØR (hovedstamme): fra gl. nedløp bad (445, 250) rett ØNØ gjennom U.03 & U.04 og UT GJENNOM ØSTVEGGEN (858, 145) -> 2014 kloakk!
    add_poly_line(pb, [(445, 250), (650, 195), (674, 189), (858, 145), (960, 120)], C_SOIL, sw=4.4)
    pb.text(925, 108, "110 mm ut østvegg (2014) →", size=7.4, weight="800", fill=C_SOIL)
    pb.text(555, 210, "Eksist. 4\" soilrør", size=6.6, weight="800", fill=C_SOIL, rotate=-15)
    # 2) Eksisterende 4" SEMENTRØR samlestamme under gulv: U.08 SLUK (325, 895) -> diagonalt NNØ gjennom U.05/U.03 -> møter 4" soilrør ved (650, 195)!
    add_poly_line(pb, [(325, 895), (505, 540), (540, 466), (650, 195)], C_SOIL, sw=3.6)
    pb.text(468, 705, "Eksist. 4\" sementrør", size=6.6, weight="800", fill=C_SOIL, rotate=-63)
    # 3) Eksisterende grenrør fra U.11 SLUK (326, 540) rett østover til samlestammen (505, 540) + S2 (410, 466) rett inn ved gl. kjøkkennedløp (540, 466)!
    add_poly_line(pb, [(326, 540), (505, 540)], C_SOIL, sw=2.8)
    add_poly_line(pb, [(410, 466), (540, 466)], C_SOIL, sw=3.2)
    # 4) Nye tilkoblinger i U.03/U.04 våtvegg (X=667..682, #96) + S3 (674, 56 fra 1F Bad/WC) rett ned på hoved-soilrøret ved (674, 189)!
    add_poly_line(pb, [(674, 56), (674, 189)], C_SOIL, sw=3.4)
    add_poly_line(pb, [(633, 194), (650, 195)], C_SOIL, sw=2.6)                       # U.03 Kjøkken vask/oppvask rett på krysset!
    add_poly_line(pb, [(751, 95), (674, 145)], C_SOIL, sw=2.6)                        # U.04 Bad dusj -> S3
    add_poly_line(pb, [(718, 200), (674, 189)], C_SOIL, sw=2.6)                       # U.04 Bad WC -> hovedstamme
    add_poly_line(pb, [(714, 286), (674, 286), (674, 189)], C_SOIL, sw=2.6)           # U.04 Bad servant -> hovedstamme
    # 5) S4 kjøkkenavløp fra 1F (805, 960) i himling langs østveggen nordover -> kobles på hoved-soilrøret i U.04 ved (785, 162)!
    add_poly_line(pb, [(805, 960), (805, 162), (785, 162)], C_SOIL, sw=3.0, dash="10,4")
    # Separat overvann (2014) fra nedtrappet repos-sluk (-0,54 m) nordøstover!
    add_poly_line(pb, [(931, -93), (1010, -93), (1010, -210)], "#0369a1", sw=2.4, dash="6,4")
    pb.text(1010, -220, "Overvann (2014) ↑", size=7.0, weight="800", fill="#0369a1")
    pb.text(786, 700, "75 mm fra 1F kjøkken (S4)", size=6.6, weight="800", fill=C_SOIL, rotate=-90)

    # --- B. FELLES INNVENDIG GULVGRØFT SV -> U.11 & U.13 (klar av sluket 325,895!) ---
    # 1) Pigget inntaksgrop i SV-hjørnet av U.08 (X=48..106, Y=1038..1106) + felles 35 cm gulvgrøft langs X=248 (77 cm vest for sluket!)
    pb.rect(48, 1038, 58, 68, fill="#dbeafe", stroke="#0284c7", sw=1.8, dash="4,2", rx=3)
    pb.text(112, 1046, "SV-grop (Doyma + kveil)", size=6.6, weight="800", fill="#0369a1", anchor="start")
    # Shaded ~40 cm trench corridor through U.08 (clear of chimney 135..230 & >70 cm west of U.08 drain 325,895!)
    pb.rect(72, 1052, 196, 38, fill="#e0f2fe", stroke="#0284c7", sw=1.0, dash="5,3", opacity=0.45)
    pb.rect(230, 720, 38, 370, fill="#e0f2fe", stroke="#0284c7", sw=1.0, dash="5,3", opacity=0.45)
    pb.rect(60, 1106, 34, 114, fill="#e0f2fe", stroke="#0284c7", sw=1.0, dash="5,3", opacity=0.45)
    pb.text(262, 1102, "Felles gulvgrøft ~40 cm (klar av sluk): 32mm vann INN + 2× vann + 2× VBV + 2× strøm + 2× nett → U.13", size=5.9, weight="800", fill="#0369a1", anchor="middle")

    # 2) Ny 32 mm PE100 vannledning INN fra eksist. SV-trasé -> SV-grop -> felles grøft (X=248) -> U.11 Ford. Vann (395, 538)!
    add_poly_line(pb, [(-150, 1070), (76, 1070), (248, 1070), (248, 690), (395, 538)], C_WATER, sw=3.2)
    pb.text(-75, 1056, "Ny 32 mm PE100 vann INN (SV) →", size=7.2, weight="800", fill=C_WATER)

    # 3) 2× Tappevann / frostfri utekran sør UT fra U.11 -> felles gulvgrøft (X=256) -> SV-grop -> U.13 Sør-kjeller!
    add_poly_line(pb, [(395, 538), (256, 690), (256, 1078), (82, 1078), (82, 1235), (150, 1235)], C_WATER, sw=2.2, dash="6,3")
    pb.text(165, 1245, "2× Vann / utekran sør (U.13)", size=6.5, weight="800", fill=C_WATER, anchor="start")

    # 4) Øvrige tappevannskurser fra U.11 -> S2, S3 (Bad/Kjøkken) & S4
    add_poly_line(pb, [(395, 538), (410, 466)], C_WATER, sw=2.8)
    add_poly_line(pb, [(395, 538), (460, 415), (674, 415), (674, 56)], C_WATER, sw=2.6)
    add_poly_line(pb, [(395, 538), (460, 480), (805, 480), (805, 960)], C_WATER, sw=2.2, dash="7,4")

    # --- C. VANNBÅREN VARME (VBV) + H2O PEIS (S5) + VBV TUR/RETUR TIL U.13 SØR-KJELLER! ---
    # H2O Peis (S5) fra 1.etg rett ned til Akkumulatortank (184, 650) -> VP (186, 472) -> Ford. VBV (401, 646) -> S2 & sløyfer!
    add_poly_line(pb, [(182, 730), (184, 650), (186, 472), (256, 472)], C_VBV, sw=3.4)
    add_poly_line(pb, [(184, 650), (401, 646), (410, 466)], C_VBV, sw=3.0)
    # 2× VBV tur/retur varmerør UT via felles gulvgrøft (X=240) -> SV-grop -> gjennom sørvegg til U.13 Sør-kjeller!
    add_poly_line(pb, [(401, 646), (240, 690), (240, 1062), (70, 1062), (70, 1265), (150, 1265)], C_VBV, sw=2.4, dash="7,3")
    pb.text(165, 1272, "2× Varmerør VBV tur/retur (U.13)", size=6.5, weight="800", fill=C_VBV, anchor="start")
    # Gulvvarmesløyfer i kjeller (U.03/U.04/U.05/U.06/U.02)
    add_poly_line(pb, [(401, 646), (510, 646), (510, 880), (620, 880)], C_VBV, sw=2.0, dash="6,4")
    add_poly_line(pb, [(401, 646), (510, 415), (750, 415)], C_VBV, sw=2.0, dash="6,4")

    # --- D. BALANSERT VENTILASJON (fra aggregat i U.12 -> S1 opp + føringer i kjellerhimling!) ---
    # Tilluft (grønn) til U.05 Stue og U.06/U.07 Soverom
    add_poly_line(pb, [(89, 315), (89, 395), (495, 395), (495, 560), (610, 560)], C_SUPPLY, sw=2.4)
    add_poly_line(pb, [(495, 560), (495, 830), (640, 830)], C_SUPPLY, sw=2.4)
    add_vent_valve(pb, 610, 560, "supply", "Tilluft U.05")
    add_vent_valve(pb, 640, 830, "supply", "Tilluft U.06")
    # Avtrekk (lilla) fra U.04 Bad, U.03 Kjøkken, U.11 Våt-teknisk, U.08 Verksted & U.13 Sør-kjeller!
    add_poly_line(pb, [(89, 315), (320, 382), (755, 382), (755, 220)], C_EXH, sw=2.4)
    add_poly_line(pb, [(580, 382), (580, 145)], C_EXH, sw=2.0)
    add_poly_line(pb, [(320, 382), (320, 515), (320, 825), (320, 1210)], C_EXH, sw=2.2)
    add_vent_valve(pb, 755, 220, "exhaust", "Avtrekk Bad")
    add_vent_valve(pb, 580, 145, "exhaust", "Avtrekk Kjøk.")
    add_vent_valve(pb, 320, 515, "exhaust", "Avtrekk Tekn.")
    add_vent_valve(pb, 320, 825, "exhaust", "Avtrekk U.08")
    add_vent_valve(pb, 320, 1210, "exhaust", "Avtrekk U.13")

    # --- E. STRØM 400V (inntak nord 2018 -> El-tavle U.12 -> S1 opp + elbillader-trekkerør nord) + UNIFI STACK (2 AP-er i kjeller pga. betongvegg!) ---
    add_poly_line(pb, [(161, -240), (161, 47), (161, 266)], C_EL, sw=3.2, dash="10,4")
    pb.text(161, -252, "400V inntak (2018) + Elbillader ↑", size=7.4, weight="800", fill=C_EL)
    add_poly_line(pb, [(161, 285), (81, 272)], C_EL, sw=2.6)
    add_poly_line(pb, [(161, 330), (81, 272)], C_NET, sw=2.4)
    # Cat6A PoE+ til 2 kjeller-AP-er (på hver sin side av 26,5 cm betongvegg: øst U.05 + vest U.08!)
    add_poly_line(pb, [(161, 330), (480, 410), (575, 620)], C_NET, sw=2.0, dash="5,3")
    add_poly_line(pb, [(161, 330), (230, 440), (230, 820)], C_NET, sw=2.0, dash="5,3")
    # 2× Strømrør (gull) + 2× Nettverksrør Cat6A (cyan) fra U.12 via felles SV-grøft (X=262/266) -> U.13 Sør-kjeller!
    add_poly_line(pb, [(161, 285), (262, 430), (262, 1084), (88, 1084), (88, 1295), (150, 1295)], C_EL, sw=2.0, dash="6,3")
    add_poly_line(pb, [(161, 330), (266, 445), (266, 1088), (94, 1088), (94, 1318), (150, 1318)], C_NET, sw=1.9, dash="4,3")
    pb.text(165, 1300, "2× Strømrør (400V/16A) + 2× Nettverk Cat6A (U.13)", size=6.3, weight="800", fill="#a16207", anchor="start")
    add_ap(pb, 575, 620, "AP-K1 (Øst)")
    add_ap(pb, 230, 820, "AP-K2 (Vest)")

    # --- VERTICAL RISER BADGES (100 % IDENTICAL COORDS ON ALL 4 FLOORS!) ---
    add_shaft_badge(pb, 81, 272, "S1", "El+Vent OPP", C_EXH)
    add_shaft_badge(pb, 410, 466, "S2", "Våt/Soil OPP", C_WATER)
    add_shaft_badge(pb, 674, 56, "S3", "NØ Våt OPP", C_SOIL)
    add_shaft_badge(pb, 805, 960, "S4", "Kjøk. 1F NED", C_SOIL)
    add_shaft_badge(pb, 182, 730, "S5", "H2O Peis NED", C_VBV)


# =============================================================================
# 2. 1. ETASJE — TEKNISKE FØRINGER
# =============================================================================
def draw_tech_1etg(pb: PlanBuilder):
    gk.draw_konsolidering_floor1(pb)

    # --- A. AVLØP / SOIL (110 mm ned i S3 ved nordvegg bak WC/Vask-Tørk + 75 mm ned i S4 ved Belfast-vask) ---
    # S3 (674, 56) sitter 100 % skjult bak WC/Vask-Tørk mot nordvegg — rett ned i ny 15 cm Leca våtvegg (X=667..682) i kjeller!
    add_poly_line(pb, [(540, 80), (674, 56)], C_SOIL, sw=3.4)                         # WC sluse -> S3
    add_poly_line(pb, [(540, 195), (674, 195), (674, 56)], C_SOIL, sw=3.0)            # Dusj NV -> S3
    add_poly_line(pb, [(745, 56), (674, 56)], C_SOIL, sw=3.0)                         # Vask/Tørk -> S3
    add_poly_line(pb, [(810, 220), (810, 56), (674, 56)], C_SOIL, sw=3.0)             # Badekar -> S3
    add_poly_line(pb, [(740, 340), (674, 340), (674, 56)], C_SOIL, sw=2.8)            # Servant -> S3
    # Kjøkken 1.etg Belfast-vask + oppvask -> rett ned i S4 (805, 960)!
    add_poly_line(pb, [(805, 1040), (805, 960)], C_SOIL, sw=3.2)

    # --- B. TAPPEVANN (KV/VV) fra S3 til Bad/WC + frostfri utekran nord, og fra S4 til Kjøkken 1.etg ---
    add_poly_line(pb, [(674, 56), (674, 35), (520, 35), (520, -184)], C_WATER, sw=2.4, dash="6,3")
    pb.text(460, -184, "Frostfri utekran", size=7.0, weight="800", fill=C_WATER, anchor="end")
    add_poly_line(pb, [(674, 56), (540, 195)], C_WATER, sw=2.2)
    add_poly_line(pb, [(674, 56), (800, 180)], C_WATER, sw=2.2)
    add_poly_line(pb, [(805, 960), (805, 1020)], C_WATER, sw=2.4)

    # --- C. VANNBÅREN VARME (VBV-fordeler i Kott under trapp / ved S2 + H2O Peis S5 rett ned til Akkumulator!) ---
    add_poly_line(pb, [(410, 466), (110, 466), (110, 335)], C_VBV, sw=3.0)
    add_manifold(pb, 110, 335, "VBV-ford. 1F")
    # H2O Peis (S5) tur/retur rett ned i kjeller
    add_poly_line(pb, [(120, 745), (182, 730)], C_VBV, sw=3.6)
    pb.text(145, 712, "H2O Peis → S5", size=7.2, weight="800", fill="#c2410c")

    # --- D. BALANSERT VENTILASJON (fra S1 i Kott -> Tilluft i Stue, Spisestue, Sov • Avtrekk i Bad, WC, Kjøkken) ---
    # Tilluft (grønn) i bjelkelag/himling
    add_poly_line(pb, [(81, 272), (81, 560), (-120, 560)], C_SUPPLY, sw=2.6)          # Stue vest
    add_poly_line(pb, [(81, 560), (81, 950), (260, 950)], C_SUPPLY, sw=2.4)           # Spisestue
    add_poly_line(pb, [(81, 272), (350, 272), (350, 560), (650, 560)], C_SUPPLY, sw=2.4)  # Sov / Kontor 1F
    add_vent_valve(pb, -120, 560, "supply", "Tilluft Stue")
    add_vent_valve(pb, 260, 950, "supply", "Tilluft Spisestue")
    add_vent_valve(pb, 650, 560, "supply", "Tilluft Sov 1F")
    # Avtrekk (lilla) fra WC, Bad 1.etg og Kjøkken (grunnventilasjon)
    add_poly_line(pb, [(81, 272), (360, 240), (540, 100)], C_EXH, sw=2.2)             # WC
    add_poly_line(pb, [(360, 240), (720, 240)], C_EXH, sw=2.4)                        # Bad 1.etg
    add_poly_line(pb, [(360, 240), (360, 820), (680, 820)], C_EXH, sw=2.4)            # Kjøkken grunn-avtrekk
    add_vent_valve(pb, 540, 100, "exhaust", "Avtr. WC")
    add_vent_valve(pb, 720, 240, "exhaust", "Avtrekk Bad")
    add_vent_valve(pb, 680, 820, "exhaust", "Avtrekk Kjøk.")
    # Separat Ø160 kjøkkenhette-kanal rett ut gjennom øst-/sørvegg!
    add_poly_line(pb, [(605, 760), (866, 760)], "#4c1d95", sw=3.0, dash="6,3")
    pb.text(876, 764, "Ø160 Kjøkkenhette ut →", size=7.2, weight="800", fill="#4c1d95", anchor="start")

    # --- E. UNIFI WI-FI 7 (FORSKUTT SØR + VEST INNE + 2 UTE-AP: NORD-PORTAL & SYD-VERANDA!) ---
    add_poly_line(pb, [(81, 272), (390, 272), (390, -195)], C_NET, sw=2.0, dash="5,3")      # AP-UTE-N (Gårdsplass/garasje)
    add_poly_line(pb, [(81, 272), (-60, 580)], C_NET, sw=2.0, dash="5,3")                   # AP-1V (Veststue + NV/SV skifer)
    add_poly_line(pb, [(81, 272), (390, 272), (390, 920), (450, 920)], C_NET, sw=2.0, dash="5,3")  # AP-1S (Sør inne)
    add_poly_line(pb, [(450, 920), (433, 1175)], C_NET, sw=2.0, dash="5,3")                 # AP-UTE-S (Sørterrasse/hage)
    add_ap(pb, 390, -195, "AP-UTE-N (U7 Outdoor)")
    add_ap(pb, -60, 580, "AP-1V (Vest)")
    add_ap(pb, 450, 920, "AP-1S (Sør)")
    add_ap(pb, 433, 1175, "AP-UTE-S (U7 Outdoor)")

    # --- VERTICAL RISER BADGES ---
    add_shaft_badge(pb, 81, 272, "S1", "El+Vent GJENNOM", C_EXH)
    add_shaft_badge(pb, 410, 466, "S2", "Våt/Soil GJENNOM", C_WATER)
    add_shaft_badge(pb, 674, 56, "S3", "NØ Våt (stopper 1F)", C_SOIL)
    add_shaft_badge(pb, 805, 960, "S4", "Kjøk. 1F NED", C_SOIL)
    add_shaft_badge(pb, 182, 730, "S5", "H2O Peis NED", C_VBV)


# =============================================================================
# 3. 2. ETASJE — TEKNISKE FØRINGER
# =============================================================================
def draw_tech_2etg(pb: PlanBuilder):
    gk.draw_konsolidering_floor2(pb)

    # --- A. AVLØP / SOIL (Bad 2.etg rett i S2 + Bod/Vask 2.etg + klargjort 75 mm kjøkken-avløp/sluk mot Sov 2!) ---
    add_poly_line(pb, [(680, 440), (410, 466)], C_SOIL, sw=3.4)                       # Bad 2.etg WC/servant -> S2
    add_poly_line(pb, [(750, 520), (410, 466)], C_SOIL, sw=3.0)                       # Bad 2.etg dusj -> S2
    add_poly_line(pb, [(120, 340), (410, 340), (410, 466)], C_SOIL, sw=2.8)           # Bod/Vask 2.etg -> S2
    # Klargjort 75 mm avløp/sluk gjennom bad-vegg til Sov 2 (Alternativt kjøkken, blindet i vegg/gulv)
    add_poly_line(pb, [(410, 466), (620, 582), (620, 602)], C_SOIL, sw=2.8, dash="6,3")
    add_node(pb, 620, 602, 5.5, C_SOIL)

    # --- B. TAPPEVANN (KV/VV) fra S2 til Bad 2.etg, Bod/Vask 2.etg + klargjort kjøkken-stikk mot Sov 2! ---
    add_poly_line(pb, [(410, 466), (720, 470)], C_WATER, sw=2.6)
    add_poly_line(pb, [(410, 466), (120, 466), (120, 340)], C_WATER, sw=2.4)
    # Klargjort KV/VV rør-i-rør (blindet i veggboks mot Sov 2 / Alternativt kjøkken)
    add_poly_line(pb, [(642, 468), (642, 602)], C_WATER, sw=2.4, dash="6,3")
    add_node(pb, 642, 602, 5.5, C_WATER)
    pb.text(518, 611, "Klargjort kjøkken:", size=6.8, weight="800", fill=C_SOIL)
    pb.text(518, 623, "KV/VV + 75 mm sluk", size=6.6, weight="800", fill=C_WATER)

    # --- C. VANNBÅREN VARME (VBV-fordeler i Bod/Vask 2.etg ved S1, matet fra S2!) ---
    add_poly_line(pb, [(410, 466), (165, 466), (165, 320)], C_VBV, sw=3.0)
    add_manifold(pb, 165, 320, "VBV-ford. 2F")

    # --- D. BALANSERT VENTILASJON (fra S1 i Bod/Vask -> Tilluft alle soverom & TV-stue • Avtrekk Bad 2.etg & Bod/Vask) ---
    # Tilluft (grønn)
    add_poly_line(pb, [(81, 272), (380, 272), (660, 220)], C_SUPPLY, sw=2.4)          # Hovedsov
    add_poly_line(pb, [(81, 272), (81, 580), (-120, 580)], C_SUPPLY, sw=2.4)          # Vest-stue / hagestue
    add_poly_line(pb, [(81, 580), (220, 960)], C_SUPPLY, sw=2.4)                      # TV-stue / Spisestue 2F
    add_poly_line(pb, [(380, 272), (380, 720), (640, 720)], C_SUPPLY, sw=2.4)         # Sov 2
    add_poly_line(pb, [(380, 720), (380, 980), (640, 980)], C_SUPPLY, sw=2.4)         # Soverom 3
    add_vent_valve(pb, 660, 220, "supply", "Tilluft Hovedsov")
    add_vent_valve(pb, -120, 580, "supply", "Tilluft Hagestue")
    add_vent_valve(pb, 220, 960, "supply", "Tilluft Stue 2F")
    add_vent_valve(pb, 640, 720, "supply", "Tilluft Sov 2")
    add_vent_valve(pb, 640, 980, "supply", "Tilluft Sov 3")
    # Avtrekk (lilla)
    add_poly_line(pb, [(81, 272), (160, 370)], C_EXH, sw=2.2)                         # Bod/Vask 2F
    add_poly_line(pb, [(81, 272), (340, 490), (660, 490)], C_EXH, sw=2.4)             # Bad 2.etg
    add_vent_valve(pb, 160, 370, "exhaust", "Avtr. Vask")
    add_vent_valve(pb, 660, 490, "exhaust", "Avtrekk Bad 2F")

    # --- E. UNIFI WI-FI 7 (FORSKUTT NORD I 2. ETG — OVERLAPPER MOT 1. ETG SØR!) ---
    add_poly_line(pb, [(81, 272), (410, 220)], C_NET, sw=2.0, dash="5,3")                   # AP-2N (Nord — Hall/Hovedsov)
    add_poly_line(pb, [(81, 272), (360, 760)], C_NET, sw=1.8, dash="4,4", opacity=0.75)     # Opsjon trekkerør AP-2S (Sør)
    add_ap(pb, 410, 220, "AP-2N (Nord)")
    add_ap(pb, 360, 760, "AP-2S (opsjon)")

    # --- VERTICAL RISER BADGES ---
    add_shaft_badge(pb, 81, 272, "S1", "El+Vent GJENNOM", C_EXH)
    add_shaft_badge(pb, 410, 466, "S2", "Våt/Soil GJENNOM", C_WATER)


# =============================================================================
# 4. LOFT — TEKNISKE FØRINGER
# =============================================================================
def draw_tech_loft(pb: PlanBuilder):
    gkl.draw_konsolidering_loft(pb)

    # --- A. S2 FLYTTET I BJELKELAG OVER BAD 2.ETG UT I ØSTRE KNEVEGGSKOTT (100 % FRITT GULV PÅ LOFT!) ---
    # 110 mm kloakklufting i bjelkelag fra S2 (410, 466) -> østover ut i Kneveggskott øst (695, 466) -> isolert rett opp over tak!
    add_node(pb, 410, 466, 5.5, "#ffffff", stroke=C_SOIL, sw=2.0)
    add_poly_line(pb, [(410, 466), (695, 466), (695, 430)], C_SOIL, sw=3.0, dash="8,4")
    # Klargjort tappevann (KV/VV) + 75 mm avløp føres i bjelkelag til varm side av østre knevegg (frostsikkert, X=646)!
    add_poly_line(pb, [(410, 475), (646, 475)], C_WATER, sw=2.4, dash="6,3")
    add_node(pb, 646, 475, 5.5, C_WATER)
    add_node(pb, 646, 466, 5.0, C_SOIL)
    pb.text(552, 488, "S2 i bjelkelag over Bad 2F →", size=6.5, weight="800", fill=C_SOIL)
    pb.text(552, 500, "Klargjort KV/VV + 75 mm (varm knevegg)", size=6.5, weight="800", fill=C_WATER)

    # --- B. BALANSERT VENTILASJON (fra S1 -> føringer skjult i vestre kneveggskott til Trappehall, Loftsstue & Loftsrom Sør!) ---
    add_poly_line(pb, [(81, 272), (150, 272), (150, 960), (350, 960)], C_SUPPLY, sw=2.6)
    add_poly_line(pb, [(150, 272), (335, 272)], C_SUPPLY, sw=2.2)
    add_poly_line(pb, [(150, 560), (350, 560)], C_SUPPLY, sw=2.2)
    add_vent_valve(pb, 335, 272, "supply", "Tilluft Hall")
    add_vent_valve(pb, 350, 560, "supply", "Tilluft Loftsstue")
    add_vent_valve(pb, 350, 960, "supply", "Tilluft Loftsrom Sør")
    # Avtrekk / overstrømning fra Trappehall
    add_poly_line(pb, [(81, 272), (185, 360), (340, 360)], C_EXH, sw=2.2)
    add_vent_valve(pb, 340, 360, "exhaust", "Avtrekk Loft")
    pb.text(132, 680, "Vent.-kanaler skjult i vestre kneveggskott", size=7.4, weight="800", fill=C_SUPPLY, rotate=-90)

    # --- C. EL (UNDERFORDELING + SOLSKIFER/SOLCELLE TREKKERØR 50 mm TAK -> S1 -> KJELLER!) + UNIFI AP ---
    add_poly_line(pb, [(81, 272), (180, 272), (180, 920)], C_EL, sw=2.2, dash="8,4")
    add_poly_line(pb, [(81, 272), (240, 120)], C_EL, sw=2.6, dash="6,3")
    pb.text(240, 108, "50 mm Solskifer-rør (#106) → S1", size=7.2, weight="800", fill=C_EL)
    add_poly_line(pb, [(81, 272), (433, 560)], C_NET, sw=2.0, dash="5,3")
    add_ap(pb, 433, 560, "AP-L1 (Loft)")

    # --- VERTICAL RISER BADGES ---
    add_shaft_badge(pb, 81, 272, "S1", "El+Vent TOPP", C_EXH)
    add_shaft_badge(pb, 695, 412, "S2", "110 lufting TAK", C_SOIL)


# =============================================================================
# SVG WRAPPERS & LEGEND
# =============================================================================
def legend_footer(W, H):
    y1, y2, y3 = H - 86, H - 56, H - 24
    c1, c2, c3 = 88, int(W * 0.36), int(W * 0.68)
    items = [
        (C_SOIL,   "Avløp / Soil (110/75 mm + lufting tak)", c1, y1),
        (C_WATER,  "Tappevann KV/VV (rør-i-rør + utekran)",  c2, y1),
        (C_VBV,    "Vannbåren varme (VBV) + H2O Peis (S5)",  c3, y1),
        (C_SUPPLY, "Ventilasjon Tilluft (stuer/soverom)",    c1, y2),
        (C_EXH,    "Ventilasjon Avtrekk (bad/WC/kjøk/vask)", c2, y2),
        (C_EL,     "400V El + Solskifer-rør + UniFi AP",     c3, y2),
    ]
    out = [f'<rect x="58" y="{H - 116}" width="{W - 116}" height="104" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" rx="10"/>']
    for col, txt, x, y in items:
        out.append(f'<line x1="{x}" y1="{y - 5}" x2="{x + 36}" y2="{y - 5}" stroke="{col}" stroke-width="4.5" stroke-linecap="round"/>')
        out.append(f'<text x="{x + 46}" y="{y}" font-size="14.5" font-weight="700" fill="#1e293b">{esc(txt)}</text>')
    out.append(f'<line x1="82" y1="{y3 - 17}" x2="{W - 82}" y2="{y3 - 17}" stroke="#e2e8f0" stroke-width="1.2"/>')
    out.append(f'<text x="88" y="{y3}" font-size="13.5" font-weight="800" fill="#475569">{esc("Vertikale sjakter (100 % linjert Kjeller–Loft): S1=(81,272) El+Vent • S2=(410,466) Våt/Soil • S3=(674,56) NØ Våt • S4=(805,960) Kjøk. 1F • S5=(182,730) H2O Peis")}</text>')
    return out


def export_svg_png(svg_lines, name, png_w=1800):
    out_svg = os.path.join(OUT_DIR, f"{name}.svg")
    out_png = os.path.join(OUT_DIR, f"{name}.png")
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_lines))
    print(f"Wrote {out_svg}")
    subprocess.run(
        ["/usr/bin/inkscape", "--export-type=png", f"--export-width={png_w}", f"--export-filename={out_png}", out_svg],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"Exported {out_png}")


def write_single(name, title, subtitle, draw_fn, ox=520, oy=520, W=1920, H=2180):
    pb = TechPlanBuilder(ox=ox, oy=oy)
    draw_fn(pb)
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        '<defs><pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">'
        '<path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="0.9"/></pattern></defs>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.55"/>',
        f'<rect x="0" y="0" width="{W}" height="140" fill="#0f172a"/>',
        f'<rect x="0" y="134" width="{W}" height="6" fill="#0284c7"/>',
        f'<text x="58" y="58" font-size="34" font-weight="800" fill="#ffffff">{esc(title)}</text>',
        f'<text x="58" y="102" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc(subtitle)}</text>',
        f'<g transform="translate({W - 115}, 70)">'
        '<circle cx="0" cy="0" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="0,-22 10,13 0,5 -10,13" fill="#ffffff"/>'
        '<text x="0" y="27" font-size="13" font-weight="800" fill="#cbd5e1" text-anchor="middle">N</text></g>',
    ]
    svg.extend(pb.els)
    svg.extend(legend_footer(W, H))
    svg.append("</svg>")
    export_svg_png(svg, name, png_w=1800)


def write_all4():
    W, H = 3680, 4120
    panels = [
        ("KJELLER (U. ETG) — Våt-teknisk U.11 + Tørr-teknisk U.12 + Hovedstammer", draw_tech_kjeller, 520, 620),
        ("1. ETASJE — S1 Kott, S2 Mønevegg, S3 Bad/WC, S4 Kjøkken, S5 H2O Peis",  draw_tech_1etg,    2360, 560),
        ("2. ETASJE — S1 Bod/Vask (VBV-ford.), S2 Bad 2.etg, Vent. alle soverom", draw_tech_2etg,    520, 2560),
        ("LOFT — S1 El+Vent vestre skott • S2 lufting & vann ut i østre knevegg (fritt gulv!)", draw_tech_loft, 2360, 2560),
    ]
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#faf9f6"/>',
        f'<rect x="0" y="0" width="{W}" height="150" fill="#0f172a"/>',
        f'<rect x="0" y="142" width="{W}" height="8" fill="#0284c7"/>',
        f'<text x="64" y="64" font-size="42" font-weight="800" fill="#ffffff">{esc("M6 (#50) — TEKNISK FØRINGSPLAN ALLE 4 ETASJER (VVS • AVLØP • VBV • VENTILASJON • 400V EL • NETTVERK)")}</text>',
        f'<text x="64" y="114" font-size="22" font-weight="500" fill="#cbd5e1">{esc("100 % koordinat-synkroniserte vertikale sjakter (S1–S5) fra kjeller til loft • Tørr-teknisk U.12 under trapp • Våt-teknisk U.11 ved sluk")}</text>',
        f'<line x1="{W / 2}" y1="160" x2="{W / 2}" y2="{H - 130}" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="12,8"/>',
        f'<line x1="60" y1="2090" x2="{W - 60}" y2="2090" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="12,8"/>',
    ]
    headers = [(920, 205), (2760, 205), (920, 2145), (2760, 2145)]
    for (title, fn, ox, oy), (hx, hy) in zip(panels, headers):
        svg.append(f'<text x="{hx}" y="{hy}" font-size="26" font-weight="800" fill="#0f172a" text-anchor="middle">{esc(title)}</text>')
        pb = TechPlanBuilder(ox=ox, oy=oy)
        fn(pb)
        svg.extend(pb.els)
    svg.extend(legend_footer(W, H))
    svg.append("</svg>")
    export_svg_png(svg, "plan_teknisk_alle4", png_w=2400)


def main():
    write_single("plan_teknisk_kjeller", "M6 (#50) — TEKNISK FØRINGSPLAN: KJELLER (U. ETG)",
                 "Hovedavløp 110 mm (2014) • 1\" vanninntak vest • Tørr-teknisk U.12 (El/Vent/Nett) • Våt-teknisk U.11 (VP/VVB/Akk/Vann/VBV)",
                 draw_tech_kjeller, ox=520, oy=580)
    write_single("plan_teknisk_1etg", "M6 (#50) — TEKNISK FØRINGSPLAN: 1. ETASJE",
                 "S1 i Kott (VBV-ford. 1F) • S3 Bad/WC & frostfri utekran • S4 Kjøkken Belfast-vask • S5 H2O Peis • Ø160 kjøkkenhette ut",
                 draw_tech_1etg, ox=520, oy=520)
    write_single("plan_teknisk_2etg", "M6 (#50) — TEKNISK FØRINGSPLAN: 2. ETASJE",
                 "S1 i Bod/Vask (VBV-ford. 2F) • S2 Bad 2.etg (WC/dusj/servant) • Balansert ventilasjon (tilluft alle soverom, avtrekk bad/vask)",
                 draw_tech_2etg, ox=520, oy=520)
    write_single("plan_teknisk_loft", "M6 (#50) — TEKNISK FØRINGSPLAN: LOFT",
                 "S1 El+Vent i vestre kneveggskott • S2 ført i bjelkelag over Bad 2F ut i østre knevegg (110 mm lufting tak + klargjort KV/VV)",
                 draw_tech_loft, ox=530, oy=480)
    write_all4()


if __name__ == "__main__":
    main()
