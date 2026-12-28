# run 21: subjects that no detector and no test has seen, with models' points, as the product gets them; ten tries each, so that the writer can learn from its own better tries.   python3 prep21.py
import json, random, re, sys, os
sys.path.insert(0, 'job13'); from build13 import head
H = '/mnt/hdd/home/joel/claude-train/'; JL = lambda f: [json.loads(l) for l in open(f)]; g = random.Random(21); w = lambda t: len(t.split())
N = {x['id']: x for f in ('job8/notes8p0.jsonl', H + 'run8b/out/texts/notes8.jsonl') for x in JL(f)}; m = {k[2:]: x for k, x in N.items() if k[:2] == 'm|'}; used = {k[2:] for k in json.load(open('job18/word18.json'))}
D = json.load(open('job18/drafts18.json')); test = {k.split('|')[-1] for k in D}
ids = sorted(i for i in m if i not in used and i not in test and len(m[i]['notes']) >= 10); print('subjects with models\' points', len(m), 'seen by the detector', len(used), 'left', len(ids), 'fields', list(next(iter(m.values()))))
g.shuffle(ids); ids = ids[:640]; os.makedirs('job21', exist_ok=True); Q = {}
for j, i in enumerate(ids): x = m[i]; n = max(350, min(1200, x['words'])); s, v, f = (('s0', ('none',) * 3, 1), ('s1', ('some', 'some', 'none'), 1.08))[j % 2]; Q['%s|%s' % (s, i)] = head(x['request'], [t for _, t in x['notes']], *v, n * f)
json.dump(Q, open('job21/gen21.json', 'w'), ensure_ascii=False); json.dump({k: [t for _, t in m[k.split('|', 1)[1]]['notes']] for k in Q}, open('job21/notes21.json', 'w'), ensure_ascii=False); print(len(Q), 'prompts, words wanted', sum(max(350, min(1200, m[i]['words'])) for i in ids) // len(ids)); print(Q[next(iter(Q))][:900])
