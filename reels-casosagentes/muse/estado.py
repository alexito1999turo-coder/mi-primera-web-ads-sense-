"""Documento de estado para Muse. PÚBLICO: Alex aceptó el 29/12/2026 que esté en este repositorio.
Nada de datos personales, claves, correos ni nombres de quien escribe en privado.
Uso: python3 muse/estado.py <volcado de «piezas» de la oficina, una por línea>  → muse/estado.md
Antes, poner al día las cifras y las tareas en muse/plantilla.md."""
import datetime, json, pathlib, sys
D = pathlib.Path(__file__).parent
MES = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
hoy = datetime.date.today()
desde = str(hoy - datetime.timedelta(3))
P = []
for l in open(sys.argv[1]):
    try:
        d = json.loads(l)
    except ValueError:
        continue
    x = d.get('data', {})
    if x and not x.get('viejo') and (not x.get('fecha') or x['fecha'] >= desde):
        P.append((x.get('fecha') or '9999', x))
P.sort(key=lambda a: a[0])


def e(x, r):
    if x['estado'] in ('idea', 'guion', 'produccion', 'cambios'):
        return x['estado']
    if r == 'ig':
        return x['estado']
    if r == 'li':
        return 'publicado' if x.get('urlli') else 'aprobado' if x.get('apli') else 'sin aprobar'
    if not x.get('ttt'):
        return 'no va'
    return 'publicado' if x.get('ptt') or x.get('urltt') else 'aprobado, lo publica Alex' if x.get('aptt') else 'sin aprobar'


T = '| Día | Pieza | Instagram | LinkedIn | TikTok |\n| --- | --- | --- | --- | --- |\n'
for a, x in P:
    T += f"| {'sin fecha' if a == '9999' else a[8:] + '/' + a[5:7]} | {x['titulo'].replace('|', '/')} | {e(x, 'ig')} | {e(x, 'li')} | {e(x, 'tt')} |\n"
s = (D / 'plantilla.md').read_text().replace('{{TABLA}}', T).replace('{{FECHA}}', f'{hoy.day} de {MES[hoy.month - 1]} de {hoy.year}')
(D / 'estado.md').write_text(s)
