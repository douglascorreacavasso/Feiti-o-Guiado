# -*- coding: utf-8 -*-
"""Efeitos de voz e sons do Feitiço Guiado (Claude, 06/12/2026). Recebe a fala já sintetizada (estéreo float32, 44.1 kHz) e aplica os
atributos das marcações (expressao.py). Cadeia: sussurro e sopro (numpy) -> FFmpeg (velocidade sem mudar o tom, tom, EQ, filtros, ambiências do ORFEU,
eco, reverb, coro, flanger, vibrato, compressor) -> numpy (tremolo, rampa de volume, pan, ganho em dB, pausas antes e depois).
O sussurro é SIMULADO: a fala vira sopro por troca de fase (a voz neural não sabe sussurrar). Sons sem voz são sintetizados aqui, sem arquivos de fora."""
from __future__ import annotations
import math
import os
import shutil
import subprocess
import tempfile
import uuid
import wave

import numpy as np

SR = 44100
# ambiências do ORFEU (motor_voz.AMBIENCIAS), copiadas aqui para o Feitiço não depender do código do ORFEU
ORFEU_RADIO = "highpass=f=100,lowpass=f=9000,acompressor=threshold=-16dB:ratio=4:attack=3:release=60,treble=g=3,volume=1.35"
ORFEU_PODCAST = "highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=100,volume=1.1"
ORFEU_CINEMA = "bass=g=4,aecho=0.8:0.88:60:0.4"
ORFEU_TELEFONE = "highpass=f=400,highpass=f=400,lowpass=f=3400,lowpass=f=3400,lowpass=f=3400,volume=1.3"
ORFEU_ESTADIO = "aecho=0.8:0.9:120:0.5,treble=g=2"


