# starts the writing desk anew
cd /root/job; for p in $(pgrep -f "desk.py /root/mn16"); do kill -9 $p; done; for p in $(pgrep -f "VLLM::"); do kill -9 $p; done; sleep 4; rm -f q/STOP; for f in q/*.tmp; do [ -e $f ] && mv $f ${f%.tmp}.json; done
export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false; setsid nohup /root/v/bin/python desk.py /root/mn16 >> desk.log 2>&1 < /dev/null &
sleep 1; ls q; nvidia-smi --query-gpu=memory.used --format=csv,noheader
