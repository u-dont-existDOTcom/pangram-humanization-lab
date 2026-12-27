# the same writer words a person's notes and a model's notes on the same subjects; a detector then learns whose points they are, since the wording is one and the same. A second detector reads the bare notes.
#   python build8.py prompts | python build8.py detectors
import json, random, sys, collections
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda s: len(s.split()); SET = [('none', 'none')] * 4 + [('some', 'none')] * 2 + [('some', 'some')] * 2 + [('many', 'some')] * 2
def head(req, notes, ex, co, words): return '<request>\n%s\n</request>\n<settings>explain: %s; colour: %s; words: about %d</settings>\n<notes>\n%s\n</notes>\n\n<target_text>\n' % (req, ex, co, max(100, round(words / 50) * 50), '\n'.join('- ' + n for n in notes))
N = {x['id']: x for f in ('notes8p0.jsonl', 'notes8.jsonl') for x in JL(f)}; ids = sorted({k[2:] for k in N if k[0] == 'p'} & {k[2:] for k in N if k[0] == 'm'}); bare = lambda x: '\n'.join(s for _, s in x['notes'])
def put(D, f): random.Random(8).shuffle(D); open(f, 'w').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in D)); print('DETECTOR TEXTS', f, len(D), flush=True)
if sys.argv[1] == 'prompts':
    Q = {}
    for i in ids:
        ex, co = random.Random(i + '8').choice(SET)
        for a in 'pm': x = N[a + '|' + i]; Q[a + '|' + i] = head(N['p|' + i]['request'], [s for _, s in x['notes']], ex, co, min(1000, x['words']) * (1 if ex == 'none' else 1.15))
    json.dump(Q, open('gen8.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), 'subjects', len(ids), flush=True)
    json.dump({k[2:]: bare(x) for k, x in N.items() if k[0] == 'L'}, open('labnotes8.json', 'w'), ensure_ascii=False)
    put([dict(t=bare(N[a + '|' + i]), y=int(a == 'p'), g='person' if a == 'p' else 'model', id=i) for i in ids for a in 'pm'], 'det8n.jsonl')
else:
    O = json.load(open('out/texts/worded8.json')); ok = lambda k: O[k][0]['ended'] and w(O[k][0]['t']) > 80
    put([dict(t=O[a + '|' + i][0]['t'], y=int(a == 'p'), g='person' if a == 'p' else 'model', id=i) for i in ids if ok('p|' + i) and ok('m|' + i) for a in 'pm'], 'det8.jsonl')
