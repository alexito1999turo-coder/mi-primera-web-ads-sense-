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
5. **Portadas y feed: «palabra y objeto, una sola cosa»** (aprobado el 28/12/2026, `feed/6-palabra-objeto.png`).
   - Objeto imposible en blanco y negro que cuenta el caso y completa el titular: el cable es la interrogación, la pizza une la frase.
   - El titular dice qué negocio es y qué pasó. Se entiende sin el objeto. Nada de frases que valgan para cualquier cuenta.
   - Seis fondos: `#6725D8` `#FFD13B` `#86E0C3` `#FF7357` `#F6F2E9` `#CDBBFF`. Uno no se repite en las cuatro publicaciones anteriores.
   - Sombra dura morada (lavanda sobre morado). Instrument Sans 700, alineada a la izquierda. Esquina superior derecha libre.
   - Se prueba a 130 px de ancho. Sin logos, etiquetas ni marcos. `python3 feed/portadas.py` genera las portadas.
   - Los reels nuevos usan por dentro los mismos colores que su portada.
6. **La cifra se comprueba en la fuente** y la escena `ojo` dice qué no demuestra y quién lo cuenta.

7. **La voz nunca lee «IA».** La sigla se pronuncia mal: en el guion hablado se escribe «inteligencia artificial», «inteligencias artificiales» o el nombre de la herramienta. En pantalla sí puede poner «IA». `audio/preparar.py` lo impide. Una frase ya grabada se cambia con `audio/parche.py`, sin rehacer el reel.

8. **Cierres alternos y siempre a la web** (Alex, 28/12/2026). El gancho inicial es lo más fuerte del vídeo: de él depende la retención. El final pide una sola cosa y se alterna pieza a pieza: **Comentar** (una pregunta que el dueño sepa contestar) o **Guía** («Comenta PALABRA y te la paso»; la guía tiene que existir y estar dada de alta en `palabras_clave` antes de publicar). Todas las piezas invitan a casosagentes.es: en el vídeo, `casosagentes.es` en el último plano; en Instagram, «enlace en la bio»; en LinkedIn, el enlace directo a la ficha. La web nunca sustituye a la petición ni se locuta como segunda petición.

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
| factura-sombra (piloto) | caja con dientes; su sombra es una silla vacía | coral, crema, lavanda y morado | cuerda grave |
| seis-platos (cómo se hace) | torre de platos con teléfono, campana, libro con lengua y mesa disputada | crema, morado, amarillo, menta y coral | cuerda |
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

## Regla 9: etiquetar y avisar al negocio del caso (Alex, 28/12/2026)

- Todo reel sobre un negocio real lo etiqueta en Instagram y en LinkedIn, si tiene cuenta oficial. La cuenta se confirma en su web, nunca por el nombre.
- A particulares no se les etiqueta (por ejemplo, la diseñadora de `hacienda-llama`).
- En la oficina, al preparar la pieza: `etqig` (usuarios sin @), `etqli` ({nombre exacto de la página: urn:li:organization:id}) y `aviso` {negocio, canales, red, texto con {enlace}}.
- El mensaje es corto, enseña el vídeo, ofrece corregir y pide compartirlo sin presionar. Lo envía Alex, una sola vez; Claude no escribe a otras cuentas.

## Regla 10: gancho en las respuestas (Alex, 29/12/2026)

- Antes de publicar una respuesta a un comentario de LinkedIn, enseñársela a Alex y esperar su sí.
- A un dueño de negocio se le ofrece algo útil por privado (hoja, guía o caso parecido). A una empresa que vende IA, que traiga un cliente con números. A quien solo opina, nada.
- Solo se ofrece lo que ya existe. `guias/hoja-antes.xlsx`: hoja para medir el «antes» durante dos semanas.
