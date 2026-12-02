"""Configuracoes do Duelo Pixel: resolucao interna, paleta neon e regras.

Tudo o que o professor pode pedir para alterar ao vivo (pontos, tempo de
contagem, tamanho do nome) fica aqui, em um lugar so.
"""

# ---------------------------------------------------------------------------
# Paleta (tuplas RGB) - neon sobre roxo profundo
# ---------------------------------------------------------------------------
PRETO = (8, 5, 16)
ROXO_FUNDO = (20, 11, 38)
ROXO_ESCURO = (28, 16, 52)
ROXO_PAINEL = (24, 14, 46)
ROXO_CLARO = (48, 30, 84)
GRADE = (54, 32, 96)

CIANO = (72, 240, 255)
CIANO_ESCURO = (22, 132, 160)
MAGENTA = (255, 74, 190)
MAGENTA_ESCURO = (150, 30, 110)
AMARELO = (255, 214, 74)
BRANCO = (240, 244, 255)
CINZA = (162, 150, 196)
VERDE = (120, 255, 160)
VERMELHO = (255, 96, 110)

# ---------------------------------------------------------------------------
# Resolucao: o jogo e desenhado pequeno e ampliado com escala inteira
# ---------------------------------------------------------------------------
LARGURA_INTERNA, ALTURA_INTERNA = 480, 270
FPS = 60

# ---------------------------------------------------------------------------
# Tempos de animacao (segundos)
# ---------------------------------------------------------------------------
TEMPO_PALAVRA = 0.42        # duracao de cada JO / KEN / PO
TEMPO_REVELACAO = 2.0       # quanto tempo o resultado fica na tela
TEMPO_TREMOR = 0.28         # tremor de tela no impacto
TEMPO_AVISO = 2.2           # duracao das mensagens de erro

# ---------------------------------------------------------------------------
# Regras e pontuacao
# ---------------------------------------------------------------------------
NOME_MAX = 10               # caracteres no nome
PONTOS_RODADA = 100         # pontos por rodada vencida
BONUS_VITORIA = 300         # bonus para quem vence a partida
OPCOES_MELHOR_DE = (3, 5)   # formatos de partida disponiveis
