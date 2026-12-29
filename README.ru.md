[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | **Русский** | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Проверка HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Открыть в Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Светлая тема | Тёмная тема |
| --- | --- |
| ![Предпросмотр в светлой теме: список каналов и пульт](docs/apercu-clair.png) | ![Предпросмотр в тёмной теме: список каналов и пульт](docs/apercu-sombre.png) |

**[▶ Открыть онлайн-демо](https://aubierr.github.io/ha-livebox-card/test/?lang=ru)** (симуляция приставки, установка не нужна)
· [с несколькими приставками](https://aubierr.github.io/ha-livebox-card/test/?lang=ru&n=3)

Карточка Lovelace для Home Assistant, которая управляет **приставкой Orange TV UHD** через интеграцию
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Заголовок с **текущей передачей** (изображение из EPG, название, сезон/серия, индикатор прогресса в реальном времени)
- **Переключение каналов** из списка с поиском (сетка или список), с **избранным** и **недавними каналами**
- Управление: включение/выключение, канал +/−, воспроизведение/пауза, громкость +/−, без звука
- Встроенный **пульт** (крестовина, OK, назад, меню, телегид, VOD, перемотка назад/вперёд, запись)
- **Цифровая клавиатура**: введите `6` → M6, канал распознаётся и выбирается автоматически
- Оптимистичное обновление: выбранный канал показывается сразу, затем объект обновляется (интеграция опрашивает приставку только раз в 30 с)
- **Компактный режим ожидания**: когда приставка выключена, карточка сворачивается в одну строку; выбор канала включает её и переключает на этот канал
- Визуальный редактор, светлая/тёмная тема
- Интерфейс на **16 языках** — в соответствии с языком вашего профиля Home Assistant

## Установка

Требуется Home Assistant 2024.11 или новее и интеграция liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 или новее)
Проще всего: нажмите эту кнопку, она откроет карточку прямо в Marketplace вашего Home Assistant.

[![Открыть в Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Или вручную:
1. *Настройки → Marketplace → Добавить по ссылке* → введите `https://github.com/aubierr/ha-livebox-card` и нажмите *Добавить* (тип **Dashboard**, если появится запрос).
2. Установите **Livebox TV Card** и перезагрузите браузер.

### HACS (Home Assistant 2026.10 или старше)
Проще всего: нажмите эту кнопку, она откроет карточку прямо в HACS вашего Home Assistant.

[![Открыть в HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Или вручную:
1. HACS → ⋮ → *Пользовательские репозитории* → добавьте `https://github.com/aubierr/ha-livebox-card`, тип **Dashboard**
   ([справка HACS о пользовательских репозиториях](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Установите **Livebox TV Card** и перезагрузите браузер.

HACS ещё не установлен? Воспользуйтесь [руководством по установке HACS](https://hacs.xyz/docs/use/).

### Вручную
1. Скопируйте содержимое папки [`dist/`](dist) (файл `livebox-tv-card.js` **и папку `logos/`**) в `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Настройки → Панели → ⋮ → Ресурсы* → добавьте `/local/livebox-tv-card.js` (тип **Модуль JavaScript**).
3. Перезагрузите браузер (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

Карточка ищет логотипы в папке `logos/` рядом с файлом `.js`. Если их там нет
(например, если HACS установил только файл `.js`), она автоматически загружает их из интернета.
Чтобы хранить их в другом месте, используйте `logo_path`, например `logo_path: /local/livebox-logos/`.

## Настройка

Минимальная:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Полная:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # определяется автоматически (то же устройство), если не указан
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # скрывает «0. GUIDE TV»
close_on_select: true
power_on_delay: 6                     # секунды между включением и переключением канала (канал выбран в режиме ожидания)
builtin_logos: true                   # настоящие логотипы каналов
favorites: [1, 2, 3, 5, 6, "ARTE"]    # начальное избранное (номер или название)
logo_path: /local/logos/              # папка встроенных логотипов (по умолчанию: logos/ рядом с карточкой)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Параметр | По умолчанию | Описание |
| --- | --- | --- |
| `entity` | **обязательный** | `media_player` интеграции liveboxtvuhd |
| `remote_entity` | авто | Объект `remote` приставки (пульт и цифровая клавиатура) |
| `name` | название объекта | Отображаемый заголовок |
| `default_panel` | `none` | Панель, открытая при загрузке |
| `channel_layout` | `grid` | Каналы в виде сетки логотипов или списка |
| `list_height` | `340` | Макс. высота (px) списка каналов |
| `show_artwork` | `true` | Изображение передачи на фоне заголовка |
| `show_progress` | `true` | Индикатор прогресса передачи |
| `show_volume` | `true` | Кнопки громкости / отключения звука |
| `show_remote` | `true` | Кнопка пульта |
| `show_keypad` | `true` | Кнопка цифровой клавиатуры |
| `hide_guide` | `false` | Скрыть пункт «GUIDE TV» |
| `close_on_select` | `true` | Закрывать список после выбора канала |
| `power_on_delay` | `6` | Сколько секунд ждать между включением и переключением канала, если канал выбран в режиме ожидания |
| `builtin_logos` | `true` | Использовать встроенные логотипы |
| `logo_path` | `logos/` рядом с карточкой | Папка со встроенными логотипами |
| `favorites` | `[]` | Начальное избранное (номера или названия) |
| `logos` | `{}` | Логотипы по названию, номеру или источнику (`"1. TF1"`) |
| `logo_template` | – | Шаблон URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Логотипы каналов
Карточка содержит **настоящие логотипы** каналов, которые хранятся **локально** в папке
[`dist/logos/`](dist/logos) (226 файлов, 3,5 МБ, не более 256 px):

| Список интеграции | Каналы | С логотипом | Без логотипа |
| --- | --- | --- | --- |
| Франция (по умолчанию) | 247 | **247** | — («GUIDE TV» показывает значок телегида) |
| Карибы | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Польша | 210 | 4 | пока не поддерживается |

Источники: открытый репозиторий [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 файлов), база
[iptv-org](https://github.com/iptv-org/database) (56 файлов: imgur, Wikimedia, сайты каналов),
[picons](https://github.com/picons/picons) (Trace Tropical) и [france.tv](https://www.france.tv/) (Mieux).
Подробности по каждому файлу — в [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Некоторые каналы используют один файл (региональные выпуски — логотип France 3, Marmite TV — логотип
Marmiton TV, Gulli Max — логотип Gulli…). Слишком тёмные логотипы отображаются на светлом фоне. Каналы без логотипа
сохраняют цветной значок.

Порядок приоритета: `logos` → `logo_template` → локальный логотип → тот же логотип онлайн → значок.
Свои изображения положите, например, в `config/www/mes-logos/` и используйте
`logo_template: /local/mes-logos/{slug}.png` или `logos:` для отдельных каналов.
`builtin_logos: false` отключает встроенные логотипы.

Чтобы заново скачать логотипы (после изменения таблицы `CHANNEL_LOGOS` карточки):
`python tools/fetch_logos.py .` (нужен Pillow). `test/logos.html` показывает сводку логотипов онлайн.

### Режим ожидания
Когда приставка выключена, карточка сворачивается в одну строку: название, состояние, кнопки **Каналы**
и **питание**. Выбор канала в списке включает приставку, ждёт `power_on_delay` секунд, пока она запустится,
и затем переключает на этот канал. Если ваша приставка запускается дольше, увеличьте эту задержку.

| Светлая тема | Тёмная тема |
| --- | --- |
| ![Карточка в режиме ожидания, светлая тема](docs/veille-clair.png) | ![Карточка в режиме ожидания, тёмная тема](docs/veille-sombre.png) |

### Избранное и недавние
Нажмите на звёздочку канала, чтобы добавить его в избранное. Избранное и недавние каналы сохраняются в вашей
**учётной записи Home Assistant**: они хранятся на сервере и доступны на всех ваших устройствах (браузер,
приложение Companion…). У каждого пользователя HA своё избранное. Если сервер недоступен, используется локальная
копия; избранное, уже сохранённое в браузере, отправляется в учётную запись при первом открытии. Список `favorites` из конфигурации служит отправной точкой, пока избранное не было изменено.

### Языки
Карточка использует язык, выбранный в вашем профиле пользователя Home Assistant: английский, французский,
немецкий, испанский, итальянский, нидерландский, польский, португальский, бразильский португальский, шведский,
датский, норвежский, чешский, русский, украинский и упрощённый китайский. Для любого другого языка используется
английский. Названия каналов берутся из интеграции и не переводятся.

## Советы
- В поиске **Enter** выбирает первый результат; введите номер (`40`) или название (`canal`).
- Цифровая клавиатура подтверждает ввод сама через 2 с. Если номера нет в списке, цифры отправляются на пульт.
- Кнопка питания отправляет `turn_on`, если приставка выключена, и `turn_off` в остальных случаях (кнопка POWER приставки работает как переключатель).

## Лицензия
Код распространяется по лицензии [MIT](LICENSE).
Логотипы в [`dist/logos/`](dist/logos) на неё не распространяются: это зарегистрированные товарные знаки их
владельцев, предоставленные для личного некоммерческого использования. Их источники перечислены в
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
