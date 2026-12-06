#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera as texturas de efeito que o jogo usa por cima da cena:
vinheta, grao de filme (estetica VHS), brilho dos olhos de Umbra e as
"moedas" que representam os dados de 2 faces dos testes de pericia.

Somente biblioteca padrao (escreve PNG RGBA na mao com zlib).

    python tools/gerar_fx.py
"""

import math
import os
import random
import struct
import zlib

AQUI = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(os.path.dirname(AQUI), "game", "images", "fx")

random.seed(315)


def salvar_png(caminho, largura, altura, pixel):
    """pixel(x, y) -> (r, g, b, a) em 0..255."""
    linhas = bytearray()
    for y in range(altura):
        linhas.append(0)                         # filtro "None" por linha
        for x in range(largura):
            linhas.extend(pixel(x, y))

    def bloco(tipo, dados):
        corpo = tipo + dados
        return struct.pack(">I", len(dados)) + corpo + struct.pack(">I", zlib.crc32(corpo) & 0xFFFFFFFF)

    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(bloco(b"IHDR", struct.pack(">IIBBBBB", largura, altura, 8, 6, 0, 0, 0)))
        f.write(bloco(b"IDAT", zlib.compress(bytes(linhas), 9)))
        f.write(bloco(b"IEND", b""))
    print("  ", os.path.basename(caminho), "%dx%d" % (largura, altura))


def vinheta():
    w, h = 480, 270

    def pixel(x, y):
        dx = (x - w / 2.0) / (w / 2.0)
        dy = (y - h / 2.0) / (h / 2.0)
        d = math.sqrt(dx * dx + dy * dy) / math.sqrt(2.0)
        a = max(0.0, (d - 0.42) / 0.58) ** 1.7
        return (4, 6, 12, int(215 * a))
    salvar_png(os.path.join(FX, "vinheta.png"), w, h, pixel)


def grao():
    for i in range(4):
        def pixel(x, y):
            v = random.randint(0, 255)
            return (v, v, v, random.randint(0, 34))
        salvar_png(os.path.join(FX, "grao_%d.png" % i), 240, 135, pixel)


def brilho(nome, cor, tamanho=48):
    def pixel(x, y):
        d = math.hypot(x - tamanho / 2.0 + 0.5, y - tamanho / 2.0 + 0.5) / (tamanho / 2.0)
        a = max(0.0, 1.0 - d) ** 1.6
        nucleo = 1.0 if d < 0.22 else 0.0
        r = min(255, int(cor[0] + (255 - cor[0]) * nucleo * 0.7))
        g = min(255, int(cor[1] + (255 - cor[1]) * nucleo * 0.5))
        b = min(255, int(cor[2] + (255 - cor[2]) * nucleo * 0.4))
        return (r, g, b, int(255 * a))
    salvar_png(os.path.join(FX, nome), tamanho, tamanho, pixel)


def moeda(nome, borda, face, relevo, simbolo):
    """Moeda em pixel art 24x24 (ampliada 4x no jogo)."""
    n = 24

    def pixel(x, y):
        d = math.hypot(x - 11.5, y - 11.5)
        if d > 11.2:
            return (0, 0, 0, 0)
        if d > 9.4:
            return borda + (255,)
        cor = face
        if (x - 11.5) + (y - 11.5) < -6:           # luz vindo de cima-esquerda
            cor = tuple(min(255, c + 26) for c in face)
        if simbolo == "I" and 10 <= x <= 13 and 6 <= y <= 17:
            cor = relevo
        if simbolo == "I" and 8 <= x <= 15 and y in (6, 7, 16, 17):
            cor = relevo
        if simbolo == "X" and 6 <= x <= 17 and 6 <= y <= 17 and (abs((x - 6) - (y - 6)) <= 1 or abs((17 - x) - (y - 6)) <= 1):
            cor = relevo
        return cor + (255,)
    salvar_png(os.path.join(FX, nome), n, n, pixel)


## Icones de itens que o pacote nao tem: pixel art 16x16 em ASCII.
CORES = {
    ".": (0, 0, 0, 0), "o": (27, 27, 42, 255), "w": (138, 90, 43, 255), "d": (90, 58, 27, 255),
    "l": (192, 128, 64, 255), "r": (200, 55, 45, 255), "R": (140, 30, 25, 255),
    "g": (154, 166, 189, 255), "G": (86, 96, 122, 255), "s": (216, 224, 234, 255),
    "y": (250, 195, 113, 255), "Y": (200, 140, 60, 255), "k": (122, 138, 90, 255),
    "K": (80, 96, 58, 255), "b": (58, 106, 176, 255), "f": (255, 240, 200, 255),
}

ICONES = {
    "estilingue": [
        "................",
        "..oo........oo..",
        ".owlo......olwo.",
        ".owlo......olwo.",
        ".odlo.rrrr.olwo.",
        "..odlorRRrrolo..",
        "..odwo....owdo..",
        "...odwo..owdo...",
        "....odwwwwdo....",
        ".....odwwdo.....",
        "......owwo......",
        "......owdo......",
        "......owdo......",
        "......owdo......",
        "......oddo......",
        ".......oo.......",
    ],
    "taco": [
        "............ooo.",
        "...........oggso",
        "..........oggsso",
        ".........oggsgo.",
        "........oggsgo..",
        ".......oggsgo...",
        "......oggsgo....",
        ".....oggsgo.....",
        "....oGgsgo......",
        "...oGggo........",
        "..oGgGo.........",
        "..orGo..........",
        ".orRo...........",
        ".oRro...........",
        "oGGo............",
        ".oo.............",
    ],
    "arco": [
        "....oo..........",
        "...owdo.........",
        "...owdo.......s.",
        "....owdo.....s..",
        ".....owdo...s...",
        "......owdos.....",
        "......owdo......",
        ".....rrlwdo.....",
        ".....rrlwdo.....",
        "......owdo......",
        "......owdos.....",
        ".....owdo...s...",
        "....owdo.....s..",
        "...owdo.......s.",
        "...owdo.........",
        "....oo..........",
    ],
    "aco": [
        "..............o.",
        ".............oso",
        "............osgo",
        "...........osgo.",
        "..........osgo..",
        ".........osgo...",
        "........osgo....",
        ".......osgo.....",
        "......osgo......",
        "..oo.osgo.......",
        "..oyoogo........",
        "...oyYo.........",
        "...odyyo........",
        "..odo.oyo.......",
        ".odo...oo.......",
        ".oo.............",
    ],
    "bombinhas": [
        "....oooooooo....",
        "...oKKkkkkKKo...",
        "..oKkkooookkKo..",
        "..oKko....okKo..",
        "..oKkooooookKo..",
        "..oKkrrorrokKo..",
        "..oKkrRorRokKo..",
        "..oKkrrorrokKo..",
        "..oKkkkkkkkkKo..",
        "..oKkrrorrokKo..",
        "..oKkrRorRokKo..",
        "..oKkrrorrokKo..",
        "..oKkkkkkkkkKo..",
        "..oKKKKKKKKKKo..",
        "...oooy..yooo...",
        "......yfy.......",
    ],
}


def icones():
    for nome, linhas in ICONES.items():
        def pixel(x, y, linhas=linhas):
            return CORES[linhas[y][x]]
        salvar_png(os.path.join(FX, "itens", nome + ".png"), 16, 16, pixel)


def main():
    print("Texturas de efeito:")
    icones()
    vinheta()
    grao()
    brilho("olho_vermelho.png", (230, 20, 20))
    brilho("brilho_azul.png", (120, 190, 255), 64)
    moeda("moeda_sucesso.png", (140, 96, 30), (226, 178, 70), (120, 80, 24), "I")
    moeda("moeda_falha.png", (40, 44, 60), (86, 92, 112), (40, 44, 60), "X")


if __name__ == "__main__":
    main()
