# a short last round on Joel's own texts (114 pairs, 77 texts): on number 47 and on the 14B; then the edited drafts and his emergency fund kind of text
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1; V=/root/v/bin/python; pkill -f "[E]ngineCore"; sleep 3
python train.py --model /root/m47 --data trainj.jsonl --out out/j47 --epochs 3 --lr 2e-5 --accum 4 > j47.log 2>&1; grep -a TRAINED j47.log | cut -c1-200 || tail -3 j47.log
MERGE_BASE=/root/m47 python merge.py out/j47 /root/mj47 2>&1 | grep "^MERGED"
$V gen.py /root/mj47 t-ed.json out/j47-ed.json 8 7 > gj47.log 2>&1; grep -a WRITTEN gj47.log; date -u +%T; echo "J47 READY"; pkill -f "[E]ngineCore"; sleep 4
python train.py --model Qwen/Qwen3-14B-Base --start out/d14 --data trainj.jsonl --out out/j14 --epochs 3 --lr 2e-5 --accum 4 > j14.log 2>&1; grep -a TRAINED j14.log | cut -c1-200 || tail -3 j14.log
rm -rf /root/m14d; MERGE_BASE=Qwen/Qwen3-14B-Base python merge.py out/j14 /root/mj14 2>&1 | grep "^MERGED"
$V gen.py /root/mj14 t-ed.json out/j14-ed.json 8 7 > gj14.log 2>&1; grep -a WRITTEN gj14.log; date -u +%T; echo "J14 READY"
