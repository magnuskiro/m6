#!/usr/bin/env python3
"""Generate compass-corrected (North UP) architectural comparison sheets
from KB Arkitekter's sideways (North LEFT) 1947 existing plans and 2026-04-21 plans.

Outputs:
  - assets/images/drawings/plan_eksisterende_kompass_nord_opp.jpg
  - assets/images/drawings/plan_kb_2026_kompass_nord_opp.jpg
"""

import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "/home/kiro/repos/m6/assets/images/drawings"


def load_fonts():
    try:
        return (
            ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34),
            ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19),
            ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22),
            ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16),
        )
    except Exception:
        d = ImageFont.load_default()
        return d, d, d, d


def rotate_and_crop(path, crop_box_frac=None, margin=36):
    """Rotate 90 deg CW (North LEFT -> North UP) and trim empty white page border."""
    im = Image.open(path).convert("RGB")
    if crop_box_frac is not None:
        w, h = im.size
        im = im.crop((
            int(w * crop_box_frac[0]),
            int(h * crop_box_frac[1]),
            int(w * crop_box_frac[2]),
            int(h * crop_box_frac[3]),
        ))
    rot = im.rotate(-90, expand=True)
    arr = np.array(rot).mean(axis=2)
    # Ignore thin CAD page frame within 40px of edges if present
    mask = arr < 238
    # Clear outer 25px frame lines if whole sheet wasn't pre-cropped
    if crop_box_frac is None:
        mask[:28, :] = False
        mask[-28:, :] = False
        mask[:, :28] = False
        mask[:, -28:] = False
    ys = np.where(mask.any(axis=1))[0]
    xs = np.where(mask.any(axis=0))[0]
    if len(xs) == 0 or len(ys) == 0:
        return rot
    x1 = max(0, int(xs.min()) - margin)
    y1 = max(0, int(ys.min()) - margin)
    x2 = min(rot.width, int(xs.max()) + margin)
    y2 = min(rot.height, int(ys.max()) + margin)
    return rot.crop((x1, y1, x2, y2))


def draw_compass(draw, cx, cy, r, font_sm):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 41, 59), outline=(148, 163, 184), width=2)
    draw.polygon([(cx, cy - r + 8), (cx + 8, cy + 8), (cx, cy + 2), (cx - 8, cy + 8)], fill=(255, 255, 255))
    draw.text((cx - 6, cy + 10), "N", fill=(203, 213, 225), font=font_sm)


def paste_fit(canvas, im, box, pad=18):
    bx, by, bw, bh = box
    iw, ih = im.size
    avail_w, avail_h = bw - 2 * pad, bh - 2 * pad
    scale = min(avail_w / iw, avail_h / ih)
    nw, nh = max(1, int(iw * scale)), max(1, int(ih * scale))
    resized = im.resize((nw, nh), Image.LANCZOS)
    ox = bx + (bw - nw) // 2
    oy = by + (bh - nh) // 2
    canvas.paste(resized, (ox, oy))


