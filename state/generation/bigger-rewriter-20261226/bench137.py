# Does an editor see what Joel sees? 82 of his own fixes (joel-articles, his-fixes/PAIRS.json and quiz/NEW-PAIRS.json) where he left some sentences of the draft alone and changed others. The editor gets only the draft and says which sentences he would change, the worst first. No detector, no credits.
#   python3 bench137.py run ARM MODEL OUT.json | score OUT.json ...       ARM: rules, chain, pairs, pairsrules
import collections, concurrent.futures as cf, difflib, json, os, random, re, statistics as st, sys
import ccheck as c
from rules116 import RULES
A = json.load(open('fixes/p1.json')); L = A['kept'] + json.load(open('fixes/p2.json')); W = lambda t: re.findall(r"[a-z0-9']+", t.lower()); un = lambda t: re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
S = lambda t: [s.strip() for s in re.split(r'(?<=[.!?:])["”’)]*\s+|\n+', un(t)) if s.strip()]
def lab(b, h):
    H = [W(x) for x in S(h)]; return [max((sum(z.size for z in difflib.SequenceMatcher(None, W(s), x, autojunk=False).get_matching_blocks()) / max(1, len(W(s))) for x in H), default=0) if W(s) else 1 for s in S(b)]
P = {}
for x in L:
    if not x['before'] or not x['his']: continue
    r = lab(x['before'], x['his']); k = [v < .9 for v in r]
    if len(r) >= 3 and 0 < sum(k) < len(r) and x['before'] not in [q['before'] for q in P.values()]: P[x['lane'] + '/' + x['id']] = dict(why=str(x.get('comment') or ''), before=x['before'], his=x['his'], lane=x['lane'], y=k, s=S(x['before']))
CH = open('chain131.py').read(); EX = CH.split('These are the rules of the house:')[1].split('Do it in writing')[0]
OUT = 'Reply with JSON only: {%s"change": [the numbers of the sentences you would change or cut, the one that needs it most first; leave out what is fine]}'
HEAD = 'A model wrote this DRAFT for a guide by Joel. He goes over such drafts himself: some sentences he leaves alone, others he changes or cuts, so that it reads well and nobody would take it for a machine\'s. Its sentences are numbered.'
def pairs(k, n=8, why=False):
    g = random.Random(k); o = [q for q in P if P[q]['lane'] != P[k]['lane'] and 3 <= len(P[q]['s']) <= (9 if n == 8 else 14)]; T = []
    for q in g.sample(o, min(n, len(o))): T.append('DRAFT\n%s\nWHAT HE CHANGED: %s\nHIS VERSION\n%s' % ('\n'.join('[%d] %s' % (i, s) for i, s in enumerate(P[q]['s'], 1)), ', '.join(str(i) for i, y in enumerate(P[q]['y'], 1) if y), un(P[q]['his'])) + ('\nWHAT HE SAID ABOUT IT\n' + re.sub(r'https?://\S+', '', P[q]['why'])[:700] if why and P[q]['why'] else ''))
    return '\n\n---\n\n'.join(T)
def prompt(arm, k):
    d = 'DRAFT\n' + '\n'.join('[%d] %s' % (i, s) for i, s in enumerate(P[k]['s'], 1))
    if arm == 'rules': return HEAD + '\n\nThese are his rules; a sentence that breaks one gets changed:\n\n' + RULES + '\n\nWhich sentences does he change?\n\n' + OUT % '' + '\n\n' + d
    if arm == 'chain': return HEAD + '\n\nThese are his rules:' + EX + 'Carry it out in writing: for every sentence the question a curious reader has after it, and whether the next sentence answers it (yes, or no and what would). Then say which sentences he changes.\n\n' + OUT % '"chain": [{"s": 1, "question": "...", "answered": "yes, or what is missing"}], ' + '\n\n' + d
    if arm == 'pairs': return HEAD + '\n\nEight drafts he has gone over:\n\n' + pairs(k) + '\n\n---\n\nLook at what he changes and what he leaves alone. Then the new draft: which sentences does he change?\n\n' + OUT % '' + '\n\n' + d
    if arm == 'many': return HEAD + '\n\nDrafts he has gone over:\n\n' + pairs(k, 30, True) + '\n\n---\n\nLook at what he changes and what he leaves alone, and why. Then the new draft: which sentences does he change?\n\n' + OUT % '' + '\n\n' + d
    return HEAD + '\n\nHis rules:\n\n' + RULES + '\n\nEight drafts he has gone over:\n\n' + pairs(k) + '\n\n---\n\nLook at what he changes and what he leaves alone. For the new draft say in a few words for every sentence what he would think of it, then which ones he changes.\n\n' + OUT % '"thinks": [{"s": 1, "t": "..."}], ' + '\n\n' + d
if __name__ == '__main__' and sys.argv[1] == 'run':
    arm, mod, out = sys.argv[2:5]
    def one(k):
        for _ in range(3):
            try: t = c.ask(mod, prompt(arm, k)); return k, [int(re.sub(r'\D', '', str(v))) for v in re.findall(r'"?\d+"?', re.search(r'"change"\s*:\s*\[(.*?)\]', t, re.S)[1])], t
            except Exception as e: err = e
        return k, None, str(err)
    with cf.ThreadPoolExecutor(int(os.environ.get('TH', 10))) as e: R = {k: dict(change=v, raw=t) for k, v, t in e.map(one, P)}
    json.dump(R, open(out, 'w'), ensure_ascii=False); print(arm, mod, len(R), 'unread', sum(v['change'] is None for v in R.values()))
elif __name__ == '__main__':
    print(len(P), 'drafts', sum(len(p['s']) for p in P.values()), 'sentences, he changed', sum(sum(p['y']) for p in P.values()))
    for f in sys.argv[2:]:
        R = json.load(open(f)); a = []; b = []; m = []; h = f1 = 0; tp = n = pos = 0
        for k, p in P.items():
            v = R.get(k, {}).get('change')
            if v is None: continue
            v = [i for i in dict.fromkeys(v) if 0 < i <= len(p['y'])]; y = p['y']; q = sum(y); rank = {i: -j for j, i in enumerate(v)}; sc = [rank.get(i, -99) for i in range(1, len(y) + 1)]
            pr = [(x > z) + .5 * (x == z) for x, yy in zip(sc, y) if yy for z, zz in zip(sc, y) if not zz]; a.append(st.mean(pr)); tp += sum(y[i - 1] for i in v); n += len(v); pos += q
            top = v[:q]; b.append(sum(y[i - 1] for i in top) / q); m.append(q / len(y))
        print('%-28s drafts %d  AUC %.2f (0.50 is guessing)  of the ones marked he changed %.0f%%, of the ones he changed marked %.0f%%  marks %d  top ones right %.0f%% (guessing %.0f%%)' % (f.split('/')[-1], len(a), st.mean(a), 100 * tp / max(1, n), 100 * tp / pos, n, 100 * st.mean(b), 100 * st.mean(m)))
