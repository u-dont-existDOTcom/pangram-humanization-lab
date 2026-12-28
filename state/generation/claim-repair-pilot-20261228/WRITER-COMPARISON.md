# Why the current writer is Mistral, and what to compare next

The actual training job (`state/generation/bigger-rewriter-20261226/job13/job.sh`) uses **mistralai/Mistral-Small-24B-Base-2501**, not the retired commercial Mistral Small API. Rank-64 LoRA, learning rate 7e-5, 5,636 cleaned note-to-article training pairs, matched against Qwen3-14B-Base. The Dec 28 06:00 report explicitly says the larger base writer was chosen because it should hold the thread better. It has specialist training and Apache-2.0 weights that fit the existing rented-GPU workflow. No evidence it was selected in an exhaustive comparison against DeepSeek.

Historical random-try Haiku means (12 fresh drafts, 06:00 report):

| Metric | 14B, same cleaned pairs | Mistral 24B, same pairs | 24B, notes in order |
|---|---:|---:|---:|
| Clarity | 5.9 | 6.4 | 6.8 |
| Senseless | 2.3 | 1.4 | 1.2 |
| Wrong | 1.5 | 1.1 | 1.0 |
| Invented | 3.2 | 3.1 | 3.0 |
| Invented personal experiences | 1.3 | 0.6 | 0.6 |

The report also documents a more capable planning/notes editor, gpt-oss-120b; this is already a specialist writer plus stronger editor architecture. The 08:50 selected and repaired 64-try pipeline on the 12 fresh drafts reports 7.2 clarity, 0.8 senseless, 0.9 wrong, 2.0 invented and 2.0 omissions, using the historical Haiku evaluation. The newer 11:40 n21 preference-trained writer cut invented details from 2.3 to 1.5 per random article (1.2 with a shorter-length request), but clarity fell from 6.6 to 5.8 (6.4 with that request) and length rose materially. No direct qualification yet as replacement of selected n16 pipeline. These are historical figures, not pilot scores.

DeepSeek-V4.1-Flash is a sensible *stock prompted API* comparison; it is not a like-for-like drop-in for lightweight LoRA against a 24B dense base model. The vendor reports a 552B backbone, 8B/16B active parameters for input/output, plus separately described conditional memory. Ideal 4-bit raw weight size of the backbone alone is 276 GB versus 12 GB for the 24B dense model; actual training/inference resources depend on implementation, memory tiering, caches and quantization overhead. The active parameter count represents compute, not the full model size. See https://www.deepseek.com/en/news/deepseek-v4-1-flash/ and https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash. Mistral documents approx. 14 GB FP4 GPU RAM for the old 24B model, including an open base-weight release: https://docs.mistral.ai/models/mistral-small-3-0-25-01.

Official DeepSeek API docs, checked Dec 28 2026: deepseek-flash currently serves V4.1-Flash-1214. Cache-miss input $0.15–0.30/M, output $0.60–1.20/M, off-peak to peak. A hypothetical 3,000 input and 1,500 billed output tokens costs $0.00135–0.00270/attempt or $0.0864–0.1728/64 attempts, before other costs and assuming no extra billed reasoning output. Caching may reduce cost; compare measured total cost per accepted article. https://api-docs.deepseek.com/quick_start/pricing/

Recommended future comparison: same frozen source notes, candidate count, length limits and editorial rubric under (a) current fine-tuned 24B, (b) prompted DeepSeek V4.1 Flash, (c) Mistral drafting plus DeepSeek claim/source editor. Compare raw generation, then equal-budget selection and repair; score factual faithfulness, omissions, cohesion, unnecessary verbosity, invented first-person experience and actual human editor preference; include cost and time. Blind the judge and hold out articles from teaching examples. A separate API trial would require its own authorized input scope; no API call or new training was made here. Benchmark strength is not proof of superior specialist writing.
