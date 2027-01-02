# PLAN-TASTE.md part 12, unattended: another plan for the drafts that don't pass (N42, N50), two new ones each. Needs VAST_KEY_FILE.   bash run380.sh
cd ~/claude-work/hip-test/run3; R=run380; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 5; done; }
ready(){ until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; }
mkdir -p $X/out/texts; rm -f $X/job.log; python3 - <<'P'
import json
F = json.load(open('fresh60.json')); I = ['N42x', 'N42y', 'N50x', 'N50y']; F.update({k: F[k[:3]] for k in I}); json.dump(F, open('fresh60.json', 'w'), ensure_ascii=False, indent=1); json.dump(I, open('ids380.json', 'w'))   # another name draws other examples of Joel's for the editor
P
sed 's/lp350/lp380/g' loopt3.py > loopt380.py; python3 loopt380.py run tg loop380.json N42x N42y N50x N50y; sed 's/350/380/g' edit350.py > edit380.py; sed 's/350/380/g' speak350.py > speak380.py
python3 edit380.py && python3 speak380.py prompts && touch go380.now || { echo "NO PROMPTS"; exit 1; }
ready; echo "READY FOR WRITING $(date -u +%T)"; put job210/gen380.json gen380; get gen380 $X/out/texts/gen380.json; touch $X/STOP; echo "written $(date -u +%T), machine can go"
python3 speak380.py pick; cp checks380.json share/; echo "READY ALL $(date -u +%T)"
python3 mend360.py serious checks380.json '1|' checks381.json; cp checks381.json share/; python3 loopt.py serious checks381.json; echo "MENDED $(date -u +%T)"
