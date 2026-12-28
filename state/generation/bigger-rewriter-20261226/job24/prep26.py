# a freer editor: of the draft's points only what carries it stays (up to half may go, every cut with its reason for the change log), and the person's points that fit come in. Is it the share of a person's points that decides?   python3 prep26.py
import json, re, concurrent.futures as cf
import prep24 as p
X = json.load(open('mix24.json')); F = json.load(open('mix25.json'))
CUT = """Below are the numbered points of a draft. You are its editor and will cut it down before it is written out, as a good magazine editor would. Decide for each point whether it stays.

What stays: every figure, name, date, condition, limit, warning and step a reader needs to act on; what the author himself concludes or recommends; the examples that show something.
What goes: what every reader knows before reading; what only repeats or announces another point; summaries and closing remarks; praise of the subject; the third item where two do.
Aim to cut four to five of every ten points, fewer only when the draft would lose something a reader needs.

Reply with JSON only: {"cut": [{"n": number, "why": "at most six words"}]}

DRAFT
%s"""
def one(i, x):
    A = x['A']; C = p.js(CUT % p.num(A))['cut']; return i, dict(A=A, use=x['use'], cut={str(int(c['n'])): c['why'] for c in C if 0 < int(c['n']) <= len(A)})
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(8) as ex: R = dict(ex.map(lambda z: one(*z), list(X.items()) + [('fresh|' + k, v) for k, v in F.items()]))
    json.dump(R, open('mix26.json', 'w'), ensure_ascii=False, indent=1); O = {}
    for i, x in R.items():
        q = p.G['s0|' + (i if '|' in i else 'model|' + i)]; req = re.search(r'<request>\n(.*?)\n</request>', q, re.S)[1]; n = int(re.search(r'words: about (\d+)', q)[1]); per = n / len(x['A']); d = {int(k) for k in x['cut']}
        for arm, L in (('free', p.put(x['A'], x['use'], d)), ('bare', p.put(x['A'], [], d))): O['%s|%s' % (arm, i)] = p.head(req, L, 'none', 'none', 'none', max(250, min(1500, per * len(L) * 1.1)))
        k = len(x['A']) - len(d); print(i, 'draft', len(x['A']), 'stays', k, 'person', len(x['use']), 'share %.0f%%' % (100 * len(x['use']) / (k + len(x['use']))))
    json.dump(O, open('job24/gen26.json', 'w'), ensure_ascii=False); print(len(O), 'prompts')
