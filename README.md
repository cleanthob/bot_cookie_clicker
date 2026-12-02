# Bot Cookie Clicker

Bot desenvolvido em Python para automatizar ações no jogo Cookie Clicker, realizando cliques repetitivos e compras automáticas de melhorias e edifícios.

## Sobre o projeto

O Bot Cookie Clicker utiliza automação de interface gráfica para executar ações no jogo sem necessidade de interação manual constante.

A aplicação utiliza PyAutoGUI para controlar o mouse, realizar cliques em coordenadas específicas e automatizar a coleta de cookies.

As configurações de posicionamento, intervalo entre cliques e inicialização são definidas em um arquivo externo, permitindo adaptar o funcionamento do bot à resolução e à organização da tela.

## Funcionalidades

- Cliques automáticos para coletar cookies.
- Compra periódica de melhorias (Upgrades).
- Compra automática de edifícios (Buildings).
- Configuração personalizada das coordenadas do mouse.
- Intervalo configurável entre os cliques.
- Tempo de espera antes do início da automação.
- Contador de cliques realizados.
- Configuração externa utilizando arquivo INI.

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal |
| PyAutoGUI | Automação de mouse e interface gráfica |
| ConfigParser | Leitura das configurações |
| Time | Controle de intervalos e temporização |

## Estrutura do projeto

```text
bot_cookie_clicker/
├── config.ini
└── cookie_clicker.py
```

## Configuração

As configurações são realizadas diretamente no arquivo `config.ini`.

### Intervalo entre cliques

```ini
[wait]
wait_pyautogui_per_click = 0.01
```

Define o intervalo de espera aplicado pelo PyAutoGUI após cada ação.

### Coordenadas

```ini
[positions]
cookie = 298, 486

upgrade1 = 1515, 400
upgrade2 = 1601, 400
upgrade3 = 1687, 400

building1 = 1642, 553
building2 = 1642, 666
building3 = 1642, 779
building4 = 1642, 892
```

As coordenadas representam as posições dos elementos na tela:

- `cookie`: posição do cookie principal.
- `upgrade`: posições das melhorias.
- `building`: posições dos edifícios.

**Importante:** as coordenadas devem ser ajustadas conforme a resolução da tela e a posição dos elementos no jogo.

### Configurações de execução

```ini
[settings]
buy_every = 200
start_delay = 5
```

| Parâmetro | Descrição |
|---|---|
| `buy_every` | Quantidade de cliques antes de realizar as compras |
| `start_delay` | Tempo de espera antes de iniciar o bot, em segundos |

## Como executar o projeto

### Pré-requisitos

- Python 3.8 ou superior.
- Jogo Cookie Clicker aberto no navegador ou aplicativo compatível.
- PyAutoGUI instalado.

### 1. Clone o repositório

```bash
git clone https://github.com/cleanthob/bot_cookie_clicker.git
```

### 2. Acesse a pasta

```bash
cd bot_cookie_clicker
```

### 3. Instale a dependência

```bash
pip install pyautogui
```

### 4. Configure o arquivo

Edite o `config.ini` para ajustar as coordenadas e os intervalos de execução conforme sua tela.

### 5. Execute o bot

```bash
python cookie_clicker.py
```

Após o tempo de espera configurado, o bot começará a executar os cliques e as compras automaticamente.

## Funcionamento

1. O bot carrega as configurações do arquivo `config.ini`.
2. Aguarda o tempo definido para inicialização.
3. Posiciona o mouse sobre o cookie principal.
4. Executa cliques repetitivos para coletar cookies.
5. Ao atingir a quantidade configurada, realiza compras de melhorias e edifícios.
6. Retorna o mouse à posição do cookie e continua o processo.

## Observações

- Mantenha o jogo aberto durante a execução.
- As coordenadas precisam corresponder à posição dos elementos na tela.
- Evite movimentar o mouse durante a automação, pois sua posição é utilizada como condição para manter ou interromper o loop.
- Para interromper o processo, mova o mouse para fora da coordenada configurada para o cookie.

## Objetivo

Projeto desenvolvido para praticar automação de interfaces gráficas com Python, manipulação de coordenadas, leitura de arquivos de configuração e execução de tarefas repetitivas.

---

Desenvolvido por **Cleantho Beltrão**.

[GitHub](https://github.com/cleanthob) · [LinkedIn](https://www.linkedin.com/in/cleantho-beltrao/)
