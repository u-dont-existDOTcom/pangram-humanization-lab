cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
python big.py || exit 1
DET_MODEL=Qwen/Qwen3-4B-Base python det.py train big.jsonl out/big 2>&1 | grep -v Warn
DET_MODEL=Qwen/Qwen3-4B-Base python det.py score out/big past2.json out/many/past2-big.json 2>&1 | tail -1
for d in det0 e41 e42 e43 e44 e45 e46; do python det.py score out/$d past2.json out/many/past2-$d.json 2>/dev/null | tail -1; done
echo "BIG DONE"
