"""Copia de los casos de la web para la oficina (solo lectura; manda el repositorio casos-ia).
Uso: python3 espejo.py <ruta a casos-ia> <carpeta de salida>  → espejo-a.json y espejo-b.json
Se suben a la base de datos de la oficina en espejo/a y espejo/b."""
import json, os, subprocess, sys
repo, out = sys.argv[1:3]
d = json.load(open(f'{repo}/src/data/casos.json'))
L = d if isinstance(d, list) else d['casos']
com = subprocess.check_output(['git', '-C', repo, 'rev-parse', '--short', 'HEAD'], text=True).strip()
os.makedirs(out, exist_ok=True)
m = (len(L) + 1) // 2
for n, p in (('a', L[:m]), ('b', L[m:])):
    s = json.dumps({'casos': p, 'commit': com}, ensure_ascii=False, separators=(',', ':'))
    assert len(s.encode()) < 250_000, 'demasiado grande: hay que partirlo en más documentos'
    open(f'{out}/espejo-{n}.json', 'w').write(s)
    print(n, len(p), len(s.encode()))
