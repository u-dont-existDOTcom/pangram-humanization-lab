# PLAN-TASTE.md part 4, unattended. Needs VAST_KEY_FILE.   bash run303.sh
cd ~/claude-work/hip-test/run3; R=run303; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job; GPT=codex:gpt-6.2-sol
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 6; done; }
ready(){ until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; }
flat='import json,sys; json.dump({k.split("#")[0].split("|")[2]: v["text"] for k, v in json.load(open(sys.argv[1])).items()}, open(sys.argv[2], "w"), ensure_ascii=False)'
on(){ timeout 100 python3 look3.py $R "$1" 2>/dev/null; }
ready; put job144/gen303.json gen303; get gen303 $X/out/texts/gen303.json; echo "n23 has written $(date -u +%T)"; (python3 speak303.py pick > pick303.log 2>&1; cp checks303.json share/) &
until grep -q WHOLE up303b.log 2>/dev/null; do sleep 5; done; timeout 200 python3 look3.py $R put mix303.py $T/mix303.py | grep -q True || { echo "no mix"; touch $X/STOP; exit 1; }
timeout 100 python3 look3.py $R put job144/redesk.sh /root/redesk.sh | grep -q True || { echo "no redesk"; touch $X/STOP; exit 1; }
on 'cd /root/job && python mix303.py && (MERGE_BASE=$(tail -1 l1) setsid nohup python merge.py /root/job/nmix /root/mmix > mix.log 2>&1 < /dev/null &) ; echo started'
for i in $(seq 1 90); do on 'grep -c ^MERGED /root/job/mix.log' | grep -q '^1' && break; sleep 8; done; on 'tail -2 /root/job/mix.log'; on 'grep -c ^MERGED /root/job/mix.log' | grep -q '^1' || { echo "NOT MIXED"; touch $X/STOP; wait; cat pick303.log; exit 1; }
on 'cd /root/job && for p in $(pgrep -f "desk.py /root/mn16"); do kill -9 $p; done; rm -rf /root/mn16; mv /root/mmix /root/mn16; : > desk2.log; bash /root/redesk.sh; echo again'; put job144/gen304.json gen304; get gen304 $X/out/texts/gen304.json; touch $X/STOP; echo "the half has written $(date -u +%T)"
wait; python3 speak304.py pick > pick304.log 2>&1; cp checks304.json share/; cat pick303.log pick304.log; echo "READY 304 $(date -u +%T)"
