# of the repaired versions of texts that read Human: one a (wrong and invented things) and one b (missing points too) per text, two texts a draft.   python3 mendpick.py OUT.json
import json, re, sys, collections, hashlib, statistics as st, difflib
H = '/mnt/hdd/home/joel/claude-train/run11/out/texts/'; J = lambda f: json.load(open(f)); M = J(H + 'mend12.json'); W = J(H + 'w8-mend12.json'); I = J('mend-in.json'); w = lambda t: len(t.split()); G = collections.defaultdict(list)
for k, x in M.items():
    v, r = k.split('|', 1); r, i = r.rsplit('~', 1); ok = sum(e['applied'] for e in x['log']); G[(r, v[-1])].append((ok, len(x['log']) - ok, W[k][0], x, k))
def pick(r, v):
    c = G.get((r, v)) or []; c = [z for z in c if z[0] >= max(1, .7 * max(y[0] for y in c))]; return max(c, key=lambda z: (z[1] == 0, z[2])) if c else None
same = lambda a, b: 100 * sum(m.size for m in difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False).get_matching_blocks()) / max(1, w(a))
if __name__ == '__main__':
    B = collections.defaultdict(list); [B[re.sub('#.*', '', k.split('|')[-1])].append(k) for k in I]; P = {}
    for v in 'ab':
        V = [x for (r, q), c in G.items() if q == v for x in c]; print(v, 'tries', len(V), 'changes %.1f' % st.mean(x[0] for x in V), 'not found %.1f' % st.mean(x[1] for x in V))
    for d in sorted(B):
        bad = lambda k: len(I[k]['lists'].get('wrong') or []) + len(I[k]['lists'].get('facts added') or [])
        for k in sorted(B[d], key=lambda k: (bad(k), k))[:2]:
            for v in 'ab':
                z = pick(k, v)
                if not z: print('none', k, v); continue
                P['mend%s|%s' % (v, k)] = dict(text=z[3]['text'], sha256=hashlib.sha256(z[3]['text'].encode()).hexdigest(), log=z[3]['log']); print('%-46s %s changes %2d w8 %.1f kept %.0f%% words %d -> %d (wrong+added %d, missing %d)' % (k, v, z[0], z[2], same(I[k]['text'], z[3]['text']), w(I[k]['text']), w(z[3]['text']), bad(k), len(I[k]['lists'].get('missing') or [])))
    print(len(P), sum(w(x['text']) for x in P.values())); json.dump(P, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
