# waits for the open models' texts, puts the detector's texts together, sends them to the second machine and says go.   VAST_KEY_FILE=... bash gauto2.sh
cd ~/claude-work/hip-test/run3; T=/mnt/hdd/home/joel/claude-train/run3b/out/texts; while [ ! -e $T/AITEXTS.done ]; do sleep 15; done; sleep 40
cat $T/n[0-4].jsonl $T/s[0-4].jsonl > aiside-local.jsonl; python3 gdata.py g.jsonl && gzip -kf g.jsonl || exit 1
for i in 1 2 3; do python3 look3.py run3b put $PWD/g.jsonl.gz /root/job/g.jsonl.gz | grep -q True && break; sleep 20; done; python3 look3.py run3b 'touch /root/job/g.ok'; date -u; echo "GAUTO2 END"
