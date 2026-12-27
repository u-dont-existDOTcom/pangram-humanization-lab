cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1; V=/root/v/bin/python
while ! grep -q "D14 READY" d14.sh.log; do sleep 5; done
if [ -s /root/m14d/config.json ]; then $V gen.py /root/m14d t-all.json out/d14-all.json 4 7 > gen14.log 2>&1; $V gen.py /root/m14d t-ed.json out/d14-ed.json 8 7 >> gen14.log 2>&1; grep -a WRITTEN gen14.log; fi
$V gen.py /root/m47 t-ed.json out/ed47.json 8 7 > ged47.log 2>&1; grep -a WRITTEN ged47.log; date -u +%T; echo "B DONE"
