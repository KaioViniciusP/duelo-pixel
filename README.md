# DUELO PIXEL — Pedra, Papel, Tesoura

Jogo de arcade retrô em pixel art, feito em **Python + Pygame**, com dois modos:
**1 jogador contra a máquina** e **2 jogadores no mesmo teclado**.

O jogo segue o PDF de Programação em Python: usa condicionais, `while`, `for`,
listas, tuplas, dicionários, funções, leitura/escrita de arquivo `.txt`, menu
com início/instruções/saída, tela de histórico/placar e tratamento de entradas
inválidas.

---

## Como executar

Requisitos:

- Python 3.10 ou superior (testado no Python 3.15)
- `pygame-ce` (a versão moderna do Pygame; funciona onde o `pygame` clássico
  ainda não tem instalador)

Para baixar do GitHub:

```bash
git clone https://github.com/KaioViniciusP/duelo-pixel.git
cd duelo-pixel
```

Depois instale e rode:

```bash
pip install -r requirements.txt
python main.py
```

Execute os comandos de dentro da pasta do projeto (onde está o `main.py`).

> A fonte pixel já está inclusa em `assets/fonte.ttf`. Se o arquivo não existir,
> o jogo usa uma fonte monoespaçada do sistema como reserva.

---

## Apresentação

Todo o material para a apresentação está na pasta
**[APRESENTACAO/](APRESENTACAO/README.md)**: regras, roteiro na tela, falas e
divisão da equipe (Kaio, Gabriel e Joelson). Dá para apresentar direto do
GitHub: abra o jogo no computador e navegue pelos arquivos links daquela página.

---

## Controles

### Menu principal

| Ação | Tecla |
| --- | --- |
| Navegar | `↑` `↓` ou `W` `S` |
| Confirmar | `Enter` ou `Espaço` |
| Sair | `Esc` |

Também é possível usar o mouse.

### Preparação

| Ação | Tecla |
| --- | --- |
| Trocar de campo | `Tab` |
| Editar / confirmar nome | `Enter` |
| Apagar letra | `Backspace` |
| Navegar pelas opções | `↑` `↓` `W` `S` |
| Mudar dificuldade / formato | `←` `→` `A` `D` |
| Voltar | `Esc` |

### Arena

| Jogador | Pedra | Papel | Tesoura |
| --- | --- | --- | --- |
| Jogador 1 | `A` ou `1` | `S` ou `2` | `D` ou `3` |
| Jogador 2 | `J` ou `←` | `K` ou `↓` | `L` ou `→` |

No modo 1 jogador também dá para clicar nas cartas com o mouse.
No modo 2 jogadores cada um escolhe sem o outro ver; as escolhas só aparecem
na contagem.

### Histórico e fim de partida

| Ação | Tecla |
| --- | --- |
| Trocar página | `←` `→` ou `A` `D` |
| Voltar / confirmar | `Esc`, `Enter` ou `Backspace` |

---

## Regras e pontuação

- Pedra quebra tesoura, tesoura corta papel, papel embrulha pedra.
- A partida pode ser **melhor de 3** (vence quem chega a 2 rodadas) ou
  **melhor de 5** (vence quem chega a 3).
- Empate repete a rodada e não pontua.
- Pontuação:
  - **100 pontos** por rodada vencida;
  - **+300 pontos** de bônus para quem vence a partida.
- Nomes aceitam letras, números e espaço, com até **10 caracteres**.
  Nomes vazios, longos demais ou iguais são recusados com aviso na tela.

### Dificuldades da máquina

| Dificuldade | Comportamento |
| --- | --- |
| Fácil | joga totalmente ao acaso |
| Médio | com 35% de chance tenta derrotar a jogada favorita do humano |
| Difícil | analisa as transições do humano e tenta prever o próximo movimento (55% de chance) |

A IA fica em `regras.py`, separada da interface, para poder ser testada sem
abrir a janela.

---

## Telas

