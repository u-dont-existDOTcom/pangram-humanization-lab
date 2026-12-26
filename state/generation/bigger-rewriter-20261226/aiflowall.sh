# straight from the person's sentences: a model's outline by numbers, then paragraph by paragraph in Gemma's words
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1; V=/root/v/bin/python
python - <<'P'
import json
O = []
for f in ('people2.jsonl', 'long.jsonl'): O += [dict(id=x['id'], human=x['human'], ai=x['human']) for x in map(json.loads, open(f))]
open('flowin.jsonl', 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in O)); print('texts', len(O))
P
$V aiflow.py plan flowin.jsonl flowall.plan.jsonl 0 > afa1.log 2>&1; grep -a PLANNED afa1.log || tail -3 afa1.log; date -u +%T; $V aiflow.py write flowall.plan.jsonl out/direct/tmp-flow.jsonl > afa2.log 2>&1; grep -a WROTE afa2.log || tail -3 afa2.log; mv out/direct/tmp-flow.jsonl out/direct/all-flow.jsonl; date -u +%T; echo "FLOW READY"
