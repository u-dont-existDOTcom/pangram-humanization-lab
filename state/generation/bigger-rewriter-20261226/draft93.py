# Joel, 28 Dec 21:53: screen for what is badly explained, over- or underexplained, confusing or contradictory; what can't be settled stays as a question to the author with suggestions. Here on the draft itself, before anything is written.   python3 draft93.py ask OUT.json | show ANSWERS.json
import json, re, sys, collections
from screen72 import made_up
D = json.load(open('job18/drafts18.json')); F = json.load(open('fresh60.json')); T = {k: x['text'] for k, x in F.items() if k[0] in 'HK'}; T.update({k: (t if isinstance(t, str) else t['text']) for k, t in D.items() if k.startswith('model|cc-')})
Q = """You are the editor of the draft below. It will be written anew, so wording doesn't matter; what it says does. Read it as an attentive reader who wants to use or believe it, and list what stands in his way:
contradictory: two places that don't agree, or a rule and its own example that don't fit
confusing: a reader can't tell what is meant
underexplained: a claim, term, figure or advice stands there without the reason, the how or the meaning, so that the reader can't use it
overexplained: what everybody knows is explained at length, or something is said again
badly explained: the reason isn't one, or the example shows something else

Only what would really stop a reader; most drafts have two to six such places, some none. For each decide:
- the draft itself or common knowledge settles it: say in key words what has to be said (or that it goes) under "repairs"
- only the author can settle it (what he meant, which of two he recommends, a fact or experience of his own): put a question to him under "questions", with two or three finished sentences he could choose from. Never a made-up fact in them; [brackets] for what only he knows. Never ask about something the reader doesn't need.

Reply with JSON only: {"repairs": [{"quote": "3 to 10 words from the draft", "kind": "...", "say": "..."}], "questions": [{"quote": "...", "kind": "...", "why": "what stands in the reader's way, at most 25 words", "question": "...", "suggestions": ["...", "..."]}]}

DRAFT
%s"""
if sys.argv[1] == 'ask': json.dump({k: Q % t for k, t in T.items()}, open(sys.argv[2], 'w'), ensure_ascii=False); print(len(T))
else:
    A = json.load(open(sys.argv[2])); C = collections.Counter(); O = {}
    for k, v in A.items():
        try: x = json.loads(re.search(r'\{.*\}', v[0], re.S).group(0), strict=False)
        except Exception: C['unreadable'] += 1; continue
        for q in x.get('questions', []): q['suggestions'] = [z for z in q.get('suggestions', []) if not made_up(str(z), T[k])]
        O[k] = x; C.update('repair ' + r['kind'].split()[0] for r in x.get('repairs', [])); C.update('question ' + r['kind'].split()[0] for r in x.get('questions', [])); C['questions'] += len(x.get('questions', [])); C['repairs'] += len(x.get('repairs', []))
    json.dump(O, open('draft-questions93.json', 'w'), ensure_ascii=False, indent=1); print(len(O), 'drafts', dict(C)); n = 0
    for k, x in O.items():
        for q in x.get('questions', []): print('\n?', k, q['kind'], '| “%s” |' % q['quote'], q.get('why'), '\n ', q['question'], '\n   * ' + '\n   * '.join(q['suggestions'])); n += 1
        if n > 14: break
