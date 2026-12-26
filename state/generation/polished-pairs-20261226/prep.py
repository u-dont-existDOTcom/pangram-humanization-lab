# everything the machine needs, from what is on the laptop.   python3 prep.py
import csv, glob, hashlib, json, os, random, re
H = '/home/joel/claude-work/hip-test/'; J = H + 'run2/job/'; g = random.Random(2); JL = lambda f: [json.loads(l) for l in open(f)]
W = lambda f, x: json.dump(x, open(J + f, 'w'), ensure_ascii=False); WL = lambda f, L: open(J + f, 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in L))
T = JL(H + 'pairs/texts2.jsonl'); kept = {r['id'] for r in JL(H + 'pairs/kept-apart.jsonl')}
P = [t for t in T if t['kind'].startswith('answer') or t['kind'] in ('advice (web)', 'opinion')]; WL('human.jsonl', [dict(id=t['id'], t=t['text']) for t in P])
byh = {r['human'].strip(): r['id'] for r in JL(H + 'pairs/pairs.jsonl')}; O = [dict(id=byh.get(r['human'].strip()) or hashlib.sha256(r['human'].encode()).hexdigest()[:12], ai=r['ai'], human=r['human']) for r in JL(H + 'pairs/gpu/train.jsonl')]; O = [o for o in O if o['id'] not in kept]; WL('old.jsonl', O)
N = [r for r in JL(H + 'pairs/fromnothing.jsonl') if r['finish'] == 'stop' and r['words'] >= 120 and r['copied'] < .1]; g.shuffle(N); nd = min(1700, len(N) // 2); D, R = N[:nd], N[nd:]
WL('nothing.jsonl', [dict(id=r['id'], ai=r['ai'], part='det') for r in D] + [dict(id=r['id'], ai=r['ai'], part='rl') for r in R])
g.shuffle(O); W('first-in.json', {**{'n:' + r['id']: r['ai'] for r in D}, **{'o:' + r['id']: r['ai'] for r in O[:2000]}}); W('redet.json', {**{'n:' + r['id']: r['ai'] for r in D[:550]}, **{'o:' + r['id']: r['ai'] for r in O[:250]}})
R.sort(key=lambda r: -min(r['words'], 450)); q = min(600, len(R) // 3); R = R[:3 * q]; g.shuffle(R)
for k in (1, 2, 3): W('sources-%d.json' % k, {**{'n:' + r['id']: r['ai'] for r in R[(k - 1) * q:k * q]}, **{'o:' + r['id']: r['ai'] for r in O[2000 + (k - 1) * 150:2000 + k * 150]}})
# texts Pangram 4.2 has read already, to see afterwards whether our detector agrees with it; the labels stay here
E = {}; L = {}
for f in sorted(glob.glob(H + 'repo/state/generation/training-pairs-20261225/wide-check/checks*.json')) + sorted(glob.glob(H + 'plain/checks*.json')) + [H + 'run2/checks1.json']:
    for k, v in json.load(open(f)).items(): E[os.path.basename(os.path.dirname(f)) + '/' + k] = v['text'] if isinstance(v, dict) else v
W('readings.json', E)
# the test: the four of before, twelve more that models wrote from a bare request (HumanizerEval's November inputs, never used here), ten sections of Joel's, five posts kept apart
d = json.load(open(H + 'long15.json')); X = {k: (d[k] if isinstance(d[k], str) else d[k]['text']) for k in ('N1', 'N2', 'N3', 'N4')}; csv.field_size_limit(10 ** 8); S = list(csv.DictReader(open(H + 'bench/source-texts.csv', encoding='utf-8-sig')))
for i in (3, 7, 14, 18, 20, 27, 31, 36, 41, 42, 45, 19): r = S[i - 1]; X['B%03d' % i] = r['text']
s = json.load(open(H + 'ten/sources.json')); X.update({k: (v if isinstance(v, str) else v.get('text')) for k, v in s.items()}); X.update({'P' + str(i): r['ai'] for i, r in enumerate(JL(H + 'pairs/kept-apart.jsonl')[:5])}); W('tests.json', X)
print('people', len(P), 'old pairs', len(O), 'from nothing', len(N), 'detector part', len(D), 'per round', q, 'readings', len(E), 'tests', list(X)); print({f: os.path.getsize(J + f) // 1000 for f in os.listdir(J)})
