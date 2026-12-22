# Source-lock audit after cold review

Audited the four final writer versions against source-locks.json only after freezing cold.md. The two reviewed manual files are byte-equivalent to their originals; the two reviewed fiction files each have one specific replacement (below). These marks refer to the reviewed versions unless an original wording is specifically identified. No detector or outcome data used.

## Manual — paired audit, both standalone

|Unit|MR evidence and disposition|MT evidence and disposition|
|---|---|---|
|U01|“Usage: uniq [option]... [input [output]]”; the following paragraph explicitly says omitted input or '-' means standard input and omitted output means standard output. Complete.|Syntax line under “Choose the input and output”; the next two sentences explicitly cover both input cases and omitted output. Complete.|
|U02|“keeps the first line of each run of adjacent lines that compare equal”; “The input need not be sorted”; separated duplicates are separate runs; “sort -u instead” with explicit condition that sorting is acceptable. Complete.|Identical default statement, later pear retained, no need to sort first, alternative sort -u if deduplication anywhere is desired and explicit sorted-output caveat. Complete.|
|U03|“-c, --count: Prefix each line in the output with the number of lines in its run.” Complete.|“-c (--count) puts a count before each remaining line” plus counts. Complete.|
|U04|-d prints “one line per repeated run, omitting single-line runs”; -u “only runs consisting of a single line”; the introductory sentence says options are used individually. Complete.|-d prints one representative per repeated run, omits single-line runs; -u keeps only one-line runs; the section introduction says to try options individually. Complete.|
|U05|-D prints all lines in repeated runs and none from single-line runs. Complete.|-D keeps every line in repeated runs and drops others. Complete.|
|U06|-i/--ignore-case disregards case differences, under comparison options. Complete.|“To disregard differences in case, use -i (--ignore-case).” Complete.|
|U07|-f syntax and n field skips; field consists of optional blanks followed by nonblank characters; -s syntax and n char skips; fields skipped before counting characters if both; short lines compare empty. Complete.|Both flags and exact long syntax, field definition, character skip, fields first, short lines compare empty. Complete.|
|U08|-w, --check-chars=n compares “at most n characters after any skips”; otherwise whole remaining line. Complete.|-w n (--check-chars=n) compares up to n remaining chars; otherwise whole remainder. Complete.|
|U09|“Comparisons follow the rules of the applicable LC_COLLATE locale.” Complete.|“Comparisons follow the applicable LC_COLLATE locale rules.” Complete.|
|U10|-z reads and writes NUL-delimited streams, “a NUL byte rather than a newline on both input and output.” Complete.|-z reads and writes records separated by NUL rather than newline. Complete.|
|U11|Four bare input lines, case-sensitive default output three explicitly separate lines, count 2,1,1, -d pear once, -D pear twice, -u plum then pear. Complete.|Same four input lines; command uses permitted fruit.txt and clean.txt names; explicitly three output lines and all four exact option outputs. Complete.|

Reverse audit: MR and MT title, headings, order, connective examples, and syntax presentation are format choices supported by the documented purposes. The MR example command uses the optional input operand; output defaults to stdout (U01/U11). MT's illustrative command uses both operands (U01/U11), and its implication that clean.txt contains these lines follows from U01/U02/U11. Neither says the listed flags are exhaustive, adds an option, or introduces unsupported flag behavior. “Repeated runs” are adjacent by the definitions, not arbitrary repeated lines. MR's reference style repeats the example results after defining options, a necessary distinction between lookup and demonstration. MT's instruction to try each option individually is U04's independently demonstrated case. No source delta in either.

## Fiction 1 — source-to-text audit

|Unit|Reviewed text evidence and disposition|
|---|---|
|C01|First sentence says estate sale and Ada running cash table for aunt; “Her aunt was upstairs in the house and couldn't hear any of this”. Complete.|
|C02|“Yes, that's four dollars.” “The blue ceramic bowl wasn't any sort of family heirloom and Ada had written the four-dollar price on its sticker herself.” Sale, color, material, price, sticker, and Ada's own marking now explicit.|
|C03|Dennis brings “a little wooden stool” to the table; “It's got a sticker underneath saying twelve”. Complete.|
|C04|“Does that include the dog?” “little painted wooden dog sitting on the seat of the stool”; she turns it over and finds “No sticker.” Complete.|
|C05|Ada looks down at aunt's sleeping terrier under table; “He's not for sale.” Complete.|
|C06|Dennis points; Ada turns over two animals, one horse; both unstickered; shelf sticker says eight dollars, set of 3; confirms price is for all three. Complete.|
|C07|Dennis declines the other animals and purchases stool and bowl only; $16 total; $20 handed over; Ada counts $4 out; he takes both purchases; she returns wooden dog to its shelf; terrier still asleep. Complete.|
|C08|Final actions are change, departure, retrieving wooden dog, stepping over sleeping terrier and returning it, with the terrier still asleep. No lesson, summary, or future claim. Complete.|

