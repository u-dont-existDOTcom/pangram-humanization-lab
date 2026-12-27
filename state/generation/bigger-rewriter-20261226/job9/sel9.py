# pairs for a round: of one draft's tries, those that both detectors take for a person's and that keep the notes, against those that read like a model's or stray. Up to two pairs a draft.
#   python3 sel9.py DIR OUT.jsonl      DIR: gen9-prompts.json, gen9.json, w8-gen9.json, w8n-gen9.json, judge-gen9.json. "r2" takes the tries of "r1" along.   No Pangram reading goes in.
import json, re, sys, random, os, statistics as st, collections
T = sys.argv[1]; J = lambda d, f: json.load(open(d + '/' + f)); G = J(T, 'gen9-prompts.json'); w = lambda t: len(t.split()); clip = lambda x, a, b: max(a, min(b, x)); P = []; c = collections.Counter(); R = collections.defaultdict(list)
dirs = [T] + ([os.path.join(os.path.dirname(T), 'r1')] if os.path.basename(T) == 'r2' and os.path.exists(os.path.join(os.path.dirname(T), 'r1', 'judge-gen9.json')) else [])
for d in dirs:
    O = J(d, 'gen9.json'); A = J(d, 'w8-gen9.json'); B = J(d, 'w8n-gen9.json'); D = J(d, 'judge-gen9.json')
    for k, v in O.items():
        want = int(re.search(r'words: about (\d+)', G[k])[1])
        for i, x in enumerate(v):
            q = '%s#%d' % (k, i)
            if not x['ended'] or q not in A or q not in B or q not in D or w(x['t']) < 100: c['try unusable'] += 1; continue
            e = D[q]; s = clip(A[q][0], -4, 2) + .5 * clip(B[q][0], -4, 4); flaws = clip(e['wrong'], 0, 5) + clip(e['made up'], 0, 5) + 1.5 * clip(e['senseless'], 0, 4) + 8 * e['left'] / max(1, e['notes']); long = max(0, w(x['t']) / want - 1.15) * 4 + max(0, .75 - w(x['t']) / want) * 6
            R[k].append((s - .6 * flaws - long, s, flaws, x['t'], A[q][0] > -3 and B[q][0] > -1, e['senseless'])); c['liked'] += A[q][0] > -3 and B[q][0] > 0
def pair(k, a, b, kind): P.append(dict(prompt=G[k], chosen=a[3], rejected=b[3], id=k, kind=kind, s=[round(a[1], 1), round(b[1], 1)], flaws=[round(a[2], 1), round(b[2], 1)], words=[w(a[3]), w(b[3])])); c[kind] += 1
keep = []
for k, r in R.items():
    good = sorted([x for x in r if x[4] and x[5] == 0 and x[2] <= 3], reverse=True)[:2]; used = set()
    for a in good:   # reads like a person's and keeps the notes, against reads like a model's
        b = next((x for x in sorted(r, key=lambda x: x[1]) if x[3] not in used and a[1] - x[1] >= 1.5), None)
        if b: used.add(b[3]); pair(k, a, b, 'like a person')
    if good:         # both read like a person's, but one strays or makes no sense
        b = next((x for x in sorted(r, key=lambda x: -x[2]) if x[3] not in used and x[2] >= good[0][2] + 3 and x[1] >= good[0][1] - 2), None)
        if b: used.add(b[3]); pair(k, good[0], b, 'keeps the notes')
    else:
        a = min((x for x in r if x[5] == 0), key=lambda x: x[2] - .3 * x[1], default=None); b = max(r, key=lambda x: x[2])
        if a and b[2] - a[2] >= 4 and a[1] >= b[1] - .3: keep.append((k, a, b))
random.Random(4).shuffle(keep)
for q in keep[:max(60, c['like a person'] // 3)]: pair(*q, 'keeps the notes, no liked try')
random.Random(9).shuffle(P); open(sys.argv[2], 'w').write(''.join(json.dumps(p, ensure_ascii=False) + '\n' for p in P)); m = lambda f: st.mean(f(p) for p in P) if P else 0
print('PAIRS', len(P), 'from', len({p['id'] for p in P}), 'of', len(R), 'drafts, tries of', dirs, dict(c)); print('detectors: better %.2f, worse %.2f | flaws %.2f, %.2f | words %.0f, %.0f' % (m(lambda p: p['s'][0]), m(lambda p: p['s'][1]), m(lambda p: p['flaws'][0]), m(lambda p: p['flaws'][1]), m(lambda p: p['words'][0]), m(lambda p: p['words'][1])), flush=True)
