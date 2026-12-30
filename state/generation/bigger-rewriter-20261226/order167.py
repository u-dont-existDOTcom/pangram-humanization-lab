# the same paragraphs in an order an editor would choose, before anything is written anew.
#   python3 order167.py ask OUT.json            prompts for the 21 texts that were marked after the fact editor
#   python3 order167.py build ANSWERS.json      -> order167.json (both orders with their reasons), checks167.json (first order), checks168.json (second)
#   python3 order167.py check OUT.json          prompts for a second reader: does anything no longer follow?
import hashlib, json, re, sys
A = json.load(open('checks143.json')); B = json.load(open('checks153.json')); W = json.load(open('win153.json')); T = {}
for d in (A, B):
    for k, v in d.items():
        x = k.split('|')[2].split('#')[0]
        if d is A or re.search(r'\dA[LMH]', W[x]): T[x] = v['text']
par = lambda t: [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]
ASK = '''You are the editor of an article. Its paragraphs are numbered. Every sentence stays word for word; you only decide in which order the paragraphs stand.

Give TWO different orders, each one that a good editor could defend to the author, because it reads at least as well as the present order. Look for what the article itself announces and then doesn't follow; for things that belong together and stand apart; for the most important thing buried in the middle; for a place where a reader's next question is answered only much later.

Rules:
- Only whole paragraphs move. A line that is a heading stays above what belongs to it. A sentence that introduces a list stays above its list, and the list stays in its own order.
- A paragraph that begins with "This", "But", "Also", "Then", "The same", "Once you've" or points back in any other way needs what it points to right before it.
- Nothing is mentioned as known before it has been introduced. Steps that must be done one after the other keep their order. The opening may stay; the ending should still be an ending.
- The two orders differ in more than one move from the present order and from each other. If the article truly allows only one other order, give one.

Answer with JSON only: {"orders": [{"why": "one sentence for the author", "order": [all paragraph numbers, each once]}, {"why": "...", "order": [...]}]}

ARTICLE

%s'''
CHECK = '''The paragraphs of an article have been put in another order. Read it as a reader who sees it for the first time. Name only places where the order makes a problem: a sentence that points to something that isn't there any more, something used before it is explained, a heading above what doesn't belong to it, a step before the one it needs, a list torn from its introduction, an ending in the middle. Don't comment on style, wording or facts.

Answer with JSON only: {"problems": [{"quote": "the first words of the paragraph", "what": "..."}]}. An empty list if there is none.

ARTICLE

%s'''
num = lambda t: '\n\n'.join('[%d] %s' % (i, p) for i, p in enumerate(par(t), 1))
if sys.argv[1] == 'ask':
    json.dump({x: ASK % num(t) for x, t in T.items()}, open(sys.argv[2], 'w'), ensure_ascii=False); print(len(T), sum(len(t.split()) for t in T.values()), sorted(T))
if sys.argv[1] == 'build':
    N = json.load(open(sys.argv[2])); O = {}; R = [{}, {}]
    for x, t in T.items():
        P = par(t); raw = N[x][0]; m = json.loads(raw[raw.index('{'):raw.rindex('}') + 1])['orders']; O[x] = []
        for i, o in enumerate(m[:2]):
            L = [int(j) for j in o['order']]
            if sorted(L) != list(range(1, len(P) + 1)): print('not every paragraph once', x, i + 1); continue
            moved = sum(1 for a, b in zip(L, L[1:]) if b != a + 1); y = '\n\n'.join(P[j - 1] for j in L); assert sorted(y.split()) == sorted(t.split())
            O[x].append(dict(why=o['why'], order=L, breaks=moved)); R[i]['ord%d|%s' % (i + 1, x)] = dict(text=y, sha256=hashlib.sha256(y.encode()).hexdigest())
    json.dump(O, open('order167.json', 'w'), ensure_ascii=False, indent=0)
    for i, f in enumerate(('checks167.json', 'checks168.json')): json.dump(R[i], open(f, 'w'), ensure_ascii=False, indent=0); print(f, len(R[i]), sum(len(v['text'].split()) for v in R[i].values()))
    for x in O: print(x, [(o['breaks'], o['why'][:150]) for o in O[x]])
if sys.argv[1] == 'check':
    json.dump({k: CHECK % v['text'] for f in ('checks167.json', 'checks168.json') for k, v in json.load(open(f)).items()}, open(sys.argv[2], 'w'), ensure_ascii=False)
