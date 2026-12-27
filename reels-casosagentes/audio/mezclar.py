"""Voz recolocada a compás + base y efectos sintetizados (sin música de terceros)."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parent.parent
g = json.loads(Path(sys.argv[1]).read_text()); salida = Path(sys.argv[2])
SR = 48000; N = int(g["duracion"] * SR); rng = np.random.default_rng(7)

def voz(s):
    af = f"atrim={s['de']}:{s['a']},asetpts=PTS-STARTPTS,atempo={g['tempo']}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", R / s["voz"], "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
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
def sello(): t = T(.4); return 1.2 * np.sin(2 * np.pi * (70 * t + 6 * (1 - np.exp(-t * 60)))) * np.exp(-t * 17) + .7 * paso(rng.normal(0, 1, len(t)), 300, 3500) * np.exp(-t * 60)
def campana(d=2.2, f=392): t = T(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.1 + k * .6)) for k, a in ((.5, .5), (1, 1), (1.19, .6), (1.56, .45), (2, .5), (2.74, .3), (3.76, .2))) * .5
def burbuja(f=520): t = T(.09); return np.sin(2 * np.pi * (f * t + 3800 * t * t)) * np.exp(-t * 30) * np.minimum(1, t * 600)
def rasgar(d=.22): t = T(d); return paso(rng.normal(0, 1, len(t)), 1800, 9500) * (.4 + .6 * np.abs(rng.normal(0, 1, len(t)))) * np.minimum(1, t * 60) * np.minimum(1, (d - t) * 18)
def silbato(d=.5): t = T(d); return np.sin(2 * np.pi * (2350 * t + 5 * np.sin(2 * np.pi * 34 * t))) * np.minimum(1, t * 80) * np.minimum(1, (d - t) * 14) * .6
def metal(): t = T(.6); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((311, 9), (787, 12), (1290, 16), (2140, 22))) * .4 + .8 * golpe()[:len(t)]
def tecla(): t = T(.04); return paso(rng.normal(0, 1, len(t)), 1200, 7000) * np.exp(-t * 130)
def foto(): t = T(.14); return paso(rng.normal(0, 1, len(t)), 1500, 9000) * (np.exp(-t * 90) + .8 * np.exp(-np.abs(t - .075) * 160))
def serie(notas, d):
    x = np.zeros(int((d + .1) * SR))
    for t0, n in notas: i = int(t0 * SR); x[i:i + len(n)] += n
    return x
def cuenta(d): return serie([(d * k / 30, tic(1500 + 40 * k)) for k in range(30)], d)
def reloj(d): return serie([(k / 8, tic(1250 if k % 2 else 1800)) for k in range(int(d * 8))], d)
def lapiz(d=.5): t = T(d); return paso(rng.normal(0, 1, len(t)), 2500, 8000) * np.abs(np.sin(2 * np.pi * 7 * t)) ** .6 * np.minimum(1, (d - t) * 8)

v = np.zeros(N); m = np.zeros(N); fx = np.zeros(N)
def nivel(x): y = np.abs(x); return np.sqrt(np.mean(x[y > .02] ** 2))
nivel_voz = {}                                      # iguala tomas grabadas en archivos distintos
for s in g["segmentos"]: nivel_voz.setdefault(s["voz"], []).append(voz(s))
nivel_voz = {k: nivel(np.concatenate(x)) for k, x in nivel_voz.items()}
for s in g["segmentos"]: poner(v, voz(s) * .15 / nivel_voz[s["voz"]], s["en"])
b = 60 / g["bpm"]; e = g["escenas"]
# cada reel puede llevar su propia base: notas, dibujo rítmico y timbre
M = {"raices": [55, 55, 43.65, 49], "bombo": "1111", "palma": "0101", "hat": "0101", "bajo": "0101", "arpegio": [4, 6, 5], "timbre": "pluck", "brillo": .13, **g.get("musica", {})}
def marimba(f): t = T(.4); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 3.9 * f * t) * np.exp(-t * 30)) * np.exp(-t * 11)
def ocho(f): t = T(.16); return np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 14) * .45
def cristal(f): t = T(1.1); return (np.sin(4 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 5.4 * f * t)) * np.exp(-t * 4.5) * .7
def cuerda(f): t = T(.3); return (2 * ((f * t) % 1) - 1) * np.exp(-t * 13) * .5
def contrabajo(f): t = T(.45); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .25 * np.sin(6 * np.pi * f * t)) * np.exp(-t * 6)
def organo(f): t = T(.24); return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1), (2, .7), (3, .45), (4, .3), (6, .15))) * np.minimum(1, t * 300) * np.minimum(1, (.24 - t) * 30) * .4
son = dict(organo=organo, pluck=pluck, marimba=marimba, ocho=ocho, cristal=cristal, cuerda=cuerda, contrabajo=contrabajo)[M["timbre"]]
for i in range(int(g["duracion"] / b)):
    t = i * b; f = M["raices"][(i // 4) % len(M["raices"])]; q = i % 4
    corte = e["ojo"] <= t < min(e["reto"], e["ojo"] + 2.5)          # la base se calla en la advertencia
    if corte: continue
    if M["bombo"][q] == "1": poner(m, bombo(), t, .85)
    if M["bajo"][q] == "1": poner(m, bajo(f), t + b / 2, .5)
    else: poner(m, bajo(f), t, .3)
    if M["hat"][q] == "1": poner(m, hat(), t + b / 2, .22); poner(m, hat(), t + 3 * b / 4, .1)
    if M["palma"][q] == "1": poner(m, palma(), t, .3)
    if t >= e["dato"] or "musica" in g:
        for k, mul in enumerate(M["arpegio"]): poner(m, son(f * mul), t + k * b / len(M["arpegio"]), M["brillo"])

for t in [] if "musica" in g else list(e.values())[1:]: poner(fx, golpe(), t, .55); poner(fx, barrido(), t - .32, .3)
for n, t, vol, *d in g["efectos"]: poner(fx, globals()[n](*d), t, vol)

# la base baja cuando habla la voz
env = np.convolve(np.abs(v), np.ones(4800) / 4800, "same"); duck = 1 - .62 * np.clip(env / .05, 0, 1)
duck = np.convolve(duck, np.ones(3600) / 3600, "same")
mix = v / np.abs(v).max() * .9 + .21 * m * duck + .46 * fx * (.25 + .75 * duck)
hab = env > .02; db = lambda x: 20 * np.log10(np.sqrt(np.mean(x[hab] ** 2)))
print(f"voz sobre fondo: {db(v / np.abs(v).max() * .9) - db(.21 * m * duck + .46 * fx * (.25 + .75 * duck)):.1f} dB")
f = int(.06 * SR); mix[-f:] *= np.linspace(1, 0, f)
mix = np.tanh(mix * .95)
tmp = salida.with_suffix(".tmp.wav")
with wave.open(str(tmp), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype("<i2").tobytes())
lufs = float(subprocess.run(["ffmpeg", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split()[0])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={-12.9 - lufs}dB,alimiter=limit=0.8:level=false", "-ar", str(SR), "-ac", "2", salida], check=True); tmp.unlink()
