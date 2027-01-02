# 2 Jan: n23 goes on as n25 and learns to say exactly the same in other words (PLAN-TASTE.md, part 7)
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts q n16 hold; S=mistralai/Mistral-Small-24B-Base-2501; V=/root/v/bin/python
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }; is(){ until [ -s $1 ]; do sleep 3; done; }
cp redesk.sh /root/redesk.sh; (apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync curl) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
for t in 1 2 3; do pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer >> install.log 2>&1 && touch installed && break; sleep 10; done; [ -e installed ] || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get openai/gpt-oss-120b > l3; [ -s l3 ] || bad download; say "open model there"; (get $S > l1) &
is vready; $V pairs320.py $(tail -1 l3) > g320.log 2>&1; cp g320.log out/texts/; grep -a "^RATED\|^KEPT\|^ROUND\|^PAIRED" g320.log; [ -s out/texts/pairs320.jsonl ] || { tail -5 g320.log; bad pairs; }
python build320.py > b320.log 2>&1 || { tail -5 b320.log; bad build; }; cp b320.log out/texts/; grep -a ^PAIRS b320.log; say "PAIRS READY"
for p in $(pgrep -f "VLLM::"); do kill -9 $p; done; sleep 4; is l1; is n16/adapter_model.safetensors; sleep 2
python train.py --model $(tail -1 l1) --data train320.jsonl --out /root/n25 --start n16 --lr 5e-5 --max-length 4096 > t-n25.log 2>&1; grep -a ^TRAINED t-n25.log | cut -c1-200 || { tail -5 t-n25.log; bad training; }
python - <<P
import os, shutil, torch; from safetensors.torch import load_file, save_file
os.makedirs('keep/n25', exist_ok=True); [shutil.copy('/root/n25/' + q, 'keep/n25/') for q in ('adapter_config.json', 'training.json')]; save_file({k: v.to(torch.bfloat16) for k, v in load_file('/root/n25/adapter_model.safetensors').items()}, 'keep/n25/adapter_model.safetensors')
P
cp keep/n25/training.json out/texts/training-n25.json; say "n25 TRAINED"; MERGE_BASE=$(tail -1 l1) python merge.py /root/n25 /root/mn16 2>&1 | grep ^MERGED || bad merge; say "WRITER READY"
exec $V desk.py /root/mn16 >> desk.log 2>&1
