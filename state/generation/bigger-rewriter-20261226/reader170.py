# a first reader over the final texts and, as the measure, over the untouched drafts: what makes him stumble? He doesn't know which is which.   python3 reader170.py OUT.json
import concurrent.futures as cf, json, re, statistics as st, sys
import ccheck as cc
Q = """You read an article for the first time. Name every place where you stumble, and only those:
- broken: not a finished sentence, a word missing or doubled, wrong grammar
- unclear: you can't tell what is meant or what a word points to
- jump: it doesn't follow from what stands before it, or stands in the wrong place
- twice: it says again what was said already
- odd: a statement or example nobody would make, or advice that makes no sense
Plain, chatty or informal wording is no fault. Don't comment on facts or style.

Reply with JSON only: [{"kind": "...", "quote": "4 to 12 words exactly from the place", "why": "at most 15 words"}], or [] if you never stumble.

ARTICLE

%s"""
A = json.load(open('best170.json')); F = json.load(open('fresh60.json')); w = lambda t: len(t.split()); T = {('text', d): a['text'] for d, a in A.items()}; T.update({('draft', d): F[d]['text'] for d in A})
def one(k):
    for _ in range(4):
        try: return k, json.loads(re.search(r'\[.*\]', cc.ask('claude-sonnet-5-6', Q % T[k]), re.S)[0], strict=False)
        except Exception: pass
    return k, None
with cf.ThreadPoolExecutor(5) as ex: R = dict(ex.map(one, T))
json.dump({'%s|%s' % k: v for k, v in R.items()}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for a in ('text', 'draft'):
    L = [(d, R[a, d]) for d in sorted(A) if R[a, d] is not None]; W = sum(w(T[a, d]) for d, _ in L); K = {}
    for _, v in L:
        for e in v: K[e['kind']] = K.get(e['kind'], 0) + 1
    print(a, len(L), 'read, places a text %.1f, per 1,000 words %.1f' % (st.mean(len(v) for _, v in L), sum(len(v) for _, v in L) / W * 1000), K, {d: len(v) for d, v in L})
for d in sorted(A):
    print('\n', d); [print('   ', e['kind'], '| "%s" |' % e['quote'][:90], e['why'][:110]) for e in (R['text', d] or [])]
