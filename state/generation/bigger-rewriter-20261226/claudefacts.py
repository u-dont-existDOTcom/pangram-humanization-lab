# the strict claim check of passfacts.py, same words, judged by Claude (Sonnet 5.6, low effort, on Joel's own Claude plan, no paid key) instead of GPT-6 Luna. Joel, 26 December 2026: "Use gemini or Claude instead of gpt then for judging".
#   python3 claudefacts.py CHECKS.json OUT.json [THREADS]     goes on where it stopped; numbers from this judge are only comparable with numbers from this judge
import concurrent.futures as cf, json, os, re, subprocess as sp, sys, tempfile, threading
MODEL = 'claude-sonnet-5-6'; CWD = tempfile.mkdtemp(); KEYS = ('missing', 'added', 'changed', 'broken'); L = threading.Lock(); stop = []
class Limit(Exception): pass
def ask(prompt):
    e = {k: v for k, v in os.environ.items() if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN')}   # the plan, never a paid key
    p = sp.run(['claude', '-p', '--model', MODEL, '--effort', 'low', '--tools', '', '--strict-mcp-config', '--safe-mode', '--no-session-persistence', '--disable-slash-commands', '--output-format', 'json', '--system-prompt', 'You compare texts strictly and reply with JSON only.'], input=prompt, capture_output=True, text=True, timeout=240, cwd=CWD, env=e)
    j = json.loads(p.stdout)
    if j.get('is_error'):
        if re.search(r'limit|credit|quota', str(j.get('result')), re.I): raise Limit(str(j.get('result'))[:200])
        raise RuntimeError(str(j.get('result'))[:200])
    r = json.loads(re.search(r'\{.*\}', j['result'], re.S).group(0)); assert all(isinstance(r.get(k), list) for k in KEYS); return r
def main(inp, out, th=4):
    src = open('/home/joel/claude-work/hip-test/run2/drive.py').read(); CHECK = re.search(r'CHECK = """(.*?)"""', src, re.S).group(1)
    S = json.load(open('/home/joel/claude-work/hip-test/run2/job/tests-pass.json')); C = json.load(open(inp)); R = json.load(open(out)) if os.path.exists(out) else {}
    def one(q):
        for _ in range(3):
            if stop: return
            try: r = ask(CHECK.format(a=S[q.split('|')[1].split('#')[0]], b=C[q]['text']))
            except Limit as x: stop.append(str(x)); return
            except Exception as x: print(q, 'again:', repr(x)[:160], flush=True); continue
            with L: R[q] = r; json.dump(R, open(out + '.tmp', 'w'), ensure_ascii=False, indent=1); os.replace(out + '.tmp', out)
            return
    with cf.ThreadPoolExecutor(th) as ex: list(ex.map(one, [q for q in C if q not in R]))
    if stop: print('stopped at a usage limit:', stop[0])
    A = {}
    for q, r in R.items(): A.setdefault(q.split('|')[0], []).append([len(r[k]) for k in KEYS])
    for a, X in A.items(): print(a, len(X), 'missing %.1f added %.1f changed %.1f' % tuple(sum(x[i] for x in X) / len(X) for i in range(3)), '= %.1f' % (sum(sum(x[:3]) for x in X) / len(X)), 'broken %.1f' % (sum(x[3] for x in X) / len(X)), 'with none or one: %d' % sum(sum(x[:3]) <= 1 for x in X))
    print('END', len(R), 'of', len(C))
if __name__ == '__main__': main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 4)
