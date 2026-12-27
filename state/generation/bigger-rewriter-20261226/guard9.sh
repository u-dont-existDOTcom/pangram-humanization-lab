# gives run 9's machine back when both models and all texts are home and whole, or when the job has failed
R=/mnt/hdd/home/joel/claude-train/run9
while sleep 20; do
  [ -e $R/STOP ] && exit
  grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { echo "$(date -u +%T) failed, giving back"; sleep 40; touch $R/STOP; exit; }
  grep -qa "JOB READY" $R/job.log 2>/dev/null && [ -s $R/out/p1/adapter_model.safetensors ] && [ -s $R/out/p2/adapter_model.safetensors ] && [ -s $R/out/texts/judge-p2.json ] && { python3 safehome.py run9 giveback; [ -e $R/STOP ] && { echo "$(date -u +%T) done"; exit; }; }
done
