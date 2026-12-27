cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1; V=/root/v/bin/python
MERGE_BASE=Qwen/Qwen3-14B-Base python merge.py out/d14 /root/m14d > merge14.log 2>&1; grep -a "^MERGED" merge14.log || tail -3 merge14.log; date -u +%T
$V gen.py /root/m14d t-all.json out/d14-all.json 4 7 > gen14.log 2>&1; $V gen.py /root/m14d t-ed.json out/d14-ed.json 8 7 >> gen14.log 2>&1; grep -a WRITTEN gen14.log || tail -4 gen14.log; date -u +%T; echo "GEN14 READY"
