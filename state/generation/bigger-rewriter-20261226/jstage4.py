# claims different and broken places of the first four tries, Claude Haiku by command line
import json, sys; import ccheck as c
for f, s in (('d14-gh', 'job4/t-gh.json'), ('d14-top1', 't-ed.json')):
    O = json.load(open(f + '.json')); S = json.load(open(s)); P = {'%s|%s#%d' % (f, k, i): (S[k], x['t']) for k, v in O.items() for i, x in enumerate(v) if x['t'].strip()}
    R = c.many('claude-haiku-4-5' if 0 else 'claude-haiku-5-5', P, 8, 8); json.dump(R, open(f + '-scores.json', 'w')); print(f, len(R), 'of', len(P), flush=True)
