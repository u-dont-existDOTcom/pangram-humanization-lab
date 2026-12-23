# Writing method, version 1 (23 December 2026)

**Replaced by [version 2](WRITING-METHOD-V2.md).** Kept as the version wave 12 measured.

What waves 7 to 11 left standing, written down so that it can be tested as one thing and changed on evidence. It covers non-fiction from facts. It isn't Joel's article workflow, which has its own rules in joel-articles.

1. **Take the facts from one real source and check each one.** Open the source, or run the command. Keep its odd details and its gaps. Never fill a gap. Facts a model makes up read AI whatever the brief, the writer or the style of the notes ([wave 10](../state/generation/note-style-wave10-20261223/RESULTS.md), [wave 11](../state/generation/real-sources-wave11-20261223/RESULTS.md)).
2. **Brief one fresh writer** (`scripts/wave_brief.py --v1`): who reads it and what for, the numbered facts, the limits, Joel's two corrections as the only examples, and one sentence on cases: where one thing depends on another, give each case and what happens in it. For a command reference add two real manual sections and `--describe-program`.
3. **Give it to one fresh reader** who only says what would stop them. Don't tell them what it is for beyond their own role.
4. **Check the facts both ways yourself.** Repair only what would stop the reader or what is wrong.
5. **Write down the prediction, push the text, check it once.**
6. **If it's mixed,** mark the stretches that read AI. A fresh reader asks the questions they leave. Answer those from the source or by running the thing. A fresh writer rewrites only the marked stretches from the answers. It took `xargs` from about 67% to 100% Human, and `git diff` only from about 45% to 52%.

Record under a version number. A change to any step is a new version, and is tested on subjects that weren't used to find it.
