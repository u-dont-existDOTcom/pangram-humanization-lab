# training data for a bigger detector: all people's texts against everything any of our rewriters and ChatGPT wrote so far. No Pangram reading.   python big.py
import collections, glob, json, os, random
g = random.Random(12); J = lambda f: json.load(open(f)); JL = lambda f: [json.loads(l) for l in open(f)]; R = []
add = lambda t, y, q, i: R.append(dict(t=t, y=y, g=q, id=i)) if t and len(t.split()) >= 60 else None
seen = set()
for r in JL('human.jsonl'): add(r['t'], 1, 'person', r['id']); seen.add(r['t'][:80])
for r in JL('old.jsonl'): add(r['human'], 1, 'person', r['id']); add(r['ai'], 0, 'reworded by ChatGPT', r['id'])
for r in JL('train2.jsonl'):
    if r['human'][:80] in seen: add(r['ai'], 0, 'written up by ChatGPT', r['id'])
for r in JL('nothing.jsonl'): add(r['ai'], 0, 'ChatGPT from nothing', r['id'])
def outs(f, m, q):
    F = J(f); K = sorted(F); g.shuffle(K)
    for k in K[:m]: add(g.choice(F[k])['t'], 0, q, k[2:])
outs('out/first.json', 1500, 'first rewriter')
if os.path.exists('/tmp/r1.json'): outs('/tmp/r1.json', 500, 'round 1')
for f in sorted(glob.glob('/tmp/e[0-9]*.json')): outs(f, 800, 'round ' + f[6:-5])
for f in sorted(glob.glob('/tmp/mc4[2-9].json')): outs(f, 400, 'round ' + str(int(f[7:-5]) - 1)); outs(f, 400, 'round ' + str(int(f[7:-5]) - 1))
g.shuffle(R); open('big.jsonl', 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); print(len(R), 'people', sum(r['y'] for r in R), collections.Counter(r['g'] for r in R))
