"""Demonstração da lógica do Duelo Pixel sem abrir a janela do Pygame.

Uso:  python demo.py

Mostra no terminal:
  1. as 9 combinações de jogadas (regras puras);
  2. a validação de nomes (entradas inválidas);
  3. os três níveis de dificuldade da máquina;
  4. o cálculo de pontuação;
  5. uma partida simulada de melhor de 3;
  6. as estatísticas lidas de historico.txt.

Este arquivo só lê dados; não altera o historico.txt do jogo.
"""

import os
import sys

# O código do jogo está na raiz do repositório, dois níveis acima.
BASE = os.path.dirname(os.path.abspath(__file__))
CODIGO = os.path.normpath(os.path.join(BASE, "..", ".."))
sys.path.insert(0, CODIGO)

from arquivo import carregar_historico, estatisticas  # noqa: E402
from config import BONUS_VITORIA, PONTOS_RODADA  # noqa: E402
from dados import CHAVES, NOMES  # noqa: E402
from regras import (  # noqa: E402
    calcular_pontos,
    jogada_maquina,
    validar_nome,
    vencedor_rodada,
    vitorias_necessarias,
)


def titulo(texto):
    print()
    print("=" * 60)
    print(texto)
    print("=" * 60)


def combinacoes():
    titulo("1. REGRAS - todas as combinações")
    for j1 in CHAVES:
        for j2 in CHAVES:
            resultado = vencedor_rodada(j1, j2)
            if resultado == 0:
                frase = "EMPATE"
            elif resultado == 1:
                frase = f"VENCE {NOMES[j1]}"
            else:
                frase = f"VENCE {NOMES[j2]}"
            print(f"  {NOMES[j1]:<8} x {NOMES[j2]:<8} -> {frase}")


def nomes():
    titulo("2. VALIDAÇÃO DE NOMES")
    testes = [
        ("", None, "vazio"),
        ("ABCDEFGHIJK", None, "11 caracteres"),
        ("KAI", "KAI", "repetido"),
        ("DEMO", None, "válido"),
    ]
    for nome, outro, descricao in testes:
        erro = validar_nome(nome, outro)
        print(f"  {descricao:<15} -> {erro if erro else 'OK'}")


def maquina():
    titulo("3. MÁQUINA - três níveis de dificuldade")
    historico = ["pedra", "pedra", "tesoura", "pedra", "papel", "pedra"]
    print(f"  Histórico do humano: {historico}")
    for nivel in ("facil", "medio", "dificil"):
        escolhas = [jogada_maquina(nivel, historico) for _ in range(12)]
        print(f"  {nivel:<8} -> {', '.join(escolhas)}")


def pontuacao():
    titulo("4. PONTUAÇÃO")
    print(f"  Rodada vencida: {PONTOS_RODADA} pontos")
    print(f"  Bônus de vitória: {BONUS_VITORIA} pontos")
    for vitorias, venceu in ((2, True), (1, False), (3, True)):
        print(
            f"  {vitorias} vitória(s), venceu={venceu} -> "
            f"{calcular_pontos(vitorias, venceu)} pontos"
        )


def partida():
    titulo("5. PARTIDA SIMULADA - melhor de 3")
    necessarias = vitorias_necessarias(3)
    print(f"  Vitórias necessárias: {necessarias}")
    # Jogadas fixas: o humano (J1) vence as duas primeiras rodadas.
    rodadas = [
        ("pedra", "tesoura"),
        ("papel", "pedra"),
        ("tesoura", "pedra"),
    ]
    placar = [0, 0]
    for numero, (j1, j2) in enumerate(rodadas, start=1):
        vencedor = vencedor_rodada(j1, j2)
        if vencedor:
            placar[vencedor - 1] += 1
        print(f"  Rodada {numero}: {NOMES[j1]} x {NOMES[j2]} -> "
              f"{'J' + str(vencedor) if vencedor else 'empate'}  "
              f"placar {placar[0]} x {placar[1]}")
        if max(placar) >= necessarias:
            break
    vencedor_final = 1 if placar[0] > placar[1] else 2
    p1 = calcular_pontos(placar[0], vencedor_final == 1)
    p2 = calcular_pontos(placar[1], vencedor_final == 2)
    print(f"  VENCEDOR: Jogador {vencedor_final}")
    print(f"  Pontuação final: {p1} x {p2}")


def historico():
    titulo("6. HISTÓRICO - dados lidos de historico.txt")
    partidas, invalidas = carregar_historico()
    print(f"  Partidas válidas: {len(partidas)} | linhas inválidas: {invalidas}")
    for partida in partidas:
        print(
            f"  {partida['data']} | {partida['modo']} | "
            f"{partida['nome1']} x {partida['nome2']} | "
            f"{partida['rodadas1']}-{partida['rodadas2']} | "
            f"{partida['pontos1']}-{partida['pontos2']} pts | "
            f"vencedor: {partida['vencedor']}"
        )
    print(f"  Estatísticas: {estatisticas(partidas)}")


def main():
    print("DUEL PIXEL - demonstração automática da lógica (sem Pygame)")
    combinacoes()
    nomes()
    maquina()
    pontuacao()
    partida()
    historico()
    print()
    print("Fim da demonstração.")


if __name__ == "__main__":
    main()
