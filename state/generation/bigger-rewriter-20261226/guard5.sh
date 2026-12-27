# gives the short run's machine back as soon as its work is done and home (no model is trained there, so nothing but texts and scores has to come back)
R=/mnt/hdd/home/joel/claude-train/run5; F="d14-arms d14-fresh d14-cool"
while sleep 20; do
  [ -e $R/STOP ] && exit
  n=0; for f in $F; do [ -s $R/out/texts/$f.json ] && python3 -c "import json,sys; json.load(open(sys.argv[1]))" $R/out/texts/$f.json 2>/dev/null && n=$((n+1)); done
  if grep -qa "JOB READY" $R/job.log 2>/dev/null; then t=$((t+1)); echo "$(date -u +%T) ready, home: $n of 3"; if [ $n = 3 ] || [ $t -gt 12 ]; then touch $R/STOP; echo "$(date -u +%T) told to give back"; exit; fi; fi
  grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { echo "$(date -u +%T) failed, giving back"; touch $R/STOP; exit; }
done
