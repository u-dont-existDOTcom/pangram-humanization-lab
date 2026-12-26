# waits for the choice, sends it, starts the rounds from 41 and the two helpers
cd ~/claude-work/hip-test/run2; R=/mnt/hdd/home/joel/claude-train/run2; ID=68038314
while ! grep -q "SEL41 DONE" sel41.log; do sleep 2; done
python3 look.py $ID put $R/msel-41.jsonl /root/job/msel-41.jsonl
python3 look.py $ID 'cd /root/job; touch msel-41.ok; (setsid nohup bash loop.sh 41 49 > loop.log 2>&1 < /dev/null &); sleep 15; tail -c 200 loop.log'
systemctl --user stop sync-a
for u in "rounds-h drive2.py $ID $R drive6.log" "sync-b sync.py $ID $ID sync.log"; do set -- $u
  systemd-run --user --unit=$1 -p MemoryMax=3G --collect --setenv=VAST_KEY_FILE="$VAST_KEY_FILE" --setenv=OPENAI_KEY_FILE="$OPENAI_KEY_FILE" --setenv=LIMIT_USD=60 --setenv=MAX_USD=6.5 --setenv=MAX_HOURS=7.7 --working-directory=$PWD bash -c "exec python3 -u $2 $3 $4 > $5 2>&1"
done
echo STARTED
