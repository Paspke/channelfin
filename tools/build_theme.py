"""Builds theme/channelfin.css, theme/channelfin-no-covers.css and theme/extras/*.css from theme/src/*.css, the fonts and the drawings.
Usage: python tools/build_theme.py   Needs nothing but Python"""
import base64, json, pathlib, re

VERSION = "1.0.0"
root = pathlib.Path(__file__).resolve().parent.parent
font = lambda name: f'url("data:font/woff2;base64,{base64.b64encode((root / "theme/fonts" / name).read_bytes()).decode()}") format("woff2")'
outlines = json.loads((root / "tools/outlines.json").read_text())


def data(svg):
    for a, b in (("%", "%25"), ('"', "'"), ("#", "%23"), ("<", "%3C"), (">", "%3E")): svg = svg.replace(a, b)
    return f'url("data:image/svg+xml,{svg}")'


svg = lambda w, h, body: data(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>')

# ── Which layout a details page gets ──
WATCH = '.btnPlaystate:is([data-type="Movie"], [data-type="Episode"], [data-type="MusicVideo"], [data-type="Video"], [data-type="Trailer"])'
CHANNEL = '.btnPlaystate[data-type="Series"], .detailImageContainer .cardImageIcon.person'

# ── Colours: accent on light, accent on dark, second colour for progress bars, text on the light and the dark accent, channels ──
ACCENTS = {
    "blue": ("#065fd4", "#3ea6ff", "#7d81fc", "62 166 255"),
    "teal": ("#00673c", "#00c474", "#3ea6ff", "0 196 116"),
    "purple": ("#7406ac", "#dd98ff", "#ff2791", "221 152 255"),
    "orange": ("#a8330f", "#ff9d80", "#ffc24b", "255 157 128"),
    "pink": ("#b01c62", "#fc7aba", "#dd98ff", "252 122 186"),
}


def accent(name):
    light, dark, second, rgb = ACCENTS[name]
    return f"    --chf-red: light-dark({light}, {dark}); --chf-red-2: {second}; --chf-on-red: light-dark(#fff, #0f0f0f);\n    --chf-primary: light-dark({light}, {dark}); --chf-rgb: {rgb};\n"


def tint(name, amount):
    """The dark surfaces with a little of the accent in them"""
    base = {"bg": "#0d0d0f", "s0": "#161618", "s1": "#1f1f21", "s2": "#262628", "s3": "#3d3d3f"}
    return "".join(f"    --chf-{k}: color-mix(in srgb, {ACCENTS[name][1]} {amount}%, {v});\n" for k, v in base.items()) + f"    --chf-glass: color-mix(in srgb, {ACCENTS[name][1]} {amount}%, rgb(13 13 15 / 0.85));\n"


BLACK = "    --chf-bg: light-dark(#fff, #000); --chf-s0: light-dark(#f9f9f9, #0c0c0c); --chf-s1: light-dark(#f2f2f2, #161616); --chf-s2: light-dark(#fff, #1e1e1e); --chf-glass: light-dark(rgb(255 255 255 / 0.9), rgb(0 0 0 / 0.85));\n"


def themes_css():
    out = ["/* Jellyfin's other themes: black, blue, purple, teal */", ':root[data-theme="appletv"] {\n' + BLACK + "}"]
    for theme, name in (("blueradiance", "blue"), ("purplehaze", "purple"), ("wmc", "teal")): out.append(f':root[data-theme="{theme}"] {{\n{accent(name)}{tint(name, 7)}}}')
    return "\n".join(out)


def old_browsers(sources):
    """Browsers from before 2024, mostly TVs, know no light-dark(): the dark side as plain values"""
    block = re.search(r":root, :root\[data-theme\] \{\n(.*?)\n\}", sources, re.S)[1]
    rules = [re.sub(r"light-dark\(((?:[^()]|\([^()]*\))*?), ((?:[^()]|\([^()]*\))*)\)", r"\2", l.split("/*")[0].strip()) for l in block.split("\n") if "light-dark" in l]
    return "@supports not (color: light-dark(#000, #fff)) {\n:root, :root[data-theme] {\n    " + "\n    ".join(rules) + "\n}\n.cardOverlayContainer, .itemProgressBar { --chf-text: #f1f1f1; }\n.searchFields .emby-input, .MuiAppBar-root a[href^=\"#/search\"] { background: #121212 !important; }\n}\n"


# ── Logo: a play triangle, curved like a fin ──
FIN = "M13 9C47 13 78 31 93 47q4 5-1 9C70 72 40 86 14 92c-5 1-7-3-5-7 11-25 11-46-1-69-2-5 0-8 5-7Z"
WORD = outlines["wordmark-width"]
LOGO_WIDTH = round(112 + WORD)
logo = lambda fin, word: f'<path fill="{fin}" d="{FIN}"/><path fill="{word}" transform="translate(108 84)" d="{outlines["wordmark"]}"/>'
RED = {"dark": "#f03", "light": "#e1002d"}
TEXT = {"dark": "#f1f1f1", "light": "#0f0f0f"}


def logo_css():
    return f'''/* ══ 24. LOGO ═════════════════════════════════════════════════════════════
   Use your own picture: see the README */
:root {{
    --chf-logo-ratio: {LOGO_WIDTH / 100:.3f};
    --chf-logo-dark: {svg(LOGO_WIDTH, 100, logo(RED["dark"], TEXT["dark"]))};
    --chf-logo-light: {svg(LOGO_WIDTH, 100, logo(RED["light"], TEXT["light"]))};
    --chf-logo: var(--chf-logo-dark);
    --chf-icon-shape: "{FIN}";   /* read by add-ons/channelfin-favicon.js */
}}
/* Classic header (legacy layouts, TV) */
.headerLeft .pageTitleWithDefaultLogo {{ display: block; flex-shrink: 0; width: auto; height: 1.5em; aspect-ratio: var(--chf-logo-ratio); background: var(--chf-logo) center / contain no-repeat !important; }}
'''


# ── Home link ──
HOME = {"de": "Startseite", "fr": "Accueil", "es": "Inicio", "pt": "Início", "it": "Home", "nl": "Home", "pl": "Główna", "sv": "Hem", "da": "Hjem", "nb": "Hjem", "no": "Hjem", "fi": "Etusivu", "cs": "Domů", "sk": "Domov", "sl": "Domov", "hr": "Početna", "sr": "Почетна", "hu": "Kezdőlap", "ro": "Acasă", "tr": "Ana Sayfa", "ru": "Главная", "uk": "Головна", "bg": "Начало", "el": "Αρχική", "ja": "ホーム", "ko": "홈", "zh": "首页", "zh-tw": "首頁", "zh-hk": "首頁", "ar": "الرئيسية", "he": "בית", "fa": "خانه", "vi": "Trang chủ", "id": "Beranda", "th": "หน้าแรก", "ca": "Inici", "lt": "Pagrindinis", "lv": "Sākums", "et": "Avaleht"}


def home_css():
    button = ".MuiAppBar-root .MuiStack-root > .MuiButton-root:has(.MuiButton-startIcon > img)"
    guide = ".MuiAppBar-root .MuiStack-root:has(> :nth-child(2)) > .MuiButton-root:has(.MuiButton-startIcon > img)"
    names = "".join(f':root:lang({k}) {{ --chf-home: "{v}"; }} ' for k, v in HOME.items())
    return f'''{button} {{ font-size: 0 !important; }}
{button} .MuiButton-startIcon {{ position: fixed; z-index: 2; top: calc((var(--chf-bar) - var(--chf-logo-size)) / 2 + var(--chf-safe, 0px)); inset-inline-start: 24px; margin: 0; width: auto !important; height: var(--chf-logo-size) !important; aspect-ratio: var(--chf-logo-ratio); display: block !important; background: var(--chf-logo) center / contain no-repeat; }}
{button} .MuiButton-startIcon > img {{ display: none; }}
{guide} {{ gap: 0 !important; }}   /* the hidden server name would count as an item */
{guide}::before {{ content: "\\e88a"; flex: none; font: 24px/1 "Channelfin Icons"; font-variation-settings: "FILL" var(--chf-fill, 0); }}
{guide}::after {{ content: var(--chf-home, "Home"); font: inherit; font-size: 0.625rem; line-height: 0.875rem; margin-top: 4px; }}
@media (min-width: 1313px) {{ :root:not(:has(#itemDetailPage:not(.hide))) {guide}::after {{ font-size: 0.875rem; line-height: 1.25rem; margin: 0; margin-inline-start: 24px; }} }}
/* The name of the entry in the language of the page. Your own text: --chf-home */
{names}'''


# ── Library covers ──
LIB = ".card:is([data-type=CollectionFolder], [data-type=UserView])"
TYPES = "movies tvshows boxsets livetv books music musicvideos playlists".split()
ALL = LIB + ":is(" + ", ".join(f"[data-collectiontype={t}]" for t in TYPES) + ")"
by_type = lambda t: f"{LIB}[data-collectiontype={t}]"
by_name = lambda t, word, prefix: f"{by_type(t)}:is([data-path*={word} i], [data-prefix={prefix} i])"   # recognised by path or library name
# name, selectors, icon, colours of the gradient from the lower left to the upper right
COVERS = [
    ("movies", [by_type("movies")], "movie", "#7a0019", "#e1002d", "#ff5c6c"),
    ("shows", [by_type("tvshows")], "tv", "#1b1464", "#4b3fd6", "#9a8cff"),
    ("anime", [by_name("tvshows", "anime", "ANI"), by_name("movies", "anime", "ANI")], "swords", "#6b0f5c", "#d31f86", "#ff8ac0"),
    ("collections", [by_type("boxsets")], "stacks", "#0b3b46", "#0e7d8c", "#5fd6d0"),
    ("live-tv", [by_type("livetv")], "sensors", "#5a1204", "#c93a10", "#ff9a5c"),
    ("books", [by_type("books")], "menu_book", "#3a2206", "#96600f", "#f0b64a"),
    ("manga", [by_name("books", "manga", "MAN")], "two_pager", "#1f1f24", "#55555f", "#a9a9b6"),
    ("comics", [by_name("books", "comic", "COM")], "chat_bubble", "#062a5c", "#0b61c4", "#57b0ff"),
    ("music", [by_type("music")], "music_note", "#3d0a66", "#8a22c9", "#f08be8"),
    ("music-videos", [by_type("musicvideos")], "music_video", "#5c0832", "#b3145f", "#ff8a8a"),
    ("playlists", [by_type("playlists")], "queue_music", "#06401f", "#11803f", "#7ed957"),
]


def covers_css():
    css = f'''/* ══ 25. LIBRARY COVERS ═══════════════════════════════════════════════════ */
{ALL} .cardScalable {{ container-type: inline-size; }}
{ALL} :is(.cardImageIcon, .blurhash-canvas, .cardText) {{ display: none; }}
{ALL} .cardImageContainer {{ background-size: cover !important; background-position: center !important; opacity: 1 !important; animation: none !important; }}   /* does not wait for the picture of the server */
/* Library name, bottom left */
{ALL} .cardImageContainer::after, .layout-tv {ALL}::after {{
    content: var(--chf-cover-names, attr(aria-label)); position: absolute; inset-inline-start: 6.5cqw; bottom: 5cqw; max-width: 72cqw; color: #fff;
    font: 700 11.5cqw/1.02 var(--chf-title-font); text-align: start; text-wrap: balance; overflow-wrap: anywhere; pointer-events: none;
}}
{ALL} .cardOverlayContainer {{ color: #fff; }}
{ALL} .cardOverlayContainer :is(.cardOverlayButton-br, .MuiButtonGroup-root) > :last-child:last-child:has(.more_vert, [data-testid="MoreVertIcon"]) {{ top: 6px; inset-inline-end: 4px; opacity: 0; }}
{ALL}:is(:hover, :focus-within) .cardOverlayContainer :is(.cardOverlayButton-br, .MuiButtonGroup-root) > :last-child:last-child {{ opacity: 1; }}
/* TV layout: the card itself carries the name */
.layout-tv {ALL} {{ position: relative; container-type: inline-size; }}
.layout-tv {ALL}::after {{ inset-inline-start: 8cqw; bottom: 9cqw; z-index: 1; font-size: 10.5cqw; }}
'''
    for name, sel, icon, a, b, c in COVERS:
        art = svg(1600, 900, f'<linearGradient id="g" y1="1" x2="1" y2="0"><stop stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient><path fill="url(#g)" d="M0 0h1600v900H0z"/><path fill="#fff" opacity=".13" transform="translate(1235 430) scale(1.75)" d="{outlines[icon]}"/><path fill="#fff" transform="translate(1285 300) scale(.68)" d="{outlines[icon]}"/>')
        css += ", ".join(s + " .cardImageContainer" for s in sel) + f" {{ background-image: var(--chf-cover-{name}, {art}) !important; }}\n"
    return css


# ── Put everything together ──
head = f'''/*!
 * Channelfin {VERSION}: a video site look for Jellyfin 12
 * MIT License. Built file, please edit theme/src instead. Not affiliated with any video platform.
 * Fonts: Roboto (SIL OFL 1.1), Material Symbols Rounded (Apache 2.0), both as small subsets
 */
@font-face {{ font-family: "Channelfin Text"; font-weight: 400 700; font-display: swap; src: {font("text.woff2")}; }}
@font-face {{ font-family: "Channelfin Title"; font-weight: 700; font-display: swap; src: {font("title.woff2")}; }}
@font-face {{ font-family: "Channelfin Icons"; font-display: block; src: {font("icons.woff2")}; }}
'''
sources = "\n".join(p.read_text() for p in sorted((root / "theme/src").glob("*.css")))
light_only = "\n".join(re.findall(r"@@LIGHT:start@@\n(.*?)@@LIGHT:end@@\n", sources, re.S)).replace("--chf-glow: 0;", "--chf-glow: 0; --chf-logo: var(--chf-logo-light);")
# The light values come last, they also swap the logo
body = re.sub(r"@@LIGHT:start@@\n.*?@@LIGHT:end@@\n", "", sources, flags=re.S)
css = head + "\n".join([body, logo_css(), light_only, old_browsers(sources)]).replace("@@THEMES@@", themes_css()).replace("@@HOME@@", home_css()).replace("@@WATCH@@", WATCH).replace("@@CHANNEL@@", CHANNEL)

line = lambda text, rule: f"/* Channelfin {VERSION} extra: {text}. Built file. Load it after the theme. */\n{rule}\n"
files = {
    "channelfin.css": css + "\n" + covers_css(), "channelfin-no-covers.css": css,
    "extras/library-covers.css": line("library covers, for channelfin-no-covers.css", covers_css()),
    "extras/follow-system.css": line("light or dark like the device, as long as Jellyfin's own theme is not set to Light",
        ':root:root:root { color-scheme: light dark; }\n@media (prefers-color-scheme: light) {\n' + light_only.replace(':root[data-theme="light"]', ":root:root:root").replace("color-scheme: light;", "", 1) + "}"),
    "extras/black.css": line("black background for OLED screens, in dark", ":root:root:root:root {\n" + BLACK + "}"),
    "extras/slim-menu.css": line("the side menu is always the narrow one", ":root:root { --chf-guide-wide: 72px; }\n@media (min-width: 1313px) { :root:root:root:not(:has(#itemDetailPage:not(.hide))) .MuiAppBar-root > .MuiToolbar-root:first-child > .MuiStack-root:has(> :nth-child(2)) { padding: 4px 4px 12px; & > .MuiButton-root.MuiButton-root { flex-direction: column; gap: 6px; min-height: 74px; margin: 0; padding: 16px 0 8px; font-size: 0.625rem; line-height: 0.875rem; text-align: center; &:has(> .MuiButton-endIcon) { flex-direction: column-reverse; } &::after { font-size: 0.625rem; line-height: 0.875rem; } } & > .MuiButton-root.MuiButton-root:has(.MuiButton-startIcon > img)::after { margin: 4px 0 0; } & > .MuiButton-root.MuiButton-root[href$=\"tab=1\"]::after { display: none; } } }"),
    "extras/no-glow.css": line("no coloured light around the picture on details pages", ":root:root { --chf-glow: 0; }"),
    **{f"extras/{name}.css": line(f"{name} instead of red", ":root:root:root {\n" + accent(name) + "}") for name in ACCENTS},
}
if __name__ == "__main__":
    (root / "theme/extras").mkdir(exist_ok=True)
    for name, text in files.items():
        assert "@@" not in text, (name, re.findall(r"@@.{20}", text)[:3])
        (root / "theme" / name).write_text(text); print(f"theme/{name}  {len(text.encode()) / 1024:.0f} KB")
