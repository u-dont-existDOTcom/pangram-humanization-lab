import json
R = '../repo/state/generation/bigger-rewriter-20261226/RESULTS.md'; s = open(R).read()
s = s.rstrip() + '''

## 08:50 UTC, 28 Dec: choosing among 64 tries gives clearly better texts for all 40 drafts. Whether they pass is open, because Pangram signed us out

**Pangram.** At 08:28 the account in Claude's browser was signed out, with a "Verify you are human" box on the page. Nothing was read since 06:32. The texts are ready: [`checks77.json`](checks77.json) (the 12 fresh drafts) and [`checks78.json`](checks78.json) (the 28 old ones), about 355 credits together.

**The new detector's exam** (taught with this writer's own texts; the 40 texts of 06:32, none of which it had seen):

| what puts the texts in order | order with Pangram | apart (fully Human against the rest) |
|---|---|---|
| new detector | 0.54 | 0.75 |
| old detector | 0.59 | 0.77 |
| few rows of bare items | 0.55 | 0.77 |
| all three together | **0.68** | **0.82** |

So the new detector alone is no better than the old one. Together with the count of rows they know more than each alone. This mixture was put together on the same 40 texts, so the real figure will be somewhat lower; the texts waiting now are its first honest test.

**Choosing.** For each draft the best eight (fresh) or five (old) of 64 tries and their repaired versions, by that mixture, went to Claude Haiku on the plan as a careful reader; the choice weighs both. Texts that say a sentence twice are out, and a made-up life of the writer's own counts as heavily as a made-up fact.

| per article | clear (of 10) | senseless | wrong | invented | left out |
|---|---|---|---|---|---|
| bigger writer, at random (04:15) | 6.4 | 1.4 | 1.1 | 3.1 | |
| chosen, 12 fresh drafts | **7.2** | 0.8 | 0.9 | 2.0 | 2.0 |
| chosen, 28 old drafts | **7.4** | 0.5 | 0.3 | 1.2 | 2.0 |

Read by eye: the sleep and the puppy texts could go out after small edits. The job interview text has one sentence of over a hundred words and points to a resource that doesn't exist. The first choice for "AI tools and teachers" invented a teacher's diary and used a whole paragraph twice; it was exchanged. Weakest: the tea text (nine invented details).

**Taking the rows out of finished texts** (`job18/unrow21.py`, gpt-oss-120b on 28 texts that had failed): a third of the rows went, and neither detector liked them better (mean change 0.0 and -0.3). The edits also cost facts ("cellphones, tablets, and laptops" became "cellphones"). Not on Pangram yet and not promising; the rows have to be avoided while writing.

**Second look at the training notes** (`fill19.py`, all 5,673 articles): 0.6 notes put in and 0.4 taken out per article. That is little, so the notes are now about as good as this method makes them, and a new training on them alone isn't worth its price.

**Running now, on the same machine:** the writer learns from its own better tries (`job21/`). It writes 640 articles it has never met ten times each; both detectors, the rows and the open model as careful reader say which of two tries is better; then one round of preference learning. On 26 Dec such rounds took the small writer from 14 to 26 of 61 passages, but with a forum voice. So this time a try only counts as the better one if it is clear, true to the notes, free of chat words and exclamation marks, and doesn't invent a life of its own. No Pangram reading goes in. Then come 32 tries for each of the 40 drafts by the taught writer.
'''
open(R, 'w').write(s + '\n')
