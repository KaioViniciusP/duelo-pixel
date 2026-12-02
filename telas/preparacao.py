"""Tela 2 - Preparacao: nomes, dificuldade e formato da partida."""

import pygame

from config import (
    ALTURA_INTERNA,
    AMARELO,
    BRANCO,
    CIANO,
    CINZA,
    LARGURA_INTERNA,
    MAGENTA,
    NOME_MAX,
    OPCOES_MELHOR_DE,
    TEMPO_AVISO,
    VERMELHO,
)
from dados import DIFICULDADES, ORDEM_DIFICULDADES
import pixel
from regras import validar_nome

NOME_CPU = "GLITCH"


class TelaPreparacao:
    def __init__(self, jogo, modo="1p"):
        self.jogo = jogo
        self.modo = modo
        self.tempo = 0.0

        config = jogo.config_prep
        self.dificuldade = config.get("dificuldade", "medio")
        self.melhor_de = config.get("melhor_de", 3)
        self.nome1 = (config.get("nome1") or "JOGADOR").upper()[:NOME_MAX]
        self.nome2 = (config.get("nome2") or "JOGADOR 2").upper()[:NOME_MAX]

        self.editando = None
        self.aviso = ""
        self.timer_aviso = 0.0

        # campos de texto
        if self.modo == "1p":
            self.campos = [pygame.Rect(150, 80, 180, 20)]
        else:
            self.campos = [
                pygame.Rect(58, 80, 164, 20),
                pygame.Rect(258, 80, 164, 20),
            ]

        # botoes de dificuldade (so contra a maquina)
        self.botoes_dificuldade = []
        for indice, chave in enumerate(ORDEM_DIFICULDADES):
            self.botoes_dificuldade.append(
                pixel.Botao(
                    (94 + indice * 96, 134, 94, 20),
                    DIFICULDADES[chave][0],
                    chave,
                    cor=CIANO,
                )
            )

        y_partida = 176 if self.modo == "1p" else 138
        self.y_rotulo_partida = y_partida - 10
        self.botoes_partida = []
        for indice, valor in enumerate(OPCOES_MELHOR_DE):
            self.botoes_partida.append(
                pixel.Botao(
                    (132 + indice * 116, y_partida, 100, 20),
                    f"MELHOR DE {valor}",
                    valor,
                    cor=MAGENTA,
                )
            )

        self.y_aviso = 206 if self.modo == "1p" else 176
        self.botao_iniciar = pixel.Botao(
            (292, 216, 108, 22), "LUTAR!", "iniciar", cor=AMARELO
        )
        self.botao_voltar = pixel.Botao(
            (80, 216, 108, 22), "VOLTAR", "voltar", cor=CINZA
        )

        self.focos = self._montar_focos()
        self.foco = 0

    # -- focos ------------------------------------------------------------
    def _montar_focos(self):
        """Lista de itens navegaveis com o teclado."""
        focos = [("campo", indice) for indice in range(len(self.campos))]
        if self.modo == "1p":
            focos += [("dificuldade", chave) for chave in ORDEM_DIFICULDADES]
        focos += [("partida", valor) for valor in OPCOES_MELHOR_DE]
        focos += [("iniciar", None), ("voltar", None)]
        return focos

    def _item_foco(self):
        return self.focos[self.foco]

    def _rect_do_foco(self, item):
        tipo, valor = item
        if tipo == "campo":
            return self.campos[valor]
        if tipo == "dificuldade":
            for botao in self.botoes_dificuldade:
                if botao.acao == valor:
                    return botao.rect
        if tipo == "partida":
            for botao in self.botoes_partida:
                if botao.acao == valor:
                    return botao.rect
        if tipo == "iniciar":
            return self.botao_iniciar.rect
        return self.botao_voltar.rect

    # -- nomes ------------------------------------------------------------
    def _nome_atual(self):
        if self.editando == 0:
            return self.nome1
        if self.editando == 1:
            return self.nome2
        return ""

    def _definir_nome(self, texto):
        if self.editando == 0:
            self.nome1 = texto
        elif self.editando == 1:
            self.nome2 = texto

    def _digitar(self, caractere):
        if self.editando is None:
            return
        if not (caractere.isalnum() or caractere == " "):
            self._avisar("USE APENAS LETRAS E NUMEROS")
            return
        atual = self._nome_atual()
        if len(atual) >= NOME_MAX:
            self._avisar(f"MAXIMO DE {NOME_MAX} CARACTERES")
            return
        self._definir_nome((atual + caractere).upper())

    def _apagar(self):
        if self.editando is None:
            return
        self._definir_nome(self._nome_atual()[:-1])

    def _avisar(self, mensagem):
        self.aviso = mensagem
        self.timer_aviso = TEMPO_AVISO

    # -- entrada ----------------------------------------------------------
    def evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            self._evento_tecla(evento)
        elif evento.type == pygame.TEXTINPUT:
            for caractere in evento.text:
                self._digitar(caractere)
        elif evento.type == pygame.MOUSEMOTION:
            self._evento_mouse_movendo(evento)
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            self._evento_clique(evento)

    def _evento_tecla(self, evento):
        if evento.key == pygame.K_ESCAPE:
            if self.editando is not None:
                self.editando = None
            else:
                self.jogo.ir_para("menu")
            return

        if evento.key == pygame.K_TAB:
            if self.editando is None:
                self.editando = 0
            else:
                self.editando = (self.editando + 1) % len(self.campos)
            return

        if self.editando is not None:
            if evento.key == pygame.K_BACKSPACE:
                self._apagar()
            elif evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.editando = None
            return

        if evento.key in (pygame.K_UP, pygame.K_w):
            self.foco = (self.foco - 1) % len(self.focos)
        elif evento.key in (pygame.K_DOWN, pygame.K_s):
            self.foco = (self.foco + 1) % len(self.focos)
        elif evento.key in (pygame.K_LEFT, pygame.K_a):
            self._mudar_opcao(-1)
        elif evento.key in (pygame.K_RIGHT, pygame.K_d):
            self._mudar_opcao(1)
        elif evento.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
            self._ativar_foco()

    def _mudar_opcao(self, direcao):
        tipo, valor = self._item_foco()
        if tipo == "dificuldade":
            ordem = ORDEM_DIFICULDADES
            indice = (ordem.index(valor) + direcao) % len(ordem)
            self.dificuldade = ordem[indice]
        elif tipo == "partida":
            ordem = list(OPCOES_MELHOR_DE)
            indice = (ordem.index(valor) + direcao) % len(ordem)
            self.melhor_de = ordem[indice]

    def _ativar_foco(self):
        tipo, valor = self._item_foco()
        if tipo == "campo":
            self.editando = valor
        elif tipo == "dificuldade":
            self.dificuldade = valor
        elif tipo == "partida":
            self.melhor_de = valor
        elif tipo == "iniciar":
            self._tentar_iniciar()
        else:
            self.jogo.ir_para("menu")

    def _evento_mouse_movendo(self, evento):
        posicao = self.jogo.converter_pos(evento.pos)
        for indice, item in enumerate(self.focos):
            if self._rect_do_foco(item).collidepoint(posicao):
                self.foco = indice
                return

    def _evento_clique(self, evento):
        posicao = self.jogo.converter_pos(evento.pos)

        for indice, campo in enumerate(self.campos):
            if campo.collidepoint(posicao):
                self.editando = indice
                return

        self.editando = None

        for botao in self.botoes_dificuldade:
            if botao.contem(posicao):
                self.dificuldade = botao.acao
                return
        for botao in self.botoes_partida:
            if botao.contem(posicao):
                self.melhor_de = botao.acao
                return
        if self.botao_iniciar.contem(posicao):
            self._tentar_iniciar()
        elif self.botao_voltar.contem(posicao):
            self.jogo.ir_para("menu")

    # -- inicio -----------------------------------------------------------
    def _tentar_iniciar(self):
        self.editando = None
        nome1 = self.nome1.strip().upper()
        nome2 = NOME_CPU if self.modo == "1p" else self.nome2.strip().upper()

        erro = validar_nome(nome1)
        if erro is None and self.modo == "2p":
            erro = validar_nome(nome2, nome1)
        if erro is not None:
            self._avisar(erro)
            return

        self.nome1 = nome1
        if self.modo == "2p":
            self.nome2 = nome2

        self.jogo.config_prep.update(
            {
                "modo": self.modo,
                "nome1": nome1,
                "nome2": self.nome2,
                "dificuldade": self.dificuldade,
                "melhor_de": self.melhor_de,
            }
        )
        self.jogo.iniciar_partida(
            self.modo, nome1, nome2, self.dificuldade, self.melhor_de
        )

    # -- logica -----------------------------------------------------------
    def atualizar(self, dt):
        self.tempo += dt
        if self.timer_aviso > 0:
            self.timer_aviso = max(0.0, self.timer_aviso - dt)

    # -- desenho ----------------------------------------------------------
    def desenhar(self, tela):
        pixel.fundo_arcade(tela, self.tempo)
        pixel.painel(tela, (40, 8, 400, 242), borda=CIANO, brilho=True)

        pixel.texto(
            tela, "PREPARAÇÃO", 16, BRANCO,
            (LARGURA_INTERNA // 2, 26), alinhamento="centro", sombra=True,
        )
        modo = "1 JOGADOR" if self.modo == "1p" else "2 JOGADORES"
        pixel.texto(
            tela, f"MODO: {modo}", 8, MAGENTA,
            (LARGURA_INTERNA // 2, 48), alinhamento="centro",
        )

        self._desenhar_campos(tela)

        if self.modo == "1p":
            pixel.texto(
                tela, f"RIVAL: {NOME_CPU}", 8, CINZA,
                (LARGURA_INTERNA // 2, 108), alinhamento="centro",
            )
            pixel.texto(
                tela, "DIFICULDADE", 8, CINZA,
                (LARGURA_INTERNA // 2, 124), alinhamento="centro",
            )
            for botao in self.botoes_dificuldade:
                selecionado = botao.acao == self.dificuldade
                botao.desenhar(tela, selecionado)
        else:
            pixel.texto(
                tela, "CADA JOGADOR ESCOLHE NA ARENA", 8, CINZA,
                (LARGURA_INTERNA // 2, 108), alinhamento="centro",
            )

        pixel.texto(
            tela, "FORMATO DA PARTIDA", 8, CINZA,
            (LARGURA_INTERNA // 2, self.y_rotulo_partida), alinhamento="centro",
        )
        for botao in self.botoes_partida:
            botao.desenhar(tela, botao.acao == self.melhor_de)

        self.botao_voltar.desenhar(
            tela, self._item_foco() == ("voltar", None)
        )
        self.botao_iniciar.desenhar(
            tela, self._item_foco() == ("iniciar", None)
        )

        if self.timer_aviso > 0 and self.aviso:
            pixel.texto(
                tela, self.aviso, 8, VERMELHO,
                (LARGURA_INTERNA // 2, self.y_aviso),
                alinhamento="centro",
            )
        elif self.editando is not None:
            pixel.texto(
                tela, "ENTER CONFIRMA O NOME", 8, CINZA,
                (LARGURA_INTERNA // 2, self.y_aviso),
                alinhamento="centro",
            )

        pixel.texto(
            tela, "TAB TROCA O CAMPO  -  SETAS MUDAM AS OPCOES", 8, CINZA,
            (LARGURA_INTERNA // 2, ALTURA_INTERNA - 12),
            alinhamento="centro",
        )

    def _desenhar_campos(self, tela):
        if self.modo == "1p":
            rotulos = ["SEU NOME"]
        else:
            rotulos = ["JOGADOR 1", "JOGADOR 2"]

        for indice, campo in enumerate(self.campos):
            ativo = self.editando == indice
            focado = self._item_foco() == ("campo", indice)

            pixel.texto(
                tela, rotulos[indice], 8, CIANO,
                (campo.centerx, campo.top - 10), alinhamento="centro",
            )

            fundo = (40, 24, 70) if ativo else (16, 9, 32)
            pygame.draw.rect(tela, fundo, campo)
            cor_borda = AMARELO if ativo else (CIANO if focado else (48, 30, 84))
            pygame.draw.rect(tela, cor_borda, campo, 1)

            nome = self.nome1 if indice == 0 else self.nome2
            pixel.texto(
                tela, nome, 8, BRANCO,
                (campo.x + 6, campo.centery - 4),
            )

            if ativo and int(self.tempo * 3) % 2 == 0:
                largura = pixel.medir(nome, 8)[0]
                pygame.draw.rect(
                    tela, AMARELO,
                    (campo.x + 7 + largura, campo.centery - 3, 1, 7),
                )
