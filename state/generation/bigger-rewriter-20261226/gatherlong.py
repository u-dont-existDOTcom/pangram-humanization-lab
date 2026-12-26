# people's texts from the openly licensed part of Common Crawl (Common Pile, cccc_filtered: CC BY, CC BY-SA, CC0, public domain; every page has its address and date), before 30 November 2022.
#   python gather.py OUTDIR FIRST LAST STEP        shards; running prose of 900 to 2,000 words only; each domain gets at most CAP texts a shard
import collections, gzip, hashlib, json, multiprocessing as mp, os, random, re, subprocess as sp, sys
from urllib.parse import urlparse
U = 'https://huggingface.co/datasets/common-pile/cccc_filtered/resolve/main/dolma-cccc-filtered-%04d.json.gz'; CAP = 400
SW = set('the of and to a in is it that for on with as are this be was have not you i we but they at or from'.split())
NAV = re.compile(r'jump to:|from wikipedia|retrieved from|\bposted by\b|reply|permalink|comments? \(|leave a comment|sign in|log ?in|register|subscribe|cookies|all rights reserved|javascript|share this|read more|click here|previous post|next post|\btweet\b|edit\]|isbn|doi:|et al\.|abstract\b|references$|tell me more|question and answer site|©|\d+ views|rss|copyright', re.I)
BAD = re.compile(r'wiki(?!voyage|how)|answers\.onstartups|stackexchange|stackoverflow|listarchives|mail-archive|ccsenet|plos|biomedcentral|hindawi|mdpi|frontiersin|arxiv|perseus|gutenberg|bible|genius|lyrics|patent|law\.|court|proceedings|openwetware|scielo|researchgate|doaj|journals?\.|journal/|/forum|forum\.|/node/\d+/talk|user:|talk:', re.I)
def tidy(t):
    P = [re.sub(r'\s+', ' ', p).strip() for p in t.split('\n')]; P = [p for p in P if p]; out = []
    while P and (len(P[0].split()) < 25 or NAV.search(P[0])): P.pop(0)              # headline and menus in front
    while P and (len(P[-1].split()) < 20 or NAV.search(P[-1])): P.pop()            # and behind
    return P
def good(t):
    P = tidy(t); n = sum(len(p.split()) for p in P)
    if not 900 < n <= 2000 or not 5 <= len(P) <= 60: return None
    long = [p for p in P if len(p.split()) >= 25 and p[-1:] in '.!?"\u201d)']
    if sum(len(p.split()) for p in long) < .85 * n or sum(bool(NAV.search(p)) for p in P) > 0: return None
    s = '\n\n'.join(P); w = re.findall(r"[a-z']+", s.lower())
    if sum(x in SW for x in w) / max(1, len(w)) < .27 or len(re.findall(r'[|<>{}\\_=•►]', s)) > 2 or len(re.findall(r'\d', s)) > .03 * len(s) or len(re.findall(r"[A-Z]{4,}", s)) > 14 or s.count('http') > 0: return None
    if len(re.findall(r'[.!?]["\u201d)]?\s', s)) < n / 45: return None
    return s
def shard(k):
    f = 's%04d.gz' % k; g = random.Random(k); dom = collections.defaultdict(list); n = 0; d0 = d1 = None
    if sp.run(['curl', '-sfL', '--retry', '3', '-o', f, U % k]).returncode: return k, 0, 0, 'no file'
    for l in gzip.open(f, 'rt'):
        n += 1; r = json.loads(l); c = r.get('created') or '9'; d0 = min(d0 or c, c); d1 = max(d1 or '', c)
        if c >= '2022-11-30': continue
        m = r.get('metadata'); u = re.search(r"'url': ['\"]([^'\"]+)", m).group(1) if isinstance(m, str) and "'url'" in m else (m or {}).get('url', '') if isinstance(m, dict) else ''
        if not u or BAD.search(u): continue
        s = good(r['text'])
        if s: dom[urlparse('//' + u.split('://')[-1]).netloc].append(dict(id='cc-' + hashlib.sha1(u.encode()).hexdigest()[:14], human=s, url=u, date=c[:10], licence=str((m.get('license') if isinstance(m, dict) else (re.search(r"'license': ['\"]([^'\"]+)", m) or [None, ''])[1]) or '')))
    os.remove(f); L = [x for v in dom.values() for x in g.sample(v, min(CAP, len(v)))]
    open(OUT + '/c%04d.jsonl' % k, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in L)); return k, n, len(L), d0[:10] + ' to ' + d1[:10], sorted(((len(v), q) for q, v in dom.items()), reverse=True)[:12]
if __name__ == '__main__':
    OUT, a, b, st = sys.argv[1], *map(int, sys.argv[2:5]); os.makedirs(OUT, exist_ok=True)
    with mp.Pool(min(14, os.cpu_count() or 4)) as p:
        for r in p.imap_unordered(shard, range(a, b, st)): print(*r, flush=True)
    print('GATHERED', flush=True)
