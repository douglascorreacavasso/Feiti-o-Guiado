# -*- coding: utf-8 -*-
"""Medidor de volume ITU-R BS.1770-4 (LUFS integrado com portões) e pico real (dBTP, 4x), só com NumPy.
Conferido nos testes contra o filtro ebur128 do FFmpeg. Escrito pelo Claude, 01/12/2026."""
from __future__ import annotations
import math
import numpy as np


def _k_coefs(fs):
    """Dois filtros do K-weighting (shelf de agudos + passa-altas), para qualquer taxa."""
    f0, G, Q = 1681.974450955533, 3.999843853973347, 0.7071752369554196
    K = math.tan(math.pi * f0 / fs)
    Vh = 10 ** (G / 20); Vb = Vh ** 0.4996667741545416
    a0 = 1 + K / Q + K * K
    b1 = [(Vh + Vb * K / Q + K * K) / a0, 2 * (K * K - Vh) / a0, (Vh - Vb * K / Q + K * K) / a0]
    a1 = [1.0, 2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0]
    f0, Q = 38.13547087602444, 0.5003270373238773
    K = math.tan(math.pi * f0 / fs)
    d = 1 + K / Q + K * K
    b2 = [1.0, -2.0, 1.0]
    a2 = [1.0, 2 * (K * K - 1) / d, (1 - K / Q + K * K) / d]
    return (b1, a1), (b2, a2)


def _resposta_impulso(b, a, n):
    y = np.zeros(n); x1 = x2 = y1 = y2 = 0.0
    for i in range(n):
        x0 = 1.0 if i == 0 else 0.0
        v = b[0] * x0 + b[1] * x1 + b[2] * x2 - a[1] * y1 - a[2] * y2
        y[i] = v; x2, x1, y2, y1 = x1, x0, y1, v
    return y


_CACHE_IR = {}


def _ir_k(fs):
    if fs not in _CACHE_IR:
        (b1, a1), (b2, a2) = _k_coefs(fs)
        h1 = _resposta_impulso(b1, a1, 4096)
        h = np.convolve(h1, _resposta_impulso(b2, a2, 32768))[:32768]
        _CACHE_IR[fs] = h
    return _CACHE_IR[fs]


def _fftconv(x, h, bloco=1 << 16):
    """Convolução por blocos (overlap-add); saída com o tamanho de x."""
    L = len(h); n = len(x)
    nfft = 1
    while nfft < bloco + L - 1:
        nfft <<= 1
    H = np.fft.rfft(h, nfft)
    out = np.zeros(n + L - 1)
    for i in range(0, n, bloco):
        seg = x[i:i + bloco]
        y = np.fft.irfft(np.fft.rfft(seg, nfft) * H, nfft)[:len(seg) + L - 1]
        out[i:i + len(y)] += y
    return out[:n]


def _canais(x):
    x = np.asarray(x, dtype=np.float64)
    return x.reshape(-1, 1) if x.ndim == 1 else x


def lufs_integrado(x, fs):
    """LUFS integrado (BS.1770-4). x: (n,) ou (n, canais) em [-1, 1]. Devolve -inf se só há silêncio."""
    x = _canais(x)
    h = _ir_k(fs)
    bloco, passo = int(round(0.4 * fs)), int(round(0.1 * fs))
    if x.shape[0] < bloco:
        x = np.vstack([x, np.zeros((bloco - x.shape[0], x.shape[1]))])
    z = 0.0
    for c in range(x.shape[1]):
        y = _fftconv(x[:, c], h)
        cs = np.concatenate([[0.0], np.cumsum(y * y)])
        starts = np.arange(0, len(y) - bloco + 1, passo)
        z = z + (cs[starts + bloco] - cs[starts]) / bloco      # soma de G_i * z_i (G=1 para L e R)
    z = np.asarray(z)
    with np.errstate(divide="ignore"):
        lb = -0.691 + 10 * np.log10(z)
    ok = lb > -70.0
    if not ok.any():
        return float("-inf")
    rel = -0.691 + 10 * math.log10(z[ok].mean()) - 10.0
    ok2 = ok & (lb > rel)
    if not ok2.any():
        return float("-inf")
    return float(-0.691 + 10 * math.log10(z[ok2].mean()))


def pico_real_db(x, bloco=1 << 17, margem=1024, fator=4):
    """Pico real em dBTP: sobreamostragem 4x por FFT (interpolação exata de banda limitada), em blocos com margem
    para as bordas não contarem. Devolve -inf se for silêncio. (O FIR curto da 1ª versão subestimava até 1 dB.)"""
    x = _canais(x)
    pico = float(np.abs(x).max()) if x.size else 0.0
    n = x.shape[0]
    for c in range(x.shape[1]):
        v = x[:, c]
        for i in range(0, n, bloco):
            a, b = max(0, i - margem), min(n, i + bloco + margem)
            seg = v[a:b]
            if len(seg) % 2:
                seg = np.append(seg, 0.0)
            S = np.fft.rfft(seg)
            Y = np.zeros(len(seg) * fator // 2 + 1, dtype=complex)
            Y[:len(S)] = S
            up = np.fft.irfft(Y, len(seg) * fator) * fator
            ini = (i - a) * fator
            fim = ini + min(bloco, n - i) * fator
            pico = max(pico, float(np.abs(up[ini:fim]).max()))
    return float("-inf") if pico <= 0 else 20 * math.log10(pico)


def rms_db(x):
    x = np.asarray(x, dtype=np.float64)
    if x.size == 0:
        return float("-inf")
    r = math.sqrt(float(np.mean(x * x)))
    return float("-inf") if r <= 0 else 20 * math.log10(r)
