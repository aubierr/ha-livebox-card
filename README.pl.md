[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | **Polski** | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Walidacja HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Otwórz w Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Motyw jasny | Motyw ciemny |
| --- | --- |
| ![Podgląd w motywie jasnym: lista kanałów i pilot](docs/apercu-clair.png) | ![Podgląd w motywie ciemnym: lista kanałów i pilot](docs/apercu-sombre.png) |

**[▶ Wypróbuj demo online](https://aubierr.github.io/ha-livebox-card/test/?lang=pl)** (symulowany dekoder, bez instalacji)
· [z kilkoma dekoderami](https://aubierr.github.io/ha-livebox-card/test/?lang=pl&n=3)

Karta Lovelace dla Home Assistant, która steruje **dekoderem Orange TV UHD** za pomocą integracji
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Nagłówek z **bieżącym programem** (grafika EPG, tytuł, sezon/odcinek, pasek postępu na żywo)
- **Zmiana kanału** z listy z wyszukiwaniem (siatka lub lista), z **ulubionymi** i **ostatnimi kanałami**
- Sterowanie: włączanie/wyłączanie, kanał +/−, odtwarzanie/pauza, głośność +/−, wyciszenie
- Wbudowany **pilot** (krzyżak, OK, wstecz, menu, przewodnik, VOD, przewijanie do tyłu/do przodu, nagrywanie)
- **Klawiatura numeryczna**: wpisz `6` → M6, kanał zostaje rozpoznany i wybrany automatycznie
- Optymistyczna aktualizacja: wybrany kanał pojawia się od razu, a następnie encja jest odświeżana (integracja odpytuje dekoder tylko co 30 s)
- **Kompaktowy tryb czuwania**: gdy dekoder jest wyłączony, karta zmniejsza się do jednej linii; wybór kanału włącza go i przełącza na ten kanał
- Edytor wizualny, motywy jasny/ciemny
- Interfejs w **16 językach**, zgodnie z językiem Twojego profilu Home Assistant

## Instalacja

Wymaga Home Assistant 2024.11 lub nowszego oraz integracji liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 lub nowszy)
Najprościej: kliknij ten przycisk, otworzy kartę bezpośrednio w Marketplace Twojego Home Assistant.

[![Otwórz w Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Lub ręcznie:
1. *Ustawienia → Marketplace → Dodaj z linku* → wpisz `https://github.com/aubierr/ha-livebox-card`, a następnie *Dodaj* (typ **Dashboard**, jeśli pojawi się pytanie).
2. Zainstaluj **Livebox TV Card**, a następnie odśwież przeglądarkę.

### HACS (Home Assistant 2026.10 lub starszy)
Najprościej: kliknij ten przycisk, otworzy kartę bezpośrednio w HACS Twojego Home Assistant.

[![Otwórz w HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Lub ręcznie:
1. HACS → ⋮ → *Niestandardowe repozytoria* → dodaj `https://github.com/aubierr/ha-livebox-card`, typ **Dashboard**
   ([pomoc HACS dotycząca niestandardowych repozytoriów](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Zainstaluj **Livebox TV Card**, a następnie odśwież przeglądarkę.

Nie masz jeszcze HACS? Skorzystaj z [przewodnika instalacji HACS](https://hacs.xyz/docs/use/).

### Ręcznie
1. Skopiuj zawartość folderu [`dist/`](dist) (plik `livebox-tv-card.js` **i folder `logos/`**) do `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Ustawienia → Dashboardy → ⋮ → Zasoby* → dodaj `/local/livebox-tv-card.js` (typ **Moduł JavaScript**).
3. Odśwież przeglądarkę (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

Karta szuka logo w folderze `logos/` obok pliku `.js`. Jeśli ich tam nie ma
(na przykład gdy HACS zainstalował tylko plik `.js`), pobiera je automatycznie z internetu.
Aby przechowywać je gdzie indziej, użyj `logo_path`, np. `logo_path: /local/livebox-logos/`.

## Konfiguracja

Minimalna:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Pełna:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # wykrywana automatycznie (to samo urządzenie), jeśli pominięta
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # ukrywa „0. GUIDE TV”
close_on_select: true
power_on_delay: 6                     # sekundy między włączeniem a zmianą kanału (kanał wybrany w trybie czuwania)
builtin_logos: true                   # prawdziwe logo kanałów
favorites: [1, 2, 3, 5, 6, "ARTE"]    # początkowe ulubione (numer lub nazwa)
logo_path: /local/logos/              # folder wbudowanych logo (domyślnie: logos/ obok karty)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Opcja | Domyślnie | Opis |
| --- | --- | --- |
| `entity` | **wymagana** | `media_player` integracji liveboxtvuhd |
| `remote_entity` | auto | Encja `remote` dekodera (pilot i klawiatura numeryczna) |
| `name` | nazwa encji | Wyświetlany tytuł |
| `default_panel` | `none` | Panel otwarty po załadowaniu |
| `channel_layout` | `grid` | Kanały jako siatka logo lub lista |
| `list_height` | `340` | Maks. wysokość (px) listy kanałów |
| `show_artwork` | `true` | Grafika programu jako tło nagłówka |
| `show_progress` | `true` | Pasek postępu programu |
| `show_volume` | `true` | Przyciski głośności / wyciszenia |
| `show_remote` | `true` | Przycisk pilota |
| `show_keypad` | `true` | Przycisk klawiatury numerycznej |
| `hide_guide` | `false` | Ukryj pozycję „GUIDE TV” |
| `close_on_select` | `true` | Zamknij listę po wybraniu kanału |
| `power_on_delay` | `6` | Liczba sekund oczekiwania między włączeniem a zmianą kanału, gdy kanał jest wybierany w trybie czuwania |
| `builtin_logos` | `true` | Używaj wbudowanych logo |
| `logo_path` | `logos/` obok karty | Folder z wbudowanymi logo |
| `favorites` | `[]` | Początkowe ulubione (numery lub nazwy) |
| `logos` | `{}` | Logo według nazwy, numeru lub źródła (`"1. TF1"`) |
| `logo_template` | – | Szablon URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Logo kanałów
Karta zawiera **prawdziwe logo** kanałów, przechowywane **lokalnie** w folderze
[`dist/logos/`](dist/logos) (226 plików, 3,5 MB, maks. 256 px):

| Lista integracji | Kanały | Z logo | Bez logo |
| --- | --- | --- | --- |
| Francja (domyślna) | 247 | **247** | — („GUIDE TV” wyświetla ikonę przewodnika) |
| Karaiby | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polska | 210 | 4 | jeszcze nieobsługiwana |

Źródła: otwarte repozytorium [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 plików), baza
[iptv-org](https://github.com/iptv-org/database) (56 plików: imgur, Wikimedia, strony kanałów),
[picons](https://github.com/picons/picons) (Trace Tropical) i [france.tv](https://www.france.tv/) (Mieux).
Szczegóły dla każdego pliku znajdują się w [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Kilka kanałów korzysta z jednego pliku (wydania regionalne używają logo France 3, Marmite TV logo
Marmiton TV, Gulli Max logo Gulli…). Zbyt ciemne logo są wyświetlane na jasnym tle. Kanały bez logo
zachowują kolorową plakietkę.

Kolejność: `logos` → `logo_template` → logo lokalne → to samo logo online → plakietka.
Własne obrazy umieść np. w `config/www/mes-logos/` i użyj
`logo_template: /local/mes-logos/{slug}.png` lub `logos:` dla kilku kanałów.
`builtin_logos: false` wyłącza wbudowane logo.

Aby ponownie pobrać logo (po zmianie tabeli `CHANNEL_LOGOS` karty):
`python tools/fetch_logos.py .` (wymaga Pillow). `test/logos.html` wyświetla zestawienie logo online.

### Tryb czuwania
Gdy dekoder jest wyłączony, karta zmniejsza się do jednej linii: nazwa, stan, przyciski **Kanały**
i **zasilanie**. Wybranie kanału z listy włącza dekoder, czeka `power_on_delay` sekund na jego uruchomienie,
a następnie przełącza na ten kanał. Jeśli dekoder uruchamia się dłużej, zwiększ to opóźnienie.

| Motyw jasny | Motyw ciemny |
| --- | --- |
| ![Karta w trybie czuwania, motyw jasny](docs/veille-clair.png) | ![Karta w trybie czuwania, motyw ciemny](docs/veille-sombre.png) |

### Ulubione i ostatnie
Dotknij gwiazdki kanału, aby dodać go do ulubionych. Ulubione i ostatnie kanały są zapisywane na Twoim
**koncie Home Assistant**: są przechowywane na serwerze i współdzielone między wszystkimi Twoimi urządzeniami
(przeglądarka, aplikacja Companion…). Każdy użytkownik HA ma własne ulubione. Kopia lokalna służy jako zapas,
gdy serwer jest nieosiągalny; ulubione zapisane już w przeglądarce są wysyłane na konto przy pierwszym otwarciu. Lista `favorites` z konfiguracji służy jako punkt wyjścia, dopóki żadne ulubione nie zostały zmienione.

### Języki
Karta używa języka ustawionego w Twoim profilu użytkownika Home Assistant: angielski, francuski, niemiecki,
hiszpański, włoski, niderlandzki, polski, portugalski, portugalski brazylijski, szwedzki, duński, norweski,
czeski, rosyjski, ukraiński i chiński uproszczony. W przypadku innych języków wyświetlana jest wersja angielska.
Nazwy kanałów pochodzą z integracji i nie są tłumaczone.

## Wskazówki
- W wyszukiwarce **Enter** wybiera pierwszy wynik; wpisz numer (`40`) lub nazwę (`canal`).
- Klawiatura numeryczna zatwierdza sama po 2 s. Jeśli numeru nie ma na liście, cyfry są wysyłane do pilota.
- Przycisk zasilania wysyła `turn_on`, gdy dekoder jest wyłączony, a w przeciwnym razie `turn_off` (klawisz POWER dekodera działa jak przełącznik).

## Licencja
Kod jest udostępniany na licencji [MIT](LICENSE).
Logo w [`dist/logos/`](dist/logos) nie są nią objęte: są zastrzeżonymi znakami towarowymi należącymi do ich
właścicieli, udostępnionymi do użytku osobistego i niekomercyjnego. Ich źródła wymieniono w
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
