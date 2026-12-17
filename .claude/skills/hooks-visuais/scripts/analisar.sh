#!/bin/bash
# Analisa o começo de um vídeo (hook): duração, tempo dos cortes e uma grade de 12 quadros.
# Precisa do ffmpeg instalado. Funciona no Mac, no Linux e no Git Bash do Windows.
# Uso: bash analisar.sh <video> [segundos=10] [pasta_saida]
V="$1"; T="${2:-10}"; O="${3:-${TMPDIR:-/tmp}/hook-analise}"
export LC_ALL=C
[ -f "$V" ] || { echo "arquivo não encontrado: $V"; exit 1; }
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null || { echo "instale o ffmpeg primeiro"; exit 1; }
mkdir -p "$O" || exit 1
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V" | tr -d '\r')
# trecho analisado = o menor entre os segundos pedidos e a duração do vídeo
USO=$(awk -v t="$T" -v d="$DUR" 'BEGIN{print (d+0>0 && d+0<t+0) ? d+0 : t+0}')
echo "duração total: ${DUR}s | analisando os primeiros ${USO}s"
CORTES=$(ffmpeg -hide_banner -nostats -t "$USO" -i "$V" -vf "select='gt(scene,0.25)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*" | cut -d: -f2 | awk '{printf "%.1f ", $1}')
echo "cortes (s): ${CORTES:-nenhum corte seco encontrado}"
# 12 quadros espalhados pelo trecho, numa grade 6x2
FPS=$(awk -v u="$USO" 'BEGIN{printf "%.4f", 12/u}')
PASSO=$(awk -v u="$USO" 'BEGIN{printf "%.2f", u/12}')
ffmpeg -v error -y -t "$USO" -i "$V" -vf "fps=$FPS,scale=200:-2,tile=6x2" -frames:v 1 "$O/grade.jpg" || exit 1
echo "grade: $O/grade.jpg (${PASSO}s entre quadros, leitura da esquerda para a direita, linha de cima primeiro)"
