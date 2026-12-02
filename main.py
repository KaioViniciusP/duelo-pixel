"""DUELO PIXEL - Pedra, Papel, Tesoura.

Projeto pratico de Programacao em Python.
Execute com:  python main.py
"""

import random

import pygame

from config import ALTURA_INTERNA, FPS, LARGURA_INTERNA, PRETO
import pixel
from telas.fim import TelaFim
from telas.historico import TelaHistorico
from telas.instrucoes import TelaInstrucoes
from telas.menu import TelaMenu
from telas.partida import TelaPartida
from telas.preparacao import TelaPreparacao


class Jogo:
    """Guarda o estado global e troca as telas (maquina de estados)."""

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("DUELO PIXEL - Pedra, Papel, Tesoura")

        # escala inteira: 3x em monitores grandes, 2x nos menores
        info = pygame.display.Info()
        if info.current_w >= 1460 and info.current_h >= 830:
            self.escala = 3
        else:
            self.escala = 2

        self.tela = pygame.display.set_mode(
            (LARGURA_INTERNA * self.escala, ALTURA_INTERNA * self.escala)
        )
        self.interna = pygame.Surface((LARGURA_INTERNA, ALTURA_INTERNA))
        self.clock = pygame.time.Clock()
        self.rodando = True
        self.tremor = 0.0

        # valores lembrados entre partidas (tela de preparacao)
        self.config_prep = {
            "modo": "1p",
            "nome1": "JOGADOR",
            "nome2": "JOGADOR 2",
            "dificuldade": "medio",
            "melhor_de": 3,
        }

        self.ultima_partida = None
        self.tela_atual = None
        self.ir_para("menu")

    # -- navegacao --------------------------------------------------------
    def ir_para(self, nome, **dados):
        if nome == "menu":
            tela = TelaMenu(self)
        elif nome == "preparacao":
            tela = TelaPreparacao(self, dados.get("modo", "1p"))
        elif nome == "partida":
            tela = TelaPartida(self, dados)
        elif nome == "instrucoes":
            tela = TelaInstrucoes(self, origem=dados.get("origem", "menu"))
        elif nome == "historico":
            tela = TelaHistorico(self)
        elif nome == "fim":
            tela = TelaFim(self, dados)
        else:
            raise ValueError(f"Tela desconhecida: {nome}")

        self.tela_atual = tela
        self.tremor = 0.0

    def iniciar_partida(self, modo, nome1, nome2, dificuldade, melhor_de):
        """Chamado pela tela de preparacao."""
        self.ir_para(
            "partida",
            modo=modo,
            nome1=nome1,
            nome2=nome2,
            dificuldade=dificuldade,
            melhor_de=melhor_de,
        )

    def finalizar_partida(self, dados):
        """Chamado pela arena quando alguem vence a partida."""
        self.ultima_partida = dados
        self.ir_para("fim", **dados)

    # -- utilidades -------------------------------------------------------
    def converter_pos(self, posicao):
        """Converte coordenadas da janela para a tela interna."""
        x, y = posicao
        return (x // self.escala, y // self.escala)

    def mouse_interna(self):
        return self.converter_pos(pygame.mouse.get_pos())

    # -- loop principal ---------------------------------------------------
    def executar(self):
        while self.rodando:
            # limitar o dt evita que uma travada teleporte as animacoes
            dt = min(self.clock.tick(FPS) / 1000.0, 0.05)

            if self.tremor > 0:
                self.tremor = max(0.0, self.tremor - dt)

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.rodando = False
                else:
                    self.tela_atual.evento(evento)

            if not self.rodando:
                break

            self.tela_atual.atualizar(dt)
            self.desenhar_quadro()

        pygame.quit()

    def desenhar_quadro(self):
        """Desenha na tela interna, aplica o filtro de CRT e amplia."""
        self.interna.fill(PRETO)
        self.tela_atual.desenhar(self.interna)
        self.interna.blit(pixel.overlay_crt(), (0, 0))

        imagem = pygame.transform.scale(
            self.interna,
            (LARGURA_INTERNA * self.escala, ALTURA_INTERNA * self.escala),
        )

        self.tela.fill(PRETO)
        deslocamento = (0, 0)
        if self.tremor > 0:
            forca = int(3 * self.escala)
            deslocamento = (
                random.randint(-forca, forca),
                random.randint(-forca, forca),
            )
        self.tela.blit(imagem, deslocamento)
        pygame.display.flip()


def main():
    Jogo().executar()


if __name__ == "__main__":
    main()
