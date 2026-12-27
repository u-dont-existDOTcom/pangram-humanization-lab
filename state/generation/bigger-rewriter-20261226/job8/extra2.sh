cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base
until [ -e out/texts/extra.txt ]; do sleep 2; done
python -c "import json; T=json.load(open('tries8.json')); O={}; [O.setdefault(k.split('#')[0],[]).append(dict(t=v)) for k,v in T.items()]; json.dump(O,open('tries8l.json','w'))"
/root/v/bin/python notes9.py tn.json out/texts/big8.json sections8.json tries8l.json > n9.log 2>&1; grep -a ^NOTES n9.log || tail -4 n9.log
python det.py score /root/w8n tn.json out/texts/w8n-alltries.json 2>&1 | grep ^SCORED; echo done > out/texts/extra2.txt
