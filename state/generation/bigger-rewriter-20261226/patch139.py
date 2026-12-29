# Joel's way on the AI draft itself: carry the reader chain out in writing, touch only the places where it breaks, leave every other word. The openings (about 200 words) of the 13 model drafts of the crossing; our trained writer (n24) does the marked places.
#   python3 patch139.py ask OUT.json | write ANSWERS.json GEN.json | pick GEN-OUT.json OUT.json | take ANSWERS.json CHECKS.json
import collections, difflib, hashlib, json, re, sys
sys.path.insert(0, 'job80')
from build80 import revise
D = json.load(open('drafts126.json')); w = lambda t: len(t.split()); norm = lambda t: re.sub(r'\W+', ' ', t.lower()).strip(); LOG = 'c90/p139-notes.json'
def piece(t):
    L = [x.strip() for x in re.split(r'\n\s*\n', t.replace('**', '').replace('*', '')) if x.strip()]; L = [re.sub(r'^#+ ', '', x) for x in L if not x.startswith('# ')]; O = []
    for x in L:
        if sum(map(w, O)) >= 180 and w(x) < 12: break   # stop before the next heading
        O.append(x)
        if sum(map(w, O)) >= 230: break
    while w(O[-1]) < 12: O.pop()
    return O
P = {k.split('|')[2]: piece(v['text']) for k, v in D.items()}; Q = {k.split('|')[2]: v['request'] for k, v in D.items()}; num = lambda X: '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(X, 1)); js = lambda s, a='[', b=']': json.JSONDecoder(strict=False).raw_decode(s[s.index(a):])[0]; notes = lambda s: js(s[re.search(r'"notes"\s*:', s).end():])
EX = open('chain131.py').read().split('These are the rules of the house:')[1].split('Do it in writing')[0]
E = """You are the editor of an article a machine has drafted. The BEGINNING of it is below, its paragraphs are numbered. It was written for this request: %s

These are the rules of the house:""" + EX + """That is how you work, too. Do it in writing, for every paragraph: the question a curious reader has when the paragraph begins; the question he has after each sentence; and whether the next sentence answers it (yes, or no and what would). The two answers editors get wrong: that the opening "already gives a reason to care" when it only names the subject, and that the last sentence "earns its place" when it only explains or rounds off what was said.

Then mark the places where the chain breaks, in every paragraph that has one, at most 3 in a paragraph: the sentence that has no reason to be wanted, the reason that is missing or comes too late, the sentence after the end, the place that has to be read twice, the instruction that stands beside the last one. A paragraph whose chain holds isn't touched, and headings aren't either.

For each quote 3 to 10 words exactly from the place and tell the writer in key words what the reader asks there and what answers it. He can't make up anything, so give him what he needs from the draft or from what everybody knows; no new figures, names, studies, events or experiences. If a sentence has to go, say so, and say where its content goes if it is needed. Telegram style, 8 to 40 words. You never write the sentence for him. Everything you don't mark stays word for word.

Reply with JSON only: {"chain": [{"p": 1, "questions": ["...", "..."], "breaks": "where, in a few words, or none"}], "notes": [{"p": 1, "quote": "...", "say": "..."}]}

BEGINNING
%s"""
K = """You are the editor of an article. You sent some paragraphs back with notes, and the writer revised them. Under REVISIONS you find each as it was (version 0) and his revisions.

For each choose the version that goes into print: your notes are met; what you hadn't marked still stands as it was; nothing is said that wasn't said before, except what your notes gave him; no condition, figure or warning got lost; it reads the way one person tells it to another. Choose 0 if no revision is better.

Reply with JSON only, one entry for each paragraph you sent back: [{"p": 3, "take": 2}]

BEGINNING OF THE ARTICLE
%s

REVISIONS
%s"""
what = sys.argv[1]
if what == 'ask': json.dump({k: E % (Q[k], num(X)) for k, X in P.items()}, open(sys.argv[2], 'w'), ensure_ascii=False); print({k: (len(X), sum(map(w, X))) for k, X in P.items()})
elif what == 'write':
    A = json.load(open(sys.argv[2])); S = {}; O = {}; c = collections.Counter()
    for k, X in P.items():
        B = collections.defaultdict(list)
        for e in notes(A[k][0]):
            p = int(e['p'])
            if 0 < p <= len(X) and norm(e['quote']) in norm(X[p - 1]) and w(X[p - 1]) > 11: B[p].append(dict(quote=e['quote'].strip(' "“”.…'), say=e['say']))
            else: c['quote not there'] += 1
        for p, N in B.items(): j = '%s#%d' % (k, p); S[j] = dict(note=N[:3], old=X[p - 1]); O[j] = revise(Q[k], '\n\n'.join(X[:p - 1]), X[p - 1], X[p] if p < len(X) else '', N[:3]); c['notes'] += len(N[:3])
    json.dump(S, open(LOG, 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=12), open(sys.argv[3], 'w'), ensure_ascii=False); print(len(O), 'of', sum(len(X) for X in P.values()), 'paragraphs', dict(c))
elif what == 'pick':
    O = json.load(open(sys.argv[2])); S = json.load(open(LOG)); R = {}
    for k, X in P.items():
        B = []
        for p in range(1, len(X) + 1):
            j = '%s#%d' % (k, p); s = S.get(j)
            if not s: continue
            L = []
            for x in O.get(j, []):
                t = x['t'].strip()
                if x['ended'] and t and .4 * w(s['old']) < w(t) < 2 * w(s['old']) + 40 and norm(t) != norm(s['old']) and t not in L: L.append(t)
            s['tries'] = L[:8]
            if L: B.append('[%d] your notes:\n%s\nversion 0: %s\n%s' % (p, '\n'.join('- “%s”: %s' % (q['quote'], q['say']) for q in s['note']), s['old'], '\n'.join('version %d: %s' % (i, t) for i, t in enumerate(s['tries'], 1))))
        if B: R[k] = K % (num(X), '\n\n'.join(B))
    json.dump(S, open(LOG, 'w'), ensure_ascii=False, indent=1); json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(R))
elif what == 'take':
    A = json.load(open(sys.argv[2])); S = json.load(open(LOG)); R = {}; c = collections.Counter(); LG = {}; h = lambda t: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); kept = tot = 0
    for k, X0 in P.items():
        X = list(X0); LG[k] = []
        for e in js(A[k][0]) if k in A else []:
            s = S.get('%s#%d' % (k, int(e['p']))); n = int(e['take']) if str(e.get('take')).isdigit() else 0
            if s and 0 < n <= len(s.get('tries', [])): LG[k].append(dict(old=X[int(e['p']) - 1], new=s['tries'][n - 1], why=s['note'])); X[int(e['p']) - 1] = s['tries'][n - 1]; c['revised'] += 1
            else: c['stays'] += 1
        a, b = '\n\n'.join(X0), '\n\n'.join(X); m = sum(z.size for z in difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False).get_matching_blocks()); kept += m; tot += w(b); R[k + '|patched'] = h(b); R[k + '|draft'] = h(a)
    json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); json.dump(LG, open(LOG.replace('-notes', '-log'), 'w'), ensure_ascii=False, indent=1); print(dict(c), 'words of the draft among the words of the patched text: %.0f%%' % (100 * kept / tot), tot)
