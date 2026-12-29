[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | **Español** | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Validación HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Abrir en el Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Tema claro | Tema oscuro |
| --- | --- |
| ![Vista previa en tema claro: lista de canales y mando](docs/apercu-clair.png) | ![Vista previa en tema oscuro: lista de canales y mando](docs/apercu-sombre.png) |

**[▶ Probar la demo en línea](https://aubierr.github.io/ha-livebox-card/test/?lang=es)** (descodificador simulado, sin instalación)
· [con varios descodificadores](https://aubierr.github.io/ha-livebox-card/test/?lang=es&n=3)

Tarjeta Lovelace para Home Assistant que controla el **descodificador TV UHD de Orange** mediante la integración
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Cabecera con el **programa actual** (imagen de la EPG, título, temporada/episodio, barra de progreso en directo)
- **Cambio de canal** desde una lista con búsqueda (cuadrícula o lista), con **favoritos** y **canales recientes**
- Controles: encendido/apagado, canal +/−, reproducir/pausa, volumen +/−, silencio
- **Mando** integrado (cruceta, OK, atrás, menú, guía, VOD, retroceso/avance rápido, grabación)
- **Teclado numérico**: escribe `6` → M6, el canal se reconoce y se selecciona automáticamente
- Actualización optimista: el canal elegido se muestra al instante y después se actualiza la entidad (la integración solo consulta el descodificador cada 30 s)
- **Modo en espera compacto**: con el descodificador apagado, la tarjeta se reduce a una línea; elegir un canal lo enciende y cambia a él
- Editor visual, temas claro/oscuro
- Interfaz en **16 idiomas**, según el idioma de tu perfil de Home Assistant

## Instalación

Requiere Home Assistant 2024.11 o posterior y la integración liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 o posterior)
Lo más sencillo: pulsa este botón, abre la tarjeta directamente en el Marketplace de tu Home Assistant.

[![Abrir en el Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

O a mano:
1. *Ajustes → Marketplace → Añadir desde un enlace* → introduce `https://github.com/aubierr/ha-livebox-card` y pulsa *Añadir* (tipo **Dashboard** si se pide).
2. Instala **Livebox TV Card** y recarga el navegador.

### HACS (Home Assistant 2026.10 o anterior)
Lo más sencillo: pulsa este botón, abre la tarjeta directamente en el HACS de tu Home Assistant.

[![Abrir en HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

O a mano:
1. HACS → ⋮ → *Repositorios personalizados* → añade `https://github.com/aubierr/ha-livebox-card`, tipo **Dashboard**
   ([ayuda de HACS sobre repositorios personalizados](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Instala **Livebox TV Card** y recarga el navegador.

¿Aún no tienes HACS? Sigue la [guía de instalación de HACS](https://hacs.xyz/docs/use/).

### Manual
1. Copia el contenido de la carpeta [`dist/`](dist) (el archivo `livebox-tv-card.js` **y la carpeta `logos/`**) en `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Ajustes → Paneles de control → ⋮ → Recursos* → añade `/local/livebox-tv-card.js` (tipo **Módulo JavaScript**).
3. Recarga el navegador (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

La tarjeta busca los logos en la carpeta `logos/` situada junto al archivo `.js`. Si no están allí
(por ejemplo, si HACS solo instaló el archivo `.js`), los carga automáticamente desde Internet.
Para guardarlos en otro sitio, usa `logo_path`, p. ej. `logo_path: /local/livebox-logos/`.

## Configuración

Mínima:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Completa:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # detectada automáticamente (mismo dispositivo) si se omite
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # oculta «0. GUIDE TV»
close_on_select: true
power_on_delay: 6                     # segundos entre el encendido y el cambio de canal (canal elegido en espera)
builtin_logos: true                   # logos reales de los canales
favorites: [1, 2, 3, 5, 6, "ARTE"]    # favoritos iniciales (número o nombre)
logo_path: /local/logos/              # carpeta de logos integrados (por defecto: logos/ junto a la tarjeta)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Opción | Por defecto | Descripción |
| --- | --- | --- |
| `entity` | **obligatoria** | El `media_player` de la integración liveboxtvuhd |
| `remote_entity` | auto | La entidad `remote` del descodificador (mando y teclado numérico) |
| `name` | nombre de la entidad | Título mostrado |
| `default_panel` | `none` | Panel abierto al cargar |
| `channel_layout` | `grid` | Canales en cuadrícula de logos o en lista |
| `list_height` | `340` | Altura máx. (px) de la lista de canales |
| `show_artwork` | `true` | Imagen del programa como fondo de la cabecera |
| `show_progress` | `true` | Barra de progreso del programa |
| `show_volume` | `true` | Botones de volumen / silencio |
| `show_remote` | `true` | Botón del mando |
| `show_keypad` | `true` | Botón del teclado numérico |
| `hide_guide` | `false` | Ocultar la entrada «GUIDE TV» |
| `close_on_select` | `true` | Cerrar la lista tras elegir un canal |
| `power_on_delay` | `6` | Segundos de espera entre el encendido y el cambio de canal, al elegir un canal en espera |
| `builtin_logos` | `true` | Usar los logos integrados |
| `logo_path` | `logos/` junto a la tarjeta | Carpeta con los logos integrados |
| `favorites` | `[]` | Favoritos iniciales (números o nombres) |
| `logos` | `{}` | Logos por nombre, número o fuente (`"1. TF1"`) |
| `logo_template` | – | Plantilla de URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Logos de los canales
La tarjeta incluye los **logos reales** de los canales, guardados **en local** en la carpeta
[`dist/logos/`](dist/logos) (226 archivos, 3,5 MB, 256 px máx.):

| Lista de la integración | Canales | Con logo | Sin logo |
| --- | --- | --- | --- |
| Francia (por defecto) | 247 | **247** | — («GUIDE TV» muestra el icono de la guía) |
| Caribe | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polonia | 210 | 4 | aún no compatible |

Fuentes: el repositorio libre [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 archivos), la base de datos
[iptv-org](https://github.com/iptv-org/database) (56 archivos: imgur, Wikimedia, webs de los canales),
[picons](https://github.com/picons/picons) (Trace Tropical) y [france.tv](https://www.france.tv/) (Mieux).
El detalle archivo por archivo está en [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Varios canales comparten archivo (las desconexiones regionales usan el logo de France 3, Marmite TV el de
Marmiton TV, Gulli Max el de Gulli…). Los logos demasiado oscuros se muestran sobre fondo claro. Los canales sin logo
conservan una insignia de color.

Orden de prioridad: `logos` → `logo_template` → logo local → mismo logo en línea → insignia.
Para tus propias imágenes, colócalas p. ej. en `config/www/mes-logos/` y usa
`logo_template: /local/mes-logos/{slug}.png` o `logos:` para algunos canales.
`builtin_logos: false` desactiva los logos integrados.

Para volver a descargar los logos (tras modificar la tabla `CHANNEL_LOGOS` de la tarjeta):
`python tools/fetch_logos.py .` (requiere Pillow). `test/logos.html` muestra la plantilla de logos en línea.

### Modo en espera
Cuando el descodificador está apagado, la tarjeta se reduce a una sola línea: nombre, estado, botones **Canales**
y **encendido**. Elegir un canal de la lista enciende el descodificador, espera `power_on_delay` segundos a que
arranque y luego cambia a ese canal. Si tu descodificador tarda más en arrancar, aumenta este retardo.

| Tema claro | Tema oscuro |
| --- | --- |
| ![Tarjeta en espera, tema claro](docs/veille-clair.png) | ![Tarjeta en espera, tema oscuro](docs/veille-sombre.png) |

### Favoritos y recientes
Toca la estrella de un canal para añadirlo a favoritos. Los favoritos y los recientes se guardan en tu
**cuenta de Home Assistant**: se conservan en el servidor y se comparten entre todos tus dispositivos (navegador, app
Companion…). Cada usuario de HA tiene sus propios favoritos. Una copia local sirve de respaldo si no se puede acceder
al servidor; los favoritos ya presentes en un navegador se envían a la cuenta la primera vez que se abre. La lista `favorites` de la configuración sirve de punto de partida mientras no se haya modificado ningún favorito.

### Idiomas
La tarjeta sigue el idioma elegido en tu perfil de usuario de Home Assistant: inglés, francés, alemán, español,
italiano, neerlandés, polaco, portugués, portugués de Brasil, sueco, danés, noruego, checo, ruso, ucraniano y chino
simplificado. Cualquier otro idioma se muestra en inglés. Los nombres de los canales proceden de la integración y no
se traducen.

## Consejos
- En la búsqueda, **Intro** selecciona el primer resultado; escribe un número (`40`) o un nombre (`canal`).
- El teclado numérico confirma solo tras 2 s. Si el número no está en la lista, los dígitos se envían al mando.
- El botón de encendido envía `turn_on` si el descodificador está apagado y `turn_off` en caso contrario (la tecla POWER del aparato es un conmutador).

## Licencia
El código se distribuye bajo licencia [MIT](LICENSE).
Los logos de [`dist/logos/`](dist/logos) no forman parte de ella: son marcas registradas que pertenecen a sus
titulares, proporcionadas para uso personal y no comercial. Sus fuentes se indican en
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
