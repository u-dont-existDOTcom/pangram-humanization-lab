# PLAN-TASTE.md part 6, unattended. Needs VAST_KEY_FILE.   bash run312.sh
cd ~/claude-work/hip-test/run3; R=run312; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 5; done; }
ready(){ until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; }
mkdir -p $X/out/texts; ready; echo "READY FOR WRITING $(date -u +%T)"; put job210/gen312.json gen312; get gen312 $X/out/texts/gen312.json; touch $X/STOP; echo "written $(date -u +%T), machine can go"
python3 speak312.py pick; cp checks312.json share/; echo "READY ALL $(date -u +%T)"
for a in "some1|" "none1|" "some2|" "none2|"; do python3 pick303.py checks312.json "$a"; done; echo "READERS DONE $(date -u +%T)"
