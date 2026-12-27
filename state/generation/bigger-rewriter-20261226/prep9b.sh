set -e
cd ~/claude-work/hip-test/run3; mkdir -p job9/out/texts job9/out/many job9late/n14 job9late/w8 job9late/w8n; H=/mnt/hdd/home/joel/claude-train
cp job8/{gen7.py,merge.py,det.py,notes7.py,notes9.py,judge9.py} job9/; cp $H/run7/out/n14/adapter_{config.json,model.safetensors} job9late/n14/; for d in w8 w8n; do [ -s $H/run8b/out/$d/adapter_model.safetensors ] && cp $H/run8b/out/$d/adapter_* job9late/$d/; done
python3 - <<'E'
import json
s=open('job4/dpo2.py').read()
s=s.replace("""D = [dict(prompt='<source_text>\\n%s\\n</source_text>\\n\\n<target_text>\\n' % r['source'].strip(), ""","D = [dict(prompt=r['prompt'], ").replace("""spin = [json.loads(l) for l in open('spin.jsonl')] if os.path.exists('spin.jsonl') and False else []; n3 = len(spin) // 2; spin = spin[(k - 2) * n3:(k - 1) * n3]""","spin = []").replace("learning_rate=4e-5","learning_rate=float(os.environ.get('LR', '3e-5'))")
s=s.replace('PAIRS: {"source","chosen","rejected"}','PAIRS: {"prompt","chosen","rejected"}'); assert "r['prompt']" in s; open('job9/dpo9.py','w').write(s)
G=json.load(open('/mnt/hdd/home/joel/claude-train/run7/out/texts/gen7.json')); json.dump({k:v for k,v in G.items() if k.startswith(('ms|','nn|')) and '|person|' not in k},open('job9/test9.json','w'),ensure_ascii=False)
E
cat > job9/job.sh <<'E'
# 27 Dec: the first round led by detectors that go with Pangram. The writer from notes (n14) is moved towards those of its own tries that both detectors take for a person's and that keep the notes. No Pangram reading goes in.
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
python dpo9.py $M/mn14 sel-9.jsonl $M/p1m $M/p1 > dpo.log 2>&1; grep -a "^pairs\|ROUND TRAINED" dpo.log; [ -s $M/p1/adapter_model.safetensors ] || { tail -5 dpo.log; bad dpo; }; say "ROUND 1 TRAINED"
$V gen7.py $M/p1m test9.json out/texts/p1-test.json 12 > g0.log 2>&1; grep -a ^WRITTEN g0.log || { tail -4 g0.log; bad gen; }
until [ -e loaded ]; do sleep 3; done; until [ -s w8n/adapter_model.safetensors ]; do sleep 3; done; export DET_MODEL=Qwen/Qwen3-4B-Base
python -c "import json; O=json.load(open('out/texts/p1-test.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('p1.json','w'))"
python det.py score w8 p1.json out/texts/w8-p1.json 2>&1 | grep ^SCORED || bad score
$V notes9.py pn.json out/texts/p1-test.json > n1.log 2>&1; grep -a ^NOTES n1.log || { tail -4 n1.log; bad notes; }; python det.py score w8n pn.json out/texts/w8n-p1.json 2>&1 | grep ^SCORED || bad score of notes
$V judge9.py test9.json out/texts/p1-test.json out/texts/judge-p1.json > j1.log 2>&1; grep -a ^JUDGED j1.log || { tail -4 j1.log; bad judge; }; say "TEST READY"
mkdir -p out/p1x; python - <<'P'
import os
M = os.environ.get('M', '/root')
try:
    import torch; from safetensors.torch import load_file, save_file
    d = load_file(M + '/p1/adapter_model.safetensors'); save_file({k: v.to(torch.bfloat16) for k, v in d.items()}, 'out/p1x/adapter_model.safetensors', metadata={'format': 'pt'})
except ImportError: open('out/p1x/adapter_model.safetensors', 'w').write('x')
P
cp $M/p1/adapter_config.json out/p1x/; echo done > out/p1x/done; mv out/p1x out/p1; echo "JOB READY"
E
bash -n job9/job.sh; python3 -m py_compile job9/*.py; rm -rf job9/__pycache__; ls job9 job9late/*
