# the machine of run 6 waits for more work; it goes back when nothing new has come for 25 minutes after its last job, and at 08:00 UTC at the latest
R=/mnt/hdd/home/joel/claude-train/run6; last=0; n0=0
while sleep 30; do
  [ -e $R/STOP ] && exit
  n=$(grep -ca "READY" $R/job.log 2>/dev/null || true); now=$(date +%s); [ "${n:-0}" != "$n0" ] && { n0=$n; last=$now; echo "$(date -u +%T) $(grep -a READY $R/job.log | tail -1)"; }
  grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { echo "$(date -u +%T) failed, giving back"; touch $R/STOP; exit; }
  [ -e $R/BUSY ] && last=$now
  [ $last -gt 0 ] && [ $((now-last)) -gt 1500 ] && { echo "$(date -u +%T) nothing new for 25 minutes, giving back"; touch $R/STOP; exit; }
  [ $(date -u +%H) = 08 ] && { echo "08:00, giving back"; touch $R/STOP; exit; }
done
