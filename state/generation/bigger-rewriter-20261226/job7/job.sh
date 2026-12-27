# 27 Dec, 08:00 UTC. A writer in place of a rewriter: the draft is taken apart into notes (open model), and the 14B, trained on notes -> a person's article, writes the text anew. It has no sentences to stay close to. How much it may explain and how unexpected it may get are settings in front of the notes (Joel, 07:07).
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=/root/v/bin/python
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors hf_transfer || bad install
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 || bad vllm
(python -c "from huggingface_hub import snapshot_download as d; d('$B')" > /dev/null 2>&1 &) ; python -c "from huggingface_hub import snapshot_download as d; d('openai/gpt-oss-20b', ignore_patterns=['original/*','metal/*'])" > /dev/null 2>&1 || bad download; say downloaded
$V notes7.py testsrc7.jsonl testnotes7.jsonl > n0.log 2>&1; grep -a ^NOTES n0.log || { tail -5 n0.log; bad notes; }; cp testnotes7.jsonl out/texts/
$V notes7.py src7.jsonl notes7.jsonl > n1.log 2>&1; grep -a ^NOTES n1.log || { tail -5 n1.log; bad notes; }; say "NOTES READY"; cp notes7.jsonl out/texts/
python build7.py || bad build; cp gen7.json out/texts/; rm -rf /root/hf/hub/models--openai--gpt-oss-20b
python -c "from huggingface_hub import snapshot_download as d; d('$B')" > /dev/null 2>&1; python train.py --model $B --data train7.jsonl --out /root/n14 --rank 64 --lr 7e-5 > train7.log 2>&1; grep -a ^TRAINED train7.log | cut -c1-250 || { tail -5 train7.log; bad training; }
MERGE_BASE=$B python merge.py /root/n14 /root/mn14 2>&1 | grep ^MERGED || bad merge
$V gen7.py /root/mn14 gen7.json out/texts/n14-gen7.json 4 > g7.log 2>&1; grep -a ^WRITTEN g7.log || { tail -5 g7.log; bad gen; }; say "TEXTS READY"; sleep 70
python - <<P
import os, shutil, torch
from safetensors import safe_open
from safetensors.torch import save_file
os.makedirs('out/n14x', exist_ok=True); D = {}
with safe_open('/root/n14/adapter_model.safetensors', 'pt') as f:
    for k in f.keys(): D[k] = f.get_tensor(k).to(torch.bfloat16)
save_file(D, 'out/n14x/adapter_model.safetensors'); [shutil.copy('/root/n14/' + q, 'out/n14x/') for q in ('adapter_config.json', 'training.json')]; os.rename('out/n14x', 'out/n14')
P
echo "JOB READY"
