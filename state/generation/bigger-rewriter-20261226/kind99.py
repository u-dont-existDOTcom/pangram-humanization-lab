# what kind of paragraph does Pangram mark? Every paragraph of 60 first writings (113, 115, 117) labelled by Haiku, with a few plain counts.   python3 kind99.py
import base64, zlib, json, re, collections, statistics as st, concurrent.futures as cf
import ccheck as cc
s = zlib.decompress(base64.b64decode(open('win97.b64').read().strip())).decode().replace('\n', ''); W, i = json.JSONDecoder().raw_decode(s); W2 = json.loads(s[i:]); W = {'113': W2['113'], '115': W2['115'], '117': json.load(open('win117.json'))} if '113' in W2 else {'113': W['113'], '115': W['115'], '117': json.load(open('win117.json'))}
w = lambda t: len(t.split()); par = lambda t: [x.strip() for x in re.split(r'\n\s*\n', t.strip()) if x.strip()]
P = """Below are the numbered paragraphs of an article. Give each paragraph one letter for what it mostly does:
T tells the reader what to do (tips, steps, advice, warnings)
E explains how or why something is so
A argues or gives an opinion, weighs sides
S tells a story, a scene, history, what somebody did
R gives reference facts to look up (prices, places, options, features, lists)
H heading or a line of a list
Reply with JSON only: {"1": "T", "2": "E", ...}, every paragraph.

%s"""
def one(j):
    n, k, t = j; X = par(t)
    for _ in range(3):
        try: r = json.loads(re.search(r'\{.*\}', cc.ask('claude-haiku-5-5', P % '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(X, 1))), re.S).group(0)); return n, k, X, [r.get(str(i), '?') for i in range(1, len(X) + 1)]
        except Exception: pass
    return n, k, X, ['?'] * len(X)
J = [(n, k, x['text']) for n in W for k, x in json.load(open('checks%s.json' % n)).items()]
with cf.ThreadPoolExecutor(8) as ex: Z = list(ex.map(one, J))
rows = []
for n, k, X, L in Z:
    d = k.split('#')[0].split('|')[2]; t = [x for a, b, x in J if a == n and b == k][0]; lab = []; p = 0; at = 0
    for q in W[n][d].split(): m = re.match(r'(\d+)([HA])', q); lab.append((p, int(m[1]), m[2])); p = int(m[1])
    N = w(t); pos = 0
    for x, l in zip(X, L):
        a = t.find(x, at); at = a + len(x); c = sum(max(0, min(e, at) - max(b, a)) for b, e, z in lab if z == 'A') / max(1, len(x)); S = [y for y in re.split(r'(?<=[.!?])\s+', x) if y]; rows.append(dict(set=n, d=d, kind=l, ai=c, words=w(x), place=pos / N, you=len(re.findall(r"\byou(r|'re|’re|'ll|’ll)?\b", x, re.I)) / w(x) * 100, fig=len(re.findall(r'\d+|(?<![.!?] )(?<!^)\b[A-Z][a-z]+', x)) / w(x) * 100, sent=w(x) / len(S))); pos += w(x)
json.dump(rows, open('kind99.json', 'w'))
def tab(name, key, sel=lambda r: True):
    g = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        if sel(r): v = key(r); g[v][0] += r['ai'] * r['words']; g[v][1] += r['words']
    print(name, {k: '%.0f%% of %d' % (100 * a / b, b) for k, (a, b) in sorted(g.items()) if b > 200})
tab('kind', lambda r: r['kind']); [tab('kind, set ' + n, lambda r: r['kind'], lambda r: r['set'] == n) for n in W]
for z in 'TEASR': tab('fifth of the text, kind ' + z, lambda r: int(min(.99, r['place']) * 5), lambda r: r['kind'] == z)
tab('"you" per 100 words', lambda r: min(6, int(r['you']))); tab('figures and names per 100 words', lambda r: min(8, int(r['fig'] // 2 * 2))); tab('words a sentence', lambda r: min(35, int(r['sent'] // 5 * 5)))
tab('share of T by set and fifth', lambda r: int(min(.99, r['place']) * 5)); g = collections.defaultdict(lambda: collections.Counter())
for r in rows: g[int(min(.99, r['place']) * 5)][r['kind']] += r['words']
print({k: {a: '%.0f%%' % (100 * b / sum(v.values())) for a, b in v.most_common(6)} for k, v in sorted(g.items())})
D = collections.defaultdict(lambda: [0, 0, 0])
for r in rows: D[r['d']][0] += r['ai'] * r['words']; D[r['d']][1] += r['words']; D[r['d']][2] += r['words'] * (r['kind'] == 'T')
print(sorted((round(100 * a / b), d, 'tips %.0f%%' % (100 * c / b)) for d, (a, b, c) in D.items()))
