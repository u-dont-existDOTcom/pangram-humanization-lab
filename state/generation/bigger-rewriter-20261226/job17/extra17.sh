# after the two writers: other plans, chosen by the notes detector, written by both writers
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True HF_HUB_ENABLE_HF_TRANSFER=1 WHOLE=1; V=${V:-/root/v/bin/python}; M=${M:-/root}; say(){ echo "== $(date -u +%T) $*"; }
[ -n "$DRY" ] && echo ok > l5 || python -c "from huggingface_hub import snapshot_download as d; print(d('openai/gpt-oss-120b', ignore_patterns=['original/*','metal/*']))" > l5 2>/dev/null; say "big model there"
until grep -qa "JOB READY" job.log; do sleep 2; done
$V plan17.py $(tail -1 l5) out/texts/plans17.json 8 > p1.log 2>&1; grep -a "^PLANS" p1.log || tail -5 p1.log
DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8n bare17.json out/texts/w8n-plans17.json 2>&1 | grep ^SCORED; python sel17.py; say "PLANS CHOSEN"
flat(){ python -c "import json; O=json.load(open('out/texts/$1.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8 flat.json out/texts/w8-$1.json 2>&1 | grep ^SCORED; }
if [ -d $M/mn16 ]; then $V gen7.py $M/mn16 gen17.json out/texts/p16.json 12 > g16.log 2>&1; grep -a ^WRITTEN g16.log || tail -4 g16.log; flat p16; say "n16 WROTE THE PLANS"; rm -rf $M/mn16; fi
[ -d $M/mn15 ] || MERGE_BASE=$(tail -1 l2) python merge.py $M/n15 $M/mn15 2>&1 | grep ^MERGED
$V gen7.py $M/mn15 gen17.json out/texts/p15.json 12 > g15.log 2>&1; grep -a ^WRITTEN g15.log || tail -4 g15.log; flat p15; say "n15 WROTE THE PLANS"; echo done > out/texts/extra17.txt
