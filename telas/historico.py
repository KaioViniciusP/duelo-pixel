"""Tela 5 - Histórico e estatísticas lidas de historico.txt."""

import pygame

from arquivo import carregar_historico, estatisticas
from config import (
    ALTURA_INTERNA,
    BRANCO,
    CIANO,
    CINZA,
    LARGURA_INTERNA,
    MAGENTA,
    VERMELHO,
)
import pixel

POR_PAGINA = 6

COLUNAS = [
    ("DATA", 32),
    ("MODO", 108),
    ("DUELO", 146),
    ("PLACAR", 256),
    ("VENCEDOR", 316),
]


class TelaHistorico:
    def __init__(self, jogo):
        self.jogo = jogo
        self.tempo = 0.0

        self.partidas, self.invalidas = carregar_historico()
        self.partidas.reverse()  # mais recentes primeiro
        self.resumo = estatisticas(self.partidas)
        self.pagina = 0

        self.botao_voltar = pixel.Botao(
            (366, 224, 84, 18), "VOLTAR", "voltar", cor=CIANO
        )

    @property
    def total_paginas(self):
        if not self.partidas:
            return 1
        return (len(self.partidas) + POR_PAGINA - 1) // POR_PAGINA

    # -- entrada ----------------------------------------------------------
    def evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key in (
                pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_BACKSPACE,
                pygame.K_KP_ENTER,
            ):
                self.jogo.ir_para("menu")
            elif evento.key in (pygame.K_RIGHT, pygame.K_d):
                self.pagina = min(self.total_paginas - 1, self.pagina + 1)
            elif evento.key in (pygame.K_LEFT, pygame.K_a):
                self.pagina = max(0, self.pagina - 1)

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.botao_voltar.contem(self.jogo.converter_pos(evento.pos)):
                self.jogo.ir_para("menu")

    def atualizar(self, dt):
        self.tempo += dt

    # -- desenho ----------------------------------------------------------
    def desenhar(self, tela):
        pixel.fundo_arcade(tela, self.tempo)
        pixel.painel(tela, (20, 12, 440, 246), borda=MAGENTA, brilho=True)

        pixel.texto(
            tela, "DIÁRIO DE DUELOS", 16, BRANCO,
            (LARGURA_INTERNA // 2, 28), alinhamento="centro", sombra=True,
        )
        pixel.texto(
            tela, f"HISTORICO.TXT  -  PAGINA {self.pagina + 1}/{self.total_paginas}",
            8, CINZA, (LARGURA_INTERNA // 2, 46), alinhamento="centro",
        )

        if not self.partidas:
            self._estado_vazio(tela)
        else:
            self._tabela(tela)

        self._rodape(tela)

    def _estado_vazio(self, tela):
        pixel.texto(
            tela, "NENHUMA PARTIDA REGISTRADA", 8, BRANCO,
            (LARGURA_INTERNA // 2, 120), alinhamento="centro",
        )
        pixel.texto(
            tela, "JOGUE UMA PARTIDA PARA COMECAR", 8, CINZA,
            (LARGURA_INTERNA // 2, 140), alinhamento="centro",
        )

    def _tabela(self, tela):
        for titulo, x in COLUNAS:
            pixel.texto(tela, titulo, 8, CINZA, (x, 60))
        pygame.draw.line(tela, (52, 32, 92), (32, 72), (448, 72))

        inicio = self.pagina * POR_PAGINA
        y = 80
        for partida in self.partidas[inicio:inicio + POR_PAGINA]:
            vencedor = partida["vencedor"]
            cor_nome1 = BRANCO if vencedor == partida["nome1"] else CINZA
            cor_nome2 = BRANCO if vencedor == partida["nome2"] else CINZA

            data = partida["data"]
            curta = data[:6] + data[8:10] if len(data) >= 10 else data
            pixel.texto(tela, curta, 8, CINZA, (32, y))

            cor_modo = CIANO if partida["modo"] == "1P" else MAGENTA
            pixel.texto(tela, partida["modo"], 8, cor_modo, (108, y))

            nome1 = partida["nome1"][:5]
            nome2 = partida["nome2"][:5]
            pixel.texto(tela, nome1, 8, cor_nome1, (146, y))
            largura = pixel.medir(nome1, 8)[0]
            pixel.texto(tela, "X", 8, CINZA, (146 + largura + 6, y))
            pixel.texto(
                tela, nome2, 8, cor_nome2, (146 + largura + 22, y)
            )

            placar = f"{partida['rodadas1']}X{partida['rodadas2']}"
            pixel.texto(tela, placar, 8, BRANCO, (256, y))

            pixel.texto(tela, vencedor[:8], 8, BRANCO, (316, y))

            y += 18

    def _rodape(self, tela):
        resumo = self.resumo
        linha1 = (
            f"PARTIDAS {resumo['total']:02d}  "
            f"1P {resumo['modo_1p']:02d}  "
            f"2P {resumo['modo_2p']:02d}  "
            f"INV {self.invalidas:02d}"
        )
        pixel.texto(tela, linha1, 8, CINZA, (28, 192))

        linha2 = (
            f"VITORIAS P1 {resumo['vitorias1']:02d}  "
            f"P2 {resumo['vitorias2']:02d}  "
            f"RECORDE {resumo['melhor_pontos']} PTS"
        )
        pixel.texto(tela, linha2, 8, CINZA, (28, 208))

        if self.invalidas:
            pixel.texto(
                tela, "LINHAS INVALIDAS IGNORADAS", 8, VERMELHO,
                (28, 238),
            )
        elif self.total_paginas > 1:
            pixel.texto(
                tela, "SETAS TROCAM DE PAGINA", 8, CINZA,
                (28, 238),
            )

        self.botao_voltar.desenhar(tela, True)
