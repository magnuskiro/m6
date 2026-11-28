#!/usr/bin/env python3
"""
1:1 mathematical roof plan & west-facade comparison for Myrteveien 6 — ALTERNATIV 2 (11,66 m, 0 m south ext):
Shows why -50 cm cross-wing ridge collides with the original 1946 chimney on an 11,66 m house,
and compares the clean standard roof solutions (100% centered on 11,66 m, full chimney clearance):
  1. COLLISION:  Centered 3,33 | 5,00 | 3,33 m at -50 cm ridge (42,4°) -> south valley cuts right through chimney!
  2. UNBALANCED: Only way to clear chimney at -50 cm on 11,66 m -> huge 7,40 m wing (3,20 | 7,40 | 1,06 m), still tight!
  3. STANDARD A: 100% centered 3,63 | 4,40 | 3,63 m (parallel 32,7°, -1,37 m) -> +40 cm 3D clear (or 3,20|4,60|3,86 -> +57 cm!)
  4. STANDARD B: 100% centered 3,33 | 5,00 | 3,33 m (25° saltak -> +48 cm 3D / 20° -> +70 cm 3D!) -> full 5 m living room!

Output: assets/images/drawings/takskisse_alt2_pipeklaring.svg
"""

import math
import os
from xml.sax.saxutils import escape as esc

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"

L = 1166.0         # Existing main house length (0 m south extension!)
W_MAIN = 866.0     # Existing main house width
WEST_D = 280.0     # West cross-wing depth
ND = 250.0         # Alt 2 north extension (2,50 m)
Z_EAVES = 610.0
T_MAIN = math.tan(math.radians(32.7))
Z_RM = Z_EAVES + (W_MAIN / 2.0) * T_MAIN  # 888.0 cm

# Original 1946 2-flue brick chimney (X = 135..230 from west wall, Y = 720..775 from north wall)
CH_X1, CH_X2 = 135.0, 230.0
CH_Y1, CH_Y2 = 720.0, 775.0


def calc_metrics(wy1: float, cw: float, z_rw: float):
    wy2 = wy1 + cw
    wmid = wy1 + cw / 2.0
    t_w = (z_rw - Z_EAVES) / (cw / 2.0)
    pitch = math.degrees(math.atan(t_w))
    x_stop = (z_rw - Z_EAVES) / T_MAIN
    drop = Z_RM - z_rw

    val_s_135 = wy2 - (135.0 / x_stop) * (cw / 2.0)
    val_s_230 = wy2 - (230.0 / x_stop) * (cw / 2.0)

    vx, vy, vz = x_stop, -cw / 2.0, z_rw - Z_EAVES
    if val_s_135 < CH_Y1:
        z_nw = Z_EAVES + 135.0 * T_MAIN
        px, py, pz = 135.0, CH_Y1 - wy2, z_nw - Z_EAVES
        tp = max(0.0, min(1.0, (px * vx + py * vy + pz * vz) / (vx * vx + vy * vy + vz * vz)))
        d3d = math.sqrt((px - tp * vx) ** 2 + (py - tp * vy) ** 2 + (pz - tp * vz) ** 2)
        status = "OUTSIDE_S"
    elif wmid < CH_Y1 and val_s_230 > CH_Y2:
        z_se = z_rw - (CH_Y2 - wmid) * t_w
        px, py, pz = 230.0, CH_Y2 - wy2, z_se - Z_EAVES
        tp = max(0.0, min(1.0, (px * vx + py * vy + pz * vz) / (vx * vx + vy * vy + vz * vz)))
        d3d = math.sqrt((px - tp * vx) ** 2 + (py - tp * vy) ** 2 + (pz - tp * vz) ** 2)
        status = "INSIDE_S"
    else:
        d3d = -1.0
        status = "COLLIDES"
    return {
        "wy1": wy1, "wy2": wy2, "cw": cw, "wmid": wmid,
        "z_rw": z_rw, "drop": drop, "pitch": pitch, "x_stop": x_stop,
        "d3d": d3d, "status": status, "s_flank": L - wy2,
    }


