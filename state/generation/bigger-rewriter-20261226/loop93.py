# the second half of the loop with an editor who sees the whole section: he chooses among the writer's revisions and says what is still wrong. The first half is loop90.py ask / write.
#   python3 loop92.py pick UNITS FIELD GEN.json OUT.json | take UNITS FIELD ANSWERS.json NEWFIELD NEXTANSWERS.json
import json, re, sys, random, collections
sys.path.insert(0, 'job80'); from source76 import M, F, cutof, src
from loop91 import par, w, norm, js, withrest, partof
PK = """You are the editor of an article. ORIGINAL is the author's draft. LEFT OUT are points that were taken out on purpose. ARTICLE was written anew from the draft by a writer, on purpose in other words; %s. Its paragraphs are numbered. You sent some of them back with notes, and the writer revised them. Under REVISIONS you find each of these paragraphs as it was (version 0) and his revisions.

For each paragraph you sent back choose the version that goes into print: your note is met, it says nothing else than the ORIGINAL, nothing is made up, nothing that was right got lost, it makes sense, and it fits what stands before and after it; of two that do, the shorter one. Choose 0 if no revision is better. Choose "cut" if the paragraph should go as a whole.
If the version you choose still has a fault that matters (says something else than the ORIGINAL, made up, confusing, contradictory, under- or overexplained, a reason that isn't one), add it under "left" the way you write your notes: 3 to 10 words quoted exactly from that version, and in key words what is wrong and what has to be said there, with every figure, name, condition and reason the writer needs. You never write the sentence for him. Never object to tone or informal wording. If nothing is left, give an empty list.

Reply with JSON only, one entry for each paragraph you sent back: [{"p": 3, "take": 2, "left": []}, {"p": 7, "take": 1, "left": [{"quote": "...", "kind": "different", "say": "..."}]}]

ORIGINAL
%s

LEFT OUT
%s

ARTICLE
%s

REVISIONS
%s"""
what, U, field = sys.argv[1:4]; R = json.load(open(U)); S0 = U.replace('.json', '.loop.json'); D = json.load(open(S0)); sec = lambda k: (k.rsplit('|', 1)[0], int(k.rsplit('|', 1)[1]))
if what == 'pick':
    O = json.load(open(sys.argv[4])); A = {}; n = 0
    for k, v in R.items():
        X = par(v[0][field]); Z = M[sec(k)[0]]['sections']; B = []
        for p in range(1, len(X) + 1):
            j = '%s#%d' % (k, p)
            if j not in D['S']: continue
            s = D['S'][j]; T = []
            for x in O.get(j, []):
                t = '\n\n'.join(par(x['t'])[:3])
                if x['ended'] and t and .2 * w(s['old']) < w(t) < 1.3 * w(s['old']) + 20 and norm(t) != norm(s['old']) and t not in T: T.append(t)
            s['tries'] = T[:5]; n += len(s['tries'])
            if T: B.append('[%d] your note:\n%s\nversion 0: %s\n%s' % (p, '\n'.join('- “%s”: %s' % (q['quote'], q['say']) for q in s['note']), s['old'], '\n'.join('version %d: %s' % (i, t) for i, t in enumerate(s['tries'], 1))))
        if B: A[k] = withrest(PK % (partof(R, k, M) or ('this is one section of it, called "%s", so what belongs to other sections isn\'t missing' % Z[sec(k)[1] - 1]['heading'] if len(Z) > 1 else 'this is all of it'), src(sec(k)[0]), cutof(sec(k)[0]), '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(X, 1)), '\n\n'.join(B)), R, k, field, M)
    json.dump(D, open(S0, 'w'), ensure_ascii=False, indent=1); json.dump(A, open(sys.argv[4 + 1], 'w'), ensure_ascii=False); print(len(A), 'sections', n, 'revisions', max(map(len, A.values())))
else:
    A = json.load(open(sys.argv[4])); new, nxt = sys.argv[5:7]; c = collections.Counter(); N = {}
    for k, v in R.items():
        X = par(v[0][field]); log = []; E = {}; Y = []; left = []
        for s in A.get(k, [])[:1]:
            for e in js(s, r'\[', r'\]') or []:
                if isinstance(e, dict) and str(e.get('p', '')).isdigit(): E[int(e['p'])] = e
        for p, x in enumerate(X, 1):
            s = D['S'].get('%s#%d' % (k, p)); e = E.get(p); t = x
            if s:
                why = '; '.join('“%s”: %s' % (q['quote'], q['say']) for q in s['note']); T = s.get('tries', [])
                if not e: c['no answer'] += 1
                elif str(e.get('take')).lower() == 'cut': t = ''; c['cut'] += 1
                elif str(e.get('take')).isdigit() and 0 < int(e['take']) <= len(T): t = T[int(e['take']) - 1]; c['revised'] += 1
                else: c['stays'] += 1
                if t != x: log.append(dict(old=x, new=t, why=why))
                if not t: continue
            Y += par(t)
            if s and e:
                for q in e.get('left') or []:
                    if isinstance(q, dict) and q.get('quote') and q.get('say'):
                        i = next((i for i, y in enumerate(par(t)) if norm(str(q['quote'])) in norm(y)), 0); left.append(dict(q, p=len(Y) - len(par(t)) + i + 1)); c['still wrong'] += 1
        v[0][new] = '\n\n'.join(Y); v[0]['log_' + new] = log; v[0]['left_' + new] = left; N[k] = [json.dumps(left, ensure_ascii=False)]
    json.dump(R, open(U, 'w'), ensure_ascii=False); json.dump(N, open(nxt, 'w'), ensure_ascii=False); print(dict(c), 'words', sum(w(v[0][field]) for v in R.values()), '->', sum(w(v[0][new]) for v in R.values()))
