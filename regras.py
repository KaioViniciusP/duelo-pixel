"""Regras puras do jogo, separadas da interface.

Assim a logica pode ser testada sem abrir a janela e o fluxo das telas
fica mais facil de explicar na defesa do projeto.
"""

import random

from config import BONUS_VITORIA, NOME_MAX, PONTOS_RODADA
from dados import CHAVES, REGRAS


def vencedor_rodada(jogada1, jogada2):
    """Devolve 1 se o jogador 1 venceu, 2 se o jogador 2 venceu, 0 se empatou."""
    if jogada1 == jogada2:
        return 0
    if REGRAS[jogada1] == jogada2:
        return 1
    return 2


def quem_vence(jogada):
    """Devolve a opcao que derrota a jogada informada (dicionario REGRAS)."""
    for chave, derrotada in REGRAS.items():
        if derrotada == jogada:
            return chave
    return jogada


def validar_nome(nome, outro=None):
    """Confere um nome digitado. Devolve a mensagem de erro ou None se ok."""
    nome = nome.strip()
    if not nome:
        return "DIGITE UM NOME"
    if len(nome) > NOME_MAX:
        return "NOME LONGO DEMAIS"
    if outro is not None and nome.upper() == outro.strip().upper():
        return "NOMES IGUAIS - ESCOLHA OUTRO"
    return None


def jogada_maquina(dificuldade, historico, gerador=random):
    """Escolhe a jogada da maquina conforme a dificuldade.

    - facil:   totalmente aleatoria.
    - medio:   as vezes tenta derrotar a jogada mais usada pelo jogador.
    - dificil: tenta prever o proximo movimento e tambem a jogada favorita.
    """
    if not historico or dificuldade == "facil":
        return gerador.choice(CHAVES)

    contagem = {chave: 0 for chave in CHAVES}
    for jogada in historico:
        if jogada in contagem:
            contagem[jogada] += 1

    favorita = max(CHAVES, key=lambda chave: contagem[chave])

    if dificuldade == "medio":
        if gerador.random() < 0.35:
            return quem_vence(favorita)
        return gerador.choice(CHAVES)

    # dificil: monta a tabela de transicoes do jogador
    anterior = historico[-1]
    proximas = {chave: 0 for chave in CHAVES}
    for indice in range(len(historico) - 1):
        if historico[indice] == anterior:
            destino = historico[indice + 1]
            if destino in proximas:
                proximas[destino] += 1

    if sum(proximas.values()) > 0:
        prevista = max(CHAVES, key=lambda chave: proximas[chave])
    else:
        prevista = favorita

    if gerador.random() < 0.55:
        return quem_vence(prevista)
    return gerador.choice(CHAVES)


def vitorias_necessarias(melhor_de):
    """Quem chega a metade + 1 vitorias leva a partida (3 -> 2, 5 -> 3)."""
    return melhor_de // 2 + 1


def calcular_pontos(rodadas_vencidas, venceu):
    """Pontuacao final: pontos por rodada + bonus para quem venceu."""
    pontos = rodadas_vencidas * PONTOS_RODADA
    if venceu:
        pontos += BONUS_VITORIA
    return pontos
