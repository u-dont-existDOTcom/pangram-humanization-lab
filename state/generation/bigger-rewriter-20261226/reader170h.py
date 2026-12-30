# the measure for reader170.py: articles written by people (from our own pool of training targets, never published here), read by the same reader.   python3 reader170h.py OUT.json
import concurrent.futures as cf, glob, json, random, re, statistics as st, sys
import ccheck as cc
Q = re.search(r'Q = """(.*?)"""', open('reader170.py').read(), re.S)[1]; w = lambda t: len(t.split()); L = []
for f in sorted(glob.glob('**/train*.jsonl', recursive=True)):
    for l in open(f):
        try: x = json.loads(l)
        except Exception: continue
        t = x.get('human') or ''
        if '<passage>' not in x.get('prompt', '') and 700 <= w(t) <= 1700: L.append(t.strip())
L = sorted(set(L)); random.Random(170).shuffle(L); L = L[:12]; print(len(L), 'articles', [w(t) for t in L], flush=True)
def one(t):
    for _ in range(4):
        try: return json.loads(re.search(r'\[.*\]', cc.ask('claude-sonnet-5-6', Q % t), re.S)[0], strict=False)
        except Exception: pass
with cf.ThreadPoolExecutor(5) as ex: R = [(t, v) for t, v in zip(L, ex.map(one, L)) if v is not None]
K = {}; [K.__setitem__(e['kind'], K.get(e['kind'], 0) + 1) for _, v in R for e in v]
print('people', len(R), 'read, places a text %.1f, per 1,000 words %.1f' % (st.mean(len(v) for _, v in R), sum(len(v) for _, v in R) / sum(w(t) for t, _ in R) * 1000), K, [len(v) for _, v in R])
json.dump([dict(words=w(t), first=t[:60], n=len(v), kinds=[e['kind'] for e in v]) for t, v in R], open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
