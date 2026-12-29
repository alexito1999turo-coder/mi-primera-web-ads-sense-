"""Visitas de casosagentes.es en Cloudflare Web Analytics (solo lectura).
La clave la pone el proxy del entorno en api.cloudflare.com; aquí no se guarda ninguna.
Uso: python3 visitas.py  → JSON con los últimos 28 días"""
import datetime, json, subprocess
CUENTA = '5d4153635bc130f4ad99f2d548831e2a'
hoy = datetime.date.today()


def gql(q):
    r = subprocess.run(['curl', '-sS', '-m', '25', 'https://api.cloudflare.com/client/v4/graphql', '-H', 'Content-Type: application/json',
                        '--data', json.dumps({'query': q})], capture_output=True, text=True).stdout
    d = json.loads(r)
    if d.get('errors'):
        raise SystemExit(json.dumps(d['errors'], ensure_ascii=False)[:600])
    return d['data']['viewer']['accounts'][0]


def rango(a, b):
    return f'filter:{{AND:[{{date_geq:"{a}"}},{{date_leq:"{b}"}},{{bot:0}}]}}'


def grupo(dim, a, b, n=15, orden='sum_visits_DESC'):
    d = f'dimensions{{m:{dim}}}' if dim else ''
    o = f',orderBy:[{orden}]' if dim else ''
    return gql(f'{{viewer{{accounts(filter:{{accountTag:"{CUENTA}"}}){{g:rumPageloadEventsAdaptiveGroups({rango(a, b)},limit:{n}{o}){{count sum{{visits}} {d}}}}}}}}}')['g']


if __name__ == '__main__':
    a, b = hoy - datetime.timedelta(27), hoy
    s = {'desde': str(a), 'hasta': str(b)}
    t = grupo('', a, b, 1)
    s['visitas'], s['paginas'] = (t[0]['sum']['visits'], t[0]['count']) if t else (0, 0)
    for k, dim, n in (('webs', 'requestHost', 5), ('origen', 'refererHost', 12), ('top', 'requestPath', 15), ('paises', 'countryName', 8), ('disp', 'deviceType', 4)):
        s[k] = [[x['dimensions']['m'], x['sum']['visits'], x['count']] for x in grupo(dim, a, b, n)]
    s['dias'] = [[x['dimensions']['m'], x['sum']['visits'], x['count']] for x in grupo('date', a, b, 40, 'date_ASC')]
    print(json.dumps(s, ensure_ascii=False, indent=1))
