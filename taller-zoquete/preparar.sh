#!/bin/bash
# Reconstruye el taller de Zoquete en una maquina nueva. Uso: bash preparar.sh
set -e
R=$(cd "$(dirname "$0")" && pwd);Z=/home/user/zoquete;N=/home/user/taller-tmp;B=https://github.com/k2-fsa/sherpa-onnx/releases/download
mkdir -p $Z $N/voz/st $N/voz/wh
cp -rn $R/taller $R/shorts $Z/ || true
cp $R/herramientas/* $N/
python3 -c "import sherpa_onnx,librosa,soundfile,scipy,PIL" 2>/dev/null || pip install -q sherpa-onnx librosa soundfile scipy pillow numpy
baja(){ [ -d "$N/voz/$1/$2" ] || curl -sSfL -m 500 $B/$3/$2.tar.bz2 | tar xj -C $N/voz/$1; }
baja st sherpa-onnx-supertonic-3-tts-int8-2026-05-11 tts-models & baja wh sherpa-onnx-whisper-small asr-models & wait
ls $N/voz/st $N/voz/wh; echo TALLER_LISTO
