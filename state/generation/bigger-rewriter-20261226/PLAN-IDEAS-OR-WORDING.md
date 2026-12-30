# Plan, frozen before writing and reading: ideas or wording, and what helps a model's points

29 December 2026, 17:55 UTC, by the lane's own session. The crossing (same subjects, lengths, writer) gave 12 of 13 fully Human with a person's points and 4 of 13 with a model's. It leaves open whether the ideas do it or the way a machine puts them, and what to do about it. Four sets of texts, all written on the machine of `run110`, all chosen from 8 tries by length only, each read once, none sent twice.

| set | what | writer | texts | compared with | credits, about |
|---|---|---|---|---|---|
| `gen110` | a person's points by way of a machine's draft (`plan110.py`) | n23 | 13 | 13 of 13 and 9 of 9 straight from the person's notes | 115 |
| `gen127m` | the 13 sets of model points of the crossing, letter for letter | n24 | 13 | 4 of 13, 62% (n22) | 130 |
| `gen109d` | the 24 AI drafts, points gathered under few matters and each one developed (`plan113.py`) | n23 | 24 | 15 of 24, 90% (n23, plan as before) | 310 |
| `gen111` | the 24 AI drafts, plan as before | n24 | 24 | 15 of 24, 90% (n23) | 310 |

They are read in this order, as far as the credits go.

**How the results are read, fixed now**

- `gen110`: **11 or more of 13** fully Human: a machine's wording in between does no harm, so it is the ideas (which points, how many different ones, how little is said about each). **7 or fewer:** the wording that comes along with the points does it. 8 to 10: both or undecided.
- `gen127m`: **9 or more of 13:** learning from machine drafts works, n24 becomes the writer if it isn't less clear (`rate122.py`) and doesn't make up more (`units90.py`). **6 or fewer:** it doesn't work. 7 or 8: undecided, `gen111` decides.
- `gen109d`: **20 or more of 24:** the new plan stays. **17 or fewer:** no gain. In between: undecided. It must also not lose points: what was left out is counted (41 points in 24 drafts on top of the 327 the plan before had already left out, all in the log).
- `gen111`: the same marks, 20 and 17.

**Known limits.** n22 wrote the crossing, n24 comes from n23, so `gen127m` mixes the lessons of n23 and n24. If n24 gets 9 or more, n23 writes the same 13 as well before anything is claimed. The developed notes of `plan113.py` are by Claude and hold statements that aren't in the draft (common knowledge only, marked "added", 150 in 24 drafts); they are shown to the user as additions and can be switched off.

SHA-256 of the prompt files (on Joel's laptop, `run3/job110/`):

- `gen109d.json` d0d57acd5f9fa2f591baffce3dc8bcd6bc2011e574ba60e2d9255540d5d9293c
- `gen110.json` 4a062f407409d483c8f574c1f3364aeb5a5c2e1f896f9dc1600f086b9c893607
- `gen111.json` 9671456c3873c494e53db22f1bd41faf82eb25e2e6545ba4574a85e843b61f3c
- `gen127m.json` 999ca9efedf4fb8209f0217bbd536d8db0b9359afe87d6479e97acd489ee79b0

**Added at 17:57 UTC, before anything was written or read:** the new plan also on the 13 sets of model points of the crossing, because there both a floor (4 of 13) and a ceiling (12 of 13 with a person's points) are known and it costs less than half (`plan114.py`; people's notes shown as examples are always on other subjects than the one in hand).

| set | what | writer | texts | compared with | credits, about |
|---|---|---|---|---|---|
| `gen108e` | model's points of the crossing, gathered under few matters and developed; 21 points left out in 13 | n23 | 13 | 4 of 13, 62% | 120 |
| `gen107m` | model's points of the crossing as they were | n23 | 13 | the same; read only if `gen108e` or `gen127m` gets 9 or more, to rule out n23 itself as the reason | 130 |

Marks for `gen108e` as for `gen127m`: 9 or more of 13 works, 6 or fewer doesn't. New order: `gen110`, `gen108e`, `gen127m`, then the two sets of 24, the one whose set of 13 did better first.

What reading the 26 texts of the crossing side by side suggests (an impression, not a result): the person's piece argues one thing and comes back to it ("maybe you can let it go, because..."), the model's hands out one step after another, and its turns of phrase come through the notes word for word ("silent surrender", "waiting for a guilt-driven breakthrough").
- `gen108e.json` 7319a8d0b1025e3b251acda5899973d322a566a1661a3d049a9cd5d23bbaeb88
- `gen107m.json` 999ca9efedf4fb8209f0217bbd536d8db0b9359afe87d6479e97acd489ee79b0
