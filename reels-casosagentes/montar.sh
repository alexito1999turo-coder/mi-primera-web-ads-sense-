#!/usr/bin/env bash
# Uso: ./montar.sh guiones/la-victoria.json   →  salida/<id>.mp4 y salida/<id>-portada.png
set -euo pipefail
cd "$(dirname "$0")"; G=$(realpath "$1"); ID=$(jq -r .id "$G"); PUB=remotion/public; mkdir -p salida
HF=${HF:-npx hyperframes}
python3 audio/mezclar.py "$G" $PUB/$ID-mezcla.wav
hf() { (cd hyperframes && $HF render . -c "$1.html" -o "../$PUB/$ID-$2.mp4" --crf 10 --quiet --strict-variables --variables "$3"); }
if [ "$(jq -r .mundo "$G")" != null ]; then hf "m-$ID" mundo "{}"; COMP=Mundo; POR=PortadaMundo; else COMP=Reel; POR=Portada
hf gancho gancho "$(jq -c '.gancho+{sector}' "$G")" & P1=$!
if [ "$(jq -r .como "$G")" != null ]; then hf "$(jq -r .como.escena "$G")" como "$(jq -c .como.textos "$G")"; fi
wait $P1; fi
cd remotion
npx remotion render src/index.ts $COMP ../salida/$ID.mp4 --props="$G" --crf=16 --color-space=bt709 --log=error ${REMOTION_ARGS:-}
npx remotion still src/index.ts $POR ../salida/$ID-portada.png --props="$G" --log=error ${REMOTION_ARGS:-}
