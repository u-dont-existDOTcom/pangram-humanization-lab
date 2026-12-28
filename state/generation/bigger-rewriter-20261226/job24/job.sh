# 28 Dec, afternoon: the bigger writer (n16) as a writing desk: prompts go into q/NAME.json ({key: prompt}), eight tries each come back as out/texts/NAME.json
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts q; S=mistralai/Mistral-Small-24B-Base-2501; V=/root/v/bin/python
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get $S > l1; [ -s l1 ] || bad download; say "the writer's base is there"
until [ -s n16/adapter_model.safetensors ]; do sleep 3; done; sleep 2; MERGE_BASE=$(tail -1 l1) python merge.py n16 /root/mn16 2>&1 | grep ^MERGED || bad merge; until [ -s vready ]; do sleep 3; done; say "WRITER READY"
exec $V desk.py /root/mn16 >> desk.log 2>&1
