# three rounds of editor and writer without anybody watching.   bash loop3.sh UNITS PREFIX RUN      needs c90/PREFIX-ans1.json (the first reading of field raw)
U=$1; P=$2; R=$3; T=/root/job; F=raw
write(){ # field, round
  NEED=1 python3 loop90.py write $U $1 c90/$P-in$2.json c90/$P-wr$2.json || exit 1; cp ${U%.json}.loop.json c90/$P-notes$2.json
  for i in 1 2 3 4 5; do timeout 240 python3 look3.py $R put c90/$P-wr$2.json $T/q/$P-wr$2.up | grep -q True && timeout 60 python3 look3.py $R "mv $T/q/$P-wr$2.up $T/q/$P-wr$2.json; echo moved" | grep -q moved && break; sleep 5; done
  rm -f c90/$P-rev$2.json; until python3 -c "import json,sys; json.load(open(sys.argv[1]))" c90/$P-rev$2.json 2>/dev/null; do [ -e /mnt/hdd/home/joel/claude-train/$R/STOP ] && exit 1; timeout 200 python3 look3.py $R get $T/out/texts/$P-wr$2.json c90/$P-rev$2.json > /dev/null 2>&1; sleep 8; done
  python3 loop92.py pick $U $1 c90/$P-rev$2.json c90/$P-pick$2.json && python3 askplan.py c90/$P-pick$2.json c90/$P-took$2.json codex:gpt-6.2-sol 1 12 && python3 loop92.py take $U $1 c90/$P-took$2.json e$2 c90/$P-left$2.json || exit 1; echo "$(date -u +%T) round $2 done"; }
cp c90/$P-ans1.json c90/$P-in1.json; write raw 1
cp c90/$P-left1.json c90/$P-in2.json; write e1 2
python3 loop90.py ask $U e2 c90/$P-ask3.json && python3 askplan.py c90/$P-ask3.json c90/$P-in3.json codex:gpt-6.2-sol 1 12 || exit 1; write e2 3
python3 units90.py whole $U e3 c90/$P-final.json; echo "$(date -u +%T) FINAL THERE"; cp $U ${U%.json}.judge.json; python3 units90.py judge ${U%.json}.judge.json raw e1 e2 e3; echo JUDGED
