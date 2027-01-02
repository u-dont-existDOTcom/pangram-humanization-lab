# PLAN-TASTE.md, part 3, second try (keyword notes, copying tries out): GPT has thought the text through, n24 says it.   python3 speak300.py prompts | pick
import concurrent.futures as cf, hashlib, json, re, statistics as st, sys
what = sys.argv[1]; J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); import ccheck as cc
O = J('plain297.json'); S = {'N25a': O['ta5|N25'], 'N25g': O['tg3|N25'], 'N50g': O['tg3|N50'], 'N50a': O['ta4|N50'], 'N19g': O['tg0|N19'], 'N13j': J('gc.json')['joel']}
NOTE = """Make notes of this text for a writer who will write it anew without seeing it. One note for each step of the thought, in the order of the text. Keywords only, the way one jots things down: 5 to 14 words, no full sentence, no verb forms with a subject, no phrase taken over from the text, use = + / → and short words of your own. Where a point follows from the one before, begin with so / but / because / example / question. Keep every name, figure, condition, example. Nothing new, no remark about the text.
For instance: "co-op = neighbors, few dozen households; fresh food too dear" / "but surplus → dump for others' rubbish? so: refuses unsafe food, own + local rules" / "question: who never shows up in lab records".
Reply with JSON only: {"request": "what the text is and for whom, one sentence, beginning with Write", "notes": ["...", "..."]}

TEXT
%s"""
JU = """ORIGINAL is the text the author approved. ANEW is the same text as another writer wrote it from notes. Compare point by point.
Reply with JSON only: {"new": [what ANEW says and ORIGINAL doesn't], "changed": [what ANEW says differently, so that it means something else], "missing": [points of ORIGINAL that ANEW lacks]}. Other words, another order, a feeling or a plain reason aren't faults.

ORIGINAL
%s

ANEW
%s"""
def js(m, q, need):
    for _ in range(4):
        try:
            x = json.loads(re.search(r'\{.*\}', cc.ask(m, q), re.S)[0], strict=False); assert all(z in x for z in need); return x
        except Exception: pass
    return None
if what == 'prompts':
    from prep24 import head
    with cf.ThreadPoolExecutor(6) as e: N = dict(zip(S, e.map(lambda k: js('claude-sonnet-5-6', NOTE % S[k], ('request', 'notes')), S)))
    assert all(N.values()); json.dump(N, open('notes301.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(dict({k: head(N[k]['request'], [str(x) for x in N[k]['notes']], 'some', 'some', 'none', w(S[k])) for k in S}, _n=24), open('job144/gen304.json', 'w'), ensure_ascii=False); print({k: (w(S[k]), len(N[k]['notes'])) for k in S})
else:
    X = J('/mnt/hdd/home/joel/claude-train/run303/out/texts/gen304.json'); body = lambda t: re.sub(r'\n{3,}', '\n\n', t).strip()
    def twice(t): z = t.split(); g = [' '.join(z[i:i + 12]) for i in range(len(z) - 11)]; return len(g) - len(set(g)) > 12
    T = {(k, i): body(c['t']) for k, v in X.items() for i, c in enumerate(v) if c['ended'] and w(c['t']) >= .7 * w(S[k]) and not twice(c['t'])}; N = J('notes301.json'); g = lambda t: [tuple(x[i:i + 3]) for x in [re.findall(r"[a-z']+", t.lower().replace('’', "'"))] for i in range(len(x) - 2)]
    def copied(q): G = g(T[q]); n = set(g(' . '.join(map(str, N[q[0]]['notes'])))) | set(); return sum(x in n for x in G) / max(1, len(G))
    def gpt(q): G = g(T[q]); n = set(g(S[q[0]])); return sum(x in n for x in G) / max(1, len(G))
    Z = {q: (copied(q), gpt(q)) for q in T}; print(len(T), 'tries; copied from the notes', round(st.mean(z[0] for z in Z.values()), 3), 'shared with the edited text', round(st.mean(z[1] for z in Z.values()), 3)); T = {q: t for q, t in T.items() if Z[q][0] <= .25}; print(len(T), 'of them not copied', flush=True)
    with cf.ThreadPoolExecutor(9) as e: R = dict(zip(T, e.map(lambda q: js('claude-sonnet-5-6', JU % (S[q[0]], T[q]), ('new', 'changed', 'missing')), T)))
    json.dump({'%s#%d' % q: v for q, v in R.items()}, open('facts304.json', 'w'), ensure_ascii=False, indent=0); C = {}
    for k in X:
        L = sorted((sum(len(v[z]) for z in ('new', 'changed', 'missing')), i) for (e_, i), v in R.items() if e_ == k and v); n, i = L[0]; v = R[k, i]; C[k] = T[k, i]; print(k, 'try', i, 'faults', n, [len(v[z]) for z in ('new', 'changed', 'missing')], 'words', w(C[k]), 'of', w(S[k]), 'copied %.2f, shared %.2f' % Z[k, i], '| all', [a for a, _ in L][:10], 'middle', st.median(a for a, _ in L), flush=True)
    json.dump({'half|' + k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks304.json', 'w'), ensure_ascii=False, indent=0); print('READY 304')
