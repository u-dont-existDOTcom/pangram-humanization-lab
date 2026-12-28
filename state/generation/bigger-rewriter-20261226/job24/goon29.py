# keeps the beginning that Pangram reads as a person's and lets the writer go on from there with the same points; texts without such a beginning get another try.
#   python3 goon29.py ask STATE.json GEN.json     STATE: {draft: [source text key, end of the Human beginning]}  (texts looked up in the checks files)
#   python3 goon29.py pick STATE.json GENNAME CHECKS.json EXTRA=key ...     one finished continuation at random
import json, re, sys, random, hashlib, glob
G = {}; [G.update({f[-10:-5] + ':' + k: v for k, v in json.load(open(f)).items() if not k.startswith('_')}) for f in ('job24/gen24.json', 'job24/gen25.json', 'job24/gen26.json', 'job24/gen28.json')]; C = {}; [C.update(json.load(open(f))) for f in glob.glob('checks8*.json')]; sha = lambda t: hashlib.sha256(t.encode()).hexdigest()
Q = json.load(open('goon-prompts.json')) if glob.glob('goon-prompts.json') else {}
prompt = lambda k: Q[k] if k in Q else G[k.rsplit('#', 1)[0]]
def beginning(t, e):
    ends = [m.end() for m in re.finditer(r'[.!?][”"’)]*(?=\s)', t) if m.end() <= e + 3]; para = [m.start() for m in re.finditer(r'\n+', t[:e])]; q = [p for p in para if p >= .75 * e]; return t[:max(q) if q else max(ends or [0])].rstrip()
if sys.argv[1] == 'ask':
    S = json.load(open(sys.argv[2])); O = {}
    for d, (k, e) in S.items(): t = C[k]['text']; b = beginning(t, e); O[d] = prompt(k) + b; print('%-20s keeps %d of %d characters | %s' % (d, len(b), len(t), b[-70:].replace('\n', ' / ')))
    json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False)
else:
    S = json.load(open(sys.argv[2])); n = sys.argv[3]; R = json.load(open('/mnt/hdd/home/joel/claude-train/run24/out/texts/%s.json' % n)); g = random.Random(int(re.search(r'\d+', n)[0])); N = {}
    for d, v in R.items():
        k, e = S[d]; b = beginning(C[k]['text'], e); L = G[prompt and k.rsplit('#', 1)[0]] if False else None; w0 = len(C[k]['text'].split()); I = [i for i, x in enumerate(v) if x['ended'] and .6 <= len((b + ' ' + x['t']).split()) / w0 <= 1.5] or [i for i, x in enumerate(v) if x['ended']] or [0]; i = g.choice(I); t = v[i]['t']; raw = b + ('\n\n' if t[:1].isupper() and b[-1:] in '.!?”"' and '\n' in C[k]['text'][len(b):len(b) + 3] else ' ') + t.strip(); q = '%s:%s#%d' % (n, d, i); N[q] = dict(text=raw, sha256=sha(raw)); Q[q] = prompt(k); print(q, len(raw.split()), 'words from', w0)
    for a in sys.argv[5:]:
        f, k = a.split('=', 1); b, i = k.rsplit('#', 1); v = json.load(open('/mnt/hdd/home/joel/claude-train/run24/out/texts/%s.json' % f))[b][int(i)]; q = f + ':' + k; N[q] = dict(text=v['t'], sha256=sha(v['t'])); print(q, len(v['t'].split()), v['ended'])
    json.dump(N, open(sys.argv[4], 'w'), ensure_ascii=False, indent=0); json.dump(Q, open('goon-prompts.json', 'w'), ensure_ascii=False); print(len(N), sum(len(x['text'].split()) for x in N.values()), 'words')
