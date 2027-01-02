# PLAN-TASTE.md part 9, unattended. Needs VAST_KEY_FILE.   bash run340.sh
cd ~/claude-work/hip-test/run3; R=run340; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 5; done; }
ready(){ until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; }
mkdir -p $X/out/texts; python3 speak340.py prompts || { echo "NO PROMPTS"; touch $X/STOP; exit 1; }
ready; echo "READY FOR WRITING $(date -u +%T)"; put job210/gen340c.json gen340c; put job210/gen340a.json gen340a; get gen340c $X/out/texts/gen340c.json; echo "C written $(date -u +%T)"; get gen340a $X/out/texts/gen340a.json; touch $X/STOP; echo "written $(date -u +%T), machine can go"
python3 speak340.py pick; cp checks340.json share/; echo "READY ALL $(date -u +%T)"
for a in "C1|" "A1|" "C2|" "A2|"; do python3 pick303.py checks340.json "$a"; done; echo "READERS DONE $(date -u +%T)"
