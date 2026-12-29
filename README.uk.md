[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | **Українська** | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Перевірка HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Відкрити в Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Світла тема | Темна тема |
| --- | --- |
| ![Попередній перегляд у світлій темі: список каналів і пульт](docs/apercu-clair.png) | ![Попередній перегляд у темній темі: список каналів і пульт](docs/apercu-sombre.png) |

**[▶ Спробувати онлайн-демо](https://aubierr.github.io/ha-livebox-card/test/?lang=uk)** (симуляція приставки, встановлення не потрібне)
· [з кількома приставками](https://aubierr.github.io/ha-livebox-card/test/?lang=uk&n=3)

Картка Lovelace для Home Assistant, яка керує **приставкою Orange TV UHD** через інтеграцію
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Заголовок із **поточною передачею** (зображення з EPG, назва, сезон/серія, індикатор прогресу в реальному часі)
- **Перемикання каналів** зі списку з пошуком (сітка або список), з **обраним** і **нещодавніми каналами**
- Керування: увімкнення/вимкнення, канал +/−, відтворення/пауза, гучність +/−, без звуку
- Вбудований **пульт** (хрестовина, OK, назад, меню, телегід, VOD, перемотування назад/вперед, запис)
- **Цифрова клавіатура**: введіть `6` → M6, канал розпізнається й вибирається автоматично
- Оптимістичне оновлення: вибраний канал показується одразу, потім сутність оновлюється (інтеграція опитує приставку лише раз на 30 с)
- **Компактний режим очікування**: коли приставку вимкнено, картка згортається в один рядок; вибір каналу вмикає її та перемикає на цей канал
- Візуальний редактор, світла/темна тема
- Інтерфейс **16 мовами** — відповідно до мови вашого профілю Home Assistant

## Встановлення

Потрібен Home Assistant 2024.11 або новіший та інтеграція liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 або новіший)
Найпростіше: натисніть цю кнопку, вона відкриє картку безпосередньо в Marketplace вашого Home Assistant.

[![Відкрити в Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Або вручну:
1. *Налаштування → Marketplace → Додати за посиланням* → введіть `https://github.com/aubierr/ha-livebox-card` і натисніть *Додати* (тип **Dashboard**, якщо з'явиться запит).
2. Встановіть **Livebox TV Card** і перезавантажте браузер.

### HACS (Home Assistant 2026.10 або старіший)
Найпростіше: натисніть цю кнопку, вона відкриє картку безпосередньо в HACS вашого Home Assistant.

[![Відкрити в HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Або вручну:
1. HACS → ⋮ → *Власні репозиторії* → додайте `https://github.com/aubierr/ha-livebox-card`, тип **Dashboard**
   ([довідка HACS про власні репозиторії](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Встановіть **Livebox TV Card** і перезавантажте браузер.

HACS ще не встановлено? Скористайтеся [посібником зі встановлення HACS](https://hacs.xyz/docs/use/).

### Вручну
1. Скопіюйте вміст теки [`dist/`](dist) (файл `livebox-tv-card.js` **і теку `logos/`**) до `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Налаштування → Панелі → ⋮ → Ресурси* → додайте `/local/livebox-tv-card.js` (тип **Модуль JavaScript**).
3. Перезавантажте браузер (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

Картка шукає логотипи в теці `logos/` поруч із файлом `.js`. Якщо їх там немає
(наприклад, якщо HACS встановив лише файл `.js`), вона автоматично завантажує їх з інтернету.
Щоб зберігати їх деінде, використовуйте `logo_path`, наприклад `logo_path: /local/livebox-logos/`.

## Налаштування

Мінімальне:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Повне:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # визначається автоматично (той самий пристрій), якщо не вказано
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # приховує «0. GUIDE TV»
close_on_select: true
power_on_delay: 6                     # секунди між увімкненням і перемиканням каналу (канал вибрано в режимі очікування)
builtin_logos: true                   # справжні логотипи каналів
favorites: [1, 2, 3, 5, 6, "ARTE"]    # початкове обране (номер або назва)
logo_path: /local/logos/              # тека вбудованих логотипів (за замовчуванням: logos/ поруч із карткою)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Параметр | За замовчуванням | Опис |
| --- | --- | --- |
| `entity` | **обов'язковий** | `media_player` інтеграції liveboxtvuhd |
| `remote_entity` | авто | Сутність `remote` приставки (пульт і цифрова клавіатура) |
| `name` | назва сутності | Заголовок, що відображається |
| `default_panel` | `none` | Панель, відкрита під час завантаження |
| `channel_layout` | `grid` | Канали у вигляді сітки логотипів або списку |
| `list_height` | `340` | Макс. висота (px) списку каналів |
| `show_artwork` | `true` | Зображення передачі на тлі заголовка |
| `show_progress` | `true` | Індикатор прогресу передачі |
| `show_volume` | `true` | Кнопки гучності / вимкнення звуку |
| `show_remote` | `true` | Кнопка пульта |
| `show_keypad` | `true` | Кнопка цифрової клавіатури |
| `hide_guide` | `false` | Приховати пункт «GUIDE TV» |
| `close_on_select` | `true` | Закривати список після вибору каналу |
| `power_on_delay` | `6` | Скільки секунд чекати між увімкненням і перемиканням каналу, якщо канал вибрано в режимі очікування |
| `builtin_logos` | `true` | Використовувати вбудовані логотипи |
| `logo_path` | `logos/` поруч із карткою | Тека з вбудованими логотипами |
| `favorites` | `[]` | Початкове обране (номери або назви) |
| `logos` | `{}` | Логотипи за назвою, номером або джерелом (`"1. TF1"`) |
| `logo_template` | – | Шаблон URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Логотипи каналів
Картка містить **справжні логотипи** каналів, які зберігаються **локально** в теці
[`dist/logos/`](dist/logos) (226 файлів, 3,5 МБ, не більше 256 px):

| Список інтеграції | Канали | З логотипом | Без логотипа |
| --- | --- | --- | --- |
| Франція (за замовчуванням) | 247 | **247** | — («GUIDE TV» показує значок телегіда) |
| Кариби | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Польща | 210 | 4 | поки не підтримується |

Джерела: відкритий репозиторій [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 файлів), база
[iptv-org](https://github.com/iptv-org/database) (56 файлів: imgur, Wikimedia, сайти каналів),
[picons](https://github.com/picons/picons) (Trace Tropical) і [france.tv](https://www.france.tv/) (Mieux).
Подробиці щодо кожного файлу — у [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Деякі канали використовують один файл (регіональні випуски — логотип France 3, Marmite TV — логотип
Marmiton TV, Gulli Max — логотип Gulli…). Надто темні логотипи відображаються на світлому тлі. Канали без логотипа
зберігають кольоровий значок.

Порядок пріоритету: `logos` → `logo_template` → локальний логотип → той самий логотип онлайн → значок.
Власні зображення покладіть, наприклад, у `config/www/mes-logos/` і використовуйте
`logo_template: /local/mes-logos/{slug}.png` або `logos:` для окремих каналів.
`builtin_logos: false` вимикає вбудовані логотипи.

Щоб знову завантажити логотипи (після зміни таблиці `CHANNEL_LOGOS` картки):
`python tools/fetch_logos.py .` (потрібен Pillow). `test/logos.html` показує зведення логотипів онлайн.

### Режим очікування
Коли приставку вимкнено, картка згортається в один рядок: назва, стан, кнопки **Канали**
та **живлення**. Вибір каналу в списку вмикає приставку, чекає `power_on_delay` секунд, поки вона запуститься,
і потім перемикає на цей канал. Якщо ваша приставка запускається довше, збільште цю затримку.

| Світла тема | Темна тема |
| --- | --- |
| ![Картка в режимі очікування, світла тема](docs/veille-clair.png) | ![Картка в режимі очікування, темна тема](docs/veille-sombre.png) |

### Обране й нещодавні
Торкніться зірочки каналу, щоб додати його до обраного. Обране й нещодавні канали зберігаються у вашому
**обліковому записі Home Assistant**: вони зберігаються на сервері й доступні на всіх ваших пристроях (браузер,
застосунок Companion…). Кожен користувач HA має власне обране. Якщо сервер недоступний, використовується локальна
копія; обране, вже збережене в браузері, надсилається до облікового запису під час першого відкриття. Список `favorites` із конфігурації слугує відправною точкою, доки обране не було змінено.

### Мови
Картка використовує мову, вибрану у вашому профілі користувача Home Assistant: англійська, французька,
німецька, іспанська, італійська, нідерландська, польська, португальська, бразильська португальська, шведська,
данська, норвезька, чеська, російська, українська та спрощена китайська. Для будь-якої іншої мови
використовується англійська. Назви каналів беруться з інтеграції й не перекладаються.

## Поради
- У пошуку **Enter** вибирає перший результат; введіть номер (`40`) або назву (`canal`).
- Цифрова клавіатура підтверджує введення сама через 2 с. Якщо номера немає в списку, цифри надсилаються на пульт.
- Кнопка живлення надсилає `turn_on`, якщо приставку вимкнено, і `turn_off` в інших випадках (кнопка POWER приставки працює як перемикач).

## Ліцензія
Код поширюється за ліцензією [MIT](LICENSE).
Логотипи в [`dist/logos/`](dist/logos) під неї не підпадають: це зареєстровані торговельні марки їхніх
власників, надані для особистого некомерційного використання. Їхні джерела наведено в
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
