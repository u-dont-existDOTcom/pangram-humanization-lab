# 28 Dec: twelve fresh drafts go the whole way: notes, tries, the best one is read, the Human beginning is kept and the writer goes on from there. Passing texts are repaired by a big open model, change by change.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts q; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}; M=${M:-/root}; export MERGE_BASE=$B WHOLE=1
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
(get openai/gpt-oss-120b > l1; get openai/gpt-oss-20b > l2; get Qwen/Qwen3-4B-Base > l3) & get $B > l4; [ -s l4 ] || bad download; say "writer's base there"
else for i in 1 2 3 4; do echo ok > l$i; done; echo ok > vready; fi
is(){ until [ -s $1 ]; do sleep 3; done; }; at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; }
(at n14; at zp1; at zp2; CUDA_VISIBLE_DEVICES= python merge10.py $M/half n14 zp1 zp2:0.4 > m2.log 2>&1; echo done > merged2) &
is vready; is l1; $V first12.py $(tail -1 l1) > f1.log 2>&1; grep -a "^DRAFTS\|^MENDED" f1.log || { tail -5 f1.log; bad first; }; say "MENDED"
python - <<'P'
import json
D = json.load(open('haiku12.json')); D.update(json.load(open('out/texts/drafts12.json'))); json.dump(D, open('drafts-all.json', 'w'), ensure_ascii=False); json.dump(D, open('out/texts/drafts-all.json', 'w'), ensure_ascii=False)
open('texts12.jsonl', 'w').write(''.join(json.dumps(dict(id=k, text=t), ensure_ascii=False) + '\n' for k, t in D.items())); print('FRESH', len(D))
P
is l2; NMOD=$(tail -1 l2) $V notes7.py texts12.jsonl notes12.jsonl > n1.log 2>&1; [ -s notes12.jsonl ] || { tail -4 n1.log; bad notes; }; cp notes12.jsonl out/texts/; python build12.py || bad build
is merged2; grep -a "^MERGED" m2.log || { tail -3 m2.log; bad merge; }
at w8; is l3; export DET_MODEL=Qwen/Qwen3-4B-Base; for f in d12:w8-mend12 open12:w8-open12; do python det.py score w8 ${f%:*}.json out/texts/${f#*:}.json 2>&1 | grep ^SCORED || bad score; done; say "REPAIRS SCORED"
$V gen7.py $M/half fresh12.json out/texts/fresh12.json ${N:-40} > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }
flat(){ python -c "import json; O=json.load(open('out/texts/$1.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; python det.py score w8 flat.json out/texts/w8-$1.json 2>&1 | grep ^SCORED || echo "NOT SCORED $1"; }
flat fresh12; echo "JOB READY"
# then it waits for beginnings to go on from (q/NAME.json), one after the other
until [ -e q/STOP ]; do for f in q/*.json; do [ -e "$f" ] || continue; n=$(basename $f .json); [ -e q/$n.done ] && continue; $V cont14.py $M/half $f out/texts/$n.json 96 > c-$n.log 2>&1; grep -a "^WENT ON" c-$n.log || tail -4 c-$n.log; flat $n; echo done > q/$n.done; say "QUEUE $n done"; done; sleep 3; done
