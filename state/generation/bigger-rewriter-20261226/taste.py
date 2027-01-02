# can a model tell Joel's edit from the version he edited?   python3 taste.py PAIRS.json OUT.json
# three questions: alone ("is this good enough?"), alone but told that the author turned it down, and both side by side in both orders
import json, random, re, sys, collections, concurrent.futures as cf
import ccheck as cc
P = json.load(open(sys.argv[1])); OUT = sys.argv[2]; M = ['codex:gpt-6.2-sol', 'claude-opus-5-5', 'claude-sonnet-5-6']
A = """You are the editor of a publication for general readers. Below is a passage somebody wants to publish. Is the writing good enough to go out exactly as it is?
Reply with JSON only: {"publish": true or false}

PASSAGE
%s"""
B = """You are an editor. Below are two versions of the same passage. Which one is the better piece of writing for a general reader: easier to follow, each sentence there for a reason and leading to the next, nothing that only sounds good?
Reply with JSON only: {"better": 1 or 2}

VERSION 1
%s

VERSION 2
%s"""
def one(j):
    kind, n, m, q = j
    for _ in range(3):
        try: return j[:3], json.loads(re.search(r'\{.*?\}', cc.ask(m, q), re.S)[0])
        except Exception as e: err = repr(e)[:80]
    return j[:3], None
J = []
for n, (b, h) in P.items():
    for m in M:
        J += [('alone before', n, m, A % b), ('alone his', n, m, A % h), ('pair his 2', n, m, B % (b, h)), ('pair his 1', n, m, B % (h, b))]
random.Random(1).shuffle(J)
with cf.ThreadPoolExecutor(12) as ex: R = list(ex.map(one, J))
json.dump([[*k, v] for k, v in R], open(OUT, 'w')); G = collections.defaultdict(list)
for (kind, n, m), v in R:
    if not v: G[m, 'no answer'].append(1); continue
    if kind.startswith('alone'): G[m, kind + ': publish'].append(bool(v.get('publish')))
    else: G[m, 'picks his'].append(str(v.get('better')) == kind[-1])
for k in sorted(G): print(k[0], '|', k[1], '%d of %d' % (sum(G[k]), len(G[k])))
