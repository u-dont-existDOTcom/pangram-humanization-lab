# rounds against detectors that are never trained on this rewriter: eight tries a source, the detectors, Claude Haiku's claim check (the laptop answers what lies in ask/ into answer/, rjudge.py, through his Claude plan and no API), the choice, a small DPO step, the 61 passages.
#   LEADERS="g1 g2" NSRC=600 bash rounds3.sh STARTMODELDIR TAG FIRST LAST
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1; V=/root/v/bin/python; export LEADERS="${LEADERS:-g1 g2}" NSRC="${NSRC:-600}"; m=$1; T=$2; mkdir -p ask answer
try(){ until bash -c "$*"; do echo "== $(date -u +%T) WAITS, failed: $*"; n=0; while [ ! -e FIXED ]; do sleep 5; n=$((n+1)); [ -e STOP -o $n -gt 1440 ] && { echo "JOB FAILED at $*"; exit 1; }; done; rm -f FIXED; done; }
say(){ echo "== $(date -u +%T) $*"; }
wait_for(){ while [ ! -e answer/$1.json ]; do sleep 3; [ -e STOP ] && exit 1; done; }
dm(){ case $1 in g2*) echo Qwen/Qwen3-4B-Base;; *) echo Qwen/Qwen3-1.7B-Base;; esac; }
evalit(){ try "$V gen.py $1 tests-pass.json out/texts/pass-$2.json 4 778 > ev.log 2>&1"; python rsteps.py evalpairs $2; python steps2.py flat out/texts/pass-$2.json /tmp/ef.json; for d in $LEADERS; do DET_MODEL=$(dm $d) python det.py score out/$d /tmp/ef.json /tmp/ez-$d.json > /dev/null 2>&1; done; wait_for e-$2; python rsteps.py evalsum $2; }
say "rounds from $m, led by $LEADERS"; evalit $m $T$(($3-1))
for k in $(seq $3 $4); do
  [ -e STOP ] && break; python rsteps.py sources $k
  try "$V gen.py $m rsrc-$k.json /tmp/rc$k.json 8 $((k*100+7)) > gen.log 2>&1"; python rsteps.py pairs $k
  for d in $LEADERS; do try "DET_MODEL=$(dm $d) python det.py score out/$d /tmp/rt$k.json /tmp/rz$k-$d.json > det.log 2>&1"; done
  try "python rsteps.py ask $k"; wait_for r$k; try "python rsteps.py choose $k"
  try "python dpo2.py $m rsel-$k.jsonl /root/$T$k out/$T$k > dpo.log 2>&1"; grep 'ROUND TRAINED' dpo.log; python half.py out/$T$k; touch out/$T$k/done; say "$T$k trained"
  [ $k -gt $3 ] && rm -rf $m; m=/root/$T$k; evalit $m $T$k; say "$T$k READY"
done
say "ROUNDS DONE"
