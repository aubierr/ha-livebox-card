[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | **Svenska** | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![HACS-validering](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Öppna i Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Ljust tema | Mörkt tema |
| --- | --- |
| ![Förhandsvisning med ljust tema: kanallista och fjärrkontroll](docs/apercu-clair.png) | ![Förhandsvisning med mörkt tema: kanallista och fjärrkontroll](docs/apercu-sombre.png) |

**[▶ Prova onlinedemon](https://aubierr.github.io/ha-livebox-card/test/?lang=sv)** (simulerad digitalbox, ingen installation behövs)
· [med flera digitalboxar](https://aubierr.github.io/ha-livebox-card/test/?lang=sv&n=3)

Lovelace-kort för Home Assistant som styr **Orange TV UHD-digitalboxen** via integrationen
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Sidhuvud med **aktuellt program** (EPG-bild, titel, säsong/avsnitt, förloppsindikator i realtid)
- **Kanalbyte** från en sökbar lista (rutnät eller lista), med **favoriter** och **senaste kanaler**
- Kontroller: på/av, kanal +/−, spela/pausa, volym +/−, ljud av
- Inbyggd **fjärrkontroll** (styrkors, OK, tillbaka, meny, guide, VOD, spola bakåt/framåt, inspelning)
- **Sifferknappar**: skriv `6` → M6, kanalen känns igen och väljs automatiskt
- Optimistisk uppdatering: den valda kanalen visas direkt och sedan uppdateras entiteten (integrationen frågar bara digitalboxen var 30:e sekund)
- **Kompakt viloläge**: när digitalboxen är avstängd krymper kortet till en rad; att välja en kanal slår på den och byter sedan till kanalen
- Visuell redigerare, ljust/mörkt tema
- Gränssnitt på **16 språk**, enligt språket i din Home Assistant-profil

## Installation

Kräver Home Assistant 2024.11 eller senare och integrationen liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 eller senare)
Enklast: klicka på den här knappen, den öppnar kortet direkt i Marketplace i din Home Assistant.

[![Öppna i Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Eller manuellt:
1. *Inställningar → Marketplace → Lägg till från länk* → ange `https://github.com/aubierr/ha-livebox-card` och välj *Lägg till* (typ **Dashboard** om du tillfrågas).
2. Installera **Livebox TV Card** och ladda sedan om webbläsaren.

### HACS (Home Assistant 2026.10 eller tidigare)
Enklast: klicka på den här knappen, den öppnar kortet direkt i HACS i din Home Assistant.

[![Öppna i HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Eller manuellt:
1. HACS → ⋮ → *Anpassade arkiv* → lägg till `https://github.com/aubierr/ha-livebox-card`, typ **Dashboard**
   ([HACS-hjälp om anpassade arkiv](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Installera **Livebox TV Card** och ladda sedan om webbläsaren.

Har du inte HACS ännu? Följ [installationsguiden för HACS](https://hacs.xyz/docs/use/).

### Manuellt
1. Kopiera innehållet i mappen [`dist/`](dist) (filen `livebox-tv-card.js` **och mappen `logos/`**) till `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Inställningar → Instrumentpaneler → ⋮ → Resurser* → lägg till `/local/livebox-tv-card.js` (typ **JavaScript-modul**).
3. Ladda om webbläsaren (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

Kortet letar efter logotyperna i mappen `logos/` bredvid `.js`-filen. Om de inte finns där
(till exempel om HACS bara installerade `.js`-filen) laddas de automatiskt från internet.
Om du vill lagra dem någon annanstans använder du `logo_path`, t.ex. `logo_path: /local/livebox-logos/`.

## Konfiguration

Minimal:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Fullständig:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # identifieras automatiskt (samma enhet) om den utelämnas
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # döljer ”0. GUIDE TV”
close_on_select: true
power_on_delay: 6                     # sekunder mellan påslagning och kanalbyte (kanal vald i viloläge)
builtin_logos: true                   # riktiga kanallogotyper
favorites: [1, 2, 3, 5, 6, "ARTE"]    # ursprungliga favoriter (nummer eller namn)
logo_path: /local/logos/              # mapp för inbyggda logotyper (standard: logos/ bredvid kortet)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Alternativ | Standard | Beskrivning |
| --- | --- | --- |
| `entity` | **obligatorisk** | `media_player` från integrationen liveboxtvuhd |
| `remote_entity` | auto | Digitalboxens `remote`-entitet (fjärrkontroll och sifferknappar) |
| `name` | entitetens namn | Titel som visas |
| `default_panel` | `none` | Panel som är öppen vid inläsning |
| `channel_layout` | `grid` | Kanaler som rutnät med logotyper eller som lista |
| `list_height` | `340` | Max. höjd (px) för kanallistan |
| `show_artwork` | `true` | Programbild som bakgrund i sidhuvudet |
| `show_progress` | `true` | Programmets förloppsindikator |
| `show_volume` | `true` | Knappar för volym / ljud av |
| `show_remote` | `true` | Knapp för fjärrkontroll |
| `show_keypad` | `true` | Knapp för sifferknappar |
| `hide_guide` | `false` | Dölj posten ”GUIDE TV” |
| `close_on_select` | `true` | Stäng listan efter val av kanal |
| `power_on_delay` | `6` | Sekunder att vänta mellan påslagning och kanalbyte när en kanal väljs i viloläge |
| `builtin_logos` | `true` | Använd de inbyggda logotyperna |
| `logo_path` | `logos/` bredvid kortet | Mapp som innehåller de inbyggda logotyperna |
| `favorites` | `[]` | Ursprungliga favoriter (nummer eller namn) |
| `logos` | `{}` | Logotyper per namn, nummer eller källa (`"1. TF1"`) |
| `logo_template` | – | URL-mall: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Kanallogotyper
Kortet innehåller kanalernas **riktiga logotyper**, lagrade **lokalt** i mappen
[`dist/logos/`](dist/logos) (226 filer, 3,5 MB, max 256 px):

| Integrationens lista | Kanaler | Med logotyp | Utan logotyp |
| --- | --- | --- | --- |
| Frankrike (standard) | 247 | **247** | — (”GUIDE TV” visar guideikonen) |
| Karibien | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polen | 210 | 4 | stöds inte ännu |

Källor: det öppna arkivet [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 filer), databasen
[iptv-org](https://github.com/iptv-org/database) (56 filer: imgur, Wikimedia, kanalernas webbplatser),
[picons](https://github.com/picons/picons) (Trace Tropical) och [france.tv](https://www.france.tv/) (Mieux).
Detaljer fil för fil finns i [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Flera kanaler delar en fil (regionala sändningar använder France 3:s logotyp, Marmite TV använder
Marmiton TV:s, Gulli Max använder Gullis…). Logotyper som är för mörka visas på ljus bakgrund. Kanaler utan logotyp
behåller en färgad bricka.

Prioritetsordning: `logos` → `logo_template` → lokal logotyp → samma logotyp online → bricka.
Lägg dina egna bilder t.ex. i `config/www/mes-logos/` och använd
`logo_template: /local/mes-logos/{slug}.png` eller `logos:` för enstaka kanaler.
`builtin_logos: false` inaktiverar de inbyggda logotyperna.

För att ladda ned logotyperna igen (efter att ha ändrat kortets tabell `CHANNEL_LOGOS`):
`python tools/fetch_logos.py .` (kräver Pillow). `test/logos.html` visar en översikt av logotyperna online.

### Viloläge
När digitalboxen är avstängd krymper kortet till en enda rad: namn, tillstånd, knapparna **Kanaler**
och **på/av**. Att välja en kanal i listan slår på digitalboxen, väntar `power_on_delay` sekunder medan den startar
och byter sedan till kanalen. Om din digitalbox tar längre tid att starta kan du öka fördröjningen.

| Ljust tema | Mörkt tema |
| --- | --- |
| ![Kort i viloläge, ljust tema](docs/veille-clair.png) | ![Kort i viloläge, mörkt tema](docs/veille-sombre.png) |

### Favoriter och senaste
Tryck på en kanals stjärna för att lägga till den bland favoriterna. Favoriter och senaste kanaler sparas i ditt
**Home Assistant-konto**: de lagras på servern och delas mellan alla dina enheter (webbläsare, Companion-appen…).
Varje HA-användare har sina egna favoriter. En lokal kopia används som reserv om servern inte kan nås;
favoriter som redan finns i en webbläsare skickas till kontot första gången kortet öppnas. Listan `favorites` i konfigurationen används som utgångspunkt så länge inga favoriter har ändrats.

### Språk
Kortet följer språket som är valt i din Home Assistant-användarprofil: engelska, franska, tyska, spanska,
italienska, nederländska, polska, portugisiska, brasiliansk portugisiska, svenska, danska, norska, tjeckiska,
ryska, ukrainska och förenklad kinesiska. Alla andra språk visas på engelska. Kanalnamnen kommer från
integrationen och översätts inte.

## Tips
- I sökfältet väljer **Enter** det första resultatet; skriv ett nummer (`40`) eller ett namn (`canal`).
- Sifferknapparna bekräftar automatiskt efter 2 s. Om numret inte finns i listan skickas siffrorna till fjärrkontrollen.
- Strömknappen skickar `turn_on` om digitalboxen är avstängd och annars `turn_off` (boxens POWER-knapp växlar mellan lägena).

## Licens
Koden distribueras under [MIT](LICENSE)-licensen.
Logotyperna i [`dist/logos/`](dist/logos) omfattas inte av den: de är registrerade varumärken som tillhör
respektive innehavare och tillhandahålls för personligt, icke-kommersiellt bruk. Deras källor anges i
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
