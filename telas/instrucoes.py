"""Tela 4 - Instruções e regras."""

import pygame

from config import (
    ALTURA_INTERNA,
    AMARELO,
    BRANCO,
    CIANO,
    CINZA,
    LARGURA_INTERNA,
    MAGENTA,
)
import pixel


class TelaInstrucoes:
    def __init__(self, jogo, origem="menu"):
        self.jogo = jogo
        self.origem = origem
        self.tempo = 0.0
        self.botao_voltar = pixel.Botao(
            (366, 234, 84, 18), "VOLTAR", "voltar", cor=CIANO
        )

    # -- entrada ----------------------------------------------------------
    def evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key in (
                pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_BACKSPACE,
                pygame.K_KP_ENTER,
            ):
                self.jogo.ir_para(self.origem)
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.botao_voltar.contem(self.jogo.converter_pos(evento.pos)):
                self.jogo.ir_para(self.origem)

    def atualizar(self, dt):
        self.tempo += dt

    # -- desenho ----------------------------------------------------------
    def _secao(self, tela, titulo, corpo, x, y, cor=AMARELO):
        pixel.texto(tela, titulo, 8, cor, (x, y))
        y += 10
        y = pixel.paragrafo(
            tela, corpo, 8, BRANCO, (x, y), 204, altura_linha=9
        )
        return y + 4

    def desenhar(self, tela):
        pixel.fundo_arcade(tela, self.tempo)
        pixel.painel(tela, (12, 8, 456, 248), borda=MAGENTA, brilho=True)

        pixel.texto(
            tela, "COMO JOGAR", 16, BRANCO,
            (LARGURA_INTERNA // 2, 28), alinhamento="centro", sombra=True,
        )
        pixel.texto(
            tela, "PEDRA - PAPEL - TESOURA", 8, CINZA,
            (LARGURA_INTERNA // 2, 46), alinhamento="centro",
        )

        esquerda = 32
        direita = 248

        y = 62
        y = self._secao(
            tela, "OBJETIVO",
            "Vença rodadas de pedra, papel e tesoura e faça mais pontos que o rival.",
            esquerda, y,
        )
        y = self._secao(
            tela, "PONTOS",
            "100 por rodada vencida. +300 de bônus para quem vence a partida.",
            esquerda, y,
        )
        y = self._secao(
            tela, "PARTIDA",
            "Melhor de 3 ou melhor de 5. Empate repete a rodada.",
            esquerda, y,
        )
        self._secao(
            tela, "MÁQUINA",
            "Fácil: acaso. Médio: reage à favorita. Difícil: prevê o próximo.",
            esquerda, y,
        )

        y = 62
        y = self._secao(
            tela, "1 JOGADOR",
            "A = pedra, S = papel, D = tesoura. Também pode clicar nas cartas.",
            direita, y, cor=CIANO,
        )
        y = self._secao(
            tela, "2 JOGADORES",
            "P1 usa A S D. P2 usa J K L ou as setas. A escolha fica escondida.",
            direita, y, cor=MAGENTA,
        )
        y = self._secao(
            tela, "HISTÓRICO",
            "Cada partida é gravada em historico.txt e aparece na tela HISTÓRICO.",
            direita, y, cor=CIANO,
        )
        self._secao(
            tela, "NOMES",
            "Letras, números e espaço, até 10 caracteres. Nomes iguais são recusados.",
            direita, y, cor=MAGENTA,
        )

        self.botao_voltar.desenhar(tela, True)
        pixel.texto(
            tela, "ESC OU ENTER PARA VOLTAR", 8, CINZA,
            (24, 238),
        )
