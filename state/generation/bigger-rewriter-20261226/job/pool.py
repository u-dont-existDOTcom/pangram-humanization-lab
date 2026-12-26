# all gathered shards together: each text once, each domain at most CAP, news agencies, press releases and encyclopedias out.   python pool.py DIR OUT.jsonl CAP
import collections, glob, json, random, re, sys
from urllib.parse import urlparse
D, out, cap = sys.argv[1], sys.argv[2], int(sys.argv[3]); g = random.Random(5); V = collections.defaultdict(list); seen = set(); n = 0
NO = re.compile(r'tasnim|ifpnews|fides\.org|dvidshub|pressrelease|panarmenian|kiddle|infogalactic|quotationsbook|omicsonline|sbnation|museumvictoria|indiaenvironment|citizen-news|encyclop|dictionary|\.mil$|statement|prnewswire|telecomasia|xinhua|sputnik|catholic|church|bible|quran|islam|sermon|abs\.gov|ccmit|citizendium|rationalwiki|conservapedia|metapedia', re.I)
for f in sorted(glob.glob(D + '/c*.jsonl')):
    for l in open(f):
        r = json.loads(l); n += 1; q = urlparse('//' + r['url'].split('://')[-1]).netloc.lower().removeprefix('www.'); k = r['human'][:120]
        if NO.search(q) or r['id'] in seen or k in seen: continue
        seen |= {r['id'], k}; V[q].append(r)
L = [x for v in V.values() for x in g.sample(v, min(cap, len(v)))]; g.shuffle(L); open(out, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in L))
print(n, 'gathered', len(seen) // 2, 'different', len(V), 'domains', len(L), 'kept', sum(len(x['human'].split()) for x in L) / len(L)); print(sorted(((len(v), q) for q, v in V.items()), reverse=True)[:70])
