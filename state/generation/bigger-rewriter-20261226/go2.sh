cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1; V=/root/v/bin/python
$V gen.py /root/m47 t-once.json out/once47.json 4 7 > once47.log 2>&1; tail -1 once47.log; echo "ONCE READY"; date -u +%T
$V aiflow.py plan flowin.jsonl flowall.plan.jsonl 0 > afa1.log 2>&1; grep -a PLANNED afa1.log || tail -3 afa1.log; date -u +%T
$V aiflow.py write flowall.plan.jsonl out/direct/tmp-flow.jsonl > afa2.log 2>&1; grep -a WROTE afa2.log || tail -3 afa2.log; mv out/direct/tmp-flow.jsonl out/direct/all-flow.jsonl; date -u +%T; echo "FLOW READY"
