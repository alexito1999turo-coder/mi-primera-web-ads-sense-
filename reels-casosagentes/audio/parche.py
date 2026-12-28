"""Cambia una frase ya grabada por otra toma y recoloca voz, efectos e imagen sin rehacer el reel.
Uso: python3 audio/parche.py <id> <escena> <i> <j> <toma> <m> <n>   sustituye las palabras i..j-1 del reel por las m..n-1 de audio/<toma>"""
import json, math, sys
from difflib import SequenceMatcher
from pathlib import Path
R = Path(__file__).resolve().parent.parent
def nor(w): return w["text"].strip("¿?.,:;").lower()
def parchear(id, cambios):                          # cambios: {escena: (i, j, toma, m, n)}
    p = R / f"guiones/{id}.json"; g = json.loads(p.read_text()); T = g["tempo"]
    base = json.loads((R / f"audio/{id}.words.json").read_text()); esc = list(g["escenas"]); seg = g["segmentos"]
    A = [[0, 0]]; S = []; corr = 0.0
    for e, q in zip(esc, seg):
        ini = q["en"] + corr; ks = [k for k, w in enumerate(base) if q["de"] - .06 <= w["start"] < q["a"]]
        viejo = {k: q["en"] + (base[k]["start"] - q["de"]) / T for k in ks}
        g["escenas"][e] = ini
        if q["en"] > 0: A.append([q["en"], ini])
        if e not in cambios: S.append({**q, "en": ini}); continue
        i, j, toma, m, n = cambios[e]; W = json.loads((R / f"audio/{toma}.words.json").read_text())
        partes = [(q["voz"], base, [k for k in ks if k < i]), (f"audio/{toma}.mp3", W, list(range(m, n))), (q["voz"], base, [k for k in ks if k >= j])]
        t = ini; nuevo = []; prev = None
        for voz, L, kk in partes:
            if not kk: continue
            de = max(0, L[kk[0]]["start"] - .05); a = min(L[kk[-1]]["end"] + .08, L[kk[-1] + 1]["start"] - .02 if kk[-1] + 1 < len(L) else 1e9)
            if voz == q["voz"] and kk[-1] == ks[-1]: a = q["a"]
            if voz == q["voz"] and kk[0] == ks[0]: de = q["de"]
            if prev is not None: t += .1
            S.append({"voz": voz, "de": round(de, 3), "a": round(a, 3), "en": round(t, 3)})
            nuevo += [(nor(L[k]), t + (L[k]["start"] - de) / T) for k in kk]; t += (a - de) / T; prev = 1
        for b in SequenceMatcher(None, [nor(base[k]) for k in ks], [x[0] for x in nuevo], False).get_matching_blocks():
            for z in range(b.size):
                v, u = viejo[ks[b.a + z]], nuevo[b.b + z][1]
                if v > A[-1][0] + .05 and u > A[-1][1]: A.append([round(v, 3), round(u, 3)])
        fin = q["en"] + (q["a"] - q["de"]) / T; corr += max(0, math.ceil((t - ini - (fin - q["en"]) - .12) / .5) * .5) if t - ini > fin - q["en"] else 0
    D = g["duracion"]; A.append([D - .32, D - .32 + corr]); A = [A[0]] + [x for k, x in enumerate(A[1:]) if x[0] > A[k][0] and x[1] > A[k][1]]
    def f(t):
        k = next((k for k, x in enumerate(A) if x[0] > t), None)
        if k is None: return t + A[-1][1] - A[-1][0]
        return t if k == 0 else A[k-1][1] + (t - A[k-1][0]) * (A[k][1] - A[k-1][1]) / (A[k][0] - A[k-1][0])
    g["segmentos"] = S; g["efectos"] = [[x[0], round(f(x[1]), 3), *x[2:]] for x in g["efectos"]]; g["duracion"] = D + corr
    p.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n")
    h = R / f"hyperframes/m-{id}.html"; s = h.read_text(); assert "desplaza(" not in s
    s = s.replace(f'data-duration="{D}"', f'data-duration="{D + corr}"').replace('<script src="assets/mundo.js"></script>', f'<script src="assets/mundo.js"></script>\n<script>desplaza({json.dumps(A)})</script>'); h.write_text(s)
    print(id, D, "→", D + corr, A)
if __name__ == "__main__": a = sys.argv; parchear(a[1], {a[2]: (int(a[3]), int(a[4]), a[5], int(a[6]), int(a[7]))})
