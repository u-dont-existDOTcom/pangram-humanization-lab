# people's advice and how-to texts from the openly licensed part of Common Crawl (Common Pile, cccc_filtered: CC BY, CC BY-SA, CC0, public domain), before 30 November 2022.
# The first gathering threw out texts with short paragraphs, headings and lists, and so nearly all advice: 8% of the training texts were advice, more than half of what users ask for is.
#   python gather100.py OUT.jsonl FIRST LAST STEP
import collections, gzip, hashlib, json, multiprocessing as mp, os, random, re, subprocess as sp, sys
from urllib.parse import urlparse
U = 'https://huggingface.co/datasets/common-pile/cccc_filtered/resolve/main/dolma-cccc-filtered-%04d.json.gz'; CAP = 25
SW = set('the of and to a in is it that for on with as are this be was have not you i we but they at or from your if can so'.split())
NAV = re.compile(r'jump to:|from wikipedia|retrieved from|\bposted (by|on|in)\b|permalink|comments? \(|\d+ comments?|leave a (comment|reply)|sign in|log ?in|subscribe|cookies|all rights reserved|javascript|share (this|on)|read more|click here|previous post|next post|\btweet\b|edit\]|isbn|doi:|et al\.|^abstract\b|references$|©|\d+ views|\brss\b|copyright|creative commons|filed under|^tags?:|^categor|written by|^by [A-Z]|related (posts|articles)|newsletter|follow us|^photo|image credit|^source:|privacy policy|add to cart', re.I)
BAD = re.compile(r'wiki(?!voyage)|wikihow|answers\.onstartups|stackexchange|stackoverflow|listarchives|mail-archive|ccsenet|plos|biomedcentral|hindawi|mdpi|frontiersin|arxiv|perseus|gutenberg|bible|genius|lyrics|patent|law\.|court|proceedings|scielo|researchgate|doaj|journals?\.|journal/|/forum|forum\.|/node/\d+/talk|user:|talk:|docs?\.|/docs?/|github|manual|sermon|scripture|openwetware|quotationsbook|quotes|developer\.|progesterone|pressrelease|ubuntu|mozilla', re.I)
DO = re.compile(r"^(?:(?:and|so|then|also|first|next|finally|instead|just|simply|please|always|never|now),?\s+)?(use|make|try|don['’]?t|do not|avoid|keep|check|take|add|put|start|look|ask|be|get|choose|find|remember|consider|think|give|let|set|write|read|go|do|stop|cut|cook|mix|place|turn|leave|wash|clean|buy|sell|save|plan|pack|bring|wear|walk|talk|listen|tell|show|learn|practice|practise|pick|call|visit|follow|work|create|build|organi[sz]e|include|limit|spend|eat|drink|sleep|stay|wait|watch|store|cover|remove|pour|stir|heat|soak|plant|water|test|measure|compare|send|offer|focus|allow|ensure|book|invest|pay|share|join|hold|open|close|apply|prepare|bear|know|see|run|treat|replace|have a|have your|have some)\b", re.I)
HOW = re.compile(r'how[-_ ]to|\btips?\b|\bguide\b|ways[-_ ]to|advice|things[-_ ]to|steps|checklist|mistakes|should[-_ ]you|what[-_ ]to|beginner|avoid|save[-_ ]money|recipe|prepar|planning|choos', re.I)
def good(t, u):
    P = [re.sub(r'\s+', ' ', p).strip() for p in t.split('\n')]; P = [p for p in P if p]; head = ' '.join(P[:2])
    while P and (NAV.search(P[0]) or len(P[0].split()) < 12): P.pop(0)
    while P and (NAV.search(P[-1]) or P[-1][-1:] not in '.!?"”)’'): P.pop()
    n = sum(len(p.split()) for p in P)
    if not 260 <= n <= 1700 or not 4 <= len(P) <= 80: return None
    if sum(bool(NAV.search(p)) for p in P) > 1: return None
    P = [p for p in P if not NAV.search(p)]; s = '\n\n'.join(P); w = re.findall(r"[a-z']+", s.lower())
    if sum(len(p.split()) for p in P if p[-1:] in '.!?"”):;') < .8 * n or sum(x in SW for x in w) / max(1, len(w)) < .25: return None
    if len(re.findall(r'[|<>{}\\_=►]', s)) > 2 or len(re.findall(r'\d', s)) > .035 * len(s) or len(re.findall(r'[A-Z]{4,}', s)) > 14 or s.count('http') > 0 or 'www.' in s: return None
    S = [x for x in re.split(r'(?<=[.!?])["”)]?\s+|\n+', s) if len(x.split()) > 2]; do = sum(bool(DO.match(x.strip('"“•-*0123456789.) '))) for x in S) / max(1, len(S)); you = len(re.findall(r"\byour?s?\b|\byou['’]", s, re.I)) / n * 100
    how = bool(HOW.search(u) or HOW.search(head))
    if not (do >= .16 and you >= 1 or do >= .09 and you >= 2 or how and do >= .07 and you >= .8): return None
    return s, round(do, 2), round(you, 1), how
def shard(k):
    f = 's%04d.gz' % k; g = random.Random(k); dom = collections.defaultdict(list); n = 0
    if not os.path.exists(f) and sp.run(['curl', '-sfL', '--retry', '3', '-o', f, U % k]).returncode: return k, 0, []
    for l in gzip.open(f, 'rt'):
        n += 1; r = json.loads(l); c = r.get('created') or '9'
        if c >= '2022-11-30': continue
        m = r.get('metadata'); u = re.search(r"'url': ['\"]([^'\"]+)", m).group(1) if isinstance(m, str) and "'url'" in m else (m or {}).get('url', '') if isinstance(m, dict) else ''
        if not u or BAD.search(u): continue
        q = good(r['text'], u)
        if q: dom[urlparse('//' + u.split('://')[-1]).netloc].append(dict(id='cc-' + hashlib.sha1(u.encode()).hexdigest()[:14], text=q[0], do=q[1], you=q[2], how=q[3], url=u, date=c[:10], licence=str((m.get('license') if isinstance(m, dict) else (re.search(r"'license': ['\"]([^'\"]+)", m) or [None, ''])[1]) or '')))
    if not os.environ.get('KEEP'): os.remove(f)
    return k, n, [x for v in dom.values() for x in g.sample(v, min(CAP, len(v)))]
if __name__ == '__main__':
    out, a, b, st = sys.argv[1], *map(int, sys.argv[2:5]); seen = set(); dom = collections.Counter(); N = 0
    if os.path.exists('notes13.jsonl'): seen = {json.loads(l)['id'] for l in open('notes13.jsonl')}
    with mp.Pool(min(14, os.cpu_count() or 4)) as p, open(out, 'w') as f:
        for k, n, L in p.imap_unordered(shard, range(a, b, st)):
            z = 0
            for x in L:
                h = hashlib.sha1(x['text'][:300].encode()).hexdigest(); d = urlparse('//' + x['url'].split('://')[-1]).netloc
                if x['id'] in seen or h in seen or dom[d] >= 80: continue
                seen |= {x['id'], h}; dom[d] += 1; f.write(json.dumps(x, ensure_ascii=False) + '\n'); z += 1
            N += z; print('SHARD', k, n, 'pages', z, 'kept,', N, 'in all', flush=True)
    print('GATHERED', N, 'from', len(dom), 'domains', dom.most_common(12), flush=True)
