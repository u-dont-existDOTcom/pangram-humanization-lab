set -e
cd ~/claude-work/hip-test/run3; H=/mnt/hdd/home/joel/claude-train; mkdir -p job10/out/texts job10/out/many $H/late10
cp job9/{gen7.py,det.py,notes7.py,notes9.py,judge9.py} job10/
for p in "run7/out/n14 n14" "run8b/out/w8 w8" "run8b/out/w8n w8n" "run9/out/p1 zp1" "run9/out/p2 zp2"; do set -- $p; mkdir -p $H/late10/$2; cp $H/$1/adapter_{config.json,model.safetensors} $H/late10/$2/; done; ln -sfn $H/late10 job10late
cat > job10/merge10.py <<'E'
# lays adapters over the base one after the other, each with its own strength, and saves the model.   python merge10.py OUT ADAPTER[:STRENGTH] ...
import os, sys, torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
B = os.environ['MERGE_BASE']; m = AutoModelForCausalLM.from_pretrained(B, torch_dtype=torch.bfloat16)
for a in sys.argv[2:]:
    a, _, s = a.partition(':'); s = float(s or 1); p = PeftModel.from_pretrained(m, a); n = 0
    for x in p.modules():
        if isinstance(getattr(x, 'scaling', None), dict) and 'default' in x.scaling: x.scaling['default'] *= s; n += 1
    print('adapter', a, 'at', s, 'in', n, 'layers', flush=True); m = p.merge_and_unload()
m.save_pretrained(sys.argv[1]); AutoTokenizer.from_pretrained(B).save_pretrained(sys.argv[1]); print('MERGED', sys.argv[1], flush=True)
E
cat > job10/judge10.py <<'E'
# the stricter judge: it has to name what is wrong or made up before it counts.   python judge10.py PROMPTS.json TEXTS.json OUT.json [low|medium]
import json, re, sys
from judge9 import notes, MOD
P = """An article was written from the notes below. Compare them closely, sentence by sentence, like a strict fact checker. More explanation in other words is fine. Not fine: a statement that says something else than its note (stronger, weaker, reversed, another condition, another person or thing), a figure, name, date, study, quote, place, product claim or personal experience that the notes don't have, and a sentence that makes no sense or contradicts another one.

Answer in exactly this form, each item in a few words, nothing else:
LEFT OUT
- number of the note
WRONG
- what the article says / what the note says
MADE UP
- what
SENSELESS
- which sentence
END
Write "- none" under a heading that has nothing.

NOTES
%s

ARTICLE
%s"""
def parse(t, n):
    t = t.split('assistantfinal')[-1]; o = {}; S = re.split(r'(?m)^\W*(LEFT OUT|WRONG|MADE UP|SENSELESS|END)\b\W*$', t); d = dict(zip(S[1::2], S[2::2]))
    if not all(k in d for k in ('LEFT OUT', 'WRONG', 'MADE UP', 'SENSELESS')): return None
    it = lambda k: [l.strip(' -*\u2022') for l in d[k].split('\n') if l.strip(' -*\u2022') and not re.match(r'\W*none\b', l.strip(' -*\u2022'), re.I)]
    o['left'] = len({int(x) for l in it('LEFT OUT') for x in re.findall(r'\d+', l)[:1] if 0 < int(x) <= n}); o['wrong'] = len(it('WRONG')); o['made up'] = len(it('MADE UP')); o['senseless'] = len(it('SENSELESS')); o['notes'] = n; o['said'] = {k: it(k) for k in ('WRONG', 'MADE UP', 'SENSELESS')}; return o
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    G = json.load(open(sys.argv[1])); O = json.load(open(sys.argv[2])); e = sys.argv[4] if len(sys.argv) > 4 else 'medium'; K = [(k, i) for k, v in O.items() if k in G for i, x in enumerate(v)]; m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=12000, seed=5); N = {k: notes(G[k]) for k in G}
    X = m.chat([[dict(role='user', content=P % ('\n'.join('%d. %s' % (j + 1, s) for j, s in enumerate(N[k])), O[k][i]['t'][:14000]))] for k, i in K], SamplingParams(temperature=0, max_tokens=6000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': e}); R = {}
    for (k, i), r in zip(K, X):
        p = parse(r.outputs[0].text, len(N[k]))
        if p: R['%s#%d' % (k, i)] = p
    json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False); print('JUDGED', len(R), 'of', len(K), e, flush=True)
E
cat > job10/keep10.py <<'E'
# which of the many tries go on: those the text detector takes for a person's, at most 24 a draft and setting.   python keep10.py TRIES.json SCORES.json OUT.json PROMPTS.json PROMPTSOUT.json [NOTESCORES.json]
import json, sys, collections
O = json.load(open(sys.argv[1])); A = json.load(open(sys.argv[2])); G = json.load(open(sys.argv[4])); C = collections.defaultdict(list); n = collections.Counter()
for k, v in A.items():
    a, i = k.rsplit('#', 1)
    if O[a][int(i)]['ended']:
        n[a] += 1
        if v[0] > -1.5: C[a].append((v[0], int(i)))
R = {}; P = {}
for a in O:
    for s, i in sorted(C[a], reverse=True)[:24]: R['%s~%d' % (a, i)] = [O[a][i]]; P['%s~%d' % (a, i)] = G[a]
json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False); json.dump(P, open(sys.argv[5], 'w'), ensure_ascii=False); print('KEPT', len(R), 'of', sum(n.values()), 'from', len({k.split('~')[0].split('|', 1)[1] for k in R}), 'drafts', flush=True)
E
python3 - <<'E'
import json, re
G = json.load(open('job8/gen7ms.json')); S = json.load(open('t-n14b.json')); w = lambda t: len(t.split()); Q = {}; q = {}
for k, p in G.items():
    n = max(300, round(w(S[k]) / 50) * 50); m1 = re.sub(r'words: about \d+', 'words: about %d' % n, p, count=1); Q[k] = p; Q['m1' + k[2:]] = m1; q['h1' + k[2:]] = m1
