#!/usr/bin/env python3
"""After the readers: the exact texts for the checks (web-batch-1.json, with each text's SHA-256), what the readers said, and the predictions."""
import datetime, hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent
O = ['T3A', 'T3B', 'T4A', 'T4B', 'S3A', 'S3B', 'S4A', 'S4B']
P = {
 "T3A": (.1, "AI", "Explains what a resolution is, one 'also includes' sentence after another, and a sentence about its own figures."),
 "T3B": (.4, "AI", "Bare and close to the notes, but 'allowing' and 'giving' tails on most sentences."),
 "T4A": (.05, "AI", "Says the same things two and three times and explains its own figures, like wave 23's grinder."),
 "T4B": (.15, "AI", "Tells of the two fronts twice despite the ban, with empty tails such as 'helping you establish the appropriate setting'."),
 "S3A": (.03, "AI", "The most padded of the eight: the same tidy desk four times."),
 "S3B": (.5, "Human", "Only the facts, in short plain sentences. Very short, about 60 words before the figures."),
 "S4A": (.05, "AI", "Repeats the standing up, the carrying and the space saving."),
 "S4B": (.4, "AI", "Short and plain; 'complemented by' and 'distinctive appearance' are stock.")}
STOP = {"T3A": "nothing", "T3B": "nothing", "T4A": "'fronts' isn't explained", "T4B": "nothing", "S3A": "nothing", "S3B": "the magazine rack comes in abruptly", "S4A": "how the handles give the bag its shape; how it saves space", "S4B": "nothing says how the design saves space"}
if __name__ == '__main__':
    d = json.loads((H / 'drafts.json').read_text('utf-8')); t = {**d['as_written'], **d['coordinator_fixes_before_reading']}
    (H / 'web-batch-1.json').write_text(json.dumps([[k, t[k], hashlib.sha256(t[k].encode()).hexdigest()] for k in O], indent=1, ensure_ascii=False), 'utf-8')
    (H / 'readers.json').write_text(json.dumps({"chats": {"RA": ["T3A", "T4B", "S3A", "S4B"], "RB": ["T3B", "T4A", "S3B", "S4A"]}, "stops": STOP, "changed": [], "left": "All of these are gaps in the source: the page doesn't say what the fronts look like, how the handles shape the bag or how it saves space. Not writing faults, so nothing was changed."}, indent=1, ensure_ascii=False), 'utf-8')
    (H / 'predictions.json').write_text(json.dumps({"madeAt": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), "detector": "Pangram 4.1 (web app)", "predictions": {k: {"chance": P[k][0], "call": P[k][1], "why": P[k][2]} for k in O}}, indent=1, ensure_ascii=False), 'utf-8')
    for k in O: print(k, len(t[k].split()), len(t[k]), hashlib.sha256(t[k].encode()).hexdigest()[:16])
