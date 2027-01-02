# the whole way for any draft, see README.md.   python3 humanize/humanize.py new NAME | finish NAME | next NAME ID | report NAME
import concurrent.futures as cf, glob, hashlib, json, os, re, subprocess as sp, sys
R = '/home/joel/claude-work/hip-test/run3/'; what, name = sys.argv[1:3]; D = R + 'jobs/' + name + '/'; os.chdir(D); sys.path.insert(0, R); w = lambda t: len(t.split()); SON = 'claude-sonnet-5-6'
J = lambda f: json.load(open(f)); W = lambda o, f: json.dump(o, open(f, 'w'), ensure_ascii=False, indent=1)
def ask(q, a=r'\{', b=r'\}'):
    import ccheck as cc
    for _ in range(4):
        try: return json.loads(re.search(a + '.*' + b, cc.ask(SON, q), re.S)[0], strict=False)
        except Exception: pass
    return None
run = lambda *a: sp.run(['python3', *a], check=True)
if what == 'new':
    for f in ('ccheck.py', 'loopt.py', 'loopt3.py', 'edit350.py', 'speak301.py', 'speak340.py', 'mend360.py', 'reader170.py', 'teach65.json', 'gc.json', 'plain297.json', 'notes310.json', 'job100', 'job320', 'job13', 'prep24.py', 'look3.py'):
        if not os.path.lexists(f): os.symlink(R + f, f)
    s = open(R + 'speak350.py').read(); assert s.count('L[:2]') == 1; open('speak350.py', 'w').write(s.replace('L[:2]', 'L[:8]').replace('run350', 'run' + name)); os.makedirs('job210', exist_ok=True); os.makedirs('out', exist_ok=True)
    X = {re.sub(r'\W+', '-', os.path.basename(f).rsplit('.', 1)[0]): open(f, encoding='utf-8').read().strip() for f in sorted(glob.glob('in/*'))}
    Q = "Here is a draft. Say in one everyday sentence what a user would have typed to get such a text: kind of text, subject, for whom, without any of its points. Begin with Write. Reply with JSON only: {\"request\": \"...\"}\n\n"
    with cf.ThreadPoolExecutor(5) as e: A = dict(zip(X, e.map(lambda k: (ask(Q + X[k]) or {}).get('request') or 'Write this text for a general reader.', X)))
    W({k: dict(by='?', request=A[k], text=t) for k, t in X.items()}, 'fresh60.json'); W(list(X), 'ids350.json'); print({k: (w(t), A[k]) for k, t in X.items()})
def finish(n, ids):   # number n of the tries, for these ids
    C = J('checks350.json'); K = ['%d|%s' % (n, d) for d in ids if '%d|%s' % (n, d) in C]; W({k: C[k] for k in K}, 'now.json')
    run('mend360.py', 'serious', 'now.json', '%d|' % n, 'mend1.json'); run('mend360.py', 'stumble', 'mend1.json', '%d|' % n, 'mend2.json'); A, B, L1, L2 = J('mend1.json'), J('mend2.json'), J('mend1-log.json'), J('mend2-log.json'); F = J('final.json') if os.path.exists('final.json') else {}
    for k in K: F.setdefault(k.split('|')[1], []).append(dict(number=n, written=C[k]['text'], right=A[k]['text'], text=B[k]['text'], changes=[dict(why='made up, turned round or wrong', old=o, new=v) for o, v in L1[k]['changes']] + [dict(why='a first reader stumbled here', old=o, new=v) for o, v in L2[k]['changes']]))
    W(F, 'final.json'); O = {}
    for d, L in F.items():
        for x in L: O['%d|%s' % (x['number'], d)] = dict(text=x['text'], sha256=hashlib.sha256(x['text'].encode()).hexdigest()); O['%dr|%s' % (x['number'], d)] = dict(text=x['right'], sha256=hashlib.sha256(x['right'].encode()).hexdigest())
    W(O, 'checks.json'); report(ids)
LOG = """DRAFT is what an author brought, FINAL what an editor and a writer made of it. Write the log for the author, in plain words, so that he can take back any single change. Only what matters; not every other word.
Reply with JSON only: {"left_out": [{"what": "the point of the draft", "why": "..."}], "added": [{"what": "what FINAL says and DRAFT doesn't, quoted in a few words", "why": "..."}], "changed": [{"what": "what now says something a little different", "why": "..."}], "moved": [{"what": "...", "why": "..."}], "questions": [{"question": "what only the author can know and the text would gain from", "suggestions": ["...", "..."]}]}. At most three questions. Be honest: if something was left out or changed without a good reason, say so.

DRAFT
%s

FINAL
%s"""
def report(ids):
    F, S = J('final.json'), J('fresh60.json')
    for d in ids:
        x = F[d][-1]; l = ask(LOG % (S[d]['text'], x['text'])) or {}; o = ['# ' + d, '', '*%d words, the draft had %d. Try number %d of 300.*' % (w(x['text']), w(S[d]['text']), x['number']), '', '## The text', '', x['text'], '', '## What was done to your draft', '']
        for z, h in (('left_out', 'Left out'), ('added', 'Added'), ('changed', 'Says something a little different'), ('moved', 'Moved')):
            if l.get(z): o += ['**%s**' % h, ''] + ['- %s. *%s*' % (str(e.get('what')).rstrip('.'), e.get('why')) for e in l[z]] + ['']
        if l.get('questions'): o += ['**Questions for you** (the text works without an answer)', ''] + ['- %s %s' % (e.get('question'), ' / '.join(e.get('suggestions') or [])) for e in l['questions']] + ['']
        o += ['## Small corrections after the writing', ''] + ['- “%s” → “%s” *(%s)*' % (c['old'], c['new'] or '(cut)', c['why']) for c in x['changes']]; open('out/%s.md' % d, 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('out/%s.md' % d, {z: len(v) for z, v in l.items()})
if what == 'finish': finish(1, J('ids350.json'))
if what == 'report': report(J('ids350.json'))
if what == 'next': d = sys.argv[3]; finish(1 + max(x['number'] for x in J('final.json')[d]), [d])