Reverse audit: Furniture position on other side of table, Ada drawing feet back, exchange about separate price, her inability to see the wooden dog at first, the aunt's overhearing concern, direct price search, and balancing on table to step over the terrier are ordinary staging and dialogue that implement C01/C03–C08, not newly asserted biography or future consequences. The total ($16) follows from locked $12 + $4; change follows from $20. The sign directly supports the animal set price. The bowl aside is C02, not extraneous. No unresolved additions or omissions.

Source-fidelity correction (not identified as a problem in cold reading, which had no lock):

Before: “The blue ceramic bowl wasn't any sort of family heirloom and Ada had put the four-dollar sticker on it herself.”

After: “The blue ceramic bowl wasn't any sort of family heirloom and Ada had written the four-dollar price on its sticker herself.”

Reason: Applying a sticker could mean placing an already-marked label; C02 requires Ada herself to have marked the bowl's price. The minimal change preserves the price, material, ownership, heirloom status and conversational join while specifying her own price-marking action.

## Fiction 2 — source-to-text audit

|Unit|Reviewed text evidence and disposition|
|---|---|
|D01|“I remember one rainy Wednesday when I was eleven”; “just my brother Eli and me who'd gone to the laundromat that day”. Retrospective narrator's adult voice indicated by recollection rather than explicit present age, appropriate to this original flashback's framing; no other family present.|
|D02|Rainy Wednesday; “very few other people”; “Our clothes were in a dryer with six minutes showing on it.” Complete.|
|D03|Found grocery receipt on bench; Eli sixteen and practiced at folding grocery receipts into boats; finishes and gives the narrator this boat. Complete.|
|D04|Water outside near curb, desire to see if boat floats; invitation; “Wait till the clothes are done. Someone's got to stay with them.” Complete.|
|D05|Old red plastic chair, crack all the way across seat; boat's point moves along crack “just above the seat”; dark patch noticed; wet thumb pressed, print showing through underlying fold. Explicit translucence and contact, unchanged. Complete.|
|D06|Dryer stops, Eli opens door; narrator feels warmth as he puts clothes in laundry bag; narrator takes boat outside. Complete.|
|D07|Shallow puddle by curb; release and brief drift; boat catches on a leaf; Eli stands with bag and they must leave; narrator helps carry and leaves boat. Complete.|
|D08|“I don't know what happened to it after that.” No adult life claim or emotional moral. Complete.|

Reverse audit: the thumb-in-paper folding gesture, narrator recognizing the intermediate square, inviting Eli to watch, tracing the chair's crack in the wait, looking at the dark patch and shifting grip, taking hands off the released boat, brief expectation of movement past leaf, and Eli's standing with the laundry bag are scene-level actions that instantiate the locked situation and sequence. They add no new biographical, named-person, or emotional claim. The after-sentence explains the translucence through a visible detail rather than a scientific claim. D05's gesture edit below keeps the distinctive staging and every related fact.

Reader-clarity correction (identified before opening the locks):

Before: “I was holding the boat over the crack, following it along with the point of the boat, when I noticed a dark patch on the side.”

After: “I was moving the point of the boat along the crack, just above the seat, when I noticed a dark patch on the side.”

Reason: The earlier “following it along with” makes the reader resolve a gesture mid-sentence. The replacement names the crack as path and boat's point as thing moving, and makes the space above the seat explicit; the subsequent wet-paper observation follows unchanged. This does not introduce physical contact with the chair. Correction to the cold-review note only: the narrator's gender is unspecified in source and text; nothing in this or the revised story specifies it.

## Files after the audit

MR-reviewed.txt and MT-reviewed.txt equal MR.txt and MT.txt, respectively. F1-reviewed.txt and F2-reviewed.txt differ from F1.txt and F2.txt by the single sentence replacement documented for each. No other edits.
