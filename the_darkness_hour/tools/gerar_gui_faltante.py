#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
O gerador de GUI do Ren'Py 8.6 nao criou algumas imagens que screens.rpy
espera (fundos de botao, barras, sliders, checkboxes, slots de save).
Este script varre os .rpy, encontra todo caminho "gui/....png" referenciado
(inclusive os com [prefix_]) e cria, no tema azul-noite do jogo, os que
nao existirem. Nunca sobrescreve um arquivo existente.

    python tools/gerar_gui_faltante.py
"""

import os
import re
import struct
import zlib

AQUI = os.path.dirname(os.path.abspath(__file__))
JOGO = os.path.join(os.path.dirname(AQUI), "game")

PREFIXOS = ["", "idle_", "hover_", "selected_", "selected_idle_", "selected_hover_", "insensitive_"]

## Cores do tema (r, g, b, a).
FUNDO = (28, 41, 71, 235)
FUNDO_HOVER = (51, 69, 111, 245)
BORDA = (145, 170, 198, 255)
DESTAQUE = (250, 195, 113, 255)
TRANSPARENTE = (0, 0, 0, 0)


def salvar_png(caminho, w, h, pixel):
    linhas = bytearray()
    for y in range(h):
        linhas.append(0)
        for x in range(w):
            linhas.extend(pixel(x, y))

    def bloco(tipo, dados):
        corpo = tipo + dados
        return struct.pack(">I", len(dados)) + corpo + struct.pack(">I", zlib.crc32(corpo) & 0xFFFFFFFF)

    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(bloco(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)))
        f.write(bloco(b"IDAT", zlib.compress(bytes(linhas), 9)))
        f.write(bloco(b"IEND", b""))


def moldura(w, h, fundo, borda, espessura=3):
    def pixel(x, y):
        if x < espessura or y < espessura or x >= w - espessura or y >= h - espessura:
            return borda
        return fundo
    return pixel


def chapado(cor):
    return lambda x, y: cor


def desenhar(relativo):
    """Escolhe tamanho e desenho a partir do nome do arquivo."""
    nome = os.path.basename(relativo)
    hover = "hover" in nome or "selected" in nome
    if "foreground" in nome:
        return 64, 64, chapado(TRANSPARENTE)
    if "slot" in nome:
        return 414, 309, moldura(414, 309, FUNDO_HOVER if hover else FUNDO, DESTAQUE if hover else BORDA)
    if "thumb" in nome:
        return 36, 60, moldura(36, 60, DESTAQUE if hover else BORDA, (16, 24, 46, 255), 2)
    if "bar" in nome:
        if "left" in nome or "bottom" in nome:
            return 64, 38, chapado(DESTAQUE)
        return 64, 38, moldura(64, 38, (16, 24, 46, 255), (39, 50, 79, 255), 2)
    if "background" in nome:
        ## Fundos de botao genericos: transparentes (o texto muda de cor no hover).
        if hover and ("radio" in nome or "check" in nome or "page" in nome or "quick" in nome):
            return 64, 64, chapado(TRANSPARENTE)
        return 64, 64, chapado(TRANSPARENTE)
    return 64, 64, chapado(TRANSPARENTE)


def main():
    referencias = set()
    padrao = re.compile(r'"(gui/[^"]+?\.png)"')
    for raiz, pastas, arquivos in os.walk(JOGO):
        if os.sep + "el" in raiz:
            continue
        for a in arquivos:
            if a.endswith(".rpy"):
                texto = open(os.path.join(raiz, a), encoding="utf-8-sig").read()
                referencias.update(padrao.findall(texto))

    ## Padroes montados pelo proprio Ren'Py (renpy/common/00gui.rpy):
    ## todo estilo "<tipo>_button" cai em gui/button/[prefix_]background.png.
    referencias.add("gui/button/[prefix_]background.png")
    referencias.add("gui/button/slot_[prefix_]background.png")

    criados = 0
    for ref in sorted(referencias):
        if "%" in ref:
            continue
        if "/phone/" in ref:
            continue                          # variante de celular: nao usada no PC
        if "[prefix_]" in ref:
            candidatos = [ref.replace("[prefix_]", p) for p in PREFIXOS]
            if any(os.path.exists(os.path.join(JOGO, c)) for c in candidatos):
                continue
            ## Cria a base e a de hover, para haver contraste.
            alvos = [ref.replace("[prefix_]", ""), ref.replace("[prefix_]", "hover_"),
                     ref.replace("[prefix_]", "selected_")]
        else:
            if os.path.exists(os.path.join(JOGO, ref)):
                continue
            alvos = [ref]
        for alvo in alvos:
            caminho = os.path.join(JOGO, alvo)
            if os.path.exists(caminho):
                continue
            w, h, pixel = desenhar(alvo)
            salvar_png(caminho, w, h, pixel)
            criados += 1
            print("  criado:", alvo)
    print("Imagens criadas:", criados)


if __name__ == "__main__":
    main()
