# Test of a published trained rewriter (HIP) on Pangram 4.2: plan, before any output

Joel, 23 December 2026, 23:26 UTC: "yes", to downloading the released 4B model to his laptop and testing it on his ten sections. This is a test of somebody else's model, not training. Why this model: [what was tried and what exists](../TRAINED-REWRITER-LEADS-20261223.md).

- **Model:** Qwen/Qwen3-4B-Base at 906bfd4b with YixuanEvenXu/Qwen3-4B-Base-HIP-adapter at cb903e69 (both Apache 2.0), run with llama.cpp on the processor, base at 8 bits. The paper ran it at 16 bits.
- **Input:** the ten sections of [wave 29](../pairs-wave29-20261223/RESULTS.md) as they stand (T17 to T26), each 100% AI by itself on 4.2.
- **Settings:** the authors' own prompt, temperature 1.0, top-p 0.95, five rounds, each round fed the last one's output, one sample a round with a fixed seed. No picking among samples.
- **Checks:** every section after rounds 1, 3 and 5, at most 60 credits. A pass is Human Written with every window High; Human with lower windows is reported apart.
- **Meaning:** every claim of the original compared with the text of each checked round, by hand.
- **What the result decides:** 7 or more of 10 Human at some round with most claims kept is evidence that a trained model of our own could pass 4.2. 2 or fewer says this recipe doesn't, and HALO is the next thing to test. In between: which part fails, detection or meaning.
- **Not for use in his articles:** the authors ask that the adapters not be used to evade authorship checks in the real world.

**Prediction:** Human (any confidence) for 4 of 10 after round 1, 5 after round 3, 6 after round 5; all High in 1, 2 and 2; about 3 claims in 4 kept after round 1 and half after round 5.
