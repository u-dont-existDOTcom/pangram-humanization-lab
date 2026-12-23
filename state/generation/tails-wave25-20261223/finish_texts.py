#!/usr/bin/env python3
"""After the readers: the exact texts for the checks (web-batch-1.json, with each text's SHA-256), what the readers said, the count of tails, and the predictions."""
import datetime, hashlib, json, pathlib
from build_readers import CH, O
H = pathlib.Path(__file__).resolve().parent
AFTER = {"T3C2": [("The picture can be viewed from the side at an angle of up to 178 degrees.", "The picture can be viewed from the side, with a viewing angle of 178 degrees.", "the reader stopped: 178 degrees is the whole viewing angle, not the angle from the side")],
         "T4C2": [("to set the grind fineness without steps.", "to set the grind fineness without fixed steps.", "the reader took 'without steps' for 'without instructions'")]}
TAILS = {"T3B1": ["when a different mounting arrangement is preferred"], "T3B2": ["Its LED backlight illuminates the screen."], "T3C1": [], "T3C2": [],
 "T4B1": ["It brings these different ways of preparing coffee together in one grinder, with interchangeable fronts for the two main types of home brewing.", "This allows you to choose the fineness required for your preferred brewing method.", "giving you information about the grinder's use over time"],
 "T4B2": ["This stepless adjustment allows you to set the fineness continuously rather than choosing from a series of predetermined positions."], "T4C1": [], "T4C2": [],
 "S4B1": [], "S4B2": ["making it suitable for any room", "without having to hold it open", "including when it is time to take the washing to the machine", "giving the bag its distinctive rhombus design", "making it a practical addition to the home"],
 "S4C1": [], "S4C2": ["makes it a practical addition to the home"]}
P = {
 "T3B1": (.15, "AI", "Even short sentences in a row and one tail; the monitor has read AI three times."),
 "T3B2": (.2, "AI", "The barest of the monitors, cut into very short sentences, one of them empty."),
 "T3C1": (.3, "AI", "No tails, but 'featuring' and 'providing' and the same order as the failed ones."),
 "T3C2": (.3, "AI", "No tails; 'Colour reproduction covers' and 'Audio is available through' are stock."),
 "T4B1": (.03, "AI", "The most padded grinder: three tails, and the fronts told twice."),
 "T4B2": (.1, "AI", "Explains stepless in a sentence of its own, and says twice that the fronts are included."),
 "T4C1": (.35, "AI", "No tails, only the facts; smooth throughout."),
 "T4C2": (.45, "AI", "The shortest grinder, facts only, and its sentences vary in length."),
 "S4B1": (.45, "AI", "Close to the notes, without tails; 'The bag saves space.' stands alone."),
 "S4B2": (.03, "AI", "Five tails in under 200 words."),
 "S4C1": (.55, "Human", "Only the facts, in plain sentences, and very short."),
 "S4C2": (.35, "AI", "Mostly plain, but 'space-saving design makes it a practical addition to the home' is stock.")}
STOP = {"T3B1": "nothing", "T4C1": "nothing", "S4B1": "how the handles give the bag its shape; how it saves space",
 "T3C1": "nothing", "T4B1": "which setting is a middle one", "S4C1": "how it saves space",
 "T3B2": "nothing", "T4C2": "'without steps' sounds like no instructions; what 'fronts' are; the 500 g hopper beside the 250 g one", "S4B2": "how the handles give the bag its shape; how it saves space",
 "T3C2": "'from the side at an angle of up to 178 degrees'", "T4B2": "which setting is a middle one; the 500 g hopper beside the 250 g one", "S4C2": "nothing"}
if __name__ == '__main__':
    d = json.loads((H / 'drafts.json').read_text('utf-8')); t = {**d['as_written'], **d['coordinator_fixes_before_reading']}; changed = []
    for k, l in AFTER.items():
        for x, y, r in l:
            assert t[k].count(x) == 1, (k, x); t[k] = t[k].replace(x, y); changed.append({"text": k, "was": x, "is": y, "why": r})
    for k, l in TAILS.items():
        for x in l: assert t[k].count(x) == 1, (k, x)
    dump = lambda n, o: (H / n).write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    dump('web-batch-1.json', [[k, t[k], hashlib.sha256(t[k].encode()).hexdigest()] for k in O])
    dump('readers.json', {"chats": {c: v.split() for c, v in CH.items()}, "stops": STOP, "changed": changed, "left": "The rest are gaps in the source: the page doesn't say what the fronts look like, what a middle setting is, how the handles shape the bag or how it saves space. Not writing faults, so nothing else was changed."})
    dump('tails.json', {"counted": "before the checks, by the coordinator: a half sentence or a sentence that says what a fact allows, gives or means when the brief's facts don't", "tails": TAILS})
    dump('predictions.json', {"madeAt": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), "detector": "Pangram 4.1 (web app)", "predictions": {k: {"chance": P[k][0], "call": P[k][1], "why": P[k][2]} for k in O}})
    for k in O: print(k, len(t[k].split()), len(TAILS[k]), hashlib.sha256(t[k].encode()).hexdigest()[:16])
