# 29 Dec, evening: the writer learns from the notes of machine drafts, which is what he gets in use (n23 goes on as n24)
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts q n16 hold; S=mistralai/Mistral-Small-24B-Base-2501; V=/root/v/bin/python
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }; is(){ until [ -s $1 ]; do sleep 3; done; }
cp redesk.sh /root/redesk.sh; mv gen110.json q/ 2>/dev/null; mv gen111.json hold/ 2>/dev/null; (apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync curl) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get openai/gpt-oss-120b > l3; [ -s l3 ] || bad download; say "open model there"; (get $S > l1) &
is vready; $V pairs110.py $(tail -1 l3) > g110.log 2>&1; grep -a "^ARTICLES\|^DRAFTS\|^PAIRED" g110.log; [ -s out/texts/pairs110.jsonl ] || { tail -5 g110.log; bad pairs; }
python build110.py > b110.log 2>&1 || { tail -5 b110.log; bad build; }; cp b110.log out/texts/; grep -a ^PAIRS b110.log; say "PAIRS READY"
for p in $(pgrep -f "VLLM::"); do kill -9 $p; done; sleep 4; is l1; is n16/adapter_model.safetensors; sleep 2
MERGE_BASE=$(tail -1 l1) python merge.py /root/job/n16 /root/mn16 2>&1 | grep ^MERGED || bad merge
$V desk.py /root/mn16 > desk1.log 2>&1 &
until [ -e q/gen110.done ]; do sleep 2; done; for p in $(pgrep -f "desk.py /root/mn16") $(pgrep -f "VLLM::"); do kill -9 $p; done; sleep 4; sed -i '/JOB READY/d' job.log; say "n23 HAS WRITTEN"
python train.py --model $(tail -1 l1) --data train110.jsonl --out /root/n24 --start n16 --lr 5e-5 > t-n24.log 2>&1; grep -a ^TRAINED t-n24.log | cut -c1-200 || { tail -5 t-n24.log; bad training; }
python - <<P
import os, shutil, torch; from safetensors.torch import load_file, save_file
os.makedirs('keep/n24', exist_ok=True); [shutil.copy('/root/n24/' + q, 'keep/n24/') for q in ('adapter_config.json', 'training.json')]; save_file({k: v.to(torch.bfloat16) for k, v in load_file('/root/n24/adapter_model.safetensors').items()}, 'keep/n24/adapter_model.safetensors')
P
say "n24 TRAINED"; rm -rf /root/mn16; MERGE_BASE=$(tail -1 l1) python merge.py /root/n24 /root/mn16 2>&1 | grep ^MERGED || bad merge; mv hold/*.json q/; say "WRITER READY"
exec $V desk.py /root/mn16 >> desk.log 2>&1
