<p align="center"><img src="previews/banner.jpg" alt="Channelfin, ein Theme, das Jellyfin wie eine Videoseite aufbaut"></p>

<p align="center"><a href="README.md">English</a> · <b>Deutsch</b></p>

<p align="center">
  <a href="https://jellyfin.org"><img alt="Jellyfin 12" src="https://img.shields.io/badge/Jellyfin-12-e1002d?logo=jellyfin&logoColor=white"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-3f3f3f"></a>
</p>

# Channelfin

Ein Theme für den Webclient von Jellyfin 12, das ihn wie eine Videoseite aufbaut: das Suchfeld mitten in der oberen Leiste, ein Menü an der Seite, links das Bild und rechts das, was als Nächstes kommt. Eine Zeile zum Einbauen.

## Was es kann

- **Videoseite.** Filme und Folgen öffnen mit großem Bild, Titel, runden Knöpfen und einem Beschreibungskasten. Ähnliche Titel oder die anderen Folgen stehen daneben.
- **Kanalseite.** Serien und Personen bekommen ein breites Banner, ein rundes Bild und darunter ihre Reihen.
- **Playlist-Seite.** Staffeln, Alben, Playlists und Sammlungen bekommen eine farbige Spalte, die stehen bleibt, und daneben die nummerierte Liste.
- **Seitenmenü** mit allen Bibliotheken, je nach Fenstergröße breit oder schmal.
- **Ein eigenes Layout fürs Handy,** mit Menü, Suche und deinem Bild am unteren Rand.
- **Ein ruhiger Player.** Dünne rote Linie, alle Knöpfe in einer Reihe.
- **Dunkel, hell, schwarz und drei getönte Varianten.** Alle wählen ihre eigene in den Jellyfin-Einstellungen.
- **Bibliotheks-Covers** für elf Bibliothekstypen. Lieber eigene Bilder? Es gibt eine [Version ohne Covers](#einbauen).
- **Auch für Plugins.** Die [20 beliebtesten Plugins](#plugins) mit eigenen Seiten, Knöpfen oder Fenstern sind passend gestaltet.
- **Bereit für den [Theme Switcher](#theme-switcher).** Farben, Covers und mehr lassen sich als Extras einzeln ein- und ausschalten.
- **Alles dabei.** Schriften, Symbole, Logo und Covers stecken in der einen CSS-Datei, sonst wird nichts geladen.
- **Rücksichtsvoll.** Sichtbarer Tastaturfokus, Sprachen von rechts nach links, reduzierte Bewegung und höherer Kontrast.

## Ansichten

| Startseite | Film |
|---|---|
| ![Startseite](previews/home.jpg) | ![Film](previews/movie.jpg) |
| **Serie** | **Staffel** |
| ![Serie](previews/series.jpg) | ![Staffel](previews/season.jpg) |
| **Bibliothek** | **Player** |
| ![Bibliothek](previews/library.jpg) | ![Player](previews/player.jpg) |
| **Album** | **Hell** |
| ![Album](previews/album.jpg) | ![Hell](previews/light.jpg) |
| **Login** | **Einstellungen** |
| ![Login](previews/login.jpg) | ![Einstellungen](previews/settings.jpg) |

**Handy**

![Handy](previews/mobile.jpg)

**Varianten**

![Varianten](previews/variants.jpg)

**Bibliotheks-Covers**

![Bibliotheks-Covers](previews/covers.jpg)

**Plugins**

![Plugins](previews/plugins.jpg)

## Einbauen

Wähle eine der beiden Versionen und füge ihre Zeile in das Feld für eigenes CSS ein.

| Mit Bibliotheks-Covers (343 KB) | Ohne Bibliotheks-Covers (303 KB) |
|---|---|
| ![Mit Bibliotheks-Covers](previews/with-covers.jpg) | ![Ohne Bibliotheks-Covers](previews/without-covers.jpg) |
| Deine Bibliotheken bekommen die Covers von oben. | Deine Bibliotheken behalten ihre Bilder aus Jellyfin. Alles andere ist gleich. |

Mit Covers:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/channelfin.css");
```

Ohne Covers:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/channelfin-no-covers.css");
```

- **Für alle auf deinem Server:** Dashboard > Branding > Benutzerdefinierter CSS-Code, dann speichern.
- **Nur für dich:** Einstellungen > Anzeige > Benutzerdefinierter CSS-Code, dann speichern.

Entferne vorher andere Themes. Lade mit <kbd>Strg</kbd>+<kbd>Umschalt</kbd>+<kbd>R</kbd> neu.

**Zwei Einstellungen für das beste Ergebnis:** Schalte unter Einstellungen > Anzeige die Hintergründe ein, sonst fehlt Filmen das große Bild. Und stelle die Ansicht einer Bibliothek auf *Thumb*, wenn du breite Bilder statt Poster möchtest.

<details>
<summary>Ohne CDN</summary>

Kopiere den ganzen Inhalt von [`theme/channelfin.css`](theme/channelfin.css) oder [`theme/channelfin-no-covers.css`](theme/channelfin-no-covers.css) in das Feld für eigenes CSS. Um Updates kümmerst du dich dann selbst.
</details>

<details>
<summary>Bei einer Version bleiben</summary>

Ersetze `@main` durch eine feste Version, zum Beispiel `@v1.0.0`. Mit `@main` bekommst du immer die neueste.
</details>

### Theme Switcher

Mit dem [Theme-Switcher-Plugin](https://github.com/Paspke/jellyfin-theme-switcher) wählen alle selbst, ob sie Channelfin und welche Extras sie nutzen: Menü hinter dem Benutzerbild öffnen und *Themes* wählen.

![Channelfin im Theme Switcher](previews/theme-switcher.jpg)

1. Öffne Dashboard > Themes, wähle *Theme hinzufügen* und trage das als Import-Link ein:

   ```css
   @import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/channelfin-no-covers.css");
   ```

2. Füge unter *Extras und Vorschaubild* die Extras hinzu, die du anbieten möchtest:

   | Name | Import-Link |
   |---|---|
   | Bibliotheks-Covers | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/library-covers.css");` |
   | Hell oder dunkel wie das Gerät | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/follow-system.css");` |
   | Schwarzer Hintergrund | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/black.css");` |
   | Schmales Seitenmenü | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/slim-menu.css");` |
   | Kein Lichtschein um das Bild | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/no-glow.css");` |
   | Farbe: Blau | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/blue.css");` |
   | Farbe: Türkis | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/teal.css");` |
   | Farbe: Lila | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/purple.css");` |
   | Farbe: Orange | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/orange.css");` |
   | Farbe: Pink | `@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/pink.css");` |

   Schalte bei den Bibliotheks-Covers *Standardmäßig an* ein, wenn alle sie sehen sollen.

3. Speichern.

Sind mehrere Farben angehakt, gilt die letzte in der Liste.

## Anpassen

Das kommt unter die `@import`-Zeile oder in das Feld *CSS* des Theme Switchers.

### 1. Varianten und Farben

Alle wählen selbst unter Einstellungen > Anzeige > Theme:

| Jellyfin-Theme | Variante |
|---|---|
| Dunkel | Dunkel mit Rot |
| Hell | Hell mit Rot |
| Apple TV | Schwarz, für OLED-Bildschirme |
| Blue Radiance | Blau |
| Purple Haze | Lila |
| WMC | Türkis |

Die Extras aus der Tabelle oben gehen auch ohne das Plugin. `@import`-Zeilen stehen immer ganz oben, unter der des Themes:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/channelfin@main/theme/extras/follow-system.css");
```

### 2. Eigenes Logo

```css
:root:root {
  --chf-logo-dark: url("https://example.com/mein-logo.svg");           /* auf Dunkel */
  --chf-logo-light: url("https://example.com/mein-logo-dunkel.svg");   /* auf Hell */
  --chf-logo-ratio: 4;        /* Breite geteilt durch Höhe */
  --chf-logo-size: 24px;      /* Höhe in der oberen Leiste */
}
```

### 3. Form, Größe und Bewegung

```css
:root:root {
  --chf-r-card: 12px;         /* Eckenradius der Bilder */
  --chf-side: 24px;           /* Abstand am Seitenrand */
  --chf-guide-wide: 240px;    /* Breite des Seitenmenüs */
  --chf-hover-time: 0.7s;     /* wie weich der Hintergrund hinter einer Karte erscheint */
  --chf-glow: 0;              /* 0 = kein farbiges Licht um das Bild */
  --chf-home: "Start";        /* Name des ersten Eintrags im Seitenmenü */
}
```

### 4. Eigene Bibliotheks-Covers

Anime-, Manga- und Comic-Bibliotheken werden am Namen oder Ordner erkannt. Jedes Cover lässt sich ersetzen (nur in der Version mit Covers):

```css
:root {
  --chf-cover-movies: url("https://example.com/filme.jpg");
  --chf-cover-names: none;    /* optional: auf keinem Cover ein Name */
}
```

Möglich sind: `movies`, `shows`, `anime`, `collections`, `live-tv`, `books`, `manga`, `comics`, `music`, `music-videos`, `playlists`.

### 5. Hintergrund der Anmeldeseite

Dashboard > Branding: Splashscreen einschalten und [`assets/branding/channelfin-login.png`](assets/branding/channelfin-login.png) oder ein anderes Bild hochladen.

### 6. Favicon

CSS kann das Favicon nicht ändern. Es gibt zwei Wege, einer reicht:

- **Plugin:** [JavaScript Injector](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector) installieren, ein Skript mit dem Inhalt von [`add-ons/channelfin-favicon.js`](add-ons/channelfin-favicon.js) anlegen und einschalten. Das Symbol folgt dann der Farbe des Themes, und bei einem anderen Theme kommt das von Jellyfin zurück.
- **Docker:** die Dateien wie in [`docker-compose.example.yml`](assets/favicon/docker-compose.example.yml) einbinden. Das ändert auch das Symbol der installierten Web-App.

### 7. Auswahlmenüs in Firefox

Chromium-Browser zeigen die Auswahlmenüs (Ton, Untertitel, Einstellungen) von selbst im Aussehen des Themes. Firefox erlaubt das per CSS nicht. Wenn du es dort auch möchtest, füge [`add-ons/channelfin-select-menu.js`](add-ons/channelfin-select-menu.js) mit dem JavaScript Injector hinzu.

## Kompatibilität

| | |
|---|---|
| **Jellyfin** | Gemacht für 12.4, auch mit 12.0 geprüft, im neuen Layout. Versionen vor 12 werden nicht unterstützt. |
| **Chrome, Edge, andere Chromium-Browser** | Alles. |
| **Firefox** | Alles. Auswahlmenüs brauchen das [Skript](#7-auswahlmenüs-in-firefox). |
| **Safari** | Nicht getestet. |
| **Apps** | Läuft in Apps, die den Webclient zeigen. Native Apps wie Swiftfin oder Jellyfin für Android TV laden kein CSS. |
| **Live-TV** | Gestaltet, aber nicht mit einem echten Empfänger getestet. |
| **Admin-Dashboard** | Behält das Aussehen von Jellyfin, auch die Einstellungsseiten der Plugins. Jellyfin 12 lädt dort kein eigenes CSS. |

### Plugins

Beliebte Plugins, die etwas im Webclient zeigen und mit Jellyfin 12 laufen:

| Plugin | Gestaltet |
|---|---|
| [Intro Skipper](https://github.com/intro-skipper/intro-skipper) | Überspringen-Knopf, bleibt über den Player-Knöpfen |
| [Jellyfin Enhanced](https://github.com/n00bcodr/Jellyfin-Enhanced) | Panel, Knöpfe in der Leiste, alle Seiten, Seerr-Fenster |
| [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) | Reihen, Beschriftungen, Top Ten |
| [Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar) | Das große Bild auf der Startseite |
| [Merge Versions](https://github.com/danieladov/jellyfin-plugin-mergeversions) | Versionsauswahl auf der Detailseite |
| [InPlayerEpisodePreview](https://github.com/Namo2/InPlayerEpisodePreview) | Folgenliste im Player |
| [SmartLists](https://github.com/jyourstone/jellyfin-smartlists-plugin) | Die Seite für eigene Listen |
| [Jellyfin Security (2FA)](https://github.com/ZL154/JellyfinSecurity) | Login-Knöpfe, Eintrag in den Einstellungen |
| [Lyrics](https://github.com/jellyfin/jellyfin-plugin-lrclib) | Liedtextseite |
| [SSO](https://github.com/K0lin/jellyfin-plugin-sso) | Login-Knopf |
| [Editor's Choice](https://github.com/lachlandcp/jellyfin-editors-choice-plugin) | Banner auf der Startseite |
| [Custom Tabs](https://github.com/IAmParadox27/jellyfin-plugin-custom-tabs) | Tabs in der Navigation |
| [Plugin Pages](https://github.com/IAmParadox27/jellyfin-plugin-pages) | Einträge im Benutzermenü |
| [SeerrFin](https://github.com/varunaditya-plus/SeerrFin) | Tabs, Karten, Anfrage-Fenster |
| [Doomsday](https://github.com/tjklint/jellyfin-doomsday) | Knopf in der Leiste, Farben der Seite |
| [AI Upscaler](https://github.com/Kuschel-code/JellyfinUpscalerPlugin) | Menü im Player |
| [Collection Sections](https://github.com/IAmParadox27/jellyfin-plugin-collection-sections) | Reihen auf der Startseite |
| [HoverTrailer](https://github.com/Fovty/HoverTrailer) | Trailer-Vorschau |
| [MDBList Ratings](https://github.com/Druidblack/Jellyfin.Plugin.MDBList_Ratings) | Bewertungen auf der Detailseite |
| [Achievement Badges](https://github.com/ZL154/AchievementBadges_for_Jellyfin) | Erfolge, Freunde, Einstellungen |

Außerdem gestaltet: [Theme Switcher](https://github.com/Paspke/jellyfin-theme-switcher) und [Recent Searches](https://github.com/Paspke/jellyfin-recent-searches), das die letzten Suchen auf der Suchseite zeigt.

Plugins ohne eigene Oberfläche, etwa für Metadaten, brauchen keine Gestaltung und funktionieren einfach.

## Wenn etwas nicht klappt

1. **Nichts hat sich geändert, oder es kommt eine alte Version.** Mit <kbd>Strg</kbd>+<kbd>Umschalt</kbd>+<kbd>R</kbd> neu laden. In Apps ab- und wieder anmelden. Das CDN braucht bis zu 12 Stunden, bis es eine neue Version von `@main` ausliefert.
2. **Ein Film zeigt sein Poster statt eines großen Bildes.** Unter Einstellungen > Anzeige die Hintergründe einschalten. Das stellen alle für sich selbst ein. Titel ohne Hintergrundbild zeigen keins.
3. **Etwas überlappt oder sieht kaputt aus.** Zuerst anderes eigenes CSS entfernen. Bleibt es dabei, öffne ein Issue mit Screenshot, Jellyfin-Version und Browser.

## Mitmachen

Das Theme liegt in [`theme/src`](theme/src), eine Datei pro Bereich. `theme/channelfin.css`, `theme/channelfin-no-covers.css` und `theme/extras` werden daraus gebaut, bitte nicht direkt bearbeiten.

```bash
python tools/build_theme.py
```

- **Logo, Symbole und Login-Hintergrund:** `python tools/build_assets.py`. Das braucht `pillow` und `playwright`.
- **Schriften und Icons:** `python tools/build_fonts.py`, vorher `pip install -r tools/requirements.txt`.

Änderungen stehen im [Changelog](CHANGELOG.md).

## Dank

- Schrift: [Roboto](https://fonts.google.com/specimen/Roboto) von Google, [SIL OFL 1.1](licenses/Roboto-OFL.txt)
- Symbole: [Material Symbols](https://github.com/google/material-design-icons) von Google, [Apache 2.0](licenses/MaterialSymbols-Apache-2.0.txt)
- Alle Filme, Serien, Alben und Personen auf den Bildern sind erfunden und wurden für diese Vorschau gezeichnet.

Channelfin ist ein unabhängiges Projekt und gehört nicht zu Jellyfin, Google oder einer Videoplattform. Veröffentlicht unter der [MIT-Lizenz](LICENSE).
