[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | **Nederlands** | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![HACS-validatie](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Openen in de Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Licht thema | Donker thema |
| --- | --- |
| ![Voorbeeld in licht thema: zenderlijst en afstandsbediening](docs/apercu-clair.png) | ![Voorbeeld in donker thema: zenderlijst en afstandsbediening](docs/apercu-sombre.png) |

**[▶ Probeer de online demo](https://aubierr.github.io/ha-livebox-card/test/?lang=nl)** (gesimuleerde decoder, geen installatie nodig)
· [met meerdere decoders](https://aubierr.github.io/ha-livebox-card/test/?lang=nl&n=3)

Lovelace-kaart voor Home Assistant die de **Orange TV UHD-decoder** bedient via de integratie
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Koptekst met het **huidige programma** (EPG-afbeelding, titel, seizoen/aflevering, live voortgangsbalk)
- **Zenderwissel** via een doorzoekbare lijst (raster of lijst), met **favorieten** en **recente zenders**
- Bediening: aan/uit, zender +/−, afspelen/pauze, volume +/−, dempen
- Ingebouwde **afstandsbediening** (richtingtoetsen, OK, terug, menu, gids, VOD, terug-/vooruitspoelen, opnemen)
- **Cijfertoetsen**: typ `6` → M6, de zender wordt herkend en automatisch geselecteerd
- Optimistische update: de gekozen zender verschijnt meteen, daarna wordt de entiteit ververst (de integratie vraagt de decoder maar elke 30 s op)
- **Compacte stand-bymodus**: staat de decoder uit, dan krimpt de kaart tot één regel; een zender kiezen zet hem aan en schakelt daarna over
- Visuele editor, licht/donker thema
- Interface in **16 talen**, volgens de taal van je Home Assistant-profiel

## Installatie

Vereist Home Assistant 2024.11 of nieuwer en de integratie liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 of nieuwer)
Het eenvoudigst: klik op deze knop, hij opent de kaart direct in de Marketplace van je Home Assistant.

[![Openen in de Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Of handmatig:
1. *Instellingen → Marketplace → Toevoegen via link* → voer `https://github.com/aubierr/ha-livebox-card` in en kies *Toevoegen* (type **Dashboard** indien gevraagd).
2. Installeer **Livebox TV Card** en herlaad daarna de browser.

### HACS (Home Assistant 2026.10 of ouder)
Het eenvoudigst: klik op deze knop, hij opent de kaart direct in de HACS van je Home Assistant.

[![Openen in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Of handmatig:
1. HACS → ⋮ → *Aangepaste repositories* → voeg `https://github.com/aubierr/ha-livebox-card` toe, type **Dashboard**
   ([HACS-hulp over aangepaste repositories](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Installeer **Livebox TV Card** en herlaad daarna de browser.

Is HACS nog niet geïnstalleerd? Volg de [HACS-installatiegids](https://hacs.xyz/docs/use/).

### Handmatig
1. Kopieer de inhoud van de map [`dist/`](dist) (het bestand `livebox-tv-card.js` **en de map `logos/`**) naar `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Instellingen → Dashboards → ⋮ → Bronnen* → voeg `/local/livebox-tv-card.js` toe (type **JavaScript-module**).
3. Herlaad de browser (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

De kaart zoekt de logo's in de map `logos/` naast het `.js`-bestand. Staan ze daar niet
(bijvoorbeeld als HACS alleen het `.js`-bestand heeft geïnstalleerd), dan laadt ze ze automatisch van internet.
Om ze ergens anders op te slaan, gebruik je `logo_path`, bijv. `logo_path: /local/livebox-logos/`.

## Configuratie

Minimaal:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Volledig:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # automatisch gedetecteerd (zelfde apparaat) indien weggelaten
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # verbergt „0. GUIDE TV”
close_on_select: true
power_on_delay: 6                     # seconden tussen inschakelen en zenderwissel (zender gekozen in stand-by)
builtin_logos: true                   # echte zenderlogo's
favorites: [1, 2, 3, 5, 6, "ARTE"]    # initiële favorieten (nummer of naam)
logo_path: /local/logos/              # map met ingebouwde logo's (standaard: logos/ naast de kaart)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Optie | Standaard | Beschrijving |
| --- | --- | --- |
| `entity` | **verplicht** | De `media_player` van de integratie liveboxtvuhd |
| `remote_entity` | auto | De `remote`-entiteit van de decoder (afstandsbediening en cijfertoetsen) |
| `name` | naam van de entiteit | Weergegeven titel |
| `default_panel` | `none` | Paneel dat bij het laden open is |
| `channel_layout` | `grid` | Zenders als raster van logo's of als lijst |
| `list_height` | `340` | Max. hoogte (px) van de zenderlijst |
| `show_artwork` | `true` | Programma-afbeelding als achtergrond van de koptekst |
| `show_progress` | `true` | Voortgangsbalk van het programma |
| `show_volume` | `true` | Knoppen volume / dempen |
| `show_remote` | `true` | Knop afstandsbediening |
| `show_keypad` | `true` | Knop cijfertoetsen |
| `hide_guide` | `false` | Het item „GUIDE TV” verbergen |
| `close_on_select` | `true` | De lijst sluiten na het kiezen van een zender |
| `power_on_delay` | `6` | Seconden wachten tussen inschakelen en zenderwissel, als een zender in stand-by wordt gekozen |
| `builtin_logos` | `true` | De ingebouwde logo's gebruiken |
| `logo_path` | `logos/` naast de kaart | Map met de ingebouwde logo's |
| `favorites` | `[]` | Initiële favorieten (nummers of namen) |
| `logos` | `{}` | Logo's per naam, nummer of bron (`"1. TF1"`) |
| `logo_template` | – | URL-sjabloon: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Zenderlogo's
De kaart bevat de **echte zenderlogo's**, **lokaal** opgeslagen in de map
[`dist/logos/`](dist/logos) (226 bestanden, 3,5 MB, max. 256 px):

| Lijst van de integratie | Zenders | Met logo | Zonder logo |
| --- | --- | --- | --- |
| Frankrijk (standaard) | 247 | **247** | — („GUIDE TV” toont het gidspictogram) |
| Caraïben | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polen | 210 | 4 | nog niet ondersteund |

Bronnen: de open repository [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 bestanden), de database
[iptv-org](https://github.com/iptv-org/database) (56 bestanden: imgur, Wikimedia, websites van zenders),
[picons](https://github.com/picons/picons) (Trace Tropical) en [france.tv](https://www.france.tv/) (Mieux).
De details per bestand staan in [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Meerdere zenders delen een bestand (regionale uitzendingen gebruiken het logo van France 3, Marmite TV dat van
Marmiton TV, Gulli Max dat van Gulli…). Te donkere logo's worden op een lichte achtergrond getoond. Zenders zonder logo
houden een gekleurde badge.

Volgorde: `logos` → `logo_template` → lokaal logo → hetzelfde logo online → badge.
Voor eigen afbeeldingen zet je ze bijv. in `config/www/mes-logos/` en gebruik je
`logo_template: /local/mes-logos/{slug}.png` of `logos:` voor enkele zenders.
`builtin_logos: false` schakelt de ingebouwde logo's uit.

Om de logo's opnieuw te downloaden (na het wijzigen van de tabel `CHANNEL_LOGOS` van de kaart):
`python tools/fetch_logos.py .` (vereist Pillow). `test/logos.html` toont het overzicht van de online logo's.

### Stand-bymodus
Als de decoder uit staat, krimpt de kaart tot één regel: naam, status, knoppen **Zenders**
en **aan/uit**. Een zender kiezen uit de lijst zet de decoder aan, wacht `power_on_delay` seconden tot hij
opgestart is en schakelt dan over. Duurt het opstarten van je decoder langer, verhoog dan deze vertraging.

| Licht thema | Donker thema |
| --- | --- |
| ![Kaart in stand-by, licht thema](docs/veille-clair.png) | ![Kaart in stand-by, donker thema](docs/veille-sombre.png) |

### Favorieten en recente zenders
Tik op de ster van een zender om hem aan je favorieten toe te voegen. Favorieten en recente zenders worden opgeslagen in je
**Home Assistant-account**: ze staan op de server en worden gedeeld tussen al je apparaten (browser, Companion-app…).
Elke HA-gebruiker heeft eigen favorieten. Een lokale kopie dient als reserve als de server niet bereikbaar is;
favorieten die al in een browser staan, worden bij de eerste keer openen naar het account gestuurd. De lijst `favorites` uit de configuratie dient als startpunt zolang er geen favorieten zijn gewijzigd.

### Talen
De kaart volgt de taal die in je Home Assistant-gebruikersprofiel is ingesteld: Engels, Frans, Duits, Spaans,
Italiaans, Nederlands, Pools, Portugees, Braziliaans-Portugees, Zweeds, Deens, Noors, Tsjechisch, Russisch,
Oekraïens en vereenvoudigd Chinees. Elke andere taal valt terug op Engels. Zendernamen komen uit de integratie
en worden niet vertaald.

## Tips
- In het zoekveld selecteert **Enter** het eerste resultaat; typ een nummer (`40`) of een naam (`canal`).
- De cijfertoetsen bevestigen vanzelf na 2 s. Staat het nummer niet in de lijst, dan worden de cijfers naar de afstandsbediening gestuurd.
- De aan/uit-knop stuurt `turn_on` als de decoder uit staat en anders `turn_off` (de POWER-toets van de box is een schakelaar).

## Licentie
De code wordt verspreid onder de [MIT](LICENSE)-licentie.
De logo's in [`dist/logos/`](dist/logos) vallen daar niet onder: het zijn geregistreerde handelsmerken van hun
respectieve eigenaren, beschikbaar gesteld voor persoonlijk, niet-commercieel gebruik. Hun bronnen staan in
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
