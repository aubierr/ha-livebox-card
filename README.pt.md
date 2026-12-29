[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | **Português** | [Português (Brasil)](README.pt-BR.md) | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Validação HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Abrir no Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Tema claro | Tema escuro |
| --- | --- |
| ![Pré-visualização com tema claro: lista de canais e comando](docs/apercu-clair.png) | ![Pré-visualização com tema escuro: lista de canais e comando](docs/apercu-sombre.png) |

**[▶ Experimentar a demonstração online](https://aubierr.github.io/ha-livebox-card/test/?lang=pt)** (box simulada, sem instalação)
· [com várias boxes](https://aubierr.github.io/ha-livebox-card/test/?lang=pt&n=3)

Cartão Lovelace para o Home Assistant que controla a **box TV UHD da Orange** através da integração
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Cabeçalho com o **programa atual** (imagem do EPG, título, temporada/episódio, barra de progresso em direto)
- **Mudança de canal** a partir de uma lista pesquisável (grelha ou lista), com **favoritos** e **canais recentes**
- Controlos: ligar/desligar, canal +/−, reproduzir/pausa, volume +/−, silenciar
- **Comando** integrado (cruz direcional, OK, voltar, menu, guia, VOD, retroceder/avançar, gravar)
- **Teclado numérico**: escreva `6` → M6, o canal é reconhecido e selecionado automaticamente
- Atualização otimista: o canal escolhido aparece de imediato e depois a entidade é atualizada (a integração só consulta a box a cada 30 s)
- **Modo de espera compacto**: com a box desligada, o cartão reduz-se a uma linha; escolher um canal liga-a e muda para esse canal
- Editor visual, temas claro/escuro
- Interface em **16 idiomas**, de acordo com o idioma do seu perfil do Home Assistant

## Instalação

Requer o Home Assistant 2024.11 ou mais recente e a integração liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 ou posterior)
A forma mais simples: clique neste botão, que abre o cartão diretamente no Marketplace do seu Home Assistant.

[![Abrir no Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Ou manualmente:
1. *Definições → Marketplace → Adicionar a partir de uma ligação* → introduza `https://github.com/aubierr/ha-livebox-card` e escolha *Adicionar* (tipo **Dashboard**, se for pedido).
2. Instale o **Livebox TV Card** e recarregue o navegador.

### HACS (Home Assistant 2026.10 ou anterior)
A forma mais simples: clique neste botão, que abre o cartão diretamente no HACS do seu Home Assistant.

[![Abrir no HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Ou manualmente:
1. HACS → ⋮ → *Repositórios personalizados* → adicione `https://github.com/aubierr/ha-livebox-card`, tipo **Dashboard**
   ([ajuda do HACS sobre repositórios personalizados](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Instale o **Livebox TV Card** e recarregue o navegador.

Ainda não tem o HACS? Siga o [guia de instalação do HACS](https://hacs.xyz/docs/use/).

### Manual
1. Copie o conteúdo da pasta [`dist/`](dist) (o ficheiro `livebox-tv-card.js` **e a pasta `logos/`**) para `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Definições → Painéis → ⋮ → Recursos* → adicione `/local/livebox-tv-card.js` (tipo **Módulo JavaScript**).
3. Recarregue o navegador (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

O cartão procura os logótipos na pasta `logos/` junto ao ficheiro `.js`. Se não estiverem lá
(por exemplo, se o HACS só instalou o ficheiro `.js`), carrega-os automaticamente da Internet.
Para os guardar noutro local, use `logo_path`, p. ex. `logo_path: /local/livebox-logos/`.

## Configuração

Mínima:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
```

Completa:

```yaml
type: custom:livebox-tv-card
entity: media_player.livebox_salon
remote_entity: remote.livebox_salon   # detetada automaticamente (mesmo dispositivo) se omitida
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
power_on_delay: 6                     # segundos entre ligar e mudar de canal (canal escolhido em espera)
builtin_logos: true                   # logótipos reais dos canais
favorites: [1, 2, 3, 5, 6, "ARTE"]    # favoritos iniciais (número ou nome)
logo_path: /local/logos/              # pasta dos logótipos integrados (predefinição: logos/ junto ao cartão)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Opção | Predefinição | Descrição |
| --- | --- | --- |
| `entity` | **obrigatória** | O `media_player` da integração liveboxtvuhd |
| `remote_entity` | auto | A entidade `remote` da box (comando e teclado numérico) |
| `name` | nome da entidade | Título apresentado |
| `default_panel` | `none` | Painel aberto ao carregar |
| `channel_layout` | `grid` | Canais em grelha de logótipos ou em lista |
| `list_height` | `340` | Altura máx. (px) da lista de canais |
| `show_artwork` | `true` | Imagem do programa como fundo do cabeçalho |
| `show_progress` | `true` | Barra de progresso do programa |
| `show_volume` | `true` | Botões de volume / silenciar |
| `show_remote` | `true` | Botão do comando |
| `show_keypad` | `true` | Botão do teclado numérico |
| `hide_guide` | `false` | Ocultar a entrada «GUIDE TV» |
| `close_on_select` | `true` | Fechar a lista após escolher um canal |
| `power_on_delay` | `6` | Segundos de espera entre ligar e mudar de canal, quando se escolhe um canal em espera |
| `builtin_logos` | `true` | Usar os logótipos integrados |
| `logo_path` | `logos/` junto ao cartão | Pasta que contém os logótipos integrados |
| `favorites` | `[]` | Favoritos iniciais (números ou nomes) |
| `logos` | `{}` | Logótipos por nome, número ou fonte (`"1. TF1"`) |
| `logo_template` | – | Modelo de URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Logótipos dos canais
O cartão inclui os **logótipos reais** dos canais, guardados **localmente** na pasta
[`dist/logos/`](dist/logos) (226 ficheiros, 3,5 MB, máx. 256 px):

| Lista da integração | Canais | Com logótipo | Sem logótipo |
| --- | --- | --- | --- |
| França (predefinição) | 247 | **247** | — («GUIDE TV» mostra o ícone do guia) |
| Caraíbas | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polónia | 210 | 4 | ainda não suportada |

Fontes: o repositório livre [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 ficheiros), a base de dados
[iptv-org](https://github.com/iptv-org/database) (56 ficheiros: imgur, Wikimedia, sites dos canais),
[picons](https://github.com/picons/picons) (Trace Tropical) e [france.tv](https://www.france.tv/) (Mieux).
O detalhe ficheiro a ficheiro está em [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Vários canais partilham um ficheiro (as emissões regionais usam o logótipo da France 3, a Marmite TV o da
Marmiton TV, o Gulli Max o do Gulli…). Os logótipos demasiado escuros são mostrados sobre fundo claro. Os canais sem
logótipo mantêm um distintivo colorido.

Ordem de prioridade: `logos` → `logo_template` → logótipo local → mesmo logótipo online → distintivo.
Para as suas próprias imagens, coloque-as p. ex. em `config/www/mes-logos/` e use
`logo_template: /local/mes-logos/{slug}.png` ou `logos:` para alguns canais.
`builtin_logos: false` desativa os logótipos integrados.

Para voltar a transferir os logótipos (após alterar a tabela `CHANNEL_LOGOS` do cartão):
`python tools/fetch_logos.py .` (requer Pillow). `test/logos.html` mostra a folha de logótipos online.

### Modo de espera
Quando a box está desligada, o cartão reduz-se a uma única linha: nome, estado, botões **Canais**
e **ligar**. Escolher um canal da lista liga a box, espera `power_on_delay` segundos até que arranque e depois muda
para esse canal. Se a sua box demorar mais a arrancar, aumente este atraso.

| Tema claro | Tema escuro |
| --- | --- |
| ![Cartão em espera, tema claro](docs/veille-clair.png) | ![Cartão em espera, tema escuro](docs/veille-sombre.png) |

### Favoritos e recentes
Toque na estrela de um canal para o adicionar aos favoritos. Os favoritos e os recentes são guardados na sua
**conta do Home Assistant**: ficam no servidor e são partilhados entre todos os seus dispositivos (navegador, app
Companion…). Cada utilizador do HA tem os seus próprios favoritos. Uma cópia local serve de recurso se o servidor
não estiver acessível; os favoritos já presentes num navegador são enviados para a conta na primeira abertura. A lista `favorites` da configuração serve de ponto de partida enquanto nenhum favorito tiver sido alterado.

### Idiomas
O cartão segue o idioma escolhido no seu perfil de utilizador do Home Assistant: inglês, francês, alemão,
espanhol, italiano, neerlandês, polaco, português, português do Brasil, sueco, dinamarquês, norueguês, checo,
russo, ucraniano e chinês simplificado. Qualquer outro idioma é apresentado em inglês. Os nomes dos canais vêm
da integração e não são traduzidos.

## Dicas
- Na pesquisa, **Enter** seleciona o primeiro resultado; escreva um número (`40`) ou um nome (`canal`).
- O teclado numérico confirma sozinho ao fim de 2 s. Se o número não estiver na lista, os dígitos são enviados para o comando.
- O botão de ligar envia `turn_on` se a box estiver desligada e `turn_off` caso contrário (a tecla POWER da box é um interruptor).

## Licença
O código é distribuído sob a licença [MIT](LICENSE).
Os logótipos em [`dist/logos/`](dist/logos) não estão abrangidos: são marcas registadas pertencentes aos
respetivos titulares, fornecidas para uso pessoal e não comercial. As suas fontes estão indicadas em
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
