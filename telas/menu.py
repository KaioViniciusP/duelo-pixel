"""Tela 1 - Menu principal."""

import pygame

from config import (
    ALTURA_INTERNA,
    BRANCO,
    CIANO,
    CINZA,
    LARGURA_INTERNA,
    MAGENTA,
)
import personagens
import pixel

ITENS = [
    ("1 JOGADOR", "1p"),
    ("2 JOGADORES", "2p"),
    ("INSTRUÇÕES", "instrucoes"),
    ("HISTÓRICO", "historico"),
    ("SAIR", "sair"),
]


class TelaMenu:
    def __init__(self, jogo):
        self.jogo = jogo
        self.tempo = 0.0
        self.selecionado = 0

        largura, altura = 168, 20
        self.botoes = []
        for indice, (rotulo, acao) in enumerate(ITENS):
            x = (LARGURA_INTERNA - largura) // 2
            y = 118 + indice * 24
            cor = MAGENTA if acao == "sair" else CIANO
            self.botoes.append(
                pixel.Botao((x, y, largura, altura), rotulo, acao, cor=cor)
            )

    # -- entrada ----------------------------------------------------------
    def evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_UP, pygame.K_w):
                self.selecionado = (self.selecionado - 1) % len(self.botoes)
            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                self.selecionado = (self.selecionado + 1) % len(self.botoes)
            elif evento.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
                self._executar(self.botoes[self.selecionado].acao)
            elif evento.key == pygame.K_ESCAPE:
                self.jogo.rodando = False

        elif evento.type == pygame.MOUSEMOTION:
            posicao = self.jogo.converter_pos(evento.pos)
            for indice, botao in enumerate(self.botoes):
                if botao.contem(posicao):
                    self.selecionado = indice

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            posicao = self.jogo.converter_pos(evento.pos)
            for botao in self.botoes:
                if botao.contem(posicao):
                    self.selecionado = self.botoes.index(botao)
                    self._executar(botao.acao)

    def _executar(self, acao):
        if acao in ("1p", "2p"):
            self.jogo.config_prep["modo"] = acao
            self.jogo.ir_para("preparacao", modo=acao)
        elif acao == "instrucoes":
            self.jogo.ir_para("instrucoes", origem="menu")
        elif acao == "historico":
            self.jogo.ir_para("historico")
        else:
            self.jogo.rodando = False

    def atualizar(self, dt):
        self.tempo += dt

    # -- desenho ----------------------------------------------------------
    def desenhar(self, tela):
        pixel.fundo_arcade(tela, self.tempo)

        # halo dos titulos
        pixel.brilho_circulo(tela, MAGENTA, (LARGURA_INTERNA // 2, 52), 120, forca=26)
        pixel.brilho_circulo(tela, CIANO, (LARGURA_INTERNA // 2, 34), 70, forca=18)

        pixel.texto(
            tela, "DUELO", 24, BRANCO,
            (LARGURA_INTERNA // 2, 34), alinhamento="centro", sombra=True,
        )
        pixel.texto(
            tela, "PIXEL", 24, MAGENTA,
            (LARGURA_INTERNA // 2, 66), alinhamento="centro", sombra=True,
        )
        pixel.texto(
            tela, "PEDRA - PAPEL - TESOURA", 8, CINZA,
            (LARGURA_INTERNA // 2, 96), alinhamento="centro",
        )

        # lutadores nas laterais
        personagens.desenhar(tela, "neon", (56, 252), escala=2, tempo=self.tempo)
        personagens.desenhar(tela, "glitch", (424, 252), escala=2, tempo=self.tempo)

        for indice, botao in enumerate(self.botoes):
            botao.desenhar(tela, indice == self.selecionado)

        pixel.texto(
            tela, "SETAS + ENTER  OU  MOUSE", 8, CINZA,
            (LARGURA_INTERNA // 2, ALTURA_INTERNA - 14),
            alinhamento="centro",
        )
