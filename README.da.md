[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | **Dansk** | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![HACS-validering](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Åbn i Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Lyst tema | Mørkt tema |
| --- | --- |
| ![Forhåndsvisning med lyst tema: kanalliste og fjernbetjening](docs/apercu-clair.png) | ![Forhåndsvisning med mørkt tema: kanalliste og fjernbetjening](docs/apercu-sombre.png) |

**[▶ Prøv onlinedemoen](https://aubierr.github.io/ha-livebox-card/test/?lang=da)** (simuleret tv-boks, ingen installation nødvendig)
· [med flere tv-bokse](https://aubierr.github.io/ha-livebox-card/test/?lang=da&n=3)

Lovelace-kort til Home Assistant, der styrer **Orange TV UHD-boksen** via integrationen
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Overskrift med det **aktuelle program** (EPG-billede, titel, sæson/afsnit, statuslinje i realtid)
- **Kanalskift** fra en søgbar liste (gitter eller liste) med **favoritter** og **seneste kanaler**
- Knapper: tænd/sluk, kanal +/−, afspil/pause, lydstyrke +/−, lydløs
- Indbygget **fjernbetjening** (retningstaster, OK, tilbage, menu, guide, VOD, spol tilbage/frem, optag)
- **Taltastatur**: skriv `6` → M6, kanalen genkendes og vælges automatisk
- Optimistisk opdatering: den valgte kanal vises med det samme, og derefter opdateres entiteten (integrationen spørger kun tv-boksen hvert 30. sekund)
- **Kompakt standbytilstand**: når tv-boksen er slukket, skrumper kortet til én linje; vælger du en kanal, tændes den og skifter derefter til kanalen
- Visuel editor, lyst/mørkt tema
- Brugerflade på **16 sprog**, efter sproget i din Home Assistant-profil

## Installation

Kræver Home Assistant 2024.11 eller nyere og integrationen liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 eller nyere)
Det nemmeste: klik på denne knap, den åbner kortet direkte i Marketplace i din Home Assistant.

[![Åbn i Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Eller manuelt:
1. *Indstillinger → Marketplace → Tilføj fra link* → indtast `https://github.com/aubierr/ha-livebox-card`, og vælg *Tilføj* (type **Dashboard**, hvis du bliver spurgt).
2. Installer **Livebox TV Card**, og genindlæs derefter browseren.

### HACS (Home Assistant 2026.10 eller ældre)
Det nemmeste: klik på denne knap, den åbner kortet direkte i HACS i din Home Assistant.

[![Åbn i HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Eller manuelt:
1. HACS → ⋮ → *Brugerdefinerede repositories* → tilføj `https://github.com/aubierr/ha-livebox-card`, type **Dashboard**
   ([HACS-hjælp om brugerdefinerede repositories](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Installer **Livebox TV Card**, og genindlæs derefter browseren.

Har du ikke HACS endnu? Følg [installationsvejledningen til HACS](https://hacs.xyz/docs/use/).

### Manuelt
1. Kopiér indholdet af mappen [`dist/`](dist) (filen `livebox-tv-card.js` **og mappen `logos/`**) til `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Indstillinger → Dashboards → ⋮ → Ressourcer* → tilføj `/local/livebox-tv-card.js` (type **JavaScript-modul**).
3. Genindlæs browseren (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

Kortet leder efter logoerne i mappen `logos/` ved siden af `.js`-filen. Hvis de ikke er der
(for eksempel hvis HACS kun installerede `.js`-filen), henter det dem automatisk fra internettet.
Hvis du vil gemme dem et andet sted, kan du bruge `logo_path`, f.eks. `logo_path: /local/livebox-logos/`.

## Konfiguration

Minimal:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Komplet:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # registreres automatisk (samme enhed), hvis udeladt
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # skjuler »0. GUIDE TV«
close_on_select: true
power_on_delay: 6                     # sekunder mellem tænding og kanalskift (kanal valgt i standby)
builtin_logos: true                   # rigtige kanallogoer
favorites: [1, 2, 3, 5, 6, "ARTE"]    # startfavoritter (nummer eller navn)
logo_path: /local/logos/              # mappe med indbyggede logoer (standard: logos/ ved siden af kortet)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Indstilling | Standard | Beskrivelse |
| --- | --- | --- |
| `entity` | **påkrævet** | `media_player` fra integrationen liveboxtvuhd |
| `remote_entity` | auto | Tv-boksens `remote`-entitet (fjernbetjening og taltastatur) |
| `name` | entitetens navn | Viste titel |
| `default_panel` | `none` | Panel, der er åbent ved indlæsning |
| `channel_layout` | `grid` | Kanaler som gitter af logoer eller som liste |
| `list_height` | `340` | Maks. højde (px) på kanallisten |
| `show_artwork` | `true` | Programbillede som baggrund i overskriften |
| `show_progress` | `true` | Programmets statuslinje |
| `show_volume` | `true` | Knapper til lydstyrke / lydløs |
| `show_remote` | `true` | Knap til fjernbetjening |
| `show_keypad` | `true` | Knap til taltastatur |
| `hide_guide` | `false` | Skjul punktet »GUIDE TV« |
| `close_on_select` | `true` | Luk listen, når en kanal er valgt |
| `power_on_delay` | `6` | Sekunder mellem tænding og kanalskift, når en kanal vælges i standby |
| `builtin_logos` | `true` | Brug de indbyggede logoer |
| `logo_path` | `logos/` ved siden af kortet | Mappe med de indbyggede logoer |
| `favorites` | `[]` | Startfavoritter (numre eller navne) |
| `logos` | `{}` | Logoer efter navn, nummer eller kilde (`"1. TF1"`) |
| `logo_template` | – | URL-skabelon: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Kanallogoer
Kortet indeholder kanalernes **rigtige logoer**, gemt **lokalt** i mappen
[`dist/logos/`](dist/logos) (226 filer, 3,5 MB, maks. 256 px):

| Integrationens liste | Kanaler | Med logo | Uden logo |
| --- | --- | --- | --- |
| Frankrig (standard) | 247 | **247** | — (»GUIDE TV« viser guide-ikonet) |
| Caribien | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polen | 210 | 4 | understøttes endnu ikke |

Kilder: det åbne repository [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 filer), databasen
[iptv-org](https://github.com/iptv-org/database) (56 filer: imgur, Wikimedia, kanalernes websteder),
[picons](https://github.com/picons/picons) (Trace Tropical) og [france.tv](https://www.france.tv/) (Mieux).
Detaljerne fil for fil findes i [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Flere kanaler deler en fil (de regionale udsendelser bruger France 3's logo, Marmite TV bruger
Marmiton TV's, Gulli Max bruger Gullis…). Logoer, der er for mørke, vises på lys baggrund. Kanaler uden logo
beholder et farvet mærke.

Prioritetsrækkefølge: `logos` → `logo_template` → lokalt logo → samme logo online → mærke.
Læg dine egne billeder f.eks. i `config/www/mes-logos/`, og brug
`logo_template: /local/mes-logos/{slug}.png` eller `logos:` til enkelte kanaler.
`builtin_logos: false` slår de indbyggede logoer fra.

Sådan henter du logoerne igen (efter ændring af kortets tabel `CHANNEL_LOGOS`):
`python tools/fetch_logos.py .` (kræver Pillow). `test/logos.html` viser en oversigt over logoerne online.

### Standbytilstand
Når tv-boksen er slukket, skrumper kortet til en enkelt linje: navn, tilstand, knapperne **Kanaler**
og **tænd/sluk**. Når du vælger en kanal på listen, tændes tv-boksen, der ventes `power_on_delay` sekunder,
mens den starter, og derefter skiftes der til kanalen. Hvis din tv-boks er længere tid om at starte, kan du øge forsinkelsen.

| Lyst tema | Mørkt tema |
| --- | --- |
| ![Kort i standby, lyst tema](docs/veille-clair.png) | ![Kort i standby, mørkt tema](docs/veille-sombre.png) |

### Favoritter og seneste
Tryk på en kanals stjerne for at føje den til favoritterne. Favoritter og seneste kanaler gemmes på din
**Home Assistant-konto**: de ligger på serveren og deles mellem alle dine enheder (browser, Companion-appen…).
Hver HA-bruger har sine egne favoritter. En lokal kopi bruges som reserve, hvis serveren ikke kan nås;
favoritter, der allerede findes i en browser, sendes til kontoen første gang kortet åbnes. Listen `favorites` i konfigurationen bruges som udgangspunkt, så længe ingen favoritter er ændret.

### Sprog
Kortet følger det sprog, der er valgt i din Home Assistant-brugerprofil: engelsk, fransk, tysk, spansk,
italiensk, nederlandsk, polsk, portugisisk, brasiliansk portugisisk, svensk, dansk, norsk, tjekkisk, russisk,
ukrainsk og forenklet kinesisk. Alle andre sprog vises på engelsk. Kanalnavnene kommer fra integrationen og
oversættes ikke.

## Tips
- I søgefeltet vælger **Enter** det første resultat; skriv et nummer (`40`) eller et navn (`canal`).
- Taltastaturet bekræfter af sig selv efter 2 s. Hvis nummeret ikke er på listen, sendes cifrene til fjernbetjeningen.
- Tænd/sluk-knappen sender `turn_on`, hvis tv-boksen er slukket, og ellers `turn_off` (boksens POWER-tast skifter mellem de to).

## Licens
Koden udgives under [MIT](LICENSE)-licensen.
Logoerne i [`dist/logos/`](dist/logos) er ikke omfattet: de er registrerede varemærker, der tilhører deres
respektive ejere, og stilles til rådighed til personlig, ikke-kommerciel brug. Deres kilder er angivet i
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
