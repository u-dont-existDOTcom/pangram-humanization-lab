# Joel, 28 Dec 22:16: a feedback loop from editor to writer, the way people do it. The editor (open model) names what is wrong in a passage and what it has to say; the writer writes that passage anew in its own voice, going on from the text before it; the editor looks at the new tries.
#   python3 loop77.py ask ARM OUT.json            what the editor is asked about the first try of every section (field "raw", or "loop" in a second round)
#   python3 loop77.py write ARM ANSWERS.json OUT  the writer's prompts for the passages at least two readings object to
#   python3 loop77.py check ARM GEN.json OUT      the editor compares the new tries of a passage
#   python3 loop77.py put ARM CHECKED.json        the first try without a fault goes in; without one the passage stays and is listed for the author
import json, re, sys, collections
import prep24 as p
from source76 import M, F, cut
E = """You are the editor of an article. ORIGINAL is the author's draft. NOTES are the points the writer was given for this part, numbered. LEFT OUT are points taken out on purpose. The writer has written the ARTICLE part below, on purpose in other words and with more explanation; its paragraphs are numbered. He writes well, but he is careless, and he writes his passages anew himself: you only tell him what is wrong and what the passage has to say.

Object to a paragraph only when
- it says something else than the ORIGINAL (figure, cause, condition, who, order, how certain),
- it states something as a fact that is neither in the ORIGINAL nor common knowledge (figure, name, study, quotation, event, an experience of "I" or "we"),
- a reader can't make sense of it, it contradicts another paragraph, it gives a reason that isn't one, or it repeats an earlier paragraph,
- a claim or piece of advice stands there without what the reader needs to use it, though the ORIGINAL has it.
Never object to tone, informal wording, plain explanations or everyday examples.

For each paragraph you object to, give the notes it has to be written from: take the NOTES that belong there and put them so that they can't be misunderstood: complete, with the exact figure, condition, reason and degree of certainty of the ORIGINAL, 8 to 30 words each, key words, no fine wording. If the paragraph should go because it only repeats or says nothing true, give an empty list.

Reply with JSON only: [{"p": number of the paragraph, "wrong": "what is wrong, at most 20 words", "notes": ["...", "..."]}]. If nothing is wrong, reply with [].

ORIGINAL
%s

LEFT OUT
%s

NOTES
%s

ARTICLE
%s"""
K = """ORIGINAL is an author's draft. A passage of an article made from it had to be written anew, because: %s. BEFORE is what stands in front of the passage. Below are new tries. For each try list its faults: a statement that says something else than the ORIGINAL; a fact that is neither in the ORIGINAL nor common knowledge; something that makes no sense, contradicts or repeats BEFORE; one of the POINTS missing or bent. Plain explanations, everyday examples and informal wording are no faults.
Reply with JSON only: {"1": ["fault", ...], "2": [], ...}, every try by its number.

ORIGINAL
%s

POINTS
%s

BEFORE
%s

%s"""
par = lambda t: [x for x in re.split(r'\n\s*\n', t.strip()) if x.strip()]; w = lambda t: len(t.split())
def js(s, a, b):
    try: return json.loads(re.search(a + r'.*' + b, s, re.S).group(0), strict=False)
    except Exception: return None
