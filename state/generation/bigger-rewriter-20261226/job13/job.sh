# 28 Dec: the writer again, from clean pairs: whole notes (nothing to invent), clear articles only, no bylines, a setting for the writer's own voice. Once on the same 14B, once on a bigger base of 24B.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts; Q=Qwen/Qwen3-14B-Base; S=${S:-mistralai/Mistral-Small-24B-Base-2501}; V=${V:-/root/v/bin/python}; M=${M:-/root}; export WHOLE=1
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get openai/gpt-oss-20b > l1; [ -s l1 ] || bad download; (get $Q > l2; get Qwen/Qwen3-4B-Base > l3; get $S > l4) & say "open model there"
else for i in 1 2 3 4; do echo ok > l$i; done; echo ok > vready; fi
is(){ until [ -s $1 ]; do sleep 3; done; }; at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; }
is vready; $V fill13.py $(tail -1 l1) > f1.log 2>&1; grep -a "^JUDGED\|^FILLED" f1.log; [ -s notes13.jsonl ] || { tail -4 f1.log; bad filling; }; cp notes13.jsonl out/texts/
python build13.py || bad build; cp gen13.json out/texts/; say "PAIRS READY"
flat(){ python -c "import json; O=json.load(open('out/texts/$1.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8 flat.json out/texts/w8-$1.json 2>&1 | grep ^SCORED || echo "NOT SCORED $1"; }
home(){ python - <<P
import os, shutil
os.makedirs('out/$1x', exist_ok=True); [shutil.copy('$M/$1/' + q, 'out/$1x/') for q in ('adapter_config.json', 'training.json')]
try:
    import torch; from safetensors.torch import load_file, save_file; save_file({k: v.to(torch.bfloat16) for k, v in load_file('$M/$1/adapter_model.safetensors').items()}, 'out/$1x/adapter_model.safetensors')
except Exception as e: print('copied as it is', repr(e)[:80]); shutil.copy('$M/$1/adapter_model.safetensors', 'out/$1x/')
0; os.rename('out/$1x', 'out/$1')
P
}
write(){ # write NAME BASE BASEDIR
  python train.py --model $3 --data train13.jsonl --out $M/$1 --rank 64 --lr 7e-5 > t-$1.log 2>&1; grep -a ^TRAINED t-$1.log | cut -c1-200 || { tail -5 t-$1.log; echo "NO WRITER $1"; return 1; }; home $1; say "$1 TRAINED"
  MERGE_BASE=$3 python merge.py $M/$1 $M/m$1 2>&1 | grep ^MERGED || { echo "NO MERGE $1"; return 1; }
  $V gen7.py $M/m$1 gen13.json out/texts/$1.json 16 > g-$1.log 2>&1; grep -a ^WRITTEN g-$1.log || { tail -4 g-$1.log; echo "NO TEXTS $1"; return 1; }; at w8; is l3; flat $1; say "$1 TEXTS READY"; }
is l2; write n15 $Q $(tail -1 l2) || bad n15; rm -rf $M/mn15; is l4; write n16 $S $(tail -1 l4) || echo "the bigger one failed"
echo "JOB READY"
