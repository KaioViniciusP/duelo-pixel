"""Lutadores em pixel art desenhados por codigo (sem imagens externas).

Cada lutador e montado com retangulos pequenos em uma Surface de 40x56,
guardada em cache, e depois ampliada com escala inteira na tela.
"""

import math

import pygame

from config import (
    AMARELO,
    BRANCO,
    CIANO,
    CIANO_ESCURO,
    MAGENTA,
    PRETO,
)

LARGURA = 40
ALTURA = 56

# Cores dos personagens (tuplas RGB)
_PELE = (236, 190, 160)
_PELE_SOMBRA = (190, 140, 116)
_CABELO = MAGENTA
_JAQUETA = CIANO
_JAQUETA_ESCURA = CIANO_ESCURO
_CAMISA = MAGENTA
_CALCA = (42, 32, 84)
_BOTA = AMARELO
_FAIXA = AMARELO

_METAL = (150, 140, 180)
_METAL_ESCURO = (80, 72, 110)
_METAL_CLARO = (214, 208, 234)
_TELA = (12, 10, 24)
_NUCLEO = CIANO

_cache = {}


def _r(superficie, cor, x, y, largura, altura):
    pygame.draw.rect(superficie, cor, (x, y, largura, altura))


def _novo():
    return pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)


def _construir_neon():
    """Campeao do fliperama: jaqueta ciano, cabelo magenta, faixa amarela."""
    s = _novo()

    # pernas e botas
    _r(s, PRETO, 10, 32, 8, 20)
    _r(s, PRETO, 18, 32, 8, 20)
    _r(s, _CALCA, 11, 33, 6, 12)
    _r(s, _CALCA, 19, 33, 6, 12)
    _r(s, PRETO, 9, 45, 10, 8)
    _r(s, PRETO, 19, 45, 10, 8)
    _r(s, _BOTA, 10, 46, 8, 4)
    _r(s, _BOTA, 20, 46, 8, 4)
    _r(s, PRETO, 10, 50, 8, 3)
    _r(s, PRETO, 20, 50, 8, 3)

    # torso
    _r(s, PRETO, 9, 17, 22, 16)
    _r(s, _JAQUETA, 10, 18, 20, 14)
    _r(s, _JAQUETA_ESCURA, 10, 18, 3, 14)
    _r(s, BRANCO, 13, 18, 8, 1)
    _r(s, _CAMISA, 17, 18, 4, 12)
    _r(s, _FAIXA, 10, 30, 20, 2)
    _r(s, PRETO, 19, 30, 2, 2)

    # cabeca
    _r(s, PRETO, 12, 4, 16, 14)
    _r(s, _PELE, 13, 5, 14, 12)
    _r(s, _PELE_SOMBRA, 13, 14, 14, 3)
    _r(s, _PELE, 11, 9, 2, 3)
    _r(s, _PELE, 27, 9, 2, 3)

    # cabelo e faixa
    _r(s, PRETO, 11, 1, 18, 6)
    _r(s, _CABELO, 12, 2, 16, 3)
    _r(s, _CABELO, 12, 5, 3, 2)
    _r(s, _CABELO, 25, 5, 3, 2)
    _r(s, _CABELO, 14, 0, 3, 2)
    _r(s, _CABELO, 19, 0, 4, 2)
    _r(s, _CABELO, 24, 1, 3, 2)
    _r(s, _FAIXA, 13, 7, 14, 2)
    _r(s, _FAIXA, 9, 7, 4, 1)

    # olhos e boca
    _r(s, PRETO, 15, 10, 3, 2)
    _r(s, PRETO, 22, 10, 3, 2)
    _r(s, BRANCO, 16, 10, 1, 1)
    _r(s, BRANCO, 23, 10, 1, 1)
    _r(s, (150, 90, 90), 18, 14, 4, 1)

    # bracos em guarda
    _r(s, PRETO, 5, 18, 6, 13)
    _r(s, PRETO, 29, 18, 6, 13)
    _r(s, _JAQUETA, 6, 19, 4, 11)
    _r(s, _JAQUETA, 30, 19, 4, 11)
    _r(s, PRETO, 5, 28, 7, 7)
    _r(s, PRETO, 28, 28, 7, 7)
    _r(s, _PELE, 6, 29, 5, 5)
    _r(s, _PELE, 29, 29, 5, 5)

    return s


