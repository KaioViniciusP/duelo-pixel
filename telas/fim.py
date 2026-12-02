"""Tela 6 - Fim de partida, com placar, pontos e confete."""

import random

import pygame

from config import (
    ALTURA_INTERNA,
    AMARELO,
    BRANCO,
    CIANO,
    CINZA,
    LARGURA_INTERNA,
    MAGENTA,
    VERMELHO,
)
import pixel

CORES_CONFETE = [CIANO, MAGENTA, AMARELO, BRANCO]


class TelaFim:
    def __init__(self, jogo, dados):
        self.jogo = jogo
        self.dados = dados
        self.tempo = 0.0
        self.selecionado = 0

        self.vencedor1 = dados.get("vencedor1", True)
        self.nome1 = dados.get("nome1", "JOGADOR")
        self.nome2 = dados.get("nome2", "GLITCH")
        self.rodadas1 = dados.get("rodadas1", 0)
        self.rodadas2 = dados.get("rodadas2", 0)
        self.pontos1 = dados.get("pontos1", 0)
        self.pontos2 = dados.get("pontos2", 0)
        self.salvou = dados.get("salvou", True)

        self.botoes = [
            pixel.Botao((134, 196, 100, 24), "REVANCHE", "revanche", cor=CIANO),
            pixel.Botao((246, 196, 100, 24), "MENU", "menu", cor=MAGENTA),
        ]

        gerador = random.Random()
        self.confetes = [
            {
                "x": gerador.randrange(0, LARGURA_INTERNA),
                "y": gerador.randrange(-ALTURA_INTERNA, 0),
                "velocidade": gerador.uniform(18, 54),
                "deriva": gerador.uniform(-10, 10),
                "cor": gerador.choice(CORES_CONFETE),
                "tamanho": gerador.choice((1, 1, 2)),
            }
            for _ in range(64)
        ]

    # -- entrada ----------------------------------------------------------
    def evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_LEFT, pygame.K_a, pygame.K_RIGHT, pygame.K_d):
                self.selecionado = 1 - self.selecionado
            elif evento.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
                self._executar(self.botoes[self.selecionado].acao)
            elif evento.key == pygame.K_ESCAPE:
                self.jogo.ir_para("menu")

        elif evento.type == pygame.MOUSEMOTION:
            posicao = self.jogo.converter_pos(evento.pos)
            for indice, botao in enumerate(self.botoes):
                if botao.contem(posicao):
                    self.selecionado = indice

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            posicao = self.jogo.converter_pos(evento.pos)
            for botao in self.botoes:
                if botao.contem(posicao):
                    self._executar(botao.acao)

    def _executar(self, acao):
        if acao == "revanche":
            self.jogo.iniciar_partida(
                self.dados.get("modo", "1p"),
                self.nome1,
                self.nome2,
                self.dados.get("dificuldade", "medio"),
                self.dados.get("melhor_de", 3),
            )
        else:
            self.jogo.ir_para("menu")

    def atualizar(self, dt):
        self.tempo += dt
        for confete in self.confetes:
            confete["y"] += confete["velocidade"] * dt
            confete["x"] += confete["deriva"] * dt
            if confete["y"] > ALTURA_INTERNA:
                confete["y"] = -2
                confete["x"] = random.randrange(0, LARGURA_INTERNA)

    # -- desenho ----------------------------------------------------------
    def desenhar(self, tela):
        pixel.fundo_arcade(tela, self.tempo)
        self._confetes(tela)

        nome = self.nome1 if self.vencedor1 else self.nome2
        cor = CIANO if self.vencedor1 else MAGENTA

        pixel.texto(
            tela, "VITÓRIA DE", 8, CINZA,
            (LARGURA_INTERNA // 2, 40), alinhamento="centro",
        )

        pixel.brilho_circulo(
            tela, cor, (LARGURA_INTERNA // 2, 72), 90, forca=28
        )
        pixel.texto(
            tela, nome, 24, cor,
            (LARGURA_INTERNA // 2, 68), alinhamento="centro", sombra=True,
        )

        pixel.texto(
            tela, f"{self.rodadas1}  X  {self.rodadas2}", 32, AMARELO,
            (LARGURA_INTERNA // 2, 112), alinhamento="centro", sombra=True,
        )
        pixel.texto(
            tela, f"{self.pontos1} PTS   X   {self.pontos2} PTS", 8, BRANCO,
            (LARGURA_INTERNA // 2, 146), alinhamento="centro",
        )

        if self.salvou:
            aviso = "PARTIDA SALVA EM HISTORICO.TXT"
            cor_aviso = CIANO
        else:
            aviso = "NAO FOI POSSIVEL SALVAR O HISTORICO"
            cor_aviso = VERMELHO
        pixel.texto(
            tela, aviso, 8, cor_aviso,
            (LARGURA_INTERNA // 2, 168), alinhamento="centro",
        )

        modo = "1 JOGADOR" if self.dados.get("modo") == "1p" else "2 JOGADORES"
        pixel.texto(
            tela, f"{modo}  -  MELHOR DE {self.dados.get('melhor_de', 3)}",
            8, CINZA, (LARGURA_INTERNA // 2, 182), alinhamento="centro",
        )

        for indice, botao in enumerate(self.botoes):
            botao.desenhar(tela, indice == self.selecionado)

        pixel.texto(
            tela, "SETAS + ENTER", 8, CINZA,
            (LARGURA_INTERNA // 2, ALTURA_INTERNA - 12),
            alinhamento="centro",
        )

    def _confetes(self, tela):
        for confete in self.confetes:
            x = int(confete["x"])
            y = int(confete["y"])
            if confete["tamanho"] == 1:
                tela.set_at((x, y), confete["cor"])
            else:
                pygame.draw.rect(tela, confete["cor"], (x, y, 2, 2))
