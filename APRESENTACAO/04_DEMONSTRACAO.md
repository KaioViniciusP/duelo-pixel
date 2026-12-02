# Demonstração prática — roteiro na tela

Use este roteiro com o jogo aberto. Cada passo diz **o que clicar** e **o que
dizer**. Tempo total: cerca de 3 minutos.

---

## Antes de começar

- Abra `main.py` (na raiz do repositório) com `python main.py` e deixe no **menu**.
- Deixe uma partida já salva em `historico.txt` (já vem uma pronta).
- Escolha **melhor de 3** para a partida terminar rápido.

---

## Passo 1 — Menu (Gabriel, ~20 s)

Clique em **Instruções** e mostre as regras e os três níveis da máquina.

> "Aqui a gente explica o objetivo e as regras dentro do próprio jogo. Pedra
> quebra tesoura, tesoura corta papel, papel embrulha pedra. Tem também os três
> níveis de dificuldade da máquina."

Volte ao menu com `Esc`.

---

## Passo 2 — Preparação (Gabriel, ~40 s)

Escolha **1 JOGADOR**. Na tela de preparação:

1. Apague o nome (`Backspace`) e confirme vazio → mostra o aviso **DIGITE UM NOME**.
2. Digite um nome longo (11+ letras) → mostra **NOME LONGO DEMAIS**.
3. Digite um nome válido, por exemplo `DEMO`.
4. Mude a dificuldade com `←` `→` e mostre que o formato é **melhor de 3**.

> "AQUI a gente valida a entrada antes de começar: nome vazio ou grande demais
> não passa. As opções da partida também são escolhidas aqui."

---

## Passo 3 — Arena (Kaio + Joelson, ~60 s)

Confirme e entre na arena. Mostre as cartas na tela e a contagem **JO / KEN / PÔ**.

1. Jogador 1 escolhe com `A`, `S` ou `D` (ou clica na carta).
2. Mostre a revelação das mãos e o resultado na tela.
3. Repita até alguém chegar a 2 vitórias.

> "Na arena cada jogador escolhe sua mão. A máquina usa a lógica que o Kaio
> explicou para decidir a jogada dela, e a contagem JO, KEN, PÔ segura a
> revelação até o fim. A pontuação aparece no placar."

---

## Passo 4 — Fim e histórico (Joelson, ~40 s)

Na tela de fim, mostre vencedor, placar e pontos. Volte ao menu e abra
**Histórico**:

1. Mostre a linha da partida que acabou de ser salva.
2. Use `←` `→` para trocar de página, se houver várias partidas.
3. Mostre as estatísticas no rodapé (total, quantas em cada modo, vitórias e recorde).

> "Quando a partida acaba, o resultado é gravado no historico.txt: data, modo,
> nomes, placar, pontos e vencedor. Esta tela lê o arquivo e mostra do mais
> recente para o mais antigo. Se uma linha estiver corrompida, ela é ignorada e
> o jogo continua."

Abra o `historico.txt` no Bloco de Notas para mostrar o arquivo cru, se der tempo.

---

## Plano B — demonstração sem janela

Se o projeto não abrir (sem pygame ou sem tela), rode a demonstração da lógica:

```
cd 06_DEMO_AUTOMATICA
python demo.py
```

Ela mostra no terminal: as 9 combinações de jogadas, a validação de nomes, os
três níveis da máquina, o cálculo de pontos, uma partida simulada e as
estatísticas lidas do `historico.txt`.
