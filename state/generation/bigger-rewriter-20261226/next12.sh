# the 14B goes on from tonight's state with Joel's habits backwards
export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
pip install -q "trl>=1.4,<1.5" "datasets>=4.8.5,<5" > pip12.log 2>&1; rm -rf /root/hf/hub/models--openai--gpt-oss-20b
python train.py --model Qwen/Qwen3-14B-Base --start d14 --data trainb.jsonl --out out/b14 --epochs 1 --lr 3e-5 > b14.log 2>&1; grep -a TRAINED b14.log | cut -c1-200 || tail -3 b14.log
rm -rf /root/m14d; MERGE_BASE=Qwen/Qwen3-14B-Base python merge.py out/b14 /root/mb14 2>&1 | grep "^MERGED"
/root/v/bin/python gen.py /root/mb14 t-b.json out/texts/b14-tb.json 4 7 > gb14.log 2>&1; grep -a WRITTEN gb14.log || tail -4 gb14.log; echo "B14 READY"
