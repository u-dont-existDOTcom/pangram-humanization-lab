# last round: UNITS FIELD PREFIX N NEWFIELD RUN
U=$1; F=$2; P=$3; N=$4; G=$5; R=$6; T=/root/job
until [ -s c90/$P-ans$N.json ]; do sleep 5; done
NEED=1 python3 loop90.py write $U $F c90/$P-ans$N.json c90/$P-wr$N.json || exit 1; cp ${U%.json}.loop.json c90/$P-notes$N.json
for i in 1 2 3 4; do timeout 240 python3 look3.py $R put c90/$P-wr$N.json $T/q/$P-wr$N.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$P-wr$N.up $T/q/$P-wr$N.json; echo moved" | grep -q moved && break; sleep 5; done
rm -f c90/$P-rev$N.json; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" c90/$P-rev$N.json 2>/dev/null; do timeout 200 python3 look3.py $R get $T/out/texts/$P-wr$N.json c90/$P-rev$N.json > /dev/null 2>&1; sleep 8; done
python3 loop92.py pick $U $F c90/$P-rev$N.json c90/$P-pick$N.json && python3 askplan.py c90/$P-pick$N.json c90/$P-took$N.json codex:gpt-6.2-sol 1 14 && python3 loop92.py take $U $F c90/$P-took$N.json $G c90/$P-left$N.json && python3 units90.py whole $U $G c90/$P-final.json && echo "$(date -u +%T) FINAL THERE" && cp $U ${U%.json}.judge.json && python3 units90.py judge ${U%.json}.judge.json raw $G; echo JUDGED
