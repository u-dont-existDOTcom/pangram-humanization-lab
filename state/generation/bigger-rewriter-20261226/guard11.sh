# gives run 11's machine back when its texts and its four detectors are home and whole, or when the job has failed
R=/mnt/hdd/home/joel/claude-train/run11
while sleep 20; do
  [ -e $R/STOP ] && exit
  grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { echo "$(date -u +%T) failed, giving back"; sleep 40; touch $R/STOP; exit; }
  grep -qa "JOB READY" $R/job.log 2>/dev/null && [ -s $R/out/texts/w8n-kept11.json ] && { python3 safehome.py run11 giveback; [ -e $R/STOP ] && { echo "$(date -u +%T) done"; exit; }; }
done
