# joins are scored, then the second round of repairs, then the queue goes on
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1
python det.py score w8 swap.json out/texts/w8-swap.json 2>&1 | grep ^SCORED
sed "s/'d13.json'/'d14.json'/" mend13.py > mend14.py; /root/v/bin/python mend14.py $(tail -1 l1) mend-in14.json out/texts/mend14.json 6 > d4.log 2>&1; grep -a "^MENDED" d4.log || tail -6 d4.log
python det.py score w8 d14.json out/texts/w8-mend14.json 2>&1 | grep ^SCORED; mv qe.tmp q/qe.json
