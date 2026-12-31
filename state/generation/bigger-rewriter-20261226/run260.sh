# PLAN-UNSEEN.md, everything between two readings, unattended. Needs VAST_KEY_FILE.
#   bash run260.sh write                 notes, walk, editor, the author's points; -> checks261.json
#   bash run260.sh places N CC           marked places anew by n24, the author's points in the new places; -> checksCC.json
#   bash run260.sh small CC              small changes, checked, the refused ones made anew; -> checksCC.json
cd ~/claude-work/hip-test/run3; R=run260; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job; GPT=codex:gpt-6.2-sol
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 6; done; }
ready(){ until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; }
flat='import json,sys; json.dump({k.split("#")[0].split("|")[2]: v["text"] for k, v in json.load(open(sys.argv[1])).items()}, open(sys.argv[2], "w"), ensure_ascii=False)'
case $1 in
write) python3 plan260.py plan > plan260.log 2>&1 && ready && python3 walk260.py start || exit 1
  for s in 1 2 3 4 5 6 7 8 9; do python3 walk260.py ask $s c90/w6$s.json | tee /dev/stderr | grep -q "ALL DONE" && break; put c90/w6$s.json w6$s; get w6$s c90/w6$s-out.json; python3 walk260.py take $s c90/w6$s-out.json || exit 1; echo "$(date -u +%T) step $s done"; done
  python3 walk260.py units units260.json && export MISSING=1 && python3 loop90.py askall units260.json raw c90/k6-askall.json && python3 askplan.py c90/k6-askall.json c90/k6-askans.json $GPT 1 8 && python3 loop90.py choose units260.json raw c90/k6-askans.json c90/k6-ans1.json && bash loop3b.sh units260.json k6 $R || { echo "LOOP FAILED"; exit 1; }
  python3 units90.py whole units260.json e3 checks260.json && python3 -c "$flat" checks260.json plain260.json && python3 factmend2.py plain260.json plain261.json plain261-log.json 2 && python3 tochecks.py plain261.json a checks261.json && cp checks261.json share/ && echo "READY 261 $(date -u +%T)";;
places) N=$2; C=$3; U=units260-p$N.json; P=xp$N; python3 place260.py plan $N || exit 1; ready; put job144/gen260p$N.json gen260p$N; get gen260p$N $X/out/texts/gen260p$N.json
  python3 place260.py units $N && python3 loop90.py askall $U raw c90/$P-askall.json && python3 askplan.py c90/$P-askall.json c90/$P-askans.json $GPT 1 8 && python3 loop90.py choose $U raw c90/$P-askans.json c90/$P-ans1.json && bash loop3b.sh $U $P $R && python3 place260.py put $N checks$C-raw.json || { echo "PLACES FAILED"; exit 1; }
  python3 -c "$flat" checks$C-raw.json plain$C-raw.json; python3 -c "import json; json.dump({d: a['text'] for d, a in json.load(open('best260.json')).items()}, open('before$C.json', 'w'), ensure_ascii=False)"; python3 factmend2.py plain$C-raw.json plain$C.json plain$C-log.json 2 before$C.json && python3 tochecks.py plain$C.json p$N checks$C.json && cp checks$C.json share/ && echo "READY $C $(date -u +%T)";;
small) C=$2; bash small260.sh $C && python3 smallcheck.py base$C.json checks$C.json checks$C-c.json small$C-log.json && python3 smallagain.py checks$C-c.json small$C-log.json checks$C-d.json small$C-d-log.json && python3 -c "$flat" checks$C-d.json plain$C.json && python3 tochecks.py plain$C.json s checks$C.json && cp checks$C.json share/ && echo "READY $C $(date -u +%T)";;
esac
