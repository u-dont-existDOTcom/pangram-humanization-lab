# from the articles on: the laptop's Claude does both claim checks (c1.jsonl and c2.jsonl come from there), the open models mend
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; V=/root/v/bin/python; export GPU=${GPU:-.65}
one(){ f=$1; shift; [ -s out/pairs/$f ] && return; for t in 1 2 3; do $V notesl.py $* > pr-$1$2.log 2>&1; [ -s out/pairs/$f ] && { grep -a WROTE pr-$1$2.log; date -u +%T; return; }; tail -3 pr-$1$2.log | cut -c1-300; sleep 10; done; echo "PAIRS FAILED at $*"; exit 1; }
wait_for(){ while [ ! -s out/pairs/$1 ]; do sleep 3; done; echo "from the laptop: $1"; date -u +%T; }
while [ ! -s out/pairs/w4.jsonl ]; do sleep 2; done; pkill -f 'bash pairs.sh'; pkill -f 'notesl.py check'; echo "articles written"; date -u +%T
wait_for c1.jsonl; for m in 1 3 0 2 4; do one f$m.jsonl fix $m; done; wait_for c2.jsonl; $V notesl.py pairs; touch out/pairs/DONE; echo "PAIRS READY"
