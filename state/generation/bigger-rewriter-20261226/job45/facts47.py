# second pass of the open model: only what the text states as fact, sentence by sentence against the notes.   python3 facts47.py ask OUT.json CHECKS.json MIX.json
import json, re, sys
sys.path.insert(0, 'job32'); from mend13 import split
P = """An article was written from the NOTES below by a writer who writes well but is careless with facts. Go through the ARTICLE sentence by sentence and hold every statement of fact against the notes. You look for two things only:

A) Something stated as a fact that is neither in the notes nor known to every educated reader: a figure, date, name, study, quotation, place, event, legal rule, a claim that something is the first, the main, the most, a cause or an effect nobody gave, an experience of "I" or "we".
B) Something the notes say differently: another figure, another cause, the condition lost, the wrong thing or person, more certain or more general than in the notes, two notes mixed into one false statement.

Plain reasons, everyday examples, opinions, advice that follows from the notes, turns of phrase and how things are put stay as they are, however informal.

Repair with as few words as you can: say what the note says, in the plain words of the sentences around it, not in the wording of the note. Keep the rest of the sentence exactly as it is. If the thing isn't in the notes, take just that out; if nothing is left of the sentence, cut it. Never add a point that isn't in the sentence already. The repaired sentence must fit the ones before and after it. Don't smooth, don't join sentences, don't add linking words.

Reply with JSON only: a list of changes, [{"s": number of the sentence, "new": "the whole sentence after the change, or an empty string to cut it", "why": "what was wrong, in at most twelve words"}].

NOTES
%s

ARTICLE
%s"""
num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1))
if __name__ == '__main__':
    C = json.load(open(sys.argv[3])); M = json.load(open(sys.argv[4])); O = {}
    for k, x in C.items():
        q = k.split(':')[-1].split('#')[0]; a, i = q.split('|', 1); O[k] = P % ('\n'.join('- ' + n for n in (M[q] if q in M else M[i])['notes']), num(x['text']))
    json.dump(O, open(sys.argv[2], 'w'), ensure_ascii=False); print(len(O), max(len(x) for x in O.values()))
