#!/usr/bin/env python3
"""After the readers: two small changes by the coordinator, then the exact texts for the checks (web-batch-1.json) and the predictions."""
import datetime, hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent
O = ['P1', 'P2', 'P3', 'P4', 'P5', 'R1', 'R2']
A = [("P2", "cutters that work in both directions,", "cutters that work both vertically and horizontally,", "the source's words for the two directions"),
     ("P3", "For a day spent birdwatching, you have about 12 hours of continuous use at a temperature of about 20°C as a guide.", "As a guide for a day spent birdwatching, you have about 12 hours of continuous use at a temperature of about 20°C.", "'as a guide' came too late; same words, moved")]
P = {
 "P1": (.55, "Human", "The description passed before and the figures are now bare labels; 'In working out how much you can carry, bear in mind' is the only new risk."),
 "P2": (.5, "Human", "Plain, with the old complaint about outside devices told as a reason; the 'This increased' and 'As a result' links are the risk."),
 "P3": (.35, "AI", "Failed three times; the battery paragraph and the choice of model are still smooth explanation, and most figures come twice."),
 "P4": (.35, "AI", "Thin facts stretched with invented baking situations, one 'If your recipe' after another."),
 "P5": (.4, "AI", "Thin facts too, each with a helpful use added; hardly any list of figures."),
 "R1": (.55, "Human", "Uneven and practical; 'The beauty of this' and 'More impressive still' are stock, and the last sentence is the same kind as the one that read AI."),
 "R2": (.55, "Human", "Official answers with their conditions, close to the last version.")}
STOP = {"P1": "the sensor", "P2": "the two directions; the cutting position against sizes that are all 8 inches; luster against which finish; whether the Mac software exists", "P3": "'as a guide' at the end; which figures", "P4": "what ordinary milk is", "P5": "nothing", "R1": "several months, when it came out in June; clipping it to a mirror", "R2": "whether the key means a login; 200 countries; living against visiting"}
if __name__ == '__main__':
    d = json.loads((H / 'drafts.json').read_text('utf-8')); t = {**d['as_written'], **d['coordinator_fixes_before_reading']}
    for k, x, y, r in A:
        assert t[k].count(x) == 1, (k, x); t[k] = t[k].replace(x, y)
    (H / 'web-batch-1.json').write_text(json.dumps([[k, t[k]] for k in O], indent=1, ensure_ascii=False), 'utf-8')
    (H / 'readers.json').write_text(json.dumps({"chats": {"RA": ["P1", "P4", "R1"], "RB": ["P2", "P3", "P5", "R2"]}, "stops": STOP, "changed": [dict(zip(("text", "was", "is", "why"), a)) for a in A], "left": "The rest is the source's own wording, or the page doesn't answer it."}, indent=1, ensure_ascii=False), 'utf-8')
    (H / 'predictions.json').write_text(json.dumps({"madeAt": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), "detector": "Pangram 4.1 (web app)", "predictions": {k: {"chance": P[k][0], "call": P[k][1], "why": P[k][2]} for k in O}}, indent=1, ensure_ascii=False), 'utf-8')
    for k in O: print(k, len(t[k].split()), len(t[k]), hashlib.sha256(t[k].encode()).hexdigest()[:16])
