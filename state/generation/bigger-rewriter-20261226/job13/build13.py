# clear articles only, whole notes; what is left out on purpose is counted in the settings, and names, figures and own experiences are never left out.   python build13.py
import json, random, re, collections, statistics as st
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda s: len(s.split()); lev = lambda n, words: 'none' if n == 0 else 'some' if n / words * 100 < .8 else 'many'; VO = {0: 'none', 1: 'light', 2: 'own', 3: 'own'}
def head(req, notes, ex, co, vo, words): return '<request>\n%s\n</request>\n<settings>explain: %s; colour: %s; voice: %s; words: about %d</settings>\n<notes>\n%s\n</notes>\n\n<target_text>\n' % (req, ex, co, vo, max(100, round(words / 50) * 50), '\n'.join('- ' + n for n in notes))
hard = lambda s: bool(re.search(r'\d|[“"]|(?<!^)(?<![.!?] )\b[A-Z][a-z]+', s))
def mix(L, g):
    B = []; i = 0
    while i < len(L): n = g.randint(3, 6); B.append(L[i:i + n]); i += n
    g.shuffle(B); return [s for b in B for s in b]
if __name__ == '__main__':
    X = JL('notes13.jsonl'); c = collections.Counter(); O = []; print('clear', sorted(collections.Counter(x['clear'] for x in X if x['clear']).items()), 'self', sorted(collections.Counter(x['self'] for x in X if x['self'] is not None).items()))
    for x in X:
        t = x['text']; W = w(t); g = random.Random(x['id'] + '13'); N = x['notes']; per = len(N) / max(1, W) * 100
        if x['clear'] is None or x['self'] is None: c['unread'] += 1; continue
        if x['clear'] < 7: c['not clear'] += 1; continue
        if W < 120 or not 2.2 < per < 20: c['density or length out'] += 1; continue
        pr, pc = g.choice([0, 0, 0, .5, 1]), g.choice([0, 0, 0, .5, 1]); K = []; dr = dc = 0
        for k, s in N:
            if k == 'reason' and not hard(s) and g.random() < pr: dr += 1; continue
            if k in ('example', 'aside') and not hard(s) and g.random() < pc: dc += 1; continue
            K.append(s)
        if len(K) < 5: c['too few'] += 1; continue
        if g.random() < .3: K = mix(K, g); c['other order'] += 1
        ex, co, vo = lev(dr, W), lev(dc, W), VO[x['self']]; c['explain ' + ex] += 1; c['colour ' + co] += 1; c['voice ' + vo] += 1; O.append(dict(prompt=head(x['request'], K, ex, co, vo, W), human=t))
    random.Random(13).shuffle(O); open('train13.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('PAIRS', len(O), dict(c), 'notes a text %.1f before, %.1f now' % (st.mean(x['was'] for x in X), st.mean(len(x['notes']) for x in X)), flush=True)
    Q = {}; g = random.Random(14)
    for k, x in json.load(open('test13.json')).items():
        n = x['words']; L = x['notes']; s = mix(L[:-max(2, round(len(L) * .15))], g)
        Q['s0|' + k] = head(x['request'], L, 'none', 'none', 'none', n); Q['s1|' + k] = head(x['request'], L, 'some', 'some', 'none', n * 1.1); Q['s2|' + k] = head(x['request'], s, 'some', 'some', 'light', n * .95)
    json.dump(Q, open('gen13.json', 'w'), ensure_ascii=False); print('TEST PROMPTS', len(Q), flush=True)
