# an editor that works the way Joel does (his own words and eight of his edits as examples). Input: number 47's rewrites that read 0%, and the drafts themselves. Claude Opus by command line; a test of the direction, no training text.
import concurrent.futures as cf, json, re, sys
import ccheck as c
F = '../repo/state/generation/bigger-rewriter-20261226/'; P = {(p['lane'], p['id']): p for p in json.load(open(F + 'joel-pairs.json'))}; J = json.load(open(F + 'joel-B041.json')); nb = json.load(open('job/tests-nb.json'))
EX = [P[k] for k in (('neuro-de-armoring', 'W-P69'), ('neuro-de-armoring', 'W-P30'), ('neuro-de-armoring', 'W-HTPTOP'), ('somatic-therapies', 'A2'), ('hearthwork', 'T6'), ('neuro-de-armoring', 'W-P48'), ('neuro-de-armoring', 'W-W12'))]
tidy = lambda t: re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
ex = ''.join('\n--- EXAMPLE %d, BEFORE ---\n%s\n--- EXAMPLE %d, AFTER ---\n%s\n' % (i + 1, tidy(a), i + 1, tidy(b)) for i, (a, b) in enumerate([(p['before'], p['his']) for p in EX] + [(J['ours'], J['v3'])]))
T = """You are a good editor. Below are eight texts before and after one editor's hand, then a text for you. Edit it the way he does.

What he says about his edits: "any good editor would have cut them"; useless or contradictory details go; "you had some redundancy, ideas were broken up, and islanded"; "you made the same mistakes as always, not connecting ideas and bringing the payoff first, not being clear, even contradictory"; "your version was scattered, and the connections were unclear"; "removed overcompletion"; "way bloated and failing clarity and point-first flow"; "it just needs to make sense".

So, reading as somebody who wants to use the text: find what it is really telling the reader and put that first; bring together what belongs together and say it once; let every sentence follow from the one before, so that the reader knows why it comes now; make unclear references exact; cut what is useless, obvious, contradictory, or only there to be complete, also whole paragraphs, invented examples, summings-up and polite closings. Everything the reader needs stays, with the right degree of certainty. Add no fact, example, experience or opinion of your own; a few words that connect or explain are fine. Keep his plain, slightly loose way of writing; don't polish it. Reply with the edited text only.
""" + ex + "\n--- YOUR TEXT ---\n"
R = {**json.load(open(F + 'checks16.json')), **json.load(open(F + 'checks17.json'))}; S = {}
for k in ('N3', 'B003', 'B014', 'B018', 'B019', 'B020', 'B027', 'B036', 'B042', 'B045'):
    S['ed47|' + k] = [v['text'] for q, v in R.items() if q.startswith('once2|%s#' % k)][0]; S['eddraft|' + k] = nb[k]
def one(k): return k, c.ask('claude-opus-5-6', T + S[k]).strip()
with cf.ThreadPoolExecutor(10) as ex_: O = dict(ex_.map(one, S))
json.dump(O, open('editor-out.json', 'w'), ensure_ascii=False, indent=1)
import hashlib; json.dump({k: dict(text=v, sha256=hashlib.sha256(v.encode()).hexdigest()) for k, v in O.items()}, open(F + 'checks24.json', 'w'), ensure_ascii=False, indent=1)
for k, v in O.items(): print(k, len(S[k].split()), '->', len(v.split()))
print(O['ed47|B003']); print('-----'); print(O['eddraft|B019'])
