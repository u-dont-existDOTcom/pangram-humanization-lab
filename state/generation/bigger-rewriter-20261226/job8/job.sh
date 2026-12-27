# 27 Dec, 10:45 UTC, second start (the first stopped on a missing file after the notes). A detector that can only learn whose points a text makes: one and the same writer (the 14B from notes) words persons' notes and models' notes on the same subjects. A second one reads the bare notes. No Pangram reading goes in. Then: do they go with Pangram's readings, also within one subject? And 16 tries each at "explain: many" with "colour: some" and "many".
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; d('$1', ignore_patterns=['original/*','metal/*'])" > /dev/null 2>&1; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors hf_transfer 2>/dev/null || bad install
get openai/gpt-oss-20b & G=$!
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 || bad vllm
wait $G || bad download; say "first model there"
fi
(if [ -z "$DRY" ]; then get $B; get Qwen/Qwen3-4B-Base; fi; until [ -s n14/adapter_model.safetensors ]; do sleep 5; done; MERGE_BASE=$B python merge.py n14 /root/mn14 > merge.out 2>&1; echo done > merged) &
$V aino8.py req8.jsonl texts8.jsonl notes8.jsonl > n1.log 2>&1; grep -a "^NOTES\|^ARTICLES" n1.log; grep -qa ^NOTES n1.log || { tail -4 n1.log; bad notes; }; cp notes8.jsonl out/texts/; say "NOTES READY"
python build8.py prompts || bad prompts
until [ -e merged ]; do sleep 3; done; grep -a ^MERGED merge.out || { tail -3 merge.out; bad merge; }
$V gen7.py /root/mn14 big8.json out/texts/big8.json 16 > g0.log 2>&1; grep -a ^WRITTEN g0.log || { tail -4 g0.log; bad gen; }; say "TRIES READY"
$V gen7.py /root/mn14 gen8.json out/texts/worded8.json 1 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }; say "WORDED"
python build8.py detectors || bad build
python -c "import json; O=json.load(open('out/texts/big8.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('b8.json','w'))"
export DET_MODEL=Qwen/Qwen3-4B-Base; W8=${W8:-/root/w8}
python det.py train det8.jsonl $W8 > det.log 2>&1; grep -a "HELD OUT\|^train" det.log; [ -s $W8/heldout.json ] || { tail -4 det.log; bad detector; }
for f in lab tries; do python det.py score $W8 ${f}8.json out/texts/w8-$f.json 2>&1 | grep ^SCORED; done; python det.py score $W8 b8.json out/texts/w8-big.json 2>&1 | grep ^SCORED; say "DETECTOR ON TEXTS READY"
python det.py train det8n.jsonl ${W8}n > detn.log 2>&1; grep -a "HELD OUT\|^train" detn.log; [ -s ${W8}n/heldout.json ] || { tail -4 detn.log; bad detector on notes; }
python det.py score ${W8}n labnotes8.json out/texts/w8n-lab.json 2>&1 | grep ^SCORED; say "SCORES READY"
mkdir -p out/w8x out/w8nx; cp $W8/adapter_* $W8/heldout.json out/w8x/; cp ${W8}n/adapter_* ${W8}n/heldout.json out/w8nx/; mv out/w8x out/w8; mv out/w8nx out/w8n; echo "JOB READY"
