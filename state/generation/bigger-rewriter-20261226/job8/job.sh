# 27 Dec, 09:50 UTC. A detector that can only learn whose points a text makes: one and the same writer (the 14B from notes) words persons' notes and models' notes on the same subjects. No Pangram reading goes in. Then: does it go with Pangram's readings, also within one text? And it scores 16 tries each at the settings "explain: many" with "colour: some" and "many".
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=/root/v/bin/python
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; d('$1', ignore_patterns=['original/*','metal/*'])" > /dev/null 2>&1; }
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors hf_transfer || bad install
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 || bad vllm
get openai/gpt-oss-20b || bad download; (get unsloth/gemma-3-12b-it; get $B; get Qwen/Qwen3-4B-Base; echo loaded > /root/loaded) & say "first model there"
head -1600 req8.jsonl > ra; tail -n +1601 req8.jsonl > rb
$V ai8.py openai/gpt-oss-20b ra ai8a.jsonl > a1.log 2>&1; grep -a ^ARTICLES a1.log || { tail -4 a1.log; bad articles; }
until [ -e /root/loaded ]; do sleep 3; done; $V ai8.py unsloth/gemma-3-12b-it rb ai8c.jsonl > a2.log 2>&1; grep -a ^ARTICLES a2.log || { tail -4 a2.log; bad articles; }
cat ai8a.jsonl ai8c.jsonl ai8b.jsonl > ai8.jsonl
$V notes7.py ai8.jsonl notes8m.jsonl > n1.log 2>&1; grep -a ^NOTES n1.log || { tail -4 n1.log; bad notes; }
$V notes7.py hum8b.jsonl notes8p1.jsonl > n2.log 2>&1; grep -a ^NOTES n2.log || { tail -4 n2.log; bad notes; }; cat notes8p0.jsonl notes8p1.jsonl > notes8p.jsonl; say "NOTES READY"
python build8.py prompts || bad prompts; MERGE_BASE=$B python merge.py n14 /root/mn14 2>&1 | grep ^MERGED || bad merge
$V gen7.py /root/mn14 big8.json out/texts/big8.json 16 > g0.log 2>&1; grep -a ^WRITTEN g0.log || { tail -4 g0.log; bad gen; }; say "TRIES READY"
$V gen7.py /root/mn14 gen8.json worded8.json 1 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }; say "WORDED"
python build8.py detector || bad build; export DET_MODEL=Qwen/Qwen3-4B-Base; python det.py train det8.jsonl /root/w8 > det.log 2>&1; grep -a "HELD OUT\|^train" det.log || { tail -4 det.log; bad detector; }; say "DETECTOR TRAINED"
python det.py score /root/w8 lab8.json out/texts/w8-lab.json 2>&1 | grep ^SCORED; python det.py score /root/w8 tries8.json out/texts/w8-tries.json 2>&1 | grep ^SCORED
python -c "import json; O=json.load(open('out/texts/big8.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('b8.json','w'))"; python det.py score /root/w8 b8.json out/texts/w8-big.json 2>&1 | grep ^SCORED; say "SCORES READY"; sleep 60; mkdir -p out/w8x; cp /root/w8/adapter_* /root/w8/heldout.json out/w8x/; mv out/w8x out/w8; echo "JOB READY"
