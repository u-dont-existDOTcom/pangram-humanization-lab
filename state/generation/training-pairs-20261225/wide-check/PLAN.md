# Wide check on Pangram 4.2, in the web app (25 December 2026)

Joel, 19:28 UTC: "i opened pangram on ur browser with 3000 credits". 81 texts, about 311 credits, each text once. [The exact texts](checks.json) were fixed and pushed before any reading. The readings are for judging the method and choose no training pair.

| Group | What | Texts | Expected |
|---|---|---|---|
| ten | Variant A on ten of Joel's sections, at 1.0, 0.8 and 0.6 | 30 | Human: 10, 9 and 7 of 10 |
| person | Posts kept apart from training, as their authors wrote them | 10 | 10 Human |
| luna | The same, reworded by GPT-6 Luna for the pairs | 8 more | none "AI Generated" |
| A-luna | Those, rewritten by A | 8 more | 8 Human |
| points | Luna composes from a person's points in mixed order | 5 more | 1 "AI Generated" |
| A-points | Those, rewritten by A | 5 more | 5 Human |
| topic | Luna with nothing but a subject | 8 more | 8 "AI Generated" |
| A | K2b, K5a (the published rewriter passes), E09, E07 (it mostly doesn't) | 4 | K2b and K5a Human |
| B | N1, N3, N4 by variant B | 3 | none Human |

"More": beside the ones read at 18:30 to 18:41 UTC. Rewrites of the eight topic texts by A follow in a second list; expected: 1 of 8 Human.

**What would overturn today's explanation** (Pangram reacts to who chose the content): several topic texts not read as AI, or several luna or points texts read as "AI Generated".

The posts and their rewrites are under the licences given with each address in the file.
