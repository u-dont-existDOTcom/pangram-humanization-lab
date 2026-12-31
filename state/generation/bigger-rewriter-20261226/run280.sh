# PLAN-UNSEEN.md, everything between two readings, unattended. Needs VAST_KEY_FILE.
#   bash run280.sh write                 notes, walk, editor, the author's points; -> checks281.json
#   bash run280.sh places N CC           marked places anew by n24, the author's points in the new places; -> checksCC.json
#   bash run280.sh small CC              small changes, checked, the refused ones made anew; -> checksCC.json
cd ~/claude-work/hip-test/run3; R=run280; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job; GPT=codex:gpt-6.2-sol
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 6; done; }
ready(){ until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && { echo "NO MACHINE"; exit 1; }; sleep 5; done; }
flat='import json,sys; json.dump({k.split("#")[0].split("|")[2]: v["text"] for k, v in json.load(open(sys.argv[1])).items()}, open(sys.argv[2], "w"), ensure_ascii=False)'
case $1 in
write) ready && python3 walk280.py start || exit 1
  for s in 1 2 3 4 5 6 7 8 9; do python3 walk280.py ask $s c90/w8$s.json | tee /dev/stderr | grep -q "ALL DONE" && break; put c90/w8$s.json w8$s; get w8$s c90/w8$s-out.json; python3 walk280.py take $s c90/w8$s-out.json || exit 1; echo "$(date -u +%T) step $s done"; done
  python3 walk280.py units units280.json && export MISSING=1 && python3 loop91.py askall units280.json raw c90/k8-askall.json && python3 askplan.py c90/k8-askall.json c90/k8-askans.json $GPT 1 8 && python3 loop91.py choose units280.json raw c90/k8-askans.json c90/k8-ans1.json && bash loop3c.sh units280.json k8 $R || { echo "LOOP FAILED"; exit 1; }
  python3 units90.py whole units280.json e3 checks280.json && python3 -c "$flat" checks280.json plain280.json && python3 factmend2.py plain280.json plain281.json plain281-log.json 2 && python3 tochecks.py plain281.json a checks281.json && cp checks281.json share/ && echo "READY 281 $(date -u +%T)";;
places) N=$2; C=$3; U=units280-p$N.json; P=yp$N; python3 place280.py plan $N || exit 1; ready; put job144/gen280p$N.json gen280p$N; get gen280p$N $X/out/texts/gen280p$N.json
  python3 place280.py units $N && python3 loop91.py askall $U raw c90/$P-askall.json && python3 askplan.py c90/$P-askall.json c90/$P-askans.json $GPT 1 8 && python3 loop91.py choose $U raw c90/$P-askans.json c90/$P-ans1.json && bash loop3c.sh $U $P $R && python3 place280.py put $N checks$C-raw.json || { echo "PLACES FAILED"; exit 1; }
  python3 -c "$flat" checks$C-raw.json plain$C-raw.json; python3 -c "import json; json.dump({d: a['text'] for d, a in json.load(open('best280.json')).items()}, open('before$C.json', 'w'), ensure_ascii=False)"; python3 factmend2.py plain$C-raw.json plain$C.json plain$C-log.json 2 before$C.json && python3 tochecks.py plain$C.json p$N checks$C.json && cp checks$C.json share/ && echo "READY $C $(date -u +%T)";;
small) C=$2; bash small280.sh $C && python3 smallcheck.py base$C.json checks$C.json checks$C-c.json small$C-log.json && python3 smallagain.py checks$C-c.json small$C-log.json checks$C-d.json small$C-d-log.json && python3 -c "$flat" checks$C-d.json plain$C.json && python3 tochecks.py plain$C.json s checks$C.json && cp checks$C.json share/ && echo "READY $C $(date -u +%T)";;
esac
