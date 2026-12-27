"""Candado contra repeticiones. Falla si un caso del calendario ya se contó en cualquier red o sale dos veces.
Uso: python3 publicar/comprobar.py            comprueba la cola
     python3 publicar/comprobar.py --hecho <id> <red> <fecha>   apunta una publicación hecha"""
import json, sys
from pathlib import Path
P = Path(__file__).parent; H = json.loads((P / "historial.json").read_text()); C = json.loads((P / "calendario.json").read_text())
if "--hecho" in sys.argv:
    i, red, fecha = sys.argv[2:5]; e = next(x for x in C["entradas"] if x["id"] == i)
    H.setdefault(e["caso"], []).append([fecha, red, "reel"]); e.setdefault("publicado", {})[red] = fecha
    (P / "historial.json").write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n"); (P / "calendario.json").write_text(json.dumps(C, ensure_ascii=False, indent=1) + "\n"); sys.exit()
vistos, mal = {}, []
for e in C["entradas"]:
    if e.get("publicado"): continue                 # la propia pieza a medio publicar no cuenta como repetida
    c = e["caso"]
    if c in H: mal.append(f"{e['fecha']} {e['id']}: el caso {c} ya se contó → {H[c]}")
    if c in vistos: mal.append(f"{e['fecha']} {e['id']}: mismo caso que {vistos[c]}")
    vistos[c] = e["id"]
print("\n".join(mal) or f"Sin repeticiones: {len(vistos)} piezas, {len(H)} casos ya contados."); sys.exit(bool(mal))
