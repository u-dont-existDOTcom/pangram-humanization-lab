# Wave 21: where it is

**FINISHED, 23 December 2026, 10:24 UTC:** 17 of 20 on the first check. [RESULTS.md](RESULTS.md). Next: [wave 22](../product-figures-wave22-20261223/STATUS.md).

Pangram checks used: 20 of 20.

**Training:** Joel's "yes" of 23 December, about 09:29 UTC, made it wait for this result. It's in, so the question goes back to him; no training work before his answer.

Practical notes from this wave:
- Don't load on the laptop: spso.org.uk and ombudsman.wa.gov.au (checks for humans; leave them alone), heritagefund.org.uk (refuses). Open without trouble: amt.copernicus.org, technology.nasa.gov, road.cc, curl.se, postgresql.org, gimp.org, ruby-lang.org, ombudsman.vic.gov.au, civicweb.net, democracy.york.gov.uk, hrc.govt.nz, jrsbiodiversity.org, oceanservice.noaa.gov, sciencelearn.org.nz, global.canon, trekbikes.com, specialized.com, library.gov.au, nparks.gov.sg, usgs.gov, the EPA's January 2021 snapshot.
- Let each tab remember which subject it was sent (sessionStorage), and save an answer under that name. A script that timed out once put three answers under the next subject's name; they were put right by their content.
- After a check on pangram.com the page doesn't always load the result's address. Click the text in the list of recent checks; the address then appears in the page's list of requests. Compare the stored text with yours. Don't send again.

From wave 20:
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
