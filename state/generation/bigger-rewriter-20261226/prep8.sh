set -e
cd ~/claude-work/hip-test/run3
mkdir -p job8late; [ -d job8/n14 ] && mv job8/n14 job8late/n14
rm -f job8/ai8b.jsonl job8/hum8b.jsonl job8/notes8p0.jsonl job8/req8.jsonl job8/src8p.jsonl job8/build7.py job8/ai8.py
cp /tmp/n14-head.py job8/ 2>/dev/null || true
cat > job8/aino8.py <<'E'
# one load of gpt-oss-20b: articles from the requests alone (a model's own points), then the notes of every text.   python aino8.py req8.jsonl texts8.jsonl notes8.jsonl
#   req8: {"id","request","words"}    texts8: {"id","text"}, ids "p|.." a person's article, "m|.." a model's, "L|.." a text that has a reading
import json, random, re, sys
from notes7 import P, parse, MOD
W = ['%s About %d words, plain paragraphs, no headings or lists.', '%s Around %d words of running text.', '%s Please keep it to roughly %d words, in paragraphs.', '%s (%d words, no bullet points)']
JL = lambda f: [json.loads(l) for l in open(f)]
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    R = JL(sys.argv[1]); L = JL(sys.argv[2]); g = random.Random(8); m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=8192, seed=5); kw = dict(use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); n = 0
    X = m.chat([[dict(role='user', content=g.choice(W) % (x['request'].strip('"'), round(x['words'] / 50) * 50))] for x in R], SamplingParams(temperature=.8, top_p=.95, max_tokens=3500, seed=5), **kw)
    with open('out/texts/ai8a.jsonl', 'w') as f:
        for x, r in zip(R, X):
            t = r.outputs[0].text.split('assistantfinal')[-1]; t = re.sub(r'\*\*|^#+ ', '', t, flags=re.M).strip()
            if r.outputs[0].finish_reason == 'stop' and len(t.split()) > 120: L.append(dict(id='m|' + x['id'], text=t)); f.write(json.dumps(L[-1], ensure_ascii=False) + '\n'); n += 1
    print('ARTICLES', n, 'of', len(R), flush=True); n = 0
    X = m.chat([[dict(role='user', content=P % x['text'][:16000])] for x in L], SamplingParams(temperature=.3, top_p=.95, max_tokens=3500, seed=5), **kw)
    with open(sys.argv[3], 'w') as f:
        for x, r in zip(L, X):
            q, N = parse(r.outputs[0].text)
            if r.outputs[0].finish_reason == 'stop' and q and len(N) >= 5: f.write(json.dumps(dict(id=x['id'], request=q, notes=N, words=len(x['text'].split())), ensure_ascii=False) + '\n'); n += 1
    print('NOTES', n, 'of', len(L), flush=True)
E
cat > job8/build8.py <<'E'
# the same writer words a person's notes and a model's notes on the same subjects; a detector then learns whose points they are, since the wording is one and the same. A second detector reads the bare notes.
#   python build8.py prompts | python build8.py detectors
import json, random, sys, collections
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda s: len(s.split()); SET = [('none', 'none')] * 4 + [('some', 'none')] * 2 + [('some', 'some')] * 2 + [('many', 'some')] * 2
def head(req, notes, ex, co, words): return '<request>\n%s\n</request>\n<settings>explain: %s; colour: %s; words: about %d</settings>\n<notes>\n%s\n</notes>\n\n<target_text>\n' % (req, ex, co, max(100, round(words / 50) * 50), '\n'.join('- ' + n for n in notes))
N = {x['id']: x for f in ('notes8p0.jsonl', 'notes8.jsonl') for x in JL(f)}; ids = sorted({k[2:] for k in N if k[0] == 'p'} & {k[2:] for k in N if k[0] == 'm'}); bare = lambda x: '\n'.join(s for _, s in x['notes'])
def put(D, f): random.Random(8).shuffle(D); open(f, 'w').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in D)); print('DETECTOR TEXTS', f, len(D), flush=True)
if sys.argv[1] == 'prompts':
    Q = {}
    for i in ids:
        ex, co = random.Random(i + '8').choice(SET)
        for a in 'pm': x = N[a + '|' + i]; Q[a + '|' + i] = head(N['p|' + i]['request'], [s for _, s in x['notes']], ex, co, min(1000, x['words']) * (1 if ex == 'none' else 1.15))
    json.dump(Q, open('gen8.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), 'subjects', len(ids), flush=True)
    json.dump({k[2:]: bare(x) for k, x in N.items() if k[0] == 'L'}, open('labnotes8.json', 'w'), ensure_ascii=False)
    put([dict(t=bare(N[a + '|' + i]), y=int(a == 'p'), g='person' if a == 'p' else 'model', id=i) for i in ids for a in 'pm'], 'det8n.jsonl')
else:
    O = json.load(open('out/texts/worded8.json')); ok = lambda k: O[k][0]['ended'] and w(O[k][0]['t']) > 80
    put([dict(t=O[a + '|' + i][0]['t'], y=int(a == 'p'), g='person' if a == 'p' else 'model', id=i) for i in ids if ok('p|' + i) and ok('m|' + i) for a in 'pm'], 'det8.jsonl')
E
python3 - <<'E'
import json,random,collections
w=lambda s:len(s.split()); g=random.Random(88); JL=lambda f:[json.loads(l) for l in open(f)]
R7={x['id']:x for x in JL('/mnt/hdd/home/joel/claude-train/run7/out/texts/notes7.jsonl')}; S={x['id']:x['text'] for x in JL('job7/src7.jsonl')}; ids=[i for i in R7 if not i.startswith('joel') and i in S]; g.shuffle(ids); ids=ids[:1700]
W=lambda o,f: open('job8/'+f,'w').write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in o))
W([dict(id=i,request=R7[i]['request'],words=min(900,max(250,w(S[i])))) for i in ids],'req8.jsonl'); W([dict(R7[i],id='p|'+i,words=w(S[i])) for i in ids],'notes8p0.jsonl')
P={x['id']:x for x in JL('notes-pairs.jsonl') if 200<=w(x['human'])<=900}; A=collections.defaultdict(list)
for f in ('aiside-local.jsonl','aiside.jsonl'):
    for x in JL(f):
        if x['way']=='n' and x['id'] in P and 170<=w(x['t'])<=1000: A[x['id']].append(x)
i2=list(A); g.shuffle(i2); print('pairs there',len(i2)); i2=i2[:2500]; c=collections.Counter(); T=[]
for i in i2: x=g.choice(A[i]); c[x['writer']]+=1; T+=[dict(id='p|'+i,text=P[i]['human']),dict(id='m|'+i,text=x['t'])]
L=json.load(open('job8/lab8.json')); T+=[dict(id='L|'+k,text=v) for k,v in L.items()]; W(T,'texts8.jsonl'); print(len(ids),len(i2),len(L),len(T),c)
E
ls -la job8 job8late/n14 | awk '{print $5,$9}'
