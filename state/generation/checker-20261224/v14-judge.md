# Version 14, step 2: what the judge found (25 December 2026, 04:51 to 05:04 UTC)

ChatGPT, latest model at "Très élevé", temporary chats, personalization off, one chat a text. Prompts: [v14-judge-packets.json](v14-judge-packets.json); order: [v14-order.json](v14-order.json), hash pushed before. Each number is the problems it listed for that version (a claim changed, lost or added, or a broken sentence).

| Text | Seed 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| K2b, profile, 29 sentences | 21 | 24 | 26 | 16 | **9** | 18 | 21 | 12 |
| K5a, reply, 19 | 8 | **3** | 4 | 7 | 11 | 12 | 5 | 9 |
| K7b, grant summary, 20 | 18 | 15 | 16 | 9 | **5** | 14 | 14 | 18 |
| K10b, FAQ, 38 | 6 | 16 | **4** | 6 | 10 | 12 | 5 | 9 |

Seed 1 is version 13's. The bold ones are taken. Their problems, in the judge's words:

- **K2b, seed 5:** B7 S8 "can help people prepare" became "will help"; B7 S9 "prospect of more such events" became events without projected increase; B7 S9 "particularly high sea level events" became particularly high sea levels; B12 S14 "Southern Ocean features in PhD research" became worked in Southern Ocean; B22 S24 "often" became sometimes, "late at night" at night, "found himself taking part" had to join; B26 S29 "ship is in port" became docked; the title Dr is lost (S1).
- **K5a, seed 2:** C1 adds a complaint made to the department; C3 S3 is a fragment without a main verb; C5 adds "told the department" (recipient unspecified).
- **K7b, seed 5:** G5 S5 "intended research subject" became actual; G9 S9 "commonly" and "tends to be" are gone, "purely technical" became technical; G14 S14 "current debate" became current academic debate.
- **K10b, seed 3:** Sembawang's barbecue "by the sea" is lost (S15); H27 S25 "refillable gas cylinders" became all refillable cylinders; H33 S31 "gathering with family or friends" became meeting them; H38 S36 fastening exercise equipment became exercise equipment itself.

**Sentences to redo:** K2b S1, S8, S9, S14, S15, S24 and S29 (S15 because the version runs it together with S14); K5a S1, S3 and S5; K7b S5, S9 and S14; K10b S15, S25, S31 and S36. That is 17 of 106, 16%, and at most 24% in one text. The limit was 40%.
