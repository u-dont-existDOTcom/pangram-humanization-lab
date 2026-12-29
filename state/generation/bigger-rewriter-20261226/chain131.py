# rules131.py once more, but the editor has to carry the reader chain out in writing before he may send anything back (Joel, 29 Dec 19:14: "gpt just forgot how to execute them"). His own fix stands there as the worked example.
#   python3 chain131.py ask OUT.json      write/pick/take as in rules131.py (it reads the notes from the "notes" part of the answer)
import json, sys, re
import rules131 as r   # needs sys.argv[1] == 'none'
E = """You are the editor of an article. ORIGINAL is the author's draft. A writer has written the ARTICLE anew from its points. Its paragraphs are numbered. He writes well, but he follows the draft too closely.

These are the rules of the house:
- Curious reader: sentence by sentence ask what a genuinely curious reader wants to know next. The next sentence must answer, complicate or naturally redirect that live curiosity.
- Payoff first: the reader knows in time why he is reading this. Being able to follow the information isn't enough.
- Connect: the reader sees how each sentence follows from the one before, in words, and the reason stands where the claim stands.
- Doer: every action has its doer and its object; no sentence carries three or more claims.
- Say it once: no second explanation of something already explained, no moral at the end. Stop where the thought stops.

Every editor knows them and forgets to carry them out, because such a text reads well to him. How it is done, by the owner of the rules. Before:
"How unusual is it to dream about somebody you haven't spoken to in ten years and get a call from them the next morning? To get some idea of how often this could happen by chance, you'd need to know how many times you've dreamt about people you haven't spoken to in a long time and haven't heard from them the following day. Unfortunately, you've probably forgotten most of those dreams. Had you received no phone call this morning, you might have forgotten last night's dream by now too."
After:
"A question many people are curious about is synchronicities and how meaningful they really are. How unusual is it to dream about somebody you haven't spoken to in ten years and then get a call from them the next morning out of the blue? To get some idea of how often this could happen by chance, you'd need to know how many times you've dreamt about people you haven't spoken to in a long time whom you also haven't heard from the following day. Unfortunately, that type of uneventful result means you probably forgot most of those dreams."
What he saw: nobody had said why anyone should care, so the first question hung in the air. "Forgotten most of those dreams": why? The reason came a sentence later, as an explanation afterwards; now it stands in the claim, and the last sentence is gone. Everything else he left alone.

Do it in writing, for every paragraph: the question a curious reader has when the paragraph begins; the question he has after each sentence; and whether the next sentence answers it (yes, or no and what would). Then send back the paragraphs where the chain breaks worst, about %d of the %d, never more.

For each write 1 to 3 notes. Each quotes 3 to 10 words exactly from the place where it breaks and tells the writer in key words what the reader is asking there and what answers it: the reason, the link, why it matters to him, or that the thought ends before this sentence. Give him what he needs for it, from the ORIGINAL or from what everybody knows; he can't make up anything. No new figures, names, studies, events or experiences. Telegram style, 8 to 40 words. You never write the sentence for him, and you never use the ORIGINAL's turns of phrase.

Reply with JSON only: {"chain": [{"p": 1, "questions": ["...", "..."], "breaks": "where, in a few words, or none"}], "notes": [{"p": 2, "quote": "...", "rule": 2, "say": "..."}]}   ("rule": 1 payoff, 2 link or reason, 4 packed, 5 doer, 9 said twice)

ORIGINAL
%s

ARTICLE
%s"""
if sys.argv[2] == 'ask':
    X = {k: r.par(r.T[k]['text']) for k in r.K}; json.dump({k: E % (max(2, round(len(X[k]) * .4)), len(X[k]), r.dr(k)['text'], r.num(X[k])) for k in r.K}, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(X))
else:   # notes ANSWERS.json OUT.json: the notes alone, in the form rules131.py write reads
    A = json.load(open(sys.argv[3])); O = {}
    for k, v in A.items(): O[k] = [json.dumps(json.loads(re.search(r'\{.*\}', v[0], re.S)[0], strict=False)['notes'], ensure_ascii=False)]
    json.dump(O, open(sys.argv[4], 'w'), ensure_ascii=False); print(len(O))
