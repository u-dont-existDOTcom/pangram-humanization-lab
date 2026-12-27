set -e
cd ~/claude-work/hip-test/run3; H=/mnt/hdd/home/joel/claude-train; mkdir -p job11/out/texts job11/out/many; cp job10/{gen7.py,det.py,notes7.py,notes9.py,merge10.py} job11/; ln -sfn $H/late10 job11late
python3 - <<'E'
import json, random, re, collections
H = '/mnt/hdd/home/joel/claude-train/'; J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); g = random.Random(11)
# 1. training texts: the same writer on persons' and models' notes; a quarter of the models' side is now made of tries that fooled the first detector (their subjects are not test drafts)
O = J(H + 'run8b/out/texts/worded8.json'); ok = lambda k: k in O and O[k][0]['ended'] and w(O[k][0]['t']) > 80; ids = sorted({k[2:] for k in O}); ids = [i for i in ids if ok('p|' + i) and ok('m|' + i)]
hard = []
for d, t in (('run8b/out/texts/gen9.json', ('run8b/out/texts/w8-gen9.json')), ('run9/out/texts/r2-gen9.json', 'run9/out/texts/w8-r2.json')):
    X = J(H + d); S = J(H + t); by = collections.defaultdict(list)
    for k, v in S.items():
        a, i = k.rsplit('#', 1); x = X[a][int(i)]
        if v[0] > -2 and x['ended'] and w(x['t']) > 100: by[a].append((v[0], x['t']))
    for a, q in by.items(): hard += [(a, t) for s, t in sorted(q, reverse=True)[:2]]
g.shuffle(hard); hard = hard[:1300]; g.shuffle(ids); cut = len(hard); D = [dict(t=O['p|' + i][0]['t'], y=1, g='person', id=i) for i in ids] + [dict(t=O['m|' + i][0]['t'], y=0, g='model', id=i) for i in ids[cut:]] + [dict(t=t, y=0, g='fooled the first', id='h' + a) for a, t in hard]
g.shuffle(D); open('job11/det11.jsonl', 'w').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in D)); print('training texts', len(D), collections.Counter(d['g'] for d in D))
# 2. what the detectors are asked about: every text with a reading, and the tries of run 10 that the first detector doesn't rule out
E = J('exam.json'); json.dump({k: v[0] for k, v in E.items()}, open('job11/exam11.json', 'w'), ensure_ascii=False); T = {}
for t in ('many10', 'half10'):
    X = J(H + 'run10/out/texts/%s.json' % t); S = J(H + 'run10/out/texts/w8-%s.json' % t)
    for k, v in S.items():
        a, i = k.rsplit('#', 1); x = X[a][int(i)]
        if v[0] > -3 and x['ended']: T[t + '|' + k] = x['t']
json.dump(T, open('job11/pool11.json', 'w'), ensure_ascii=False); print('exam', len(E), 'pool', len(T))
# 3. drafts that never passed: the notes in other shapes
G = J('job8/gen7ms.json'); S = J('t-n14b.json'); never = ['nb|N1', 'nb|N2', 'nb|N3', 'nb|N4', 'nb|B003', 'nb|B014', 'nb|B020', 'nb|B031', 'nb|B036', 'nb|B041', 'nb|B045'] + ['model|cc-' + x for x in ('1893da80266268', '63854e4a2ef0c4', '69394d8774760a', '9f7e9b65a1be6a', 'b6845469d93f7e', 'cb2d8e5b4a40cf', 'd2d8f8ad471284')]; Q = {}
def shape(p, n, notes=None, colour=None):
    p = re.sub(r'words: about \d+', 'words: about %d' % n, p, count=1)
    if colour: p = re.sub(r'colour: \w+', 'colour: ' + colour, p, count=1)
    return p if notes is None else re.sub(r'<notes>\n.*?\n</notes>', lambda m: '<notes>\n%s\n</notes>' % '\n'.join(notes), p, count=1, flags=re.S)
for r in never:
    p = G['ms|' + r]; n = max(300, round(w(S['ms|' + r]) / 50) * 50); N = re.search(r'<notes>\n(.*?)\n</notes>', p, re.S)[1].split('\n'); short = N[:-max(2, round(len(N) * .15))]
    def mix(L):
        B = []; i = 0
        while i < len(L): k = g.randint(3, 6); B.append(L[i:i + k]); i += k
        g.shuffle(B); return [s for b in B for s in b]
    Q['v0|' + r] = shape(p, n); Q['v1|' + r] = shape(p, round(n * .9 / 50) * 50, short); Q['v2|' + r] = shape(p, n, mix(N)); Q['v3|' + r] = shape(p, round(n * .9 / 50) * 50, mix(short), 'many')
