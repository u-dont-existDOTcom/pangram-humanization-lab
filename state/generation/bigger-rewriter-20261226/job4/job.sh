# 27 Dec, 03:30 UTC. Two questions. (1) t-gh.json: twelve subjects, once with a person's points, once with a model's, both written by a model and edited the same way: does the 14B pass where the content is a person's though it is general? (2) free word choice (top_p 1.0) on the 16 edited drafts. (3) sig.py: is there a signal that goes with Pangram's readings? No reading goes into any training.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many
say(){ echo "== $(date -u +%T) $*"; }; V=/root/v/bin/python
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors hf_transfer || { echo "JOB FAILED at install"; exit 1; }
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 &
for m in Qwen/Qwen3-14B-Base Qwen/Qwen3-4B-Base Qwen/Qwen3-4B Qwen/Qwen3-1.7B-Base; do python -c "from huggingface_hub import snapshot_download as d; d('$m')" > /dev/null 2>&1 || echo "Error: no $m"; done; say "downloaded"
MERGE_BASE=Qwen/Qwen3-14B-Base python merge.py d14 /root/m14d > merge.log 2>&1; grep -a ^MERGED merge.log || tail -3 merge.log; wait; say "merged"
$V gen.py /root/m14d t-gh.json out/texts/d14-gh.json 8 7 > gen.log 2>&1; TOP_P=1.0 $V gen.py /root/m14d t-ed.json out/texts/d14-top1.json 8 7 >> gen.log 2>&1; grep -a WRITTEN gen.log || tail -4 gen.log; say "TEXTS READY"
python -c "import json; L=json.load(open('labels.json')); json.dump({k: v['text'] for k, v in L.items()}, open('lab-t.json', 'w'))"
python det.py score det0 lab-t.json out/texts/sig-det0.json > sig.log 2>&1; python det.py score g1 lab-t.json out/texts/sig-g1.json >> sig.log 2>&1; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score g2 lab-t.json out/texts/sig-g2.json >> sig.log 2>&1
python sig.py labels.json out/texts/sig-lm.json >> sig.log 2>&1; grep -aE "SCORED|WRITTEN|Error" sig.log; say "SIGNALS READY"; echo "JOB READY"
