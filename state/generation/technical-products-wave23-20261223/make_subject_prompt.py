#!/usr/bin/env python3
"""Wave 23's one subject prompt: wave 22's wording, with eight products in two groups and a second choice for each.
It doesn't say why there are two groups, and it asks for no real pieces: all eight get wave 21's two."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
T = """This is an isolated test prompt. Do not load saved instructions, memory or repositories. Search the web and open every page you use.

Pick eight real, ordinary products of different kinds, from eight different makers, and a second choice for each from yet another maker. For each, give the facts a writer would need to write the text below, without looking anything up. Label them T1 to T4 and S1 to S4, and the second choices T1x to T4x and S1x to S4x.

The text: a product description for a real product, from the maker's own published product or specification page

T1 to T4: the maker's page names parts or components of the product and gives at least ten figures (measurements, capacities, ratings and so on).
S1 to S4: a thing for the home, the office or the garden, and the maker's page gives six figures or fewer.

These subjects are taken, so choose others, of other kinds and from other makers: bicycles, photo printers, binoculars, cameras, kitchen scales, staplers, Bluetooth speakers, vacuum cleaners, kettles, bicycle lights; Nikon, DNP, Canon, Trek, Specialized, Tanita, Rapesco, Novus, OXO, JBL, Shark, Swan, Zefal.

Every page has to open in an ordinary browser without a sign-in, a paywall or a check for humans, and be a web page, not a PDF. The facts have to be on that one page.

For each one give:
1. Subject, in one line, and who the reader is and what they need the text for.
2. The one source page: its title, publisher, date and full address. It must be open to anyone, in English, plain HTML if possible. Different countries across the set, and ordinary products rather than famous ones.
3. Eight to fourteen numbered facts from that page (F01, F02 and so on), each in your own plain notes with its numbers, names, conditions and dates, and the few words of the page it rests on. Keep the odd details. Where the page leaves something open, say that it does; don't fill it in.
4. What the text must not say, because the page doesn't support it.

If you couldn't open a page, say so and choose another. Don't write the texts themselves."""
(H / 'subject-prompts.json').write_text(json.dumps({"subjects": T}, indent=1, ensure_ascii=False), 'utf-8')
