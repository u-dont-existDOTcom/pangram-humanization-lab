# PLAN-TASTE.md part 7, unattended. Needs VAST_KEY_FILE.   bash run320.sh
cd ~/claude-work/hip-test/run3; R=run320; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job; L=/mnt/hdd/home/joel/claude-train/late29/n25
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 5; done; }
until grep -qa "n25 TRAINED" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 10; done; echo "trained $(date -u +%T)"; mkdir -p $L
(for i in 1 2 3; do python3 downmany.py $R $T/keep/n25/adapter_model.safetensors $L/adapter_model.safetensors 12 > down-n25.log 2>&1; grep -q ^WHOLE down-n25.log && break; done; timeout 60 python3 look3.py $R get $T/keep/n25/adapter_config.json $L/adapter_config.json) &
until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done
put job320/gen320.json gen320; get gen320 $X/out/texts/gen320.json; echo "written $(date -u +%T)"; wait; tail -1 down-n25.log; grep -q ^WHOLE down-n25.log && touch $X/STOP || echo "N25 NOT HOME, machine kept"
python3 speak320.py pick; cp checks320.json share/; echo "READY ALL $(date -u +%T)"
for a in "A1|" "B1|" "A2|" "B2|"; do python3 pick303.py checks320.json "$a"; done; echo "READERS DONE $(date -u +%T)"
