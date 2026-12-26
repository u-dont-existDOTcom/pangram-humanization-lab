# Run 2, as it goes (26 December 2026)

Read [why whole texts fail](WHY-WHOLE-TEXTS-FAIL.md) first. Scripts: `job/`, `prep.py`, `drive.py`; everything else is on Joel's laptop in `~/claude-work/hip-test/run2` and `/mnt/hdd/home/joel/claude-train/run2`.

- **Our own detector works.** Qwen3-1.7B with a LoRA, trained on 14,940 people's texts against ChatGPT's own texts, ChatGPT's rewordings and variant A's rewrites, no Pangram reading in it. On texts held out: 1.0 against variant A on ChatGPT's own texts, 0.91 against variant A on people's posts. On variant A's texts of over 300 words that Pangram had already read, it agrees with Pangram: 0.95 (lowest stretch: 0.97; 16 Human, 13 AI). On single paragraphs much less: 0.69.
- **Baseline.** Variant A on twelve more texts that five different models wrote from a bare request (HumanizerEval's November inputs, 540 to 790 words) and two second tries: 0 of 14 Human on Pangram 4.2 (`checks2.json`).
- **Round 1** (604 pairs of its own rewrites, better against worse by our detector and by a claim check): score on N1 to N4 from -3.0 to -1.5, on the twelve others from -2.5 to -1.4. Five of the best on Pangram: 0 of 5, one of them less sure than before (`checks3.json`).
- **Round 2 failed:** too large a step, with people's own texts as the better ones. The rewriter wrote nonsense that our detector scored as human. Thrown away; the rounds go on from round 1 in small steps (`loop.sh`).
- **In the works:** pairs from ordinary people's posts (forum answers, advice, opinion), because every pair so far came from official blogs.
