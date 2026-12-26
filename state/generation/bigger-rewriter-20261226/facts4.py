# two questions of Joel's: does the bigger rewriter keep more facts, above all in long texts? And do the training pairs themselves differ in facts?   python3 facts4.py MODEL
import concurrent.futures as cf, json, os, random, sys
os.chdir('/home/joel/claude-work/hip-test/run3'); sys.path.insert(0, os.getcwd()); import judges as j
mod = sys.argv[1]; J = lambda f: json.load(open(f)); T2 = '/mnt/hdd/home/joel/claude-train/run2/out/'; T3 = '/mnt/hdd/home/joel/claude-train/run3/out/texts/'; w = lambda s: len(s.split()); P = {}
S = J('job/tests-pass.json'); W = J('job/tests-nb.json')
for v, f in (('m20', T2 + 'many/pass-m20.json'), ('m47', T2 + 'many/pass-m47.json'), ('m14', T3 + 'pass-m14.json')):
    D = J(f); [P.setdefault('passage|%s|%s#%d' % (v, k, i), (S[k], D[k][i]['t'])) for k in S for i in range(1)]
for v, f in (('m20', T2 + 'texts/m20.json'), ('m47', T2 + 'many/m47.json'), ('m14', T3 + 'nb-m14.json')):
    D = J(f); [P.setdefault('whole|%s|%s#%d' % (v, k, i), (W[k], D[k][i]['t'])) for k in W if k in D for i in range(min(3, len(D[k])))]
g = random.Random(12); A = [json.loads(l) for l in open('job/train2.jsonl')]; old = {json.loads(l)['id'] for l in open('../run2/job/old.jsonl')}; N = [x for x in map(json.loads, open('notes-pairs.jsonl')) if x['differ'] <= 2]
for q, L in (('blogs, reworded', [x for x in A if x['id'] in old]), ('posts, written up', [x for x in A if x['id'] not in old]), ('from notes', N)):
    for x in g.sample(L, 60): P['pairs|%s|%s' % (q, x['id'])] = (x['ai'], x['human'])
err = []
def one(k):
    try: return k, j.check(mod, *P[k])
    except Exception as e: err.append(str(e)[:160]); return k, None
with cf.ThreadPoolExecutor(int(os.environ.get('TH', '16'))) as ex: R = dict(ex.map(one, P))
json.dump(R, open('facts4-%s.json' % mod, 'w')); G = {}
for k, v in R.items():
    if v: G.setdefault('|'.join(k.split('|')[:2]), []).append((v[0], v[1], w(P[k][0]), v[0] / w(P[k][0]) * 100))
print(mod, 'judged', sum(v is not None for v in R.values()), 'of', len(P), 'tokens', j.U.get(mod), err[:1])
for q, L in G.items(): print('%-28s n %3d words %4d | claims different %.1f, per 100 words %.2f, none or one %.0f%% | broken %.1f' % (q, len(L), sum(x[2] for x in L) / len(L), sum(x[0] for x in L) / len(L), sum(x[3] for x in L) / len(L), 100 * sum(x[0] <= 1 for x in L) / len(L), sum(x[1] for x in L) / len(L)))
