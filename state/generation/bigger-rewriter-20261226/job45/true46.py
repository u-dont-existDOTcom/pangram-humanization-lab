# are the borrowed points what the person's article says, and do the finished texts still say them right?   python3 true46.py CHECKS.json MIX.json
import json, re, sys, concurrent.futures as cf, collections
import ccheck as c
T = json.load(open('t-gh.json')); text = lambda x: x if isinstance(x, str) else x.get('text') or x.get('t') or x.get('article'); C = json.load(open(sys.argv[1])); M = json.load(open(sys.argv[2]))
P = """SOURCE is an article. NOTES were taken from it. For each note say whether the source says it: "yes" (same meaning), "no" (not in the source, or something different), "bent" (nearly, but a condition, degree, figure or cause has changed). Reply with JSON only: {"1": "yes", "2": "bent", ...} and for each that isn't "yes" add "why": {"2": "at most twelve words"}.

SOURCE
%s

NOTES
%s"""
Q = """NOTES were the basis of TEXT. Go through TEXT and list every factual statement (figure, name, date, study, quotation, claim about how something is) that is neither in the NOTES nor common knowledge an attentive reader would accept, and every one that says a note differently than it is. Opinions, advice, plain reasons and examples don't count. Reply with JSON only: {"new": ["short quote"], "changed": ["short quote -> what the note says"]}

NOTES
%s

TEXT
%s"""
js = lambda s: json.loads(re.search(r'\{.*\}', s, re.S).group(0), strict=False)
def a(i):
    E = [n for n, s in zip(M[i]['notes'], M[i]['src']) if s[0] == 'E']; r = js(c.ask('claude-sonnet-5-6', P % (text(T['person|' + i]), '\n'.join('%d. %s' % (n, e) for n, e in enumerate(E, 1))))); return i, E, r
def b(k):
    i = k.split('|', 1)[1].split('#')[0]; r = js(c.ask('claude-sonnet-5-6', Q % ('\n'.join('- ' + n for n in M[i]['notes']), C[k]['text']))); return k, r
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(8) as ex:
        n = collections.Counter()
        for i, E, r in ex.map(a, [i for i in M if 'person|' + i in T]):
            for j, e in enumerate(E, 1):
                v = r.get(str(j), '?'); n[v] += 1
                if v != 'yes': print(i, v, '|', e, '|', (r.get('why') or {}).get(str(j), ''))
        print('borrowed points against their source', dict(n)); R = dict(ex.map(b, C)); json.dump(R, open('true46.json', 'w'), ensure_ascii=False, indent=1)
        print('texts', len(R), 'new facts a text %.1f' % (sum(len(x['new']) for x in R.values()) / len(R)), 'changed %.1f' % (sum(len(x['changed']) for x in R.values()) / len(R)))
        for k, x in R.items(): print(k, x)
