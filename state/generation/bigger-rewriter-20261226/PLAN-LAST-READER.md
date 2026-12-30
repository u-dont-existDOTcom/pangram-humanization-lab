# Plan, frozen before anything is changed: can a text pass, be true and read well?

30 December 2026, 19:16 UTC. Ten of the twelve new drafts read 100% Human (`best170.json`), with 2.3 made-up statements a text. But a first reader stumbles 12.4 times a text, over people's articles 10.1 times, over the AI drafts 0.8 times (`reader170.json`). Ours are more often unclear, jump, or say something odd. Nobody can sell that. The question is whether mending brings the AI shape back.

**Texts:** the ten that pass (M02 to M11); M01 (85%) and M12 (97%) as well, counted by themselves.

**What is done** (`mend180.py`):
1. Remarks of our own note maker ("(heading: ...)", five in M07) are cut by the program, and kept out of the notes from now on (`plan170.py`).
2. The reader (Claude Sonnet, as before, he isn't told what it is) reads every text once more, so that there are two readings before. All places named in either are mended.
3. GPT-6.2 mends each place with the smallest change after which nobody stumbles: a word, a few words, at most the sentence; everything else word for word; no new fact (he has the draft); what is said twice goes; what the reader got wrong stays; what only the author can settle becomes a question with suggestions. Every change is in the log with its reason and can be undone.
4. Two new readings by the same reader. If more than a third of the unclear, jumping, odd and repeated places are left, one more round of 2 and 3 for the places named then.
5. The fact judge; Pangram on the whole texts (about 150 credits).
6. Where a text turns, only the changes in the marked paragraphs are taken back, and it is read again, twice at most.

**What counts**
- **8 or more of the 10 still fully Human at the end, and at most a third of the unclear, jumping, odd and repeated places left:** the last reader goes into the way.
- **5 or fewer still fully Human:** mending by GPT brings the AI shape back; then our own writer has to do it or be taught to write more clearly.
- Between: undecided. Told as well: how many are fully Human before anything is taken back, and the broken sentences.

**Limits:** the reader is one judge, the same before and after, and he is strict; GPT mends what Claude names, so neither judges his own work.