1. **Menu** — 1 jogador, 2 jogadores, instruções, histórico e sair.
2. **Preparação** — nomes, dificuldade (no 1P) e formato da partida.
3. **Arena** — cartas, contagem JO / KEN / PÔ, revelação das mãos, placar e
   pontuação.
4. **Instruções** — regras, controles e explicação da máquina.
5. **Histórico** — tabela paginada lida de `historico.txt`, com estatísticas.
6. **Fim** — vencedor, placar, pontos, confete e opção de revanche.

O jogo é desenhado numa tela interna de **480 × 270** e ampliado com escala
inteira (×3 em monitores grandes, ×2 em monitores menores), o que mantém o
aspecto de pixel art sem borrar. Há um filtro de CRT com scanlines e vinheta.

---

## Estrutura do projeto

```
pedra_papel_tesoura/
├── main.py            # loop principal, troca de telas e escala da janela
├── config.py          # paleta, resolução, tempos e pontuação
├── dados.py           # opções, regras, dificuldades e sprites das mãos
├── regras.py          # lógica pura: vencedor, IA, pontos e nomes
├── arquivo.py         # leitura/escrita de historico.txt e estatísticas
├── pixel.py           # fonte, textos, painéis, cenário neon e filtro CRT
├── personagens.py     # lutadores NEON e GLITCH desenhados por código
├── historico.txt      # criado automaticamente na primeira partida salva
├── assets/
│   └── fonte.ttf      # fonte pixel (Press Start 2P, licença OFL)
└── telas/
    ├── menu.py
    ├── preparacao.py
    ├── partida.py
    ├── instrucoes.py
    ├── historico.py
    └── fim.py
```

---

## Onde cada requisito do trabalho aparece

| Requisito | Onde está |
| --- | --- |
| Condicionais (`if` / `elif` / `else`) | `regras.py`, `telas/*.py`, `main.py` |
| Laço `while` | `main.py` → `Jogo.executar()` (loop do jogo) |
| Laço `for` | `arquivo.py`, `pixel.py`, `telas/*.py` |
| Listas | `dados.OPCOES`, `dados.SPRITES_MAO`, histórico de partidas |
| Tuplas | opções `(chave, nome)`, cores RGB, `OPCOES_MELHOR_DE` |
| Dicionários | `dados.REGRAS`, `dados.DIFICULDADES`, `dados.PALETAS_MAO`, partidas |
| Funções (mais de 3) | todos os módulos, com responsabilidades separadas |
| Arquivo `.txt` (leitura e escrita) | `arquivo.py` → `salvar_partida()` e `carregar_historico()` |
| Menu com início, instruções e saída | `telas/menu.py` |
| Tela de histórico / placar | `telas/historico.py` e `telas/fim.py` |
| Tratamento de entrada inválida | `regras.validar_nome()`, digitação em `telas/preparacao.py` e linhas inválidas em `arquivo.carregar_historico()` |

---

## Formato do `historico.txt`

Uma partida por linha, campos separados por `;`:

```
data;modo;nome1;nome2;rodadas1;rodadas2;pontos1;pontos2;vencedor
```

Exemplo:

```
21/11/2026 16:56;1P;KAI;GLITCH;2;1;500;100;KAI
```

Linhas vazias são ignoradas. Linhas com quantidade errada de campos, modo
desconhecido ou números inválidos são contadas como **inválidas** e ignoradas
sem derrubar o jogo — o total aparece no rodapé da tela de histórico.

Para começar um histórico do zero, apague o conteúdo de `historico.txt`.

---

## Equipe

Projeto em trio:

| Integrante | Função |
| --- | --- |
| Kaio | Lógica do jogo (Aluno 1) |
| Gabriel | Estruturas de dados e parte visual (Aluno 2) |
| Joelson | Arquivos e integração (Aluno 3) |

---

## Créditos

- Fonte **Press Start 2P** (SIL Open Font License), de CodeMan38.
- Personagens, cenário, mãos e interface desenhados por código, sem imagens
  externas.
