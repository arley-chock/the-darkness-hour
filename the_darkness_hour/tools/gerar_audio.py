#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera, por sintese procedural, os efeitos e as musicas de terror que o pacote
Everyday Life nao traz (telefone, tiro, sino, sussurros, synth dos anos 80...).

Somente biblioteca padrao. Saida: WAV mono 16 bits em game/audio/sfx e
game/audio/music. Rode de novo quando quiser regenerar:

    python tools/gerar_audio.py
"""

import math
import os
import random
import struct
import wave

TAXA = 22050
AQUI = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(os.path.dirname(AQUI), "game", "audio")
DOIS_PI = 2.0 * math.pi

random.seed(1990)


def vazio(segundos):
    return [0.0] * int(TAXA * segundos)


def salvar(caminho, amostras, pico=0.85):
    """Normaliza e grava um WAV mono de 16 bits."""
    maior = max(1e-9, max(abs(a) for a in amostras))
    ganho = pico / maior
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(TAXA)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1.0, min(1.0, a * ganho)) * 32767))
                               for a in amostras))
    print("  ", os.path.relpath(caminho, AUDIO), "%.1fs" % (len(amostras) / TAXA))


def passa_baixa(amostras, corte):
    """Filtro de um polo: tira o brilho e deixa o som mais 'analogico'."""
    rc = 1.0 / (DOIS_PI * corte)
    alfa = (1.0 / TAXA) / (rc + 1.0 / TAXA)
    saida, y = [], 0.0
    for a in amostras:
        y += alfa * (a - y)
        saida.append(y)
    return saida


def passa_alta(amostras, corte):
    baixa = passa_baixa(amostras, corte)
    return [a - b for a, b in zip(amostras, baixa)]


def onda(tipo, fase):
    """fase em ciclos (0..1)."""
    f = fase % 1.0
    if tipo == "seno":
        return math.sin(DOIS_PI * f)
    if tipo == "quadrada":
        return 1.0 if f < 0.5 else -1.0
    if tipo == "serra":
        return 2.0 * f - 1.0
    if tipo == "triangulo":
        return 4.0 * abs(f - 0.5) - 1.0
    return 0.0


def nota(buf, inicio, dur, freq, vol=0.5, tipo="seno", ataque=0.01, queda=None,
         circular=False, vibrato=0.0, desliza=0.0):
    """Soma uma nota no buffer. queda = constante de decaimento exponencial (s)."""
    n = len(buf)
    i0 = int(inicio * TAXA)
    total = int(dur * TAXA)
    fase = 0.0
    for k in range(total):
        t = k / TAXA
        env = min(1.0, t / ataque) if ataque > 0 else 1.0
        if queda:
            env *= math.exp(-t / queda)
        fim = (total - k) / TAXA
        if fim < 0.02:
            env *= fim / 0.02
        f = freq * (1.0 + desliza * t)
        if vibrato:
            f *= 1.0 + vibrato * math.sin(DOIS_PI * 5.5 * t)
        fase += f / TAXA
        i = i0 + k
        if circular:
            i %= n
        elif i >= n:
            break
        buf[i] += vol * env * onda(tipo, fase)


def ruido(buf, inicio, dur, vol=0.5, queda=None, ataque=0.002, circular=False):
    n = len(buf)
    i0 = int(inicio * TAXA)
    total = int(dur * TAXA)
    for k in range(total):
        t = k / TAXA
        env = min(1.0, t / ataque) if ataque > 0 else 1.0
        if queda:
            env *= math.exp(-t / queda)
        i = i0 + k
        if circular:
            i %= n
        elif i >= n:
            break
        buf[i] += vol * env * (random.random() * 2.0 - 1.0)


def hz(semitons, base=110.0):
    return base * (2.0 ** (semitons / 12.0))


# ---------------------------------------------------------------- efeitos ---

def sfx_telefone():
    b = vazio(2.6)
    for toque in (0.0, 1.3):
        for k in range(int(0.95 * TAXA)):
            t = k / TAXA
            trino = 1.0 if int(t * 28) % 2 == 0 else 0.55
            env = min(1.0, t / 0.01) * (1.0 if t < 0.85 else max(0.0, (0.95 - t) / 0.1))
            v = math.sin(DOIS_PI * 1180 * t) + 0.6 * math.sin(DOIS_PI * 1560 * t)
            b[int(toque * TAXA) + k] += 0.4 * env * trino * v
    return b


def sfx_tiro():
    b = vazio(2.2)
    ruido(b, 0.0, 0.5, 1.0, queda=0.06)
    nota(b, 0.0, 0.5, 90, 0.9, "seno", ataque=0.001, queda=0.09, desliza=-1.2)
    eco = vazio(2.2)
    ruido(eco, 0.18, 1.8, 0.35, queda=0.45)
    eco = passa_baixa(eco, 900)
    return [x + y for x, y in zip(b, eco)]


def sfx_sino():
    b = vazio(4.0)
    for parcial, vol, queda in ((0.5, 0.5, 2.2), (1.0, 0.8, 1.6), (1.19, 0.45, 1.3),
                                (1.5, 0.35, 1.0), (2.0, 0.4, 0.8), (2.51, 0.2, 0.6),
                                (3.0, 0.15, 0.45), (4.07, 0.1, 0.3)):
        nota(b, 0.0, 4.0, 196.0 * parcial, vol, "seno", ataque=0.003, queda=queda)
    return b


def sfx_sussurros():
    b = vazio(4.5)
    ruido(b, 0.0, 4.5, 1.0)
    b = passa_alta(passa_baixa(b, 3200), 900)
    saida = []
    for k, a in enumerate(b):
        t = k / TAXA
        silabas = 0.5 + 0.5 * math.sin(DOIS_PI * 3.1 * t + 2.0 * math.sin(DOIS_PI * 0.7 * t))
        sopro = 0.5 + 0.5 * math.sin(DOIS_PI * 0.23 * t)
        borda = min(1.0, t / 0.4, (4.5 - t) / 0.6)
        saida.append(a * (silabas ** 3) * (0.4 + 0.6 * sopro) * max(0.0, borda))
    return saida


def sfx_coracao():
    b = vazio(2.4)
    for inicio in (0.0, 1.1):
        nota(b, inicio, 0.25, 62, 1.0, "seno", ataque=0.004, queda=0.07, desliza=-1.0)
        nota(b, inicio + 0.26, 0.25, 50, 0.7, "seno", ataque=0.004, queda=0.06, desliza=-1.0)
    return b


def sfx_impacto():
    b = vazio(0.7)
    nota(b, 0.0, 0.6, 130, 1.0, "seno", ataque=0.001, queda=0.1, desliza=-1.3)
    ruido(b, 0.0, 0.12, 0.6, queda=0.025)
    return b


def sfx_chama():
    b = vazio(2.0)
    ruido(b, 0.0, 2.0, 1.0)
    b = passa_alta(passa_baixa(b, 5200), 1400)
    saida = []
    for k, a in enumerate(b):
        t = k / TAXA
        sopro = math.sin(math.pi * min(1.0, t / 1.6)) ** 1.5
        estalo = 1.0 + (2.5 if random.random() < 0.004 else 0.0)
        saida.append(a * sopro * estalo)
    return saida


def sfx_vento():
    b = vazio(3.5)
    ruido(b, 0.0, 3.5, 1.0)
    b = passa_baixa(passa_baixa(b, 700), 700)
    return [a * (math.sin(math.pi * k / len(b)) ** 2) * (0.7 + 0.3 * math.sin(DOIS_PI * 1.3 * k / TAXA))
            for k, a in enumerate(b)]


def sfx_moedas():
    b = vazio(0.9)
    for inicio, f in ((0.0, 2900), (0.11, 3500), (0.2, 2600), (0.33, 3900), (0.47, 3100)):
        nota(b, inicio, 0.3, f, 0.5, "seno", ataque=0.001, queda=0.05)
        nota(b, inicio, 0.3, f * 1.51, 0.25, "seno", ataque=0.001, queda=0.035)
    return b


def sfx_estatica():
    b = vazio(3.0)
    ruido(b, 0.0, 3.0, 0.6)
    b = passa_alta(b, 1200)
    for k in range(len(b)):
        t = k / TAXA
        b[k] *= 0.55 + 0.45 * math.sin(DOIS_PI * 0.9 * t) * math.sin(DOIS_PI * 7.0 * t)
        if random.random() < 0.0015:
            b[k] += random.choice((-1.0, 1.0))
    nota(b, 0.4, 2.2, 820, 0.12, "seno", ataque=0.3, vibrato=0.03)
    return b


def sfx_explosao():
    b = vazio(3.5)
    ruido(b, 0.0, 3.5, 1.0, queda=0.7)
    b = passa_baixa(b, 600)
    nota(b, 0.0, 2.5, 55, 1.2, "seno", ataque=0.002, queda=0.5, desliza=-0.25)
    estilhaco = vazio(3.5)
    ruido(estilhaco, 0.05, 1.2, 0.5, queda=0.2)
    return [x + 0.5 * y for x, y in zip(b, estilhaco)]


def sfx_agua():
    b = vazio(1.8)
    ruido(b, 0.0, 1.8, 1.0, queda=0.35, ataque=0.03)
    b = passa_alta(passa_baixa(b, 2600), 500)
    for inicio, f in ((0.25, 420), (0.42, 610), (0.6, 350), (0.85, 520)):
        nota(b, inicio, 0.18, f, 0.25, "seno", ataque=0.005, queda=0.05, desliza=2.5)
    return b


def sfx_grito():
    b = vazio(2.6)
    for desafina in (1.0, 1.06, 1.414, 1.5):
        nota(b, 0.0, 2.6, 520 * desafina, 0.3, "serra", ataque=0.05, queda=1.2,
             vibrato=0.04, desliza=-0.22)
    return passa_baixa(b, 3600)


def sfx_sucesso():
    b = vazio(0.9)
    for i, s in enumerate((0, 7, 12)):
        nota(b, i * 0.09, 0.5, hz(s, 440), 0.4, "triangulo", ataque=0.003, queda=0.16)
    return b


def sfx_falha():
    b = vazio(0.9)
    for i, s in enumerate((3, 0)):
        nota(b, i * 0.16, 0.5, hz(s, 196), 0.5, "quadrada", ataque=0.003, queda=0.18)
    return passa_baixa(b, 1800)


# ---------------------------------------------------------------- musicas ---

def bumbo(b, t, vol=1.0):
    nota(b, t, 0.22, 120, vol, "seno", ataque=0.001, queda=0.06, desliza=-2.6, circular=True)


def caixa(b, t, vol=0.5):
    ruido(b, t, 0.16, vol, queda=0.045, circular=True)
    nota(b, t, 0.1, 190, vol * 0.5, "triangulo", ataque=0.001, queda=0.03, circular=True)


def chimbal(b, t, vol=0.14):
    ruido(b, t, 0.04, vol, queda=0.012, circular=True)


def mus_sombras():
    """Drone escuro para investigacao e cenas de medo (loop de 24 s)."""
    dur = 24.0
    b = vazio(dur)
    n = len(b)
    for k in range(n):
        t = k / TAXA
        lento = 0.6 + 0.4 * math.sin(DOIS_PI * t / 12.0)
        outro = 0.6 + 0.4 * math.sin(DOIS_PI * t / 8.0 + 1.0)
        v = 0.5 * lento * math.sin(DOIS_PI * 55.0 * t)
        v += 0.3 * outro * math.sin(DOIS_PI * 82.5 * t)
        v += 0.22 * lento * onda("serra", 55.25 * t)
        v += 0.1 * outro * math.sin(DOIS_PI * 116.5 * t)
        b[k] = v
    b = passa_baixa(b, 420)
    for inicio, s in ((2.0, 24), (8.0, 27), (14.0, 23), (19.0, 30)):
        nota(b, inicio, 4.0, hz(s), 0.07, "seno", ataque=1.2, queda=1.4, vibrato=0.01, circular=True)
    return b


def mus_sonho():
    """Pesadelo: vozes desafinadas e tremulo (loop de 20 s)."""
    dur = 20.0
    b = vazio(dur)
    for s, per in ((12, 5.0), (15, 4.0), (18, 10.0), (19, 6.6667), (24, 2.5)):
        f = hz(s)
        for k in range(len(b)):
            t = k / TAXA
            trem = 0.5 + 0.5 * math.sin(DOIS_PI * t / per)
            b[k] += 0.16 * trem * (math.sin(DOIS_PI * f * t) + math.sin(DOIS_PI * f * 1.007 * t))
    for inicio, s in ((1.0, 36), (6.0, 34), (11.0, 39), (16.0, 33)):
        nota(b, inicio, 3.0, hz(s), 0.09, "triangulo", ataque=0.01, queda=0.9, circular=True)
    return passa_baixa(b, 2400)


def mus_titulo():
    """Tema: pad lento em re menor com melodia de caixinha de musica (24 s)."""
    dur = 24.0
    b = vazio(dur)
    acordes = [(5, 8, 12), (1, 5, 8), (-2, 1, 5), (0, 4, 7)]     # Dm, Bb, Gm, A
    for i, acorde in enumerate(acordes):
        for s in acorde:
            for desafina in (1.0, 1.005):
                nota(b, i * 6.0, 6.4, hz(s) * desafina, 0.1, "serra", ataque=1.4, queda=4.0, circular=True)
        nota(b, i * 6.0, 6.0, hz(acorde[0] - 12), 0.3, "seno", ataque=0.4, queda=4.5, circular=True)
    b = passa_baixa(b, 1100)
    melodia = [(0, 29), (1.5, 32), (3, 36), (4.5, 34), (6, 29), (7.5, 32), (9, 37), (10.5, 36),
               (12, 34), (13.5, 29), (15, 25), (16.5, 29), (18, 28), (19.5, 31), (21, 28), (22.5, 24)]
    for t, s in melodia:
        nota(b, t, 1.4, hz(s), 0.14, "triangulo", ataque=0.004, queda=0.45, circular=True)
        nota(b, t, 0.8, hz(s + 12), 0.05, "seno", ataque=0.004, queda=0.25, circular=True)
    return b


def mus_combate():
    """Embate: baixo pulsante e arpejo de synth, 120 BPM (16 s)."""
    bpm, compassos = 120.0, 8
    tempo = 60.0 / bpm
    dur = compassos * 4 * tempo
    graves, agudos, perc = vazio(dur), vazio(dur), vazio(dur)
    raizes = [5, 5, 1, 0, 5, 5, 8, 7]                 # Dm Dm Bb A Dm Dm F E
    arpejo = [0, 7, 12, 15, 12, 7, 15, 12]
    for c in range(compassos):
        base = c * 4 * tempo
        for oitava in range(8):
            t = base + oitava * tempo / 2.0
            nota(graves, t, tempo * 0.45, hz(raizes[c] - 12), 0.5, "serra", ataque=0.004,
                 queda=0.12, circular=True)
        for dezesseis in range(16):
            t = base + dezesseis * tempo / 4.0
            nota(agudos, t, tempo * 0.24, hz(raizes[c] + arpejo[dezesseis % 8] + 12), 0.16,
                 "quadrada", ataque=0.002, queda=0.07, circular=True)
        for batida in range(4):
            bumbo(perc, base + batida * tempo)
            chimbal(perc, base + batida * tempo + tempo / 2.0)
            if batida in (1, 3):
                caixa(perc, base + batida * tempo)
    graves = passa_baixa(graves, 700)
    agudos = passa_baixa(agudos, 2600)
    return [g + a + p * 0.8 for g, a, p in zip(graves, agudos, perc)]


def mus_umbra():
    """Chefe: frigio, tritonos e bumbo dobrado, 138 BPM."""
    bpm, compassos = 138.0, 8
    tempo = 60.0 / bpm
    dur = compassos * 4 * tempo
    graves, agudos, perc = vazio(dur), vazio(dur), vazio(dur)
    raizes = [5, 6, 5, 11, 5, 6, 3, 4]
    for c in range(compassos):
        base = c * 4 * tempo
        for dezesseis in range(16):
            t = base + dezesseis * tempo / 4.0
            if dezesseis % 4 != 3:
                nota(graves, t, tempo * 0.22, hz(raizes[c] - 12), 0.5, "serra", ataque=0.003,
                     queda=0.06, circular=True)
        for s in (0, 6, 12):
            nota(agudos, base, tempo * 3.6, hz(raizes[c] + s + 12), 0.1, "serra", ataque=0.02,
                 queda=0.9, vibrato=0.006, circular=True)
        for i, s in enumerate((24, 23, 18, 17)):
            nota(agudos, base + 2 * tempo + i * tempo / 2.0, tempo * 0.45, hz(raizes[c] + s), 0.13,
                 "quadrada", ataque=0.002, queda=0.1, circular=True)
        for batida in range(4):
            bumbo(perc, base + batida * tempo)
            bumbo(perc, base + batida * tempo + tempo * 0.75, 0.6)
            chimbal(perc, base + batida * tempo + tempo / 2.0, 0.18)
            if batida in (1, 3):
                caixa(perc, base + batida * tempo, 0.6)
    graves = passa_baixa(graves, 800)
    agudos = passa_baixa(agudos, 2200)
    return [g + a + p * 0.85 for g, a, p in zip(graves, agudos, perc)]


def main():
    print("Efeitos:")
    for nome, funcao in (("telefone", sfx_telefone), ("tiro", sfx_tiro), ("sino", sfx_sino),
                         ("sussurros", sfx_sussurros), ("coracao", sfx_coracao),
                         ("impacto", sfx_impacto), ("chama", sfx_chama), ("vento", sfx_vento),
                         ("moedas", sfx_moedas), ("estatica", sfx_estatica),
                         ("explosao", sfx_explosao), ("agua", sfx_agua), ("grito", sfx_grito),
                         ("sucesso", sfx_sucesso), ("falha", sfx_falha)):
        salvar(os.path.join(AUDIO, "sfx", nome + ".wav"), funcao())
    print("Musicas:")
    for nome, funcao, pico in (("sombras", mus_sombras, 0.6), ("sonho", mus_sonho, 0.55),
                               ("titulo", mus_titulo, 0.6), ("combate", mus_combate, 0.6),
                               ("umbra", mus_umbra, 0.62)):
        salvar(os.path.join(AUDIO, "music", nome + ".wav"), funcao(), pico)


if __name__ == "__main__":
    main()
