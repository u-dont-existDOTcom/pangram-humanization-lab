# To-do list for the product (for later)

Kept for the finished humanizer. Newest first. Research goes on in `bigger-rewriter-20261226/RESULTS.md`.

## 31 December 2026, 09:03 UTC, texts without anything of the author's own

- **Say so instead of inventing.** A statement or an essay made of general points only gets through when somebody invents a life for it. The tool says "this doesn't pass, and here is why", shows the best true version with its reading, and offers two or three questions whose answers would carry the text. An offer, never a condition.
- **Never deliver a text by its reading alone:** the 100% version of N25 had 39 faults. The list of what is made up, changed and missing belongs next to every result.

## 31 December 2026, 06:45 UTC, length

- **Length is a setting: "as long as my draft" first, "longer" as the second try.** At the draft's length 7 of 12 pass, with room for 1.6 times 8 of 12; two texts passed only longer. The user is told when the longer version is needed, and decides.
- **Show the length next to the result** (words of the draft, words of the text).

## 31 December 2026, 01:47 UTC, what the fifteen mean for the product

- **Repairs go in one by one and only stay if the text still passes.** The user sees which of his points couldn't be brought back, and can choose: the point or the pass.
- **After every edit by the user the text is read again.** One word can turn it ("phoned" to "contacted": 100 to 78).
- **Cost has to come down:** 110 credits a text. Ideas: repair the facts before the first reading; read halves only for texts that turn; stop at a text's third failed repair.

## 30 December 2026, 23:03 UTC, the walk

- **Write in steps and keep the most faithful of many tries** before anything is edited. It costs machine time and a reader, no credits, and halves the faults before the editor starts.
- **Every small change is checked against the draft before it stays**, and a refused one is made anew with the objection. Without that, 10 of 18 were wrong.
- **The editor has to ask for missing points**, not only object to wrong ones; the list of what is still missing goes to the user.

## 30 December 2026, 22:07 UTC, whose points they are

- **A user who brings his own points gets through at once**: 8 of 8 first writings, also for reports, statements and reflective pieces. A machine's points are the hard case. So the tool should ask the user early for what he himself knows or has seen; as an offer, never as a condition.
- **Show the user what passing costs.** A version that passes but leaves out points isn't shown as finished; the list of what is missing comes with it.

## 30 December 2026, 21:21 UTC, what the texts of HumanizerEval mean for the product

- **Not ready to be sold for every kind of text.** Guides, explainers and arguments get through; reports, case studies, personal statements, reflective and opinion pieces mostly don't. Either this is solved, or the tool says beforehand which kinds it can do.
- **Test on all kinds from now on**, not on guides and explainers alone. The 35 inputs of November that we haven't used are kept for the final test.
- **The last reader belongs in every text**: quality 65 to 74 by the public judging prompt, and the passing texts stay Human.
- If the first writing passes and the edited one doesn't, go on from the first writing and mend its facts one by one.

## 30 December 2026, 19:33 UTC, the last reader

- **Works as a last step:** reader names, editor mends with the smallest change, twice; then the whole text is read again. Where it turns, only the changes in the marked paragraphs go back. Every change is a log entry with its reason already (`state180.json` has the form).
- If a place turns in which nothing was changed, look at the changes before it.

## 30 December 2026, 19:00 UTC, what the second twelve new drafts mean for the product

- **A last reader before the user sees the text.** Ours passes and is true, but a first reader stumbles 12 times a text. Every place he names is mended with one small change in the log, or shown to the author as a question.
- **Nothing of our own notes may reach the text** ("(heading: familiar dinner)"); a simple check, not a question of taste.
- **Always go on from the best version**, never from the last.
- Price a text now: about 45 credits, 22 cents of machine, about two hours for twelve together.

## 30 December 2026, 16:40 UTC, what the swap and order tests mean for the product

- **Moving a paragraph is a log entry of its own** ("you name heating as the biggest consumer and begin with light bulbs"), with its reason, to be undone alone. It can bring a text through without changing a word, but only near the end, when one place is still marked.
- **The fact editor has to see the rest of the text.** Otherwise he asks for points that already stand elsewhere, and the text says them twice.
- **A reader checks every new order** before the user sees it: half of the first proposals had a place that no longer followed.

## 30 December 2026, what the twelve new drafts mean for the product

- **Always keep the best version read so far.** A section written anew can lose what was won (59 to 22 to 0%, then back to 59 with small changes). The user can go back to any version.
- **Small changes come first, new sections second.** They keep about nine words of ten, cost no machine and fit the log: each is one sentence with one reason, to be undone alone.
- **Judge the whole text, never a passage alone.** Passages that read Human alone read AI inside a text, Joel's own included.
- About three readings a text have to be in the price.

## 29 December 2026, what the night's tests mean for the product

- **The loop is the product's core:** editor reads against the draft, writer revises, editor picks, two or three rounds. Every change has its reason in the log already ([example](bigger-rewriter-20261226/example-renting-or-buying-2.md)). A paragraph that is moved is a log entry too, and can be moved back.
- **The draft is read first.** Mistakes in the author's own draft are shown to him as suggestions, not silently changed (Lisbon: 60 to 80 euros promised, 85 in the table). Questions with suggestions stay open without holding up the article.
- **Facts are never cut as commonplace** if they hold a figure, a name or a quotation. The list of what was left out is shown, and each point can be put back.
- To do: a last check for spelling and odd words.

