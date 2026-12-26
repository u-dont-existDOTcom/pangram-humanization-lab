cd /home/joel/claude-work/hip-test/run3
while ! grep -q "CHECKALL ENDED" checkflow.log; do sleep 10; done
python3 sense.py 3
python3 train5.py 3
for i in 1 2 3; do timeout 300 python3 look3.py run3b put job/train5.jsonl /root/job/train5.jsonl | grep -q True && break; sleep 10; done
timeout 60 python3 look3.py run3b put d14.sh /root/job/d14.sh
timeout 60 python3 look3.py run3b 'cd /root/job; wc -l train5.jsonl; (setsid nohup bash d14.sh > d14.sh.log 2>&1 < /dev/null &); sleep 1; echo TRAINING STARTED; date -u +%T'
