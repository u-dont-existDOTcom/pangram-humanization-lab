# takes over from extra12 once its tries are scored (the notes of the kept ones aren't needed): goes on from Human beginnings, then repairs passing texts
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1; V=/root/v/bin/python
until grep -q SCORED extra12.log; do sleep 1; done
pkill -f extra12.sh; sleep 1; pkill -f notes9.py; pkill -f keep10.py; sleep 6
$V cont14.py /root/half cont-in.json out/texts/cont14.json 128 > c1.log 2>&1; grep -a "^WENT ON" c1.log || tail -6 c1.log
python -c "import json; O=json.load(open('out/texts/cont14.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('c14.json','w'))"
python det.py score w8 c14.json out/texts/w8-cont14.json 2>&1 | grep ^SCORED; echo done > out/texts/extra12.txt
$V mend12.py mend-in.json out/texts/mend12.json 4 > d1.log 2>&1; grep -a "^MENDED" d1.log || tail -6 d1.log
python -c "import json; O=json.load(open('out/texts/mend12.json')); json.dump({k:x['text'] for k,x in O.items()}, open('d12.json','w'))"
python det.py score w8 d12.json out/texts/w8-mend12.json 2>&1 | grep ^SCORED; echo done > out/texts/extra13.txt
