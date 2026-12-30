# PLAN-KINDS.md: eight people's texts of the kinds that fail, and the four sets of prompts.   python3 kinds200.py pick | clean | prompts | texts CHECKS.json
import concurrent.futures as cf, glob, hashlib, json, os, random, re, sys
sys.path.insert(0, 'job12'); import ccheck as c
S = '/mnt/hdd/home/joel/claude-train/people-src/'; X = '/mnt/hdd/home/joel/claude-train/run200/out/texts/'; w = lambda t: len(t.split()); J = lambda f: json.load(open(f)); N8 = ['N15', 'N16', 'N24', 'N32', 'N38', 'N40', 'N47', 'N49']; pid = lambda d: 'P' + d[1:]
KIND = {'N15': ('business or workplace', 'a case study of one firm, organization or project: its situation, a problem, what was done, what came of it', r'case study|challenge|solution|client|project'),
 'N16': ('essay or opinion', 'an opinion piece for general readers in which the author argues for something in public life', r'should|must|need|believe'),
 'N24': ('personal story or reflection', 'a personal statement: the author tells of his or her own work or studies, why he or she does it or wants to do something next (application, candidate statement, "why I ...")', r"\bI (want|hope|applied|decided|am applying|plan)|my (work|studies|career|degree|goal)"),
 'N32': ('science or health explainer', 'an article that explains a subject of nature, environment or health to general readers', r'scien|research|air|climate|health'),
 'N38': ('business or workplace', 'a report on how a trial, programme, event or period went, by or for the organization concerned, with results', r'report|programme|program|pilot|results|participants|survey|evaluation'),
 'N40': ('business or workplace', 'a text for people inside a trade or organization on how a way of working goes wrong and how to improve it', r'process|team|staff|improve|recommend|workflow|customers?'),
 'N47': ('personal story or reflection', 'a reflective essay about one experience and what it taught (the author or another person)', r'learn|realiz|realis|mistake|understood'),
 'N49': ('personal story or reflection', 'a first-person reflective essay about work with or for other people (volunteering, teaching, caring) and what the author came to understand', r'volunteer|listen|teach|students?|helped|community')}
OK = """Is the text below, as a whole, %s?
It also has to be written in ordinary good English by a person for readers, be complete, and not be a list of links, a transcript, a press release, fiction or a translation with mistakes.
Reply with JSON only: {"fits": true or false, "why": "at most twelve words"}

TEXT
%s"""
js = lambda t: json.loads(re.search(r'\{.*\}', t, re.S)[0])
if sys.argv[1] == 'pick':
    used = set()
    for f in glob.glob('job*/*.jsonl') + glob.glob('*.jsonl'):
        if f != 'longcand.jsonl' and '/src' not in f and 'g.jsonl' != f: used |= set(re.findall(r'"id": "((?:cc|fw)-[0-9a-f]+)', open(f).read()))
    K = {}; [K.__setitem__(x['id'], x) for x in map(json.loads, open(S + 'kinds.jsonl'))]; pool = {}
    for f in ('pool.jsonl', 'poollong.jsonl'):
        for x in map(json.loads, open(S + f)): pool[x['id']] = x
    trained = set(); [trained.update(re.findall(r'"id": "((?:cc|fw)-[0-9a-f]+)', open(f).read())) for f in ('job80/notes13.jsonl', 'job100/notes80.jsonl', 'job100/rev80.jsonl', 'job110/notes100.jsonl', 'job110/rev100.jsonl', 'job13/notes7.jsonl', 'job/train2.jsonl', 'job/train3.jsonl', 'job/train5.jsonl')]; print('ids in training files', len(trained)); tx = set()
    for f in ('people.jsonl', 'people2.jsonl', 'job80/notes13.jsonl'):   # training texts without a pool id: compared by their beginning
        for x in map(json.loads, open(f)): tx.add(re.sub(r'\W+', '', (x.get('human') or x.get('text') or ''))[:120].lower())
    F = J('fresh60.json'); rec = {}; taken = set()
    for d in N8:
        kind, what, rx = KIND[d]; L = [i for i, x in K.items() if x['kind'] == kind and str(x.get('whole')) == 'True' and float(x.get('prose') or 0) >= 8 and i in pool and i not in trained and i not in taken and str(pool[i].get('date', '9')) < '2022-11-30' and 500 <= w(pool[i]['human']) <= 1000 and len(re.findall(rx, pool[i]['human'], re.I)) >= 3 and re.sub(r'\W+', '', pool[i]['human'])[:120].lower() not in tx]
        random.Random('200' + d).shuffle(L); print(d, kind, 'candidates', len(L), flush=True); hit = None
        for b in range(0, min(len(L), 96), 8):
            with cf.ThreadPoolExecutor(8) as ex:
                def ask(i):
                    for _ in range(3):
                        try: return js(c.ask('claude-sonnet-5-6', OK % (what, pool[i]['human'])))
                        except Exception as e: err = repr(e)[:90]
                    return dict(fits=False, why=err)
                A = list(ex.map(ask, L[b:b + 8]))
            for n, (i, a) in enumerate(zip(L[b:b + 8], A)):
                if a.get('fits') is True: hit = (i, a, b + n + 1); break
            if hit: break
        if not hit: print(d, 'NONE'); continue
        i, a, n = hit; taken.add(i); t = pool[i]['human'].strip(); F[pid(d)] = dict(by='a person', text=t); rec[pid(d)] = dict(id=i, kind=kind, asked=n, words=w(t), date=pool[i]['date'], sha256=hashlib.sha256(t.encode()).hexdigest(), url=pool[i]['url']); print(pid(d), 'no.', n, w(t), pool[i]['url'][:80], '|', a.get('why'), '|', t[:90].replace('\n', ' / '), flush=True)
    json.dump(F, open('fresh60.json', 'w'), ensure_ascii=False, indent=1); json.dump(rec, open('people200.json', 'w'), indent=0)
