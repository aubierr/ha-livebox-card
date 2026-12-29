[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | **Português (Brasil)** | [Svenska](README.sv.md) | [Dansk](README.da.md) | [Norsk](README.nb.md) | [Čeština](README.cs.md) | [Русский](README.ru.md) | [Українська](README.uk.md) | [简体中文](README.zh-CN.md)

# Livebox TV Card

<!-- ha-marketplace:exclude-start -->
[![Validação HACS](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml/badge.svg)](https://github.com/aubierr/ha-livebox-card/actions/workflows/validate.yml)

[![Abrir no Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)
<!-- ha-marketplace:exclude-end -->

| Tema claro | Tema escuro |
| --- | --- |
| ![Prévia no tema claro: lista de canais e controle remoto](docs/apercu-clair.png) | ![Prévia no tema escuro: lista de canais e controle remoto](docs/apercu-sombre.png) |

**[▶ Experimente a demonstração online](https://aubierr.github.io/ha-livebox-card/test/?lang=pt-BR)** (decodificador simulado, sem instalação)
· [com vários decodificadores](https://aubierr.github.io/ha-livebox-card/test/?lang=pt-BR&n=3)

Cartão Lovelace para o Home Assistant que controla o **decodificador TV UHD da Orange** por meio da integração
[liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

- Cabeçalho com o **programa atual** (imagem do EPG, título, temporada/episódio, barra de progresso ao vivo)
- **Troca de canal** a partir de uma lista pesquisável (grade ou lista), com **favoritos** e **canais recentes**
- Controles: ligar/desligar, canal +/−, reproduzir/pausar, volume +/−, mudo
- **Controle remoto** integrado (direcional, OK, voltar, menu, guia, VOD, retroceder/avançar, gravar)
- **Teclado numérico**: digite `6` → M6, o canal é reconhecido e selecionado automaticamente
- Atualização otimista: o canal escolhido aparece na hora e depois a entidade é atualizada (a integração só consulta o decodificador a cada 30 s)
- **Modo de espera compacto**: com o decodificador desligado, o cartão se reduz a uma linha; escolher um canal o liga e troca para esse canal
- Editor visual, temas claro/escuro
- Interface em **16 idiomas**, de acordo com o idioma do seu perfil do Home Assistant

## Instalação

Requer o Home Assistant 2024.11 ou mais recente e a integração liveboxtvuhd.

<!-- ha-marketplace:exclude-start -->
### Marketplace (Home Assistant 2026.11 ou mais recente)
O jeito mais fácil: clique neste botão, ele abre o cartão direto no Marketplace do seu Home Assistant.

[![Abrir no Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Ou manualmente:
1. *Configurações → Marketplace → Adicionar por link* → digite `https://github.com/aubierr/ha-livebox-card` e escolha *Adicionar* (tipo **Dashboard**, se solicitado).
2. Instale o **Livebox TV Card** e recarregue o navegador.

### HACS (Home Assistant 2026.10 ou mais antigo)
O jeito mais fácil: clique neste botão, ele abre o cartão direto no HACS do seu Home Assistant.

[![Abrir no HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=aubierr&repository=ha-livebox-card&category=plugin)

Ou manualmente:
1. HACS → ⋮ → *Repositórios personalizados* → adicione `https://github.com/aubierr/ha-livebox-card`, tipo **Dashboard**
   ([ajuda do HACS sobre repositórios personalizados](https://hacs.xyz/docs/faq/custom_repositories/)).
2. Instale o **Livebox TV Card** e recarregue o navegador.

Ainda não tem o HACS? Siga o [guia de instalação do HACS](https://hacs.xyz/docs/use/).

### Manual
1. Copie o conteúdo da pasta [`dist/`](dist) (o arquivo `livebox-tv-card.js` **e a pasta `logos/`**) para `config/www/`:
   ```
   config/www/livebox-tv-card.js
   config/www/logos/tf1-fr.png …
   ```
2. *Configurações → Painéis → ⋮ → Recursos* → adicione `/local/livebox-tv-card.js` (tipo **Módulo JavaScript**).
3. Recarregue o navegador (Ctrl+F5).
<!-- ha-marketplace:exclude-end -->

O cartão procura os logos na pasta `logos/` ao lado do arquivo `.js`. Se eles não estiverem lá
(por exemplo, se o HACS instalou só o arquivo `.js`), ele os carrega automaticamente da internet.
Para guardá-los em outro lugar, use `logo_path`, p. ex. `logo_path: /local/livebox-logos/`.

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
remote_entity: remote.livebox_salon   # detectada automaticamente (mesmo dispositivo) se omitida
name: Salon
default_panel: none                   # none | channels | remote | keypad
channel_layout: grid                  # grid | list
list_height: 340
show_artwork: true
show_progress: true
show_volume: true
show_remote: true
show_keypad: true
hide_guide: false                     # oculta "0. GUIDE TV"
close_on_select: true
power_on_delay: 6                     # segundos entre ligar e trocar de canal (canal escolhido em espera)
builtin_logos: true                   # logos reais dos canais
favorites: [1, 2, 3, 5, 6, "ARTE"]    # favoritos iniciais (número ou nome)
logo_path: /local/logos/              # pasta dos logos integrados (padrão: logos/ ao lado do cartão)
logo_template: "/local/mes-logos/{slug}.png"
logos:
  MIEUX: /local/mes-logos/mieux.png
  "6": /local/mes-logos/m6.png
```

| Opção | Padrão | Descrição |
| --- | --- | --- |
| `entity` | **obrigatória** | O `media_player` da integração liveboxtvuhd |
| `remote_entity` | auto | A entidade `remote` do decodificador (controle remoto e teclado numérico) |
| `name` | nome da entidade | Título exibido |
| `default_panel` | `none` | Painel aberto ao carregar |
| `channel_layout` | `grid` | Canais em grade de logos ou em lista |
| `list_height` | `340` | Altura máx. (px) da lista de canais |
| `show_artwork` | `true` | Imagem do programa como fundo do cabeçalho |
| `show_progress` | `true` | Barra de progresso do programa |
| `show_volume` | `true` | Botões de volume / mudo |
| `show_remote` | `true` | Botão do controle remoto |
| `show_keypad` | `true` | Botão do teclado numérico |
| `hide_guide` | `false` | Ocultar a entrada "GUIDE TV" |
| `close_on_select` | `true` | Fechar a lista depois de escolher um canal |
| `power_on_delay` | `6` | Segundos de espera entre ligar e trocar de canal, quando um canal é escolhido em espera |
| `builtin_logos` | `true` | Usar os logos integrados |
| `logo_path` | `logos/` ao lado do cartão | Pasta que contém os logos integrados |
| `favorites` | `[]` | Favoritos iniciais (números ou nomes) |
| `logos` | `{}` | Logos por nome, número ou fonte (`"1. TF1"`) |
| `logo_template` | – | Modelo de URL: `{slug}` (`france-2`, `canal-plus`), `{name}`, `{number}` |

### Logos dos canais
O cartão inclui os **logos reais** dos canais, armazenados **localmente** na pasta
[`dist/logos/`](dist/logos) (226 arquivos, 3,5 MB, máx. 256 px):

| Lista da integração | Canais | Com logo | Sem logo |
| --- | --- | --- | --- |
| França (padrão) | 247 | **247** | — ("GUIDE TV" exibe o ícone do guia) |
| Caribe | 177 | 174 | ATV, Nina Novelas, Cheval TV |
| Polônia | 210 | 4 | ainda não suportada |

Fontes: o repositório livre [tv-logo/tv-logos](https://github.com/tv-logo/tv-logos) (168 arquivos), o banco de dados
[iptv-org](https://github.com/iptv-org/database) (56 arquivos: imgur, Wikimedia, sites dos canais),
[picons](https://github.com/picons/picons) (Trace Tropical) e [france.tv](https://www.france.tv/) (Mieux).
O detalhe arquivo por arquivo está em [`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).

Vários canais compartilham um arquivo (as transmissões regionais usam o logo da France 3, a Marmite TV o da
Marmiton TV, o Gulli Max o do Gulli…). Logos muito escuros são exibidos sobre fundo claro. Canais sem logo
mantêm um selo colorido.

Ordem de prioridade: `logos` → `logo_template` → logo local → mesmo logo online → selo.
Para suas próprias imagens, coloque-as p. ex. em `config/www/mes-logos/` e use
`logo_template: /local/mes-logos/{slug}.png` ou `logos:` para alguns canais.
`builtin_logos: false` desativa os logos integrados.

Para baixar os logos novamente (depois de alterar a tabela `CHANNEL_LOGOS` do cartão):
`python tools/fetch_logos.py .` (requer Pillow). `test/logos.html` exibe a prancha de logos online.

### Modo de espera
Quando o decodificador está desligado, o cartão se reduz a uma única linha: nome, estado, botões **Canais**
e **ligar**. Escolher um canal na lista liga o decodificador, espera `power_on_delay` segundos até ele iniciar e
depois troca para esse canal. Se o seu decodificador demora mais para iniciar, aumente esse atraso.

| Tema claro | Tema escuro |
| --- | --- |
| ![Cartão em espera, tema claro](docs/veille-clair.png) | ![Cartão em espera, tema escuro](docs/veille-sombre.png) |

### Favoritos e recentes
Toque na estrela de um canal para adicioná-lo aos favoritos. Favoritos e recentes são salvos na sua
**conta do Home Assistant**: ficam no servidor e são compartilhados entre todos os seus dispositivos (navegador, app
Companion…). Cada usuário do HA tem seus próprios favoritos. Uma cópia local serve de reserva se o servidor não
estiver acessível; os favoritos já presentes em um navegador são enviados para a conta na primeira abertura. A lista `favorites` da configuração serve de ponto de partida enquanto nenhum favorito tiver sido alterado.

### Idiomas
O cartão segue o idioma escolhido no seu perfil de usuário do Home Assistant: inglês, francês, alemão, espanhol,
italiano, holandês, polonês, português, português do Brasil, sueco, dinamarquês, norueguês, tcheco, russo,
ucraniano e chinês simplificado. Qualquer outro idioma é exibido em inglês. Os nomes dos canais vêm da integração
e não são traduzidos.

## Dicas
- Na busca, **Enter** seleciona o primeiro resultado; digite um número (`40`) ou um nome (`canal`).
- O teclado numérico confirma sozinho após 2 s. Se o número não estiver na lista, os dígitos são enviados ao controle remoto.
- O botão liga/desliga envia `turn_on` se o decodificador estiver desligado e `turn_off` caso contrário (a tecla POWER do aparelho alterna entre os dois).

## Licença
O código é distribuído sob a licença [MIT](LICENSE).
Os logos em [`dist/logos/`](dist/logos) não fazem parte dela: são marcas registradas de seus respectivos
titulares, fornecidas para uso pessoal e não comercial. Suas fontes estão listadas em
[`dist/logos/CREDITS.md`](dist/logos/CREDITS.md).
