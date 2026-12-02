# DUELO PIXEL — Documentação para a apresentação

## O que é o jogo

É um jogo de **pedra, papel e tesoura** em estilo fliperama antigo.
Pode ser jogado por **uma pessoa contra a máquina** ou por **duas pessoas no mesmo teclado**.
Cada partida é gravada num arquivo de texto, e o jogo tem uma tela para consultar esse histórico.

## Como abrir

Na pasta `pedra_papel_tesoura`:

```
pip install -r requirements.txt
python main.py
```

---

# Divisão da equipe

A divisão oficial está em `ORGANIZACAO_TRIO.txt`. Resumindo:

| Integrante | Responsabilidade |
| --- | --- |
| Aluno 1 | Lógica do jogo |
| Aluno 2 | Estruturas de dados e visual |
| Aluno 3 | Arquivos e integração |

Cada um apresenta a sua parte, mas **todos precisam saber o jogo inteiro** para responder perguntas.

---

## Aluno 1 — Lógica do jogo

**Arquivos:** `regras.py`, `config.py`, `telas/instrucoes.py` e o fluxo de `telas/partida.py`

**O que essa parte faz:** decide **quem ganha**, **quantos pontos vale** e **como a máquina joga**.
Essa parte não desenha nada — só pensa.

**O que explicar:**

- As três jogadas: pedra vence tesoura, tesoura vence papel, papel vence pedra.
  Isso fica numa **tabela de consulta** (dicionário), fácil de alterar.
- Empate repete a rodada e ninguém pontua.
- Pontuação: **100 pontos por rodada vencida** e **+300 de bônus** para quem vence a partida.
- A partida pode ser **melhor de 3** (vence quem chega a 2) ou **melhor de 5** (vence quem chega a 3).
- A máquina tem três níveis: **fácil** joga no acaso, **médio** reage à jogada que você mais usa e **difícil** tenta prever seu próximo movimento.
- Os ajustes (pontos, tempo das animações, limite do nome) ficam todos no `config.py`.
- O nome digitado é conferido antes de começar: vazio, longo demais ou repetido não passa.

**Frase pronta para falar:**

> "Essa parte é a lógica do jogo. Ela não aparece na tela, mas é ela que decide quem ganhou a rodada, quanto cada um pontuou e qual jogada a máquina vai escolher. A gente separou isso das telas para poder testar as regras sem abrir a janela."

**Demonstração:** abrir `INSTRUÇÕES` no menu e mostrar as regras e os níveis da máquina.

---

## Aluno 2 — Estruturas de dados e visual

**Arquivos:** `dados.py`, `pixel.py`, `personagens.py`, `telas/menu.py` e `telas/preparacao.py`

**O que essa parte faz:** guarda as informações do jogo de forma organizada e desenha tudo o que aparece na tela.

**O que explicar (os três tipos de dados):**

- **Lista** = uma sequência de coisas. Ex.: as três jogadas e as linhas que formam o desenho das mãos.
- **Tupla** = um valor que não muda. Ex.: cada cor é uma tupla de três números RGB, como `(72, 240, 255)`.
- **Dicionário** = uma consulta pelo nome. Ex.: a tabela de regras, os níveis da máquina e as paletas de cor.

**O que explicar (o visual):**

- O jogo tem **6 telas**: menu, preparação, arena, instruções, histórico e fim.
- Tudo é **desenhado pelo próprio código**, sem imagens prontas: sol, montanhas, grade do chão, botões e os dois personagens (o lutador e o robô).
- O jogo é desenhado pequeno e depois **ampliado**, o que dá o visual de pixel art. Por cima há um filtro que imita a tela de um fliperama.
- As cores têm significado: **azul** é o jogador 1, **rosa** é o jogador 2 e a máquina, **amarelo** chama atenção para a ação.
- Dá para jogar **no teclado ou no mouse**.
- Na preparação, cada jogador escolhe o nome e as opções; no modo de 2 jogadores, ninguém vê a escolha do outro até a contagem JO / KEN / PÔ.

**Frase pronta para falar:**

> "Essa parte é a parte dos dados e do visual. A gente organiza as informações em listas, tuplas e dicionários, e desenha tudo com código, sem baixar imagem: o cenário, os botões e os personagens. Também é aqui que o jogador digita o nome e escolhe as opções antes da partida."

**Demonstração:** passar pelo menu, tentar um nome inválido na preparação e entrar na arena.

---

## Aluno 3 — Arquivos e integração

**Arquivos:** `main.py`, `arquivo.py`, `telas/historico.py` e `telas/fim.py`

**O que essa parte faz:** liga todas as partes e guarda as partidas.

**O que explicar:**

- O `main.py` é o **coração**: abre a janela e fica repetindo o ciclo "ver o que a pessoa apertou → atualizar → desenhar" até o jogo fechar.
- Só uma tela fica ativa por vez. Ao escolher "1 JOGADOR", o menu dá lugar à preparação, e assim por diante.
- Ao terminar uma partida, o resultado é **salvo no `historico.txt`**: data, modo, nomes, placar, pontos e vencedor.
- Se o arquivo não existir, o jogo não quebra: mostra "nenhuma partida registrada".
- Se uma linha do arquivo estiver errada, ela é **ignorada** e contada como inválida — o jogo continua.
- A tela de histórico lê o arquivo e mostra a tabela **do mais recente para o mais antigo**, com estatísticas no rodapé: total de partidas, quantas em cada modo, vitórias e recorde de pontos.

**Frase pronta para falar:**

> "Essa parte liga o jogo inteiro e guarda os resultados. O programa fica num ciclo até fechar, trocando de tela conforme a escolha do jogador. No fim da partida, o resultado vai para um arquivo de texto, e a tela de histórico lê esse arquivo e mostra o placar. Se o arquivo tiver alguma linha errada, ela é ignorada e o jogo não cai."

**Demonstração:** terminar uma partida rápida e abrir `HISTÓRICO` no menu para mostrar a partida salva.

---

# Roteiro rápido (5 a 7 minutos)

| Ordem | Quem | O que faz |
| --- | --- | --- |
| 1 | Aluno 1 | Explica as regras e a máquina (1 min) |
| 2 | Aluno 2 | Mostra o menu, a preparação e a arena (2 min) |
| 3 | Aluno 3 | Joga uma partida e mostra o histórico salvo (2 min) |
| 4 | Todos | Respondem as perguntas da professora |

**Dica:** quem estiver jogando na hora da apresentação deve escolher uma partida **melhor de 3** para terminar rápido.

---

# Perguntas prováveis e respostas curtas

- **"Onde ficam as regras?"** → No `regras.py` e na tabela de jogadas do `dados.py`.
- **"Onde estão os pontos?"** → No `config.py`: 100 por rodada e 300 de bônus.
- **"O jogo salva onde?"** → No arquivo `historico.txt`, dentro da pasta do jogo.
- **"E se o arquivo não existir?"** → O jogo abre normalmente e mostra "nenhuma partida registrada".
- **"Quantas funções vocês criaram?"** → Mais de cem, cada uma com uma responsabilidade pequena.
- **"A máquina é difícil?"** → Tem três níveis; no difícil ela analisa o que o jogador costuma escolher.

---

# Checklist antes de apresentar

- [ ] `pygame` instalado (`pip install -r requirements.txt`)
- [ ] O jogo abre com `python main.py`
- [ ] Deixar uma partida já salva no histórico para mostrar
- [ ] Preencher os nomes da equipe no `README.md` e no `ORGANIZACAO_TRIO.txt`
