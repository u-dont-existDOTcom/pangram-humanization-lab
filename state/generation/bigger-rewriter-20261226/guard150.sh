# gives run 150's machine back when the job has failed, when it is told to, or when it has had nothing to do for 35 minutes, counted from the last new file
R=/mnt/hdd/home/joel/claude-train/run150
while sleep 20; do
  [ -e $R/STOP ] && exit
  grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { echo "$(date -u +%T) failed, giving back"; sleep 40; touch $R/STOP; exit; }
  grep -qa "JOB READY" $R/job.log 2>/dev/null || continue
  n=$(ls -td $R/job.log $R/out/texts/* | head -1); [ $(( $(date +%s) - $(stat -c %Y "$n") )) -gt 1800 ] && { echo "$(date -u +%T) idle, giving back"; touch $R/STOP; exit; }
done
