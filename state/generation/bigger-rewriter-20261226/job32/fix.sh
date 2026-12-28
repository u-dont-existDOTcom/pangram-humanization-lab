# the open model instead of the writing desk, one job, then the desk again:  bash fix.sh IN OUT N EFFORT
cd /root/job; for p in $(pgrep -f "desk.py /root/mn16"); do kill -9 $p; done; for p in $(pgrep -f "VLLM::"); do kill -9 $p; done; sleep 5
export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false; /root/v/bin/python ask32.py $(cat l3) $1 $2.part $3 $4 >> fix.log 2>&1 && mv $2.part $2; bash /root/redesk.sh >> fix.log 2>&1
