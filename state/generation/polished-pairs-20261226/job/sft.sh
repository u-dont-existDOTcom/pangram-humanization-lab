# a new rewriter from the bare model, on the old pairs and on ordinary people's posts, then the same small rounds from there. It is number 20; the rounds are 21 and on.
#   bash sft.sh DETECTOR LAST        DETECTOR = the newest detector's folder in out/
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1
try(){ until bash -c "$*"; do echo "== $(date -u +%T) WAITS, failed: $*"; n=0; while [ ! -e FIXED ]; do sleep 5; n=$((n+1)); [ -e STOP -o $n -gt 480 ] && { echo "JOB FAILED at $*"; exit 1; }; done; rm -f FIXED; done; }
say(){ echo "== $(date -u +%T) $*"; }; V=/root/v/bin/python
try "python train.py --data train2.jsonl --out out/c0"; say "c0 trained"
try "python merge.py out/c0 /root/m20"; ln -sfn /root/job/out/$1 out/e19
try "$V gen.py /root/m20 tests.json out/texts/m20.json 3 11"
try "python steps2.py flat out/texts/m20.json /tmp/f.json && python det.py score out/det0 /tmp/f.json out/texts/m20-scores0.json && python det.py score out/e19 /tmp/f.json out/texts/m20-scores.json"; say "M20 READY"
try "$V gen.py /root/m20 redet.json /tmp/e20.json 1 2050"
try "python steps2.py detdata 20 && python det.py train edet-20.jsonl out/e20 --start out/e19"; say "detector e20 trained"
try "python steps2.py sources 21 && $V gen.py /root/m20 msrc-21.json /tmp/mc21.json 8 2100"
try "python steps2.py flat /tmp/mc21.json /tmp/f.json && python det.py score out/e20 /tmp/f.json /tmp/ms21.json && python steps2.py cands 21"; say "MCANDS 21 READY"
bash loop.sh 21 $2
