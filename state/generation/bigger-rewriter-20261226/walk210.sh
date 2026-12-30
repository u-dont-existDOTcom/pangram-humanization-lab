# PLAN-WALK.md, unattended: the walk, three rounds of editor and writer (the editor also asks for what is missing), then the counts that cost nothing. Needs VAST_KEY_FILE.
cd ~/claude-work/hip-test/run3; R=run210; X=/mnt/hdd/home/joel/claude-train/$R; T=/root/job; GPT=codex:gpt-6.2-sol
put(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $T/q/$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$2.up $T/q/$2.json; echo moved" | grep -q moved && return; sleep 6; done; }
get(){ rm -f $2; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null; do [ -e $X/STOP ] && exit 1; timeout 200 python3 look3.py $R get $T/out/texts/$1.json $2 > /dev/null 2>&1; sleep 6; done; }
until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && exit 1; sleep 5; done
python3 walk210.py start || exit 1
for s in 1 2 3 4 5 6 7 8 9; do python3 walk210.py ask $s c90/wk$s.json | tee /dev/stderr | grep -q "ALL DONE" && break; put c90/wk$s.json wk$s; get wk$s c90/wk$s-out.json; python3 walk210.py take $s c90/wk$s-out.json || exit 1; echo "$(date -u +%T) step $s done"; done
python3 walk210.py units units210.json && export MISSING=1 && python3 loop90.py askall units210.json raw c90/k0-askall.json && python3 askplan.py c90/k0-askall.json c90/k0-askans.json $GPT 1 8 && python3 loop90.py choose units210.json raw c90/k0-askans.json c90/k0-ans1.json && bash loop3b.sh units210.json k0 $R || { echo "LOOP FAILED"; exit 1; }
touch $X/STOP; echo "$(date -u +%T) machine can go"
python3 units90.py whole units210.json raw checks210raw.json; python3 units90.py whole units210.json e3 checks210.json; python3 units90.py judge units210.json raw e3
python3 -c "
import json
for f in ('210raw', '210'): json.dump({k.split('#')[0].split('|')[-1]: v['text'] for k, v in json.load(open('checks%s.json' % f)).items()}, open('plain%s.json' % f, 'w'), ensure_ascii=False)"
python3 eval190.py judge eval210.json walk=plain210raw.json edited=plain210.json; echo "$(date -u +%T) COUNTED"
