# from notes to a person's article: some reasons, examples and asides are left out of the notes, and the settings in front say how many. So how much is explained and how unexpected it may get become settings.   python build7.py
import json, random, re, collections
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda s: len(s.split()); T = {x['id']: x['text'] for x in JL('src7.jsonl')}; lev = lambda n, words: 'none' if n == 0 else 'some' if n / words * 100 < .8 else 'many'
def head(req, notes, ex, co, words): return '<request>\n%s\n</request>\n<settings>explain: %s; colour: %s; words: about %d</settings>\n<notes>\n%s\n</notes>\n\n<target_text>\n' % (req, ex, co, max(100, round(words / 50) * 50), '\n'.join('- ' + n for n in notes))
if __name__ == '__main__':
    O = []; c = collections.Counter(); from7 = JL('notes7.jsonl')
    for x in from7:
        t = T[x['id']]; W = w(t); g = random.Random(x['id'] + '7'); N = x['notes']; per = len(N) / W * 100
        if not 2.2 < per < 14: c['density out'] += 1; continue
        pr, pc = g.choice([0, 0, 0, .5, 1]), g.choice([0, 0, 0, .5, 1]); K = []; dr = dc = 0
        for k, s in N:
            if k == 'reason' and g.random() < pr: dr += 1; continue
            if k in ('example', 'aside') and g.random() < pc: dc += 1; continue
            K.append(s)
        if len(K) < 5: c['too few'] += 1; continue
        if g.random() < .45:   # the notes come in another order than the article: whole groups change places
            B = []; i = 0
            while i < len(K): n = g.randint(3, 6); B.append(K[i:i + n]); i += n
            g.shuffle(B); K = [s for b in B for s in b]; c['other order'] += 1
        ex, co = lev(dr, W), lev(dc, W); c['explain ' + ex] += 1; c['colour ' + co] += 1; O.append(dict(prompt=head(x['request'], K, ex, co, W), human=t))
    random.Random(7).shuffle(O); open('train7.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('PAIRS', len(O), dict(c), flush=True)
    Q = {}
    for x in JL('testnotes7.jsonl'):
        W = len(x['notes']) * 17; S = json.load(open('t7.json')); W = w(S[x['id']])
        for ex, co, tag in (('none', 'none', 'nn'), ('some', 'none', 'sn'), ('some', 'some', 'ss'), ('many', 'some', 'ms')): Q['%s|%s' % (tag, x['id'])] = head(x['request'], [s for _, s in x['notes']], ex, co, W * (1 if ex == 'none' else 1.12 if ex == 'some' else 1.25))
    json.dump(Q, open('gen7.json', 'w'), ensure_ascii=False); print('TEST PROMPTS', len(Q), flush=True)
