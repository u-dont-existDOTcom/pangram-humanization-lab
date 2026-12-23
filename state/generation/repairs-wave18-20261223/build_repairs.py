#!/usr/bin/env python3
"""Builds wave 18's four repair prompts in wave 13's wording: marked places, the reader's questions, notes from the source."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; B = H.parent / 'new-kinds-wave17-20261223'
T = {k: t for k, t, h in json.loads((B / 'web-batch-1.json').read_text('utf-8'))}


def between(t, a, b):
    """Marks t from the start of a to the end of b."""
    assert t.count(a) == 1 and t.count(b) == 1, (a, b); i = t.index(a); j = t.index(b) + len(b); return t[:i] + '[[' + t[i:j] + ']]' + t[j:]


def drop(t, s):
    assert t.count(s) == 1, s; return t.replace(s, '')


r1 = between(T['N3'], 'RTINGS.com bought', 'lifted by its handle.')
r1 = between(r1, 'The removable battery', 'thick rugs should look elsewhere.')
r2 = drop(T['N7'], ' While growers who sell in local markets are often concerned about sustainability, plastics used in the production and marketing of fruits and vegetables place a substantial burden on the environment.')
r2 = drop(r2, ' The project aims to provide growers with data to guide their choice of packaging and storage methods and, in the longer term, to reduce their environmental footprint while improving produce quality and shelf life.')
r2 = between(r2, 'The project will examine', 'their practicality for growers.')
r2 = between(r2, 'An educational component', 'conference presentations.')
r3 = between(T['N8'], 'High up in the air,', "as though they're dancing.")
r4 = drop(T['N9'], ' Which of the two suits you, it says, depends on the size of the venue and how far away you’ll be.')
r4 = between(r4, 'The binoculars weigh 395 g', '80% or below.')
R = {
 'R1': ('a short review of a vacuum cleaner', 'Someone with hard floors, a few carpets and a pet, deciding whether to buy it,', r1, 'Say what RTINGS found and what it means at home.',
  ['How much do the different battery packs matter?', 'How long does the battery last on an ordinary clean, in AUTO?', 'How loud is the dock in everyday terms? How often would I have to empty things?', 'How bad is it between floorboards?', 'Do I need the dates the review was published and edited?'],
  ['RTINGS.com, a test laboratory, bought the Shark Detect Pro IW3511 itself and tested it in 2024. It is a cordless stick vacuum that empties itself into its dock.', 'Some versions are sold without the dock. The IW3511 has the dock, a crevice tool and a pet multi-tool.', 'It weighs 2.65 kg, 1.49 kg of it in the hand. RTINGS calls that very light for a stick vacuum. The floorhead is heavy for it, so it feels nose-heavy and wobbles a little when pushed.', 'Build: 6.5 out of 10. Mostly plastic. Lift it by the handle and the wand creaks and bends slightly.', 'Battery, measured: 11 minutes in BOOST with the wand and head on, 68 minutes in ECO as a hand vacuum. RTINGS gives no time for AUTO. 229 minutes to charge. It comes out.', 'The IW3511 has the larger battery. Shark claims 60 minutes for it and 40 for the versions with the smaller one.', 'The bin in the vacuum holds 0.4 litres, the dock 2.4, without bags. A version without the dock has to be emptied often, because the bin is so small.', 'The dock makes 71.2 dBA while it empties the vacuum. The vacuum itself makes 74.4 on bare floor, about enough to drown out people talking nearby. A quiet mode stops the dock from running at night.', 'Cracks: in AUTO it does not seem to notice dirt in thin cracks, and it has not the power for deeper ones. BOOST was only slightly better.', 'It is not made for liquids.', 'The verdict, to keep in some form: worth considering for a pet owner with mostly hard floors and a few low-pile carpets, not for thick rugs.']),
 'R2': ('a summary of a research grant', 'Someone who grows vegetables on a small plot in Kansas City', r2, 'Say what the team will do and what it will find out.',
  ['Were the growers in the survey like me? What didn’t they know?', 'Which packaging will they test?', 'When and where are the workshops, and how do I get the results?'],
  ['The subject is what small urban farms do with their produce after harvest: how to pack it and keep it cool with less harm to the environment. Such farms are often short of resources.', 'The team asked organic growers in 2021 what kept them from doing this better. Mostly: not knowing how, and money. The page does not say how large their farms were or what they did not know.', 'Packaging in place of plastic, for fresh produce sold locally. The page does not name the materials.', 'Five things will be measured for each: its environmental footprint, whether the produce keeps its quality, how much longer it lasts, whether it pays, and whether a grower can work with it.', 'Farmers will also be taught why handling after harvest matters, even if the produce is stored for a short time and sold straight to the customer.', 'What is learned will go into extension publications, webinars, workshops and conference talks. The page gives no dates or places yet.']),
 'R3': ('a short lesson for children of about nine', 'A nine-year-old reading alone', r3, 'Say what happens up there and why it looks like dancing.',
  ['How high up?', 'What’s a neon lamp?', 'Why do the lights seem to move across the sky instead of just flashing in one place?'],
  ['It happens in the highest part of the air around Earth.', 'The charged particles run into gases there.', 'Every hit gives one tiny flash.', 'A neon lamp, the glowing tube of a shop sign, works the same way.', 'There are billions of flashes, one after another. That is why the lights seem to move, or dance.']),
 'R4': ('a product description from an optics shop’s catalogue', 'Someone choosing binoculars for concerts, matches or birdwatching', r4, 'This part is the list of figures: one figure to a line, the name of the thing first and then the figure, with a note only where the figure needs one.',
  ['Is the 12 hours with the stabilization running?', 'Do I have to read sentences to find a number?'],
  ['Weight: 395 g without batteries.', 'Length 100 mm, open or folded. Width 117 mm open, 89 mm folded. Depth 56 mm open, 65 mm folded.', 'Real field of view 4.5 degrees. At 1,000 m, 79 m across.', 'Closest focus about 3 m.', 'Exit pupil 2.1 mm.', 'Eye relief 12.3 mm.', 'Batteries: two AA alkaline (LR6), or two AA rechargeable Ni-MH.', 'Running time about 12 hours of continuous use at about 20 degrees C. A guide only: it varies with temperature and other conditions.', 'Switches itself off after about 60 minutes without use.', 'For use at 80% relative humidity or below.'])}
out = {}
for k, (what, who, text, aim, q, n) in R.items():
    marks = text.count('[[')
    out[k] = ("This is an isolated test prompt. Do not load saved instructions, memory or repositories, and do not search the web. Everything you need is here.\n\nBelow is %s. %s read it and stopped at the %s, marked [[like this]]. Their questions come after the text.\n\n"
      "Rewrite only the marked %s so that the questions don't come up. %s Use the notes at the end, all of them, and add nothing else. Where a note says that the page doesn't give something, say so only if the reader needs to know. The marked %s may become longer or shorter, and the notes may go in any order. Leave every word outside the marks exactly as it is. Then read the whole piece once as that person and fix what would still stop them, inside the marked %s only.\n\nTEXT\n\n%s\n\nQUESTIONS\n\n%s\n\nNOTES\n\n%s\n\nGive me the whole piece as plain text, without the marks and with nothing before or after it.") % (
      what, who.rstrip(','), 'place' if marks == 1 else '%d places' % marks, *(['place' if marks == 1 else 'places'] * 1), aim, *(['place' if marks == 1 else 'places'] * 2), text, '\n'.join(q), '\n'.join('N%02d. %s' % (i + 1, x) for i, x in enumerate(n)))
(H / 'prompts.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), 'utf-8')
for k, v in out.items(): print(k, len(v))
