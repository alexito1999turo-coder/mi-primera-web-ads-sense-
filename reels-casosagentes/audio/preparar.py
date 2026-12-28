"""Calcula cortes de voz, escenas, tiempos y efectos de un reel corto a partir de sus frases.
Uso: python3 audio/preparar.py guiones/<id>.json   (necesita audio/<id>.mp3 y audio/<id>.words.json)
En `frases`, cada «|» marca una palabra que dispara algo en pantalla:
  gancho: [cambio] giro · dato: inicio de cuenta, fin de cuenta, línea final · ojo: a, b, matiz · reto: b, c, golpe, etiqueta"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parent.parent; p = Path(sys.argv[1]); g = json.loads(p.read_text()); T = g["tempo"]; SR = 16000
W = json.loads((R / f"audio/{g['id']}.words.json").read_text()); mp3 = f"audio/{g['id']}.mp3"
import re
mal = [f for f in g["frases"].values() if re.search(r"\bIAs?\b", f)]
assert not mal, f"La voz pronuncia mal «IA»: escribe «inteligencia artificial» o la herramienta. {mal}"
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", R / mp3, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
rms = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same"))
def silencio(a, b):                       # punto más callado entre dos palabras
    i, j = int(a * SR), max(int(b * SR), int(a * SR) + 10); return (i + int(np.argmin(rms[i:j]))) / SR
esc = ["gancho", "dato", "ojo", "reto"]; k = 0; tramos = []
for e in esc:
    toks, marcas = [], []
    for w in g["frases"][e].replace("|", " | ").split():
        if w == "|": marcas.append(k + len(toks))
        else: toks.append(w)
    for t, w in zip(toks, W[k:k + len(toks)]):
        assert t.strip("¿?.,:;").lower() == w["text"].strip("¿?.,:;").lower(), (e, t, w["text"])
    tramos.append((k, k + len(toks), marcas)); k += len(toks)
assert k == len(W), (k, len(W))
cortes = [0.0] + [silencio((W[a - 1]["start"] + W[a - 1]["end"]) / 2, W[a]["start"] + .04) for a, _, _ in tramos[1:]] + [len(x) / SR]
g["segmentos"], g["escenas"], rel, en = [], {}, {}, 0.0
for i, e in enumerate(esc):
    a, b, m = tramos[i]; de = max(cortes[i], W[a]["start"] - .06); fin = cortes[i + 1]
    audible = np.nonzero(rms[int(de * SR):int(fin * SR)] > .012)[0]; cola = de + audible[-1] / SR + .08
    fin = min(fin, cola); g["segmentos"].append({"voz": mp3, "de": round(de, 3), "a": round(fin, 3), "en": en}); g["escenas"][e] = en
    rel[e] = [round((W[q]["start"] - de) / T - .06, 2) for q in m]; dur = (fin - de) / T
    if i < 3: en = math.ceil((en + dur - .1) / .5) * .5
g["duracion"] = math.ceil((en + dur + .75) / .5) * .5
if "mundo" in g:                          # mundo propio: tiempos y efectos se escriben a mano; aquí, la chuleta
    for w in W:
        for q in g["segmentos"]:
            if q["de"] - .06 <= w["start"] < q["a"]: print(f"{w['text']}@{q['en'] + (w['start'] - q['de']) / T:.2f}", end=" "); break
    p.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n"); print("\n", g["duracion"], g["escenas"]); sys.exit()
G, D, O, X = (rel[e] for e in esc)
g["gancho"].update(t2=G[0], t3=G[-1]); g["dato"]["t"] = [.12, *D]; g["ojo"]["t"] = O; g["reto"]["t"] = [.02, *X]
g["duracion"] = math.ceil((en + dur + .75) / .5) * .5; E = g["escenas"]; ob = g["gancho"]["objeto"]
g["efectos"] = [["golpe", 0, .45], *([["timbre", 0, .3], ["timbre", .62, .24]] if ob == "telefono" else [["reloj", 0, .28, max(.5, round(G[-1], 1))]] if ob == "reloj" else []),
    *([["timbre", E["gancho"] + G[-1] + .5, .28]] if g["gancho"]["objeto2"] == "telefono" != ob else []), ["golpe", G[-1] + .6, .65],
    ["cuenta", E["dato"] + D[0], .11, max(.3, round(D[1] - D[0], 2))], ["golpe", E["dato"] + D[1], .45], ["golpe", E["ojo"] + O[1], .45], ["tic", E["ojo"] + O[2], .3],
    ["golpe", E["reto"] + X[2], .7], ["barrido", g["duracion"] - .34, .3]]
p.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n")
print(g["id"], g["duracion"], E, rel)
