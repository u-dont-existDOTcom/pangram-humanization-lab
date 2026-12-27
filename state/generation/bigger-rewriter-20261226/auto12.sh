# waits for the checked pairs, starts the training, and gives the machine back once the new state is home and proved whole
R=/mnt/hdd/home/joel/claude-train/run6
until grep -q "ALL CHECKED" bpipe.log; do sleep 10; done
n=$(wc -l < trainb.jsonl); echo "$(date -u +%T) $n pairs"; [ $n -lt 600 ] && { echo "too few"; rm -f $R/BUSY; exit; }
until grep -a NEXT $R/job.log | tail -1 | grep -q READY && [ $(grep -ca "NEXT READY" $R/job.log) -ge 4 ]; do sleep 10; done
gzip -kf trainb.jsonl; for i in 1 2 3; do python3 look3.py run6 put trainb.jsonl.gz /root/job/trainb.jsonl.gz | grep -q True && break; done
sed '1a gunzip -f trainb.jsonl.gz' next12.sh > next12b.sh; python3 look3.py run6 put next12b.sh /root/job/next.sh; echo "$(date -u +%T) training sent"
until grep -qa "B14 READY" $R/job.log; do sleep 15; [ -e $R/STOP ] && exit; done; echo "$(date -u +%T) written"
until [ -s $R/out/texts/b14-tb.json ]; do sleep 10; done; sleep 60
python3 safehome.py run6 giveback; rm -f $R/BUSY; echo "$(date -u +%T) done"