def build_sheet(out_name, title, subtitle, panels, cols, panel_w, panel_h):
    f_title, f_sub, f_lbl, f_sm = load_fonts()
    rows = (len(panels) + cols - 1) // cols
    header_h = 92
    footer_h = 48
    gap = 24
    pad = 24
    W = pad * 2 + cols * panel_w + (cols - 1) * gap
    H = header_h + pad + rows * panel_h + (rows - 1) * gap + pad + footer_h

    canvas = Image.new("RGB", (W, H), (248, 250, 252))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, header_h], fill=(15, 23, 42))
    draw.rectangle([0, header_h - 5, W, header_h], fill=(5, 150, 105))
    draw.text((32, 16), title, fill=(255, 255, 255), font=f_title)
    draw.text((32, 56), subtitle, fill=(203, 213, 225), font=f_sub)
    draw_compass(draw, W - 56, header_h // 2 - 2, 30, f_sm)

    for idx, (label, im) in enumerate(panels):
        r, c = divmod(idx, cols)
        x = pad + c * (panel_w + gap)
        y = header_h + pad + r * (panel_h + gap)
        draw.rectangle([x, y, x + panel_w, y + panel_h], fill=(255, 255, 255), outline=(203, 213, 225), width=2)
        draw.rectangle([x, y, x + panel_w, y + 46], fill=(241, 245, 249), outline=(203, 213, 225), width=1)
        draw.text((x + 18, y + 11), label, fill=(15, 23, 42), font=f_lbl)
        paste_fit(canvas, im, (x, y + 48, panel_w, panel_h - 48), pad=18)

    # Bottom orientation guide bar
    fy = H - footer_h
    draw.rectangle([0, fy, W, H], fill=(241, 245, 249))
    draw.line([(0, fy), (W, fy)], fill=(203, 213, 225), width=2)
    draw.text(
        (32, fy + 14),
        "Kompass-orientering (90° rotert med klokken fra arkitektens sideveis tegning):   ↑ NORD (Innkjørsel)   •   ↓ SØR (Hage / Dagsol)   •   ← VEST (Kveldssol)   •   → ØST (Morgensol)",
        fill=(51, 65, 85),
        font=f_sm,
    )

    out_path = os.path.join(OUT_DIR, out_name)
    canvas.save(out_path, quality=91, optimize=True)
    print(f"Wrote {out_path} ({canvas.size})")


def main():
    # 1. Existing 1947 house — all 4 floors rotated 90° CW (North UP)
    # Note: plan_eksisterende_2etasje_11e.jpg & _loft_11e.jpg include a partial roof plan on the bottom/left; crop cleanly to each floor!
    ex_kjeller = rotate_and_crop(os.path.join(OUT_DIR, "plan_eksisterende_kjeller_10e.jpg"), (0.08, 0.05, 0.85, 0.65))
    ex_1etg = rotate_and_crop(os.path.join(OUT_DIR, "plan_eksisterende_1etasje_10e.jpg"), (0.04, 0.35, 0.90, 0.98))
    ex_2etg = rotate_and_crop(os.path.join(OUT_DIR, "plan_eksisterende_2etasje_11e.jpg"), (0.10, 0.04, 0.86, 0.52))
    ex_loft = rotate_and_crop(os.path.join(OUT_DIR, "plan_eksisterende_loft_11e.jpg"), (0.20, 0.05, 0.92, 0.53))

    build_sheet(
        "plan_eksisterende_kompass_nord_opp.jpg",
        "M6 (#50) — KOMPASS-KORRIGERT (NORD OPP): EKSISTERENDE HUS (1947)",
        "Opprinnelige A-10E / A-11E plantegninger rotert 90° til Nord OPP for direkte 1:1-sammenligning med nye utkast",
        [
            ("KJELLER / U. ETG (A-10E • 1947)", ex_kjeller),
            ("1. ETASJE (A-10E • 1947)", ex_1etg),
            ("2. ETASJE (A-11E • 1947)", ex_2etg),
            ("LOFTSETASJE (A-11E • 1947)", ex_loft),
        ],
        cols=2,
        panel_w=1220,
        panel_h=1020,
    )

    # 2. Previous KB Arkitekter 2026-04-21 proposed plans — all 3 floors rotated 90° CW (North UP)
    kb_kjeller = rotate_and_crop(os.path.join(OUT_DIR, "plan_kjeller-1.jpg"), (0.12, 0.08, 0.86, 0.92))
    kb_1etg = rotate_and_crop(os.path.join(OUT_DIR, "plan_1etasje-1.jpg"), (0.12, 0.08, 0.86, 0.96))
    kb_2etg = rotate_and_crop(os.path.join(OUT_DIR, "plan_2etasje-1.jpg"), (0.12, 0.08, 0.86, 0.96))

    build_sheet(
        "plan_kb_2026_kompass_nord_opp.jpg",
        "M6 (#50) — KOMPASS-KORRIGERT (NORD OPP): TIDLIGERE KB-UTKAST (2026-04-21)",
        "KB Arkitekters A-100PS, A-101PS og A-102PS rotert 90° til Nord OPP for direkte sammenligning med siste utkast",
        [
            ("KJELLER (A-100PS • KB 2026-04)", kb_kjeller),
            ("1. ETASJE (A-101PS • KB 2026-04)", kb_1etg),
            ("2. ETASJE (A-102PS • KB 2026-04)", kb_2etg),
        ],
        cols=3,
        panel_w=920,
        panel_h=1180,
    )


if __name__ == "__main__":
    main()
