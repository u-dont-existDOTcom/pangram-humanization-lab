cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base; V=/root/v/bin/python
until [ -e out/texts/extra2.txt ]; do sleep 2; done
$V aino9.py req9.jsonl texts9.jsonl notes9.jsonl > n3.log 2>&1; grep -a "^NOTES\|^ART" n3.log || tail -4 n3.log; cp notes9.jsonl out/texts/; python build9.py; cp gen9.json out/texts/gen9-prompts.json
$V gen7.py /root/mn14 gen9.json out/texts/gen9.json 6 > g3.log 2>&1; grep -a ^WRITTEN g3.log || tail -4 g3.log
python -c "import json; O=json.load(open('out/texts/gen9.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('g9.json','w'))"
python det.py score /root/w8 g9.json out/texts/w8-gen9.json 2>&1 | grep ^SCORED
$V notes9.py gn.json out/texts/gen9.json > n4.log 2>&1; grep -a ^NOTES n4.log || tail -4 n4.log
python det.py score /root/w8n gn.json out/texts/w8n-gen9.json 2>&1 | grep ^SCORED; echo done > out/texts/extra3.txt
