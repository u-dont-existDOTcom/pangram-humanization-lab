# rounds against detectors that are never trained on this rewriter, all on the machine: eight tries a source, the detectors, an open model's claim check, the choice, a small DPO step, the 61 passages.
#   LEADERS="g1 g2" MB=Qwen/Qwen3-4B-Base bash rounds3.sh STARTMODELDIR TAG FIRST LAST
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1; V=/root/v/bin/python; L="${LEADERS:-g1 g2}"; J="${JUDGE:-openai/gpt-oss-20b}"; m=$1; T=$2
try(){ until bash -c "$*"; do echo "== $(date -u +%T) WAITS, failed: $*"; n=0; while [ ! -e FIXED ]; do sleep 5; n=$((n+1)); [ -e STOP -o $n -gt 720 ] && { echo "JOB FAILED at $*"; exit 1; }; done; rm -f FIXED; done; }
say(){ echo "== $(date -u +%T) $*"; }
dm(){ case $1 in g2*) echo Qwen/Qwen3-4B-Base;; *) echo Qwen/Qwen3-1.7B-Base;; esac; }
evalit(){ try "$V gen.py $1 tests-pass.json out/texts/pass-$2.json 4 778 > ev.log 2>&1 && python rsteps.py evalpairs $2 && $V claims.py /tmp/ep.json /tmp/ee.json $J > ev2.log 2>&1"; python steps2.py flat out/texts/pass-$2.json /tmp/ef.json; for d in $L; do DET_MODEL=$(dm $d) python det.py score out/$d /tmp/ef.json /tmp/ez-$d.json > /dev/null 2>&1; done; python rsteps.py evalsum $2; }
say "rounds from $m, led by $L"; evalit $m $T$(($3-1))
for k in $(seq $3 $4); do
  [ -e STOP ] && break; python rsteps.py sources $k
  try "$V gen.py $m rsrc-$k.json /tmp/rc$k.json 8 $((k*100+7)) > gen.log 2>&1"; python rsteps.py pairs $k
  for d in $L; do try "DET_MODEL=$(dm $d) python det.py score out/$d /tmp/rp$k-t.json /tmp/rz$k-$d.json > det.log 2>&1 || { python -c \"import json; P=json.load(open('/tmp/rp$k.json')); json.dump({q:v[1] for q,v in P.items()}, open('/tmp/rp$k-t.json','w'))\"; DET_MODEL=$(dm $d) python det.py score out/$d /tmp/rp$k-t.json /tmp/rz$k-$d.json > det.log 2>&1; }"; done
  try "$V claims.py /tmp/rp$k.json /tmp/re$k.json $J > cl.log 2>&1"; grep CHECKED cl.log; python rsteps.py choose $k
  try "python dpo2.py $m rsel-$k.jsonl /root/$T$k out/$T$k > dpo.log 2>&1"; grep 'ROUND TRAINED' dpo.log; python half.py out/$T$k; touch out/$T$k/done; say "$T$k trained"
  [ $k -gt $3 ] && rm -rf $m; m=/root/$T$k; evalit $m $T$k; say "$T$k READY"
done
say "ROUNDS DONE"
