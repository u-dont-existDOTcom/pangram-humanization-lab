# the backwards pairs, portion by portion: names and figures all there (by machine), then Claude Haiku's check (backcheck's question, 8 a call); kept: at most two hard things different, nothing wrong. Then the training file goes to the machine and the training starts by itself.
import concurrent.futures as cf, glob, json, os, re, subprocess as sp, sys, time
import ccheck as c; from runs import runs
import importlib.util; _a = sys.argv; sys.argv = ['x', 'm', 'back-in60.jsonl', 'o']; s_ = importlib.util.spec_from_file_location('b', 'back2.py'); b2 = importlib.util.module_from_spec(s_); s_.loader.exec_module(b2); sys.argv = _a
P = open('backcheck.py').read().split('P = """')[1].split('"""')[0]; T = '/mnt/hdd/home/joel/claude-train/run6/out/texts/'; w = lambda s: len(s.split()); R = {}; X = {}; log = lambda *a: print(time.strftime('%H:%M:%S', time.gmtime()), *a, flush=True)
def one(B):
    p = P.format(n=len(B)) + ''.join('\n=== PAIR %d ===\nA\n%s\n\nB\n%s\n' % (j + 1, x['human'], x['ai']) for j, x in enumerate(B))
    for _ in range(3):
        try: J = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0)); return {B[int(k) - 1]['id']: v for k, v in J.items()}
        except Exception as e: err = e; time.sleep(3)
    return {}
def there(x): M = b2.must(x['human']); a = x['ai'].lower(); return not M or sum(m.lower() in a for m in M) / len(M) >= .85
done = set(); end = time.time() + 45 * 60
while len(done) < 4 and time.time() < end:
    for i in ('00', '01', '02', '03'):
        f = T + 'bk-%s.jsonl' % i
        if i in done or not os.path.exists(f): continue
        try: L = [json.loads(l) for l in open(f)]
        except Exception: continue
        done.add(i); A = [x for x in L if there(x) and .6 < w(x['ai']) / w(x['human']) < 1.35 and runs(x['human'], x['ai']) < .3]; log('portion', i, len(L), 'names and figures there', len(A)); [X.__setitem__(x['id'], x) for x in A]
        with cf.ThreadPoolExecutor(22) as ex: [R.update(r) for r in ex.map(one, [A[j:j + 6] for j in range(0, len(A), 6)])]
        json.dump(R, open('back-checks.json', 'w'), ensure_ascii=False); n = lambda v, k: len(v.get(k) or []); G = [X[k] for k, v in R.items() if k in X and n(v, 'hard') <= 2 and not n(v, 'wrong')]
        open('trainb.jsonl', 'w').write(''.join(json.dumps(dict(id=x['id'], ai=x['ai'], human=x['human']), ensure_ascii=False) + '\n' for x in G)); log('checked', len(R), 'kept', len(G))
    time.sleep(10)
log('ALL CHECKED', len(done), 'portions')
