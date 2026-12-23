# Wave 14: real pieces of the same kind for the writer to follow (plan, 23 December 2026)

Wave 13's three controls all read 100% Human: the paper's own abstract, the government's own page on hedges, the recipe as the institute published it. So no kind here is out of reach, and the fault is in how we write them. Step 6 repaired the abstract and the column. It didn't repair the recipe (about 47%) or the rule (about 76%).

Read side by side, the real recipe is a list of things and short orders ("Add pasta, and cook according to package directions. Drain."). Ours is a recipe turned into paragraphs, with every article and every amount spelled out. The real guidance answers one question at a time, says "It is a matter of judgement", and leaves things out. Ours lays every condition end to end. In both, our writer had the facts and never saw what the kind looks like. For command manuals the method has always given two real passages. For the other kinds it gave none.

**What changes (version 2 of the method, one change):** the writer also gets two real published pieces of the same kind on other subjects, from before 2022 ([real-pieces.json](real-pieces.json)). `wave_brief.py --kind`.

| ID | Kind | Subject |
|---|---|---|
| T8c | recipe | the one that failed twice, written again from the facts |
| T6c | rule explained | the one that failed twice, written again from the facts |
| U1 | recipe | a new one |
| U2 | rule explained | a new one, from another country's government |
| G5 | `git diff` on an example | step 6 on wave 13's opening, the only part that read AI |

T6c's and T8c's facts carry the corrections made in waves 12 and 13. One check each, about 18 credits.

## What the result decides

- **U1 and U2 both 100%:** version 2 stands, and the next wave is new kinds with real pieces from the start.
- **T8c and T6c pass but not U1 or U2, or the other way round:** one more pair before saying anything.
- **None:** real pieces aren't what is missing; go back to the two texts line by line.
- Also looked at: whether any writer copied words from the real pieces.
