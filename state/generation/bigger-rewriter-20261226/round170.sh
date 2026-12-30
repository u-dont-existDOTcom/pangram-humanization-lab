# PLAN-FRESH-M.md, the unattended steps between two readings.   bash round170.sh first | sections N CC | places N CC | small CC [other]
cd ~/claude-work/hip-test/run3; R=run170; X=/mnt/hdd/home/joel/claude-train/$R; T=state/generation/bigger-rewriter-20261226; A="python3 askplan.py"; GPT=codex:gpt-6.2-sol
home(){ # files, message
  cd ../repo && git fetch -q origin claude/notes86 && git checkout -q -f --detach FETCH_HEAD && for f in $1; do cp ../run3/$f $T/ && git add $T/$f; done; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$2" && git push -q origin HEAD:refs/heads/claude/notes86; echo "$3 READY $(git rev-parse HEAD) $(date -u +%T)"; cd ../run3; }
loop(){ # units, prefix
  python3 loop90.py askall $1 raw c90/$2-askall.json && $A c90/$2-askall.json c90/$2-askans.json $GPT 1 8 && python3 loop90.py choose $1 raw c90/$2-askans.json c90/$2-ans1.json && bash loop3b.sh $1 $2 $R || exit 1; }
wait_for(){ until python3 -c "import json; json.load(open('$X/out/texts/$1.json'))" 2>/dev/null; do [ -e $X/STOP ] && exit 1; timeout 120 python3 look3.py $R get /root/job/out/texts/$1.json $X/out/texts/$1.json > /dev/null 2>&1; sleep 8; done; }
case $1 in
first) until grep -q "prompts$" plan170-p.log 2>/dev/null; do sleep 5; done
  until [ -e $X/pushed ]; do [ -e $X/STOP ] && exit 1; timeout 120 python3 look3.py $R "ls -d /root/job/q" 2>/dev/null | grep -q /root/job/q && timeout 240 python3 look3.py $R put job144/gen170.json /root/job/q/gen170.up | grep -q True && timeout 60 python3 look3.py $R "mv /root/job/q/gen170.up /root/job/q/gen170.json; echo moved" | grep -q moved && touch $X/pushed; sleep 8; done
  wait_for gen170; echo "$(date -u +%T) first writing there"; python3 pt170.py units && loop units170.json m0 && python3 units90.py whole units170.json e3 checks170.json && home "checks170.json" "Twelve new drafts M: written and through the fact editor (checks170)" FIRST;;
sections) loop units170-r$2.json m$2 && python3 pt170.py put units170-r$2.json checks$3.json && home "checks$3.json" "Drafts M: marked sections anew, round $2 (checks$3)" ROUND;;
places) python3 place170.py plan $2 || exit 1
  for i in 1 2 3 4 5; do timeout 240 python3 look3.py $R put job144/gen170p$2.json /root/job/q/gen170p$2.up | grep -q True && timeout 60 python3 look3.py $R "mv /root/job/q/gen170p$2.up /root/job/q/gen170p$2.json; echo moved" | grep -q moved && break; sleep 5; done
  wait_for gen170p$2; python3 place170.py units $2 && loop units170-p$2.json mp$2 && python3 place170.py put $2 checks$3.json && home "checks$3.json places170-$2.json" "Drafts M: the marked places alone anew, round $2 (checks$3)" PLACES;;
small) C=$2; python3 pt170.py export base$C.json basewin$C.json && python3 small147.py ask base$C.json basewin$C.json c90/f$C-ask.json || exit 1; shift 2; [ -n "$1" ] && python3 other150.py c90/f$C-ask.json "$@"
  $A c90/f$C-ask.json c90/f$C-ans.json $GPT 1 8 && python3 small147.py write c90/f$C-ans.json c90/f$C-gen.json && python3 small148.py none ask c90/f$C-ask2.json && $A c90/f$C-ask2.json c90/f$C-ans2.json $GPT 1 8 && python3 small148.py none take c90/f$C-ans2.json c90/f$C-alone.json && cp c90/small148-state.json c90/small-state-$C.json && python3 small150.py base$C.json checks$C.json && home "checks$C.json base$C.json basewin$C.json" "Drafts M: small changes (checks$C)" SMALL;;
esac
