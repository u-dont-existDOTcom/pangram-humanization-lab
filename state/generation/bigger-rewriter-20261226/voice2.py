# the same question on the commercial tools' texts and on our own training pairs (A = the AI side, B = the person's text)
import concurrent.futures as cf, json, os, random, re, sys
os.chdir('/home/joel/claude-work/hip-test/run3'); sys.path.insert(0, os.getcwd()); sys.argv = ['x']; import judges as j
src = open('voice.py').read(); Q = re.search(r'Q = """(.*?)"""', src, re.S).group(1)
rd = lambda f: [json.loads(l) for l in open(f)]; g = random.Random(5); P = {}
t = json.load(open('job2/tools.json')); print(sorted({k.split('|')[0] for k in t}))
for k in t:
    v, n = k.split('|', 1)
    if v != 'input' and 'input|' + n in t: P['tool %s|%s' % (v, n)] = (t['input|' + n], t[k])
A = rd('job/train2.jsonl'); a = {x['id'] for x in A}; old = {x['id'] for x in rd('../run2/job/old.jsonl')}; K = {x['id']: x['kind'] for x in rd('../pairs/people-pairs.jsonl')}
G = {'blogs': [x for x in A if x['id'] in old], 'forum': [x for x in A if K.get(x['id'], '').startswith('answer')], 'web opinion, advice': [x for x in A if x['id'] in K and not K[x['id']].startswith('answer')], 'from notes': [x for x in rd('job/train3.jsonl') if x['id'] not in a]}
for q, L in G.items():
    for x in g.sample(L, 50): P['pairs %s|%s' % (q, x['id'])] = (x['ai'], x['human'])
def one(k):
    for _ in range(3):
        try: return k, json.loads(re.search(r'\{.*\}', j.ask('claude-haiku-5-5', Q.format(a=P[k][0], b=P[k][1])), re.S).group(0))
        except Exception as e: x = str(e)[:150]
    return k, dict(error=x)
with cf.ThreadPoolExecutor(16) as ex: R = dict(ex.map(one, P))
json.dump(R, open('voice2.json', 'w'), indent=0); print(j.U)
for v in sorted({k.split('|')[0] for k in R}):
    L = [r for k, r in R.items() if k.split('|')[0] == v]; print('%-28s %d' % (v, len(L)), {z: sum(r.get('kind') == z for r in L) for z in ('same', 'looser', 'other')}, 'usable', sum(r.get('usable') is True for r in L), 'errors', sum('error' in r for r in L), [r.get('why') for r in L if not r.get('usable')][:4])
