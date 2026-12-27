# is it the outline? The drafts that stayed at 0% with every point once AND without the model's skeleton (test inputs only, never training)
import concurrent.futures as cf, json, re
import ccheck as c
S = json.load(open('tests-once2.json')); K = ['B003', 'B018', 'B019', 'B020', 'B041', 'B042', 'B045', 'N3']
P = """Below is an article by a language model. Its outline is the giveaway: an opening scene or framing, reasons of equal weight one paragraph each, an invented example with a made-up name, an objection with its answer in a paragraph of its own, a closing appeal.

Write the same content the way someone writes who knows the matter and never made an outline. Start with the one claim that matters most to the argument, stated flat, and stay with it as long as it has something to say; it gets the most space. Bring in the other claims where the thought before leads to them, some in half a sentence, some inside another point; a doubt or a cost comes up in the middle of the claim it bears on, not as a section. Paragraphs of very different length; a thought may run over a paragraph end. No scene, no announcement, no summing-up, no appeal: stop after the last thing there is to say.

Leave out only the invented example (its names and its made-up events). Every other claim, number, condition, reason, advice and degree of certainty stays; add nothing: no experience of your own, no new fact, no new opinion. Plain correct English, no slang, no typos on purpose. Reply with the text only.

"""
def one(k): return k, c.ask('claude-sonnet-5-6', P + S[k]).strip()
with cf.ThreadPoolExecutor(8) as ex: O = dict(ex.map(one, K))
json.dump({'skel|' + k: v for k, v in O.items()}, open('t-skel.json', 'w'), ensure_ascii=False, indent=1); R = c.many('claude-haiku-5-5', {k: (S[k], v) for k, v in O.items()}, 2, 8)
for k in K: print(k, len(S[k].split()), '->', len(O[k].split()), 'paragraphs', [len(p.split()) for p in O[k].split('\n\n')], 'claims different, with the example', R.get(k))
print(O['B003']); print('-----'); print(O['B041'])
