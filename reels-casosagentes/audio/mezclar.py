"""Voz recolocada a compás + base y efectos sintetizados (sin música de terceros)."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parent.parent
g = json.loads(Path(sys.argv[1]).read_text()); salida = Path(sys.argv[2])
SR = 48000; N = int(g["duracion"] * SR); rng = np.random.default_rng(7)

def voz(s):
    af = f"atrim={s['de']}:{s['a']},asetpts=PTS-STARTPTS,atempo={g['tempo']}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", R / g["voz"], "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); f = int(.008 * SR)
    x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); return x

def poner(b, x, t, v=1.):
    i = int(t * SR)
    if i >= N: return
    n = min(len(x), N - i); b[i:i + n] += v * x[:n]

T = lambda d: np.arange(int(d * SR)) / SR
def paso(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)), len(x))
def bombo(): t = T(.32); return np.sin(2 * np.pi * (46 * t + 9 * (1 - np.exp(-t * 32)))) * np.exp(-t * 11)
def hat(): t = T(.06); return paso(rng.normal(0, 1, len(t)), 7000, 16000) * np.exp(-t * 75)
def palma(): t = T(.2); return paso(rng.normal(0, 1, len(t)), 900, 5000) * np.exp(-t * 24)
def bajo(f, d=.42): t = T(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t)) * np.minimum(1, t * 90) * np.exp(-t * 4.5)
def pluck(f): t = T(.5); return sum(np.sin(2 * np.pi * f * k * t) / k ** 1.6 * np.exp(-t * 7 * k) for k in (1, 2, 3, 4))
def golpe(): t = T(.7); return np.sin(2 * np.pi * (38 * t + 14 * (1 - np.exp(-t * 18)))) * np.exp(-t * 5.5) + .35 * paso(rng.normal(0, 1, len(t)), 200, 2600) * np.exp(-t * 26)
def barrido(d=.32): t = T(d); return paso(rng.normal(0, 1, len(t)), 700, 7000) * (t / d) ** 2.6
def timbre(d=.8): t = T(d); return (np.sin(2 * np.pi * 1330 * t) + .8 * np.sin(2 * np.pi * 1680 * t) + .3 * np.sin(2 * np.pi * 3100 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.minimum(1, (d - t) * 9) * np.minimum(1, t * 200)
def tic(f=2300): t = T(.03); return np.sin(2 * np.pi * f * t) * np.exp(-t * 170)
def lapiz(d=.5): t = T(d); return paso(rng.normal(0, 1, len(t)), 2500, 8000) * np.abs(np.sin(2 * np.pi * 7 * t)) ** .6 * np.minimum(1, (d - t) * 8)

v = np.zeros(N); m = np.zeros(N); fx = np.zeros(N)
for s in g["segmentos"]: poner(v, voz(s), s["en"])
b = 60 / g["bpm"]; e = g["escenas"]
raices = [55, 55, 43.65, 49]
for i in range(int(g["duracion"] / b)):
    t = i * b; f = raices[(i // 4) % 4]
    corte = e["ojo"] <= t < e["pregunta"]          # la base se calla en la advertencia
    if not corte:
        poner(m, bombo(), t, .85); poner(m, bajo(f), t + b / 2, .5)
        poner(m, hat(), t + b / 2, .22); poner(m, hat(), t + 3 * b / 4, .1)
        if i % 2: poner(m, palma(), t, .3)
    if t >= e["total"] and not corte:
        for k, mul in ((0, 4), (.75, 6), (1.5, 4.756 if (i // 4) % 4 < 2 else 5.04)):
            if i % 2 == 0: poner(m, pluck(f * mul), t + k * b, .13)
for t in list(e.values())[1:] + [e["llamada"] + 1.25, e["llamada"] + 3.25]:
    poner(fx, golpe(), t, .55); poner(fx, barrido(), t - .32, .3)
poner(fx, golpe(), .8, .45); poner(fx, golpe(), 2.6, .5)
for k in range(30): poner(fx, tic(1500 + 40 * k), e["total"] + .4 + 2.35 * k / 30, .1)
for k in range(18): poner(fx, tic(2600), 7.55 + .75 * (k / 18) ** .8, .13)
poner(fx, timbre(.55), e["llamada"] + .02, .2); poner(fx, timbre(.45), e["llamada"] + .7, .17)
for k in range(3): poner(fx, tic(1900 + 300 * k), e["llamada"] + 2.5 + .12 * k, .25)
poner(fx, lapiz(), e["llamada"] + 3.75, .2); poner(fx, golpe(), 15.98, .4)

# la base baja cuando habla la voz
env = np.convolve(np.abs(v), np.ones(4800) / 4800, "same"); duck = 1 - .62 * np.clip(env / .05, 0, 1)
duck = np.convolve(duck, np.ones(3600) / 3600, "same")
mix = v / np.abs(v).max() * .9 + .21 * m * duck + .46 * fx * (.25 + .75 * duck)
hab = env > .02; db = lambda x: 20 * np.log10(np.sqrt(np.mean(x[hab] ** 2)))
print(f"voz sobre fondo: {db(v / np.abs(v).max() * .9) - db(.21 * m * duck + .46 * fx * (.25 + .75 * duck)):.1f} dB")
f = int(.5 * SR); mix[-f:] *= np.linspace(1, 0, f)
mix = np.tanh(mix * .95)
tmp = salida.with_suffix(".tmp.wav")
with wave.open(str(tmp), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), "-ac", "2", salida], check=True); tmp.unlink()
