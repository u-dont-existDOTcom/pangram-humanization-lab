# from round 1 on, in small steps: every round the rewriter moves a little, then the detector learns what the rewriter writes now.   bash loop.sh FIRST LAST
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1
try(){ until bash -c "$*"; do echo "== $(date -u +%T) WAITS, failed: $*"; n=0; while [ ! -e FIXED ]; do sleep 5; n=$((n+1)); [ -e STOP -o $n -gt 480 ] && { echo "JOB FAILED at $*"; exit 1; }; done; rm -f FIXED; done; }
say(){ echo "== $(date -u +%T) $*"; }; V=/root/v/bin/python
for k in $(seq $1 $2); do
  p=$((k-1)); P=/root/m$p; [ $p = 1 ] && P=/root/pi1
  while [ ! -e msel-$k.ok ]; do sleep 4; [ -e STOP ] && break 2; done; say "selection m$k here"
  try "python dpo2.py $P msel-$k.jsonl /root/m$k out/m$k && python half.py out/m$k"; say "m$k trained"
  try "$V gen.py /root/m$k tests.json out/texts/m$k.json 3 11"
  try "python steps2.py flat out/texts/m$k.json /tmp/f.json && python det.py score out/det0 /tmp/f.json out/texts/m$k-scores0.json && python det.py score out/e$p /tmp/f.json out/texts/m$k-scores.json"; say "M$k READY"
  [ -e STOP ] && break
  try "$V gen.py /root/m$k redet.json /tmp/e$k.json 1 $((k*100+50))"
  try "python steps2.py detdata $k && python det.py train edet-$k.jsonl out/e$k --start out/e$p"; say "detector e$k trained"
  n=$((k+1)); try "python steps2.py sources $n && $V gen.py /root/m$k msrc-$n.json /tmp/mc$n.json 8 $((n*100))"
  try "python steps2.py flat /tmp/mc$n.json /tmp/f.json && python det.py score out/e$k /tmp/f.json /tmp/ms$n.json && python steps2.py cands $n"; say "MCANDS $n READY"
  [ $k -gt 41 ] && rm -rf /root/m$p
done
date -u; echo "LOOP DONE"
