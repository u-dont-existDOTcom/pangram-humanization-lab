# everything between the first writing and the finished text, without anybody watching: four first writings of each section -> the editor reads them all, the best goes on -> the writer revises from the notes -> the editor checks the revisions -> once more.   bash chain90.sh UNITS.json RUN   (GENS="gen82:hb gen91:h" SEED ROUNDS)
U=$1; R=$2; T=/mnt/hdd/home/joel/claude-train/$R/out/texts; N=$(basename $U .json); export NEED=2; mkdir -p c90
say(){ echo "$(date -u +%T) $*"; }
send(){ for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put $1 $2.up 2>/dev/null | grep -q True && timeout 60 python3 look3.py $R "mv $2.up $2; echo moved" | grep -q moved && return 0; sleep 10; done; say "could not send $1"; exit 1; }
fetch(){ for i in $(seq 1 ${3:-240}); do if timeout 60 python3 look3.py $R "[ -s $1 ] && echo there" | grep -q there; then for j in 1 2 3 4; do timeout 400 python3 look3.py $R get $1 $2 > /dev/null 2>&1; python3 -c "import json,sys; json.load(open(sys.argv[1]))" $2 2>/dev/null && return 0; sleep 5; done; fi; [ -e /mnt/hdd/home/joel/claude-train/$R/STOP ] && { say "machine is gone"; exit 1; }; sleep 20; done; say "never came: $1"; exit 1; }
open(){ timeout 60 python3 look3.py $R "cd /root/job; (setsid nohup bash fix.sh q/$1.ask out/texts/$1.json $2 medium > /dev/null 2>&1 < /dev/null &) ; sleep 1; echo started" | tail -1; }   # the open model answers q/$1.ask
if [ ! -s $U ]; then
  : > c90/$N.parts; for g in $GENS; do f=${g%%:*}; fetch /root/job/out/texts/$f.json $T/$f.json 600; python3 units90.py make $R $f "${g#*:}" 4 ${SEED:-5} c90/$N-$f.json || exit 1; echo c90/$N-$f.json >> c90/$N.parts; done
  python3 -c "
import json,sys; O={}; [O.update(json.load(open(f.strip()))) for f in open(sys.argv[1])]; json.dump(O,open(sys.argv[2],'w'),ensure_ascii=False)
json.dump({k:[dict(v[0])] for k,v in O.items()},open(sys.argv[2].replace('.json','.first.json'),'w'),ensure_ascii=False)" c90/$N.parts $U; say "first writings there"
fi
F=raw
for r in $(seq 1 ${ROUNDS:-2}); do
  if [ $r = 1 ]; then python3 loop90.py askall $U $F c90/$N-ask$r.json; else python3 loop90.py ask $U $F c90/$N-ask$r.json; fi || exit 1
  send c90/$N-ask$r.json /root/job/q/$N-ask$r.ask; open $N-ask$r 3; fetch /root/job/out/texts/$N-ask$r.json c90/$N-ans$r.json; say "read by the editor, round $r"
  if [ $r = 1 ]; then python3 loop90.py choose $U $F c90/$N-ans$r.json c90/$N-ans$r.best.json || exit 1; else cp c90/$N-ans$r.json c90/$N-ans$r.best.json; fi
  python3 loop90.py write $U $F c90/$N-ans$r.best.json c90/$N-wr$r.json || exit 1; cp $(basename $U .json).loop.json c90/$N-notes$r.json
  send c90/$N-wr$r.json /root/job/q/$N-wr$r.json; fetch /root/job/out/texts/$N-wr$r.json c90/$N-rev$r.json; say "revised by the writer, round $r"
  python3 loop90.py check $U c90/$N-rev$r.json c90/$N-chk$r.json || exit 1
  send c90/$N-chk$r.json /root/job/q/$N-chk$r.ask; open $N-chk$r 3; fetch /root/job/out/texts/$N-chk$r.json c90/$N-ok$r.json; say "revisions checked, round $r"
  python3 loop90.py put $U $F c90/$N-ok$r.json r$r || exit 1; F=r$r
done
say "CHAIN DONE $U"
python3 units90.py judge ${U%.json}.first.json raw; python3 units90.py judge $U raw $F; say "JUDGED"
