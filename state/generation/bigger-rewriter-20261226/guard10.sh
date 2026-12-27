# gives run 10's machine back when all its texts are home (no model is trained there), or when the job has failed
R=/mnt/hdd/home/joel/claude-train/run10
while sleep 20; do
  [ -e $R/STOP ] && exit
  grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { echo "$(date -u +%T) failed, giving back"; sleep 40; touch $R/STOP; exit; }
  grep -qa "JOB READY" $R/job.log 2>/dev/null && [ -s $R/out/texts/judge-half10.json ] && { sleep 45; touch $R/STOP; echo "$(date -u +%T) done"; exit; }
done
