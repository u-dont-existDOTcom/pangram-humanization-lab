# the writer n24 on one machine for PLAN-UNSEEN.md. Needs VAST_KEY_FILE.   bash go280.sh
: "${VAST_KEY_FILE:?set it first}"; T=/mnt/hdd/home/joel/claude-train; R=$T/run280; rm -f $R/STOP $R/machine $R/job.log; cp drive-280.log drive-280.$(date -u +%H%M).log 2>/dev/null; : > drive-280.log
(until grep -q "job started" drive-280.log 2>/dev/null; do sleep 4; done; python3 upmany.py run280 $T/late29/n24/adapter_model.safetensors /root/job/n16/adapter_model.safetensors 12 > up280.log 2>&1) &
(until [ -d $R ]; do sleep 2; done; bash guard280.sh > guard280.log 2>&1) &
  # a fresh list of offers each round; a machine that failed is not taken again
for n in 1 2 3 4 5 6; do MIN_DOWN=2300 MIN_LOAD=80 MAX_USD=5 MAX_HOURS=3 MAX_RATE=2 DISK=180 python3 drive.py job210 $R >> drive-280.log 2>&1; tail -1 drive-280.log | grep -q '^no machine' || break; sleep 60; done; wait
