# brings a set of first writings home, chooses by length, writes the check file and commits it.   bash gen2check.sh RUN GEN UNITS NN SEED
T=/mnt/hdd/home/joel/claude-train/$1/out/texts; D=state/generation/bigger-rewriter-20261226
for i in $(seq 1 30); do timeout 100 python3 look3.py $1 get /root/job/out/texts/$2.json $T/$2.json >/dev/null 2>&1; [ -s $T/$2.json ] && break; sleep 10; done
python3 near94.py $1 $2 job100/$2.json $3 $5 && python3 units90.py whole $3 raw checks$4.json && cd ../repo && cp ../run3/checks$4.json $D/ && git add $D/checks$4.json && git commit -q -m "checks$4" && git push -q origin HEAD:refs/heads/claude/notes85; git rev-parse HEAD; date -u +%T
