# Plan, frozen before anything is written: why do reports, statements and reflective pieces fail?

30 December 2026, 21:23 UTC. On HumanizerEval's inputs our way passes with explainers and arguments and fails with a case study, two workplace reports, a personal statement, two reflective essays, an opinion piece and a science article ([RESULTS.md](RESULTS.md), 21:21). The voice setting and the formal request aren't the reason. Before anybody trains anything (about $8 and half a day), four cheap questions on first writings, without editor, one reading a text. Eight texts: N15, N16, N24, N32, N38, N40, N47, N49. *As written* they read 0, 0, 31, 100, 59, 0, 0, 50: **30% on average, 1 of 8 fully Human**.

| arm | what is different | question |
|---|---|---|
| **people** | eight articles by people of the same kinds, from before December 2022, never used for training, go through the same steps: notes, writer, first writing | Can the writer write these kinds at all, when the points are a person's? |
| **example** | the same prompt as before; in front of it, as one finished piece, the person's text of the same kind with its notes | Does he need to see one? Costs nothing in use. |
| **clean** | the remarks "fictional", "invented", "made-up scenario" are taken out of request and notes, nothing else (seven texts; N32 has none) | HumanizerEval's models were told to invent their cases and say so again and again. Do our notes make a pile of it? |
| **n24** | the same prompts, written by n24 | n24 learned from machine drafts back to people's texts. Its texts have never been read. |

**How the eight people's texts are chosen** (`kinds200.py`): from the pool gathered on 26 December, sorted then as whole and well written, not in any training file. For each of the eight the candidates of the fitting sort come in a random order (seed 200), 500 to 1,000 words; Claude Sonnet says of each whether it is of that kind; the first yes is taken. Nobody reads them beforehand.

**What counts:**
- *people*: 60% or more, or 4 of 8 fully Human: the writer can do it, the machine's points or the way they are noted are the trouble, and training on more such texts isn't the answer. 35% or less and at most 2 of 8: he can't, and training on these kinds comes next. Between: undecided.
- *example, clean, n24*: helps if the mean is 30 points or more above *as written* for the same texts, or three more texts are fully Human. An arm that helps is tried on the other five of the fifteen and then with editor and rounds.

**Watched besides:** in *example*, whether words of the example turn up in the text (eight words in a row).

**Limits:** eight texts an arm, one reading each. The same eight read 30, 22 and 23% in three versions, single texts jump by up to 100. About 230 of 411 credits, one machine for about 40 minutes. The people's texts aren't put into the repository (ids and hashes only).

**Added at 22:01 UTC, after the four arms were read and before anything more is read** (`facts200.py`, `checks202.json`). n24 reads 100, 100, 100, 100, 75, 47, 100, 100, but by our strict check it leaves out 13.6 points a text (n23: 2.6) and makes up 15.0 (n23: 6.9). So: does it pass *because* it departs from the draft? Of its eight tries for each text the most faithful one is taken (fewest made up, different and missing together); those with fewer than 29 are read: N16 (15), N47 (19), N32 (27), N24 (28), N40 (28).
- 4 or 5 of 5 fully Human: faithful tries pass too, and n24 with an editor who picks and sends back is worth the next step.
- 2 or fewer: the pass is bought with lost and invented content, and n24 is no way for us.
- 3: undecided, the two most faithful (N16, N47) decide.
