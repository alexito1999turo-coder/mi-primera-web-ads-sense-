# Reels de CasosAgentes

Un reel = un JSON en `guiones/`. Todos comparten plantilla: mismas escenas, tipografía, colores y transiciones.

## Reglas fijas

1. **Gancho al abrir.** El primer fotograma ya se lee entero y habla del espectador o de un choque de cifras. Nada de presentaciones.
2. **Reto al cerrar.** Algo que hacer hoy o que responder, nunca un «síguenos». Después, vuelta al primer fotograma: el reel se repite sin corte.
3. **Mismo estilo siempre.** Seis escenas, en este orden: `gancho`, `dato`, `contraste`, `como`, `ojo`, `reto`.
4. **La cifra se comprueba en la fuente** y la escena `ojo` dice qué no demuestra y quién lo cuenta.

| Escena | Motor |
| --- | --- |
| `gancho`, `como` | HyperFrames (`hyperframes/*.html`) |
| `dato`, `contraste`, `ojo`, `reto`, portada y montaje | Remotion (`remotion/src/Reel.tsx`) |
| Voz a compás, base y efectos sintetizados | `audio/mezclar.py` (numpy + ffmpeg) |

```bash
npm i -g hyperframes && (cd remotion && npm i) && pip install numpy
HF=hyperframes ./montar.sh guiones/adrihosan.json   # → salida/adrihosan.mp4 y portada
```

## Reel corto (el formato diario)

Cuatro escenas: `gancho`, `dato`, `ojo`, `reto`. Escribe `frases` en el guion, con «|» donde algo deba saltar en pantalla,
genera la voz en `audio/<id>.mp3` y los tiempos por palabra en `audio/<id>.words.json`, y lanza:

```bash
python3 audio/preparar.py guiones/<id>.json   # calcula cortes, escenas, tiempos y efectos
./montar.sh guiones/<id>.json
```

`publicar/calendario.json` es la cola: qué sale cada día, a qué hora en cada red y si está aprobado. Junto a cada vídeo,
`<id>.txt` es el texto de Instagram, `<id>.li.txt` el de LinkedIn y `<id>-portada.jpg` la portada.

## Reel largo

Para otro caso: copia un JSON, cambia textos y datos, y pon la voz nueva en `audio/`. En `segmentos`, `de`/`a` son
segundos de la voz original (corta siempre en un silencio) y `en`, el segundo del reel. Los tiempos `t` de cada escena
son relativos a su inicio y siguen a la voz. Los cortes van a 120 BPM: múltiplos de 0,5 s.

La escena `como` es la única propia de cada tipo de caso: `como-reserva` (hostelería) y `como-ficha` (tienda online).
Un sector nuevo necesita sus recortes y, si hace falta, su `como-*.html`.

Remotion es gratis para particulares y empresas de hasta 3 personas. HyperFrames es Apache 2.0.