## 28 December 2026, 21:53 to 22:16 UTC, from Joel

**4. A first reader who asks.** The tool screens for what isn't explained well, overexplained, underexplained, confusing or contradictory. What can't obviously be fixed stays as a question for the author, with some suggestions. First version: `bigger-rewriter-20261226/job61/screen72.py`, [example](bigger-rewriter-20261226/job61/example-renting-or-buying.md).
- The article works without an answer; each suggestion can be put in with one click.
- **Never make something up to pass.** If the tool can't figure out how to say something right, that isn't a fault of the system; other humanizers would probably invent something at that point, ours doesn't. Questions are counted by themselves, not as failures.
- To do: ask only about what the author's own draft leaves open, never about our writer's slips; check again after an answer has been put in.

**5. The editor sends work back to the writer**, the way people do it, instead of repairing the text himself (`job61/loop77.py`). The log shows for each passage what the editor objected to, before and after.

**Changed by the results of 28 December, 23:00:** outside points are no longer the standard way (see below at 3). The draft's own points with enough room do as well, so an outside reference is an extra the user can switch on.

## 27 December 2026, 07:07 UTC, from Joel

**1. A setting for how much the tool may explain.** AI texts say things that are no use to the reader because they aren't explained. A person says why a thing matters, and that is also the better writing. The tool then has to guess what the writer meant, which Joel finds justifiable if it is done smartly, but the user decides how far it goes.
- Proposal for the steps: *off* (nothing added), *careful* (reasons anybody can check, such as why power strips aren't chained), *free* (also what the writer probably meant).
- Never at any step: figures, sources, names or experiences the user didn't give.

**2. A log of every change, with the reason.** The user sees everything that was added, removed or said differently, and why.
- Each entry can be undone by itself with one click.
- Each entry can be revised, when the tool guessed the explanation wrong.
- To solve: a sentence next to an undone change must still connect; and one undone change can turn Pangram's verdict (home office text, 06:12 to 06:14 UTC: two small additions and one cut, 100% Human to 100% AI), so the tool should check again after an undo and say so.
- **28 December, first working version** (`bigger-rewriter-20261226/job12/mend13.py`, `again13.py`; [example](bigger-rewriter-20261226/job12/example-change-log.md)): the log holds the old words, the new words and the reason, and every entry can be undone alone. When Pangram turns after the changes, only the marked ones are taken back: 28 of 31 texts kept their fully Human reading that way. Still to do: revising an entry, and checking that the sentences around an undone change still connect.
- A first example of such a log, for Joel's own home office text: `said_differently` in `bigger-rewriter-20261226/joel-homeoffice.json` (17 additions, 2 cuts, 14 changes).

**3. A temperature for ideas and references.** How unpredictable may ideas and references get? The more average the ideas, the more has to be done to a text; now and then a rarer reference helps without changing what is said. Joel's examples in the home office text: "a separate room" to "a Feng shui master", "(the sun won't be jealous!)".
- These also go into the log and can be undone one by one.
- **28 December, where the references could come from** (`bigger-rewriter-20261226/RESULTS.md`, 14:35): points looked up in articles people have published on the subject raise the Human share from 47% to 66 to 80% on average; points a model thinks up don't. So each added point can carry its source in the log. Still to do: place them so that the text stays clear, and check every fact against its source.
- **28 December, evening** (`bigger-rewriter-20261226/RESULTS.md`, 18:10): the way that works for drafts of up to 800 words: look up a person's article on the subject, let its points be the backbone, put the draft's points in where they belong, never more than three of them in a row, at most two outside points in a row so that the length stays; then let the open model repair senseless sentences, each repair with its reason in the log. The log must show for every outside point its address, and the user must be able to take it out. Still to do: check every outside fact, more than one source for each text so that no single article is retold, and compare the finished text with the sources word for word.
- **28 December, 19:40, long articles**: written in sections of 10 to 24 points, each by itself; Pangram marks whole sections, so the tool writes only the marked section again and leaves the rest word for word. That fits a product: the user sees which section is new and can keep the old one. A length setting has to take points out (with the reason in the log), because less room for each point makes a text read as AI.

**How 1 and 3 could be trained in, not only asked for:** when the pairs are made, measure in each how many explanations and how many unexpected references the person's side has that the AI side lacks, and put the two levels in front of the source text. The user's settings then set the same two levels.

## 31 December 2026, 04:20 UTC, from the test on unseen inputs

**Length.** The delivered texts are 1.6 times as long as the drafts (`bigger-rewriter-20261226/RESULTS.md`, 04:16). The tool needs a length it keeps to (about the draft's, unless the user allows more), and the next plan needs a mark for it.

**When it doesn't pass, say so.** Three of twelve ended at 30 to 42%. The tool should show the best version with what Pangram still marks, not keep trying: after two rounds of new places a third one brought nothing.
