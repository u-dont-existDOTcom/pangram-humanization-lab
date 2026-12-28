set -e
cd ~/claude-work/hip-test/run3; H=/mnt/hdd/home/joel/claude-train; rm -rf job18; mkdir -p job18/out/texts; cp job7/{merge.py,gen7.py} job12/det.py job13/build13.py job18/; cp job12/mend13.py job18/
rm -rf $H/late18; mkdir -p $H/late18/n16; cp $H/run13/out/n16/adapter_* $H/late18/n16/; ln -sfn $H/late18 job18late
python3 - <<'E'
import json, re, random, sys
sys.path.insert(0, 'job13'); from build13 import head
H = '/mnt/hdd/home/joel/claude-train/'; JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda t: len(t.split()); J = lambda f: json.load(open(f)); g = random.Random(18)
# 1. the same writer words persons' and models' points on the same subjects, so that a detector for ITS texts can learn whose points they are
N = {x['id']: x for f in ('job8/notes8p0.jsonl', H + 'run8b/out/texts/notes8.jsonl') for x in JL(f)}; ids = sorted({k[2:] for k in N if k[:2] == 'p|'} & {k[2:] for k in N if k[:2] == 'm|'}); g.shuffle(ids); ids = [i for i in ids if len(N['p|' + i]['notes']) >= 8 and len(N['m|' + i]['notes']) >= 8][:2200]; Q = {}
for i in ids:
    s = g.choice([('none', 'none', 'none')] * 3 + [('some', 'some', 'none')] * 2); n = max(250, min(1000, (N['p|' + i]['words'] + N['m|' + i]['words']) / 2))
    for a in 'pm': Q[a + '|' + i] = head(N['p|' + i]['request'], [t for _, t in N[a + '|' + i]['notes']], *s, n)
json.dump(Q, open('job18/word18.json', 'w'), ensure_ascii=False); print('subjects', len(ids), 'prompts', len(Q))
# 2. forty drafts, two settings
T = J('job13/test13.json'); G = J('job8/gen7ms.json'); S = J('t-n14b.json')
for k, p in G.items():
    d = k[3:]
    if k.startswith('ms|') and '|person|' not in k and 'person|' not in d and d not in T: T[d] = dict(request=re.search(r'<request>\n(.*?)\n</request>', p, re.S)[1], notes=[l[2:] for l in re.search(r'<notes>\n(.*?)\n</notes>', p, re.S)[1].split('\n')], words=w(S['ms|' + d]))
D = J(H + 'run12/out/texts/drafts-all.json'); drafts = {k: D[k[6:]] if k.startswith('fresh|') else S['ms|' + k] for k in T}; json.dump(drafts, open('job18/drafts18.json', 'w'), ensure_ascii=False); json.dump({k: x['notes'] for k, x in T.items()}, open('job18/notes18.json', 'w'), ensure_ascii=False)
json.dump({'%s|%s' % (s, k): head(x['request'], x['notes'], *v, x['words'] * m) for k, x in T.items() for s, v, m in (('s0', ('none',) * 3, 1), ('s1', ('some', 'some', 'none'), 1.08))}, open('job18/gen18.json', 'w'), ensure_ascii=False); print('drafts', len(T))
# 3. the texts of the two new writers that Pangram has read
R = '../repo/state/generation/bigger-rewriter-20261226/'; json.dump({k: v['text'] for n in (73, 74) for k, v in J(R + 'checks%d.json' % n).items()}, open('job18/exam18.json', 'w'), ensure_ascii=False)
E
cat > job18/judge18.py <<'E'
# the open model as editor and checker: rates the tries our detector likes best, lists what is wrong in the best ones and repairs them, change by change.   python judge18.py MODELDIR
import json, os, re, collections
from mend13 import P as MP, C as MC, split, apply
D = json.load(open('drafts18.json')); NO = json.load(open('notes18.json')); O = json.load(open('out/texts/n16x.json')); W = json.load(open('out/texts/w16-n16x.json')); w = lambda t: max(1, len(t.split())); C = collections.defaultdict(list); fin = lambda t: t.split('assistantfinal')[-1]
for k, v in O.items():
    d = k.split('|', 1)[1]
    for i, x in enumerate(v):
        r = w(x['t']) / w(D[d])
        if x['ended'] and (os.environ.get('DRY') or .6 <= r <= 1.6): C[d].append((W['%s#%d' % (k, i)][0], '%s#%d' % (k, i), x['t']))
