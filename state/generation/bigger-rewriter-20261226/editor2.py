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
S = {'eddraft|' + k: nb[k] for k in ('N1', 'N2', 'N4', 'B007', 'B031', 'B041')}
def un(t):
    try: return max((v for v in json.loads(re.search(r'\{.*\}', t, re.S).group(0), strict=False).values() if isinstance(v, str)), key=len).strip()
    except Exception: return t.strip()
T = T.replace(ex, ''.join('\n--- EXAMPLE %d, BEFORE ---\n%s\n--- EXAMPLE %d, AFTER ---\n%s\n' % (i + 1, tidy(p['before']), i + 1, tidy(p['his'])) for i, p in enumerate(EX))) if False else T
def one(k): return k, un(c.ask('claude-opus-5-6', T + S[k]))
with cf.ThreadPoolExecutor(6) as e: O = dict(e.map(one, S))
A = json.load(open('editor-out.json')); A.update(O); json.dump(A, open('editor-out.json', 'w'), ensure_ascii=False, indent=1)
json.dump({k: v for k, v in A.items() if k.startswith('eddraft|')}, open('t-ed.json', 'w'), ensure_ascii=False); print({k: (len(nb[k.split('|')[1]].split()), len(v.split())) for k, v in A.items() if k.startswith('eddraft|')})
