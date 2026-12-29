[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | **Norsk** | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![HACS-validering](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Åpne i Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Lyst tema | Mørkt tema |
| --- | --- |
| ![Forhåndsvisning med lyst tema: kanalliste og fjernkontroll](docs/apercu-clair.png) | ![Forhåndsvisning med mørkt tema: kanalliste og fjernkontroll](docs/apercu-sombre.png) |

**[▶ Prøv nettdemoen](https://aubierr.github.io/ha-livebox-card/test/?lang=nb)** (simulert TV-dekoder, ingen installasjon nødvendig)
· [med flere TV-dekodere](https://aubierr.github.io/ha-livebox-card/test/?lang=nb&n=3)

Lovelace-kort for Home Assistant som styrer **Orange TV UHD-dekoderen** via integrasjonen
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Topptekst med **gjeldende program** (EPG-bilde, tittel, sesong/episode, fremdriftslinje i sanntid)
- **Kanalbytte** fra en søkbar liste (rutenett eller liste), med **favoritter** og **nylige kanaler**
- Kontroller: på/av, kanal +/−, spill av/pause, volum +/−, demp
- Innebygd **fjernkontroll** (retningstaster, OK, tilbake, meny, guide, VOD, spol tilbake/fremover, opptak)
- **Talltastatur**: skriv `6` → M6, kanalen gjenkjennes og velges automatisk
- Optimistisk oppdatering: den valgte kanalen vises med en gang, deretter oppdateres entiteten (integrasjonen spør bare TV-dekoderen hvert 30. sekund)
- **Kompakt hvilemodus**: når TV-dekoderen er av, krymper kortet til én linje; velger du en kanal, slås den på og bytter deretter til kanalen
- Visuell redigering, lyst/mørkt tema
- Grensesnitt på **16 språk**, etter språket i Home Assistant-profilen din

## Installasjon

Krever Home Assistant 2024.11 eller nyere og integrasjonen liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 eller nyere)
Enklest: klikk på denne knappen, den åpner kortet direkte i Marketplace i din Home Assistant.

[![Åpne i Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Eller manuelt:
1. *Innstillinger → Marketplace → Legg til fra lenke* → skriv inn `https://github.com/aubierr/ha-livebox-card`, og velg *Legg til* (type **Dashboard** hvis du blir spurt).
2. Installer **Livebox TV Card**, og last deretter inn nettleseren på nytt.

### HACS (Home Assistant 2026.10 eller eldre)
Enklest: klikk på denne knappen, den åpner kortet direkte i HACS i din Home Assistant.

[![Åpne i HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Eller manuelt:
1. HACS → ⋮ → *Egendefinerte repositories* → legg til `https://github.com/aubierr/ha-livebox-card`, type **Dashboard**
   ([HACS-hjelp om egendefinerte repositories](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Installer **Livebox TV Card**, og last deretter inn nettleseren på nytt.

Har du ikke HACS ennå? Følg [installasjonsveiledningen for HACS](https://hacs.xyz/docs/use/).

### Manuelt
1. Kopier innholdet i mappen [`dist/`](dist) (filen `livebox-tv-card.js` **og mappen `logos/`**) til `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Innstillinger → Dashbord → ⋮ → Ressurser* → legg til `/local/livebox-tv-card.js` (type **JavaScript-modul**).
3. Last inn nettleseren på nytt (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

Kortet ser etter logoene i mappen `logos/` ved siden av `.js`-filen. Hvis de ikke finnes der
(for eksempel hvis HACS bare installerte `.js`-filen), lastes de automatisk fra internett.
For å lagre dem et annet sted bruker du `logo_path`, f.eks. `logo_path: /local/livebox-logos/`.

## Konfigurasjon

Minimal:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Fullstendig:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # oppdages automatisk (samme enhet) hvis utelatt
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # skjuler «0. GUIDE TV»
close_on_select: true
power_on_delay: 6                     # sekunder mellom påslåing og kanalbytte (kanal valgt i hvilemodus)
builtin_logos: true                   # ekte kanallogoer
favorites: [1, 2, 3, 5, 6, "ARTE"]    # startfavoritter (nummer eller navn)
logo_path: /local/logos/              # mappe med innebygde logoer (standard: logos/ ved siden av kortet)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Alternativ | Standard | Beskrivelse |
| --- | --- | --- |
| `entity` | **påkrevd** | `media_player` fra integrasjonen liveboxtvuhd |
| `remote_entity` | auto | TV-dekoderens `remote`-entitet (fjernkontroll og talltastatur) |
| `name` | entitetens navn | Tittel som vises |
| `default_panel` | `none` | Panel som er åpent ved innlasting |
| `channel_layout` | `grid` | Kanaler som rutenett med logoer eller som liste |
| `list_height` | `340` | Maks. høyde (px) på kanallisten |
| `show_artwork` | `true` | Programbilde som bakgrunn i toppteksten |
| `show_progress` | `true` | Programmets fremdriftslinje |
| `show_volume` | `true` | Knapper for volum / demping |
| `show_remote` | `true` | Knapp for fjernkontroll |
| `show_keypad` | `true` | Knapp for talltastatur |
| `hide_guide` | `false` | Skjul oppføringen «GUIDE TV» |
| `close_on_select` | `true` | Lukk listen etter at en kanal er valgt |
| `power_on_delay` | `6` | Sekunder å vente mellom påslåing og kanalbytte når en kanal velges i hvilemodus |
| `builtin_logos` | `true` | Bruk de innebygde logoene |
| `logo_path` | `logos/` ved siden av kortet | Mappe med de innebygde logoene |
| `favorites` | `[]` | Startfavoritter (numre eller navn) |
| `logos` | `{}` | Logoer etter navn, nummer eller kilde (`"1. TF1"`) |
| `logo_template` | – | URL-mal: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Kanallogoer
Kortet inneholder kanalenes **ekte logoer**, lagret **lokalt** i mappen
[`dist/logos/`](dist/logos) (226 filer, 3,5 MB, maks. 256 px):

| Integrasjonens liste | Kanaler | Med logo | Uten logo |
| --- | --- | --- | --- |
| Frankrike (standard) | 247 | **247** | — («GUIDE TV» viser guide-ikonet) |
| Karibia | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polen | 210 | 4 | støttes ikke ennå |

Kilder: det åpne repositoryet [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 filer), databasen
[iptv-org](https://github.com/iptv-org/database) (56 filer: imgur, Wikimedia, kanalenes nettsteder),
[picons](https://github.com/picons/picons) (Trace Tropical) og [france.tv](https://www.france.tv/) (Mieux).
Detaljene fil for fil står i [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Flere kanaler deler en fil (regionale sendinger bruker logoen til France 3, Marmite TV bruker
Marmiton TVs, Gulli Max bruker Gullis…). Logoer som er for mørke, vises på lys bakgrunn. Kanaler uten logo
beholder et farget merke.

Prioritetsrekkefølge: `logos` → `logo_template` → lokal logo → samme logo på nett → merke.
Legg egne bilder f.eks. i `config/www/mes-logos/`, og bruk
`logo_template: /local/mes-logos/{slug}.png` eller `logos:` for enkelte kanaler.
`builtin_logos: false` slår av de innebygde logoene.

Slik laster du ned logoene på nytt (etter endring av kortets tabell `CHANNEL_LOGOS`):
`python tools/fetch_logos.py .` (krever Pillow). `test/logos.html` viser en oversikt over logoene på nett.

### Hvilemodus
Når TV-dekoderen er av, krymper kortet til én linje: navn, tilstand, knappene **Kanaler**
og **på/av**. Velger du en kanal i listen, slås TV-dekoderen på, det ventes `power_on_delay` sekunder mens den
starter, og deretter byttes det til kanalen. Hvis TV-dekoderen din bruker lengre tid på å starte, kan du øke forsinkelsen.

| Lyst tema | Mørkt tema |
| --- | --- |
| ![Kort i hvilemodus, lyst tema](docs/veille-clair.png) | ![Kort i hvilemodus, mørkt tema](docs/veille-sombre.png) |

### Favoritter og nylige
Trykk på stjernen til en kanal for å legge den til i favorittene. Favoritter og nylige kanaler lagres i
**Home Assistant-kontoen** din: de ligger på serveren og deles mellom alle enhetene dine (nettleser,
Companion-appen…). Hver HA-bruker har sine egne favoritter. En lokal kopi brukes som reserve hvis serveren ikke
kan nås; favoritter som allerede finnes i en nettleser, sendes til kontoen første gang kortet åpnes. Listen `favorites` i konfigurasjonen brukes som utgangspunkt så lenge ingen favoritter er endret.

### Språk
Kortet følger språket som er valgt i Home Assistant-brukerprofilen din: engelsk, fransk, tysk, spansk,
italiensk, nederlandsk, polsk, portugisisk, brasiliansk portugisisk, svensk, dansk, norsk, tsjekkisk, russisk,
ukrainsk og forenklet kinesisk. Alle andre språk vises på engelsk. Kanalnavnene kommer fra integrasjonen og
oversettes ikke.

## Tips
- I søkefeltet velger **Enter** det første resultatet; skriv et nummer (`40`) eller et navn (`canal`).
- Talltastaturet bekrefter av seg selv etter 2 s. Hvis nummeret ikke finnes i listen, sendes sifrene til fjernkontrollen.
- Av/på-knappen sender `turn_on` hvis TV-dekoderen er av, og ellers `turn_off` (boksens POWER-tast veksler mellom de to).

## Lisens
Koden distribueres under [MIT](LICENSE)-lisensen.
Logoene i [`dist/logos/`](dist/logos) omfattes ikke: de er registrerte varemerker som tilhører sine
respektive eiere, og leveres for personlig, ikke-kommersiell bruk. Kildene deres står i
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