R1 = """DRAFT is what an author wrote. ARTICLE was written from its points by somebody else. You are the editor who decides whether it could be published. Read it sentence by sentence and reply with these lines only:
clear: 1 to 10 (10: every sentence makes sense, the order is easy to follow, a reader learns what the draft wanted to say; 5: understandable, with muddled or pointless places; 1: a mess)
SENSELESS: then one line for each sentence that makes no sense, contradicts another or says nothing
UNSAFE: then one line for each piece of advice that could hurt somebody or cost money if followed as written, also where a word is the wrong way round
WRONG: then one line for each statement that contradicts DRAFT, with what DRAFT says
INVENTED: then one line for each person, byline, organization, quote, study, figure, place, event or own experience that DRAFT doesn't have
MISSING: then one line for each condition, warning, step or figure of DRAFT that a reader would miss
Write "- none" under a heading that has nothing.

DRAFT
%s

ARTICLE
%s"""
def read(t):
    t = fin(t); c = re.search(r'clear\W+(\d+)', t, re.I); Z = dict(clear=int(c[1]) if c else 0); cur = None
    for l in t.split('\n'):
        m = re.match(r'\W*(SENSELESS|UNSAFE|WRONG|INVENTED|MISSING)\b', l)
        if m: cur = m[1].lower(); Z.setdefault(cur, []); l = l.split(':', 1)[-1]
        l = l.strip(' -*\t')
        if cur and len(l) > 6 and l.lower().strip('.') not in ('none', 'nothing'): Z[cur].append(l)
    return Z
score = lambda z: z['clear'] - .7 * len(z.get('senseless', [])) - 2 * len(z.get('unsafe', [])) - .7 * len(z.get('wrong', [])) - .5 * len(z.get('invented', [])) - .15 * len(z.get('missing', []))
if __name__ == '__main__':
    import sys
    from vllm import LLM, SamplingParams
    m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=16000, seed=18, max_num_seqs=64); J = [(d, k, t, s) for d, c in C.items() for s, k, t in sorted(c, reverse=True)[:10]]; ask = lambda L, n, t: m.chat([[dict(role='user', content=x)] for x in L], SamplingParams(n=n, temperature=t, top_p=.95, max_tokens=7000, seed=18), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'})
    A = {k: dict(read(r.outputs[0].text), w16=s) for (d, k, t, s), r in zip(J, ask([R1 % (D[d], t) for d, k, t, s in J], 1, .3))}; json.dump(A, open('out/texts/judged18.json', 'w'), ensure_ascii=False); print('JUDGED', len(A), 'read', sum(z['clear'] > 0 for z in A.values()), flush=True)
    best = [x for d in C for x in sorted([x for x in J if x[0] == d], key=lambda x: -(score(A[x[1]]) + .5 * min(4, x[3])))[:2]]; li = lambda x: '\n'.join('- ' + z for z in x or []) or '- nothing'; num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1)); M = {}
    for (d, k, t, s), r in zip(best, ask([MP % (MC, '', '\n'.join('- ' + z for z in NO[d]), num(t), li(A[k].get('wrong', []) + A[k].get('unsafe', []) + A[k].get('senseless', [])), li(A[k].get('invented')), '') for d, k, t, s in best], 4, .7)):
        for i, o in enumerate(r.outputs):
            q = re.search(r'\[\s*(\{.*\})?\s*\]', fin(o.text), re.S)
            try: E = json.loads(q.group(0)); assert isinstance(E, list)
            except Exception: continue
            n, log = apply(t, [e for e in E if isinstance(e, dict)]); M['fixed|%s~%d' % (k, i)] = dict(text=n, log=log)
    json.dump(M, open('out/texts/fixed18.json', 'w'), ensure_ascii=False); json.dump({k: x['text'] for k, x in M.items()}, open('fixed.json', 'w'), ensure_ascii=False); print('REPAIRED', len(M), 'of', len(best) * 4, flush=True)
