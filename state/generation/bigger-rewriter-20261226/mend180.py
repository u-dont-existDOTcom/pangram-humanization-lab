# PLAN-LAST-READER.md: a first reader names the places where he stumbles, GPT mends each with the smallest change.
#   python3 mend180.py start                      best170.json without our own remarks -> state180.json
#   python3 mend180.py read N                     N more readings of the texts as they stand now
#   python3 mend180.py mend                       mends every place named in the readings of this version -> next version
#   python3 mend180.py count                      places by kind, before and now
#   python3 mend180.py texts CHECKS_OUT.json [ID ...]
#   python3 mend180.py back WIN.json              takes back the changes in marked paragraphs of texts that turned
import collections, concurrent.futures as cf, difflib, json, os, re, statistics as st, sys
import ccheck as cc
from pt170 import h, marks, w
GPT = 'codex:gpt-6.2-sol'; F = 'state180.json'; Q = re.search(r'Q = """(.*?)"""', open('reader170.py').read(), re.S)[1]; J = lambda f: json.load(open(f)); D = J('fresh60.json'); par = lambda t: [p for p in re.split(r'\n\s*\n', t) if p.strip()]
SOFT = ('unclear', 'jump', 'odd', 'twice')
P = """You are the last editor of an article before it goes out. It is meant to sound the way it does: loose, spoken, a little untidy. You don't polish it. A first reader has named places where he stumbled. Mend each of them with the smallest change after which nobody stumbles there any more.

- Change as few words as you can: one word, a few words, at most the sentence. Everything else in the sentence stays word for word, also where you would say it otherwise.
- Say it the way this writer talks. Don't smooth, don't join sentences, no dash, no "not X but Y", no slogan, no summing up, no elegant word where a plain one does.
- broken: put the grammar right, nothing more. A piece of a sentence that is clear as spoken language may stay.
- unclear: name the thing that is meant. The DRAFT, from which the article was made, tells you what is meant.
- jump: say in a few words what it has to do with what stands before it, or swap two sentences next to each other, or cut it if it is good for nothing.
- twice: cut the second one, unless it says something more; then cut only what is said again.
- odd: say what the DRAFT says there, or cut it.
- No new fact, figure, name, example or experience. No condition, warning, figure or name may get lost.
- If the reader is wrong and an ordinary reader wouldn't stumble, leave it.
- If only the author can say what is right, ask him, with two finished sentences he could choose from.

Reply with JSON only, one entry for each place by its number:
[{"n": 1, "old": "the whole sentence or sentences that change, copied exactly from the article", "new": "the same with your change; an empty string if it goes", "why": "at most 12 words, for the author"}, {"n": 2, "leave": true}, {"n": 3, "ask": "...", "suggestions": ["...", "..."]}]

DRAFT
%s

ARTICLE
%s

PLACES
%s"""
def js(s): return json.loads(re.search(r'\[.*\]', s, re.S)[0], strict=False)
def ask(m, q):
    for _ in range(4):
        try: return js(cc.ask(m, q))
        except Exception as e: err = e
    print('no answer', repr(err)[:100]); return None
def many(f, L, n=6):
    with cf.ThreadPoolExecutor(n) as ex: return list(ex.map(f, L))
what = sys.argv[1]
if what == 'start':
    S = {}
    for d, a in J('best170.json').items():
        t = re.sub(r'[ \t]*\(heading:[^)]*\)', '', a['text']); old = J('reader170.json')['text|' + d]; S[d] = dict(pct=a['pct'], v=[dict(text=t, read=[old], log=[], ask=[])]); print(d, round(a['pct']), 'remarks cut', a['text'].count('(heading:'), len(old))
    json.dump(S, open(F, 'w'), ensure_ascii=False, indent=1); raise SystemExit
S = J(F); now = {d: s['v'][-1] for d, s in S.items()}
if what == 'read':
    L = [d for d in S for _ in range(int(sys.argv[2]))]; [now[d]['read'].append(r) for d, r in zip(L, many(lambda d: ask('claude-sonnet-5-6', Q % now[d]['text']), L)) if r is not None]
