# Version 5: do more versions give a faithful one? (frozen 24 December 2026, before any is written)

**Question.** With a strong judge no claim changed, but for 29 of 83 sentences the rewriter had offered no faithful version, or only a near-copy, and three texts, mostly source or near-copy, went from Human to AI. If more tries give a faithful version for most of them and the texts then read Human, the method works and only costs more tries. If they don't, sentence by sentence with this rewriter has reached its limit.

**Sentences (29):** those where version 4 kept the source or took a near-copy: P05M-2, P05M-5, P06M-4, P07M-1, P07M-3, P10M-3, P12M-3, P12M-6, P12M-7, T17-2, T18-2, T18-5, T18-6, T19-3, T19-5, T20-1, T20-2, T20-5, T20-7, T21-1, T21-3, T22-2, T22-3, T23-2, T23-3, T24-1, T25-1, T25-2, T25-3.

**Versions.** The same rewriter on Joel's laptop, alone (no local judge). 32 new versions of each: 16 at temperature 0.8 and 16 at 1.0, with new seeds (`v5|text|sentence|number`). The text so far is version 4's, not version 3's, so a new sentence should sit better next to its neighbours. Same plain-code rules, same near-copy limit (0.75). Script: [v5.py](v5.py). It runs in a unit capped at 12 GB, only while the laptop is quiet, and ends by itself after 10 hours.

**Judge.** As in version 4: ChatGPT, latest model at "Très élevé", temporary chat, personalization off, the same instructions, one chat for paragraphs and one for sections. It sees the whole source text, then each sentence with only its new versions in groups A and B; near-copies are left out. When it finds none, version 4's sentence stays.

**Second reader.** As in version 4: a fresh chat, blind, every sentence of version 4 and version 5 as X and Y in random order, the order's hash pushed first. My own count before that and before the checks.

**Pangram 4.2:** each text that changed, once; 30 credits at most.

**What decides**
- At least 9 of 10 sections and 5 of 6 paragraphs Human, and no claim changed by both readers: the method works with a strong judge. Next, two texts of 600 to 900 words the same way, and put a hosted open judge to Joel.
- Fewer than 15 of the 29 get a new faithful version: more tries aren't the way. Next, give the rewriter two sentences at a time.
- 15 or more get one but the texts still fail: look at which sentences read AI, and whether faithful versions stay too close to the source.
- Claims changed by both readers in more than 3 sentences: the first result was luck; repeat the judge before anything else.

**Known in advance:** P08M has none of the 29 sentences, so it stays 100% AI, and 5 of 6 is the most the paragraphs can reach.

**Prediction:** 19 of 29 get a faithful version that isn't a near-copy; 9 of 10 sections and 4 of 6 paragraphs Human; 1 claim changed by my count.

## Choices and claims counted before the second reader and before the checks (24 December 2026, 15:46 UTC)

The judge was ChatGPT's latest model at "Très élevé" in two temporary chats, personalization off. Prompts in [v5-judge-packets.json](v5-judge-packets.json), versions in [v5-versions.json](v5-versions.json), choices in [v5-choices.txt](v5-choices.txt), sentence by sentence in [v5-picks.json](v5-picks.json), texts in [batch-v5.json](batch-v5.json). The laptop's output, `v5-h.json`, has sha256 `039984ae9e3f5501644510eeb7566a0cb0bc27fb121392609092fb2882eadb8e`.

**One slip:** the paragraphs packet was sent twice. The first chat's tab was replaced by a new page seconds after sending and couldn't be reopened. Nobody saw an answer from it; the same packet then went to a fresh chat.

**What it chose:** a new faithful version for **21 of the 29** sentences, all from group A; none for P10M-3, T17-2, T18-5, T19-5, T20-7, T23-2, T24-1 and T25-2. Eleven texts change; P08M, P10M, T17, T24 and T26 stay as in version 4 and aren't sent again.

Counted by the watcher session (Claude), which knows the source and which version is which. Only the 21 new sentences; the other 62 are version 4's and were counted there.

- **Changed: none.**
- **Slight (6):** P05M-5 "primarily documented in" (mostly shown in), and "though" is gone; P12M-6 "your mind blank" (the source leaves open what is blank); T20-5 "be effective" (actually work), "right back" is gone; T21-1 "your fear" (some fear); T25-1 "the financial problems" (the mess you're in); T25-3 "even the smallest of promises" (even a small promise).
- **Clumsy but not broken:** T20-5 "then you are where you started"; P05M-2 has single quotes, also around "downshift", where the source has none.
- Every figure and name is right.

The second reader's packet is [v5-second-packet.json](v5-second-packet.json); the hash of its order is in [v5-second-order.sha256](v5-second-order.sha256), pushed before the packet is sent.
