# 27 Dec, night: a council of detectors. The first one is right on texts nobody chose by it and less so on the best of 256. Four new ones from other base models, taught with the tries that fooled the first; a text goes on only if they agree. No Pangram reading goes in; 130 readings are the exam.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}; M=${M:-/root}; export MERGE_BASE=$B WHOLE=1
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf'])" > /dev/null 2>&1; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get Qwen/Qwen3-4B-Base || bad download; (get unsloth/mistral-7b-v0.3; echo ok > l1; get unsloth/Llama-3.2-3B; echo ok > l2; get $B; echo ok > l3; get openai/gpt-oss-20b; echo ok > l4) & say "first model there"
else for i in 1 2 3 4; do echo ok > l$i; done; echo ok > vready; fi
is(){ until [ -e $1 ]; do sleep 3; done; }; at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; }
teach(){ # teach NAME BASEMODEL [--steps N]
  DET_MODEL=$2 python det.py train det11.jsonl $M/$1 $3 $4 > d-$1.log 2>&1; grep -a "HELD OUT\|^train" d-$1.log; [ -s $M/$1/heldout.json ] || { tail -4 d-$1.log; echo "NO DETECTOR $1"; return; }
  for f in exam11 pool11; do DET_MODEL=$2 python det.py score $M/$1 $f.json out/texts/$1-$f.json 2>&1 | grep ^SCORED; done; echo "$1 $2" >> council; mkdir -p out/$1x; cp $M/$1/adapter_* $M/$1/heldout.json out/$1x/; mv out/$1x out/$1; say "$1 READY"; }
teach da Qwen/Qwen3-4B-Base; is l1; teach db unsloth/mistral-7b-v0.3; is l2; teach dc unsloth/Llama-3.2-3B; is l3
(at n14; at zp1; at zp2; python merge10.py $M/half n14 zp1 zp2:0.4 > m2.log 2>&1; echo done > merged2) &
teach dd $B --steps 260; [ -s council ] || bad council
is merged2; grep -a "^MERGED" m2.log || { tail -3 m2.log; bad merge; }; is vready
$V gen7.py $M/half shapes11.json out/texts/shapes11.json 48 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }; say "SHAPES WRITTEN"
python -c "import json; O=json.load(open('out/texts/shapes11.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('sh.json','w'))"
at w8; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8 sh.json out/texts/w8-shapes11.json 2>&1 | grep ^SCORED || bad score; while read n b; do DET_MODEL=$b python det.py score $M/$n sh.json out/texts/$n-shapes11.json 2>&1 | grep ^SCORED; done < council; say "SHAPES SCORED"
python - <<'P'
import json, collections, glob, os
O = json.load(open('out/texts/shapes11.json')); S = [json.load(open(f)) for f in glob.glob('out/texts/*-shapes11.json')]; P = json.load(open('pool11.json')); K = {}; C = collections.defaultdict(list)
for k in S[0]:
    a, i = k.rsplit('#', 1)
    if O[a][int(i)]['ended']: C[a.split('|', 1)[1]].append((sorted(s[k][0] for s in S)[1], k))
for r, q in C.items():
    for s, k in sorted(q, reverse=True)[:30]: a, i = k.rsplit('#', 1); K['shapes|' + a + '~' + i] = [O[a][int(i)]]
U = [json.load(open(f)) for f in glob.glob('out/texts/d?-pool11.json')]; C = collections.defaultdict(list)
for k in U[0]: C[k.rsplit('#', 1)[0].split('|', 2)[2]].append((sorted(s[k][0] for s in U)[len(U) // 2 - 1], k))
for r, q in C.items():
    for s, k in sorted(q, reverse=True)[:40]: K[k.replace('#', '~')] = [dict(t=P[k])]
json.dump(K, open('kept11.json', 'w'), ensure_ascii=False); print('KEPT', len(K), flush=True)
P
is l4; $V notes9.py bare11.json kept11.json > n1.log 2>&1; grep -a ^NOTES n1.log || { tail -4 n1.log; bad notes; }; at w8n; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8n bare11.json out/texts/w8n-kept11.json 2>&1 | grep ^SCORED || bad score of notes
echo "JOB READY"
