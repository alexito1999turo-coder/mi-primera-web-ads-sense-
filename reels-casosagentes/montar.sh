#!/usr/bin/env bash
# Uso: ./montar.sh guiones/la-victoria.json   →  salida/<id>.mp4 y salida/<id>-portada.png
set -euo pipefail
cd "$(dirname "$0")"; G=$(realpath "$1"); ID=$(jq -r .id "$G"); PUB=remotion/public; mkdir -p salida
HF=${HF:-npx hyperframes}
python3 audio/mezclar.py "$G" $PUB/mezcla.wav
for e in gancho llamada; do
  V=$(jq -c --arg e $e 'if $e=="gancho" then .textos.gancho+{sector:.textos.sector} else .textos[$e] end' "$G")
  (cd hyperframes && $HF render . -c $e.html -o ../$PUB/hf-$e.mp4 --crf 10 --quiet --strict-variables --variables "$V")
done
cd remotion
npx remotion render src/index.ts Reel ../salida/$ID.mp4 --props="$G" --crf=16 --color-space=bt709 --log=error ${REMOTION_ARGS:-}
npx remotion still src/index.ts Portada ../salida/$ID-portada.png --props="$G" --log=error ${REMOTION_ARGS:-}
