<p align="center"><img src="previews/banner.jpg" alt="Channelfin, a theme that lays Jellyfin out like a video site"></p>

<p align="center"><b>English</b> · <a href="README.de.md">Deutsch</a></p>

<p align="center">
  <a href="https://jellyfin.org"><img alt="Jellyfin 12" src="https://img.shields.io/badge/Jellyfin-12-e1002d?logo=jellyfin&logoColor=white"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-3f3f3f"></a>
</p>

# Channelfin

A theme for the Jellyfin 12 web client that lays it out like a video site: the search field in the middle of the top bar, a menu at the side, the picture on the left and what to watch next on the right. One line to install.

## Key features

- **Watch page.** Films and episodes open with a large picture, title, round buttons and a description box. Similar titles or the other episodes stand beside it.
- **Channel page.** Series and people get a wide banner, a round picture and their rows below.
- **Playlist page.** Seasons, albums, playlists and collections get a coloured panel that stays in view, with the numbered list beside it.
- **Side menu** with all libraries, wide or narrow depending on the window.
- **A phone layout of its own,** with the menu, search and your picture at the bottom.
- **A quiet player.** Thin red line, all buttons in one row.
- **Dark, light, black and three tinted variants.** Every user picks their own in the Jellyfin settings.
- **Library covers** for eleven library types. Prefer your own pictures? There is a [version without covers](#how-to-install-this-theme).
- **Made for plugins too.** The [20 most popular plugins](#plugins) with pages, buttons or windows of their own are styled to match.
- **Ready for the [Theme Switcher](#theme-switcher).** Colours, covers and more become extras that every user switches on or off.
- **Everything included.** Fonts, icons, logo and covers are inside the one CSS file, nothing else is loaded.
- **Considerate.** Visible keyboard focus, right-to-left languages, and support for reduced motion and higher contrast.

## Theme showcase

| Home | Movie |
|---|---|
| ![Home](previews/home.jpg) | ![Movie](previews/movie.jpg) |
| **Series** | **Season** |
| ![Series](previews/series.jpg) | ![Season](previews/season.jpg) |
| **Library** | **Player** |
| ![Library](previews/library.jpg) | ![Player](previews/player.jpg) |
| **Album** | **Light** |
| ![Album](previews/album.jpg) | ![Light](previews/light.jpg) |
| **Login** | **Settings** |
| ![Login](previews/login.jpg) | ![Settings](previews/settings.jpg) |

**Phone**

![Phone](previews/mobile.jpg)

**Variants**

![Variants](previews/variants.jpg)

**Library covers**

![Library covers](previews/covers.jpg)

**Plugins**

![Plugins](previews/plugins.jpg)

## How to install this theme?

Choose one of the two versions and paste its line into the custom CSS box.

| With library covers (343 KB) | Without library covers (303 KB) |
|---|---|
| ![With library covers](previews/with-covers.jpg) | ![Without library covers](previews/without-covers.jpg) |
| Your libraries get the covers shown above. | Your libraries keep the pictures they have in Jellyfin. Everything else is the same. |

With covers:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/channelfin.css");
```

Without covers:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/channelfin-no-covers.css");
```

- **For everyone on your server:** Dashboard > Branding > Custom CSS code, then save.
- **Only for you:** Settings > Display > Custom CSS code, then save.

Remove other themes first. Reload with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd>.

**Two settings that make it look best:** turn on Settings > Display > Backdrops, otherwise films have no large picture. And choose *Thumb* as the view of a library to get wide pictures instead of posters.

<details>
<summary>Without a CDN</summary>

Copy the whole content of [`theme/channelfin.css`](theme/channelfin.css) or [`theme/channelfin-no-covers.css`](theme/channelfin-no-covers.css) into the custom CSS box. Updates are then up to you.
</details>

<details>
<summary>Stay on one version</summary>

Replace `@main` with a release tag, for example `@v1.0.0`. `@main` always gives you the latest version.
</details>

### Theme Switcher

With the [Theme Switcher plugin](https://github.com/Paspke/jellyfin-theme-switcher), users pick Channelfin and its extras themselves: open the menu behind your user picture and choose *Themes*.

![Channelfin in the Theme Switcher](previews/theme-switcher.jpg)

1. Open Dashboard > Themes, choose *Add theme* and enter this as the import link:

   ```css
   @import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/channelfin-no-covers.css");
   ```

2. Under *Extras and preview image*, add the extras you want to offer:

   | Name | Import link |
   |---|---|
   | Library covers | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/library-covers.css");` |
   | Follow the device: light or dark | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/follow-system.css");` |
   | Black background | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/black.css");` |
   | Narrow side menu | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/slim-menu.css");` |
   | No glow around the picture | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/no-glow.css");` |
   | Colour: Blue | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/blue.css");` |
   | Colour: Teal | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/teal.css");` |
   | Colour: Purple | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/purple.css");` |
   | Colour: Orange | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/orange.css");` |
   | Colour: Pink | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/pink.css");` |

   Turn on *On by default* for *Library covers* if everyone should see them.

3. Save.

If several colours are ticked, the last one in the list wins.

## How to customise this theme?

Put these below the `@import` line, or into the *CSS* field of the Theme Switcher.

### 1. Variants and colours

Every user chooses under Settings > Display > Theme:

| Jellyfin theme | Variant |
|---|---|
| Dark | Dark with red |
| Light | Light with red |
| Apple TV | Black, for OLED screens |
| Blue Radiance | Blue |
| Purple Haze | Purple |
| WMC | Teal |

The extras from the table above also work without the plugin. `@import` lines always go to the very top, below the one of the theme:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/follow-system.css");
```

### 2. Your own logo

```css
:root:root {
  --chf-logo-dark: url("https://example.com/my-logo.svg");         /* on dark */
  --chf-logo-light: url("https://example.com/my-logo-dark.svg");   /* on light */
  --chf-logo-ratio: 4;        /* width divided by height */
  --chf-logo-size: 24px;      /* height in the top bar */
}
```

### 3. Shape, size and motion

```css
:root:root {
  --chf-r-card: 12px;         /* corner radius of pictures */
  --chf-side: 24px;           /* space at the sides of a page */
  --chf-guide-wide: 240px;    /* width of the side menu */
  --chf-hover-time: 0.7s;     /* how softly the background behind a card appears */
  --chf-glow: 0;              /* 0 = no coloured light around the picture */
  --chf-home: "Start";        /* name of the first entry in the side menu */
}
```

### 4. Your own library covers

Anime, manga and comics libraries are recognised by their name or folder. Every cover can be replaced (only in the version with covers):

```css
:root {
  --chf-cover-movies: url("https://example.com/movies.jpg");
  --chf-cover-names: none;    /* optional: no library names on any cover */
}
```

Available: `movies`, `shows`, `anime`, `collections`, `live-tv`, `books`, `manga`, `comics`, `music`, `music-videos`, `playlists`.

### 5. Login background

Dashboard > Branding: turn on the splash screen and upload [`assets/branding/channelfin-login.png`](assets/branding/channelfin-login.png), or any other picture.

### 6. Favicon

CSS cannot change the favicon. Two ways, one is enough:

- **Plugin:** install [JavaScript Injector](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector), add a script with the content of [`add-ons/channelfin-favicon.js`](add-ons/channelfin-favicon.js) and enable it. The icon then follows the colour of the theme, and Jellyfin's own icon returns when another theme is active.
- **Docker:** mount the files as shown in [`docker-compose.example.yml`](assets/favicon/docker-compose.example.yml). This also changes the icon of the installed web app.

### 7. Themed select menus in Firefox

Chromium browsers show the select menus (audio, subtitles, settings) in the theme's look on their own. Firefox does not allow that in CSS. If you want it there too, add [`add-ons/channelfin-select-menu.js`](add-ons/channelfin-select-menu.js) with the JavaScript Injector plugin.

## Compatibility

| | |
|---|---|
| **Jellyfin** | Made for 12.4, also checked with 12.0, in the new layout. Versions before 12 are not supported. |
| **Chrome, Edge, other Chromium browsers** | Everything. |
| **Firefox** | Everything. Select menus need the [script](#7-themed-select-menus-in-firefox). |
| **Safari** | Not tested. |
| **Apps** | Works in apps that show the web client. Native apps like Swiftfin or Jellyfin for Android TV do not load CSS. |
| **Live TV** | Styled, but not tested with a real tuner. |
| **Admin dashboard** | Keeps Jellyfin's own look, including the settings pages of plugins. Jellyfin 12 does not load custom CSS there. |

### Plugins

Popular plugins that show something in the web client and run on Jellyfin 12:

| Plugin | Styled |
|---|---|
| [Intro Skipper](https://github.com/intro-skipper/intro-skipper) | Skip button, stays above the player controls |
| [Jellyfin Enhanced](https://github.com/n00bcodr/Jellyfin-Enhanced) | Panel, header buttons, all pages, Seerr windows |
| [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) | Rows, labels, top ten |
| [Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar) | The large picture on the home page |
| [Merge Versions](https://github.com/danieladov/jellyfin-plugin-mergeversions) | Version menu on the details page |
| [InPlayerEpisodePreview](https://github.com/Namo2/InPlayerEpisodePreview) | Episode list in the player |
| [SmartLists](https://github.com/jyourstone/jellyfin-smartlists-plugin) | The page for your own lists |
| [Jellyfin Security (2FA)](https://github.com/ZL154/JellyfinSecurity) | Login buttons, entry in the settings |
| [Lyrics](https://github.com/jellyfin/jellyfin-plugin-lrclib) | Lyrics page |
| [SSO](https://github.com/K0lin/jellyfin-plugin-sso) | Login button |
| [Editor's Choice](https://github.com/lachlandcp/jellyfin-editors-choice-plugin) | Banner on the home page |
| [Custom Tabs](https://github.com/IAmParadox27/jellyfin-plugin-custom-tabs) | Tabs in the header |
| [Plugin Pages](https://github.com/IAmParadox27/jellyfin-plugin-pages) | Entries in the user menu |
| [SeerrFin](https://github.com/varunaditya-plus/SeerrFin) | Tabs, cards, request windows |
| [Doomsday](https://github.com/tjklint/jellyfin-doomsday) | Header button, colours of the page |
| [AI Upscaler](https://github.com/Kuschel-code/JellyfinUpscalerPlugin) | Menu in the player |
| [Collection Sections](https://github.com/IAmParadox27/jellyfin-plugin-collection-sections) | Rows on the home page |
| [HoverTrailer](https://github.com/Fovty/HoverTrailer) | Trailer preview |
| [MDBList Ratings](https://github.com/Druidblack/Jellyfin.Plugin.MDBList_Ratings) | Ratings on the details page |
| [Achievement Badges](https://github.com/ZL154/AchievementBadges_for_Jellyfin) | Achievements page, friends, settings |

Also styled: [Theme Switcher](https://github.com/Paspke/jellyfin-theme-switcher) and [Recent Searches](https://github.com/Paspke/jellyfin-recent-searches), which shows your last searches on the search page.

Plugins without a page of their own, such as metadata providers, need no styling and simply work.

## Troubleshooting

1. **Nothing changed, or an old version shows up.** Reload with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd>. In apps, sign out and in again. The CDN can take up to 12 hours to pick up a new version from `@main`.
2. **A film shows its poster instead of a large picture.** Turn on Settings > Display > Backdrops. Every user sets this for themselves. Items without a backdrop do not show one.
3. **Something overlaps or looks broken.** Remove other custom CSS first. If it is still there, open an issue with a screenshot, your Jellyfin version and your browser.

## Contributing

The theme lives in [`theme/src`](theme/src), one file per area. `theme/channelfin.css`, `theme/channelfin-no-covers.css` and `theme/extras` are built from it, so please do not edit them directly.

```bash
python tools/build_theme.py
```

- **Logo, icons and login background:** `python tools/build_assets.py`. This needs `pillow` and `playwright`.
- **Fonts and icons:** `python tools/build_fonts.py`, after `pip install -r tools/requirements.txt`.

Changes are listed in the [changelog](CHANGELOG.md).

## Credits

- Font: [Roboto](https://fonts.google.com/specimen/Roboto) by Google, [SIL OFL 1.1](licenses/Roboto-OFL.txt)
- Icons: [Material Symbols](https://github.com/google/material-design-icons) by Google, [Apache 2.0](licenses/MaterialSymbols-Apache-2.0.txt)
- All films, series, albums and people in the screenshots are made up and were drawn for these previews.

Channelfin is an independent project. It is not affiliated with, or endorsed by, Jellyfin, Google or any video platform. Released under the [MIT License](LICENSE).
