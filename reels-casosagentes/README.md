# Reels de CasosAgentes

Un reel = un JSON en `guiones/`. Textos, cifras, tiempos y voz salen de ahí.

| Parte | Motor |
| --- | --- |
| `gancho` y `llamada` (recortes, carteles, desenfoque de movimiento) | HyperFrames (`hyperframes/*.html`) |
| `total`, `cerrado`, `ojo`, `pregunta`, portada y montaje final | Remotion (`remotion/src/Reel.tsx`) |
| Voz recolocada a compás, base y efectos sintetizados | `audio/mezclar.py` (numpy + ffmpeg) |

```bash
npm i -g hyperframes && (cd remotion && npm i) && pip install numpy
HF=hyperframes ./montar.sh guiones/la-victoria.json   # → salida/la-victoria.mp4 y portada
```

Para otro caso: copia el JSON, cambia textos y datos, pon la voz nueva en `audio/` y ajusta `segmentos`
(`de`/`a` = segundos en la voz original, `en` = segundo del reel). Los cortes van a 120 BPM: usa múltiplos de 0,5 s.
Las animaciones internas de cada escena están cronometradas a esta voz; con otra locución hay que retocarlas.
Los recortes (teléfono, mesa, cartel, libreta) son de hostelería: otro sector necesita los suyos.

Remotion es gratis para particulares y empresas de hasta 3 personas. HyperFrames es Apache 2.0.
