# the whole way for the drafts in jobs/NAME/in, unattended. Needs VAST_KEY_FILE.   bash humanize/humanize.sh NAME
cd ~/claude-work/hip-test/run3; N=$1; : "${N:?name of the job}" "${VAST_KEY_FILE:?set it first}"; R=run$N; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job; D=jobs/$N
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 5; done; }
export CODEX_WAIT=500; mkdir -p $X/out/texts; rm -f $X/STOP $X/job.log; python3 humanize/humanize.py new $N || exit 1
(cd $D && python3 loopt3.py run tg loop.json $(python3 -c "import json; print(' '.join(json.load(open('ids350.json'))))") && python3 edit350.py && python3 speak350.py prompts) || { echo "NO PROMPTS"; exit 1; }; echo "PLANS READY $(date -u +%T)"
sed "s/330/$N/g" go330.sh > go$N.sh; sed "s/330/$N/g" guard330.sh > guard$N.sh; bash go$N.sh > go$N.log 2>&1 &
until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; echo "READY FOR WRITING $(date -u +%T)"
put $D/job210/gen350.json gen350; get gen350 $X/out/texts/gen350.json; touch $X/STOP; echo "written $(date -u +%T), machine can go"
(cd $D && python3 speak350.py pick); python3 humanize/humanize.py finish $N; mkdir -p share; cp $D/checks.json share/checks-$N.json; echo "FINISHED $(date -u +%T)"; wait
