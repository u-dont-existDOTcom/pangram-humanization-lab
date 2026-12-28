# second round of repairs: the fresh drafts that read Human, and one repaired text per old draft with what the checker still finds
import json, re, collections
R = '../repo/state/generation/bigger-rewriter-20261226/'; H = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; J = lambda f: json.load(open(f)); note = lambda p: re.search(r'<notes>\n(.*?)\n</notes>', p, re.S)[1]
D = J(H + 'drafts-all.json'); F = J(H + 'fresh12-prompts.json'); G = J('job8/gen7ms.json'); S = J('t-n14b.json'); L = {}; [L.update(J(R + 'checks%s.json' % n)) for n in (58, 62, 63)]; A = J('addmiss-58.json'); A.update(J('addmiss-65.json')); O = {}
for q in ('F01#37', 'F06#18', 'F07#17', 'F08#32', 'F09#3#76', 'B003#46#57'):
    k = [k for k in L if k.endswith(q)][0]; d = re.search(r'F\d\d|B003', q)[0]; O[k] = dict(text=L[k]['text'], draft=D.get(d) or S['ms|nb|B003'], notes=note(F['v0|fresh|' + d] if d[0] == 'F' else G['ms|nb|B003']), lists=A[k])
B = J('/tmp/f28.json'); Z = J('still-28.json'); I = J('job12/mend-in13.json'); by = collections.defaultdict(list)
for k in B:
    o = k.split('mend', 1)[1].split('|', 1)[1]; x = I[o]; pr = ['contradicts: ' + str(z) for z in x['lists'].get('wrong') or []] + ['invented: ' + str(z) for z in x['lists'].get('facts added') or []]; a = Z[k].get('after') or {}
    left = [pr[int(q) - 1].split(': ', 1)[1] for q, v in a.items() if q != 'new' and v == 'still' and int(q) <= len(pr)] + [str(z) for z in a.get('new') or []]; by[re.sub('#.*', '', o).split('|')[-1]].append((len(left), k, o, left))
for d, c in by.items():
    n, k, o, left = min(c)
    if left: O['r2|' + k] = dict(text=B[k]['text'], draft=I[o]['draft'], notes=I[o]['notes'], lists={'wrong': left, 'facts added': [], 'missing': []})
json.dump(O, open('job12/mend-in14.json', 'w'), ensure_ascii=False); print(len(O), {d: min(c)[0] for d, c in by.items()}); print(O[[k for k in O if 'N1#27' in k][0]]['lists'])
P = J(R + 'checks66.json'); [P.pop(k) for k in list(P) if '1893' in k]; json.dump(P, open(R + 'checks66.json', 'w'), ensure_ascii=False, indent=0); print(len(P))
