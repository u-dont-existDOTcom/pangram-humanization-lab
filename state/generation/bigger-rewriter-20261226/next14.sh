cd /home/joel/claude-work/hip-test/run3
put() { for i in 1 2 3; do timeout 300 python3 look3.py run3b put $1 $2 | grep -q True && break; sleep 10; done; }
while ! grep -q "CHECKALL ENDED" checkflow.log; do sleep 10; done
python3 mendlist.py; put mend.jsonl /root/job/mend.jsonl; put mend.py /root/job/mend.py
timeout 60 python3 look3.py run3b 'cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1; pkill -f "[E]ngineCore"; (setsid nohup sh -c "/root/v/bin/python mend.py mend.jsonl out/direct/tmp-flowm.jsonl > mend.log 2>&1; mv out/direct/tmp-flowm.jsonl out/direct/all-flowm.jsonl" > /dev/null 2>&1 < /dev/null &); sleep 1; date -u +%T'
TH2=60 STEP=180 python3 checkflow.py all-flowm > checkflowm.log 2>&1; tail -2 checkflowm.log
python3 sense.py 3; python3 train5.py
put job/train5.jsonl /root/job/train5.jsonl; put d14.sh /root/job/d14.sh
timeout 60 python3 look3.py run3b 'cd /root/job; wc -l train5.jsonl; (setsid nohup bash d14.sh > d14.sh.log 2>&1 < /dev/null &); sleep 1; echo TRAINING STARTED; date -u +%T'
