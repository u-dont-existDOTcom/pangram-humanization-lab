#!/usr/bin/env python3
"""After the readers: the coordinator's answers from the source, in the fewest words, then the exact texts for the checks (web-batch-1.json) and the predictions."""
import datetime, hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent
A = [
 ("K1a", "in the broadleaved forests was 0.1°C higher", "in the broadleaved forests, taken alone, was 0.1°C higher", "it seemed to contradict the forests as a whole"),
 ("K2a", "out of the sediment that lies beneath the water.", "out of the sediment that lies beneath the water, where they settle.", "the source says PCBs settle in the sediment"),
 ("K2a", "bring up the lunar soil in pieces about 10 centimeters long", "bring up the lunar soil in segments about 10 centimeters long", "the source's word"),
 ("K2b", "Not all of his research in those days took place in Tasmania. To carry out", "To carry out", "no research had been mentioned yet; the next sentence says it"),
 ("K3b", "causing his Garmin mount to turn slightly", "causing the Garmin mount it was hanging from to turn slightly", "the source says he had it under his Garmin, on the GoPro adaptor"),
 ("K4b", "a query using IS NOT will no longer", "a query using a condition such as IS NOT FALSE will no longer", "the source's own example"),
 ("K5a", "The overpayment of €13,000 which we wrote to you in 2013 to ask you to repay dated back to 2001.", "In 2013 we wrote to you to ask you to repay an overpayment of €13,000, which dated back to 2001.", "read twice"),
 ("K6a", "The City Solicitor was to prepare the by-laws.", "The City Solicitor was to prepare the necessary by-laws.", "the source's word"),
 ("K9a", "a new lens which folds back into the camera when not in use", "a new lens which retracts into the camera when not in use", "the source says retractable; the coordinator's note said folds"),
 ("K9b", "The two colours in which the FX 2 Disc was offered are", "The two colours in which the FX 2 Disc is offered are", "the tense changed in the middle"),
 ("K10a", "means that you can use it from anywhere.", "means that you can use it from anywhere in Australia.", "the source says so higher up, and that it stops when a visitor goes home")]
P = {
 "K1a": (.6, "Human", "Plain results with the comparison spelled out each time; the repeated 'relative to the weather station' is the risk."),
 "K1b": (.6, "Human", "Ordinary methods prose, each choice with its reason; 'was therefore' and 'Instead' are the only stock links."),
 "K2a": (.5, "Human", "The straws are told step by step, but 'had its beginnings in a problem' and 'led to the development of' are stock."),
 "K2b": (.45, "AI", "'His work is not just about' and 'goes beyond the scientific community' say little; the station and the seals are concrete."),
 "K3a": (.55, "Human", "Uneven and practical, like wave 20's kettle; 'particularly impressive' and 'particularly disappointing' are the risk."),
 "K3b": (.65, "Human", "Long, talks to a commuter, faults with what to do about them."),
 "K4a": (.45, "AI", "Every entry is one line stretched into a long sentence, because the source gives no more."),
 "K4b": (.65, "Human", "Commands, conditions and what goes wrong otherwise, as real notes have."),
 "K5a": (.6, "Human", "Long official sentences that carry their reasons; both accounts kept apart."),
 "K5b": (.6, "Human", "Same letter form as wave 20's pass, though it says 'responsible' very often."),
 "K6a": (.7, "Human", "Fixed form, names, motions and amounts."),
 "K6b": (.65, "Human", "Fixed form; short."),
 "K7a": (.35, "AI", "Thin facts said two or three times over in general words."),
 "K7b": (.45, "AI", "General sentences about what the study was to do; the middle paragraph explains why the topic matters."),
 "K8a": (.5, "Human", "Footprints and the pencil are concrete; a question before every answer is the risk."),
 "K8b": (.55, "Human", "Many particular insects; even sentences are the risk."),
 "K9a": (.4, "AI", "Each feature with its benefit, the pattern that failed before."),
 "K9b": (.45, "AI", "Parts lists written out as sentences; plainer than the camera."),
 "K10a": (.6, "Human", "Official answers with cases and conditions."),
 "K10b": (.55, "Human", "Rules in full sentences; repeated 'you must not' is the risk.")}
STOP = {"K1a": "what the range of averages means; the 0.1 against the forests as a whole; how hot days were counted", "K1b": "ten a second; what two tasks solve; the screen", "K2a": "from water to sediment; oil bubbles with water in them; soil in pieces", "K2b": "research not mentioned yet; clean air and causes", "K3a": "clipping it to a mirror; facing you if it can't stand", "K3b": "100 lumens to get home; the Garmin mount comes from nowhere", "K4a": "which FTP behaviour; what 'in step' means", "K4b": "joining against updating twice; IS NOT NULL", "K5a": "the 2013 sentence; earnings", "K5b": "nothing", "K6a": "6% of what; 1.5% of what; which by-laws", "K6b": "whether the list is the attendance; what the interest was", "K7a": "nothing", "K7b": "Europe again after Italy; knowledge as a cause", "K8a": "how a pull moves a wave; the marks; what a tide station is", "K8b": "which part is moulting", "K9a": "a lens that folds", "K9b": "the sensor; the past tense", "K10a": "anywhere or in Australia; living against visiting", "K10b": "exercise equipment"}
if __name__ == '__main__':
    d = json.loads((H / 'drafts.json').read_text('utf-8')); t = {**d['as_written'], **d['coordinator_fixes_before_reading']}; o = sorted(t, key=lambda k: (int(k[1:-1]), k[-1]))
    for k, x, y, r in A:
        assert t[k].count(x) == 1, (k, x); t[k] = t[k].replace(x, y)
    (H / 'web-batch-1.json').write_text(json.dumps([[k, t[k]] for k in o], indent=1, ensure_ascii=False), 'utf-8')
    (H / 'readers.json').write_text(json.dumps({"answers": json.loads((H / 'reader-answers.json').read_text('utf-8')), "stops": STOP, "changed": [dict(zip(("text", "was", "is", "why"), a)) for a in A], "left": "The rest is the source's own wording, or the page doesn't answer it."}, indent=1, ensure_ascii=False), 'utf-8'); (H / 'reader-answers.json').unlink()
    (H / 'predictions.json').write_text(json.dumps({"madeAt": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), "detector": "Pangram 4.1 (web app)", "predictions": {k: {"chance": P[k][0], "call": P[k][1], "why": P[k][2]} for k in o}}, indent=1, ensure_ascii=False), 'utf-8')
    for k in o: print(k, len(t[k].split()), len(t[k]), hashlib.sha256(t[k].encode()).hexdigest()[:16])
    print(sum(p[0] for p in P.values()), sum(p[1] == 'Human' for p in P.values()))
