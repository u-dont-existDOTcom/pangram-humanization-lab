cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1
pkill -f "[E]ngineCore"; sleep 3
if [ -s t-skel.json ]; then /root/v/bin/python gen.py /root/m47 t-skel.json out/skel47.json 4 7 > skel47.log 2>&1; echo "SKEL READY"; pkill -f "[E]ngineCore"; sleep 4; fi
python train.py --model Qwen/Qwen3-14B-Base --data train5.jsonl --out out/d14 --max-length 6144 > d14.log 2>&1; grep -a TRAINED d14.log | cut -c1-300 || tail -5 d14.log
python merge.py out/d14 /root/m14d 2>&1 | grep MERGED; date -u +%T; echo "D14 READY"
