# the strict claim check by Claude or Gemini, same words as with GPT-6 Luna. Keys are read at run time from the files named in CLAUDE_KEY_FILE and GEMINI_KEY_FILE and never printed.
#   python3 judges.py models | python3 judges.py cal MODEL [N]        cal: the 183 passages of job/cal.json -> cal-MODEL.json where calib.py looks
import concurrent.futures as cf, json, os, re, sys, threading, time, urllib.error, urllib.request
L = threading.Lock(); U = {}
def key(v): return max(re.findall(r'[A-Za-z0-9_\-]{30,}', open(os.environ[v]).read()), key=len)
def req(url, body, head, timeout=180):
    q = urllib.request.Request(url, None if body is None else json.dumps(body).encode(), dict(head, **{'Content-Type': 'application/json'}))
    for k in range(6):
        try: return json.load(urllib.request.urlopen(q, timeout=timeout))
        except urllib.error.HTTPError as e:
            t = e.read(600).decode('utf-8', 'ignore')
            if e.code in (429, 500, 502, 503, 504, 529) and k < 5: time.sleep(4 * 2**k); continue
            raise RuntimeError('%d %s' % (e.code, re.sub(r'(sk-ant-|AIza)[A-Za-z0-9_\-]+', 'KEY', t)[:300]))
        except OSError:
            if k == 5: raise
            time.sleep(4 * 2**k)
def head():   # a key that belongs to the whole organization needs the workspace's number; it is asked for, not guessed
    h = {'x-api-key': key('CLAUDE_KEY_FILE'), 'anthropic-version': '2023-06-01'}
    with L:
        if 'ws' not in U:
            try: W = [x['id'] for x in req('https://api.anthropic.com/v1/organizations/workspaces?include_default=true', None, h)['data'] if not x.get('archived_at')]; U['ws'] = W[0] if W else ''
            except RuntimeError as e: U['ws'] = ''; print('workspaces:', str(e)[:160])
    return dict(h, **({'anthropic-workspace-id': U['ws']} if U['ws'] else {}))
def ask(model, p, mx=4000):
    if model.startswith('claude'):
        a = req('https://api.anthropic.com/v1/messages', dict(model=model, max_tokens=mx, messages=[dict(role='user', content=p)], **({'output_config': {'effort': os.environ['EFFORT']}} if os.environ.get('EFFORT') else {})), head()); t = ''.join(c.get('text', '') for c in a['content']); i, o = a['usage']['input_tokens'], a['usage']['output_tokens']
    else:
        g = dict(maxOutputTokens=mx, responseMimeType='application/json', temperature=0); 
        if os.environ.get('THINK'): g['thinkingConfig'] = json.loads(os.environ['THINK'])
        a = req('https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent' % model, dict(contents=[dict(role='user', parts=[dict(text=p)])], generationConfig=g), {'x-goog-api-key': key('GEMINI_KEY_FILE')}); t = ''.join(x.get('text', '') for x in a['candidates'][0]['content'].get('parts', [])); u = a['usageMetadata']; i, o = u.get('promptTokenCount', 0), u.get('candidatesTokenCount', 0) + u.get('thoughtsTokenCount', 0)
    with L: x = U.setdefault(model, [0, 0, 0]); x[0] += i; x[1] += o; x[2] += 1
    return t
def check(model, a, b):
    from job.claims import CHECK, parse
    for _ in range(2):
        r = parse(ask(model, CHECK.format(a=a, b=b)))
        if r: return r
if __name__ == '__main__':
    os.chdir('/home/joel/claude-work/hip-test/run3'); sys.path.insert(0, os.getcwd())
    if sys.argv[1] == 'models':
        for n, f in (('Claude', lambda: [m['id'] for m in req('https://api.anthropic.com/v1/models?limit=100', None, head())['data']]), ('Gemini', lambda: [m['name'][7:] for m in req('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200', None, {'x-goog-api-key': key('GEMINI_KEY_FILE')})['models'] if 'generateContent' in m.get('supportedGenerationMethods', [])])):
            try: print(n, f())
            except Exception as e: print(n, 'error', str(e)[:300])
    else:
        mod = sys.argv[2]; P = json.load(open('job/cal.json')); K = sorted(P)[:int(sys.argv[3]) if len(sys.argv) > 3 else 999]; err = []; t0 = time.time()
        def one(k):
            try: return k, check(mod, *P[k])
            except Exception as e: err.append(str(e)[:200]); return k, None
        with cf.ThreadPoolExecutor(int(os.environ.get('TH', '12'))) as ex: R = dict(ex.map(one, K))
        json.dump(R, open('/mnt/hdd/home/joel/claude-train/run3/out/texts/cal-%s%s.json' % (mod, os.environ.get('TAG', '')), 'w')); print(mod, 'judged', sum(v is not None for v in R.values()), 'of', len(K), 'in %.0f s' % (time.time() - t0), 'tokens in, out, calls', U.get(mod), err[:2])
