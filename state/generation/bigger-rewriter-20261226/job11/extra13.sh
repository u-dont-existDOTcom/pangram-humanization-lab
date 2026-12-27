# after extra12: the texts that read Human are repaired by the big open model, change by change, and scored again
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1; V=/root/v/bin/python
until [ -s out/texts/extra12.txt ]; do sleep 2; done
until grep -qa LOADED120 dl120.log; do sleep 2; done
$V mend12.py mend-in.json out/texts/mend12.json 4 > d1.log 2>&1; grep -a "^MENDED" d1.log || tail -6 d1.log
python -c "import json; O=json.load(open('out/texts/mend12.json')); json.dump({k:x['text'] for k,x in O.items()}, open('d12.json','w'))"
python det.py score w8 d12.json out/texts/w8-mend12.json 2>&1 | grep ^SCORED; echo done > out/texts/extra13.txt
