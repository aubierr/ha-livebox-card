[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | **简体中文**

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![HACS 验证](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![在 Marketplace 中打开](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| 浅色主题 | 深色主题 |
| --- | --- |
| ![浅色主题预览：频道列表和遥控器](docs/apercu-clair.png) | ![深色主题预览：频道列表和遥控器](docs/apercu-sombre.png) |

**[▶ 试用在线演示](https://aubierr.github.io/ha-livebox-card/test/?lang=zh-Hans)**（模拟机顶盒，无需安装）
· [多个机顶盒](https://aubierr.github.io/ha-livebox-card/test/?lang=zh-Hans&n=3)

一张用于 Home Assistant 的 Lovelace 卡片，通过
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd) 集成控制 **Orange TV UHD 机顶盒**。

- 顶部显示**当前节目**（EPG 图片、标题、季/集、实时进度条）
- 从可搜索的列表（网格或列表）**切换频道**，支持**收藏**和**最近观看的频道**
- 控制：开关机、频道 +/−、播放/暂停、音量 +/−、静音
- 内置**遥控器**（方向键、OK、返回、菜单、节目指南、点播、快退/快进、录制）
- **数字键盘**：输入 `6` → M6，自动识别并选择频道
- 乐观更新：所选频道立即显示，随后刷新实体（集成每 30 秒才查询一次机顶盒）
- **紧凑待机模式**：机顶盒关闭时，卡片缩成一行；选择频道会开启机顶盒并切换到该频道
- 可视化编辑器，浅色/深色主题
- 界面支持 **16 种语言**，跟随 Home Assistant 个人资料中的语言

## 安装

需要 Home Assistant 2024.11 或更高版本，以及 liveboxtvuhd 集成。

<!-- ha-marketplace:exclude-start -->
### Marketplace（Home Assistant 2026.11 或更高版本）
最简单的方法：点击此按钮，即可直接在你的 Home Assistant 的 Marketplace 中打开本卡片。

[![在 Marketplace 中打开](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

或手动操作：
1. *设置 → Marketplace → 通过链接添加* → 输入 `https://github.com/aubierr/ha-livebox-card`，然后点击*添加*（如需选择类型，请选 **Dashboard**）。
2. 安装 **Livebox TV Card**，然后刷新浏览器。

### HACS（Home Assistant 2026.10 或更早版本）
最简单的方法：点击此按钮，即可直接在你的 Home Assistant 的 HACS 中打开本卡片。

[![在 HACS 中打开](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

或手动操作：
1. HACS → ⋮ → *自定义存储库* → 添加 `https://github.com/aubierr/ha-livebox-card`，类别选 **Dashboard**
   （[HACS 自定义存储库帮助](https://hacs.xyz/docs/faq/custom_repositories/)）。
2. 安装 **Livebox TV Card**，然后刷新浏览器。

还没有安装 HACS？请参阅 [HACS 安装指南](https://hacs.xyz/docs/use/)。

### 手动安装
1. 将 [`dist/`](dist) 文件夹的内容（`livebox-tv-card.js` 文件**和 `logos/` 文件夹**）复制到 `config/www/`：
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *设置 → 仪表盘 → ⋮ → 资源* → 添加 `/local/livebox-tv-card.js`（类型为 **JavaScript 模块**）。
3. 刷新浏览器（Ctrl+F5）。
<!-- ha-marketplace:exclude-end -->

卡片会在 `.js` 文件旁边的 `logos/` 文件夹中查找台标。如果找不到
（例如 HACS 只安装了 `.js` 文件），会自动从互联网加载。
如需存放到其他位置，请使用 `logo_path`，例如 `logo_path: /local/livebox-logos/`。

## 配置

最简配置：

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

完整配置：

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # 省略时自动检测（同一设备）
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # 隐藏“0. GUIDE TV”
close_on_select: true
power_on_delay: 6                     # 开机到切换频道之间的秒数（在待机时选择频道）
builtin_logos: true                   # 真实频道台标
favorites: [1, 2, 3, 5, 6, "ARTE"]    # 初始收藏（编号或名称）
logo_path: /local/logos/              # 内置台标文件夹（默认：卡片旁的 logos/）
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| 选项 | 默认值 | 说明 |
| --- | --- | --- |
| `entity` | **必填** | liveboxtvuhd 集成的 `media_player` |
| `remote_entity` | 自动 | 机顶盒的 `remote` 实体（遥控器和数字键盘） |
| `name` | 实体名称 | 显示的标题 |
| `default_panel` | `none` | 加载时打开的面板 |
| `channel_layout` | `grid` | 以台标网格或列表显示频道 |
| `list_height` | `340` | 频道列表的最大高度（px） |
| `show_artwork` | `true` | 将节目图片作为顶部背景 |
| `show_progress` | `true` | 节目进度条 |
| `show_volume` | `true` | 音量 / 静音按钮 |
| `show_remote` | `true` | 遥控器按钮 |
| `show_keypad` | `true` | 数字键盘按钮 |
| `hide_guide` | `false` | 隐藏“GUIDE TV”条目 |
| `close_on_select` | `true` | 选择频道后关闭列表 |
| `power_on_delay` | `6` | 在待机时选择频道，开机后等待多少秒再切换频道 |
| `builtin_logos` | `true` | 使用内置台标 |
| `logo_path` | 卡片旁的 `logos/` | 存放内置台标的文件夹 |
| `favorites` | `[]` | 初始收藏（编号或名称） |
| `logos` | `{}` | 按名称、编号或信号源（`"1. TF1"`）指定台标 |
| `logo_template` | – | URL 模板：`{slug}`（`france-2`、`canal-plus`）、`{name}`、`{number}` |

### 频道台标
卡片内置频道的**真实台标**，**本地**存放在
[`dist/logos/`](dist/logos) 文件夹中（226 个文件，3.5 MB，最大 256 px）：

| 集成的频道列表 | 频道数 | 有台标 | 无台标 |
| --- | --- | --- | --- |
| 法国（默认） | 247 | **247** | —（“GUIDE TV”显示节目指南图标） |
| 加勒比 | 177 | 174 | ATV、Nina Novelas、Cheval TV |
| 波兰 | 210 | 4 | 暂不支持 |

来源：开源存储库 [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos)（168 个文件）、
[iptv-org](https://github.com/iptv-org/database) 数据库（56 个文件：imgur、Wikimedia、频道官网）、
[picons](https://github.com/picons/picons)（Trace Tropical）和 [france.tv](https://www.france.tv/)（Mieux）。
每个文件的详细信息见 [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md)。

部分频道共用一个文件（地方频道使用 France 3 的台标，Marmite TV 使用
Marmiton TV 的，Gulli Max 使用 Gulli 的……）。过暗的台标会显示在浅色背景上。没有台标的频道
保留彩色徽章。

优先级：`logos` → `logo_template` → 本地台标 → 同一台标的在线版本 → 徽章。
如需使用自己的图片，可放在例如 `config/www/mes-logos/` 中，并使用
`logo_template: /local/mes-logos/{slug}.png`，或用 `logos:` 指定个别频道。
`builtin_logos: false` 会禁用内置台标。

重新下载台标（修改卡片的 `CHANNEL_LOGOS` 表之后）：
`python tools/fetch_logos.py .`（需要 Pillow）。`test/logos.html` 显示在线台标一览。

### 待机模式
机顶盒关闭时，卡片缩成一行：名称、状态、**频道**和**电源**按钮。
从列表中选择频道会开启机顶盒，等待 `power_on_delay` 秒让其启动，然后切换到该频道。
如果你的机顶盒启动较慢，请增加此延迟。

| 浅色主题 | 深色主题 |
| --- | --- |
| ![待机状态的卡片，浅色主题](docs/veille-clair.png) | ![待机状态的卡片，深色主题](docs/veille-sombre.png) |

### 收藏和最近观看
点击频道的星标即可将其加入收藏。收藏和最近观看的频道保存在你的
**Home Assistant 账户**中：它们存储在服务器上，并在你的所有设备（浏览器、Companion 应用……）之间共享。
每个 HA 用户都有自己的收藏。服务器无法访问时，会使用本地副本作为备用；
浏览器中已有的收藏会在首次打开时上传到账户。在收藏被修改之前，配置中的 `favorites` 列表用作初始值。

### 语言
卡片跟随 Home Assistant 用户个人资料中设置的语言：英语、法语、德语、西班牙语、意大利语、荷兰语、
波兰语、葡萄牙语、巴西葡萄牙语、瑞典语、丹麦语、挪威语、捷克语、俄语、乌克兰语和简体中文。
其他语言均显示为英语。频道名称来自集成，不会被翻译。

## 小贴士
- 在搜索框中，按 **Enter** 选择第一个结果；可输入编号（`40`）或名称（`canal`）。
- 数字键盘在 2 秒后自动确认。如果编号不在列表中，数字会发送到遥控器。
- 电源按钮在机顶盒关闭时发送 `turn_on`，否则发送 `turn_off`（机顶盒的 POWER 键是切换键）。

## 许可证
代码以 [MIT](LICENSE) 许可证发布。
[`dist/logos/`](dist/logos) 中的台标不在此许可范围内：它们是各自所有者的注册商标，
仅供个人非商业用途使用。其来源列于
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md)。
