cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True
until grep -qa "DETECTOR ON TEXTS READY\|JOB READY\|JOB FAILED" job.log; do sleep 3; done; until [ -e out/w8n ] || grep -qa "JOB FAILED" job.log; do sleep 3; done
/root/v/bin/python sect8.py /root/mn14 gen7ms.json sections8.json 6 > s1.log 2>&1; grep -a "^WRITTEN" s1.log && cp sections8.json out/texts/ || { tail -5 s1.log; }
DET_MODEL=Qwen/Qwen3-4B-Base python det.py score /root/w8 marks8.json out/texts/w8-marks.json 2>&1 | grep ^SCORED
python -c "import json; O=json.load(open('sections8.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('s8.json','w'))"; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score /root/w8 s8.json out/texts/w8-sections.json 2>&1 | grep ^SCORED; echo EXTRA READY > out/texts/extra.txt
