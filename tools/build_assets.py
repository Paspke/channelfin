"""Draws the logo files, the icons and the login background in assets/.
Usage: python tools/build_assets.py   Needs: pillow, playwright (playwright install chromium)"""
import io, pathlib, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
from build_theme import FIN, LOGO_WIDTH, RED, TEXT, logo

root = pathlib.Path(__file__).resolve().parent.parent / "assets"
doc = lambda w, h, body: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}">{body}</svg>\n'
fin = lambda x, y, size, fill, turn=0, more="": f'<path fill="{fill}" {more} d="{FIN}" transform="translate({x} {y}) rotate({turn}) scale({size / 100:g}) translate(-50 -50)"/>'

files = {
    "logo/channelfin-logo.svg": doc(LOGO_WIDTH, 100, logo(RED["dark"], TEXT["dark"])),
    "logo/channelfin-logo-light.svg": doc(LOGO_WIDTH, 100, logo(RED["light"], TEXT["light"])),
    "logo/channelfin-symbol.svg": doc(100, 100, fin(50, 50, 100, RED["dark"])),
}
# App icon: the symbol on a full dark ground, so every system can cut its own shape
app = doc(100, 100, f'<path fill="#0f0f0f" d="M0 0h100v100H0z"/>{fin(52, 50, 60, RED["dark"])}')

# Login background: a wall of blank thumbnails in the dark, lit from two corners. No logo, the page shows its own.
COLOURS = ["#7a0019", "#e1002d", "#4b3fd6", "#0e7d8c", "#96600f", "#8a22c9", "#0b61c4", "#d31f86", "#11803f", "#c93a10"]
tiles = ""
for row in range(-1, 7):
    for col in range(-1, 7):
        x, y, c = col * 372 + (row % 2) * 186 - 120, row * 262 - 90, COLOURS[(row * 7 + col * 3) % len(COLOURS)]
        tiles += f'<g transform="translate({x} {y})"><rect width="340" height="191" rx="18" fill="{c}"/><rect width="340" height="191" rx="18" fill="url(#s)"/><circle cx="18" cy="222" r="14" fill="#fff" opacity=".16"/><rect x="44" y="210" width="{170 + (row * 53 + col * 37) % 90}" height="9" rx="4.500" fill="#fff" opacity=".2"/><rect x="44" y="227" width="{80 + (row * 31 + col * 59) % 70}" height="8" rx="4" fill="#fff" opacity=".12"/></g>'
login = doc(1920, 1080, f'''<defs><linearGradient id="s" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".16"/><stop offset=".6" stop-color="#000" stop-opacity=".25"/></linearGradient>
<radialGradient id="v" cx=".5" cy=".5" r=".72"><stop stop-color="#0f0f0f" stop-opacity=".97"/><stop offset=".45" stop-color="#0f0f0f" stop-opacity=".9"/><stop offset="1" stop-color="#0f0f0f" stop-opacity=".42"/></radialGradient></defs>
<path fill="#0f0f0f" d="M0 0h1920v1080H0z"/><g transform="rotate(-9 960 540)">{tiles}</g><path fill="url(#v)" d="M0 0h1920v1080H0z"/>''')

if __name__ == "__main__":
    for folder in ("logo", "favicon", "branding"): (root / folder).mkdir(parents=True, exist_ok=True)
    for name, text in files.items(): (root / name).write_text(text)
    with sync_playwright() as p:
        browser = p.chromium.launch()

        def png(text, w, h):
            page = browser.new_page(viewport={"width": w, "height": h})
            page.set_content(f'<body style="margin:0">{text.replace("<svg ", f"<svg width={w} height={h} style=display:block ", 1)}')
            shot = page.screenshot(omit_background=True)
            page.close()
            return Image.open(io.BytesIO(shot))

        for name in ("channelfin-logo", "channelfin-logo-light"): png(files[f"logo/{name}.svg"], LOGO_WIDTH * 3, 300).save(root / f"logo/{name}.png", optimize=True)
        for size in (72, 114, 144, 180, 512): png(app, size, size).convert("RGB").save(root / f"favicon/touchicon{size}.png", optimize=True)
        png(files["logo/channelfin-symbol.svg"], 256, 256).save(root / "favicon/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
        png(login, 1920, 1080).convert("RGB").save(root / "branding/channelfin-login.png", optimize=True)
        browser.close()
    shutil.copy(root / "logo/channelfin-symbol.svg", root / "favicon/favicon.svg")
