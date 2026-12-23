# Wave 24: where it is

**HANDED OFF, 23 December 2026, about 12:10 UTC: planned, and all eight briefs are locked, but nobody is working on it. The next check should start the writers at once,** however recent the last commit is.

Next: the eight writers, one fresh temporary chat each, three at a time, from [prompts.json](prompts.json). Then two readers: RA gets T3A, T4B, S3A, S4B; RB gets T3B, T4A, S3B, S4A. Then corrections, predictions, the push, and the checks. Pangram checks used: 0 of 8.

How to do it quickly, all worked in wave 23:
- [READERS](../technical-products-wave23-20261223/build_readers.py), [texts and predictions](../technical-products-wave23-20261223/finish_texts.py) and [results](../technical-products-wave23-20261223/record_results.py): copy wave 23's scripts and change the lists.
- `[[REAL1]]` and `[[REAL2]]` are the two bicycle pages named in wave 23's [targets](../technical-products-wave23-20261223/targets.json): "Product Details" down to just before "* Weights based" or "Geometry", with the bicycle's name on top. Fill them in the browser; they were 4,755 and 3,711 characters.
- [ops/wave_tab_helpers.js](../../../ops/wave_tab_helpers.js) sends a prompt, reads an answer, and saves it under its own name. Put it in the page's localStorage and run it with `eval` as the first thing in each script. Remove it at the end.
- Writers take one to two minutes, readers about one. Three tabs: the first page opens in `seed`; the second `preview_start` opens `tab-1`, and a third may load over it, so make the next with `tabs_create`.
- On pangram.com's dashboard, fetch the pushed `web-batch-1.json` and check each text's SHA-256 in the box before pressing "Check for AI", with "Check for similarity" off. Then read the results on the history page: `https://web.pangram.com/api/check-history/?search=&order=DESC&prediction=Human,AI,Mixed&limit=10&offset=0&result_type=all`, then `/api/history/<uuid>/`, both with `credentials: 'include'`.
- `web-batch-1.json` now holds three items for each text (name, text, SHA-256), as `scripts/wave_texts.py` wants.