if __name__ == '__main__':
    what, arm = sys.argv[1:3]; U = 'units68-%s.json' % arm; R = json.load(open(U)); sec = lambda k: (k.rsplit('|', 1)[0], int(k.rsplit('|', 1)[1])); W = 'loop77-%s.json' % arm
    zone = lambda k: M[sec(k)[0]]['sections'][sec(k)[1] - 1]; nt = lambda k: [M[sec(k)[0]]['notes'][i - 1] for i in zone(k)['notes']]
    if what == 'ask':
        A = {k: E % (F[sec(k)[0].split('|')[2]]['text'], cut(sec(k)[0].split('|')[2]), p.num(nt(k)), '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(par(v[0].get('loop', v[0]['raw'])), 1))) for k, v in R.items()}; json.dump(A, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(A), max(map(len, A.values())))
    elif what == 'write':
        A = json.load(open(sys.argv[3])); G = {}; S = {}; cuts = 0
        for k, v in R.items():
            X = par(v[0].get('loop', v[0]['raw'])); by = collections.defaultdict(list)
            for s in A.get(k, []):
                for e in {int(e['p']): e for e in js(s, r'\[', r'\]') or [] if isinstance(e, dict) and str(e.get('p', '')).isdigit()}.values(): by[int(e['p'])].append(e)
            for n, L in sorted(by.items()):
                if len(L) < int(__import__('os').environ.get('NEED', 2)) or not 0 < n <= len(X): continue
                full = [e for e in L if e.get('notes')]
                if len(full) * 2 < len(L) and len(L) > 1: S['%s#%d' % (k, n)] = dict(cut=True, wrong=L[0]['wrong'], old=X[n - 1]); cuts += 1; continue
                if not full: continue
                e = max(full, key=lambda e: len(' '.join(map(str, e['notes'])))); N = [str(z) for z in e['notes']]; pre = '\n\n'.join(X[:n - 1]); q = p.head(zone(k)['request'], N, 'some', 'some', 'none', max(60, min(260, round(1.1 * w(X[n - 1]))))); G['%s#%d' % (k, n)] = q + (pre + '\n\n' if pre else ''); S['%s#%d' % (k, n)] = dict(wrong=e['wrong'], notes=N, old=X[n - 1], before=pre)
        json.dump(S, open(W, 'w'), ensure_ascii=False, indent=1); json.dump(dict(G, _n=10), open(sys.argv[4], 'w'), ensure_ascii=False); print(len(R), 'sections', sum(len(par(v[0].get('loop', v[0]['raw']))) for v in R.values()), 'paragraphs', len(G), 'to write anew', cuts, 'to cut')
    elif what == 'check':
        O = json.load(open(sys.argv[3])); S = json.load(open(W)); A = {}
        for k, v in O.items():
            s = S[k]; T = []
            for x in v:
                L = par(x['t'])[:1]
                if L and .4 * w(s['old']) < w(L[0]) < 2.2 * w(s['old']) and re.search(r'[.!?:”"’)]$', L[0].strip()) and L[0].strip() not in T: T.append(L[0].strip())
            s['tries'] = T[:8]
            if T: A[k] = K % (s['wrong'], F[k.split('|')[2]]['text'], '\n'.join('- ' + z for z in s['notes']), s['before'][-1500:] or '(nothing, it opens the part)', '\n\n'.join('TRY %d\n%s' % (i, t) for i, t in enumerate(s['tries'], 1)))
        json.dump(S, open(W, 'w'), ensure_ascii=False, indent=1); json.dump(A, open(sys.argv[4], 'w'), ensure_ascii=False); print(len(A), 'passages', sum(len(s.get('tries', [])) for s in S.values()), 'tries')
    else:
        A = json.load(open(sys.argv[3])); S = json.load(open(W)); C = collections.Counter()
        for k, v in R.items():
            X = par(v[0].get('loop', v[0]['raw'])); log = v[0].setdefault('looplog', []); left = v[0]['open'] = []
            for n in range(len(X), 0, -1):
                s = S.get('%s#%d' % (k, n))
                if not s: continue
                if s.get('cut'): log.append(dict(old=X[n - 1], new='', why=s['wrong'])); X.pop(n - 1); C['cut'] += 1; continue
                f = collections.defaultdict(list)
                for a in A.get('%s#%d' % (k, n), []):
                    for i, z in (js(a, r'\{', r'\}') or {}).items():
                        if str(i).isdigit() and isinstance(z, list): f[int(i)].append(len(z))
                good = sorted((sum(z) / len(z), i) for i, z in f.items() if len(z) >= 2 and 0 < i <= len(s.get('tries', [])))
                if good and good[0][0] < .5: i = good[0][1]; log.append(dict(old=X[n - 1], new=s['tries'][i - 1], why=s['wrong'])); X[n - 1] = s['tries'][i - 1]; C['written anew'] += 1
                else: left.append(dict(passage=X[n - 1], wrong=s['wrong'], best=good[0][0] if good else None)); C['no try without a fault'] += 1
            v[0]['loop'] = '\n\n'.join(X)
        json.dump(R, open(U, 'w'), ensure_ascii=False); print(dict(C))
