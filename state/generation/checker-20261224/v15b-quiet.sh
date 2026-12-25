#!/bin/bash
# runs v15b.py (rewriter alone) only while the laptop is quiet; steps aside when it isn't. Ends by itself after 10 hours.
# To stop it for good: systemctl --user stop hip-v15b
cd /home/joel/claude-work/hip-test
B=./llama.cpp/build/bin/llama-server; END=$(( $(date +%s) + 36000 ))
avail() { awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo; }
press() { awk -v f="$1" '/some/{for(i=1;i<=NF;i++) if(index($i,f"=")==1){split($i,a,"=");print int(a[2])}}' /proc/pressure/memory; }
load() { awk -v n="$1" '{print int($n)}' /proc/loadavg; }
start() {
  if [ ! -f v15-terms.json ]; then # the text's own terms, listed by the small model as in version 3; it is stopped straight after
    $B -m judge/Qwen3.5-9B-Q4_K_M.gguf --host 127.0.0.1 --port 8178 -c 3072 -np 1 -t 6 -cram 0 --no-repack --no-webui > jserver6.log 2>&1 & U=$!
    for i in $(seq 1 180); do curl -sf http://127.0.0.1:8178/health >/dev/null && break; sleep 2; done
    python3 terms.py E07,E09 > terms.log 2>&1 && cp terms-new.json v15-terms.json; kill $U; wait $U 2>/dev/null
  fi
  $B -m base-q8.gguf --lora lora.gguf --host 127.0.0.1 --port 8177 -c 4096 -np 1 -t 6 -cram 0 --no-repack --no-webui > server15b.log 2>&1 & G=$!
  for i in $(seq 1 180); do curl -sf http://127.0.0.1:8177/health >/dev/null && break; sleep 2; done
  python3 v15b.py >> v15b-h.log 2>&1 & P=$!
}
stop() { kill $P $G 2>/dev/null; wait $P $G 2>/dev/null; }
quiet() { [ "$(avail)" -gt 9500 ] && [ "$(press avg60)" -lt 2 ] && [ "$(load 2)" -lt 6 ]; }
early=0
while [ "$(date +%s)" -lt "$END" ]; do
  q=0; while [ $q -lt 3 ]; do [ "$(date +%s)" -lt "$END" ] || exit 0; if quiet; then q=$((q+1)); else q=0; fi; sleep 20; done
  echo "$(date -u +%T) v15b QUIET start" >> guard.log; start; bad=0
  while kill -0 $P 2>/dev/null; do
    sleep 3
    [ "$(date +%s)" -lt "$END" ] || { stop; echo "$(date -u +%T) v15b TIME UP" >> guard.log; exit 0; }
    if [ "$(avail)" -lt 3500 ] || [ "$(press avg10)" -gt 15 ]; then bad=99; elif [ "$(load 1)" -gt 13 ]; then bad=$((bad+1)); else bad=0; fi
    [ $bad -ge 20 ] && break
  done
  if kill -0 $P 2>/dev/null; then stop; echo "$(date -u +%T) v15b BUSY stop available $(avail)MB load $(load 1)" >> guard.log; continue; fi
  stop; grep -q '^DONE' v15b-h.log && { echo "$(date -u +%T) v15b FINISHED" >> guard.log; exit 0; }
  echo "$(date -u +%T) v15b ENDED EARLY" >> guard.log; early=$((early+1)); [ $early -ge 5 ] && exit 1; sleep 60
done
