[English](README.md) | [Français](README.fr.md) | **Deutsch** | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![HACS-Validierung](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Im Marketplace öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Helles Design | Dunkles Design |
| --- | --- |
| ![Vorschau im hellen Design: Senderliste und Fernbedienung](docs/apercu-clair.png) | ![Vorschau im dunklen Design: Senderliste und Fernbedienung](docs/apercu-sombre.png) |

**[▶ Online-Demo ausprobieren](https://aubierr.github.io/ha-livebox-card/test/?lang=de)** (simulierter Receiver, keine Installation nötig)
· [mit mehreren Receivern](https://aubierr.github.io/ha-livebox-card/test/?lang=de&n=3)

Lovelace-Karte für Home Assistant zur Steuerung des **Orange TV-UHD-Receivers** über die Integration
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Kopfzeile mit der **aktuellen Sendung** (EPG-Bild, Titel, Staffel/Folge, Live-Fortschrittsbalken)
- **Senderwechsel** über eine durchsuchbare Liste (Raster oder Liste), mit **Favoriten** und **zuletzt gesehenen Sendern**
- Steuerung: Ein/Aus, Sender +/−, Wiedergabe/Pause, Lautstärke +/−, Stummschalten
- Integrierte **Fernbedienung** (Steuerkreuz, OK, Zurück, Menü, Guide, VOD, Zurück-/Vorspulen, Aufnahme)
- **Ziffernblock**: `6` eingeben → M6, der Sender wird erkannt und automatisch ausgewählt
- Optimistische Aktualisierung: Der gewählte Sender wird sofort angezeigt, danach wird die Entität aktualisiert (die Integration fragt den Receiver nur alle 30 s ab)
- **Kompakter Standby-Modus**: Ist der Receiver aus, schrumpft die Karte auf eine Zeile; die Wahl eines Senders schaltet ihn ein und wechselt dann dorthin
- Visueller Editor, helles/dunkles Design
- Oberfläche in **16 Sprachen**, passend zur Sprache deines Home-Assistant-Profils

## Installation

Erfordert Home Assistant 2024.11 oder neuer sowie die Integration liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 oder neuer)
Am einfachsten: Klicke auf diese Schaltfläche, sie öffnet die Karte direkt im Marketplace deines Home Assistant.

[![Im Marketplace öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Oder manuell:
1. *Einstellungen → Marketplace → Über Link hinzufügen* → `https://github.com/aubierr/ha-livebox-card` eingeben, dann *Hinzufügen* (Typ **Dashboard**, falls gefragt).
2. **Livebox TV Card** installieren und den Browser neu laden.

### HACS (Home Assistant 2026.10 oder älter)
Am einfachsten: Klicke auf diese Schaltfläche, sie öffnet die Karte direkt im HACS deines Home Assistant.

[![In HACS öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Oder manuell:
1. HACS → ⋮ → *Benutzerdefinierte Repositories* → `https://github.com/aubierr/ha-livebox-card` hinzufügen, Typ **Dashboard**
   ([HACS-Hilfe zu benutzerdefinierten Repositories](https://hacs.xyz/docs/faq/custom_repositories/)).
2. **Livebox TV Card** installieren und den Browser neu laden.

HACS noch nicht installiert? Folge der [HACS-Installationsanleitung](https://hacs.xyz/docs/use/).

### Manuell
1. Kopiere den Inhalt des Ordners [`dist/`](dist) (die Datei `livebox-tv-card.js` **und den Ordner `logos/`**) nach `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Einstellungen → Dashboards → ⋮ → Ressourcen* → `/local/livebox-tv-card.js` hinzufügen (Typ **JavaScript-Modul**).
3. Browser neu laden (Strg+F5).
<!-- ha-marketplace:exclude-end -->

Die Karte sucht die Logos im Ordner `logos/` neben der `.js`-Datei. Sind sie dort nicht vorhanden
(zum Beispiel, wenn HACS nur die `.js`-Datei installiert hat), lädt sie sie automatisch aus dem Internet.
Um sie woanders abzulegen, verwende `logo_path`, z. B. `logo_path: /local/livebox-logos/`.

## Konfiguration

Minimal:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Vollständig:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # automatisch erkannt (gleiches Gerät), wenn nicht angegeben
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # blendet „0. GUIDE TV“ aus
close_on_select: true
power_on_delay: 6                     # Sekunden zwischen Einschalten und Senderwechsel (Sender im Standby gewählt)
builtin_logos: true                   # echte Senderlogos
favorites: [1, 2, 3, 5, 6, "ARTE"]    # anfängliche Favoriten (Nummer oder Name)
logo_path: /local/logos/              # Ordner der integrierten Logos (Standard: logos/ neben der Karte)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Option | Standard | Beschreibung |
| --- | --- | --- |
| `entity` | **erforderlich** | Der `media_player` der Integration liveboxtvuhd |
| `remote_entity` | auto | Die `remote`-Entität des Receivers (Fernbedienung und Ziffernblock) |
| `name` | Name der Entität | Angezeigter Titel |
| `default_panel` | `none` | Beim Laden geöffnetes Panel |
| `channel_layout` | `grid` | Sender als Logo-Raster oder als Liste anzeigen |
| `list_height` | `340` | Max. Höhe (px) der Senderliste |
| `show_artwork` | `true` | Sendungsbild als Hintergrund der Kopfzeile |
| `show_progress` | `true` | Fortschrittsbalken der Sendung |
| `show_volume` | `true` | Schaltflächen für Lautstärke / Stummschalten |
| `show_remote` | `true` | Schaltfläche Fernbedienung |
| `show_keypad` | `true` | Schaltfläche Ziffernblock |
| `hide_guide` | `false` | Eintrag „GUIDE TV“ ausblenden |
| `close_on_select` | `true` | Liste nach der Senderwahl schließen |
| `power_on_delay` | `6` | Wartezeit in Sekunden zwischen Einschalten und Senderwechsel, wenn ein Sender im Standby gewählt wird |
| `builtin_logos` | `true` | Integrierte Logos verwenden |
| `logo_path` | `logos/` neben der Karte | Ordner mit den integrierten Logos |
| `favorites` | `[]` | Anfängliche Favoriten (Nummern oder Namen) |
| `logos` | `{}` | Logos nach Name, Nummer oder Quelle (`"1. TF1"`) |
| `logo_template` | – | URL-Vorlage: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Senderlogos
Die Karte enthält die **echten Senderlogos**, **lokal** gespeichert im Ordner
[`dist/logos/`](dist/logos) (226 Dateien, 3,5 MB, max. 256 px):

| Liste der Integration | Sender | Mit Logo | Ohne Logo |
| --- | --- | --- | --- |
| Frankreich (Standard) | 247 | **247** | — („GUIDE TV“ zeigt das Guide-Symbol) |
| Karibik | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polen | 210 | 4 | noch nicht unterstützt |

Quellen: das freie Repository [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 Dateien), die Datenbank
[iptv-org](https://github.com/iptv-org/database) (56 Dateien: imgur, Wikimedia, Websites der Sender),
[picons](https://github.com/picons/picons) (Trace Tropical) und [france.tv](https://www.france.tv/) (Mieux).
Die Einzelheiten pro Datei stehen in [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Mehrere Sender teilen sich eine Datei (die Regionalfenster verwenden das Logo von France 3, Marmite TV das von
Marmiton TV, Gulli Max das von Gulli…). Zu dunkle Logos werden auf hellem Hintergrund angezeigt. Sender ohne Logo
behalten ein farbiges Abzeichen.

Reihenfolge: `logos` → `logo_template` → lokales Logo → dasselbe Logo online → Abzeichen.
Für eigene Bilder lege sie z. B. in `config/www/mes-logos/` ab und verwende
`logo_template: /local/mes-logos/{slug}.png` oder `logos:` für einzelne Sender.
`builtin_logos: false` deaktiviert die integrierten Logos.

Um die Logos erneut herunterzuladen (nach einer Änderung der Tabelle `CHANNEL_LOGOS` der Karte):
`python tools/fetch_logos.py .` (erfordert Pillow). `test/logos.html` zeigt die Übersicht der Online-Logos.

### Standby-Modus
Ist der Receiver ausgeschaltet, schrumpft die Karte auf eine einzige Zeile: Name, Zustand, Schaltflächen **Sender**
und **Ein/Aus**. Die Wahl eines Senders aus der Liste schaltet den Receiver ein, wartet `power_on_delay` Sekunden,
bis er hochgefahren ist, und wechselt dann zum Sender. Braucht dein Receiver länger zum Starten, erhöhe diese Verzögerung.

| Helles Design | Dunkles Design |
| --- | --- |
| ![Karte im Standby, helles Design](docs/veille-clair.png) | ![Karte im Standby, dunkles Design](docs/veille-sombre.png) |

### Favoriten und zuletzt gesehene Sender
Tippe auf den Stern eines Senders, um ihn zu den Favoriten hinzuzufügen. Favoriten und zuletzt gesehene Sender werden in deinem
**Home-Assistant-Konto** gespeichert: Sie liegen auf dem Server und stehen auf all deinen Geräten zur Verfügung (Browser,
Companion-App…). Jede HA-Person hat ihre eigenen Favoriten. Eine lokale Kopie dient als Ersatz, wenn der Server nicht
erreichbar ist; bereits in einem Browser gespeicherte Favoriten werden beim ersten Öffnen an das Konto übertragen. Die Liste `favorites` der Konfiguration dient als Ausgangspunkt, solange keine Favoriten geändert wurden.

### Sprachen
Die Karte folgt der Sprache, die in deinem Home-Assistant-Benutzerprofil eingestellt ist: Englisch, Französisch, Deutsch,
Spanisch, Italienisch, Niederländisch, Polnisch, Portugiesisch, brasilianisches Portugiesisch, Schwedisch, Dänisch,
Norwegisch, Tschechisch, Russisch, Ukrainisch und vereinfachtes Chinesisch. Jede andere Sprache fällt auf Englisch zurück.
Die Sendernamen stammen aus der Integration und werden nicht übersetzt.

## Tipps
- Im Suchfeld wählt **Enter** das erste Ergebnis; gib eine Nummer (`40`) oder einen Namen (`canal`) ein.
- Der Ziffernblock bestätigt nach 2 s von selbst. Steht die Nummer nicht in der Liste, werden die Ziffern an die Fernbedienung gesendet.
- Die Ein/Aus-Taste sendet `turn_on`, wenn der Receiver aus ist, sonst `turn_off` (die POWER-Taste der Box schaltet um).

## Lizenz
Der Code steht unter der [MIT](LICENSE)-Lizenz.
Die Logos in [`dist/logos/`](dist/logos) sind davon ausgenommen: Es sind eingetragene Marken ihrer
jeweiligen Inhaber, bereitgestellt für den persönlichen, nicht kommerziellen Gebrauch. Ihre Quellen sind in
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md) aufgeführt.
