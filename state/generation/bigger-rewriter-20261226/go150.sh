# the writer n23 on one machine as a desk, for the marked sections (PLAN-PASS-AND-TRUE.md). Needs VAST_KEY_FILE.   bash go144.sh
: "${VAST_KEY_FILE:?set it first}"; T=/mnt/hdd/home/joel/claude-train; R=$T/run150; rm -f $R/STOP
(until grep -q "job started" drive-150.log 2>/dev/null; do sleep 4; done; python3 upmany.py run150 $T/late29/n23/adapter_model.safetensors /root/job/n16/adapter_model.safetensors 12 > up150.log 2>&1) &
(until [ -d $R ]; do sleep 2; done; bash guard150.sh > guard150.log 2>&1) &
MAX_USD=6 MAX_HOURS=3 MAX_RATE=1.8 DISK=180 python3 drive.py job144 $R > drive-150.log 2>&1; wait
