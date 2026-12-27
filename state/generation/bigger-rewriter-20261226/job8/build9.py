# prompts for the tries of the next round: models' notes on subjects that neither the writer's test nor the detectors have seen
import json, random
from build8h import head
JL = lambda f: [json.loads(l) for l in open(f)]; Q = {}; SET = [('none', 'none')] * 3 + [('some', 'none')] + [('some', 'some')] * 2 + [('many', 'some')] * 4
for x in JL('notes9.jsonl'):
    g = random.Random(x['id'] + '9'); ex, co = g.choice(SET); Q['%s|%s|%s' % (ex, co, x['id'][2:])] = head(x['request'], [s for _, s in x['notes']], ex, co, min(1000, x['words']) * (1 if ex == 'none' else 1.1 if ex == 'some' else 1.2))
json.dump(Q, open('gen9.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), flush=True)
