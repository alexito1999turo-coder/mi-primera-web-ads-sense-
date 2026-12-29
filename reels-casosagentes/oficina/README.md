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

## Historias

Dos al día, además del reel que Alex comparte a mano (eso alimenta los destacados y sí lleva enlace al reel).

- La primera pide una respuesta fácil sobre el tema del día (A o B, SÍ o NO, una cifra). La segunda da algo útil: la solución o una lista de tres.
- `historias/semana.json` → `node historias/generar.cjs historias/semana.json` → `historias/<id>.jpg`, 1080x1920. Zona de texto entre y 270 y 1600. Mismos seis fondos, objetos y sombra morada.
- Por la API salen sin encuesta, enlace ni destacado. Las guías se piden comentando en el reel, no contestando a la historia: las respuestas a historias las lee Alex.
- Ficha en `historias/h-<id>`: `texto`, `pide`, `fecha`, `hora`, `auto: true`, `media.p`, `ver` (sha1[:10] del jpg) y `estado` pendiente → aprobada → publicada. Vista previa en `media/h-<id>.jpg`, 540 px.
- La rutina del domingo prepara también las 14 de la semana y las deja en «pendiente». Nada de cifras ni casos inventados.
- **Con encuesta (`manual: true`, `auto: false`)**: toda historia con opciones cerradas la sube Alex con la pegatina de encuesta. La imagen va sin casillas dibujadas ni petición, con hueco libre entre y 660 y 1000. `opciones` lleva los textos de la encuesta. 25 minutos antes de su hora se le manda aquí la imagen y las opciones (Alex lo pidió el 28/12). No se publica por API.
- Los avisos de las historias manuales se programan con `send_later` (nombre «Historia con encuesta: …») al preparar la semana. Si Alex cambia la hora en la oficina, se reprograma.

## TikTok

Alex lo pidió el 28/12/2026: los mismos reels, sin contenido aparte. Prueba de 30 días.

- Campos de la pieza: `tt` (hora, una hora después de Instagram), `ttt` (texto; vacío = no se publica allí), `urltt`. `meta/redes.tiktok` pasa a `true` cuando la cuenta está conectada y probada; hasta entonces no se publica nada.
- Cuenta: Composio `tiktok_yook-coggle`, usuario `casosagentes.es`. Probado el 28/12: la app de Composio no puede publicar en público (`unaudited_client_can_only_post_to_private_accounts`), así que el vídeo se deja en la bandeja y Alex lo publica.
- `TIKTOK_UPLOAD_VIDEO` falla con 404 al subir. Funciona en dos pasos desde el workbench: `proxy_execute("POST","/v2/post/publish/inbox/video/init/","tiktok",body={"source_info":{"source":"FILE_UPLOAD","video_size":n,"chunk_size":n,"total_chunk_count":1}})`, después `PUT` del archivo a `upload_url` con `Content-Range: bytes 0-(n-1)/n`, y `TIKTOK_FETCH_PUBLISH_STATUS` hasta `SEND_TO_USER_INBOX` (30-60 s).
- El archivo es `publicar/tiktok/<id>.mp4`. A la bandeja no llegan ni el texto ni la portada: se mandan a Alex en el aviso (texto, elegir como portada el último fotograma, activar «Contenido generado por IA»).
- La cuenta de TikTok de Metricool es de otro proyecto: no usarla nunca.
- Los reels con guía por palabra no van a TikTok hasta que la guía esté en casosagentes.es, porque allí no se puede entregar por mensaje.

## Comentarios en LinkedIn

La cuenta conectada no tiene permiso para leerlos (403), pero sí para responder. Se leen con `GETANYAPI_LINKEDIN_POST_COMMENTS` (menos de un céntimo por lectura) y se responden con `LINKEDIN_CREATE_COMMENT_ON_POST` (`parent_comment` = urn del comentario). Solo se responde cuando Alex lo pide, y con datos comprobados en la fuente.
- Portada en TikTok: `python3 publicar/tiktok.py <id> <salida.mp4>` añade la portada 0,5 s al final e imprime el valor de `video_cover_timestamp_ms`. Se sube ese archivo, no el original; los candados se comprueban sobre el original.
- Perfil: foto `feed/avatar-amarillo.png` (de `feed/logo.svg`) y portada rectangular `feed/portada-perfil.png`.

