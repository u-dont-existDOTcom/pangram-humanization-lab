# Wave 21: where it is

**UNDER WAY since 23 December 2026, 09:40 UTC,** the hourly watcher's 09:39 session. Claim: owner-pages `rsi-watch/humanization-rsi.json`.

**Locked at this commit:** all twenty subjects, checked facts and briefs ([targets](targets.json), [briefs](prompts.json), [hashes](brief-hashes.txt)). From here no subject is swapped and no fact list changed, except a fact found to be wrong, which is recorded.

Texts, readers, repairs and predictions are in ([texts](web-batch-1.json), [predictions](predictions.json)). Next: twenty Pangram checks, one each, in Chrome. Before sending one, look in the history for a check already made.

Pangram checks used: 0 of 20.

**Training waits for this result.** Joel, 23 December 2026, about 09:29 UTC, asked whether training a model should wait until the locked test is in: "yes". No training work before then; afterwards, put it to him again with the result.

Practical notes from wave 20:
- Don't load on the laptop: lgo.org.uk. Has a check for humans: ombudsman.parliament.nz. Tell the subject chats to avoid both.
- Open without trouble, besides wave 19's list: journals.plos.org, techradar.com, tomsguide.com, vivaldi.com, thunderbird.net, firefox.com (its own address, not mozilla.org), cordis.europa.eu, imls.gov, global.dnp, raspberrypi.com, gov.uk, uksa.statisticsauthority.gov.uk, the parish sites on lincolnshire.gov.uk, reedparishcouncil.gov.uk.
- In the built-in browser, `window.name` carries text between sites. In Chrome it's wiped: on pangram.com, `fetch` the pushed JSON from raw.githubusercontent.com instead.
- Pangram's history now answers at `https://web.pangram.com/api/history/<uuid>/` with `credentials: 'include'`; the uuid is in the page's own list of requests after a check. `/api/check-history/` on www.pangram.com is gone.
- To get a long text out of the page exactly, return it in base64 followed by 120,000 dots: the result is then saved to a file instead of shown.
- Limits in a brief can leak into the text ("No duties were allocated"). Look for them when checking the facts.

| Sent (UTC, 23 Dec) | Chat | Setting | Expected back by | State |
|---|---|---|---|---|
| 09:41 | Subjects A (K1 to K5, two of each), temporary chat | "Très élevé", not personalized | 09:55 | answered in under 8 minutes |
| 09:41 | Subjects B (K6 to K10, two of each), temporary chat | same | 09:55 | answered in under 8 minutes |
| 09:51 | Subjects C (new K5a and K7a), temporary chat | same | 10:02 | answered; K7a used. K5a: one page is gone, one is behind a check for humans |
| 10:00 | Subject D (K5a on ombudsman.ie), temporary chat | same | 10:08 | answered; first choice used |
| 10:05 | Twenty writers, one temporary chat each, three at a time, K1a first | same | 10:40 | all twenty back at 10:16; in [drafts](drafts.json) |
| 10:16 | Six readers (RA to RF), three or four texts each as in wave 20 | same | 10:35 | all six back at 10:19; in [readers](readers.json) |
