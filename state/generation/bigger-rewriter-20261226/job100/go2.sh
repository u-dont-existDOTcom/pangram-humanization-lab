# 29 Dec: the writer learns advice, which he had hardly seen (8% of his texts, more than half of what is asked for)
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts q n16; S=mistralai/Mistral-Small-24B-Base-2501; V=/root/v/bin/python
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }; is(){ until [ -s $1 ]; do sleep 3; done; }
until [ -s out/texts/rev100.jsonl ] && ! pgrep -f "make100.py /root" > /dev/null; do sleep 3; done; for p in $(pgrep -f "VLLM::"); do kill -9 $p; done; sleep 4
$V make100b.py $(tail -1 l3) 3400 > g100b.log 2>&1; grep -a "^JUDGED\|^CHOSEN\|^NOTES\|^DAMAGED" g100b.log; [ -s out/texts/rev100b.jsonl ] || { tail -5 g100b.log; bad notes; }
cat out/texts/notes100b.jsonl >> out/texts/notes100.jsonl; cat out/texts/rev100b.jsonl >> out/texts/rev100.jsonl
is notes80.jsonl; is rev80.jsonl; python build100.py > b100.log 2>&1 || { tail -5 b100.log; bad build; }; cp b100.log out/texts/; grep -a ^PAIRS b100.log; say "PAIRS READY"
for p in $(pgrep -f "VLLM::"); do kill -9 $p; done; sleep 4; is l1; is n16/adapter_model.safetensors; sleep 2
python train.py --model $(tail -1 l1) --data train100.jsonl --out /root/n23 --start n16 --lr 5e-5 > t-n23.log 2>&1; grep -a ^TRAINED t-n23.log | cut -c1-200 || { tail -5 t-n23.log; bad training; }
python - <<P
import os, shutil, torch; from safetensors.torch import load_file, save_file
os.makedirs('keep/n23', exist_ok=True); [shutil.copy('/root/n23/' + q, 'keep/n23/') for q in ('adapter_config.json', 'training.json')]; save_file({k: v.to(torch.bfloat16) for k, v in load_file('/root/n23/adapter_model.safetensors').items()}, 'keep/n23/adapter_model.safetensors')
P
say "n23 TRAINED"; MERGE_BASE=$(tail -1 l1) python merge.py /root/n23 /root/mn16 2>&1 | grep ^MERGED || bad merge; say "WRITER READY"   # /root/mn16 is where the desk looks; n16/ holds n22, from which he goes on
exec $V desk.py /root/mn16 >> desk.log 2>&1
