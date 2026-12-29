[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | **Čeština** | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Validace HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Otevřít v Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Světlý motiv | Tmavý motiv |
| --- | --- |
| ![Náhled ve světlém motivu: seznam kanálů a dálkový ovladač](docs/apercu-clair.png) | ![Náhled v tmavém motivu: seznam kanálů a dálkový ovladač](docs/apercu-sombre.png) |

**[▶ Vyzkoušet online ukázku](https://aubierr.github.io/ha-livebox-card/test/?lang=cs)** (simulovaný set-top box, bez instalace)
· [s více set-top boxy](https://aubierr.github.io/ha-livebox-card/test/?lang=cs&n=3)

Karta Lovelace pro Home Assistant, která ovládá **set-top box Orange TV UHD** prostřednictvím integrace
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Záhlaví s **aktuálním pořadem** (obrázek z EPG, název, řada/díl, ukazatel průběhu v reálném čase)
- **Přepínání kanálů** z prohledávatelného seznamu (mřížka nebo seznam), s **oblíbenými** a **nedávnými kanály**
- Ovládání: zapnutí/vypnutí, kanál +/−, přehrát/pozastavit, hlasitost +/−, ztlumení
- Vestavěný **dálkový ovladač** (směrový kříž, OK, zpět, menu, průvodce, VOD, přetáčení zpět/vpřed, nahrávání)
- **Číselná klávesnice**: zadejte `6` → M6, kanál se rozpozná a vybere automaticky
- Optimistická aktualizace: vybraný kanál se zobrazí okamžitě a poté se entita obnoví (integrace se set-top boxu dotazuje jen každých 30 s)
- **Kompaktní pohotovostní režim**: když je set-top box vypnutý, karta se zmenší na jeden řádek; výběr kanálu ho zapne a pak na kanál přepne
- Vizuální editor, světlý/tmavý motiv
- Rozhraní v **16 jazycích** podle jazyka vašeho profilu v Home Assistantu

## Instalace

Vyžaduje Home Assistant 2024.11 nebo novější a integraci liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 nebo novější)
Nejjednodušší: klikněte na toto tlačítko, otevře kartu přímo v Marketplace vašeho Home Assistantu.

[![Otevřít v Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Nebo ručně:
1. *Nastavení → Marketplace → Přidat z odkazu* → zadejte `https://github.com/aubierr/ha-livebox-card` a zvolte *Přidat* (typ **Dashboard**, pokud se zobrazí dotaz).
2. Nainstalujte **Livebox TV Card** a poté znovu načtěte prohlížeč.

### HACS (Home Assistant 2026.10 nebo starší)
Nejjednodušší: klikněte na toto tlačítko, otevře kartu přímo v HACS vašeho Home Assistantu.

[![Otevřít v HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Nebo ručně:
1. HACS → ⋮ → *Vlastní repozitáře* → přidejte `https://github.com/aubierr/ha-livebox-card`, typ **Dashboard**
   ([nápověda HACS k vlastním repozitářům](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Nainstalujte **Livebox TV Card** a poté znovu načtěte prohlížeč.

Ještě nemáte HACS? Postupujte podle [průvodce instalací HACS](https://hacs.xyz/docs/use/).

### Ručně
1. Zkopírujte obsah složky [`dist/`](dist) (soubor `livebox-tv-card.js` **a složku `logos/`**) do `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Nastavení → Dashboardy → ⋮ → Zdroje* → přidejte `/local/livebox-tv-card.js` (typ **Modul JavaScript**).
3. Znovu načtěte prohlížeč (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

Karta hledá loga ve složce `logos/` vedle souboru `.js`. Pokud tam nejsou
(například když HACS nainstaloval jen soubor `.js`), načte je automaticky z internetu.
Chcete-li je uložit jinam, použijte `logo_path`, např. `logo_path: /local/livebox-logos/`.

## Konfigurace

Minimální:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Úplná:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # rozpozná se automaticky (stejné zařízení), pokud chybí
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # skryje „0. GUIDE TV“
close_on_select: true
power_on_delay: 6                     # sekundy mezi zapnutím a přepnutím kanálu (kanál vybraný v pohotovostním režimu)
builtin_logos: true                   # skutečná loga kanálů
favorites: [1, 2, 3, 5, 6, "ARTE"]    # počáteční oblíbené (číslo nebo název)
logo_path: /local/logos/              # složka vestavěných log (výchozí: logos/ vedle karty)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Možnost | Výchozí | Popis |
| --- | --- | --- |
| `entity` | **povinné** | `media_player` integrace liveboxtvuhd |
| `remote_entity` | auto | Entita `remote` set-top boxu (dálkový ovladač a číselná klávesnice) |
| `name` | název entity | Zobrazený název |
| `default_panel` | `none` | Panel otevřený po načtení |
| `channel_layout` | `grid` | Kanály jako mřížka log nebo jako seznam |
| `list_height` | `340` | Max. výška (px) seznamu kanálů |
| `show_artwork` | `true` | Obrázek pořadu jako pozadí záhlaví |
| `show_progress` | `true` | Ukazatel průběhu pořadu |
| `show_volume` | `true` | Tlačítka hlasitosti / ztlumení |
| `show_remote` | `true` | Tlačítko dálkového ovladače |
| `show_keypad` | `true` | Tlačítko číselné klávesnice |
| `hide_guide` | `false` | Skrýt položku „GUIDE TV“ |
| `close_on_select` | `true` | Po výběru kanálu zavřít seznam |
| `power_on_delay` | `6` | Počet sekund mezi zapnutím a přepnutím kanálu, když se kanál vybere v pohotovostním režimu |
| `builtin_logos` | `true` | Používat vestavěná loga |
| `logo_path` | `logos/` vedle karty | Složka s vestavěnými logy |
| `favorites` | `[]` | Počáteční oblíbené (čísla nebo názvy) |
| `logos` | `{}` | Loga podle názvu, čísla nebo zdroje (`"1. TF1"`) |
| `logo_template` | – | Šablona URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Loga kanálů
Karta obsahuje **skutečná loga** kanálů, uložená **lokálně** ve složce
[`dist/logos/`](dist/logos) (226 souborů, 3,5 MB, max. 256 px):

| Seznam integrace | Kanály | S logem | Bez loga |
| --- | --- | --- | --- |
| Francie (výchozí) | 247 | **247** | — („GUIDE TV“ zobrazuje ikonu průvodce) |
| Karibik | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polsko | 210 | 4 | zatím nepodporováno |

Zdroje: otevřený repozitář [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 souborů), databáze
[iptv-org](https://github.com/iptv-org/database) (56 souborů: imgur, Wikimedia, weby kanálů),
[picons](https://github.com/picons/picons) (Trace Tropical) a [france.tv](https://www.france.tv/) (Mieux).
Podrobnosti ke každému souboru jsou v [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Několik kanálů sdílí jeden soubor (regionální vysílání používá logo France 3, Marmite TV logo
Marmiton TV, Gulli Max logo Gulli…). Příliš tmavá loga se zobrazují na světlém pozadí. Kanály bez loga
si ponechávají barevný odznak.

Pořadí priority: `logos` → `logo_template` → místní logo → stejné logo online → odznak.
Vlastní obrázky uložte např. do `config/www/mes-logos/` a použijte
`logo_template: /local/mes-logos/{slug}.png` nebo `logos:` pro několik kanálů.
`builtin_logos: false` vypne vestavěná loga.

Opětovné stažení log (po úpravě tabulky `CHANNEL_LOGOS` karty):
`python tools/fetch_logos.py .` (vyžaduje Pillow). `test/logos.html` zobrazí přehled log online.

### Pohotovostní režim
Když je set-top box vypnutý, karta se zmenší na jediný řádek: název, stav, tlačítka **Kanály**
a **zapnutí**. Výběr kanálu ze seznamu zapne set-top box, počká `power_on_delay` sekund, než se spustí,
a pak na kanál přepne. Pokud se váš set-top box spouští déle, tuto prodlevu zvyšte.

| Světlý motiv | Tmavý motiv |
| --- | --- |
| ![Karta v pohotovostním režimu, světlý motiv](docs/veille-clair.png) | ![Karta v pohotovostním režimu, tmavý motiv](docs/veille-sombre.png) |

### Oblíbené a nedávné
Klepnutím na hvězdičku kanálu ho přidáte do oblíbených. Oblíbené a nedávné kanály se ukládají do vašeho
**účtu Home Assistant**: uchovávají se na serveru a sdílejí se mezi všemi vašimi zařízeními (prohlížeč, aplikace
Companion…). Každý uživatel HA má vlastní oblíbené. Pokud server není dostupný, slouží jako záloha místní kopie;
oblíbené uložené v prohlížeči se při prvním otevření odešlou do účtu. Seznam `favorites` v konfiguraci slouží jako výchozí bod, dokud nebyly žádné oblíbené změněny.

### Jazyky
Karta se řídí jazykem nastaveným ve vašem uživatelském profilu Home Assistantu: angličtina, francouzština,
němčina, španělština, italština, nizozemština, polština, portugalština, brazilská portugalština, švédština,
dánština, norština, čeština, ruština, ukrajinština a zjednodušená čínština. Jakýkoli jiný jazyk se zobrazí
anglicky. Názvy kanálů pocházejí z integrace a nepřekládají se.

## Tipy
- Ve vyhledávání vybere **Enter** první výsledek; zadejte číslo (`40`) nebo název (`canal`).
- Číselná klávesnice po 2 s potvrdí sama. Pokud číslo není v seznamu, číslice se odešlou dálkovému ovladači.
- Tlačítko napájení odešle `turn_on`, když je set-top box vypnutý, jinak `turn_off` (tlačítko POWER na boxu přepíná mezi stavy).

## Licence
Kód je šířen pod licencí [MIT](LICENSE).
Loga ve složce [`dist/logos/`](dist/logos) do ní nespadají: jsou to registrované ochranné známky jejich
vlastníků, poskytnuté pro osobní a nekomerční použití. Jejich zdroje jsou uvedeny v
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
