"""Motor visual: fonte pixel, texto, paineis, sprites e cenario neon.

O jogo inteiro e desenhado numa tela interna pequena (480x270) e depois
ampliado com escala inteira, o que da o aspecto de pixel art de verdade.
"""

import math
import os
import random

import pygame

from config import (
    ALTURA_INTERNA,
    AMARELO,
    BRANCO,
    CIANO_ESCURO,
    CINZA,
    GRADE,
    LARGURA_INTERNA,
    MAGENTA,
    MAGENTA_ESCURO,
    PRETO,
    ROXO_CLARO,
    ROXO_ESCURO,
    ROXO_FUNDO,
    ROXO_PAINEL,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CAMINHO_FONTE = os.path.join(BASE_DIR, "assets", "fonte.ttf")

HORIZONTE = 150

_cache_fontes = {}
_cache_matrizes = {}
_cache_overlay = None
_estrelas = None


# ---------------------------------------------------------------------------
# Cores
# ---------------------------------------------------------------------------
def misturar(cor_a, cor_b, proporcao):
    """Mistura duas tuplas RGB. proporcao 0 = cor_a, 1 = cor_b."""
    proporcao = max(0.0, min(1.0, proporcao))
    return tuple(
        int(canal_a + (canal_b - canal_a) * proporcao)
        for canal_a, canal_b in zip(cor_a, cor_b)
    )


# ---------------------------------------------------------------------------
# Fonte e texto
# ---------------------------------------------------------------------------
def fonte(tamanho):
    """Carrega (e guarda em cache) a fonte pixel do projeto."""
    if tamanho not in _cache_fontes:
        if os.path.exists(CAMINHO_FONTE):
            _cache_fontes[tamanho] = pygame.font.Font(CAMINHO_FONTE, tamanho)
        else:
            # reserva: se a fonte nao existir, usa uma do sistema parecida
            _cache_fontes[tamanho] = pygame.font.SysFont(
                "consolas,couriernew,monospace", tamanho, bold=True
            )
    return _cache_fontes[tamanho]


def medir(conteudo, tamanho):
    """Devolve (largura, altura) que o texto ocupa."""
    return fonte(tamanho).size(conteudo)


def texto(tela, conteudo, tamanho, cor, pos, alinhamento="esquerda", sombra=False):
    """Desenha uma linha de texto pixelada e devolve o retangulo ocupado."""
    superficie = fonte(tamanho).render(conteudo, False, cor)
    retangulo = superficie.get_rect()

    if alinhamento == "centro":
        retangulo.center = pos
    elif alinhamento == "direita":
        retangulo.topright = pos
    else:
        retangulo.topleft = pos

    if sombra:
        escura = fonte(tamanho).render(conteudo, False, PRETO)
        tela.blit(escura, (retangulo.x + 1, retangulo.y + 1))

    tela.blit(superficie, retangulo)
    return retangulo


def quebrar_texto(conteudo, tamanho, largura_max):
    """Divide o texto em linhas que cabem na largura informada."""
    linhas = []
    for paragrafo in conteudo.split("\n"):
        atual = ""
        for palavra in paragrafo.split(" "):
            tentativa = (atual + " " + palavra).strip()
            if medir(tentativa, tamanho)[0] <= largura_max:
                atual = tentativa
            else:
                if atual:
                    linhas.append(atual)
                atual = palavra
        linhas.append(atual)
    return linhas


def paragrafo(tela, conteudo, tamanho, cor, pos, largura_max, altura_linha=None):
    """Desenha texto com quebra de linha. Devolve o Y da proxima linha livre."""
    x, y = pos
    if altura_linha is None:
        altura_linha = tamanho + 4
    for linha in quebrar_texto(conteudo, tamanho, largura_max):
        texto(tela, linha, tamanho, cor, (x, y))
        y += altura_linha
    return y


# ---------------------------------------------------------------------------
# Paineis, brilhos e botoes
# ---------------------------------------------------------------------------
def brilho_circulo(tela, cor, centro, raio, forca=36, camadas=6):
    """Halo suave em volta de um ponto (usado nos titulos e nas maos)."""
    raio = max(2, int(raio))
    camada = pygame.Surface((raio * 2, raio * 2), pygame.SRCALPHA)
    for indice in range(camadas, 0, -1):
        atual = int(raio * indice / camadas)
        alpha = int(forca * (1 - indice / (camadas + 1)))
        pygame.draw.circle(camada, (*cor, alpha), (raio, raio), atual)
    tela.blit(camada, (centro[0] - raio, centro[1] - raio))


def aura_retangulo(tela, cor, retangulo, alcance=4, forca=30):
    """Contorno luminoso em volta de um retangulo."""
    retangulo = pygame.Rect(retangulo)
    superficie = pygame.Surface(
        (retangulo.width + alcance * 2, retangulo.height + alcance * 2),
        pygame.SRCALPHA,
    )
    for indice in range(alcance, 0, -1):
        alpha = int(forca * (1 - indice / (alcance + 1)))
        pygame.draw.rect(
            superficie,
            (*cor, alpha),
            (alcance - indice, alcance - indice,
             retangulo.width + indice * 2, retangulo.height + indice * 2),
            1,
        )
    tela.blit(superficie, (retangulo.x - alcance, retangulo.y - alcance))


def painel(tela, retangulo, borda=ROXO_CLARO, fundo=ROXO_PAINEL, brilho=False):
    """Caixa escura com borda de 1 pixel e brilho opcional."""
    retangulo = pygame.Rect(retangulo)
    pygame.draw.rect(tela, fundo, retangulo)
    pygame.draw.rect(tela, borda, retangulo, 1)
    if brilho:
        aura_retangulo(tela, borda, retangulo, alcance=3, forca=26)


class Botao:
    """Botao com estado normal e selecionado, para teclado e mouse."""

    def __init__(self, retangulo, rotulo, acao, cor=None, tamanho=8):
        self.rect = pygame.Rect(retangulo)
        self.rotulo = rotulo
        self.acao = acao
        self.cor = cor if cor is not None else (72, 240, 255)
        self.tamanho = tamanho

    def contem(self, posicao):
        return self.rect.collidepoint(posicao)

    def desenhar(self, tela, selecionado=False):
        fundo = ROXO_CLARO if selecionado else ROXO_PAINEL
        pygame.draw.rect(tela, fundo, self.rect)
        borda = self.cor if selecionado else (48, 30, 84)
        pygame.draw.rect(tela, borda, self.rect, 1)
        if selecionado:
            pygame.draw.line(
                tela, self.cor, (self.rect.left + 2, self.rect.top + 1),
                (self.rect.left + 6, self.rect.top + 1)
            )
            pygame.draw.line(
                tela, self.cor, (self.rect.left + 1, self.rect.top + 2),
                (self.rect.left + 1, self.rect.top + 6)
            )
        texto(
            tela, self.rotulo, self.tamanho, BRANCO,
            self.rect.center, alinhamento="centro"
        )


# ---------------------------------------------------------------------------
# Sprites feitos de matrizes de caracteres
# ---------------------------------------------------------------------------
def superficie_matriz(matriz, paleta):
    """Transforma uma lista de linhas em uma Surface com pixels coloridos."""
    chave = (tuple(matriz), tuple(sorted(paleta.items())))
    if chave in _cache_matrizes:
        return _cache_matrizes[chave]

    largura = max(len(linha) for linha in matriz)
    altura = len(matriz)
    superficie = pygame.Surface((largura, altura), pygame.SRCALPHA)

    for y, linha in enumerate(matriz):
        for x, simbolo in enumerate(linha):
            cor = paleta.get(simbolo)
            if cor is not None:
                superficie.set_at((x, y), cor)

    _cache_matrizes[chave] = superficie
    return superficie


def desenhar_matriz(tela, matriz, paleta, centro, escala=1, espelhado=False):
    """Desenha um sprite de matriz no centro informado."""
    superficie = superficie_matriz(matriz, paleta)
    if escala != 1:
        superficie = pygame.transform.scale(
            superficie,
            (superficie.get_width() * escala, superficie.get_height() * escala),
        )
    if espelhado:
        superficie = pygame.transform.flip(superficie, True, False)
    retangulo = superficie.get_rect(center=centro)
    tela.blit(superficie, retangulo)
    return retangulo


# ---------------------------------------------------------------------------
# Cenario synthwave
# ---------------------------------------------------------------------------
def _lista_estrelas():
    global _estrelas
    if _estrelas is None:
        gerador = random.Random(21)
        _estrelas = [
            (
                gerador.randrange(0, LARGURA_INTERNA),
                gerador.randrange(4, HORIZONTE - 36),
                gerador.choice((1, 1, 2)),
                gerador.random() * 6.0,
            )
            for _ in range(70)
        ]
    return _estrelas


def _cor_ceu(y):
    proporcao = max(0.0, min(1.0, y / HORIZONTE))
    return (
        int(10 + 48 * proporcao),
        int(6 + 10 * proporcao),
        int(28 + 58 * proporcao),
    )


def _ceu(tela, tempo):
    for y in range(HORIZONTE):
        pygame.draw.line(
            tela, _cor_ceu(y), (0, y), (LARGURA_INTERNA, y)
        )

    for x, y, tamanho, fase in _lista_estrelas():
        brilho = 0.55 + 0.45 * math.sin(tempo * 1.8 + fase)
        cor = misturar((70, 60, 110), BRANCO, brilho)
        tela.set_at((x, y), cor)
        if tamanho > 1:
            tela.set_at((x + 1, y), cor)


def _sol(tela):
    centro_x, centro_y, raio = 372, 74, 33

    # disco em faixas, de magenta no topo a amarelo na base
    for deslocamento in range(-raio, raio + 1):
        meia = int(math.sqrt(max(0, raio * raio - deslocamento * deslocamento)))
        proporcao = (deslocamento + raio) / (raio * 2)
        cor = misturar(MAGENTA, AMARELO, proporcao)
        pygame.draw.line(
            tela, cor,
            (centro_x - meia, centro_y + deslocamento),
            (centro_x + meia, centro_y + deslocamento),
        )

    # cortes horizontais conferem o visual synthwave
    for deslocamento in range(4, raio + 1, 7):
        y = centro_y + deslocamento
        meia = int(math.sqrt(max(0, raio * raio - deslocamento * deslocamento)))
        pygame.draw.rect(
            tela, _cor_ceu(y), (centro_x - meia - 1, y, meia * 2 + 2, 2)
        )


def _montanhas(tela):
    pygame.draw.polygon(
        tela, (26, 14, 48),
        [(0, HORIZONTE), (70, 104), (128, 138), (200, 96),
         (268, HORIZONTE)],
    )
    pygame.draw.polygon(
        tela, (32, 18, 58),
        [(148, HORIZONTE), (214, 116), (262, 142), (312, 108),
         (372, HORIZONTE)],
    )
    pygame.draw.polygon(
        tela, (24, 12, 44),
        [(330, HORIZONTE), (400, 124), (444, 140), (480, 118),
         (480, HORIZONTE)],
    )


def _chao(tela):
    """Preenche a area abaixo do horizonte com um degrade escuro."""
    chao = ALTURA_INTERNA - HORIZONTE
    for indice in range(chao):
        y = HORIZONTE + indice
        cor = misturar(ROXO_FUNDO, PRETO, (indice / chao) * 0.9)
        pygame.draw.line(tela, cor, (0, y), (LARGURA_INTERNA, y))


def _grade(tela, tempo):
    chao = ALTURA_INTERNA - HORIZONTE
    deslocamento = (tempo * 0.35) % 1.0

    # linhas horizontais com espacamento em perspectiva
    for indice in range(1, 15):
        fracao = ((indice + deslocamento) / 15.0) ** 2.3
        y = HORIZONTE + int(chao * fracao)
        if y <= ALTURA_INTERNA:
            cor = misturar(GRADE, MAGENTA_ESCURO, fracao * 0.55)
            pygame.draw.line(tela, cor, (0, y), (LARGURA_INTERNA, y))

    # linhas verticais convergindo para o ponto de fuga
    for indice in range(-16, 17):
        topo_x = 240 + indice * 9
        base_x = 240 + indice * 46
        if -60 <= base_x <= LARGURA_INTERNA + 60:
            cor = misturar(GRADE, CIANO_ESCURO, abs(indice) / 22)
            pygame.draw.line(
                tela, cor,
                (topo_x, HORIZONTE),
                (base_x, ALTURA_INTERNA),
            )


def fundo_arcade(tela, tempo=0.0):
    """Ceu, sol, montanhas e grade em perspectiva (desenhados por codigo)."""
    _ceu(tela, tempo)
    _sol(tela)
    _montanhas(tela)

    # brilho do horizonte
    for indice in range(4):
        cor = misturar(ROXO_FUNDO, MAGENTA, 0.35 - indice * 0.08)
        pygame.draw.line(
            tela, cor, (0, HORIZONTE - indice), (LARGURA_INTERNA, HORIZONTE - indice)
        )
    pygame.draw.line(tela, MAGENTA, (0, HORIZONTE), (LARGURA_INTERNA, HORIZONTE))

    _chao(tela)
    _grade(tela, tempo)


# ---------------------------------------------------------------------------
# Filtro de CRT (scanlines + vinheta)
# ---------------------------------------------------------------------------
def overlay_crt():
    """Camada fixa com scanlines e cantos escurecidos."""
    global _cache_overlay
    if _cache_overlay is not None:
        return _cache_overlay

    camada = pygame.Surface((LARGURA_INTERNA, ALTURA_INTERNA), pygame.SRCALPHA)
    for y in range(0, ALTURA_INTERNA, 2):
        pygame.draw.line(
            camada, (0, 0, 0, 24),
            (0, y), (LARGURA_INTERNA, y),
        )

    for indice in range(26):
        alpha = 2 + int(indice * 0.55)
        pygame.draw.rect(
            camada, (0, 0, 0, alpha),
            (indice, indice,
             LARGURA_INTERNA - indice * 2, ALTURA_INTERNA - indice * 2),
            1,
        )

    _cache_overlay = camada
    return camada


# ---------------------------------------------------------------------------
# Utilidades de layout
# ---------------------------------------------------------------------------
def barra_progresso(tela, retangulo, proporcao, cor, fundo=ROXO_ESCURO):
    """Barra simples usada no placar e na contagem."""
    retangulo = pygame.Rect(retangulo)
    pygame.draw.rect(tela, fundo, retangulo)
    largura = int(retangulo.width * max(0.0, min(1.0, proporcao)))
    if largura > 0:
        pygame.draw.rect(tela, cor, (retangulo.x, retangulo.y, largura, retangulo.height))


def pips(tela, x, y, total, preenchidos, cor, direita=False):
    """Desenha os pontinhos de vitoria (placar) de um jogador."""
    largura = total * 7 - 3
    if direita:
        x -= largura
    for indice in range(total):
        retangulo = pygame.Rect(x + indice * 7, y, 4, 4)
        if indice < preenchidos:
            pygame.draw.rect(tela, cor, retangulo)
        else:
            pygame.draw.rect(tela, CINZA, retangulo, 1)


def brilho_linha(tela, cor, inicio, fim, forca=40):
    """Linha com halo, usada para separar o HUD."""
    pygame.draw.line(tela, cor, inicio, fim)
    for deslocamento, alpha in ((1, 40), (2, 22), (3, 10)):
        pygame.draw.line(
            tela, (*cor, alpha),
            (inicio[0], inicio[1] + deslocamento),
            (fim[0], fim[1] + deslocamento),
        )
