# all steps of notesl.py one after another; goes on where it stopped
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; V=/root/v/bin/python; mkdir -p out/pairs; export GPU=${GPU:-.7}
one(){ f=$1; shift; [ -s out/pairs/$f ] && return; for t in 1 2 3; do $V notesl.py $* > pr-$1$2.log 2>&1; [ -s out/pairs/$f ] && { grep -a WROTE pr-$1$2.log; date -u +%T; return; }; tail -3 pr-$1$2.log | cut -c1-300; sleep 10; done; echo "PAIRS FAILED at $*"; exit 1; }
one notes.jsonl notes; for m in 1 3 0 2 4; do one w$m.jsonl write $m; done; one c1.jsonl check; for m in 1 3 0 2 4; do one f$m.jsonl fix $m; done; one c2.jsonl check2; $V notesl.py pairs; touch out/pairs/DONE; echo "PAIRS READY"
