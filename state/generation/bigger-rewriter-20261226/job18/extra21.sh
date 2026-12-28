# when the notes are done: the old detector on the 64 tries and the repairs, then the rows of texts that Pangram has read
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1
for i in $(seq 240); do [ -s out/texts/extra20.txt ] && break; sleep 5; done
python -c "import json; O=json.load(open('out/texts/n16x.json')); D={'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}; D.update({k:x['text'] for k,x in json.load(open('out/texts/fixed18.json')).items()}); json.dump(D,open('flat21.json','w'))"
python det.py score w8 flat21.json out/texts/w8-n16x.json 2>&1 | grep ^SCORED
/root/v/bin/python unrow21.py $(tail -1 l3) in21.json out/texts/unrow21.json > u21.log 2>&1; grep -a "^ROWS" u21.log || tail -5 u21.log
python det.py score /root/w16 unrow.json out/texts/w16-unrow21.json 2>&1 | grep ^SCORED; python det.py score w8 unrow.json out/texts/w8-unrow21.json 2>&1 | grep ^SCORED; echo "EXTRA21 READY"
