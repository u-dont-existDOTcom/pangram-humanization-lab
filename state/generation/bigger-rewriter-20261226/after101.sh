# watches run100: gives the machine back if the pairs aren't there in time; when the writer has written the 24 plans, brings them home and has them judged
R=/mnt/hdd/home/joel/claude-train/run100; T=/root/job
for i in $(seq 1 80); do timeout 60 python3 look3.py run100 "grep -a 'PAIRS READY' $T/job.log" 2>/dev/null | grep -q READY && break; [ -e $R/STOP ] && exit; sleep 45; done
timeout 60 python3 look3.py run100 "grep -a 'PAIRS READY' $T/job.log" | grep -q READY || { echo "$(date -u +%T) no pairs after an hour, giving back"; touch $R/STOP; exit; }
echo "$(date -u +%T) pairs there"; timeout 60 python3 look3.py run100 "grep -a '^PAIRS\|^CHOSEN\|^JUDGED' $T/job.log $T/g100.log $T/b100.log | cut -c1-900"
until python3 -c "import json; json.load(open('$R/out/texts/gen101.json'))" 2>/dev/null; do [ -e $R/STOP ] && exit; sleep 60; timeout 300 python3 look3.py run100 get $T/out/texts/gen101.json $R/out/texts/gen101.json > /dev/null 2>&1; done
echo "$(date -u +%T) written"; python3 near94.py run100 gen101 job100/gen101.json units101.json 9 && python3 units90.py whole units101.json raw checks119.json && (python3 downmany.py run100 $T/keep/n23/adapter_model.safetensors /mnt/hdd/home/joel/claude-train/late29/n23.safetensors 12 > down101.log 2>&1 &) ; python3 units90.py judge units101.json raw; echo "$(date -u +%T) JUDGED"