E
cat > job18/job.sh <<'E'
# 28 Dec, morning: the bigger writer passes more often AND writes better, but our detector was taught with the old writer's texts and doesn't know its own. So: a detector taught with this writer's texts, 64 tries for each of 40 drafts, the best ones judged and repaired by a big open model.
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_ALLOC_CONF=expandable_segments:True PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True VLLM_NO_USAGE_STATS=1 HF_HUB_ENABLE_HF_TRANSFER=1; mkdir -p out/texts; S=${S:-mistralai/Mistral-Small-24B-Base-2501}; V=${V:-/root/v/bin/python}; M=${M:-/root}; export WHOLE=1 DET_MODEL=Qwen/Qwen3-4B-Base
say(){ echo "== $(date -u +%T) $*"; }; bad(){ echo "JOB FAILED at $*"; exit 1; }; get(){ python -c "from huggingface_hub import snapshot_download as d; print(d('$1', ignore_patterns=['original/*','metal/*','consolidated*','*.gguf']))" 2>/dev/null; }
if [ -z "$DRY" ]; then
(apt-get update -qq; apt-get install -y -qq gcc libc6-dev rsync) >/dev/null 2>&1; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
pip install -q uv "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "accelerate>=1.13,<1.14" safetensors sentencepiece hf_transfer 2>/dev/null || bad install
((uv venv -q --clear /root/v --python 3.12 && VIRTUAL_ENV=/root/v uv pip install -q "vllm==0.11.2" "transformers>=4.57.1,<5" hf_transfer) > /root/vllm.log 2>&1; echo ok > vready) &
get $S > l1; [ -s l1 ] || bad download; (get Qwen/Qwen3-4B-Base > l2; get openai/gpt-oss-120b > l3) & say "the writer's base is there"
else for i in 1 2 3; do echo ok > l$i; done; echo ok > vready; fi
is(){ until [ -s $1 ]; do sleep 3; done; }; at(){ until [ -s $1/adapter_model.safetensors ]; do sleep 3; done; sleep 2; }
at n16; MERGE_BASE=$(tail -1 l1) python merge.py n16 $M/mn16 2>&1 | grep ^MERGED || bad merge; is vready
$V gen7.py $M/mn16 word18.json out/texts/worded18.json 1 > g1.log 2>&1; grep -a ^WRITTEN g1.log || { tail -4 g1.log; bad wording; }; say "WORDED"
python - <<'P'
import json, random
O = json.load(open('out/texts/worded18.json')); w = lambda t: len(t.split()); ok = lambda k: O[k][0]['ended'] and w(O[k][0]['t']) > 80; ids = sorted({k[2:] for k in O}); R = [dict(t=O[a + '|' + i][0]['t'], y=int(a == 'p'), g='person' if a == 'p' else 'model', id=i) for i in ids if ok('p|' + i) and ok('m|' + i) for a in 'pm']; random.Random(8).shuffle(R); open('det18.jsonl', 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); print('DETECTOR TEXTS', len(R), flush=True)
P
is l2; python det.py train det18.jsonl $M/w16 > d1.log 2>&1; grep -a "HELD OUT\|^train" d1.log; [ -s $M/w16/heldout.json ] || { tail -4 d1.log; bad detector; }; mkdir -p out/w16x; cp $M/w16/adapter_* $M/w16/heldout.json out/w16x/; mv out/w16x out/w16; python det.py score $M/w16 exam18.json out/texts/w16-exam18.json 2>&1 | grep ^SCORED; say "DETECTOR READY"
$V gen7.py $M/mn16 gen18.json out/texts/n16x.json 32 > g2.log 2>&1; grep -a ^WRITTEN g2.log || { tail -4 g2.log; bad tries; }
python -c "import json; O=json.load(open('out/texts/n16x.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; python det.py score $M/w16 flat.json out/texts/w16-n16x.json 2>&1 | grep ^SCORED || bad score; say "TRIES SCORED"
is l3; $V judge18.py $(tail -1 l3) > j1.log 2>&1; grep -a "^JUDGED\|^REPAIRED" j1.log; [ -s fixed.json ] && python det.py score $M/w16 fixed.json out/texts/w16-fixed18.json 2>&1 | grep ^SCORED || tail -4 j1.log
echo "JOB READY"
# waits for beginnings to go on from (q/NAME.json)
mkdir -p q; until [ -e q/STOP ]; do for f in q/*.json; do [ -e "$f" ] || continue; n=$(basename $f .json); [ -e q/$n.done ] && continue; $V cont14.py $M/mn16 $f out/texts/$n.json 48 > c-$n.log 2>&1; grep -a "^WENT ON" c-$n.log || tail -4 c-$n.log; python -c "import json; O=json.load(open('out/texts/$n.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat.json','w'))"; python det.py score $M/w16 flat.json out/texts/w16-$n.json 2>&1 | grep ^SCORED; echo done > q/$n.done; say "QUEUE $n done"; done; sleep 3; done
E
cp job12/cont14.py job18/; bash -n job18/job.sh; ls -la job18 | awk '{print $5,$9}'; ls -la job18late/n16 | awk '{print $5,$9}'
