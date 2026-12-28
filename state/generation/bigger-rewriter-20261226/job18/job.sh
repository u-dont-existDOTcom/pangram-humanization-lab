# 28 Dec, morning: the bigger writer passes more often AND writes better, but our detector was taught with the old writer's texts and doesn't know its own. So: a detector taught with this writer's texts, 64 tries for each of 40 drafts, the best ones judged and repaired by a big open model.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts; S=${S:-mistralai/Mistral-Small-24B-Base-2501}; V=${V:-/root/v/bin/python}; M=${M:-/root}; export WHOLE=1 DET_MODEL=Qwen/Qwen3-4B-Base
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get $S > l1; [ -s l1 ] || bad download; (get Qwen/Qwen3-4B-Base > l2; get openai/gpt-oss-120b > l3) & say "the writer's base is there"
else for i in 1 2 3; do echo ok > l$i; done; echo ok > vready; fi
is(){ until [ -s $1 ]; do sleep 3; done; }; at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; sleep 2; }
at n16; MERGE_BASE=$(tail -1 l1) python merge.py n16 $M/mn16 2>&1 | grep ^MERGED || bad merge; is vready
$V gen7.py $M/mn16 word18.json out/texts/worded18.json 1 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad wording; }; say "WORDED"
python - <<'P'
import json, random
O = json.load(open('out/texts/worded18.json')); w = lambda t: len(t.split()); ok = lambda k: O[k][0]['ended'] and w(O[k][0]['t']) > 80; ids = sorted({k[2:] for k in O}); R = [dict(t=O[a + '|' + i][0]['t'], y=int(a == 'p'), g='person' if a == 'p' else 'model', id=i) for i in ids if ok('p|' + i) and ok('m|' + i) for a in 'pm']; random.Random(8).shuffle(R); open('det18.jsonl', 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); print('DETECTOR TEXTS', len(R), flush=True)
P
is l2; python det.py train det18.jsonl $M/w16 > d1.log 2>&1; grep -a "HELD OUT\|^train" d1.log; [ -s $M/w16/heldout.json ] || { tail -4 d1.log; bad detector; }; mkdir -p out/w16x; cp $M/w16/adapter_* $M/w16/heldout.json out/w16x/; mv out/w16x out/w16; python det.py score $M/w16 exam18.json out/texts/w16-exam18.json 2>&1 | grep ^SCORED; say "DETECTOR READY"
$V gen7.py $M/mn16 gen18.json out/texts/n16x.json 32 > g2.log 2>&1; grep -a ^WRITTEN g2.log || { tail -4 g2.log; bad tries; }
python -c "import json; O=json.load(open('out/texts/n16x.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; python det.py score $M/w16 flat.json out/texts/w16-n16x.json 2>&1 | grep ^SCORED || bad score; say "TRIES SCORED"
is l3; $V judge18.py $(tail -1 l3) > j1.log 2>&1; grep -a "^JUDGED\|^REPAIRED" j1.log; [ -s fixed.json ] && python det.py score $M/w16 fixed.json out/texts/w16-fixed18.json 2>&1 | grep ^SCORED || tail -4 j1.log
echo "JOB READY"
# waits for beginnings to go on from (q/NAME.json)
mkdir -p q; until [ -e q/STOP ]; do for f in q/*.json; do [ -e "$f" ] || continue; n=$(basename $f .json); [ -e q/$n.done ] && continue; $V cont14.py $M/mn16 $f out/texts/$n.json 48 > c-$n.log 2>&1; grep -a "^WENT ON" c-$n.log || tail -4 c-$n.log; python -c "import json; O=json.load(open('out/texts/$n.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; python det.py score $M/w16 flat.json out/texts/w16-$n.json 2>&1 | grep ^SCORED; echo done > q/$n.done; say "QUEUE $n done"; done; sleep 3; done
