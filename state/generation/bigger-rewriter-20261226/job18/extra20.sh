# after the job: the forty texts Pangram has read are the new detector's exam; then the machine uses its waiting time for a second look at the training notes
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1
until grep -qa "JOB READY" job.log; do sleep 2; done
python det.py score /root/w16 exam40.json out/texts/w16-exam40.json 2>&1 | grep ^SCORED
GO=1 /root/v/bin/python fill19.py $(tail -1 l3) > f19.log 2>&1; tail -1 f19.log; cp f19.log out/texts/f19.txt; echo done > out/texts/extra20.txt
