# Plan, frozen before anything is cut or read: back to the length of the draft; and does "this is fiction" matter?

31 December 2026, 04:30 UTC. After the test on unseen inputs (9 of 12, [RESULTS.md](RESULTS.md), 04:16) two things are open.

**Where the length comes from** (counted, no guess): the writer was asked for 36 words a note, which is 1.3 times the draft (N02: 970 for a draft of 711). After walk and editor the twelve stood at 1.4 times. Every round of new places then asked for 1.1 times the place, and got more: N02 844 to 1,287 words, N14 1,028 to 1,405, N19 818 to 1,125.

## A. Cutting only, on the eight delivered texts that are longer than 1.2 times the draft (N02 N08 N14 N19 N22 N27 N33 N39)

An editor (GPT-6.2 Sol) may take out whole sentences or words inside a sentence; he may not write a word (`trim.py` refuses anything else). First what is said twice, announcements, summings-up, comments, explanations and examples the draft doesn't have. Then a reader names the places that no longer connect, and the strict judge the author's points that are gone; for those, sentences come back. Aim: the draft's length, at most 1.2 times. No machine.

One reading each. Texts that turn: by halves (`parts.py`), at most two readings more.
- **6 or more of 8 stay fully Human at 1.25 times or less, and at most 2 points missing on average:** cutting becomes the last step of the way.
- **3 or fewer:** cutting doesn't work; the writer has to be held to the length while he writes (needs the machine).
- 4 or 5: undecided; the writer is held to the length first and cutting is only the rest.
- Quality by HumanizerEval's prompt before and after: 5 points or more is a change. Structure is the mark to watch (58).

## B. The sentence that the text is fiction

N13, N25, N50 (best 30, 42, 36) declare the whole text to be made up. The best version of each is read once more without those sentences, nothing else changed.
- At least 2 of 3 rise by 30 points or more: the sentence matters, and the benchmark's drafts are harder than users' texts.
- None rises by 30: it doesn't; the guess is wrong.
(For the test only. In a delivered text the author's own statement stays.)

Credits: about 75 for A, 28 for B, at most 100 more for halves; 571 there. The 23 unused inputs aren't touched.
