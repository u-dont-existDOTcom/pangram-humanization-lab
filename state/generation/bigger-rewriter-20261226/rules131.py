# Joel's rules as the editor's notes, our trained writer as the one who revises. On the 13 texts of the crossing with a model's points (n22; 4 of 13 fully Human, 62% on average).
#   python3 rules131.py ask OUT.json      then askplan.py, then   python3 rules131.py write ANSWERS.json GEN.json        | pick GEN-OUT.json PICK.json | take TOOK.json checksNN.json
import json, re, sys, collections, hashlib
sys.path.insert(0, 'job80')
from build80 import revise
from rules116 import RULES, par, w
T = json.load(open('checks126.json')); D = json.load(open('drafts126.json')); K = [k for k in T if k.startswith('mq|')]; idd = lambda k: k.split('|')[2].replace('#raw', ''); dr = lambda k: D['hq|people|%s|1' % idd(k)]; G = json.load(open('job100/gen126.json')); norm = lambda t: re.sub(r'\W+', ' ', t.lower()).strip()
req = lambda k: re.search(r'<request>\n(.*?)\n</request>', G['mq|model|%s|1' % idd(k)], re.S)[1]
E = """You are the editor of an article. ORIGINAL is the author's draft. A writer has written the ARTICLE anew from its points. Its paragraphs are numbered. He writes well, but he follows the draft too closely: he hands out its points one after another. These are the rules of the house, and editors keep forgetting them while they read, because such a text reads fluently:

%s

First go through the ARTICLE paragraph by paragraph and ask rules 1 to 7 of each. Then send back the paragraphs where a reader loses most, about %d of the %d, never more: where he has to guess why he is told this or how it follows from the last thing, where one instruction after another marches past, where too much is packed in, where the advice has no reason he can test. An idea said twice is only worth a note if the second time is a whole paragraph.

For each paragraph you send back write 1 to 3 notes. Each quotes 3 to 10 words exactly from the place and tells the writer in key words what is wrong and what has to be said there: the connection to what stands before, the reason, what follows for the reader, what he may be thinking at that moment, which of the points deserves the room and which can be said in passing. Give him what he needs for it, from the ORIGINAL or from what everybody knows; he can't make up anything. No new figures, names, studies, events or experiences. Telegram style, 8 to 40 words. You never write the sentence for him, and you never use the ORIGINAL's turns of phrase.

Reply with JSON only: [{"p": 2, "quote": "...", "rule": 2, "say": "..."}]

ORIGINAL
%s

ARTICLE
%s"""
PK = """You are the editor of an article. ORIGINAL is the author's draft, ARTICLE was written anew from it. You sent some paragraphs back with notes, and the writer revised them. Under REVISIONS you find each as it was (version 0) and his revisions.

For each choose the version that goes into print: your note is met, so that the reader knows why he is told this and how it follows; it fits what stands before and after it; it says nothing else than the ORIGINAL, no fact is made up, no condition, figure or warning got lost. Choose 0 if no revision is better.

Reply with JSON only, one entry for each paragraph you sent back: [{"p": 3, "take": 2}]

ORIGINAL
%s

ARTICLE
%s

REVISIONS
%s"""
num = lambda X: '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(X, 1)); js = lambda s: json.loads(re.search(r'\[.*\]', s, re.S)[0], strict=False)
what = sys.argv[1]
if what == 'ask':
    json.dump({k: E % (RULES, max(2, round(len(par(T[k]['text'])) * .4)), len(par(T[k]['text'])), dr(k)['text'], num(par(T[k]['text']))) for k in K}, open(sys.argv[2], 'w'), ensure_ascii=False); print(len(K))
elif what == 'write':
    LOG = sys.argv[4] if len(sys.argv) > 4 else 'c90/r131-notes.json'; A = json.load(open(sys.argv[2])); S = {}; O = {}; c = collections.Counter()
    for k in K:
        X = par(T[k]['text']); P = collections.defaultdict(list)
        for e in js(A[k][0]):
            p = int(e['p'])
            if 0 < p <= len(X) and norm(e['quote']) in norm(X[p - 1]): P[p].append(dict(quote=e['quote'].strip(' "“”.…'), say=e['say'])); c[int(e['rule'])] += 1
            else: c['quote not there'] += 1
        for p, N in P.items():
            b = '\n\n'.join(X[:p - 1])[-1400:]; a = X[p][:500] if p < len(X) else ''; j = '%s#%d' % (k, p); S[j] = dict(note=N[:3], old=X[p - 1]); O[j] = revise(req(k), b, X[p - 1], a, N[:3])
    json.dump(S, open(LOG, 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open(sys.argv[3], 'w'), ensure_ascii=False); print(len(O), 'of', sum(len(par(T[k]['text'])) for k in K), 'paragraphs go back, notes by rule', dict(c))
elif what == 'pick':
    LOG = sys.argv[4] if len(sys.argv) > 4 else 'c90/r131-notes.json'; O = json.load(open(sys.argv[2])); S = json.load(open(LOG)); Q = {}
    for k in K:
        X = par(T[k]['text']); B = []
        for p in range(1, len(X) + 1):
            j = '%s#%d' % (k, p); s = S.get(j)
            if not s: continue
            L = []
            for x in O.get(j, []):
                t = '\n\n'.join(par(x['t'])[:3])
                if x['ended'] and t and .3 * w(s['old']) < w(t) < 2.5 * w(s['old']) + 50 and norm(t) != norm(s['old']) and t not in L: L.append(t)
            s['tries'] = L[:5]
            if L: B.append('[%d] your notes:\n%s\nversion 0: %s\n%s' % (p, '\n'.join('- “%s”: %s' % (q['quote'], q['say']) for q in s['note']), s['old'], '\n'.join('version %d: %s' % (i, t) for i, t in enumerate(s['tries'], 1))))
        Q[k] = PK % (dr(k)['text'], num(X), '\n\n'.join(B))
    json.dump(S, open(LOG, 'w'), ensure_ascii=False, indent=1); json.dump(Q, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(Q))
elif what == 'take':
    LOG = sys.argv[4] if len(sys.argv) > 4 else 'c90/r131-notes.json'; A = json.load(open(sys.argv[2])); S = json.load(open(LOG)); R = {}; c = collections.Counter(); LG = {}
    for k in K:
        X = par(T[k]['text']); LG[k] = []
        for e in js(A[k][0]):
            s = S.get('%s#%d' % (k, int(e['p']))); n = int(e['take']) if str(e.get('take')).isdigit() else 0
            if s and 0 < n <= len(s.get('tries', [])): LG[k].append(dict(old=X[int(e['p']) - 1], new=s['tries'][n - 1], why=s['note'])); X[int(e['p']) - 1] = s['tries'][n - 1]; c['revised'] += 1
            else: c['stays'] += 1
        t = '\n\n'.join(X); R[k.replace('#raw', '#rules')] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
    json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); json.dump(LG, open(LOG.replace('-notes', '-log'), 'w'), ensure_ascii=False, indent=1); print(dict(c), 'words', sum(w(T[k]['text']) for k in K), '->', sum(w(v['text']) for v in R.values()))
