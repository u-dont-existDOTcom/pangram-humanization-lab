# pairs for a round: of one draft's tries, the one that both detectors take for a person's and that keeps the notes, against one that reads like a model's or strays.   python3 sel9.py DIR OUT.jsonl
# DIR: gen9-prompts.json, gen9.json, w8-gen9.json, w8n-gen9.json, judge-gen9.json.   No Pangram reading goes in.
import json, re, sys, random, statistics as st, collections
T = sys.argv[1]; J = lambda f: json.load(open(T + '/' + f)); G = J('gen9-prompts.json'); O = J('gen9.json'); A = J('w8-gen9.json'); B = J('w8n-gen9.json'); D = J('judge-gen9.json'); w = lambda t: len(t.split()); clip = lambda x, a, b: max(a, min(b, x)); P = []; c = collections.Counter(); F = []
for k, v in O.items():
    want = int(re.search(r'words: about (\d+)', G[k])[1]); R = []
    for i, x in enumerate(v):
        q = '%s#%d' % (k, i)
        if not x['ended'] or q not in A or q not in B or q not in D or w(x['t']) < 100: c['try unusable'] += 1; continue
        d = D[q]; s = clip(A[q][0], -4, 2) + .5 * clip(B[q][0], -4, 4); flaws = clip(d['wrong'], 0, 5) + clip(d['made up'], 0, 5) + 1.5 * clip(d['senseless'], 0, 4) + 8 * d['left'] / max(1, d['notes']); long = max(0, w(x['t']) / want - 1.15) * 4 + max(0, .75 - w(x['t']) / want) * 6
        R.append((s - .6 * flaws - long, s, flaws, long, x['t'], q))
    if len(R) < 3: c['too few tries'] += 1; continue
    R.sort(reverse=True); a, b = R[0], R[-1]; F.append((a[1], a[2]))
    if a[1] - b[1] < 1.0: 
        L = [r for r in R[1:] if a[1] - r[1] >= 1.0]; b = L[-1] if L else None
    if not b: c['no gap in the detectors'] += 1; continue
    if a[2] > b[2] + 1 or a[0] - b[0] < 1.5: c['strays more'] += 1; continue
    P.append(dict(prompt=G[k], chosen=a[4], rejected=b[4], id=k, s=[round(a[1], 1), round(b[1], 1)], flaws=[round(a[2], 1), round(b[2], 1)], words=[w(a[4]), w(b[4])]))
random.Random(9).shuffle(P); open(sys.argv[2], 'w').write(''.join(json.dumps(p, ensure_ascii=False) + '\n' for p in P)); m = lambda f: round(st.mean(f(p) for p in P), 2)
print('PAIRS', len(P), 'of', len(O), dict(c)); print('detectors: better %.2f, worse %.2f | flaws %.2f, %.2f | words %.0f, %.0f' % (m(lambda p: p['s'][0]), m(lambda p: p['s'][1]), m(lambda p: p['flaws'][0]), m(lambda p: p['flaws'][1]), m(lambda p: p['words'][0]), m(lambda p: p['words'][1])))
