[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | **Italiano** | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Validazione HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Apri nel Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Tema chiaro | Tema scuro |
| --- | --- |
| ![Anteprima con tema chiaro: elenco dei canali e telecomando](docs/apercu-clair.png) | ![Anteprima con tema scuro: elenco dei canali e telecomando](docs/apercu-sombre.png) |

**[▶ Prova la demo online](https://aubierr.github.io/ha-livebox-card/test/?lang=it)** (decoder simulato, nessuna installazione necessaria)
· [con più decoder](https://aubierr.github.io/ha-livebox-card/test/?lang=it&n=3)

Scheda Lovelace per Home Assistant che controlla il **decoder TV UHD di Orange** tramite l'integrazione
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Intestazione con il **programma in corso** (immagine EPG, titolo, stagione/episodio, barra di avanzamento in diretta)
- **Cambio canale** da un elenco con ricerca (griglia o elenco), con **preferiti** e **canali recenti**
- Controlli: accensione/spegnimento, canale +/−, riproduci/pausa, volume +/−, muto
- **Telecomando** integrato (croce direzionale, OK, indietro, menu, guida, VOD, riavvolgimento/avanti veloce, registrazione)
- **Tastierino numerico**: digita `6` → M6, il canale viene riconosciuto e selezionato automaticamente
- Aggiornamento ottimistico: il canale scelto viene mostrato subito, poi l'entità viene aggiornata (l'integrazione interroga il decoder solo ogni 30 s)
- **Modalità standby compatta**: a decoder spento la scheda si riduce a una riga; scegliere un canale lo accende e poi passa a quel canale
- Editor visuale, temi chiaro/scuro
- Interfaccia in **16 lingue**, secondo la lingua del tuo profilo Home Assistant

## Installazione

Richiede Home Assistant 2024.11 o successivo e l'integrazione liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 o successivo)
Il modo più semplice: fai clic su questo pulsante, apre la scheda direttamente nel Marketplace del tuo Home Assistant.

[![Apri nel Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Oppure a mano:
1. *Impostazioni → Marketplace → Aggiungi da link* → inserisci `https://github.com/aubierr/ha-livebox-card`, poi *Aggiungi* (tipo **Dashboard** se richiesto).
2. Installa **Livebox TV Card**, poi ricarica il browser.

### HACS (Home Assistant 2026.10 o precedente)
Il modo più semplice: fai clic su questo pulsante, apre la scheda direttamente nell'HACS del tuo Home Assistant.

[![Apri in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Oppure a mano:
1. HACS → ⋮ → *Repository personalizzati* → aggiungi `https://github.com/aubierr/ha-livebox-card`, tipo **Dashboard**
   ([guida HACS sui repository personalizzati](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Installa **Livebox TV Card**, poi ricarica il browser.

HACS non è ancora installato? Segui la [guida all'installazione di HACS](https://hacs.xyz/docs/use/).

### Manuale
1. Copia il contenuto della cartella [`dist/`](dist) (il file `livebox-tv-card.js` **e la cartella `logos/`**) in `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Impostazioni → Plance → ⋮ → Risorse* → aggiungi `/local/livebox-tv-card.js` (tipo **Modulo JavaScript**).
3. Ricarica il browser (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

La scheda cerca i loghi nella cartella `logos/` accanto al file `.js`. Se non ci sono
(ad esempio se HACS ha installato solo il file `.js`), li carica automaticamente da Internet.
Per salvarli altrove, usa `logo_path`, ad es. `logo_path: /local/livebox-logos/`.

## Configurazione

Minima:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Completa:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # rilevata automaticamente (stesso dispositivo) se assente
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # nasconde «0. GUIDE TV»
close_on_select: true
power_on_delay: 6                     # secondi tra l'accensione e il cambio canale (canale scelto in standby)
builtin_logos: true                   # loghi reali dei canali
favorites: [1, 2, 3, 5, 6, "ARTE"]    # preferiti iniziali (numero o nome)
logo_path: /local/logos/              # cartella dei loghi integrati (predefinita: logos/ accanto alla scheda)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Opzione | Predefinito | Descrizione |
| --- | --- | --- |
| `entity` | **obbligatoria** | Il `media_player` dell'integrazione liveboxtvuhd |
| `remote_entity` | auto | L'entità `remote` del decoder (telecomando e tastierino numerico) |
| `name` | nome dell'entità | Titolo visualizzato |
| `default_panel` | `none` | Pannello aperto al caricamento |
| `channel_layout` | `grid` | Canali in griglia di loghi o in elenco |
| `list_height` | `340` | Altezza max. (px) dell'elenco dei canali |
| `show_artwork` | `true` | Immagine del programma come sfondo dell'intestazione |
| `show_progress` | `true` | Barra di avanzamento del programma |
| `show_volume` | `true` | Pulsanti volume / muto |
| `show_remote` | `true` | Pulsante telecomando |
| `show_keypad` | `true` | Pulsante tastierino numerico |
| `hide_guide` | `false` | Nascondere la voce «GUIDE TV» |
| `close_on_select` | `true` | Chiudere l'elenco dopo aver scelto un canale |
| `power_on_delay` | `6` | Secondi di attesa tra l'accensione e il cambio canale, quando si sceglie un canale in standby |
| `builtin_logos` | `true` | Usare i loghi integrati |
| `logo_path` | `logos/` accanto alla scheda | Cartella che contiene i loghi integrati |
| `favorites` | `[]` | Preferiti iniziali (numeri o nomi) |
| `logos` | `{}` | Loghi per nome, numero o sorgente (`"1. TF1"`) |
| `logo_template` | – | Modello di URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Loghi dei canali
La scheda include i **veri loghi** dei canali, salvati **in locale** nella cartella
[`dist/logos/`](dist/logos) (226 file, 3,5 MB, max 256 px):

| Elenco dell'integrazione | Canali | Con logo | Senza logo |
| --- | --- | --- | --- |
| Francia (predefinito) | 247 | **247** | — («GUIDE TV» mostra l'icona della guida) |
| Caraibi | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polonia | 210 | 4 | non ancora supportata |

Fonti: il repository libero [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 file), il database
[iptv-org](https://github.com/iptv-org/database) (56 file: imgur, Wikimedia, siti dei canali),
[picons](https://github.com/picons/picons) (Trace Tropical) e [france.tv](https://www.france.tv/) (Mieux).
Il dettaglio file per file è in [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Diversi canali condividono un file (le edizioni regionali usano il logo di France 3, Marmite TV quello di
Marmiton TV, Gulli Max quello di Gulli…). I loghi troppo scuri vengono mostrati su sfondo chiaro. I canali senza logo
mantengono un badge colorato.

Ordine di priorità: `logos` → `logo_template` → logo locale → stesso logo online → badge.
Per le tue immagini, mettile ad es. in `config/www/mes-logos/` e usa
`logo_template: /local/mes-logos/{slug}.png` oppure `logos:` per alcuni canali.
`builtin_logos: false` disattiva i loghi integrati.

Per scaricare di nuovo i loghi (dopo aver modificato la tabella `CHANNEL_LOGOS` della scheda):
`python tools/fetch_logos.py .` (richiede Pillow). `test/logos.html` mostra la tavola dei loghi online.

### Modalità standby
Quando il decoder è spento, la scheda si riduce a una sola riga: nome, stato, pulsanti **Canali**
e **accensione**. Scegliere un canale dall'elenco accende il decoder, attende `power_on_delay` secondi che si
avvii, quindi passa a quel canale. Se il tuo decoder impiega più tempo ad avviarsi, aumenta questo ritardo.

| Tema chiaro | Tema scuro |
| --- | --- |
| ![Scheda in standby, tema chiaro](docs/veille-clair.png) | ![Scheda in standby, tema scuro](docs/veille-sombre.png) |

### Preferiti e recenti
Tocca la stella di un canale per aggiungerlo ai preferiti. Preferiti e recenti vengono salvati nel tuo
**account Home Assistant**: sono conservati sul server e condivisi tra tutti i tuoi dispositivi (browser, app
Companion…). Ogni utente HA ha i propri preferiti. Una copia locale funge da riserva se il server non è
raggiungibile; i preferiti già presenti in un browser vengono inviati all'account alla prima apertura. L'elenco `favorites` della configurazione serve da punto di partenza finché nessun preferito è stato modificato.

### Lingue
La scheda segue la lingua scelta nel tuo profilo utente di Home Assistant: inglese, francese, tedesco, spagnolo,
italiano, olandese, polacco, portoghese, portoghese brasiliano, svedese, danese, norvegese, ceco, russo, ucraino e
cinese semplificato. Per qualsiasi altra lingua viene usato l'inglese. I nomi dei canali provengono
dall'integrazione e non vengono tradotti.

## Suggerimenti
- Nella ricerca, **Invio** seleziona il primo risultato; digita un numero (`40`) o un nome (`canal`).
- Il tastierino numerico conferma da solo dopo 2 s. Se il numero non è nell'elenco, le cifre vengono inviate al telecomando.
- Il pulsante di accensione invia `turn_on` se il decoder è spento e `turn_off` altrimenti (il tasto POWER del box è un interruttore).

## Licenza
Il codice è distribuito con licenza [MIT](LICENSE).
I loghi in [`dist/logos/`](dist/logos) non ne fanno parte: sono marchi registrati appartenenti ai rispettivi
titolari, forniti per uso personale e non commerciale. Le loro fonti sono elencate in
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
