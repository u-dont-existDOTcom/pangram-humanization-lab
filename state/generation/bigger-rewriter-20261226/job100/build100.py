# the training file: advice by people from their notes, passages of it to revise, and enough of the old kinds that nothing is unlearned.   python build100.py
import json, random, collections, statistics as st
from build13 import head, lev, VO, hard, mix
from build80 import revise, ok
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda t: len(t.split()); c = collections.Counter()
def article(x, salt):
    t = x['text']; W = w(t); g = random.Random(x['id'] + salt); N = x['notes']; per = len(N) / max(1, W) * 100
    if x['self'] is None or not 2.2 < per < 24: c['density out'] += 1; return None
    pr, pc = g.choice([0, 0, 0, .5, 1]), g.choice([0, 0, 0, .5, 1]); K = []; dr = dc = 0
    for k, s in N:
        if k == 'reason' and not hard(s) and g.random() < pr: dr += 1; continue
        if k in ('example', 'aside') and not hard(s) and g.random() < pc: dc += 1; continue
        K.append(s)
    if len(K) < 5: return None
    if g.random() < .3: K = mix(K, g)
    return dict(prompt=head(x['request'], K, lev(dr, W), lev(dc, W), VO[x['self']], W), human=t)
def passages(J, salt, most):
    V = []
    for j in J:
        r, why = ok(j); c['%s %s' % (salt, why)] += 1; g = random.Random(j['id'] + str(j['i']) + salt)
        if not r: continue
        V.append(dict(prompt=revise(j['request'], j['before'], j['passage'], j['after'], []) if g.random() < .1 else revise(j['request'], j['before'], r['q'], j['after'], r['note']), human=j['passage']))
    random.Random(100).shuffle(V); return V[:most]
if __name__ == '__main__':
    new = [a for a in (article(x, '100') for x in JL('out/texts/notes100.jsonl')) if a]; old = JL('notes80.jsonl'); random.Random(100).shuffle(old); old = [a for a in (article(x, 'o100') for x in old[:1700]) if a][:1500]
    V = passages(JL('out/texts/rev100.jsonl'), 'new', 3000); O = passages(JL('rev80.jsonl'), 'old', 1000); A = new + old + V + O; random.Random(101).shuffle(A)
    open('train100.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in A)); print('PAIRS', len(A), 'advice', len(new), 'other articles', len(old), 'passages of advice', len(V), 'other passages', len(O), dict(c), 'words %.0f' % st.mean(w(x['human']) for x in new), flush=True)
    [print('EXAMPLE', x['prompt'][:1500], '=>', x['human'][:700], '\n') for x in new[:2]]