def draw_panel(px: float, py: float, pw: float, ph: float, cfg: dict):
    els = []
    accent = cfg["accent"]
    bg_hdr = cfg["bg_hdr"]
    m = calc_metrics(cfg["wy1"], cfg["cw"], cfg["z_rw"])

    # Card frame & header
    els.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#ffffff" stroke="{accent}" stroke-width="2.5" rx="12"/>')
    els.append(f'<rect x="{px}" y="{py}" width="{pw}" height="68" fill="{bg_hdr}" stroke="{accent}" stroke-width="2" rx="12"/>')
    els.append(f'<rect x="{px + 1}" y="{py + 52}" width="{pw - 2}" height="17" fill="{bg_hdr}"/>')
    els.append(f'<line x1="{px}" y1="{py + 68}" x2="{px + pw}" y2="{py + 68}" stroke="{accent}" stroke-width="1.8"/>')
    els.append(f'<text x="{px + 20}" y="{py + 30}" font-size="19.5" font-weight="800" fill="{accent}">{esc(cfg["title"])}</text>')
    els.append(f'<text x="{px + 20}" y="{py + 54}" font-size="13.5" font-weight="600" fill="#334155">{esc(cfg["subtitle"])}</text>')

    # -------------------------------------------------------------------------
    # LEFT HALF: 1:1 TOP-DOWN ROOF PLAN (North = Left, South = Right, East = Top, West = Bottom)
    # -------------------------------------------------------------------------
    sc = 0.34
    ox = px + 115.0   # Y = 0 (North wall) -> -250*0.34 = -85 -> left edge at px+30; right edge at px+115+396=px+511
    oy = py + 116.0   # X = 866 (East wall) -> bottom edge (-280) at py+116+390=py+506!

    def pt(x_h, y_p):
        return (ox + y_p * sc, oy + (W_MAIN - x_h) * sc)

    def rpoly(pts, fill, stroke="#0f172a", sw=1.8, dash=None, opacity=1.0):
        pstr = " ".join(f"{pt(x, y)[0]:.1f},{pt(x, y)[1]:.1f}" for x, y in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        els.append(f'<polygon points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}{op}/>')

    def rline(x1, y1, x2, y2, stroke="#0f172a", sw=2.2, dash=None):
        p1, p2 = pt(x1, y1), pt(x2, y2)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        els.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    els.append(f'<text x="{px + 24}" y="{py + 98}" font-size="13" font-weight="800" fill="#475569">TAKPLAN 1:1 (Nord ← → Sør • Vest ↓)</text>')

    # Main roof (0..866, 0..1166)
    rpoly([(0, 0), (W_MAIN, 0), (W_MAIN, L), (0, L)], "#334155")
    # Alt 2 North extension roof (X = 231..866, Y = -250..0)
    rpoly([(231, -ND), (W_MAIN, -ND), (W_MAIN, 0), (231, 0)], "#475569")
    rline(548.5, -ND, 548.5, 0, stroke="#e2e8f0", sw=2.0)

    # Cross-wing roof footprint & valley triangle
    wy1, wy2, wmid, xs = m["wy1"], m["wy2"], m["wmid"], m["x_stop"]
    cw_fill = "#1e293b" if m["status"] != "COLLIDES" else "#450a0a"
    rpoly([(-WEST_D, wy1), (0, wy1), (xs, wmid), (0, wy2), (-WEST_D, wy2)], cw_fill)

    # Optional secondary comparison dashed outline
    if cfg.get("alt_overlay"):
        ao = calc_metrics(*cfg["alt_overlay"])
        rline(0, ao["wy2"], ao["x_stop"], ao["wmid"], stroke="#a7f3d0", sw=2.2, dash="5,3")
        rline(0, ao["wy1"], ao["x_stop"], ao["wmid"], stroke="#a7f3d0", sw=1.8, dash="5,3")
        rline(-WEST_D, ao["wmid"], ao["x_stop"], ao["wmid"], stroke="#a7f3d0", sw=1.8, dash="5,3")

    # Main ridge (white)
    rline(W_MAIN / 2.0, 0, W_MAIN / 2.0, L, stroke="#ffffff", sw=2.6)
    # Cross-wing ridge (bright green)
    rline(-WEST_D, wmid, xs, wmid, stroke="#34d399", sw=2.6)
    # North & south valleys (cyan, or red if colliding)
    val_col = "#f87171" if m["status"] == "COLLIDES" else "#38bdf8"
    rline(0, wy1, xs, wmid, stroke="#38bdf8", sw=2.4, dash="5,3")
    rline(0, wy2, xs, wmid, stroke=val_col, sw=2.8, dash="5,3")

    # Existing chimney (bright orange)
    rpoly([(CH_X1, CH_Y1), (CH_X2, CH_Y1), (CH_X2, CH_Y2), (CH_X1, CH_Y2)], "#ea580c", stroke="#fef3c7", sw=2.2)

    # Collision X marker if colliding
    if m["status"] == "COLLIDES":
        pc = pt(182, 748)
        els.append(f'<circle cx="{pc[0]:.1f}" cy="{pc[1]:.1f}" r="18" fill="none" stroke="#ef4444" stroke-width="3.2"/>')
        els.append(f'<line x1="{pc[0]-12:.1f}" y1="{pc[1]-12:.1f}" x2="{pc[0]+12:.1f}" y2="{pc[1]+12:.1f}" stroke="#ef4444" stroke-width="3.2"/>')
        els.append(f'<line x1="{pc[0]+12:.1f}" y1="{pc[1]-12:.1f}" x2="{pc[0]-12:.1f}" y2="{pc[1]+12:.1f}" stroke="#ef4444" stroke-width="3.2"/>')

    # Clean interior labels strictly inside dark roofs
    p_m = pt(W_MAIN / 2.0 + 38, L - 25)
    els.append(f'<text x="{p_m[0]:.1f}" y="{p_m[1]:.1f}" font-size="11.5" font-weight="700" fill="#f8fafc" text-anchor="end">Hovedmøne (8,88 m)</text>')
    p_ne = pt(720, -ND / 2.0)
    els.append(f'<text x="{p_ne[0]:.1f}" y="{p_ne[1]:.1f}" font-size="10.5" font-weight="700" fill="#e2e8f0" text-anchor="middle">2,50 m</text>')
    els.append(f'<text x="{p_ne[0]:.1f}" y="{p_ne[1] + 13:.1f}" font-size="10.5" font-weight="700" fill="#e2e8f0" text-anchor="middle">nord</text>')

    # Dimension annotations along bottom of roof plan (West edge)
    y_dim = pt(-WEST_D, 0)[1] + 22
    for (ya, yb, lbl, col) in [
        (0, wy1, f"{wy1/100:.2f} m", "#334155"),
        (wy1, wy2, f"{m['cw']/100:.2f} m", accent),
        (wy2, L, f"{m['s_flank']/100:.2f} m", "#334155"),
    ]:
        x1, x2 = ox + ya * sc, ox + yb * sc
        els.append(f'<line x1="{x1:.1f}" y1="{y_dim}" x2="{x2:.1f}" y2="{y_dim}" stroke="{col}" stroke-width="1.8"/>')
        els.append(f'<line x1="{x1:.1f}" y1="{y_dim-5}" x2="{x1:.1f}" y2="{y_dim+5}" stroke="{col}" stroke-width="1.8"/>')
        els.append(f'<line x1="{x2:.1f}" y1="{y_dim-5}" x2="{x2:.1f}" y2="{y_dim+5}" stroke="{col}" stroke-width="1.8"/>')
        els.append(f'<text x="{(x1+x2)/2:.1f}" y="{y_dim + 16:.1f}" font-size="11.5" font-weight="800" fill="{col}" text-anchor="middle">{esc(lbl)}</text>')

    # -------------------------------------------------------------------------
    # RIGHT HALF: 1:1 WEST FACADE SILHOUETTE + CLEAN CALLOUT BOX!
    # -------------------------------------------------------------------------
    fs = 0.27
    f_ox = px + 632.0         # Y = 0 (North wall); -ND*0.27 = -67.5 -> left edge at px+564; right edge at px+632+315=px+947
    f_oy = py + 382.0         # Ground line Z = 0; Z_RM*0.27 = 240 -> ridge at py+142!

    els.append(f'<text x="{px + 560}" y="{py + 98}" font-size="13" font-weight="800" fill="#475569">FASADE VEST (1:1 vinkler • 11,66 m)</text>')

    def fp(y_p, z_h):
        return (f_ox + y_p * fs, f_oy - z_h * fs)

    # Sky tint behind mini facade
    els.append(f'<rect x="{px + 554}" y="{py + 108}" width="{pw - 574}" height="282" fill="#f0f9ff" stroke="#cbd5e1" stroke-width="1.2" rx="8"/>')
    # Ground line
    els.append(f'<line x1="{px + 560}" y1="{f_oy:.1f}" x2="{px + pw - 26}" y2="{f_oy:.1f}" stroke="#15803d" stroke-width="2.2"/>')
    # North extension (2,50 m left)
    p1 = fp(-ND, 290)
    els.append(f'<rect x="{p1[0]:.1f}" y="{p1[1]:.1f}" width="{ND*fs:.1f}" height="{290*fs:.1f}" fill="#f1f5f9" stroke="#334155" stroke-width="1.4"/>')
    els.append(f'<rect x="{p1[0]-4:.1f}" y="{fp(-ND, 495)[1]:.1f}" width="{ND*fs+4:.1f}" height="{(495-290)*fs:.1f}" fill="#1e293b"/>')

    # Main wall & roof (11,66 m)
    els.append(f'<rect x="{f_ox:.1f}" y="{fp(0, Z_EAVES)[1]:.1f}" width="{L*fs:.1f}" height="{Z_EAVES*fs:.1f}" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>')
    els.append(f'<rect x="{f_ox - 8:.1f}" y="{fp(0, Z_RM)[1]:.1f}" width="{L*fs + 16:.1f}" height="{(Z_RM-Z_EAVES)*fs:.1f}" fill="#1e293b" stroke="#0f172a" stroke-width="1.6"/>')

    # Chimney (Y = 720..775, top Z = 968)
    els.append(f'<rect x="{fp(CH_Y1, 968)[0]:.1f}" y="{fp(CH_Y1, 968)[1]:.1f}" width="{55*fs:.1f}" height="{(968-730)*fs:.1f}" fill="#ea580c" stroke="#431407" stroke-width="1.5"/>')

    # Cross-wing wall & true-angle gable triangle
    els.append(f'<rect x="{fp(wy1, Z_EAVES)[0]:.1f}" y="{fp(wy1, Z_EAVES)[1]:.1f}" width="{m["cw"]*fs:.1f}" height="{Z_EAVES*fs:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>')
    g_pts = [fp(wy1 - 18, Z_EAVES - 12), fp(wmid, m["z_rw"]), fp(wy2 + 18, Z_EAVES - 12)]
    els.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in g_pts)}" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>')
    g_top = [fp(wy1 - 24, Z_EAVES - 10), fp(wmid, m["z_rw"] + 14), fp(wy2 + 24, Z_EAVES - 10),
             fp(wy2 + 14, Z_EAVES - 16), fp(wmid, m["z_rw"]), fp(wy1 - 14, Z_EAVES - 16)]
    els.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in g_top)}" fill="#1e293b"/>')

    # Ridge drop callout cleanly inside right margin of sky box
    rx = f_ox + L * fs + 14
    y_rm = fp(0, Z_RM)[1]
    y_rw = fp(0, m["z_rw"])[1]
    els.append(f'<line x1="{fp(wmid, m["z_rw"])[0]:.1f}" y1="{y_rw:.1f}" x2="{rx + 18:.1f}" y2="{y_rw:.1f}" stroke="{accent}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    els.append(f'<line x1="{f_ox + L*fs + 8:.1f}" y1="{y_rm:.1f}" x2="{rx + 18:.1f}" y2="{y_rm:.1f}" stroke="{accent}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    els.append(f'<line x1="{rx + 12:.1f}" y1="{y_rm:.1f}" x2="{rx + 12:.1f}" y2="{y_rw:.1f}" stroke="{accent}" stroke-width="1.8"/>')
    els.append(f'<text x="{rx + 20:.1f}" y="{(y_rm + y_rw)/2 - 2:.1f}" font-size="11.5" font-weight="800" fill="{accent}">-{m["drop"]:.0f} cm</text>')
    els.append(f'<text x="{rx + 20:.1f}" y="{(y_rm + y_rw)/2 + 13:.1f}" font-size="11" font-weight="700" fill="#334155">({m["pitch"]:.1f}°)</text>')

    # Crisp chimney clearance highlight card right under the mini facade (on right half!)
    cy_box = py + 404.0
    els.append(f'<rect x="{px + 554}" y="{cy_box}" width="{pw - 574}" height="126" fill="{bg_hdr}" stroke="{accent}" stroke-width="1.6" rx="8"/>')
    els.append(f'<text x="{px + 568}" y="{cy_box + 26}" font-size="13.5" font-weight="800" fill="{accent}">{esc(cfg["badge"])}</text>')
    els.append(f'<text x="{px + 568}" y="{cy_box + 50}" font-size="13" font-weight="700" fill="#0f172a">{esc(cfg["roof_note"])}</text>')
    if cfg.get("roof_note2"):
        els.append(f'<text x="{px + 568}" y="{cy_box + 72}" font-size="12.5" font-weight="700" fill="#047857">{esc(cfg["roof_note2"])}</text>')
    els.append(f'<text x="{px + 568}" y="{cy_box + 96}" font-size="12" font-weight="600" fill="#475569">{esc(cfg["spec_line"])}</text>')
    els.append(f'<text x="{px + 568}" y="{cy_box + 115}" font-size="12" font-weight="600" fill="#475569">{esc("Orig. pipe: X = 1,35–2,30 m • Y = 7,20–7,75 m fra nord")}</text>')

    # -------------------------------------------------------------------------
    # BOTTOM FULL-WIDTH VERDICT BOX
    # -------------------------------------------------------------------------
    vy = py + ph - 102.0
    els.append(f'<rect x="{px + 20}" y="{vy}" width="{pw - 40}" height="86" fill="#f8fafc" stroke="{accent}" stroke-width="1.6" rx="8"/>')
    for idx, line in enumerate(cfg["verdict"]):
        wt = "800" if idx == 0 else "600"
        col = accent if idx == 0 else "#1e293b"
        els.append(f'<text x="{px + 34}" y="{vy + 25 + idx * 23}" font-size="{13.5 if idx==0 else 12.5}" font-weight="{wt}" fill="{col}">{esc(line)}</text>')

    return els


def main():
    W, H = 2280, 1520
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica, Arial, sans-serif;">',
        f'<rect width="{W}" height="{H}" fill="#f8fafc"/>',
        f'<rect x="0" y="0" width="{W}" height="122" fill="#0f172a"/>',
        f'<rect x="0" y="116" width="{W}" height="6" fill="#1d4ed8"/>',
        f'<text x="48" y="54" font-size="34" font-weight="800" fill="#ffffff">{esc("M6 (#50) — Takskisse 1:1 for ALTERNATIV 2 (11,66 m lengde — 0 m sydutvidelse)")}</text>',
        f'<text x="48" y="90" font-size="18.5" font-weight="500" fill="#cbd5e1">{esc("Test av -50 cm tverrfløy-møne vs. standardløsninger for original 1946-pipe (X = 1,35–2,30 m, Y = 7,20–7,75 m)")}</text>',
    ]

    panels = [
        {
            "title": "1. TEST: Sentrert på 11,66 m med -50 cm møne (3,33 | 5,00 | 3,33 m)",
            "subtitle": "Møne Z = 8,38 m (-50 cm) • 42,4° takvinkel • X_STOP = 3,55 m inn på hovedtaket",
            "wy1": 333.0, "cw": 500.0, "z_rw": Z_RM - 50.0,
            "accent": "#dc2626", "bg_hdr": "#fef2f2",
            "badge": "STATUS: KOLLISJON MED KILRENNE",
            "roof_note": "Sør-kilrenne kutter RETT GJENNOM pipa!",
            "roof_note2": "Samme kollisjon for alle sentrerte bredder 4,50–6,40 m.",
            "spec_line": "Møne: 5,83 m • Sør-kilrenne ved pipe: Y = 6,71–7,38 m",
            "verdict": [
                "DOM: FUNGERER IKKE — Sentrert tverrfløy på 11,66 m med -50 cm møne treffer pipa midt i kilrenna.",
                "• Fordi -50 cm trekker mønet 3,55 m innover hovedtaket, skjærer kilrenna tvers gjennom pipa (X = 1,35–2,30 m).",
                "• Kan ikke bygges med standard pipe-/kilrennebeslag — ekstrem lekkasje- og snølommerisiko.",
            ],
        },
        {
            "title": "2. TEST: Eneste løsning med -50 cm forbi pipa (3,20 | 7,40 | 1,06 m)",
            "subtitle": "Møne Z = 8,38 m (-50 cm) • 31,6° takvinkel • Tverrfløy må utvides til enorme 7,40 m!",
            "wy1": 320.0, "cw": 740.0, "z_rw": Z_RM - 50.0,
            "accent": "#d97706", "bg_hdr": "#fffbeb",
            "badge": "STATUS: UPROPORSJONAL & SKJEV",
            "roof_note": "Møne +35 cm / Sør-kilrenne +34 cm langs tak",
            "roof_note2": "Tverrfløyen blir 7,40 m bred (63 % av huslengden!)",
            "spec_line": "Kun 1,06 m hovedvegg igjen sør • 2,14 m skjev fasade",
            "verdict": [
                "DOM: IKKE REALISTISK — Å tvinge -50 cm forbi pipa på 11,66 m ødelegger fasadeproporsjonene.",
                "• Fortsatt i strammeste laget mot kilrenna (+34 cm 3D) og spiser hele nordre vaskerom-sonen.",
                "• Bekrefter at -50 cm mønehøyde ikke passer sammen med 11,66 m lengde og eksisterende pipe.",
            ],
        },
        {
            "title": "3. STANDARDLØSNING A: Parallelt 32,7° saltak (100 % sentrert 3,63 | 4,40 | 3,63 m)",
            "subtitle": "Samme 32,7° takvinkel som hovedtak + nord-tilbygg! Møne Z = 7,51 m (-1,37 m)",
            "wy1": 363.0, "cw": 440.0, "z_rw": Z_EAVES + 220.0 * T_MAIN,
            "alt_overlay": (320.0, 460.0, Z_EAVES + 230.0 * T_MAIN),
            "accent": "#059669", "bg_hdr": "#ecfdf5",
            "badge": "STATUS: GODKJENT — 100 % STANDARD BESLAG",
            "roof_note": "100 % sentrert (4,40 m): +40 cm 3D klar NORD for pipa!",
            "roof_note2": "Stiplet (3,20 | 4,60 | 3,86 m): hele +57 cm 3D klar!",
            "spec_line": "Pipa står helt fritt på 32,7° hovedtak • 0 m sydutvidelse",
            "verdict": [
                "DOM: HARMONISK STANDARDLØSNING — Samme 32,7° takvinkel på hovedtak, tverrfløy og nord-tilbygg!",
                "• Pipa går rent ut i den flate hovedtakflaten sør for tverrfløyen (standard pipebeslag, ingen snølomme).",
                "• Beholder 11,66 m totallengde (~1,2–1,5 mill. kr spart + 22 % skattefradrag). Litt smalere stue (4,40–4,60 m).",
            ],
        },
        {
            "title": "4. STANDARDLØSNING B: 100 % sentrert 5,00 m fløy m/ 25° (el. 20°) saltak!",
            "subtitle": "3,33 | 5,00 | 3,33 m (perfekt symmetri!) • 25° (Z=7,27 m, -1,61 m) / 20° (Z=7,01 m, -1,87 m)",
            "wy1": 333.0, "cw": 500.0, "z_rw": Z_EAVES + 250.0 * math.tan(math.radians(25.0)),
            "alt_overlay": (333.0, 500.0, Z_EAVES + 250.0 * math.tan(math.radians(20.0))),
            "accent": "#1d4ed8", "bg_hdr": "#eff6ff",
            "badge": "STATUS: ANBEFALT — SYMMETRI + 5,00 m STUE",
            "roof_note": "Ved 25° saltak: +48 cm 3D klar NORD for pipa!",
            "roof_note2": "Stiplet 20° saltak gir hele +70 cm 3D klar NORD!",
            "spec_line": "100 % sentrert på 11,66 m • 0 m sydutvidelse",
            "verdict": [
                "DOM: BESTE HELHET PÅ 11,66 m — Perfekt symmetrisk vestfasade + full 5,00 m stuebredde uten sydutvidelse!",
                "• Pipa står helt fritt på hovedtaket (+48 cm ved 25° / +70 cm ved 20° — 100 % standard blikkenslagerløsning).",
                "• God plass til romslig stue + 3 vinduer i 2. etg, ~1,2–1,5 mill. kr spart vs. Alt 3 og maks skattefradrag (#93)!",
            ],
        },
    ]

    pw, ph = 1080, 650
    positions = [(40, 146), (1160, 146), (40, 822), (1160, 822)]
    for (px, py), cfg in zip(positions, panels):
        svg.extend(draw_panel(px, py, pw, ph, cfg))

    svg.append(
        f'<text x="{W/2}" y="{H - 16}" font-size="15" font-weight="600" fill="#475569" text-anchor="middle">'
        f'{esc("Matematisk 1:1 takkontroll for Myrteveien 6 (eksist. hovedhus 11,66 × 8,66 m, 32,7°, original 2-løps teglpipe X=1,35–2,30 m / Y=7,20–7,75 m)")}'
        f'</text>'
    )
    svg.append("</svg>")

    out = os.path.join(OUT_DIR, "takskisse_alt2_pipeklaring.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
