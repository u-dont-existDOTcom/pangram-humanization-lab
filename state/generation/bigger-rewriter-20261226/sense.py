# reads the AI versions that kept the facts the way a reader would: is this an article a language model could have handed in? (Claude Haiku by command line; it only says yes or no)
import concurrent.futures as cf, json, os, re, sys, time
import ccheck as c
D = '/mnt/hdd/home/joel/claude-train/run3b/out/direct/'; MX = int(sys.argv[1]); F = D + 'sense-all-flow.json'; S = json.load(open(F)) if os.path.exists(F) else {}
J = json.load(open(D + 'j-all-flow.json')); X = [x for x in map(json.loads, open(D + 'all-flow.jsonl')) if x['id'] in J and not J[x['id']]['missing'] and sum(len(v) for v in J[x['id']].values()) <= MX and x['id'] not in S]
P = """Below are {n} texts, each meant to be an ordinary article written by a language model. Repetition, blandness and general sentences are fine. Judge only whether each text hangs together: "no" if a story's events come in a scrambled order, if it says things as if they had been introduced but they come later, if the speaker changes (I, you, we) without sense, if steps come in an order that can't work, or if parts are garbled or cut off. Otherwise "yes". Reply with JSON only: {{"1":"yes","2":"no",...}}
"""
def one(B):
    for _ in range(3):
        try:
            j = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', P.format(n=len(B)) + ''.join('\n=== TEXT %d ===\n%s\n' % (i + 1, x['ai']) for i, x in enumerate(B))), re.S).group(0)); return {x['id']: str(j.get(str(i + 1), 'no')).lower() for i, x in enumerate(B)}
        except Exception as e: print('again', str(e)[:80], flush=True); time.sleep(5)
    return {}
with cf.ThreadPoolExecutor(20) as ex: [S.update(r) for r in ex.map(one, [X[i:i + 4] for i in range(0, len(X), 4)])]
json.dump(S, open(F, 'w')); print('SENSE read', len(S), 'yes', sum(v == 'yes' for v in S.values()), 'plan use worth %.2f' % sum(u[2] or 0 for u in c.USE), flush=True)
