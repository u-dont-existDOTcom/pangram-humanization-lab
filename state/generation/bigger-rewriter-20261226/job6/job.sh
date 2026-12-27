# 27 Dec, 05:25 UTC. (1) t-arms6.json, t-arms7.json: can a model's content pass when it is chosen as a person chooses, or without what anybody could have guessed? (2) pred.py: how guessable is what a text says, and does that go with Pangram's reading? Then the machine waits for next.sh (guard6.sh gives it back).
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many
say(){ echo "== $(date -u +%T) $*"; }; V=/root/v/bin/python
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors hf_transfer || { echo "JOB FAILED at install"; exit 1; }
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 &
python -c "from huggingface_hub import snapshot_download as d; d('Qwen/Qwen3-14B-Base')" > /dev/null 2>&1 || { echo "JOB FAILED at download"; exit 1; }; say "downloaded"
MERGE_BASE=Qwen/Qwen3-14B-Base python merge.py d14 /root/m14d > merge.log 2>&1; grep -a ^MERGED merge.log || tail -3 merge.log; wait; say "merged"
$V gen.py /root/m14d t-arms6.json out/texts/d14-arms6.json 4 7 > gen.log 2>&1; [ -s t-arms7.json ] && $V gen.py /root/m14d t-arms7.json out/texts/d14-arms7.json 4 7 >> gen.log 2>&1; grep -a WRITTEN gen.log || tail -4 gen.log; say "TEXTS READY"
python pred.py pred-in.json out/texts/pred.json > pred.log 2>&1; tail -1 pred.log; say "FIRST PART READY"
while sleep 5; do [ -e next.sh ] && { mv next.sh now.sh; bash now.sh; say "NEXT READY"; }; done
