# Oficina de contenido

Página privada de Alex: https://claude.ai/artifact/4ouJHPqvn38xJ7S96gQe2P · slug `1ed7dbf2-c7d9-4c43-996b-a1a2cd19562c`

`index.html`, `oficina.css` y `oficina.js` son la página; `media/` lleva las vistas previas (540 px). Los datos viven en la base del artifact.
**Lo que se publica lo decide la oficina**, no `calendario.json`, que queda como registro y candado contra repeticiones.

| Colección | Qué guarda |
| --- | --- |
| `piezas` | `titulo` (gancho inicial), `gfin`, `pilar`, `circulo`, `formato`, `fecha`, `li`, `ig`, `tig`, `tli`, `nota`, `media {v,p,i[]}`, `ver`, `estado`, `aprobado {at,ver}`, `cambio`, `met`, `url`, `urlli`, `historial [{at,t}]` |
| `ordenes` | `tipo` (cambios, publicar, producir, metricas, mensaje), `texto`, `pieza`, `estado` (pendiente, en marcha, hecha, error), `respuesta`, `at` |
| `tareas`, `historias`, `referentes`, `ganchos`, `patrocinios`, `dinero`, `meta/estrategia` | Lo que su nombre dice |

Estados de una pieza: idea → guion → produccion → pendiente → aprobado → publicado, y cambios cuando Alex los pide.

- `ver` son los 10 primeros caracteres del sha1 de `publicar/<id>.mp4`. Si el vídeo cambia, cambia `ver` y hay que aprobar otra vez.
- Claude **nunca** escribe `aprobado`. Solo Alex, desde la página o con un mensaje suyo en el chat.
- Para dejar una pieza lista: vídeo, portada y textos en `publicar/`; vista previa en `media/<id>.mp4` y `.jpg`
  (`ffmpeg -vf scale=540:-2 -crf 29 -movflags +faststart`); subirla con `publish_files` (modo patch) y después escribir la ficha en `pendiente`.
- Escrituras con `ifVersion` y `update` o `merge`: Alex puede estar editando la misma ficha.
- Los botones escriben la orden y avisan con `fire_trigger` a `trig_017t1TYYV4MNf5iouuqLf31r`.
- `sembrar.py` generó las fichas iniciales. No se vuelve a ejecutar: pisaría lo que Alex haya cambiado.