json.dump(Q, open('job11/shapes11.json', 'w'), ensure_ascii=False); print('prompts', len(Q)); print(Q['v3|nb|N1'][:500])
E
cat > job11/job.sh <<'E'
# 27 Dec, night: a council of detectors. The first one is right on texts nobody chose by it and less so on the best of 256. Four new ones from other base models, taught with the tries that fooled the first; a text goes on only if they agree. No Pangram reading goes in; 130 readings are the exam.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts out/many; B=Qwen/Qwen3-14B-Base; V=${V:-/root/v/bin/python}; M=${M:-/root}; export MERGE_BASE=$B WHOLE=1
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf'])" > /dev/null 2>&1; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get Qwen/Qwen3-4B-Base || bad download; (get unsloth/mistral-7b-v0.3; echo ok > l1; get unsloth/Llama-3.2-3B; echo ok > l2; get $B; echo ok > l3; get openai/gpt-oss-20b; echo ok > l4) & say "first model there"
else for i in 1 2 3 4; do echo ok > l$i; done; echo ok > vready; fi
is(){ until [ -e $1 ]; do sleep 3; done; }; at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; }
teach(){ # teach NAME BASEMODEL [--steps N]
  DET_MODEL=$2 python det.py train det11.jsonl $M/$1 $3 $4 > d-$1.log 2>&1; grep -a "HELD OUT\|^train" d-$1.log; [ -s $M/$1/heldout.json ] || { tail -4 d-$1.log; echo "NO DETECTOR $1"; return; }
  for f in exam11 pool11; do DET_MODEL=$2 python det.py score $M/$1 $f.json out/texts/$1-$f.json 2>&1 | grep ^SCORED; done; echo "$1 $2" >> council; mkdir -p out/$1x; cp $M/$1/adapter_* $M/$1/heldout.json out/$1x/; mv out/$1x out/$1; say "$1 READY"; }
teach da Qwen/Qwen3-4B-Base; is l1; teach db unsloth/mistral-7b-v0.3; is l2; teach dc unsloth/Llama-3.2-3B; is l3
(at n14; at zp1; at zp2; python merge10.py $M/half n14 zp1 zp2:0.4 > m2.log 2>&1; echo done > merged2) &
teach dd $B --steps 260; [ -s council ] || bad council
is merged2; grep -a "^MERGED" m2.log || { tail -3 m2.log; bad merge; }; is vready
$V gen7.py $M/half shapes11.json out/texts/shapes11.json 48 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad gen; }; say "SHAPES WRITTEN"
python -c "import json; O=json.load(open('out/texts/shapes11.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('sh.json','w'))"
at w8; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8 sh.json out/texts/w8-shapes11.json 2>&1 | grep ^SCORED || bad score; while read n b; do DET_MODEL=$b python det.py score $M/$n sh.json out/texts/$n-shapes11.json 2>&1 | grep ^SCORED; done < council; say "SHAPES SCORED"
python - <<'P'
import json, collections, glob, os
O = json.load(open('out/texts/shapes11.json')); S = [json.load(open(f)) for f in glob.glob('out/texts/*-shapes11.json')]; P = json.load(open('pool11.json')); K = {}; C = collections.defaultdict(list)
for k in S[0]:
    a, i = k.rsplit('#', 1)
    if O[a][int(i)]['ended']: C[a.split('|', 1)[1]].append((sorted(s[k][0] for s in S)[1], k))
for r, q in C.items():
    for s, k in sorted(q, reverse=True)[:30]: a, i = k.rsplit('#', 1); K['shapes|' + a + '~' + i] = [O[a][int(i)]]
U = [json.load(open(f)) for f in glob.glob('out/texts/d?-pool11.json')]; C = collections.defaultdict(list)
for k in U[0]: C[k.rsplit('#', 1)[0].split('|', 2)[2]].append((sorted(s[k][0] for s in U)[len(U) // 2 - 1], k))
for r, q in C.items():
    for s, k in sorted(q, reverse=True)[:40]: K[k.replace('#', '~')] = [dict(t=P[k])]
json.dump(K, open('kept11.json', 'w'), ensure_ascii=False); print('KEPT', len(K), flush=True)
P
is l4; $V notes9.py bare11.json kept11.json > n1.log 2>&1; grep -a ^NOTES n1.log || { tail -4 n1.log; bad notes; }; at w8n; DET_MODEL=Qwen/Qwen3-4B-Base python det.py score w8n bare11.json out/texts/w8n-kept11.json 2>&1 | grep ^SCORED || bad score of notes
echo "JOB READY"
E
bash -n job11/job.sh; ls -la job11 | awk '{print $5,$9}'
