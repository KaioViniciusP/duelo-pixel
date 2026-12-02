"""Leitura e escrita do historico de partidas (requisitos 8, 9 e 10).

Formato do historico.txt, uma partida por linha, campos separados por ';':

    data;modo;nome1;nome2;rodadas1;rodadas2;pontos1;pontos2;vencedor

Exemplo:
    21/11/2026 14:32;1P;KAI;GLITCH;2;1;500;100;KAI

Linhas quebradas sao contadas em "invalidas" e ignoradas, sem derrubar o jogo.
"""

import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_HISTORICO = os.path.join(BASE_DIR, "historico.txt")

CAMPOS = 9
MODOS = ("1P", "2P")


def salvar_partida(modo, nome1, nome2, rodadas1, rodadas2,
                   pontos1, pontos2, vencedor):
    """Acrescenta uma partida no fim do arquivo. Retorna True se deu certo."""
    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    campos = [
        data,
        modo,
        nome1,
        nome2,
        str(rodadas1),
        str(rodadas2),
        str(pontos1),
        str(pontos2),
        vencedor,
    ]
    linha = ";".join(campos) + "\n"

    try:
        # modo "a" = append: abre, escreve no fim e fecha sozinho
        with open(ARQUIVO_HISTORICO, "a", encoding="utf-8") as arquivo:
            arquivo.write(linha)
        return True
    except OSError:
        # disco cheio, permissao negada... o jogo nao pode cair por isso
        return False


def carregar_historico():
    """Le o arquivo e devolve (lista_de_partidas, linhas_invalidas).

    Cada partida vira um dicionario com as chaves:
    data, modo, nome1, nome2, rodadas1, rodadas2, pontos1, pontos2, vencedor.
    """
    partidas = []
    invalidas = 0

    if not os.path.exists(ARQUIVO_HISTORICO):
        return partidas, invalidas

    try:
        with open(ARQUIVO_HISTORICO, "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()
    except OSError:
        return partidas, invalidas

    for linha in linhas:
        linha = linha.strip()
        if not linha:
            continue

        campos = linha.split(";")
        if len(campos) != CAMPOS:
            invalidas += 1
            continue

        data, modo, nome1, nome2, r1, r2, p1, p2, vencedor = campos
        if modo not in MODOS or not nome1 or not nome2 or not vencedor:
            invalidas += 1
            continue

        try:
            rodadas1 = int(r1)
            rodadas2 = int(r2)
            pontos1 = int(p1)
            pontos2 = int(p2)
        except ValueError:
            invalidas += 1
            continue

        partidas.append(
            {
                "data": data,
                "modo": modo,
                "nome1": nome1,
                "nome2": nome2,
                "rodadas1": rodadas1,
                "rodadas2": rodadas2,
                "pontos1": pontos1,
                "pontos2": pontos2,
                "vencedor": vencedor,
            }
        )

    return partidas, invalidas


def estatisticas(partidas):
    """Resume o historico em um dicionario de numeros."""
    resumo = {
        "total": len(partidas),
        "modo_1p": 0,
        "modo_2p": 0,
        "vitorias1": 0,
        "vitorias2": 0,
        "melhor_pontos": 0,
    }

    for partida in partidas:
        if partida["modo"] == "1P":
            resumo["modo_1p"] += 1
        else:
            resumo["modo_2p"] += 1

        if partida["vencedor"] == partida["nome1"]:
            resumo["vitorias1"] += 1
        elif partida["vencedor"] == partida["nome2"]:
            resumo["vitorias2"] += 1

        maior = max(partida["pontos1"], partida["pontos2"])
        if maior > resumo["melhor_pontos"]:
            resumo["melhor_pontos"] = maior

    return resumo
