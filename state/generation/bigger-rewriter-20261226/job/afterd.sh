# on machine A: the two-step claim check with open models, then the bigger open model, then the 4B on the new pairs.   bash afterd.sh
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 PYTORCH_ALLOC_CONF=expandable_segments:True; V=/root/v/bin/python
t() { n=$1-$(basename $2)-$3; EFFORT=$3 $V $1.py cal.json out/texts/cal-$n.json $2 > cl-$n.log 2>&1; grep -E "LISTED|CHECKED" cl-$n.log || grep -E "Error" cl-$n.log | head -2 | cut -c1-250; echo "$n over $(date -u +%T)"; }
t claims3 openai/gpt-oss-20b low; t claims3 openai/gpt-oss-20b medium; t claims2 openai/gpt-oss-20b high; touch ONE.done
python - <<'P'
from huggingface_hub import snapshot_download as d
d('openai/gpt-oss-120b', ignore_patterns=['original/*', 'metal/*'], local_dir='/root/oss120')
P
t claims3 /root/oss120 low; t claims2 /root/oss120 low; t claims2 /root/oss120 medium; echo "AFTERD DONE"
