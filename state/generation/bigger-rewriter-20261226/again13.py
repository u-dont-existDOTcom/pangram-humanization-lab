# repaired texts that no longer read Human: only the changes standing in marked stretches are taken back or put in other words (from the other tries); the rest stays.
#   python3 again13.py READ.json OUT.json      READ: {key of the picked repair: "END H|A conf z ..." as the page gave it}
import json, re, sys, hashlib, difflib
sys.path.insert(0, 'job12'); from mend13 import apply, split
H = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; M = json.load(open(H + 'mend13.json')); I = json.load(open('job12/mend-in13.json')); R = json.load(open(sys.argv[1])); P13 = json.load(open('/tmp/m13.json')); P = {}
near = lambda a, b: difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False).ratio()
def edits(log): return [dict(s=e['s'], new=e['new'], why=e['why']) if e['kind'] != 'put in' else dict(after=e['after'], new=e['new'], why=e['why']) for e in log]
for k, win in R.items():
    x = P13[k]; r = k.split('|', 1)[1]; t = x['text']; W = []; p = 0
    for s in win.split(): m = re.match(r'(\d+)([HA])', s); W.append((p, int(m[1]), m[2])); p = int(m[1])
    ai = lambda a, b: any(l == 'A' and a < e and b > s for s, e, l in W); keep = []; back = other = 0
    alt = {}   # the same sentence in the other tries
    for q, y in M.items():
        if q.split('|', 1)[1].rsplit('~', 1)[0] == r:
            for e in y['log']:
                if e['kind'] != 'put in': alt.setdefault(e['s'], set()).add(e['new'])
    for e in x['log']:
        i = t.find(e['new']) if e['new'] else -1
        if e['kind'] == 'cut' or i < 0 or not ai(i, i + len(e['new'])): keep.append(e); continue
        if e['kind'] == 'put in': back += 1; continue
        a = [n for n in alt[e['s']] if n != e['new']]; b = max(a, key=lambda n: near(e['old'], n) if n else .5) if a else None
        if b is None: back += 1; continue
        other += 1; keep.append(dict(e, new=b, why=e['why'] + ' (other wording)', kind='changed' if b else 'cut'))
    n, log = apply(I[r]['text'], edits(keep)); P['again|' + k] = dict(text=n, sha256=hashlib.sha256(n.encode()).hexdigest(), log=log); print('%-54s changes %d -> %d: %d taken back, %d in other words; words %d' % (k, len(x['log']), len(log), back, other, len(n.split())))
print(len(P), sum(len(x['text'].split()) for x in P.values())); json.dump(P, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
