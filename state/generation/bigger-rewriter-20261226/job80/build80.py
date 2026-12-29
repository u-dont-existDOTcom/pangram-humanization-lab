# the training file: whole articles from complete notes, and passages to revise from an editor's note. The target is always the person's own text.   python build80.py
import json, random, re, collections, statistics as st
from build13 import head, lev, VO, hard, mix
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda t: len(t.split()); wd = lambda t: re.findall(r"[a-z0-9$%]+", t.lower().replace('’', "'"))
def revise(request, before, passage, after, note):   # the form in which the writer gets his passage back
    return '<request>\n%s\n</request>\n<before>\n%s\n</before>\n<passage>\n%s\n</passage>\n<after>\n%s\n</after>\n<editor>\n%s\n</editor>\n\n<target_text>\n' % (request, before.strip() or '(the article begins here)', passage.strip(), after.strip() or '(the article ends here)', '\n'.join('- “%s”: %s' % (n['quote'], n['say']) for n in note) or '- nothing to change')
def ok(j):
    try: d = json.loads(re.search(r'\{.*\}', j['out'], re.S).group(0), strict=False)
    except Exception: return None, 'unreadable'
    p, q, N = j['passage'], str(d.get('damaged', '')).strip(), [n for n in d.get('note') or [] if isinstance(n, dict) and n.get('quote') and n.get('say')]
    if not q or not N: return None, 'empty'
    if q == p: return None, 'not damaged'
    a, b = set(re.split(r'(?<=[.!?])\s+', p)), set(re.split(r'(?<=[.!?])\s+', q))
    if len(a) > 2 and len(a & b) < len(a) - 2: return None, 'too much changed'
    if not .4 * w(p) < w(q) < 2 * w(p): return None, 'length'
    N = [dict(quote=str(n['quote']).strip(' "“”'), say=str(n['say']).strip()) for n in N][:4]
    if any(n['quote'].lower().rstrip('.') not in q.lower() for n in N): return None, 'quote not there'
    S = ' '.join(n['say'] for n in N); known = q + ' ' + S + ' ' + j['before'] + ' ' + j['after'] + ' ' + j['request']   # the writer must not need anything he can't know
    if any(d not in known for d in re.findall(r'\d[\d.,]*\d|\d', p)): return None, 'figure not given'
    if any(n.lower() not in known.lower() for n in re.findall(r'(?<![.!?“"] )(?<!^)\b[A-Z][a-z]{2,}', p)): return None, 'name not given'
    g = wd(p); T = {tuple(g[i:i + 7]) for i in range(len(g) - 6)}; s = wd(S)
    if any(tuple(s[i:i + 7]) in T for i in range(len(s) - 6)): return None, 'note gives the wording'
    return dict(q=q, note=N), 'good'
if __name__ == '__main__':
    c = collections.Counter(); O = []; X = JL('out/texts/notes80.jsonl'); V = []
    for x in X:
        t = x['text']; W = w(t); g = random.Random(x['id'] + '80'); N = x['notes']; per = len(N) / max(1, W) * 100
        if x['self'] is None or not 2.2 < per < 24: c['density out'] += 1; continue
        pr, pc = g.choice([0, 0, 0, .5, 1]), g.choice([0, 0, 0, .5, 1]); K = []; dr = dc = 0
        for k, s in N:
            if k == 'reason' and not hard(s) and g.random() < pr: dr += 1; continue
            if k in ('example', 'aside') and not hard(s) and g.random() < pc: dc += 1; continue
            K.append(s)
        if len(K) < 5: continue
        if g.random() < .3: K = mix(K, g)
        O.append(dict(prompt=head(x['request'], K, lev(dr, W), lev(dc, W), VO[x['self']], W), human=t))
    J = JL('out/texts/rev80.jsonl'); k = collections.Counter()
    for j in J:
        r, why = ok(j); k[why] += 1; c['%s %s' % (j['kind'], 'good' if r else 'out')] += 1; g = random.Random(j['id'] + str(j['i']))
        if not r: continue
        if g.random() < .12: V.append(dict(prompt=revise(j['request'], j['before'], j['passage'], j['after'], []), human=j['passage'])); c['nothing to change'] += 1   # leaving a good passage alone is right too
        else: V.append(dict(prompt=revise(j['request'], j['before'], r['q'], j['after'], r['note']), human=j['passage']))
    random.Random(80).shuffle(V); held, V = V[:60], V[60:]; json.dump(held, open('out/texts/held80.json', 'w'), ensure_ascii=False); A = O + V; random.Random(81).shuffle(A)
    open('train80.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in A)); json.dump({'v|%d' % i: x['prompt'] for i, x in enumerate(held)}, open('out/texts/heldp80.json', 'w'), ensure_ascii=False)
    print('PAIRS', len(A), 'articles', len(O), 'passages', len(V), dict(k), dict(c), 'notes %.1f, before %.1f' % (st.mean(len(x['notes']) for x in X), st.mean(x['was80'] for x in X)), flush=True); [print('EXAMPLE', x['prompt'][-900:], '=>', x['human'][:500], '\n') for x in V[:3]]
