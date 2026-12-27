# gives run 7's machine back when its texts and its model are home and whole, or when the job has failed
R=/mnt/hdd/home/joel/claude-train/run7
while sleep 20; do
  [ -e $R/STOP ] && exit
  grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { echo "$(date -u +%T) failed, giving back"; touch $R/STOP; exit; }
  grep -qa "JOB READY" $R/job.log 2>/dev/null && [ -s $R/out/texts/n14-gen7.json ] && { python3 safehome.py run7 giveback; echo "$(date -u +%T) done"; exit; }
done
