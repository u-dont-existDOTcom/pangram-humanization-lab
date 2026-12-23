#!/usr/bin/env python3
"""After the readers: two small changes by the coordinator, then the exact texts for the checks (web-batch-1.json, with each text's SHA-256) and the predictions."""
import datetime, hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent
O = ['T1', 'T2', 'T3', 'T4', 'S1', 'S2', 'S3', 'S4']
A = [("T2", "in your home at anywhere between", "in your home to anywhere between", "the reader stumbled on 'at anywhere'"),
     ("S3", "You can thus select products", "You can select products", "'thus' followed from nothing")]
P = {
 "T1": (.5, "Human", "Close to a real catalogue and hardly any filler; the lists of three and 'As a result' are the risk."),
 "T2": (.5, "Human", "Plain sentences with their conditions; 'If you're short of floor space' and 'If you'd rather' in a row are the risk."),
 "T3": (.45, "AI", "Many bare specifications turned into sentences, each with a helpful use added."),
 "T4": (.05, "AI", "Says the same things two and three times, and explains its own list of figures."),
 "S1": (.5, "Human", "Reads like the two that passed in wave 22, with a reason for each part."),
 "S2": (.4, "AI", "Thin facts stretched with 'If you' and 'When you' sentences."),
 "S3": (.35, "AI", "The paper clips example and the 'For those who' sentence are stock."),
 "S4": (.05, "AI", "Repeats itself in every paragraph and describes its own figures.")}
STOP = {"T1": "a feed dog can't stop fabric from shrinking", "T2": "'at anywhere'", "T3": "nothing", "T4": "nothing", "S1": "a different steel doesn't say why it's stronger", "S2": "250 degrees seems to go for the whole utensil", "S3": "'thus' doesn't follow from the grip hole", "S4": "nothing says how the bag saves space"}
if __name__ == '__main__':
    d = json.loads((H / 'drafts.json').read_text('utf-8')); t = {**d['as_written'], **d['coordinator_fixes_before_reading']}
    for k, x, y, r in A:
        assert t[k].count(x) == 1, (k, x); t[k] = t[k].replace(x, y)
    (H / 'web-batch-1.json').write_text(json.dumps([[k, t[k], hashlib.sha256(t[k].encode()).hexdigest()] for k in O], indent=1, ensure_ascii=False), 'utf-8')
    (H / 'readers.json').write_text(json.dumps({"chats": {"RA": ["T1", "T4", "S1", "S3"], "RB": ["T2", "T3", "S2", "S4"]}, "stops": STOP, "changed": [dict(zip(("text", "was", "is", "why"), a)) for a in A], "left": "The rest is the source's own wording, or the page doesn't answer it."}, indent=1, ensure_ascii=False), 'utf-8')
    (H / 'predictions.json').write_text(json.dumps({"madeAt": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), "detector": "Pangram 4.1 (web app)", "predictions": {k: {"chance": P[k][0], "call": P[k][1], "why": P[k][2]} for k in O}}, indent=1, ensure_ascii=False), 'utf-8')
    for k in O: print(k, len(t[k].split()), len(t[k]), hashlib.sha256(t[k].encode()).hexdigest()[:16])
