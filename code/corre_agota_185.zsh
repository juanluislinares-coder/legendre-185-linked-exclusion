#!/bin/zsh
# TK-2476 · Recorrido completo de 185 (h = 26; u = 43 y 68), 8 partes. Se puede cortar (Ctrl-C) y relanzar: retoma los casos que faltan.
# Uso: zsh corre_agota_185.zsh binario carpeta_de_salida [segundos de tope; 0 = sin tope]
setopt null_glob
B=$1; R=$2; tope=${3:-0}; T=${0:A:h}; mkdir -p $R
mkdir $R/candado 2>/dev/null || { echo "ya hay una copia corriendo ($R/candado)"; exit 1; }
pids=(); for k in 0 1 2 3 4 5 6 7; do CASOS=$T/../data/casos_185.txt PARTE=$k DE=8 SALIDA=$R/parte_$k.txt $B 185 26 5 37 43 68 & pids+=($!); done
corta=0; trap 'corta=1' INT TERM; t0=$SECONDS
while true; do sleep 5; vivos=0; for p in $pids; do kill -0 $p 2>/dev/null && vivos=1; done
  hechos=$(cat $R/parte_*.txt | grep -c '^CASO'); print -n "\r$(date '+%H:%M:%S') casos $hechos de 5940 · soluciones $(cat $R/parte_*.txt | grep -c '^SOL')   "
  (( vivos == 0 )) && break
  if (( corta == 1 || (tope > 0 && SECONDS - t0 >= tope) )); then for p in $pids; do kill $p 2>/dev/null; done; break; fi; done
wait; print; rmdir $R/candado
echo "casos hechos: $(cat $R/parte_*.txt | grep -c '^CASO') de 5940 · soluciones: $(cat $R/parte_*.txt | grep -c '^SOL') · procesos vivos: $(pgrep -f 'agota 185' | wc -l | tr -d ' ')"