## Redes separadas (28/12/2026)

Cada pieza se aprueba por red, con su día y su hora. El vídeo es el mismo.

| Red | Hora | Texto | Día propio (si falta, `fecha`) | Aprobación | Publicada |
| --- | --- | --- | --- | --- | --- |
| Instagram | `ig` | `tig` | `fecha` | `estado` «aprobado» y `aprobado.ver` = `ver` | `url`, `estado` «publicado» |
| LinkedIn | `li` | `tli` | `fli` | `apli.ver` = `ver` | `urlli` |
| TikTok | `tt` | `ttt` | `ftt` | `aptt.ver` = `ver` | `btt` (enviada a la app), `ptt` o `urltt` |

- Si `apli` no existe y `aprobado.at` es anterior a 2026-12-28T22:45Z, la aprobación vale también para LinkedIn: entonces se aprobaban juntas. `apli: null` significa quitada.
- `estado` idea, guion, produccion o cambios manda sobre las tres: no se publica en ninguna.
- `estado` pasa a «publicado» cuando sale en Instagram, aunque falte LinkedIn. Claude nunca escribe `aprobado`, `apli` ni `aptt`.
- `meta/redes.cuentas` alimenta «Tus tres cuentas» de la portada (`seg` = seguidores; vacío si no se sabe).

## Web (casosagentes.es)

Alex pidió el 28/12/2026 gestionar la web desde la oficina. Manda el repositorio `casos-ia` (clon en `/home/user/casos-ia`; si no está, `add_repo` con access push). Antes de tocarlo, leer su `EDITORIAL.md` y `AGENTS.md`.

- `espejo/a` y `espejo/b`: copia de solo lectura de `src/data/casos.json`. Se rehace con `python3 oficina/espejo.py /home/user/casos-ia oficina/tmp-w` después de cada publicación y se sube con `set` e `ifVersion`.
- `cweb/<slug>`: lo que Alex cambia. `prop` lleva solo los campos cambiados; `estado`: investigar, propuesto, cola, retirar, error; `nota` se ve en la ficha.
- `meta/web`: `fecha`, `indexadas`, `total`, `findex`, `clics` e `imp` (28 días, Search Console), `semanas [{s,i}]`, `avisos [{g,t,d}]`.

Órdenes (`pieza` = slug):

- `web-nuevo`: abrir la fuente, aplicar las reglas de publicación de `EDITORIAL.md`, comprobar que no está ya y escribir en `cweb/<id>` la ficha completa en `prop` (también `slug`, `herramientas`, `tituloSeo`, `descripcionSeo`) con `estado: propuesto`. Si no cumple, `estado: error` y el motivo en `nota`. No se publica nada.
- `web-caso`: es el sí de Alex para publicar ese caso. `git pull`, aplicar `prop` a `casos.json` (en uno nuevo, añadirlo al final con `publicado` de hoy), `node scripts/validar-casos.mjs`, build, `node scripts/check-links.mjs`, línea en `STATE.md`, commit y push a `main`. El despliegue sale solo: comprobar que «Desplegar CasosAgentes» acaba bien y que la ficha se ve. Después, rehacer el espejo y borrar `cweb/<slug>`. Si algo falla, no se hace push: `estado: error` con el motivo.
- `web-retirar`: igual, quitando el caso, revisando antes qué guías o páginas lo enlazan.
- `metricas` actualiza también `meta/web`.

Diseño, páginas legales y configuración no se tocan sin un sí expreso de Alex.

Visitas: `python3 oficina/visitas.py` (Cloudflare Web Analytics; la clave de solo lectura la pone el proxy en `api.cloudflare.com`). Va a `meta/web.vis {n, es, desde, hasta, origen, paises, top, nota}`. Mide 1 de cada 10 y la API solo devuelve los últimos días: decir siempre que es aproximado y desde cuándo.
