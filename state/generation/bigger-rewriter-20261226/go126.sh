# the crossing: one machine, n22 up in many streams, gen126 home, machine back at once.   bash go126.sh
cd ~/claude-work/hip-test/run3; export VAST_KEY_FILE="/home/joel/Documents/api keys/vast.txt"; T=/mnt/hdd/home/joel/claude-train; R=$T/run126
(until grep -q "job started" drive-126.log 2>/dev/null; do sleep 4; done; python3 upmany.py run126 $T/late29/n22/adapter_model.safetensors /root/job/n16/adapter_model.safetensors 12 > up126.log 2>&1) &
(until [ -d $R ]; do sleep 2; done; while sleep 10; do grep -qa "JOB FAILED" $R/job.log 2>/dev/null && { touch $R/STOP; exit; }; [ -s $R/out/texts/gen126.json ] && python3 -c "import json;d=json.load(open('$R/out/texts/gen126.json'));assert len(d)==26 and all(len(v)==8 for v in d.values())" 2>/dev/null && { touch $R/STOP; exit; }; grep -q "nothing of this run\|STILL RENTED" drive-126.log && exit; done) &
MAX_USD=2.7 MAX_HOURS=1.6 MAX_RATE=1.6 DISK=180 python3 drive.py job126 $R > drive-126.log 2>&1; wait
