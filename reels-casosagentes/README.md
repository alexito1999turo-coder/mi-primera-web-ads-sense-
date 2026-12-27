# Reels de CasosAgentes

Un reel = un JSON en `guiones/`. Todos comparten plantilla: mismas escenas, tipografía, colores y transiciones.

## Reglas fijas

1. **Gancho al abrir.** El primer fotograma ya se lee entero y habla del espectador o de un choque de cifras. Nada de presentaciones.
2. **Reto al cerrar.** Algo que hacer hoy o que responder, nunca un «síguenos». Después, vuelta al primer fotograma: el reel se repite sin corte.
3. **Mismo estilo, distinta personalidad.** Es la misma marca, nunca el mismo vídeo.
   - Igual siempre: tipografía, logo, voz, recortes en blanco y negro, el «Ojo» honesto y el reto final.
   - Distinto siempre: color, objetos, animación principal, transiciones, música y sonidos. Un objeto o una mecánica no se repite.
   - Antes de empezar, escribe en una frase el mundo del reel («un sello que estampa facturas») y comprueba en la tabla que no exista ya.
4. **Un caso se cuenta una sola vez, en toda la vida de la cuenta.** Da igual la red o el formato en que saliera.
   `publicar/historial.json` guarda lo ya contado y `python3 publicar/comprobar.py` falla si algo de la cola se repite.
   Se pasa antes de escribir el guion y otra vez antes de publicar. Lo repetido va a `descartados/` y no sale.
5. **La cifra se comprueba en la fuente** y la escena `ojo` dice qué no demuestra y quién lo cuenta.

| Escena | Motor |
| --- | --- |
| `gancho`, `como` | HyperFrames (`hyperframes/*.html`) |
| `dato`, `contraste`, `ojo`, `reto`, portada y montaje | Remotion (`remotion/src/Reel.tsx`) |
| Voz a compás, base y efectos sintetizados | `audio/mezclar.py` (numpy + ffmpeg) |

```bash
npm i -g hyperframes && (cd remotion && npm i) && pip install numpy
HF=hyperframes ./montar.sh guiones/adrihosan.json   # → salida/adrihosan.mp4 y portada
```

## Reel diario: un mundo por pieza

| Reel | Mundo | Color | Música |
| --- | --- | --- | --- |
| la-victoria | teléfono, libreta y puntos | violeta | base original |
| quien-firma | un sello estampa facturas | rojo | cuerda |
| nochevieja | campana, uvas y copa que se llena | dorado y azul noche | cristal |
| proposito | robot a la papelera, taco de calendario | verde | marimba |
| clinica-palma | cien muelas, mensajes y sillón | turquesa | punteo |
| coach-madrid | reloj de arena y lupa sobre anuncios | amarillo | contrabajo |
| academia-asturias | pesa, formularios y hoja de cálculo | naranja | ocho bits |
| factura-malaga | caja registradora, tique sin fin y freno de mano | lima y negro | ocho bits grave |
| hacienda-llama | bot disfrazado de detective y llamada | azul cobalto | contrabajo |
| duelo-pizza | combate por asaltos, pizza partida | tomate, negro y crema | punteo |
| tu-color | vestido que cambia de color, abanico y escaparate | rosa y morado | órgano |

1. `guiones/<id>.json`: `frases` (texto locutado), `mundo` (portada y colores), `musica` y `efectos`.
2. Voz en `audio/<id>.mp3` y tiempos por palabra en `audio/<id>.words.json`. `audio/preparar.py` calcula los cortes de voz
   y te imprime en qué segundo del reel cae cada palabra.
3. Cuatro objetos nuevos en una hoja 2x2 transparente, recortados en `hyperframes/assets/m/`.
4. La escena completa en `hyperframes/m-<id>.html`, con las piezas comunes de `assets/mundo.js`.
5. `./montar.sh guiones/<id>.json`. HyperFrames anima; Remotion monta el audio y hace la portada.

`publicar/calendario.json` es la cola: qué sale cada día, a qué hora en cada red y si está aprobado. Tras publicar en una red,
`python3 publicar/comprobar.py --hecho <id> <red> <fecha>` lo apunta en el historial. Junto a cada vídeo,
`<id>.txt` es el texto de Instagram, `<id>.li.txt` el de LinkedIn y `<id>-portada.jpg` la portada.

## Reel largo

Para otro caso: copia un JSON, cambia textos y datos, y pon la voz nueva en `audio/`. En `segmentos`, `de`/`a` son
segundos de la voz original (corta siempre en un silencio) y `en`, el segundo del reel. Los tiempos `t` de cada escena
son relativos a su inicio y siguen a la voz. Los cortes van a 120 BPM: múltiplos de 0,5 s.

La escena `como` es la única propia de cada tipo de caso: `como-reserva` (hostelería) y `como-ficha` (tienda online).
Un sector nuevo necesita sus recortes y, si hace falta, su `como-*.html`.

Remotion es gratis para particulares y empresas de hasta 3 personas. HyperFrames es Apache 2.0.
