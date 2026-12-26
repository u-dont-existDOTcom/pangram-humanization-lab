# does the rewrite stay the same kind of text (an article stays an article)? read by Claude Haiku.   CLAUDE_KEY_FILE=... python3 voice.py VERSION...
import concurrent.futures as cf, json, os, re, sys
os.chdir('/home/joel/claude-work/hip-test/run3'); sys.path.insert(0, os.getcwd()); import judges as j
Q = """A is a passage from someone's finished text. B is a rewrite of it, meant to say the same in other words. Suppose the author of A wants to publish or hand in B in A's place.
1) kind: is B still the same kind of text as A, in a voice that fits the same place (an article stays an article, a report stays a report)? "same" = yes; "looser" = a bit more casual, but still fine there; "other" = it now reads like something else, such as a forum post, a chat message or a personal reply.
2) usable: would the author use B with at most one or two small corrections? true or false.
3) why: if not "same" or not usable, the main reason in at most ten words.
Reply with JSON only: {{"kind":"same|looser|other","usable":true|false,"why":"..."}}

A
{a}

B
{b}"""
P = {}; S = json.load(open('job/tests-pass.json')); T2 = '/mnt/hdd/home/joel/claude-train/run2/out/many/'; T3 = '/mnt/hdd/home/joel/claude-train/run3/out/texts/'
C = json.load(open('voice-texts.json')) if os.path.exists('voice-texts.json') else {}
for v in sys.argv[1:]:
    f = [x for x in (T2 + 'pass-%s.json' % v, T3 + 'pass-%s.json' % v) if os.path.exists(x)][0]; D = json.load(open(f)); w = lambda s: len(s.split())
    for k in S:
        ok = [i for i, x in enumerate(D[k]) if x['ended'] and .7 <= w(x['t']) / w(S[k]) <= 1.4 and w(x['t']) >= 50] or [0]; P['%s|%s#%d' % (v, k, ok[0])] = (S[k], D[k][ok[0]]['t'])
def one(k):
    for _ in range(3):
        try: return k, json.loads(re.search(r'\{.*\}', j.ask('claude-haiku-5-5', Q.format(a=P[k][0], b=P[k][1])), re.S).group(0))
        except Exception as e: x = str(e)[:150]
    return k, dict(error=x)
with cf.ThreadPoolExecutor(16) as ex: R = dict(ex.map(one, P))
o = json.load(open('voice.json')) if os.path.exists('voice.json') else {}; o.update(R); json.dump(o, open('voice.json', 'w'), indent=0); print(j.U)
for v in sys.argv[1:]:
    L = [r for k, r in R.items() if k.startswith(v + '|')]; print(v, len(L), {z: sum(r.get('kind') == z for r in L) for z in ('same', 'looser', 'other')}, 'usable', sum(r.get('usable') is True for r in L), 'errors', sum('error' in r for r in L))
