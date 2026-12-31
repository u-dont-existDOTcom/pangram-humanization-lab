# PLAN-WALK.md, the marked places anew by n24.   bash place220.sh N CC
cd ~/claude-work/hip-test/run3; R=run220; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job; N=$1; C=$2; GPT=codex:gpt-6.2-sol
python3 place210.py plan $N || exit 1
until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && exit 1; sleep 5; done
for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put job144/gen220p$N.json $T/q/gen220p$N.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/gen220p$N.up $T/q/gen220p$N.json; echo moved" | grep -q moved && break; sleep 5; done
until python3 -c "import json; json.load(open('$X/out/texts/gen220p$N.json'))" 2>/dev/null; do [ -e $X/STOP ] && exit 1; timeout 200 python3 look3.py $R get $T/out/texts/gen220p$N.json $X/out/texts/gen220p$N.json > /dev/null 2>&1; sleep 6; done
U=units210-p$N.json; P=wp$N; python3 place210.py units $N && python3 loop90.py askall $U raw c90/$P-askall.json && python3 askplan.py c90/$P-askall.json c90/$P-askans.json $GPT 1 8 && python3 loop90.py choose $U raw c90/$P-askans.json c90/$P-ans1.json && bash loop3b.sh $U $P $R && python3 place210.py put $N checks$C.json && cp checks$C.json share/ && echo "PLACES READY $(date -u +%T)"
