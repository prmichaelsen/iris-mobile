# Render Iris's app icon and splash from iris/public/favicon.svg (vector).
# Usage: python scripts/render-assets.py "$PWD/assets"   (needs playwright + chromium)
import sys, re
from playwright.sync_api import sync_playwright
svg = open('/home/prmichaelsen/.acp/projects/iris/public/favicon.svg').read()
out = sys.argv[1]
# iOS applies its own corner mask: the icon must be a full-bleed square,
# so drop the SVG's rounded corners (rx) for the app icon only.
square = svg.replace(' rx="14"', '')
assert square != svg
def page_html(body, size, bg):
    return f'<html><body style="margin:0;width:{size}px;height:{size}px;background:{bg};display:flex;align-items:center;justify-content:center">{body}</body></html>'
with sync_playwright() as p:
    b = p.chromium.launch()
    def shot(html, size, path):
        pg = b.new_page(viewport={'width': size, 'height': size})
        pg.set_content(html)
        pg.screenshot(path=path, omit_background=False)
        pg.close()
    icon = square.replace('<svg ', '<svg width="1024" height="1024" ', 1)
    shot(page_html(icon, 1024, '#b8613f'), 1024, f'{out}/icon-only.png')
    # Splash: Iris's page background with the rounded mark centred, 512px.
    mark = svg.replace('<svg ', '<svg width="512" height="512" ', 1)
    for name in ('splash.png', 'splash-dark.png'):
        shot(page_html(mark, 2732, '#1b1a18'), 2732, f'{out}/{name}')
    b.close()
