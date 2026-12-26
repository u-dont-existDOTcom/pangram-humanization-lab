# rents one GPU, runs job.sh, does the claim checks between the rounds, brings everything back and gives the machine back whatever happens.
#   VAST_KEY_FILE=... OPENAI_KEY_FILE=... python3 drive.py JOBDIR RESULTDIR          a file RESULTDIR/STOP ends it after the step at hand
import concurrent.futures as cf, json, os, sys, time, subprocess as sp
P = '/home/joel/claude-work/hip-test/pairs/'; sys.path[:0] = [P + 'gpu', P]; import rent as r
os.environ.setdefault('LIMIT_USD', '30'); here = os.getcwd(); os.chdir(P); import ai, make_pairs as m; m.check('gpt-6-luna', 'A cat sat.', 'A cat sat.')
IMAGE = r.IMAGE; MAXU, MAXH = r.MAXU, r.MAXH; log = r.log
BADO = {68034750}; PYPI = "$(curl -s https://pypi.org/simple/torch/ | grep -o 'https://files[^\"#]*torch-2.9.0-cp312-cp312-manylinux_2_28_x86_64.whl' | head -1)"
LAMB = 0.3; LAM = 0.45   # what one claim said differently costs, in spreads of the detector's score
CHECK = """Compare two texts, A and B, claim by claim. B is meant to say what A says in other words. A claim is any fact, number, name, date, condition, reason, opinion, advice or degree of certainty. Wording, order, tone and style don't matter. An invented speaker or experience ("as an electrician myself"), a made-up example or an answer to a question nobody asked counts as added.
Then read B by itself and list its broken places: sentences that are ungrammatical, garbled or cut off, words that don't exist, statements that make no sense, and spelling mistakes. Plain, casual or loose wording is not broken.
Reply with JSON only: {{"missing":[claims in A that B lacks],"added":[claims in B that A lacks],"changed":[claims both have but that say something different],"broken":[short quotes]}}. Short lines; empty lists where there is nothing.

A
{a}

B
{b}"""
def select(f, out):
    C = json.load(open(f)); I = C['items']; jobs = [(q, i) for q in I for i in range(len(I[q]['c']))]
    def one(a):
        try:
            t, _, _ = ai.ask('gpt-6-luna', CHECK.format(a=I[a[0]]['source'], b=I[a[0]]['c'][a[1]]['t']), 'low', 5000, True); j = json.loads(t); return a, (sum(len(j.get(k) or []) for k in ('missing', 'added', 'changed')), len(j.get('broken') or []))
        except Exception: return a, None
    with cf.ThreadPoolExecutor(56) as ex: E = dict(ex.map(one, jobs))
    S = []; st = []; al = []
    for q in I:
        X = [dict(x, e=E[(q, i)][0], b=E[(q, i)][1]) for i, x in enumerate(I[q]['c']) if E[(q, i)] is not None]; al += X
        v = lambda x: min(x['z'], 3.2) / C['sd'] - LAM * min(x['e'], 12) - LAMB * min(x['b'], 8); X.sort(key=v); n = len(X)   # beyond 3.2 a higher score earns nothing: that is where people's own texts are
        for a, b in [(X[-1 - i], X[i]) for i in range(min(3, n // 2))]:
            if v(a) - v(b) > .7: S.append(dict(source=I[q]['source'], chosen=a['t'], rejected=b['t'])); st.append((a['z'], b['z'], a['e'], b['e'], a['b'], b['b']))
    open(out, 'w').write(''.join(json.dumps(s, ensure_ascii=False) + '\n' for s in S)); n = max(1, len(st)); m2 = lambda i: sum(x[i] for x in st) / n; av = lambda k: sum(x[k] for x in al) / max(1, len(al))
    log('selected', len(S), 'pairs from', len(I), '| score better %.2f worse %.2f | claims different: better %.1f worse %.1f all %.1f | broken places: better %.1f worse %.1f all %.1f | spent $%.2f' % (m2(0), m2(1), m2(2), m2(3), av('e'), m2(4), m2(5), av('b'), ai.spent()))
if __name__ == '__main__':
    job, res = [os.path.join(here, x) for x in sys.argv[1:3]]; os.makedirs(res + '/out', exist_ok=True); u = r.api('GET', 'users/current'); log('credit $%.2f' % (u.get('credit') or 0))
    if not os.path.exists(res + '/key'): sp.run(['ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-C', 'pairs-run', '-f', res + '/key'], check=True)
    pub = open(res + '/key.pub').read().strip(); iid = None; t0 = time.time(); rate = 0
    boot = 'touch ~/.no_auto_tmux; (sleep %d; curl -s -X DELETE https://console.vast.ai/api/v0/instances/$CONTAINER_ID/ -H "Authorization: Bearer $CONTAINER_API_KEY" -H "Content-Type: application/json" -d "{}") >/dev/null 2>&1 &' % int(MAXH * 3600)
    try:
        for o in [o for o in r.offers() if o['id'] not in BADO][:8]:
            try: a = r.api('PUT', 'asks/%d/' % o['id'], dict(client_id='me', image=IMAGE, env={}, disk=90, label='pairs-run', onstart=boot, runtype='ssh_direc ssh_proxy'))
            except RuntimeError as e: log('offer gone', str(e)[:120]); continue
            iid = a['new_contract']; t0 = time.time(); rate = o['dph_total']; log('rented', o['gpu_name'], '$%.3f/h' % rate, o.get('geolocation'), iid); r.api('POST', 'instances/%d/ssh/' % iid, dict(ssh_key=pub)); w = r.Way(iid, res); ok = False
            for _ in range(32):
                time.sleep(15); ok = w.find()
                if ok: break
            if ok:   # what a machine says about its connection is not always so: 15 seconds of each place we load from
                v = [float((w.ssh("curl -sL --max-time 15 -r 0-900000000 -o /dev/null -w '%{speed_download}' " + x, 60).stdout.decode() or '0').strip() or 0) / 1e6 for x in ('https://huggingface.co/Qwen/Qwen3-4B-Base/resolve/main/model-00001-of-00003.safetensors', PYPI)]
                log('loads at %.0f and %.0f MB/s' % tuple(v)); ok = min(v) >= 25
            if ok: break
            log('no answer from this one or too slow, giving it back'); r.api('DELETE', 'instances/%d/' % iid, {}); iid = None
        if not iid: raise SystemExit('no machine')
        log('connected'); w.ssh('command -v rsync >/dev/null || (apt-get update -qq && apt-get install -y -qq rsync); mkdir -p /root/job', 600)
        if not w.copy(job.rstrip('/') + '/', '@@:/root/job/'): raise SystemExit('upload failed')
        w.ssh('cd /root/job && ([ -e job.log ] || setsid nohup bash job.sh > job.log 2>&1 < /dev/null &)'); log('job started'); seen = set(); sent = set(); shown = 0
        while True:
            time.sleep(30); end = False
            try:
                if os.path.exists(res + '/STOP'): w.ssh('touch /root/job/STOP')
                raw = w.ssh("grep -a -E '^== |^JOB |HELD OUT|^sources|^pairs|ROUND TRAINED|^detector texts|^train |Error|error:' /root/job/job.log | tail -n 40; echo ::; tail -c 300 /root/job/job.log").stdout.decode('utf-8', 'replace'); big, _, tail = raw.partition('::')
                for l in big.split('\n'):
                    if l.strip() and l not in seen: seen.add(l); log('  ', l[:260])
                if time.time() - shown > 600: shown = time.time(); log('   ...', (tail.replace('\r', '\n').strip().split('\n') or [''])[-1][:160], '$%.2f so far' % ((time.time() - t0) / 3600 * rate))
                w.copy('@@:/root/job/job.log', res + '/', 120); w.copy('@@:/root/job/out/texts/', res + '/out/texts/', 300)
                for k in (1, 2, 3):
                    if 'CANDS %d READY' % k in big and k not in sent:
                        if w.copy('@@:/root/job/out/cands-%d.json' % k, res + '/', 600):
                            select(res + '/cands-%d.json' % k, res + '/sel-%d.jsonl' % k)
                            if w.copy(res + '/sel-%d.jsonl' % k, '@@:/root/job/', 600): w.ssh('touch /root/job/sel-%d.ok' % k); sent.add(k)
                end = 'JOB DONE' in big or 'JOB FAILED' in big
            except Exception as e: log('could not look this time', repr(e)[:200])
            if end: break
            if (time.time() - t0) / 3600 * rate > MAXU or time.time() - t0 > MAXH * 3600 - 1200: log('limit reached'); break
        ok = any(w.copy('@@:/root/job/out/', res + '/out/') and w.copy('@@:/root/job/job.log', res + '/') for _ in range(4)); log('brought back' if ok else 'NOT ALL BROUGHT BACK')
    finally:
        if iid: r.give_back(iid, t0, rate)
        log('DRIVE ENDED')
