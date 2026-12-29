# finer notes put together, so that a draft has about one note for 18 of its words, as the earlier drafts had; no fact goes.   python3 coarse65.py
import json, concurrent.futures as cf
import prep24 as p
F = json.load(open('fresh60.json')); L = [json.loads(l) for l in open('notes64.jsonl')]
P = """Below are notes taken from a text, in its order. They are too fine. Put together what belongs together (a claim with its reason, a step with its figure, examples of the same thing in one line), so that about %d notes are left. Keep every figure, name, condition, limit, warning and reason; keep the degree of certainty. Telegram style, key words, 5 to 22 words a line, the same order. Reply with a JSON list of strings only.

%s"""
def one(x):
    n = round(len(F[x['id']]['text'].split()) / 18)
    for _ in range(3):
        R = p.js(P % (n, p.num([t for _, t in x['notes']]))); R = [str(r) for r in R] if isinstance(R, list) else []
        if .7 * n < len(R) < 1.25 * n: break
    return dict(id=x['id'], request=x['request'], notes=[['point', r] for r in R], fine=len(x['notes']))
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(6) as ex: R = list(ex.map(one, L))
    open('notes65.jsonl', 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); [print(r['id'], r['fine'], '->', len(r['notes']), [t for _, t in r['notes']][5:8]) for r in R]
