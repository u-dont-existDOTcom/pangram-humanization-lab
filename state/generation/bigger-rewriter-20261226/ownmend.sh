# repairs by the writer himself, rounds of: judge -> notes -> n24 revises -> GPT picks.   bash ownmend.sh TEXTS.json NAME RUN ROUNDS       -> NAME.json {id: text}. Needs VAST_KEY_FILE.
cd ~/claude-work/hip-test/run3; U=units-$2.json; P=$2; R=$3; T=/root/job; X=/mnt/hdd/home/joel/claude-train/$R; F=raw
until grep -qa "JOB READY" $X/job.log 2>/dev/null; do [ -e $X/STOP ] && exit 1; sleep 5; done
python3 ownmend.py start $1 $U || exit 1
for n in $(seq 1 $4); do
  python3 ownmend.py notes $U $F c90/$P-in$n.json || exit 1
  NEED=1 python3 loop90.py write $U $F c90/$P-in$n.json c90/$P-wr$n.json || exit 1; cp ${U%.json}.loop.json c90/$P-notes$n.json
  for i in 1 2 3 4 5 6; do timeout 240 python3 look3.py $R put c90/$P-wr$n.json $T/q/$P-wr$n.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$P-wr$n.up $T/q/$P-wr$n.json; echo moved" | grep -q moved && break; sleep 5; done
  rm -f c90/$P-rev$n.json; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" c90/$P-rev$n.json 2>/dev/null; do [ -e $X/STOP ] && exit 1; timeout 200 python3 look3.py $R get $T/out/texts/$P-wr$n.json c90/$P-rev$n.json > /dev/null 2>&1; sleep 6; done
  python3 loop92.py pick $U $F c90/$P-rev$n.json c90/$P-pick$n.json && python3 askplan.py c90/$P-pick$n.json c90/$P-took$n.json codex:gpt-6.2-sol 1 8 && python3 loop92.py take $U $F c90/$P-took$n.json m$n c90/$P-left$n.json || exit 1; F=m$n; echo "$(date -u +%T) own round $n done"
done
python3 ownmend.py notes $U $F c90/$P-end.json
python3 -c "
import json; R = json.load(open('$U')); json.dump({k.split('|')[2]: v[0]['$F'] for k, v in R.items()}, open('$P.json', 'w'), ensure_ascii=False)"; echo "OWN READY $(date -u +%T)"