elif sys.argv[1] == 'clean':
    G = J('job144/gen190.json'); O = {}
    Q = """Below is a request and the notes for an article. The people, firms or places in it are invented, and request and notes say so in places. Take out every remark that something is fictional, invented, made up, imagined or a scenario, and nothing else. A note that says only that is left empty. All other words, figures and signs stay exactly as they are, note by note.
Reply with JSON only: {"request": "...", "notes": {"1": "...", ...}} with every number.

REQUEST
%s

NOTES
%s"""
    def one(k):
        p = G[k]; q = re.search(r'<request>\n(.*?)\n</request>', p, re.S)[1]; a, b = p.index('<notes>\n') + 8, p.index('\n</notes>'); L = [l[2:] for l in p[a:b].split('\n')]
        for _ in range(4):
            try:
                r = js(c.ask('claude-sonnet-5-6', Q % (q, '\n'.join('%d. %s' % (i, l) for i, l in enumerate(L, 1))))); M = [str(r['notes'][str(i)]).strip() for i in range(1, len(L) + 1)]; ch = [(x, y) for x, y in zip(L, M) if x != y]; words = lambda s: set(re.findall(r'\w+', s.lower())); new = [z for x, y in ch for z in words(y) - words(x)]
                assert len(new) <= 4 and len(ch) <= 9, (len(new), len(ch)); break
            except Exception as e: print(k, repr(e)[:120]); r = None
        assert r; z = p.replace(q, r['request'], 1); a, b = z.index('<notes>\n') + 8, z.index('\n</notes>'); return k, z[:a] + '\n'.join('- ' + m for m in M if m) + z[b:], q, r['request'], ch
    with cf.ThreadPoolExecutor(8) as ex:
        for k, z, q, q2, ch in ex.map(one, [k for k in G if isinstance(G[k], str) and k.split('|')[2] in N8 and k.split('|')[2] != 'N32']):
            O[k] = z; print('##', k, '|', q2); [print('   -', x[:150], '\n   +', y[:150]) for x, y in ch]
    json.dump(O, open('clean200.json', 'w'), ensure_ascii=False, indent=0)
elif sys.argv[1] == 'prompts':
    G, P, C, F = J('job144/gen190.json'), J('job144/gen200p.json'), J('clean200.json'), J('fresh60.json'); O = {}; T = {}; M = J('mix67.json'); sys.path.insert(0, 'job13'); from build13 import head; plain = J('plain200.json')
    sec = lambda D, d: [k for k in D if k != '_n' and k.split('|')[2] == d]
    for d in N8:
        for k in sec(P, pid(d)): O['people|' + k] = P[k]
        m = M['hb|fresh|' + pid(d)]; q = re.search(r'<request>\n(.*?)\n</request>', P[sec(P, pid(d))[0]], re.S)[1] if len(m['sections']) == 1 else plain[pid(d)]   # one finished piece: request and notes of the person's text, then the text itself
        t = F[pid(d)]['text'].strip(); ex = head(q, m['notes'], 'many', 'many', 'none', w(t)) + t + '\n</target_text>\n\n\n'
        for k in sec(G, d): O['example|' + k] = ex + G[k]; T[k] = G[k]
        for k in sec(G, d):
            if k in C: O['clean|' + k] = C[k]
    json.dump(dict(O, _n=8), open('job144/gen200.json', 'w'), ensure_ascii=False); json.dump(dict({'n24|' + k: v for k, v in T.items()}, _n=8), open('job144/gen201.json', 'w'), ensure_ascii=False); print(len(O), len(T), 'longest prompt', max(w(v) for v in O.values()), 'words')
else:
    from pt190 import body, near, h
    R = {}; Z = {}
    for f in ('gen200', 'gen201'):
        if not os.path.exists(X + f + '.json'): print(f, 'not there'); continue
        A, G = J(X + f + '.json'), {k: v for k, v in J('job144/%s.json' % f).items() if k != '_n'}
        for d in N8:
            for arm in ('people', 'example', 'clean', 'n24'):
                L = [k for k in G if k.split('|')[0] == arm and k.split('|')[3] in (d, pid(d))]
                if not L: continue
                g = {k: G[k][G[k].rindex('<request>'):] for k in L}; t = '\n\n'.join(body(A[k][near(k, A, g)[0]]['t']) for k in sorted(L)); R['%s|%s' % (arm, d)] = h(t); Z['%s|%s' % (arm, d)] = w(t)
                if arm == 'example':
                    E = J('fresh60.json')[pid(d)]['text'].lower().split(); y = t.lower().split(); S8 = {' '.join(E[i:i + 8]) for i in range(len(E) - 7)}; n = sum(' '.join(y[i:i + 8]) in S8 for i in range(len(y) - 7)); print(d, 'eight words in a row from the example:', n)
    json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(Z, sum(Z.values()))
