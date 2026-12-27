# could a customer use the text as it is? Claude Sonnet by command line, one text at a time, without knowing who wrote it
import concurrent.futures as cf, json, re
import ccheck as c
F = '../repo/state/generation/bigger-rewriter-20261226/'; T = {}
for f in ('checks26', 'checks27', 'checks30'): T.update({k: v['text'] for k, v in json.load(open(F + f + '.json')).items()})
P = """You run a magazine for ordinary readers. Below is a text a freelancer handed in. Casual wording is welcome. Answer: "ready" (you'd print it after fixing at most two small slips), "work" (needs an editor for some sentences) or "no" (hard to follow, garbled, or sloppy like a hasty forum post). Name the worst sentence. Reply with JSON only: {"verdict":"...","worst":"..."}

"""
def one(k):
    for _ in range(3):
        try: return k, json.loads(re.search(r'\{.*\}', c.ask('claude-sonnet-5-6', P + T[k]), re.S).group(0))['verdict']
        except Exception: pass
    return k, None
with cf.ThreadPoolExecutor(16) as ex: R = dict(ex.map(one, T))
json.dump(R, open('ready.json', 'w'), indent=0)
for n in ('ed47', 'd14-ed', 'j47-ed'): X = [v for k, v in R.items() if k.startswith(n + '|')]; print(n, {q: X.count(q) for q in ('ready', 'work', 'no', None)}, {k.split('|')[2]: v for k, v in R.items() if k.startswith(n + '|')})