def _ffmpeg():
    c = shutil.which("ffmpeg")
    if c:
        return c
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def _wav_escrever(x, caminho, sr=SR):
    d = np.clip(x, -1.0, 1.0)
    with wave.open(caminho, "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((d * 32767).astype("<i2").tobytes())


def _wav_ler(caminho):
    with wave.open(caminho, "rb") as w:
        nch, sw, fr, nf = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
        raw = w.readframes(nf)
    d = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32767.0
    d = d.reshape(-1, 2) if nch == 2 else np.stack([d, d], axis=1)
    if fr != SR:
        n = int(round(len(d) * SR / fr))
        t = np.linspace(0, len(d) - 1, n)
        d = np.stack([np.interp(t, np.arange(len(d)), d[:, c]) for c in range(2)], axis=1).astype(np.float32)
    return d


def _atempo(fator):
    out = []
    while fator < 0.5:
        out.append("atempo=0.5"); fator /= 0.5
    while fator > 2.0:
        out.append("atempo=2.0"); fator /= 2.0
    out.append("atempo=%.6f" % fator)
    return out


def _filtrar_fft(x, lo=None, hi=None, sr=SR):
    """Passa-faixa por FFT (x 1-D). lo/hi em Hz; None = sem limite."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / sr)
    m = np.ones_like(f)
    if lo:
        m *= 1.0 / (1.0 + (lo / np.maximum(f, 1e-3)) ** 4)
    if hi:
        m *= 1.0 / (1.0 + (np.maximum(f, 1e-3) / hi) ** 4)
    return np.fft.irfft(X * m, len(x))


# ------------------------------------------------------------------------------ sussurro e sopro
def sussurrar(x, semente=7):
    """Fala -> sussurro: mantém o envelope e o espectro de cada instante, troca a fase por ruído (some o tom da voz, sobra o sopro)."""
    rng = np.random.default_rng(semente)
    out = np.zeros_like(x)
    n_fft, hop = 1024, 256
    jan = np.hanning(n_fft).astype(np.float64)
    for c in range(x.shape[1]):
        v = x[:, c].astype(np.float64)
        pad = np.concatenate([np.zeros(n_fft), v, np.zeros(n_fft)])
        nq = 1 + (len(pad) - n_fft) // hop
        acum = np.zeros(len(pad)); norma = np.zeros(len(pad))
        for q in range(nq):
            seg = pad[q * hop:q * hop + n_fft] * jan
            mag = np.abs(np.fft.rfft(seg))
            fase = rng.uniform(0, 2 * np.pi, len(mag))
            rec = np.fft.irfft(mag * np.exp(1j * fase), n_fft) * jan
            acum[q * hop:q * hop + n_fft] += rec
            norma[q * hop:q * hop + n_fft] += jan ** 2
        y = acum / np.maximum(norma, 1e-6)
        out[:, c] = y[n_fft:n_fft + len(v)]
    # tira os graves (sussurro não tem corpo) e acerta o volume para ~ -3 dB do original
    for c in range(out.shape[1]):
        out[:, c] = _filtrar_fft(out[:, c], lo=180.0)
    r0 = float(np.sqrt(np.mean(x ** 2))) + 1e-9
    r1 = float(np.sqrt(np.mean(out ** 2))) + 1e-9
    return (out * (r0 / r1) * 0.7).astype(np.float32)


def soprar(x, quanto=1.0, semente=11):
    """Acrescenta sopro de respiração na fala, na mesma envoltória (voz 'suspirada')."""
    rng = np.random.default_rng(semente)
    m = np.abs(x).mean(axis=1)
    k = int(SR * 0.03)
    env = np.convolve(m, np.ones(k) / k, mode="same")
    ruido = _filtrar_fft(rng.standard_normal(len(m)), lo=900.0, hi=7000.0)
    ruido = ruido / (np.std(ruido) + 1e-9)
    s = (ruido * env * 1.6 * float(quanto)).astype(np.float32)
    return x + np.stack([s, s], axis=1)


# ------------------------------------------------------------------------------ cadeia do FFmpeg
def _cadeia(a, sr=SR):
    f = []
    vel = a.get("vel", 1.0)
    if abs(vel - 1.0) > 0.01:
        f += _atempo(max(0.5, min(1.8, vel)))
    tom = a.get("tom", 0.0)
    if abs(tom) > 0.05:
        k = 2 ** (tom / 12.0)
        f += ["aresample=%d" % sr, "asetrate=%d*%.6f" % (sr, k), "aresample=%d" % sr] + _atempo(1.0 / k)
    if abs(a.get("corpo", 0)) > 0.05:
        f.append("bass=g=%.2f:f=160:w=1.0" % a["corpo"])
    if abs(a.get("presenca", 0)) > 0.05:
        f.append("equalizer=f=2500:t=q:w=1.4:g=%.2f" % a["presenca"])
    if abs(a.get("brilho", 0)) > 0.05:
        f.append("treble=g=%.2f" % a["brilho"])
    if a.get("lp"):
        f.append("lowpass=f=%d" % int(a["lp"]))
    if a.get("sussurro"):
        f.append("lowpass=f=7500")
    if a.get("radio"):
        f.append(ORFEU_RADIO)
    if a.get("podcast"):
        f.append(ORFEU_PODCAST)
    if a.get("cinema"):
        f.append(ORFEU_CINEMA)
    if a.get("telefone"):
        f.append(ORFEU_TELEFONE)
    if a.get("estadio"):
        f.append(ORFEU_ESTADIO)
    if a.get("flanger"):
        f.append("flanger")
    if a.get("coro"):
        f.append("chorus=0.6:0.9:50:0.4:0.25:%.2f" % (0.2 + a["coro"] / 150.0))
    if a.get("vibrato"):
        f.append("vibrato=f=5.5:d=%.3f" % min(0.6, 0.35 * a["vibrato"]))
    if a.get("contorno"):
        f.append("vibrato=f=0.7:d=%.3f" % min(0.2, 0.05 * a["contorno"]))
    if a.get("plano") or a.get("comp"):
        c = max(a.get("comp", 0), 70 if a.get("plano") else 0)
        f.append("acompressor=threshold=%ddB:ratio=%.1f:attack=5:release=100" % (int(-10 - c / 5), 2 + c / 25.0))
    if a.get("eco"):
        e = a["eco"]
        f.append("aecho=0.8:0.9:%d:%.2f" % (int(30 + e * 1.6), max(0.01, min(0.8, e / 120.0))))
    if a.get("reverb"):
        r = a["reverb"]
        f.append("aecho=0.8:0.9:%d:%.2f" % (int(50 + r * 2), max(0.01, min(0.7, r / 140.0))))
        f.append("aecho=0.7:0.8:%d:%.2f" % (int(90 + r * 3), max(0.01, min(0.5, r / 200.0))))
    return f


def _calda_s(a):
    t = 0.0
    if a.get("eco"):
        t = max(t, 0.6 + a["eco"] / 40.0)
    if a.get("reverb"):
        t = max(t, 0.8 + a["reverb"] / 30.0)
    if a.get("cinema"):
        t = max(t, 1.0)
    if a.get("estadio"):
        t = max(t, 1.6)
    return min(t, 4.0)


def _ffmpeg_aplicar(x, filtros, calda_s):
    ff = _ffmpeg()
    if not filtros or not ff:
        return x
    pasta = tempfile.mkdtemp(prefix="fv2_fx_")
    try:
        ent, sai = os.path.join(pasta, "e.wav"), os.path.join(pasta, "s.wav")
        pad = np.zeros((int(calda_s * SR), 2), np.float32)
        _wav_escrever(np.concatenate([x, pad]) if len(pad) else x, ent)
        r = subprocess.run([ff, "-y", "-v", "error", "-i", ent, "-af", ",".join(filtros), sai], capture_output=True,
                           creationflags=0x08000000 if os.name == "nt" else 0)
        if r.returncode != 0 or not os.path.exists(sai):
            return x                                         # nunca perde a fala por causa de um efeito
        return _wav_ler(sai)
    finally:
        shutil.rmtree(pasta, ignore_errors=True)


def _pan_gains(p):
    th = (np.clip(p, -1, 1) + 1.0) * np.pi / 4.0
    return np.cos(th) * math.sqrt(2.0), np.sin(th) * math.sqrt(2.0)


def aplicar(x, a, sr=SR):
    """x: fala estéreo float32. a: atributos juntados (expressao.juntar). Devolve estéreo float32 (pode ser mais longa: cauda de eco e pausas)."""
    x = np.asarray(x, np.float32)
    if not a:
        return x
    if a.get("sussurro"):
        x = sussurrar(x)
    if a.get("respiro"):
        x = soprar(x, a["respiro"])
    filtros = _cadeia(a, sr)
    x = _ffmpeg_aplicar(x, filtros, _calda_s(a))
    n = len(x)
    t = np.arange(n) / sr
    if a.get("tremolo"):
        d = float(a["tremolo"]); f = 0.7 if d <= 0.3 else 5.5
        x = x * (1.0 - d * (0.5 + 0.5 * np.sin(2 * np.pi * f * t)))[:, None].astype(np.float32)
    rp = a.get("rampa")
    if rp and n > 1:
        u = np.linspace(0.0, 1.0, n)
        db = {"cresc": -12 + 12 * u, "decresc": -12 * u, "sumindo": -60 * (u * u * (3 - 2 * u)), "surgindo": -60 * (1 - u * u * (3 - 2 * u))}[rp]
        x = x * (10 ** (db / 20.0))[:, None].astype(np.float32)
    if a.get("pan") is not None and a["pan"] != "":
        if a["pan"] == "gira":
            p = np.sin(2 * np.pi * t / 8.0)
        else:
            p = np.full(n, float(a["pan"]))
        L, R = _pan_gains(p)
        mono = x.mean(axis=1)
        x = np.stack([mono * L, mono * R], axis=1).astype(np.float32)
    if a.get("db"):
        x = x * np.float32(10 ** (a["db"] / 20.0))
    ant, dep = int(a.get("pausa_antes", 0) * sr), int(a.get("pausa_depois", 0) * sr)
    if ant or dep:
        x = np.concatenate([np.zeros((ant, 2), np.float32), x, np.zeros((dep, 2), np.float32)])
    rep = int(a.get("repetir", 1) or 1)
    if rep > 1:
        gap = np.zeros((int(0.5 * sr), 2), np.float32)
        x = np.concatenate(sum([[x, gap] for _ in range(rep)], [])[:-1])
    return x.astype(np.float32)


# ------------------------------------------------------------------------------ sons sem voz
def _ruido_rosa(n, rng):
    b = rng.standard_normal(n)
    return _filtrar_fft(b, lo=20.0, hi=None) / np.maximum(1.0, np.sqrt(np.maximum(np.fft.rfftfreq(n, 1 / SR), 20.0)).mean()) if False else _rosa(n, rng)


def _rosa(n, rng):
    X = np.fft.rfft(rng.standard_normal(n))
    f = np.maximum(np.fft.rfftfreq(n, 1.0 / SR), 20.0)
    y = np.fft.irfft(X / np.sqrt(f), n)
    return y / (np.std(y) + 1e-9)


def som(nome, dur, a=None, semente=5):
    """Som sintetizado, estéreo float32 com `dur` segundos."""
    rng = np.random.default_rng(semente)
    n = int(max(0.3, dur) * SR)
    t = np.arange(n) / SR
    if nome == "sino":
        y = np.zeros(n)
        for j, (m, amp, dec) in enumerate([(1, 1.0, 13), (2.71, 0.5, 9), (5.15, 0.25, 6), (8.1, 0.12, 4)]):
            for bat in (0.0, 1.6 + j * 0.4):
                y += amp * np.sin(2 * np.pi * (196 * m + bat) * t) * np.exp(-t * (6.0 / dec)) * (1 - np.exp(-t * 400))
        y = y / (np.abs(y).max() + 1e-9) * 0.35
    elif nome in ("respiro", "suspiro"):
        r = _filtrar_fft(rng.standard_normal(n), lo=350.0, hi=5500.0 if nome == "respiro" else 3200.0)
        r = r / (np.std(r) + 1e-9)
        if nome == "respiro":
            env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.6
        else:
            env = (1 - np.exp(-t * 18)) * np.exp(-t * (3.0 / dur))
        y = r * env * 0.09
    elif nome == "batida":
        y = np.zeros(n)
        per = 60.0 / 70.0
        k = 0
        while k * per < dur:
            for off, fr, amp in ((0.0, 62.0, 1.0), (0.28, 48.0, 0.7)):
                i0 = int((k * per + off) * SR)
                m = min(n - i0, int(0.18 * SR))
                if m > 0:
                    tt = np.arange(m) / SR
                    y[i0:i0 + m] += amp * np.sin(2 * np.pi * fr * tt) * np.exp(-tt * 30)
            k += 1
        y = y / (np.abs(y).max() + 1e-9) * 0.4
    elif nome == "gota":
        m = int(0.12 * SR); tt = np.arange(m) / SR
        g = np.sin(2 * np.pi * (900 - 4500 * tt) * tt) * np.exp(-tt * 38)
        y = np.zeros(n); y[int(0.1 * SR):int(0.1 * SR) + m] = g
        for d, amp in ((0.35, 0.4), (0.7, 0.2)):
            i0 = int((0.1 + d) * SR)
            y[i0:i0 + m] += g[:max(0, min(m, n - i0))] * amp if i0 < n else 0
        y = y / (np.abs(y).max() + 1e-9) * 0.3
    elif nome == "ondas":
        r = _filtrar_fft(_rosa(n, rng), lo=60.0, hi=2500.0)
        env = 0.25 + 0.75 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 7.0 - 1.2)) ** 2
        y = r * env * 0.08
    elif nome == "vento":
        r = _filtrar_fft(_rosa(n, rng), lo=120.0, hi=1800.0)
        env = 0.4 + 0.6 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 5.3) * np.sin(2 * np.pi * t / 2.1 + 1))
        y = r * env * 0.07
    elif nome == "chuva":
        r = _filtrar_fft(rng.standard_normal(n), lo=1800.0, hi=9000.0)
        y = r / (np.std(r) + 1e-9) * 0.04 * (1 + 0.3 * rng.standard_normal(n).clip(-2, 2))
    elif nome == "om":
        y = (np.sin(2 * np.pi * 136.1 * t) * 0.5 + np.sin(2 * np.pi * 272.2 * t) * 0.18 + np.sin(2 * np.pi * 136.6 * t) * 0.3) * 0.22
        y *= np.minimum(1.0, np.minimum(t / 1.5, (dur - t) / 1.5)).clip(0, 1)
    else:                                                  # bruma
        y = _rosa(n, rng) * 0.025
    y = y.astype(np.float32)
    if nome not in ("om",):
        y *= np.minimum(1.0, np.minimum(t / 0.02, np.maximum(0.0, (dur - t) / 0.05))).astype(np.float32) if nome != "sino" else 1.0
    s = np.stack([y, y], axis=1).astype(np.float32)
    if a:
        a2 = {k: v for k, v in a.items() if k in ("db", "pan", "rampa", "eco", "reverb")}
        if a2:
            s = aplicar(s, a2)
    return s