elif what == 'mend':
    def one(d):
        v = now[d]; t = v['text']; L = []
        for r in v['read']:
            for e in r:
                q = re.sub(r'\W+', ' ', e['quote'].lower()).strip()
                if q and not any(difflib.SequenceMatcher(None, q, x['q']).find_longest_match(0, len(q), 0, len(x['q'])).size > .6 * min(len(q), len(x['q'])) for x in L): L.append(dict(e, q=q))
        A = ask(GPT, P % (D[d]['text'], t, '\n'.join('%d. %s: "%s" (%s)' % (i, e['kind'], e['quote'], e['why']) for i, e in enumerate(L, 1)))) or []; log = []; qs = []; c = collections.Counter(); fig = lambda x: set(re.findall(r'\d+', x))
        for a in A:
            if not isinstance(a, dict) or not str(a.get('n', '')).isdigit() or not 0 < int(a['n']) <= len(L): c['no such place'] += 1; continue
            e = L[int(a['n']) - 1]
            if a.get('ask'): qs.append(dict(place=e['quote'], question=a['ask'], suggestions=a.get('suggestions'))); c['question'] += 1; continue
            if a.get('leave') or not a.get('old'): c['left as it is'] += 1; continue
            old, new = a['old'].strip(), (a.get('new') or '').strip()
            if t.count(old) != 1: c['not found'] += 1; continue
            if fig(old) - fig(new) and new or fig(new) - fig(old) - fig(D[d]['text']): c['figures'] += 1; continue
            t = t.replace(old, new); t = re.sub(r'(?<=\S)[ \t]{2,}', ' ', t); t = re.sub(r'\n{3,}', '\n\n', t); t = re.sub(r'[ \t]+\n', '\n', t); log.append(dict(old=old, new=new, kind=e['kind'], quote=e['quote'], stumbled=e['why'], why=a.get('why'))); c['cut' if not new else 'changed'] += 1
        return d, dict(text=t.strip(), read=[], log=log, ask=qs), len(L), dict(c)
    for d, v, n, c in many(one, list(S)):
        old = now[d]['text']; S[d]['v'].append(v); print(d, 'places', n, c, 'words', w(old), '->', w(v['text']), 'same words %.0f%%' % (100 * difflib.SequenceMatcher(None, old.split(), v['text'].split(), autojunk=False).ratio()))
elif what == 'texts':
    ids = sys.argv[3:] or list(S); R = {'v%d|%s' % (len(S[d]['v']) - 1, d): h(now[d]['text']) for d in ids}; json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(R), sum(w(x['text']) for x in R.values()))
elif what == 'back':
    for d, win in J(sys.argv[2]).items():
        if 'A' not in re.sub(r'(\d+)([HA])\w*', r'\2', win): continue
        t = now[d]['text']; mk = [(a, e) for a, e, l in marks(t, win) if l == 'A']; L = [x for v in S[d]['v'][1:] for x in v['log'] if not x.get('back')]; n = 0; X = [(m.start(), m.end()) for m in re.finditer(r'[^\n]+(?:\n(?!\s*\n)[^\n]+)*', t)]; bad = [(s, e) for s, e in X if any(min(e, y) - max(s, x) > .2 * (e - s) for x, y in mk)]
        for x in reversed(L):
            if x['new'] and t.count(x['new']) == 1 and any(s <= t.index(x['new']) < e for s, e in bad): t = t.replace(x['new'], x['old']); x['back'] = True; n += 1; X = [(m.start(), m.end()) for m in re.finditer(r'[^\n]+(?:\n(?!\s*\n)[^\n]+)*', t)]; bad = [(s, e) for s, e in X if any(min(e, y) - max(s, z) > .2 * (e - s) for z, y in mk)]
        S[d]['v'].append(dict(text=t, read=[], log=[], ask=[], back=n)); print(d, 'taken back', n, 'of', len(L), '| marked paragraphs', len(bad))
if what != 'count': json.dump(S, open(F, 'w'), ensure_ascii=False, indent=1)
if what in ('read', 'count', 'back'):
    T = [d for d in S if S[d]['pct'] == 100]
    for i in range(max(len(s['v']) for s in S.values())):
        K = collections.Counter(); n = 0; W = 0; per = {}
        for d in S:
            if len(S[d]['v']) <= i or not S[d]['v'][i]['read']: continue
            v = S[d]['v'][i]; m = len(v['read']); per[d] = round(sum(map(len, v['read'])) / m, 1)
            if d in T: n += 1; W += w(v['text']); [K.update({e['kind']: 1 / m}) for r in v['read'] for e in r]
        if n: soft = sum(K[k] for k in SOFT); print('version', i, n, 'of the ten: places a text %.1f, unclear/jump/odd/twice %.1f, broken %.1f, per 1,000 words %.1f' % (sum(K.values()) / n, soft / n, K['broken'] / n, sum(K.values()) / W * 1000), {k: round(x, 1) for k, x in K.items()}, per)
