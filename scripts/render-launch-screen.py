# Render Iris's iOS launch screen from the app icon (assets/icon-only.png).
#
# The launch screen is the icon, full bleed: the icon's terracotta
# gradient fills the screen edge to edge, and the raised cream "Ask / Iris"
# wordmark with its shadow sits centred, 210x148pt. Two layers, both in
# LaunchScreen.storyboard:
#
#   SplashBackground.imageset  the icon's background gradient, re-rendered
#                              without the letter. Stretched to the screen
#                              (scaleToFill); a smooth gradient has nothing
#                              to distort, so any aspect works. Written by
#                              this script.
#   Splash.imageset            the "Ask / Iris" wordmark + shadow as RGBA,
#                              210x148pt, drawn centred at its own size
#                              (contentMode=center). It never scales with
#                              the screen. A committed asset, NOT written
#                              here: it was lifted (steps 1-2 below) off a
#                              generated wordmark (assets/
#                              launch-wordmark-source.png, upscaled 4x
#                              with Real-ESRGAN first). Originator picked
#                              it as "Version 2" on 2026-12-17.
#
# How the layers are made (no hand-drawn letter):
#   1. Fit a quadratic per RGB channel to the icon's background pixels
#      (everything outside the letter + shadow box). That is the gradient.
#   2. Lift the letter + shadow off that gradient with colour-to-alpha:
#      per pixel, the smallest alpha a and colour C such that
#      a*C + (1-a)*B = I, B = fitted gradient, I = icon. Compositing over
#      the same gradient gives the icon back exactly.
#   3. Re-render the gradient on a portrait canvas in normalised
#      coordinates (u = x/W, v = y/H), so it runs top to bottom-right
#      the same way it does on the icon.
#
# Usage: python scripts/render-launch-screen.py [preview.png]
#   (needs numpy + Pillow). Writes SplashBackground; with an argument, also
#   writes a 390x844-aspect phone preview (1170x2532) of the composite.
import json
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON = os.path.join(ROOT, 'assets/icon-only.png')
XCASSETS = os.path.join(ROOT, 'ios/App/App/Assets.xcassets')
ICON_PT = 64            # home-screen icon size on current iPhones, points
BG_PT = (430, 932)      # gradient canvas, points (stretched on device)
# Letter + shadow box inside the 1024 icon (x0, y0, x1, y1), padded.
LETTER_BOX = (230, 190, 800, 900)


def quad_terms(u, v):
    return np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], axis=-1)


def fit_gradient(icon):
    h, w, _ = icon.shape
    v, u = np.mgrid[0:h, 0:w]
    u = u / (w - 1)
    v = v / (h - 1)
    mask = np.ones((h, w), bool)
    x0, y0, x1, y1 = LETTER_BOX
    mask[y0:y1, x0:x1] = False
    A = quad_terms(u[mask], v[mask])
    coef = np.linalg.lstsq(A, icon[mask], rcond=None)[0]   # 6 x 3
    return coef


def eval_gradient(coef, w, h):
    v, u = np.mgrid[0:h, 0:w]
    return quad_terms(u / (w - 1), v / (h - 1)) @ coef


def lift_letter(icon, base):
    """Colour-to-alpha against the fitted gradient. Returns RGBA float."""
    I = np.clip(icon, 0, 1)
    B = np.clip(base, 1e-4, 1 - 1e-4)
    up = np.where(I > B, (I - B) / (1 - B), 0)
    down = np.where(I < B, (B - I) / B, 0)
    a = np.max(np.maximum(up, down), axis=-1)
    # Background texture leaves tiny residuals; drop them, and keep only
    # the letter box with a soft edge so nothing outside it is copied.
    a = np.clip((a - 0.04) / 0.96, 0, 1)
    h, w = a.shape
    x0, y0, x1, y1 = LETTER_BOX
    yy, xx = np.mgrid[0:h, 0:w]
    feather = 40.0
    dx = np.minimum(xx - x0, x1 - xx) / feather
    dy = np.minimum(yy - y0, y1 - yy) / feather
    a = a * np.clip(np.minimum(dx, dy), 0, 1)
    safe = np.maximum(a, 1e-4)[..., None]
    C = np.clip(B + (I - B) / safe, 0, 1)
    return np.concatenate([C, a[..., None]], axis=-1)


def to_img(arr, mode):
    rng = np.random.default_rng(7)
    dither = rng.uniform(-0.5, 0.5, arr.shape) if mode == 'RGB' else 0
    return Image.fromarray(np.clip(arr * 255 + dither, 0, 255).round().astype(np.uint8), mode)


def write_imageset(name, images):
    d = os.path.join(XCASSETS, f'{name}.imageset')
    os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        if f.endswith('.png'):
            os.remove(os.path.join(d, f))
    entries = []
    for scale, img in images:
        fn = f'{name}@{scale}x.png'
        img.save(os.path.join(d, fn), optimize=True)
        entries.append({'idiom': 'universal', 'filename': fn, 'scale': f'{scale}x'})
    with open(os.path.join(d, 'Contents.json'), 'w') as fh:
        json.dump({'images': entries, 'info': {'version': 1, 'author': 'xcode'}}, fh, indent=2)
        fh.write('\n')


def main():
    icon = np.asarray(Image.open(ICON).convert('RGB'), dtype=np.float64) / 255
    coef = fit_gradient(icon)
    base = eval_gradient(coef, icon.shape[1], icon.shape[0])
    letter = lift_letter(icon, base)
    letter_img = to_img(letter, 'RGBA')

    mid = np.clip(quad_terms(np.array(0.5), np.array(0.5)) @ coef, 0, 1)
    mid_hex = '#' + ''.join(f'{int(round(c * 255)):02x}' for c in mid)
    resid = np.abs(icon - base)[np.asarray(letter[..., 3]) == 0]
    print(f'mid terracotta {mid_hex}; background fit mean abs error '
          f'{resid.mean() * 255:.2f}/255')

    # Splash.imageset (the wordmark) is a committed asset; see the header.
    write_imageset('SplashBackground', [
        (s, to_img(eval_gradient(coef, BG_PT[0] * s, BG_PT[1] * s), 'RGB')) for s in (2, 3)])

    if len(sys.argv) > 1:
        # Phone preview: 390x844 pt at 3x, as the storyboard lays it out.
        W, H, s = 390 * 3, 844 * 3, 3
        bg = to_img(eval_gradient(coef, W, H), 'RGB').convert('RGBA')
        lt = Image.open(os.path.join(XCASSETS, 'Splash.imageset', 'Splash@3x.png')).convert('RGBA')
        bg.alpha_composite(lt, ((W - lt.width) // 2, (H - lt.height) // 2))
        bg.convert('RGB').save(sys.argv[1])
        # Round-trip check: letter over the icon's own fit == icon.
        back = to_img(base, 'RGB').convert('RGBA')
        back.alpha_composite(letter_img)
        err = np.abs(np.asarray(back.convert('RGB'), float) / 255 - icon)
        print(f'icon round-trip mean abs error {err.mean() * 255:.2f}/255')


if __name__ == '__main__':
    main()