def _construir_glitch():
    """Robo desafiante: monitor no lugar da cabeca e nucleo ciano no peito."""
    s = _novo()

    # antena
    _r(s, _METAL_ESCURO, 19, 2, 2, 5)
    _r(s, PRETO, 17, 0, 6, 4)
    _r(s, AMARELO, 18, 1, 4, 2)

    # cabeca / monitor
    _r(s, PRETO, 10, 5, 20, 15)
    _r(s, _METAL, 11, 6, 18, 13)
    _r(s, PRETO, 13, 8, 14, 9)
    _r(s, _TELA, 14, 9, 12, 7)
    _r(s, MAGENTA, 16, 10, 3, 3)
    _r(s, MAGENTA, 23, 10, 3, 3)
    _r(s, BRANCO, 17, 11, 1, 1)
    _r(s, BRANCO, 24, 11, 1, 1)
    _r(s, _METAL_ESCURO, 17, 15, 8, 1)

    # torso metalico
    _r(s, PRETO, 8, 20, 24, 17)
    _r(s, _METAL, 9, 21, 22, 15)
    _r(s, _METAL_ESCURO, 9, 21, 3, 15)
    _r(s, _METAL_CLARO, 13, 23, 12, 3)
    _r(s, CIANO_ESCURO, 17, 27, 6, 6)
    _r(s, _NUCLEO, 18, 28, 4, 4)
    _r(s, BRANCO, 19, 29, 2, 2)
    _r(s, _METAL_CLARO, 11, 33, 1, 1)
    _r(s, _METAL_CLARO, 28, 33, 1, 1)

    # bracos e punhos grandes
    _r(s, PRETO, 3, 21, 6, 14)
    _r(s, _METAL_ESCURO, 4, 22, 4, 12)
    _r(s, PRETO, 31, 21, 6, 14)
    _r(s, _METAL_ESCURO, 32, 22, 4, 12)
    _r(s, PRETO, 2, 33, 8, 9)
    _r(s, PRETO, 30, 33, 8, 9)
    _r(s, _METAL, 3, 34, 6, 7)
    _r(s, _METAL, 31, 34, 6, 7)
    _r(s, _METAL_CLARO, 4, 35, 2, 2)
    _r(s, _METAL_CLARO, 32, 35, 2, 2)

    # pernas e pes
    _r(s, PRETO, 10, 37, 8, 15)
    _r(s, PRETO, 22, 37, 8, 15)
    _r(s, _METAL_ESCURO, 11, 38, 6, 9)
    _r(s, _METAL_ESCURO, 23, 38, 6, 9)
    _r(s, PRETO, 7, 46, 12, 6)
    _r(s, PRETO, 21, 46, 12, 6)
    _r(s, _METAL, 8, 47, 10, 4)
    _r(s, _METAL, 22, 47, 10, 4)

    return s


def superficie(chave):
    """Devolve (com cache) a Surface original de um lutador."""
    if chave not in _cache:
        if chave == "glitch":
            _cache[chave] = _construir_glitch()
        else:
            _cache[chave] = _construir_neon()
    return _cache[chave]


def desenhar(tela, chave, centro_inferior, escala=2, tempo=0.0, pulso=True):
    """Desenha o lutador com uma leve respiracao, apoiado no ponto informado."""
    base = superficie(chave)
    largura = base.get_width() * escala
    altura = base.get_height() * escala

    chave_cache = (chave, escala)
    if chave_cache not in _cache:
        _cache[chave_cache] = pygame.transform.scale(base, (largura, altura))

    imagem = _cache[chave_cache]
    x, y = centro_inferior
    balanco = 0
    if pulso:
        fase = 0.0 if chave == "neon" else 1.9
        balanco = int(round(math.sin(tempo * 2.6 + fase) * 1.5))

    retangulo = imagem.get_rect(midbottom=(x, y + balanco))
    tela.blit(imagem, retangulo)
    return retangulo


def desenhar_retrato(tela, chave, retangulo, tempo=0.0):
    """Desenha o lutador inteiro cabendo dentro de um retangulo (para o menu)."""
    retangulo = pygame.Rect(retangulo)
    base = superficie(chave)
    escala = max(
        1,
        min(
            retangulo.width // base.get_width(),
            retangulo.height // base.get_height(),
        ),
    )
    largura = base.get_width() * escala
    altura = base.get_height() * escala
    x = retangulo.centerx - largura // 2
    y = retangulo.bottom - altura
    return desenhar(tela, chave, (x + largura // 2, y + altura), escala, tempo)
