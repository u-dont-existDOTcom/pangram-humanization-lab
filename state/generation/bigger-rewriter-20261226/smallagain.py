# places whose small change was taken back by smallcheck.py get another one, told what was wrong; every new one is checked the same way.   python3 smallagain.py CHECKED.json LOG.json OUT.json LOG_OUT.json
import concurrent.futures as cf, hashlib, json, re, sys
import ccheck as cc
sys.argv, A = [sys.argv[0], '/dev/null', '/dev/null'], sys.argv
import importlib.util, io, contextlib
Q = re.search(r'Q = """(.*?)"""', open('smallcheck.py').read(), re.S)[1]; from source76 import F
P = """You are the last editor of an article. A place in it still sounds as if a machine had written it. Another editor changed it, but his change was wrong. Make a better one.

- Change one or two sentences only; all other words stay exactly as they are.
- What helps: say what a thing is good for, or what happens otherwise; tie a sentence to the one before it; drop an announcement, a moral or a summing-up that adds nothing; break up a row of three; say it the way this writer talks, plain and a little loose.
- Say nothing the ORIGINAL doesn't say, unless anybody could think it for himself. Who does what, order, cause and certainty stay as in the ORIGINAL. No point of the ORIGINAL may get lost. No dash, no "not X but Y", no slogan.

Give three different versions of the whole place. Reply with JSON only: ["...", "...", "..."]

ORIGINAL
%s

THE PLACE
%s

THE OTHER EDITOR'S VERSION
%s

WHAT WAS WRONG WITH IT
%s"""
C = json.load(open(A[1])); L = json.load(open(A[2])); did = lambda k: k.split('#')[0].split('|')[-1]
def js(m, q, a, b):
    for _ in range(4):
        try: return json.loads(re.search(a + '.*' + b, cc.ask(m, q), re.S)[0], strict=False)
        except Exception: pass
def one(l):
    src = F[l['text']]['text']; V = js('codex:gpt-6.2-sol', P % (src, l['old'], l['new'], '\n'.join('- ' + z for z in (l['wrong'] or []) + (l['lost'] or []))), r'\[', r'\]') or []; tried = []
    for v in V[:3]:
        v = str(v).strip(); r = js('claude-sonnet-5-6', Q % (src, l['old'], v), r'\{', r'\}') or dict(wrong=['no answer'], lost=[]); tried.append(dict(new=v, **r))
        if v != l['old'] and not (r.get('wrong') or r.get('lost')): return l, v, tried
    return l, None, tried
with cf.ThreadPoolExecutor(8) as ex: R = list(ex.map(one, [l for l in L if l['taken_back'] and l['old']]))
O = {}
for k, v in C.items():
    t = v['text']; n = 0
    for l, x, _ in R:
        if l['text'] == did(k) and x and t.count(l['old']) == 1: t = t.replace(l['old'], x); n += 1
    O[k + 'd'] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); print(did(k), 'new changes put in', n, 'of', sum(l['text'] == did(k) for l, _, _ in R), 'words', len(t.split()))
json.dump(O, open(A[3], 'w'), ensure_ascii=False, indent=0); json.dump([dict(text=l['text'], old=l['old'], new=x, tried=T) for l, x, T in R], open(A[4], 'w'), ensure_ascii=False, indent=1)
for l, x, T in R: print(l['text'], len(T), 'tried |', (x or 'none')[:400].replace('\n', ' / '))
