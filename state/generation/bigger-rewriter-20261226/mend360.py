# PLAN-TASTE.md, part 11: what the writer may not say is put right in his text by GPT, smallest change, a cut where a cut is enough; looked for anew after each round.   python3 mend360.py serious IN.json 'KEYPREFIX' OUT.json | python3 mend360.py stumble IN.json 'PREFIX' OUT.json
#   serious: made up, turned round, a figure or warning wrong (against the AI draft, two looks a round, at most four rounds).   stumble: places a first reader can't follow (one look a round, two rounds)
import concurrent.futures as cf, hashlib, json, re, sys
what, IN, PRE, OUT = sys.argv[1:5]; sys.argv = ['x', 'x']; src = open('loopt.py').read(); exec(src[:src.index("if sys.argv[1] == 'serious'")])
READ = re.search(r'Q = """(.*?)"""', open('reader170.py').read(), re.S)[1]; PL = J('plain350.json')
FIX = """TEXT was written by a person who talks the way he writes. It has faults, listed below. Put each right with the smallest change that does it: a word, half a sentence; where something is made up, cut it and leave the rest standing. Don't smooth, don't explain, don't join sentences, don't put in anything to make up for what goes, don't touch anything that isn't listed. Write the few new words as he would say them. ORIGINAL says what is right.
Reply with JSON only: {"changes": [{"old": "the exact words of TEXT, long enough to be found only once", "new": "what stands there instead, may be empty", "n": number of the fault}]}. Leave out a fault that isn't one.

ORIGINAL
%s

TEXT
%s

FAULTS
%s"""
def put(t, C):
    n = 0; log = []
    for c in C or []:
        o, v = str(c.get('old', '')).strip(), str(c.get('new', '')).strip()
        if o and o != v and t.count(o) == 1 and w(v) <= w(o) + 15: t = t.replace(o, v); n += 1; log.append([o, v])
    return re.sub(r'\n{3,}', '\n\n', re.sub(r' +([,.;?!])', r'\1', re.sub(r'(?<=\S) {2,}', ' ', t))).strip(), log
def one(j):
    k, t = j; d = k.split('|')[-1]; t0 = t; log = []; seen = []
    for r in range(4 if what == 'serious' else 2):
        if what == 'serious': L = [y for _ in range(2) for y in serious(d, t) if y != 'no answer']
        else:
            try: L = ['%s: "%s" (%s)' % (e.get('kind'), e['quote'], e.get('why')) for e in json.loads(re.search(r'\[.*\]', cc.ask(SON, READ % t), re.S)[0], strict=False) if e.get('quote')]
            except Exception: L = []
        seen.append(len(L))
        if not L: break
        t, x = put(t, js(GPT, FIX % (F[d]['text'] + ('\n\nEDITED (what the writer was to say)\n' + PL[d] if d in PL else ''), t, '\n'.join('%d. %s' % (i, y) for i, y in enumerate(L, 1)))).get('changes')); log += x
    g = lambda s: [tuple(z[i:i + 3]) for z in [s.split()] for i in range(len(z) - 2)]; a = set(g(t0)); return k, t, seen, log, sum(x in a for x in g(t)) / max(1, len(g(t)))
D = {k: v['text'] for k, v in J(IN).items() if k.startswith(PRE)}
with cf.ThreadPoolExecutor(5) as e: A = list(e.map(one, D.items()))
for k, t, s, l, q in A: print(k, 'words', w(D[k]), '->', w(t), 'found', s, 'changes', len(l), 'stays %.0f%%' % (100 * q), flush=True)
json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t, *_ in A}, open(OUT, 'w'), ensure_ascii=False, indent=0); json.dump({k: dict(found=s, changes=l) for k, _, s, l, _ in A}, open(OUT.replace('.json', '-log.json'), 'w'), ensure_ascii=False, indent=0); print('READY', OUT)
