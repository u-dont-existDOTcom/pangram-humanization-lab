# after the council's job, on the same machine: the notes without bare rows, written by n14 with round 2 at 40%
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1; V=/root/v/bin/python
until grep -qa "JOB READY\|JOB FAILED" job.log; do sleep 2; done
$V unlist12.py gen7ms.json un12.json out/texts/un12-log.json > u1.log 2>&1; grep -a "^UNLISTED\|^SHORT" u1.log || tail -4 u1.log; cp un12.json out/texts/un12-prompts.json
$V gen7.py /root/half un12.json out/texts/un12.json 64 > u2.log 2>&1; grep -a ^WRITTEN u2.log || tail -4 u2.log
python -c "import json; O=json.load(open('out/texts/un12.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('u12.json','w'))"
python det.py score w8 u12.json out/texts/w8-un12.json 2>&1 | grep ^SCORED
python keep10.py out/texts/un12.json out/texts/w8-un12.json out/texts/kept-un12.json un12.json up12.json
$V notes9.py bare-un12.json out/texts/kept-un12.json > u3.log 2>&1; grep -a ^NOTES u3.log || tail -4 u3.log
python det.py score w8n bare-un12.json out/texts/w8n-un12.json 2>&1 | grep ^SCORED; echo done > out/texts/extra12.txt
