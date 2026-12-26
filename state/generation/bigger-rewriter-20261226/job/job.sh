# run 3, first question: does a bigger rewriter (14B instead of 4B), same family, same 8,003 pairs, same recipe, pass more and keep more?  Compared with number 20, one try each, on the same passages.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts; B=Qwen/Qwen3-14B-Base
try(){ until bash -c "$*"; do echo "== $(date -u +%T) WAITS, failed: $*"; n=0; while [ ! -e FIXED ]; do sleep 5; n=$((n+1)); [ -e STOP -o $n -gt 720 ] && { echo "JOB FAILED at $*"; exit 1; }; done; rm -f FIXED; done; }
say(){ echo "== $(date -u +%T) $*"; }
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors hf_transfer || { echo "JOB FAILED at install"; exit 1; }
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5") > /root/vllm.log 2>&1 &
try "python -c \"from huggingface_hub import snapshot_download as d; d('$B')\""; say "installed and downloaded"
try "python train.py --model $B --data train2.jsonl --out out/c14"; say "c14 trained"
try "MERGE_BASE=$B python merge.py out/c14 /root/m14"; wait
say "merged"
for t in pass nb tests; do n=32; f=tests-$t.json; [ $t = tests ] && n=3 && f=tests.json; try "/root/v/bin/python gen.py /root/m14 $f out/texts/$t-m14.json $n 778"; done
say "M14 READY"; echo "JOB READY"
