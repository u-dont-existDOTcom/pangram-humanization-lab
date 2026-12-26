# training texts for the general detector: people's of every kind against ChatGPT's in many dresses. Of our rewriters only the two that came before any round (variant A, number 20). It is never trained on the rewriter it leads.   python3 gdata.py OUT.jsonl
import collections, json, os, random, re, sys
H = '/home/joel/claude-work/hip-test/'; P = '/mnt/hdd/home/joel/claude-train/people-src/'; O = '/mnt/hdd/home/joel/claude-train/run2/out/'; g = random.Random(21); R = []; w = lambda s: len(s.split()); JL = lambda f: map(json.loads, open(f))
def add(t, y, q, i):
    if t and 60 <= w(t) <= 1100: R.append(dict(t=re.sub(r'\*\*|^#+ ', '', t, flags=re.M), y=y, g=q, id=str(i)))
K = {r['id']: r for r in JL(P + 'kinds.jsonl')}; seen = set()
for r in JL(P + 'pool.jsonl'):
    k = K.get(r['id'])
    if k and k['prose'] >= 6 and k['whole'] and not re.search('news|press|reference|relig|fiction|other', k['kind']): add(r['human'], 1, 'person, web', r['id'])
for r in JL(H + 'run3/people.jsonl'): add(r['human'], 1, 'person, posts', r['id'])
n1 = len(R)
for r in JL(H + 'run3/notes-pairs.jsonl'): add(r['ai'], 0, 'from notes', r['id'])
for r in JL(H + 'run3/aiside.jsonl'): add(r['t'], 0, 'from nothing' if r['way'] == 'n' else 'asked to sound human', r['id'])
if os.path.exists(H + 'run3/aiside-local.jsonl'):
    for r in JL(H + 'run3/aiside-local.jsonl'): add(r['t'], 0, ('from nothing, ' if r['way'] == 'n' else 'asked to sound human, ') + r['writer'].split('/')[-1][:8], r['id'])
for r in JL(H + 'run2/job/nothing.jsonl'): add(r['ai'], 0, 'from nothing', r['id'])
for r in g.sample(list(JL(H + 'run2/job/old.jsonl')), 2000): add(r['ai'], 0, 'reworded', r['id'])
for r in g.sample(list(JL(H + 'run2/job/train2.jsonl')), 2500): add(r['ai'], 0, 'reworded', r['id'])
for f, q in ((O + 'first.json', 'variant A'), (O + 'e20.json', 'number 20')):
    if os.path.exists(f): D = json.load(open(f)); [add(D[k][0]['t'], 0, q, k[2:]) for k in g.sample(sorted(D), min(len(D), 1500))]
    else: print('not there:', f)
g.shuffle(R); open(sys.argv[1], 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); print(len(R), 'people', n1, dict(collections.Counter(r['g'] for r in R)))
