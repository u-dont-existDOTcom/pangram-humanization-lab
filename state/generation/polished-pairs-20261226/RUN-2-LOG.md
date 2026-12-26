# Run 2, as it goes (26 December 2026)

Read [why whole texts fail](WHY-WHOLE-TEXTS-FAIL.md) first. Scripts: `job/`, `prep.py`, `drive.py`; everything else is on Joel's laptop in `~/claude-work/hip-test/run2` and `/mnt/hdd/home/joel/claude-train/run2`.

- **Our own detector works.** Qwen3-1.7B with a LoRA, trained on 14,940 people's texts against ChatGPT's own texts, ChatGPT's rewordings and variant A's rewrites, no Pangram reading in it. On texts held out: 1.0 against variant A on ChatGPT's own texts, 0.91 against variant A on people's posts. On variant A's texts of over 300 words that Pangram had already read, it agrees with Pangram: 0.95 (lowest stretch: 0.97; 16 Human, 13 AI). On single paragraphs much less: 0.69.
- **Baseline.** Variant A on twelve more texts that five different models wrote from a bare request (HumanizerEval's November inputs, 540 to 790 words) and two second tries: 0 of 14 Human on Pangram 4.2 (`checks2.json`).
- **Round 1** (604 pairs of its own rewrites, better against worse by our detector and by a claim check): score on N1 to N4 from -3.0 to -1.5, on the twelve others from -2.5 to -1.4. Five of the best on Pangram: 0 of 5, one of them less sure than before (`checks3.json`).
- **Round 2 failed:** too large a step, with people's own texts as the better ones. The rewriter wrote nonsense that our detector scored as human. Thrown away; the rounds go on from round 1 in small steps (`loop.sh`).
- **Rounds 2 and 3 again, in small steps:** no gain (-1.7 and -1.7 on N1 to N4). Too few pairs, and the newest detector gives nearly everything its lowest score, so better and worse were decided by chance.
- **New rewriter (number 20):** from the bare model, one pass over 8,003 pairs: the 3,897 old ones and 4,106 from ordinary people's posts (forum answers, advice, opinion; written up by GPT-6 Luna and Terra under six different requests; claim check with one repair). Without any round: -2.2 and -1.5, length 1.06. On Pangram the four that our detector liked best: 0 of 4, headphones no longer all High ([N2](https://www.pangram.com/history/e5a359ce-b07b-456a-a670-15c23853dd5c)) (`checks4.json`).
- **Round 21** (507 pairs, score = half the first detector, half the newest): +2.7 and +3.3, all 48 of the test texts above 0. **The first whole texts that Pangram doesn't call 100% AI** (`checks5.json`, best of three by our own detector):

| Text | Pangram 4.2 |
|---|---|
| N2, headphones | [85% Human, 15% AI](https://www.pangram.com/history/3e18d34f-0b48-459a-903a-60d683af4a64) |
| N1, electricity bill | [44% Human](https://www.pangram.com/history/48fe8870-4a9f-4d99-9f96-6842e7f0f0bb) |
| B031, wetlands | [22% Human](https://www.pangram.com/history/4ba14e1c-af74-428e-825d-d5723003e7cf) |
| N3, N4, B003, B014, B042 | 100% AI: [1](https://www.pangram.com/history/55aacb1f-2935-4ea8-a011-1a96e15510ae), [2](https://www.pangram.com/history/c424c670-3d84-4ce6-b4e3-b3f09150c266), [3](https://www.pangram.com/history/e82ca5f2-8a59-4b1b-a53d-fd6dbcd8225d), [4](https://www.pangram.com/history/72cae5a0-dee2-4b88-b86a-2a517ef0980f), [5](https://www.pangram.com/history/b77469ad-6653-4cac-aac1-75a4d7745ae8) |

  **It pays for it with the facts:** nearly 9 claims different in the better ones of a pair, an invented "As an electrician myself", an answer to a question nobody asked, broken English. So from round 22 on, all eight tries at a text are checked, and claims and broken sentences count much more; a score above that of people's own texts earns nothing.
- **Joel's Porto paragraph, second version** (07:31 UTC), without the added facts: [Human, High, 121 words](https://www.pangram.com/history/f371fc65-0bc3-4703-82e7-b5c6d020024e). What still differs from ChatGPT's: "a glass of local wine" became "a chalice of Porto wine", and "talented" and "famous" are his. So both paragraphs can be passed with the points kept.