json.dump(Q, open('job10/many10.json', 'w'), ensure_ascii=False); json.dump(q, open('job10/half10.json', 'w'), ensure_ascii=False); print(len(Q), len(q), re.search(r'words: about \d+', Q['m1|nb|N1'])[0], re.search(r'words: about \d+', Q['ms|nb|N1'])[0])
T = {}; P = {}
for t in ('p1', 'p2'):
    for k, v in json.load(open('/tmp/%spick.json' % t)).items(): a = '%s~%s' % (t, k); T[a] = [dict(t=v['text'])]; P[a] = G[k.split('#')[0]]
json.dump(T, open('job10/cal.json', 'w'), ensure_ascii=False); json.dump(P, open('job10/calp.json', 'w'), ensure_ascii=False); print(len(T), 'texts with Haiku\'s counts')
E
cat > job10/job.sh <<'E'
# 27 Dec, evening: is choosing enough? The first writer (n14) makes 256 tries of each of the 28 drafts, the two detectors choose. On its texts a high score has meant 90 to 100% Human eight times out of eight. And the second round at 40% of its strength.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}; M=${M:-/root}; export MERGE_BASE=$B DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; d('$1', ignore_patterns=['original/*','metal/*'])" > /dev/null 2>&1; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors hf_transfer 2>/dev/null || bad install
get $B & G=$!
(uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1 || bad vllm
wait $G || bad download; (get openai/gpt-oss-20b; get Qwen/Qwen3-4B-Base; echo ok > loaded) & say "base there"
else echo ok > loaded; fi
at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; }
flat(){ python -c "import json,sys; O=json.load(open(sys.argv[1])); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open(sys.argv[2],'w'))" $1 $2; }
sift(){ # sift TAG PROMPTS: text detector on all, then notes, notes detector and judge on what it likes
  flat out/texts/$1.json flat.json; python det.py score w8 flat.json out/texts/w8-$1.json 2>&1 | grep ^SCORED || bad score $1
  python keep10.py out/texts/$1.json out/texts/w8-$1.json out/texts/kept-$1.json $2 keptp-$1.json || bad keep $1
  $V notes9.py bare-$1.json out/texts/kept-$1.json > n-$1.log 2>&1; grep -a ^NOTES n-$1.log || { tail -4 n-$1.log; bad notes $1; }; python det.py score w8n bare-$1.json out/texts/w8n-$1.json 2>&1 | grep ^SCORED || bad score of notes $1; say "$1 SCORED"
  $V judge10.py keptp-$1.json out/texts/kept-$1.json out/texts/judge-$1.json medium > j-$1.log 2>&1; grep -a ^JUDGED j-$1.log || { tail -4 j-$1.log; bad judge $1; }; say "$1 READY"; }
at n14; python merge10.py $M/mn14 n14 > m1.log 2>&1; grep -a ^MERGED m1.log || { tail -3 m1.log; bad merge; }
$V gen7.py $M/mn14 many10.json out/texts/many10.json 128 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }; say "TRIES READY"
until [ -e loaded ]; do sleep 3; done; at w8; at w8n
(at zp1; at zp2; rm -rf $M/mn14; python merge10.py $M/half n14 zp1 zp2:0.4 > m2.log 2>&1; echo done > merged2) &
sift many10 many10.json
for e in low medium; do $V judge10.py calp.json cal.json out/texts/cal-$e.json $e > c-$e.log 2>&1; grep -a ^JUDGED c-$e.log || tail -3 c-$e.log; done
until [ -e merged2 ]; do sleep 3; done; grep -a "^MERGED\|^adapter" m2.log || { tail -3 m2.log; bad merge 2; }
$V gen7.py $M/half half10.json out/texts/half10.json 64 > g2.log 2>&1; grep -a ^WRITTEN g2.log || { tail -4 g2.log; bad gen 2; }; sift half10 half10.json
echo "JOB READY"
E
bash -n job10/job.sh; python3 -m py_compile job10/*.py; rm -rf job10/__pycache__; ls -la job10 job10late/ | awk '{print $5,$9}'
python3 - <<'E'
import sys; sys.path.insert(0, 'job10'); import judge10
print(judge10.parse('LEFT OUT\n- 3\n- 7\nWRONG\n- a / b\nMADE UP\n- none\nSENSELESS\n- x\n- y\nEND', 20))
E
