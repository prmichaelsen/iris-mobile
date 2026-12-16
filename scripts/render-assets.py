# Render Iris's splash images from iris/public/favicon.svg (vector).
# Usage: python scripts/render-assets.py "$PWD/assets"   (needs playwright + chromium)
#
# The app icon is NOT rendered here. assets/icon-only.png is the
# originator-picked icon (candidate 2, raised cream "I" on terracotta),
# copied unchanged from reflection's
# agent/design/mocks/iris-mobile-icon/2-final.png (1024x1024, RGB, no
# alpha, square corners; iOS applies its own mask). Do not regenerate it.
import sys
from playwright.sync_api import sync_playwright
svg = open('/home/prmichaelsen/.acp/projects/iris/public/favicon.svg').read()
out = sys.argv[1]
def page_html(body, size, bg):
    return f'<html><body style="margin:0;width:{size}px;height:{size}px;background:{bg};display:flex;align-items:center;justify-content:center">{body}</body></html>'
with sync_playwright() as p:
    b = p.chromium.launch()
    def shot(html, size, path):
        pg = b.new_page(viewport={'width': size, 'height': size})
        pg.set_content(html)
        pg.screenshot(path=path, omit_background=False)
        pg.close()
    # Splash: Iris's page background with the rounded mark centred, 512px.
    mark = svg.replace('<svg ', '<svg width="512" height="512" ', 1)
    for name in ('splash.png', 'splash-dark.png'):
        shot(page_html(mark, 2732, '#1b1a18'), 2732, f'{out}/{name}')
    b.close()
