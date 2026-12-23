# What real command manuals do that ours don't (23 December 2026)

Compared: the real GNU `uniq` and `wc` sections (C1, C2, 100% Human) against our `uniq` guide (wave 6 MT), `wc` reference (wave 5 M1, slightly shortened) and `git diff` section (A1), all 0% Human. The first two pairs share their facts, so what differs is the writing.

I wrote my reading down before seeing the second one. The second reader was a fresh ChatGPT chat, given the texts as "group X" and "group Y" and not told which was real, or that a detector was involved.

| | Real | Ours | Who saw it |
|---|---|---|---|
| Who acts | The program: "uniq writes the unique lines", "wc prints one line of counts for each file" | The reader with a goal, once per command: "To see changes that you have not yet staged, use git diff", "To disregard differences in case, use -i" | both |
| What an option's sentence is | A bare order to the program: "Skip n fields on each line", "Print only the byte counts" | The reader's goal, the command, then the result, in one sentence | both |
| Each option | Readable alone. The rule about short lines is said twice, once under -f and once under -s | Shared rules pulled together after the options: "If you specify both, the fields are skipped first. Lines too short for the requested skips…" | second reader |
| Reasons | Said where the user could get caught: "so you should not depend on a particular field width" | The rule without the reason: "field widths vary" | me |
| After a command | Goes on to the next fact | Says what the result is again: "The resulting summary includes a graph." | me |

The second reader weighed the reasons row too and dropped it, because our texts also explain some consequences. It is the weakest of the five.

This is a reading of five texts, not a rule. Our physical how-tos (the kettle, Apple Preview, Firefox export) are written around the reader's goal and read Human or mostly Human, so goal-first writing is not a fault everywhere.
