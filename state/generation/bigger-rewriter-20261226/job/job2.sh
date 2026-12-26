# second machine: five open models write the AI texts, then the general detector is trained as soon as its texts arrive (g.jsonl.gz)
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many
try(){ until bash -c "$*"; do echo "== $(date -u +%T) WAITS, failed: $*"; n=0; while [ ! -e FIXED ]; do sleep 5; n=$((n+1)); [ -e STOP -o $n -gt 720 ] && { echo "JOB FAILED at $*"; exit 1; }; done; rm -f FIXED; done; }
say(){ echo "== $(date -u +%T) $*"; }
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; gunzip -f *.jsonl.gz
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors hf_transfer || { echo "JOB FAILED at install"; exit 1; }
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) || { echo "JOB FAILED at vllm"; exit 1; }; say installed; V=/root/v/bin/python
try "$V genlocal.py req 0 2>&1 | grep -E 'WROTE|Error|error' | tail -3; [ -s out/texts/requests-web.jsonl ]"
python - <<'P'
import json, random
A = [json.loads(l) for l in open('out/texts/requests-web.jsonl')] + [json.loads(l) for l in open('requests-notes.jsonl')]; random.Random(8).shuffle(A); A = A[:12500]; open('out/texts/requests.jsonl', 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in A)); print('requests', len(A))
P
for s in n s; do for m in 0 1 2 3 4; do try "$V genlocal.py $s $m > gen-$s$m.log 2>&1; [ -s out/texts/$s$m.jsonl ]"; grep WROTE gen-$s$m.log; done; say "stage $s written"; done
touch out/texts/AITEXTS.done; say "AI TEXTS READY"
while [ ! -e g.ok ]; do sleep 5; done; bash g.sh; say "DETECTORS READY"
