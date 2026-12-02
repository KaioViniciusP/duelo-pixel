"""Tela 3 - Arena de duelo por rodadas."""

import math

import pygame

from arquivo import salvar_partida
from config import (
    ALTURA_INTERNA,
    AMARELO,
    BRANCO,
    CIANO,
    CINZA,
    LARGURA_INTERNA,
    MAGENTA,
    TEMPO_PALAVRA,
    TEMPO_REVELACAO,
    TEMPO_TREMOR,
    VERMELHO,
)
from dados import CHAVES, DIFICULDADES, FRASES, NOMES, PALETAS_MAO, SPRITES_MAO
from regras import (
    calcular_pontos,
    jogada_maquina,
    vencedor_rodada,
    vitorias_necessarias,
)
import personagens
import pixel

POSICOES_CARTAS = [(144, 190), (212, 190), (280, 190)]
LARGURA_CARTA, ALTURA_CARTA = 56, 60
PALAVRAS = ["JO", "KEN", "PÔ!"]


class TelaPartida:
    def __init__(self, jogo, dados):
        self.jogo = jogo
        self.modo = dados.get("modo", "1p")
        self.nome1 = dados.get("nome1", "JOGADOR")
        self.nome2 = dados.get("nome2", "GLITCH")
        self.dificuldade = dados.get("dificuldade", "medio")
        self.melhor_de = dados.get("melhor_de", 3)
        self.necessarias = vitorias_necessarias(self.melhor_de)

        self.rodadas1 = 0
        self.rodadas2 = 0
        self.numero_rodada = 1
        self.tempo = 0.0
        self.fase = "escolha"

        self.escolha1 = None
        self.escolha2 = None
        self.maquina = None
        self.historico_humano = []
        self.resultado = 0
        self.finalizado = False
        self.hover = -1

        self.cartas = [
            pygame.Rect(x, y, LARGURA_CARTA, ALTURA_CARTA)
            for x, y in POSICOES_CARTAS
        ]

        self._sortear_maquina()

    # -- regras -----------------------------------------------------------
    def _sortear_maquina(self):
        if self.modo == "1p":
            self.maquina = jogada_maquina(
                self.dificuldade, self.historico_humano
            )

    def _escolher(self, jogador, indice):
        if self.fase != "escolha":
            return

        if jogador == 1 and self.escolha1 is None:
            self.escolha1 = CHAVES[indice]
        elif jogador == 2 and self.modo == "2p" and self.escolha2 is None:
            self.escolha2 = CHAVES[indice]
        else:
            return

        self._verificar_prontos()

    def _verificar_prontos(self):
        if self.escolha1 is None:
            return

        if self.modo == "1p":
            self.escolha2 = self.maquina
            self._iniciar_contagem()
        elif self.escolha2 is not None:
            self._iniciar_contagem()

    def _iniciar_contagem(self):
        self.fase = "contagem"
        self.tempo = 0.0

    def _revelar(self):
        self.resultado = vencedor_rodada(self.escolha1, self.escolha2)

        if self.resultado == 1:
            self.rodadas1 += 1
        elif self.resultado == 2:
            self.rodadas2 += 1

        if self.modo == "1p":
            self.historico_humano.append(self.escolha1)

        self.fase = "revelacao"
        self.tempo = 0.0
        self.jogo.tremor = TEMPO_TREMOR

    def _proxima_rodada(self):
        self.numero_rodada += 1
        self.escolha1 = None
        self.escolha2 = None
        self.resultado = 0
        self.fase = "escolha"
        self.tempo = 0.0
        self.hover = -1
        self._sortear_maquina()

    def _finalizar(self):
        if self.finalizado:
            return
        self.finalizado = True
        self.fase = "fim"

        venceu1 = self.rodadas1 > self.rodadas2
        pontos1 = calcular_pontos(self.rodadas1, venceu1)
        pontos2 = calcular_pontos(self.rodadas2, not venceu1)
        vencedor = self.nome1 if venceu1 else self.nome2

        salvou = salvar_partida(
            self.modo.upper(),
            self.nome1,
            self.nome2,
            self.rodadas1,
            self.rodadas2,
            pontos1,
            pontos2,
            vencedor,
        )

        self.jogo.finalizar_partida(
            {
                "modo": self.modo,
                "nome1": self.nome1,
                "nome2": self.nome2,
                "dificuldade": self.dificuldade,
                "melhor_de": self.melhor_de,
                "rodadas1": self.rodadas1,
                "rodadas2": self.rodadas2,
                "pontos1": pontos1,
                "pontos2": pontos2,
                "vencedor": vencedor,
                "vencedor1": venceu1,
                "salvou": salvou,
            }
        )

    # -- entrada ----------------------------------------------------------
    def evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            self._evento_tecla(evento)

        elif evento.type == pygame.MOUSEMOTION:
            self.hover = self._carta_em(evento.pos)

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.modo == "1p" and self.fase == "escolha":
                indice = self._carta_em(evento.pos)
                if indice >= 0:
                    self._escolher(1, indice)

    def _carta_em(self, posicao):
        posicao = self.jogo.converter_pos(posicao)
        for indice, carta in enumerate(self.cartas):
            if carta.collidepoint(posicao):
                return indice
        return -1

    def _evento_tecla(self, evento):
        if evento.key == pygame.K_ESCAPE:
            self.jogo.ir_para("menu")
            return

        if self.fase != "escolha":
            return

        teclas_p1 = {
            pygame.K_a: 0, pygame.K_s: 1, pygame.K_d: 2,
            pygame.K_1: 0, pygame.K_2: 1, pygame.K_3: 2,
        }
        if evento.key in teclas_p1:
            self._escolher(1, teclas_p1[evento.key])
            return

        if self.modo == "2p":
            teclas_p2 = {
                pygame.K_j: 0, pygame.K_k: 1, pygame.K_l: 2,
                pygame.K_LEFT: 0, pygame.K_DOWN: 1, pygame.K_RIGHT: 2,
            }
            if evento.key in teclas_p2:
                self._escolher(2, teclas_p2[evento.key])

    # -- logica -----------------------------------------------------------
    def atualizar(self, dt):
        self.tempo += dt

        if self.fase == "contagem" and self.tempo >= TEMPO_PALAVRA * 3:
            self._revelar()
        elif self.fase == "revelacao" and self.tempo >= TEMPO_REVELACAO:
            if max(self.rodadas1, self.rodadas2) >= self.necessarias:
                self._finalizar()
            else:
                self._proxima_rodada()

    # -- desenho ----------------------------------------------------------
    def desenhar(self, tela):
        pixel.fundo_arcade(tela, self.tempo)
        self._hud(tela)
        self._lutadores(tela)
        self._centro(tela)
        self._cartas(tela)
        self._rodape(tela)

        if self.fase == "revelacao" and self.tempo < 0.12:
            flash = pygame.Surface(
                (LARGURA_INTERNA, ALTURA_INTERNA), pygame.SRCALPHA
            )
            forca = int(120 * (1 - self.tempo / 0.12))
            flash.fill((255, 255, 255, forca))
            tela.blit(flash, (0, 0))

    def _hud(self, tela):
        pixel.texto(tela, self.nome1, 8, CIANO, (12, 5))
        pixel.pips(tela, 12, 19, self.necessarias, self.rodadas1, CIANO)

        pixel.texto(
            tela, self.nome2, 8, MAGENTA,
            (LARGURA_INTERNA - 12, 5), alinhamento="direita",
        )
        pixel.pips(
            tela, LARGURA_INTERNA - 12, 19,
            self.necessarias, self.rodadas2, MAGENTA, direita=True,
        )

        pixel.texto(
            tela, f"MELHOR DE {self.melhor_de}", 8, BRANCO,
            (LARGURA_INTERNA // 2, 5), alinhamento="centro",
        )
        pixel.texto(
            tela, f"RODADA {self.numero_rodada}", 8, CINZA,
            (LARGURA_INTERNA // 2, 19), alinhamento="centro",
        )
        pygame.draw.line(tela, (52, 32, 92), (0, 34), (LARGURA_INTERNA, 34))

    def _lutadores(self, tela):
        esquerda = pygame.Rect(10, 42, 86, 130)
        direita = pygame.Rect(384, 42, 86, 130)

        pixel.painel(tela, esquerda, borda=CIANO, fundo=(14, 8, 28), brilho=True)
        pixel.painel(tela, direita, borda=MAGENTA, fundo=(14, 8, 28), brilho=True)

        personagens.desenhar(
            tela, "neon", (esquerda.centerx, esquerda.bottom - 4),
            escala=2, tempo=self.tempo,
        )
        personagens.desenhar(
            tela, "glitch", (direita.centerx, direita.bottom - 4),
            escala=2, tempo=self.tempo + 0.4,
        )

    def _centro(self, tela):
        if self.fase == "escolha":
            self._centro_escolha(tela)
        elif self.fase == "contagem":
            self._centro_contagem(tela)
        else:
            self._centro_revelacao(tela)

    def _centro_escolha(self, tela):
        pixel.texto(
            tela, "ESCOLHA SUA JOGADA", 8, CINZA,
            (LARGURA_INTERNA // 2, 54), alinhamento="centro",
        )

        pixel.brilho_circulo(tela, MAGENTA, (LARGURA_INTERNA // 2, 112), 46)
        pixel.texto(
            tela, "VS", 24, AMARELO,
            (LARGURA_INTERNA // 2, 112), alinhamento="centro", sombra=True,
        )

        if self.modo == "1p":
            nome_dificuldade = DIFICULDADES[self.dificuldade][0]
            pixel.texto(
                tela, f"MÁQUINA: {nome_dificuldade}", 8, CINZA,
                (LARGURA_INTERNA // 2, 150), alinhamento="centro",
            )
        else:
            cor1 = CIANO if self.escolha1 else CINZA
            cor2 = MAGENTA if self.escolha2 else CINZA
            texto1 = "P1 PRONTO" if self.escolha1 else "P1 ..."
            texto2 = "P2 PRONTO" if self.escolha2 else "P2 ..."
            pixel.texto(tela, texto1, 8, cor1, (150, 150), alinhamento="centro")
            pixel.texto(tela, texto2, 8, cor2, (330, 150), alinhamento="centro")

    def _centro_contagem(self, tela):
        indice = min(2, int(self.tempo / TEMPO_PALAVRA))
        palavra = PALAVRAS[indice]

        pixel.brilho_circulo(tela, AMARELO, (LARGURA_INTERNA // 2, 108), 60)
        pixel.texto(
            tela, palavra, 24, AMARELO,
            (LARGURA_INTERNA // 2, 108), alinhamento="centro", sombra=True,
        )

        oscilacao = int(math.sin(self.tempo * 22) * 3)
        pixel.desenhar_matriz(
            tela, SPRITES_MAO["pedra"], PALETAS_MAO["p1"],
            (200, 158 + oscilacao), escala=2,
        )
        pixel.desenhar_matriz(
            tela, SPRITES_MAO["pedra"], PALETAS_MAO["p2"],
            (280, 158 - oscilacao), escala=2, espelhado=True,
        )

    def _centro_revelacao(self, tela):
        deslocamento = -int(max(0.0, 1 - self.tempo / 0.14) * 22)

        jogada1 = self.escolha1
        jogada2 = self.escolha2

        pixel.brilho_circulo(tela, CIANO, (196, 148), 46, forca=30)
        pixel.brilho_circulo(tela, MAGENTA, (284, 148), 46, forca=30)

        pixel.desenhar_matriz(
            tela, SPRITES_MAO[jogada1], PALETAS_MAO["p1"],
            (196, 148 + deslocamento), escala=3,
        )
        pixel.desenhar_matriz(
            tela, SPRITES_MAO[jogada2], PALETAS_MAO["p2"],
            (284, 148 + deslocamento), escala=3, espelhado=True,
        )

        if self.resultado == 0:
            pixel.texto(
                tela, "EMPATE!", 16, AMARELO,
                (LARGURA_INTERNA // 2, 62), alinhamento="centro", sombra=True,
            )
            pixel.texto(
                tela, "RODADA REPETIDA", 8, CINZA,
                (LARGURA_INTERNA // 2, 84), alinhamento="centro",
            )
            return

        venceu1 = self.resultado == 1
        nome = self.nome1 if venceu1 else self.nome2
        cor = CIANO if venceu1 else MAGENTA
        jogada_vencedora = jogada1 if venceu1 else jogada2

        pixel.texto(
            tela, f"{nome} MARCA!", 16, cor,
            (LARGURA_INTERNA // 2, 60), alinhamento="centro", sombra=True,
        )
        pixel.texto(
            tela, FRASES[jogada_vencedora], 8, CINZA,
            (LARGURA_INTERNA // 2, 82), alinhamento="centro",
        )
        pixel.texto(
            tela, "+100 PONTOS", 8, AMARELO,
            (LARGURA_INTERNA // 2, 98), alinhamento="centro",
        )

    def _cartas(self, tela):
        ativo_agora = self.fase == "escolha"

        for indice, carta in enumerate(self.cartas):
            hover = ativo_agora and self.modo == "1p" and self.hover == indice
            fundo = (36, 22, 66) if hover else (14, 8, 28)
            borda = AMARELO if hover else (52, 32, 92)
            if not ativo_agora:
                fundo = (10, 6, 20)

            pygame.draw.rect(tela, fundo, carta)
            pygame.draw.rect(tela, borda, carta, 1)

            chave = CHAVES[indice]
            pixel.desenhar_matriz(
                tela, SPRITES_MAO[chave], PALETAS_MAO["p1"],
                (carta.centerx, carta.y + 24), escala=2,
            )
            cor_nome = BRANCO if ativo_agora else CINZA
            pixel.texto(
                tela, NOMES[chave], 8, cor_nome,
                (carta.centerx, carta.y + 44), alinhamento="centro",
            )

    def _rodape(self, tela):
        if self.fase == "escolha":
            if self.modo == "1p":
                dica = "A S D  OU CLIQUE NUMA CARTA"
            else:
                dica = "P1: A S D      P2: J K L"
            cor = CINZA
        else:
            dica = "AGUARDE..."
            cor = (110, 100, 130)

        pixel.texto(
            tela, dica, 8, cor,
            (LARGURA_INTERNA // 2, ALTURA_INTERNA - 12),
            alinhamento="centro",
        )
