# the claim check through the claude or codex command line on this laptop (signed in with Joel's own plans, no API key), several pairs in one call.
#   python3 ccheck.py cal claude-haiku-5-5|codex:MODEL [PAIRS PER CALL] [CALLS AT ONCE]     the 183 passages of job/cal.json against Sonnet
import concurrent.futures as cf, json, os, re, subprocess, sys, tempfile, time
H = '/home/joel/claude-work/hip-test/'; D = tempfile.mkdtemp(prefix='cc-', dir=H + 'cli'); USE = []
RULE = """Below are {n} pairs of texts, A and B. Treat every pair by itself. Compare A and B claim by claim. B is meant to say what A says in other words. A claim is any fact, number, name, date, condition, reason, opinion, advice or degree of certainty. Wording, order, tone and style don't matter. If A makes the same point more than once and B makes it once, nothing is missing. An invented speaker or experience ("as an electrician myself"), a made-up example or an answer to a question nobody asked counts as added.
Then read B by itself and list its broken places: sentences that are ungrammatical, garbled or cut off, words that don't exist, statements that make no sense, and spelling mistakes. Plain, casual or loose wording is not broken.
Reply with JSON only, one entry for every pair, no pair left out: {{"1":{{"missing":[claims in A that B lacks],"added":[claims in B that A lacks],"changed":[claims both have but that say something different],"broken":[short quotes]}},"2":...}}. Short lines; empty lists where there is nothing.
"""
def ask(model, p):
    env = {k: v for k, v in os.environ.items() if 'API_KEY' not in k and 'KEY_FILE' not in k}
    if model.startswith('codex:'):
        out = tempfile.mktemp(dir=D); r = subprocess.run(['codex', 'exec', '-m', model[6:], '-c', 'model_reasoning_effort="low"', '--skip-git-repo-check', '--sandbox', 'read-only', '--ephemeral', '-o', out, '-'], input=p, capture_output=True, text=True, timeout=int(os.environ.get('CODEX_WAIT', 200)), cwd=D, env=env); m = re.search(r'tokens used\s*([\d,]+)', r.stdout + r.stderr); USE.append((int(m.group(1).replace(',', '')) if m else 0, 0, 0)); return open(out).read() if os.path.exists(out) else r.stderr[-300:]
    r = subprocess.run(['claude', '-p', '--model', model, '--tools', '', '--system-prompt', 'You compare texts and answer in JSON.', '--setting-sources', '', '--strict-mcp-config', '--no-session-persistence', '--output-format', 'json'] + (['--effort', os.environ['EFFORT']] if os.environ.get('EFFORT') else []), input=p, capture_output=True, text=True, timeout=600, cwd=D, env=env)
    o = json.loads(r.stdout); u = o.get('usage') or {}; USE.append((u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0) + u.get('cache_read_input_tokens', 0), u.get('output_tokens', 0), o.get('total_cost_usd') or 0)); return o.get('result') or ''
def batch(model, L):   # L: [(key, a, b)] -> {key: [claims different, broken places]}
    p = RULE.format(n=len(L)) + ''.join('\n=== PAIR %d ===\nA\n%s\n\nB\n%s\n' % (i + 1, a, b) for i, (_, a, b) in enumerate(L)); R = {}
    for _ in range(3):
        try:
            j = json.loads(re.search(r'\{.*\}', ask(model, p), re.S).group(0))
            for i, (k, _, _) in enumerate(L):
                x = j.get(str(i + 1))
                if x is not None: R[k] = [sum(len(x.get(z) or []) for z in ('missing', 'added', 'changed')), len(x.get('broken') or [])]
            if len(R) == len(L): return R
        except Exception as e: print('again:', str(e)[:200], flush=True); time.sleep(5)
    return R
def many(model, P, n=8, th=8):
    K = list(P); B = [[(k, *P[k]) for k in K[i:i + n]] for i in range(0, len(K), n)]; R = {}
    with cf.ThreadPoolExecutor(th) as ex: [R.update(r) for r in ex.map(lambda b: batch(model, b), B)]
    return R
if __name__ == '__main__':
    os.chdir(H + 'run3'); mod = sys.argv[2]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 8; th = int(sys.argv[4]) if len(sys.argv) > 4 else 8; P = json.load(open('job/cal.json')); t = time.time(); R = many(mod, P, n, th)
    f = '/mnt/hdd/home/joel/claude-train/run3/out/texts/'; json.dump({k: R.get(k) for k in P}, open(f + 'cal-cli-%s-%d.json' % (mod.replace(':', '-'), n), 'w')); S = json.load(open(f + 'cal-claude-sonnet-5-6.json')); K = [k for k in P if R.get(k) and S.get(k)]
    def rank(v): o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
    import statistics as st
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for q in range(i, j + 1): r[o[q]] = (i + j) / 2
            i = j + 1
        return r
    x, y = [R[k][0] for k in K], [S[k][0] for k in K]; g = {}; [g.setdefault(k.split('|', 1)[-1].split('#')[0], []).append(k) for k in K]; ok = tot = 0
    for L in g.values():
        for i in L:
            for j in L:
                if S[i][0] - S[j][0] >= 2: tot += 1; ok += (R[i][0] > R[j][0]) + .5 * (R[i][0] == R[j][0])
    print(mod, n, 'a call, judged', len(K), 'of', len(P), 'in %.0f s' % (time.time() - t), 'rank agreement %.2f' % st.correlation(rk(x), rk(y)), 'same choice %.0f%% of %d' % (100 * ok / max(1, tot), tot), 'mean %.1f vs %.1f' % (st.mean(x), st.mean(y)), 'calls', len(USE), 'tokens in, out', sum(u[0] for u in USE), sum(u[1] for u in USE), 'worth $%.2f' % sum(u[2] for u in USE))
