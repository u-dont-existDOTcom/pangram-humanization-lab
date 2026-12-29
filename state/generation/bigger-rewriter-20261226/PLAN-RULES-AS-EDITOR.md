# Plan, frozen before writing and reading: Joel's rules as the editor's notes, our writer as the one who revises

29 December 2026, 18:32 UTC. Joel asked at 18:25: "Is the editor loop not using my humanizing rules? When gpt uses them it usually passes pangram. And when it doesn't pass, and i teach it, it always learns the same rules that are already there which it forgot to use."

**It isn't.** The editor of `loop90.py`/`loop92.py` looks for six things: said differently, made up, confusing, contradictory, under- or overexplained, badly explained. None of the rules for passing (joel-articles, `rules/TREE.md` and `tools/humanization/clause_audit_brief.md`) are in it.

**What is on record about GPT with the rules**

| | Pangram | fully Human |
|---|---|---|
| ChatGPT, version 3 of the method, 20 locked subjects ([wave 21](../locked-test-wave21-20261223/RESULTS.md)) | 4.1 | 17 of 20 |
| the same twenty texts ([wave 27](../emulate-wave27-20261223/RESULTS-AB.md)) | 4.2 | 1 of 20 |
| GPT 6.3 Astra with Joel's article rules, ten AI drafts ([wave 27](../emulate-wave27-20261223/RESULTS-C.md)) | 4.2 | 0 of 10 |
| four GPT models with a short form of the rules, one of them also by way of speech ([wave 28](../writer-wave28-20261223/RESULTS.md)) | 4.2 | 0 of 10 |

There GPT wrote the sentences. **Never tried:** GPT holds the rules and only says where they are broken; the sentences come from our trained writer.

**A blind reading first** (`rules116.py`, GPT-6.2 Sol, no detector used): the 26 texts of the crossing against eleven of the rules, sentence by sentence, without saying where they come from. It found about the same number of faults everywhere: 6.8 in 100 words in the texts with a person's points (12 of 13 pass), 6.4 in the model's that were caught, 5.7 in the model's that passed. Inside the model's texts: 6.7 where Pangram marks, 5.7 where it doesn't. Rule by rule only two lean the expected way clearly, on few places: "marches like a manual" 0.28 in marked stretches, 0.15 in unmarked ones, 0.12 with a person's points; "says it twice" goes the other way (0.75, 0.71, 1.35). So a reader who applies every rule to every sentence flags everything. He has to choose.

**The test** (`rules131.py`): the 13 texts with a model's points (n22, `checks126.json`: 4 of 13, 62%). The editor sees draft, text and rules, and sends back only the paragraphs where a reader loses most: 89 of 215, 168 notes (link 51, reason 38, payoff 23, packed 17, doer 17, march 15). The writer on the machine (n24) revises, 8 tries a paragraph; the editor picks. One round, one Pangram reading a text, about 135 credits.

- **9 or more of 13 fully Human:** the rules belong in the loop, before the check of the facts. **6 or fewer:** they don't help in this form. 7 or 8: undecided.
- For comparison: three rounds with the fact editor took the 24 drafts from 15 to 11.
- Limits: the reviser is n24, the first writing is n22's; small numbers; the rules were shortened to eleven lines.

**Added at 19:21 UTC, before writing and reading:** a second set of notes for the same 13 texts (`chain131.py`): the editor first writes the reader's questions down sentence by sentence, with one of Joel's own fixes as the worked example; 89 paragraphs, 165 notes. Same writer (n24), same picking, same marks. It is read first; the set above only if credits are left. If either set is read, both results are reported.
