# the twelve new drafts taken apart with the same words as before, by Claude Sonnet on the plan (test inputs only).   python3 notes64.py
import json, sys, concurrent.futures as cf
sys.path.insert(0, 'job12'); from notes7 import P, parse
import ccheck as c
L = [json.loads(l) for l in open('job61/fresh60.jsonl')]
def one(x):
    for _ in range(3):
        q, N = parse(c.ask('claude-sonnet-5-6', P % x['text']))
        if q and len(N) > 10: return dict(id=x['id'], request=q, notes=N)
with cf.ThreadPoolExecutor(6) as ex: R = list(ex.map(one, L))
open('notes64.jsonl', 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); [print(r['id'], len(r['notes']), r['request']) for r in R]
