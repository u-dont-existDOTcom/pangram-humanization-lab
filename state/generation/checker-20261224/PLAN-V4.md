# Version 4: does a much stronger judge keep the claims? (frozen 24 December 2026, before any choice)

**Question.** Versions 1 to 3 failed on the judge (Qwen3.5-9B): faithful versions were on offer and it took others. If a strong judge, given the same versions, keeps every claim and the texts still read Human, the missing part is a bigger judge. If it doesn't, the rewriter or the sentence-by-sentence method is at fault, and paying for a bigger open judge would be wasted.

**Nothing is written anew.** The 872 versions of version 3 are used as they are: `v3-h.json` on Joel's laptop, sha256 `d7b292f33ff2a46db79da75c4680eb59972acba5c64b3b0807b0c6b62774eff9`.

**Judge:** ChatGPT, latest model at "Très élevé", temporary chat, personalization off. It stands in for a big judge and costs nothing beyond Joel's plan. It is not the product's judge: that has to be an open model.

**What it sees:** each source text whole, then for every sentence the versions in three groups: A, those that passed the plain-code rules; B, those refused only by the small-word rules; C, near-copies. It picks the first group that has a version changing no claim, and in that group the most natural one; or 0 for none. Then the source sentence stays. It isn't told about Pangram, about earlier picks or about results. Two chats: the six paragraphs, and the ten sections.

**Known limit:** each version was written to follow version 3's own text, so a new choice can sit less smoothly next to its neighbours.

**Second reader.** A fresh chat, which isn't told what the texts are for, gets every source sentence with version 3's and version 4's sentence as X and Y in random order, and says for each whether a claim changed. The order's hash is pushed first. My own count is written down before that and before the checks.

**Pangram 4.2:** each of the 16 texts once, 30 credits at most. A text identical to version 3's isn't sent again.

**What decides**
- At least 9 of 10 sections and 5 of 6 paragraphs Human, and no claim changed by both readers: the judge's size is the problem. Recommend a hosted open judge to Joel (it needs an account with a few dollars, which is his to decide).
- Claims kept but fewer Human: faithful choice costs the pass; next, more versions per sentence at the same judge.
- Claims still changed in more than 3 sentences: the judge isn't enough. No paid judge; next, change what the rewriter offers.

**Prediction:** 2 claims changed by my count; 9 of 10 sections and 4 of 6 paragraphs Human; 10 sentences from groups B, C or the source.
