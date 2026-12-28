# once the fresh drafts are written and scored: the second way of repairing
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1
until grep -qa "JOB READY" job.log; do sleep 1; done
/root/v/bin/python mend13.py $(tail -1 l1) mend-in13.json out/texts/mend13.json 6 > d3.log 2>&1; grep -a "^MENDED" d3.log || tail -6 d3.log
python det.py score w8 d13.json out/texts/w8-mend13.json 2>&1 | grep ^SCORED
