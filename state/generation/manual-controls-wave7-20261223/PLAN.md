# Wave 7: are manuals failing because of our writing, or because of the detector? (plan, frozen 23 December 2026)

**Coordinator:** Claude. **Writers and readers:** fresh ChatGPT temporary chats with personalization off (no memory, plugins, custom instructions or project history). **Pangram:** run only by the coordinator, one check per exact text. Joel approved this split on 23 December 2026 ("i can use claude to coordinate them"; "you can do the pangram checks for it").

## Why this wave

Letters, minutes, notices, archival notes, features, synthesis and most scenes now read 100% Human within one or two tries. Manuals don't: of eight model-written manuals, five read AI Generated, one mixed, one Mostly Human, one Human. Waves 3 to 6 changed the purpose, the format and the source, and each time wrote another manual the same way. Two things were never done:

1. No real manual written by people before AI tools was ever checked. If those read AI too, the detector has a problem with this kind of text and rewriting ours is wasted work.
2. The writers were never shown a real manual. Their teaching examples were Joel's therapy, abstract, news and warehouse-notice corrections.

This isn't a way round wave 6's reserved text (MR). MR's bytes are not checked here.

## Stage A: real manuals (at most 5 checks)

| ID | Real text | Pairs with our failed manual |
|---|---|---|
| C1 | GNU coreutils 8.32 manual (March 2020), `uniq` section, from its heading through option `-d` | wave 6 MT (0% Human) and MR (not measured), same facts |
| C2 | GNU coreutils 8.32 manual, `wc` section, from its heading through option `-L` | wave 5 M1 (0% Human), same facts |
| C3 | Library of Congress, The Signal, 27 March 2014, "Step 2: Set Scan Properties", whole section | four-genre wave M (69% Human), same facts |
| C4 | US federal physical-work instructions, before 2021, chosen by a fresh chat that isn't told any result | wave 3 M3 and wave 4 M1 (0% Human), same kind of job |
| C5 | US federal desk or stockroom procedure, before 2021, chosen by the same chat | wave 4 M2b (0% Human), same kind of job |

The texts are not edited, only unwrapped from their page layout. A real text that reads AI is a finding about the detector, not a reason to change the text.

**What the result decides**

- At least four of five 100% Human: our manuals differ from real ones in the writing. Go on to stage B.
- Two or fewer 100% Human: the detector can't be trusted on this kind of text. Stop rewriting manuals for it, record that, and skip stage B.
- Three: stage B only for the kinds whose real text reads Human.

## Stage B: does showing real manuals help? (at most 4 checks)

Two new subjects, chosen with fixed facts by a second fresh chat that isn't told any result: A, a small software feature or command; B, a physical maintenance or troubleshooting job. For each subject two fresh chats write from the same facts and the same brief:

- **Arm 1 (current way):** the brief plus the two nearest corrections Joel made (the Norwick notice and the research abstract).
- **Arm 2 (real examples):** the same, plus two real manual passages from stage A that read Human. No example shares its subject with the piece.

One separate fresh chat reads each piece cold, then checks it against the facts both ways. Only faults a reader would hit are fixed, by the same writer, before any check. No version is picked by its score, and no piece is checked twice.

**What the result decides:** arm 2 Human where arm 1 is AI, on both subjects, makes "show the writer real examples of the genre" the way to write in a genre that stalls, to be tested next on new subjects. No difference means the examples don't carry over, and the next step is a side-by-side reading of a real and a failed manual, with one paragraph for Joel to correct.

## Limits

At most 9 checks. Small, hand-picked development samples, not a rate for all manuals. Well-known texts such as the GNU manual may be familiar to the detector, which would make them read Human for a reason that has nothing to do with the writing; C3 to C5 are there partly for that. Everything the chats write is labelled model-written.

## Stage C, added 23 December 2026 at 01:15 UTC, after stages A and B and before any stage C draft (2 checks, so 11 in all)

Stage B left one case open: `git diff` read 0% Human the current way and about 34% Human with real manuals shown. [The side-by-side reading](SIDE-BY-SIDE.md) names a difference that can be written to: real command manuals describe what the program does, ours take the reader through goals. Two more fresh chats write with that said in the brief, everything else as in arm 2:

- **A3:** the same `git diff` facts. Real passages shown: `uniq` and `wc`.
- **U3:** the `uniq` facts frozen in wave 6 (U01 to U11), whose guide MT read 0% Human. Real passages shown: `wc` and the scanning guide, never the real `uniq` section.

Both are known failures, so a pass shows the change can work, not how often. If both read Human, the next step is new command subjects. If neither does, one paragraph goes to Joel to correct.
