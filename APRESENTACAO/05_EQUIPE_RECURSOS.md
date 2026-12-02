# Equipe e recursos de Python utilizados

> Equipe: **Kaio, Gabriel e Joelson**.

---

## Divisão do trio

| Integrante | Responsabilidade | Arquivos que cuida |
| --- | --- | --- |
| **Kaio** | Lógica do jogo | `regras.py`, `config.py`, `telas/instrucoes.py` e o fluxo de `telas/partida.py` |
| **Gabriel** | Estruturas de dados e parte visual | `dados.py`, `pixel.py`, `personagens.py`, `telas/menu.py`, `telas/preparacao.py` |
| **Joelson** | Arquivos e integração | `main.py`, `arquivo.py`, `telas/historico.py`, `telas/fim.py` |

Todos participaram da integração, dos testes e entendem o jogo inteiro para
responder perguntas.

---

## O que cada um fala (~1 minuto cada)

### Kaio — Lógica do jogo

> "Essa parte é a lógica do jogo. Ela não aparece na tela, mas é ela que decide
> quem ganhou a rodada, quanto cada um pontuou e qual jogada a máquina vai
> escolher. A gente separou isso das telas para poder testar as regras sem abrir
> a janela."

Pontos-chave: tabela de regras em dicionário, empate não pontua, 100 por rodada
e +300 de bônus, melhor de 3 ou 5, três níveis de dificuldade, validação do nome.

### Gabriel — Estruturas de dados e visual

> "Essa parte é a dos dados e do visual. A gente organiza as informações em
> listas, tuplas e dicionários, e desenha tudo com código, sem baixar imagem: o
> cenário, os botões e os personagens. Também é aqui que o jogador digita o nome
> e escolhe as opções antes da partida."

Pontos-chave: lista = sequência de jogadas e linhas dos sprites; tupla = par
`(chave, nome)` e cores RGB; dicionário = consulta pelo nome (regras, paletas,
dificuldades). Seis telas, pixel art ampliado com escala inteira e filtro CRT.

### Joelson — Arquivos e integração

> "Essa parte liga o jogo inteiro e guarda os resultados. O programa fica num
> ciclo até fechar, trocando de tela conforme a escolha do jogador. No fim da
> partida, o resultado vai para um arquivo de texto, e a tela de histórico lê
> esse arquivo e mostra o placar. Se o arquivo tiver alguma linha errada, ela é
> ignorada e o jogo não cai."

Pontos-chave: loop principal, máquina de estados (uma tela ativa por vez),
leitura/escrita de `historico.txt`, linhas inválidas ignoradas, estatísticas no
rodapé.

---

## Principais recursos de Python usados

| Recurso | Onde aparece | Exemplo no projeto |
| --- | --- | --- |
| Condicionais (`if` / `elif` / `else`) | `regras.py`, `telas/*.py`, `main.py` | decidir o vencedor da rodada |
| Laço `while` | `main.py` → `Jogo.executar()` | loop principal do jogo |
| Laço `for` | `arquivo.py`, `pixel.py`, `telas/*.py` | percorrer linhas do arquivo e sprites |
| **Listas** | `dados.OPCOES`, `dados.CHAVES`, sprites | sequência de jogadas e linhas de desenho |
| **Tuplas** | pares `(chave, nome)`, cores RGB, `OPCOES_MELHOR_DE` | `("pedra", "PEDRA")`, `(72, 240, 255)` |
| **Dicionários** | `dados.REGRAS`, `DIFICULDADES`, `PALETAS_MAO` | consulta rápida por chave |
| Funções (mais de 100) | todos os módulos | `vencedor_rodada()`, `salvar_partida()` |
| Módulos / `import` | `main.py` e todos os arquivos | separar o código em arquivos |
| Leitura e escrita de arquivo | `arquivo.py` | `open(..., "a")` e `open(..., "r")` |
| Tratamento de exceções | `arquivo.py` | `try/except OSError`, `try/except ValueError` |
| Biblioteca `random` | `regras.py`, `main.py` | jogadas da máquina e tremor da tela |
| Biblioteca `datetime` | `arquivo.py` | data/hora de cada partida |
| Classes e objetos | `main.py`, `telas/*.py` | `Jogo`, `TelaMenu`, `TelaPartida`... |
| Parâmetros com valor padrão | `regras.jogada_maquina(..., gerador=random)` | permite testar a IA com um gerador falso |
| Compreensão de listas | `dados.CHAVES`, `regras.py` | `[chave for chave, _ in OPCOES]` |
| `with` (context manager) | `arquivo.py` | fecha o arquivo automaticamente |
| `f-strings` | vários módulos | mensagens e textos na tela |

---

## Perguntas prováveis e respostas curtas

- **"Onde ficam as regras?"** → No `regras.py` e na tabela `REGRAS` do `dados.py`.
- **"Onde estão os pontos?"** → No `config.py`: 100 por rodada e 300 de bônus.
- **"O jogo salva onde?"** → No `historico.txt`, dentro da pasta do jogo.
- **"E se o arquivo não existir?"** → O jogo abre normal e mostra "nenhuma partida registrada".
- **"Quantas funções vocês criaram?"** → Mais de cem, cada uma com responsabilidade pequena.
- **"A máquina é difícil?"** → Tem três níveis; no difícil analisa o que o jogador costuma escolher.
- **"Por que separaram em vários arquivos?"** → Para cada integrante cuidar da sua parte e facilitar a manutenção e os testes.
