**English** | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![HACS validation](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Open in the Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Light theme | Dark theme |
| --- | --- |
| ![Light theme preview: channel list and remote](docs/apercu-clair.png) | ![Dark theme preview: channel list and remote](docs/apercu-sombre.png) |

**[▶ Try the online demo](https://aubierr.github.io/ha-livebox-card/test/?lang=en)** (simulated set-top box, nothing to install)
· [with several set-top boxes](https://aubierr.github.io/ha-livebox-card/test/?lang=en&n=3)

Lovelace card for Home Assistant that controls the **Orange TV UHD set-top box** through the
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd) integration.

- Header with the **current program** (EPG artwork, title, season/episode, live progress bar)
- **Channel switching** from a searchable list (grid or list), with **favorites** and **recent channels**
- Controls: power, channel +/−, play/pause, volume +/−, mute
- Built-in **remote** (directional pad, OK, back, menu, guide, VOD, rewind/fast forward, record)
- **Keypad**: type `6` → M6, the channel is recognized and selected automatically
- Optimistic update: the chosen channel is shown immediately, then the entity is refreshed (the integration only polls the set-top box every 30 s)
- **Compact standby mode**: when the set-top box is off, the card shrinks to a single line; choosing a channel turns it on and then switches to it
- Visual editor, light/dark themes
- Interface in **16 languages**, following the language of your Home Assistant profile

## Installation

Requires Home Assistant 2024.11 or later and the liveboxtvuhd integration.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 or later)
The easiest way: click this button, it opens the card directly in the Marketplace of your Home Assistant.

[![Open in the Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Or manually:
1. *Settings → Marketplace → Add from link* → enter `https://github.com/aubierr/ha-livebox-card`, then *Add* (type **Dashboard** if asked).
2. Install **Livebox TV Card**, then reload your browser.

### HACS (Home Assistant 2026.10 or earlier)
The easiest way: click this button, it opens the card directly in the HACS of your Home Assistant.

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Or manually:
1. HACS → ⋮ → *Custom repositories* → add `https://github.com/aubierr/ha-livebox-card`, type **Dashboard**
   ([HACS help on custom repositories](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Install **Livebox TV Card**, then reload your browser.

HACS not installed yet? Follow the [HACS installation guide](https://hacs.xyz/docs/use/).

### Manual
1. Copy the contents of the [`dist/`](dist) folder (the `livebox-tv-card.js` file **and the `logos/` folder**) to `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Settings → Dashboards → ⋮ → Resources* → add `/local/livebox-tv-card.js` (type **JavaScript module**).
3. Reload your browser (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

The card looks for logos in the `logos/` folder next to the `.js` file. If they are not there
(for example if HACS only installed the `.js` file), it loads them automatically from the Internet.
To store them elsewhere, use `logo_path`, e.g. `logo_path: /local/livebox-logos/`.

## Configuration

Minimal:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Full:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # auto-detected (same device) if omitted
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # hides "0. GUIDE TV"
close_on_select: true
power_on_delay: 6                     # seconds between power-on and channel change (channel chosen in standby)
builtin_logos: true                   # real channel logos
favorites: [1, 2, 3, 5, 6, "ARTE"]    # initial favorites (number or name)
logo_path: /local/logos/              # built-in logos folder (default: logos/ next to the card)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Option | Default | Description |
| --- | --- | --- |
| `entity` | **required** | The `media_player` of the liveboxtvuhd integration |
| `remote_entity` | auto | The set-top box `remote` entity (remote and keypad) |
| `name` | entity name | Displayed title |
| `default_panel` | `none` | Panel open on load |
| `channel_layout` | `grid` | Channels shown as a grid of logos or as a list |
| `list_height` | `340` | Max. height (px) of the channel list |
| `show_artwork` | `true` | Program artwork as header background |
| `show_progress` | `true` | Program progress bar |
| `show_volume` | `true` | Volume / mute buttons |
| `show_remote` | `true` | Remote button |
| `show_keypad` | `true` | Keypad button |
| `hide_guide` | `false` | Hide the "GUIDE TV" entry |
| `close_on_select` | `true` | Close the list after choosing a channel |
| `power_on_delay` | `6` | Seconds to wait between power-on and channel change, when a channel is chosen in standby |
| `builtin_logos` | `true` | Use the built-in logos |
| `logo_path` | `logos/` next to the card | Folder containing the built-in logos |
| `favorites` | `[]` | Initial favorites (numbers or names) |
| `logos` | `{}` | Logos by name, number or source (`"1. TF1"`) |
| `logo_template` | – | URL template: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Channel logos
The card includes the **real channel logos**, stored **locally** in the
[`dist/logos/`](dist/logos) folder (226 files, 3.5 MB, 256 px max):

| Integration list | Channels | With logo | Without logo |
| --- | --- | --- | --- |
| France (default) | 247 | **247** | — ("GUIDE TV" shows the guide icon) |
| Caribbean | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Poland | 210 | 4 | not supported yet |

Sources: the open repository [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 files), the
[iptv-org](https://github.com/iptv-org/database) database (56 files: imgur, Wikimedia, channel websites),
[picons](https://github.com/picons/picons) (Trace Tropical) and [france.tv](https://www.france.tv/) (Mieux).
The file-by-file details are in [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Several channels share a file (regional opt-outs use the France 3 logo, Marmite TV uses Marmiton TV's,
Gulli Max uses Gulli's…). Logos that are too dark are shown on a light background. Channels without a logo
keep a colored badge.

Priority order: `logos` → `logo_template` → local logo → same logo online → badge.
For your own images, put them e.g. in `config/www/mes-logos/` and use
`logo_template: /local/mes-logos/{slug}.png`, or `logos:` for a few channels.
`builtin_logos: false` disables the built-in logos.

To download the logos again (after changing the card's `CHANNEL_LOGOS` table):
`python tools/fetch_logos.py .` (requires Pillow). `test/logos.html` shows the sheet of online logos.

### Standby mode
When the set-top box is off, the card shrinks to a single line: name, state, **Channels** and
**power** buttons. Choosing a channel from the list turns on the set-top box, waits `power_on_delay` seconds
for it to start, then switches to the channel. If your set-top box takes longer to start, increase this delay.

| Light theme | Dark theme |
| --- | --- |
| ![Card in standby, light theme](docs/veille-clair.png) | ![Card in standby, dark theme](docs/veille-sombre.png) |

### Favorites and recent channels
Tap a channel's star to add it to your favorites. Favorites and recent channels are saved in your
**Home Assistant account**: they are stored on the server and shared across all your devices (browser,
Companion app…). Each HA user has their own favorites. A local copy is used as a fallback if the server cannot
be reached; favorites already stored in a browser are sent to the account the first time the card opens. The `favorites` list in the configuration is used as a starting point until favorites have been changed.

### Languages
The card follows the language set in your Home Assistant user profile: English, French, German, Spanish,
Italian, Dutch, Polish, Portuguese, Brazilian Portuguese, Swedish, Danish, Norwegian, Czech, Russian, Ukrainian
and Simplified Chinese. Any other language falls back to English. Channel names come from the integration
and are not translated.

## Tips
- In the search field, **Enter** selects the first result; type a number (`40`) or a name (`canal`).
- The keypad confirms on its own after 2 s. If the number is not in the list, the digits are sent to the remote.
- The power button sends `turn_on` if the set-top box is off and `turn_off` otherwise (the box's POWER key is a toggle).

## License
The code is released under the [MIT](LICENSE) license.
The logos in [`dist/logos/`](dist/logos) are not covered by it: they are trademarks owned by their
respective holders, provided for personal, non-commercial use. Their sources are listed in
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
