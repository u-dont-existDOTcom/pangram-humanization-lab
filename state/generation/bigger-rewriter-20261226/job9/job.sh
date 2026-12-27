# 27 Dec: two rounds led by the detectors that go with Pangram. The writer from notes (n14) is moved towards those of its own tries that both detectors take for a person's and that keep the notes. No Pangram reading goes in.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}; M=${M:-/root}
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; d('$1', ignore_patterns=['original/*','metal/*'])" > /dev/null 2>&1; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" safetensors hf_transfer 2>/dev/null || bad install
get $B & G=$!
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 || bad vllm
wait $G || bad download; (get openai/gpt-oss-20b; get Qwen/Qwen3-4B-Base; echo ok > loaded) & say "base there"
else echo ok > loaded; fi
until [ -s n14/adapter_model.safetensors ]; do sleep 3; done; MERGE_BASE=$B python merge.py n14 $M/mn14 > merge.out 2>&1; grep -a ^MERGED merge.out || { tail -3 merge.out; bad merge; }
export DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1; ready(){ until [ -e loaded ]; do sleep 3; done; until [ -s w8n/adapter_model.safetensors ]; do sleep 3; done; }
look(){ # look TEXTS.json PROMPTS.json TAG: both detectors, the bare notes and the open judge
  python -c "import json,sys; O=json.load(open(sys.argv[1])); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))" $1
  python det.py score w8 flat.json out/texts/w8-$3.json 2>&1 | grep ^SCORED || bad score $3
  $V notes9.py bare-$3.json $1 > n-$3.log 2>&1; grep -a ^NOTES n-$3.log || { tail -4 n-$3.log; bad notes $3; }; python det.py score w8n bare-$3.json out/texts/w8n-$3.json 2>&1 | grep ^SCORED || bad score of notes $3
  $V judge9.py $2 $1 out/texts/judge-$3.json > j-$3.log 2>&1; grep -a ^JUDGED j-$3.log || { tail -4 j-$3.log; bad judge $3; }; }
half(){ mkdir -p out/$1x; python - $M/$1 out/$1x <<'P'
import sys
a, b = sys.argv[1:3]
try:
    import torch; from safetensors.torch import load_file, save_file
    d = load_file(a + '/adapter_model.safetensors'); save_file({k: v.to(torch.bfloat16) for k, v in d.items()}, b + '/adapter_model.safetensors', metadata={'format': 'pt'})
except ImportError: open(b + '/adapter_model.safetensors', 'w').write('x')
P
cp $M/$1/adapter_config.json out/$1x/; echo done > out/$1x/done; mv out/$1x out/$1; }
if [ ! -s sel-1.jsonl ]; then ready; [ -s r1/judge-gen9.json ] || { $V judge9.py r1/gen9-prompts.json r1/gen9.json r1/judge-gen9.json > j0.log 2>&1; grep -a ^JUDGED j0.log || { tail -4 j0.log; bad judge; }; cp r1/judge-gen9.json out/texts/; }; python sel9.py r1 sel-1.jsonl || bad selection; cp sel-1.jsonl out/texts/; fi
prev=mn14
for k in 1 2; do
  python dpo9.py $M/$prev sel-$k.jsonl $M/p${k}m $M/p$k > dpo$k.log 2>&1; grep -a "^pairs\|ROUND TRAINED" dpo$k.log; [ -s $M/p$k/adapter_model.safetensors ] || { tail -5 dpo$k.log; bad dpo $k; }; say "ROUND $k TRAINED"; [ $prev = mn14 ] || rm -rf $M/$prev
  $V gen7.py $M/p${k}m test9.json out/texts/p$k-test.json 12 > g$k.log 2>&1; grep -a ^WRITTEN g$k.log || { tail -4 g$k.log; bad gen $k; }; ready; look out/texts/p$k-test.json test9.json p$k; say "TEST $k READY"
  (half p$k) &
  if [ $k = 1 ]; then mkdir -p r2; cp r1/gen9-prompts.json r2/; $V gen7.py $M/p1m r1/gen9-prompts.json out/texts/r2-gen9.json 6 > g12.log 2>&1; grep -a ^WRITTEN g12.log || { tail -4 g12.log; bad gen; }; look out/texts/r2-gen9.json r1/gen9-prompts.json r2; cp out/texts/r2-gen9.json r2/gen9.json; for f in w8 w8n judge; do cp out/texts/$f-r2.json r2/$f-gen9.json; done; python sel9.py r2 sel-2.jsonl || bad selection; cp sel-2.jsonl out/texts/; say "SECOND TRIES READY"; fi
  prev=p${k}m
done
wait; echo "JOB READY"
