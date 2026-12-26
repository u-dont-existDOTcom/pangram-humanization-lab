# on the rented machine. After each set of candidates the laptop does the claim check and sends sel-K.jsonl; a file STOP ends it after the step at hand
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1; mkdir -p out/texts
try(){   # a step that fails waits for a mended script (a file FIXED), so that nothing done so far is lost
  until bash -c "$*"; do echo "== $(date -u +%T) WAITS, failed: $*"; n=0; while [ ! -e FIXED ]; do sleep 5; n=$((n+1)); [ -e STOP -o $n -gt 480 ] && { echo "JOB FAILED at $*"; exit 1; }; done; rm -f FIXED; done; }
say(){ echo "== $(date -u +%T) $*"; }
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev) >/dev/null 2>&1
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors hf_transfer || { echo "JOB FAILED at install"; exit 1; }
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5") || { echo "JOB FAILED at vllm"; exit 1; }
say installed
python - <<'P' || { echo "JOB FAILED at download"; exit 1; }
from huggingface_hub import snapshot_download as d
d('Qwen/Qwen3-4B-Base'); d('Qwen/Qwen3-1.7B-Base')
P
python - <<'P' || { echo "JOB FAILED at merge"; exit 1; }
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
m=AutoModelForCausalLM.from_pretrained('Qwen/Qwen3-4B-Base',torch_dtype=torch.bfloat16); m=PeftModel.from_pretrained(m,'/root/job/a16').merge_and_unload(); m.save_pretrained('/root/pi0'); AutoTokenizer.from_pretrained('Qwen/Qwen3-4B-Base').save_pretrained('/root/pi0')
P
say merged
try "/root/v/bin/python gen.py /root/pi0 first-in.json out/first.json 1 1"; say "first rewrites written"
try "python steps.py detdata 0"
try "python det.py train det-0.jsonl out/det0"; say "detector 0 trained"
try "python det.py score out/det0 readings.json out/readings-0.json"
try "/root/v/bin/python gen.py /root/pi0 tests.json out/texts/pi0.json 3 11"
python steps.py flat out/texts/pi0.json /tmp/f.json && python det.py score out/det0 /tmp/f.json out/texts/pi0-scores.json; say "ROUND 0 READY"
for k in 1 2 3; do
  p=$((k-1)); [ -e STOP ] && break
  try "/root/v/bin/python gen.py /root/pi$p sources-$k.json /tmp/c$k.json 6 $((k*100))"
  try "python steps.py flat /tmp/c$k.json /tmp/f.json && python det.py score out/det$p /tmp/f.json /tmp/s$k.json"
  try "python steps.py cands $k"; say "CANDS $k READY"
  while [ ! -e sel-$k.ok ]; do sleep 5; [ -e STOP ] && break 2; done; say "selection $k here"
  try "python dpo.py /root/pi$p sel-$k.jsonl /root/pi$k out/round$k"; say "round $k trained"
  try "/root/v/bin/python gen.py /root/pi$k tests.json out/texts/pi$k.json 3 11"
  python steps.py flat out/texts/pi$k.json /tmp/f.json && python det.py score out/det$p /tmp/f.json out/texts/pi$k-scores.json; say "ROUND $k READY"
  if [ $k -lt 3 ]; then
    try "/root/v/bin/python gen.py /root/pi$k redet.json /tmp/r$k.json 1 $((k*100+50))"
    try "python steps.py detdata $k"; try "python det.py train det-$k.jsonl out/det$k --start out/det$p"; python det.py score out/det$k readings.json out/readings-$k.json; say "detector $k trained"
  fi
done
date -u; echo "JOB DONE"
