# 27 Dec, evening: is choosing enough? The first writer (n14) makes 256 tries of each of the 28 drafts, the two detectors choose. On its texts a high score has meant 90 to 100% Human eight times out of eight. And the second round at 40% of its strength.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}; M=${M:-/root}; export MERGE_BASE=$B DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; d('$1', ignore_patterns=['original/*','metal/*'])" > /dev/null 2>&1; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors hf_transfer 2>/dev/null || bad install
get $B & G=$!
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 || bad vllm
wait $G || bad download; (get openai/gpt-oss-20b; get Qwen/Qwen3-4B-Base; echo ok > loaded) & say "base there"
else echo ok > loaded; fi
at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; }
flat(){ python -c "import json,sys; O=json.load(open(sys.argv[1])); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open(sys.argv[2],'w'))" $1 $2; }
sift(){ # sift TAG PROMPTS: text detector on all, then notes, notes detector and judge on what it likes
  flat out/texts/$1.json flat.json; python det.py score w8 flat.json out/texts/w8-$1.json 2>&1 | grep ^SCORED || bad score $1
  python keep10.py out/texts/$1.json out/texts/w8-$1.json out/texts/kept-$1.json $2 keptp-$1.json || bad keep $1
  $V notes9.py bare-$1.json out/texts/kept-$1.json > n-$1.log 2>&1; grep -a ^NOTES n-$1.log || { tail -4 n-$1.log; bad notes $1; }; python det.py score w8n bare-$1.json out/texts/w8n-$1.json 2>&1 | grep ^SCORED || bad score of notes $1; say "$1 SCORED"
  $V judge10.py keptp-$1.json out/texts/kept-$1.json out/texts/judge-$1.json medium > j-$1.log 2>&1; grep -a ^JUDGED j-$1.log || { tail -4 j-$1.log; bad judge $1; }; say "$1 READY"; }
at n14; python merge10.py $M/mn14 n14 > m1.log 2>&1; grep -a ^MERGED m1.log || { tail -3 m1.log; bad merge; }
$V gen7.py $M/mn14 many10.json out/texts/many10.json 128 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }; say "TRIES READY"
until [ -e loaded ]; do sleep 3; done; at w8; at w8n
(at zp1; at zp2; rm -rf $M/mn14; python merge10.py $M/half n14 zp1 zp2:0.4 > m2.log 2>&1; echo done > merged2) &
sift many10 many10.json
for e in low medium; do $V judge10.py calp.json cal.json out/texts/cal-$e.json $e > c-$e.log 2>&1; grep -a ^JUDGED c-$e.log || tail -3 c-$e.log; done
until [ -e merged2 ]; do sleep 3; done; grep -a "^MERGED\|^adapter" m2.log || { tail -3 m2.log; bad merge 2; }
$V gen7.py $M/half half10.json out/texts/half10.json 64 > g2.log 2>&1; grep -a ^WRITTEN g2.log || { tail -4 g2.log; bad gen 2; }; sift half10 half10.json
echo "JOB READY"
