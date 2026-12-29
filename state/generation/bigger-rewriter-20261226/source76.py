# the last check before Pangram, against the author's whole draft instead of the notes (GPT's checker of 28 Dec had the whole source, ours only the notes). Few words, no rewriting.
#   python3 source76.py ask ARM OUT.json | put ARM ANSWERS.json | judge ARM FIELD FIELD ...
import json, re, sys, collections, statistics as st, concurrent.futures as cf
sys.path.insert(0, 'job32'); from mend13 import split
P = """ORIGINAL is an author's draft. ARTICLE was written anew from its points by somebody else, on purpose in other words and with more explanation; %s. Its sentences are numbered. LEFT OUT are points the editor took out on purpose; their absence is right.

Hold the ARTICLE against the ORIGINAL, sentence by sentence. Look for three things only:
A) said differently: another figure, name, time, cause, condition or order of steps; a "may" or "often" that became a fact, or the other way round; the wrong person or thing; two points of the original mixed into one false statement.
B) made up: a figure, date, name, study, quotation, place, event, rule, or an experience of "I" or "we" that the original doesn't have and that isn't common knowledge.
C) a condition, limit, warning, figure or name that belongs to something the ARTICLE does say, is in the ORIGINAL, and is missing.

Plain reasons, everyday examples, advice that follows from the original, and the way things are put stay as they are, however informal. Most sentences are right; don't list those.

Repair with as few words as you can, in the plain tone of the sentence, not in the wording of the ORIGINAL: for A say what the original says; for B take just that out, and cut the sentence if nothing is left; for C put the missing words into the sentence they belong to. Never add a new point, don't smooth, don't join sentences.

Reply with JSON only: [{"s": number of the sentence, "new": "the whole sentence after the change, or an empty string to cut it", "why": "A, B or C, and what was wrong, in at most twelve words"}]. If nothing is wrong, reply with [].

ORIGINAL
%s

LEFT OUT
%s

ARTICLE
%s"""
J = """ORIGINAL is an author's draft. TEXT was written anew from it by somebody else, on purpose in other words and with more explanation. LEFT OUT are points taken out on purpose. Compare strictly and list:
new: every figure, name, date, study, quotation, event, own experience or claim of fact in TEXT that ORIGINAL doesn't have and that an attentive reader wouldn't accept as common knowledge
changed: every statement that says something else than ORIGINAL does (figure, cause, condition, certainty, who, order)
missing: every important claim, figure, condition, warning or step of ORIGINAL that isn't in TEXT and isn't under LEFT OUT
Reply with JSON only: {"new": ["..."], "changed": ["..."], "missing": ["..."]}, each entry at most 20 words.

ORIGINAL
%s

LEFT OUT
%s

TEXT
%s"""
M = json.load(open('mix67.json')); F = json.load(open('fresh60.json')); H = json.load(open('mix63.json')); num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1)); cut = lambda d: '\n'.join('- ' + c for c in H['h|fresh|' + d]['cut'])
cutof = lambda q: '\n'.join('- ' + c for c in M[q]['cut']) if 'cut' in M[q] else cut(q.split('|')[2])   # what was left out of this plan
def src(q):   # the author's draft, with the corrections the editor has made to it
    x = M[q].get('fixed'); return F[q.split('|')[2]]['text'] + ('\n\nCORRECTIONS (made afterwards by the editor; they count as part of the original and replace what they correct)\n' + '\n'.join('- ' + z for z in x) if x else '')
if __name__ == '__main__':
    what, arm = sys.argv[1:3]; U = 'units68-%s.json' % arm; R = json.load(open(U))
    if what == 'ask':
        A = {}
        for k, v in R.items():
            q, s = k.rsplit('|', 1); d = q.split('|')[2]; Z = M[q]['sections']; part = 'it is one section of the article, called "%s", so what belongs to other sections isn\'t missing' % (Z[int(s) - 1]['heading']) if len(Z) > 1 else 'it is the whole article'
            for x in v[:1]: A['%s#%d' % (k, x['i'])] = P % (part, F[d]['text'], cut(d), num(x['screened']))
        json.dump(A, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(A), max(map(len, A.values())))
    elif what == 'put':
        from agreed import agree
        A = json.load(open(sys.argv[3])); n = 0; c = collections.Counter()
        for k, v in R.items():
            for x in v: x['sourced'], x['log4'] = agree(x['screened'], A.get('%s#%d' % (k, x['i']), []), 2); n += 1; c.update(e['why'][:1] for e in x['log4'])
        json.dump(R, open(U, 'w'), ensure_ascii=False); print(arm, n, 'texts, changes a text %.1f' % (sum(c.values()) / n), dict(c))
    else:
        import ccheck as cc
        def one(j):
            f, d = j; q = '%s|fresh|%s' % (arm, d); t = '\n\n'.join((z['heading'] + '\n\n' if s > 1 else '') + R['%s|%d' % (q, s)][0][f] for s, z in enumerate(M[q]['sections'], 1))
            for _ in range(3):
                try: x = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', J % (F[d]['text'], cut(d), t)), re.S).group(0), strict=False); return f, d, {z: x.get(z) or [] for z in ('new', 'changed', 'missing')}, len(t.split())
                except Exception as e: err = e
            return f, d, None, 0
        D = sorted({k.split('|')[2] for k in R})
        with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, [(f, d) for f in sys.argv[3:] for d in D]))
        json.dump(X, open('judge76-%s.json' % arm, 'w'), ensure_ascii=False, indent=0)
        for f in sys.argv[3:]: Z = [(x, w) for g, _, x, w in X if g == f and x]; print(arm, f, len(Z), 'texts', ' '.join('%s %.1f' % (z, st.mean(len(x[z]) for x, _ in Z)) for z in ('new', 'changed', 'missing')), 'words %.0f' % st.mean(w for _, w in Z))
