# nothing left to run on the rented machine: bring everything home, wait fifteen minutes for new work (file keep-b), then give it back
cd /home/joel/claude-work/hip-test/run3; rm -f keep-b
until timeout 60 python3 look3.py run3b 'cat /root/job/after14.log' 2>/dev/null | grep -q "B DONE"; do sleep 60; done
for f in d14-all.json d14-ed.json ed47.json; do timeout 120 python3 look3.py run3b get /root/job/out/$f $f; done
timeout 1500 python3 safehome.py run3b; date -u +%T; sleep 900
if [ -e keep-b ]; then echo "kept for new work"; else timeout 1500 python3 safehome.py run3b giveback; echo "GIVEN BACK"; fi; date -u +%T
