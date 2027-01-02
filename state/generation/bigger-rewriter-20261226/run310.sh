# PLAN-TASTE.md part 5, unattended. Needs VAST_KEY_FILE.   bash run310.sh
cd ~/claude-work/hip-test/run3; R=run310; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 5; done; }
ready(){ until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; }
mkdir -p $X/out/texts; python3 walk310.py start || exit 1
ready; echo "READY FOR WRITING $(date -u +%T)"; put job210/gen310.json gen310; python3 walk310.py ask 1 c90/v1.json && put c90/v1.json v1
get gen310 $X/out/texts/gen310.json; echo "one go is written $(date -u +%T)"
for s in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
  [ $s = 1 ] || { python3 walk310.py ask $s c90/v$s.json | tee /dev/stderr | grep -q "ALL DONE" && break; put c90/v$s.json v$s; }
  get v$s c90/v$s-out.json; python3 walk310.py take $s c90/v$s-out.json || { echo "TAKE FAILED"; touch $X/STOP; exit 1; }; echo "$(date -u +%T) step $s done"; done
touch $X/STOP; echo "$(date -u +%T) machine can go"
python3 walk310.py pick > pick310.log 2>&1; cp checks310.json share/; python3 walk310.py end > end310.log 2>&1; cp checks311.json share/; cat pick310.log end310.log; echo "READY ALL $(date -u +%T)"
for a in "checks310.json one|" "checks311.json w200|" "checks311.json w90|"; do set -- $a; python3 pick303.py $1 "$2"; done; echo "READERS DONE $(date -u +%T)"
