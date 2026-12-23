#!/usr/bin/env python3
"""Wave 22's seven packets and briefs. P1, P2, P3, R1 and R2 start from their old facts; P4 and P5 are new.
The new words for products are LIST. "asked" is what an earlier version's reader stopped at and what the source says (version 3, step 7)."""
import hashlib, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; G = H.parent; sys.path.insert(0, str(H.parents[2] / 'scripts'))
from wave_brief import brief
V3 = " End when the last fact is told. Give each fact a sentence with room for its condition. Don't pack two or three facts into one sentence to save words; if the facts need more words than this, use them. Don't write about what isn't known."
LIST = "Then the figures as a plain list: what is measured, a colon, and the figure, with no sentences."
SP = ["https://www.specialized.com/us/en/turbo-como-20-650b/p/133846", "https://www.specialized.com/us/en/roubaix-elite/p/128886"]
FORM = "A product description is a few short paragraphs and then the figures as a list. Tell the reader what they would want to know in the order they would ask it: %s. " + LIST
old = lambda d, k: json.loads((G / d / 'targets.json').read_text('utf-8'))['packets'][k]
W21, W20, W19 = 'locked-test-wave21-20261223', 'version3-wave20-20261223', 'full-facts-wave19-20261223'
P = {}
p = old(W21, 'K9b'); assert p['form'].endswith('Then the figures.'); p['form'] = p['form'].replace('Then the figures.', LIST)
p['facts']['F11'] = p['facts']['F11'].replace('It came in', 'It comes in')
p['asked'] = ["The sensor came from nowhere. The source says only that the frame is made to take it, as it takes a rack and mudguards.", "One sentence in the past tense made the bicycle sound as if it were no longer sold. Write as the catalogue did at the time, in the present."]
P['P1'] = p
p = old(W20, 'K9'); assert p['form'].endswith('Then the figures.'); p['form'] = p['form'].replace('Then the figures.', LIST); p['real_pieces'] = SP
p['asked'] = ["How the cutters give different sizes when every size is 8 inches one way. The source: on cut paper, for two-sided prints, the cutting position can be set anywhere from 4 to 8 inches along the width.", "Whether the Mac software exists. The source, from June 2024, says only that it will be available in spring 2025."]
P['P2'] = p
p = old(W19, 'F4'); p['real_pieces'] = SP; p['words'] = '400 to 540'
p['form'] = FORM % "what they are and what they're for, how steady the picture is, what they're like to carry and hold, what the picture is like, and how long the batteries last"
p['asked'] = ["What the choice between the two models comes down to. The source: the 10x25 S magnifies 10 times and shows 94 m across at 1,000 m, against 12 times and 79 m for this one.", "What happens with the batteries on a long day. The source: about 12 hours of continuous use at about 20 degrees C, and they switch off only after about 60 minutes in which nobody has touched the controls."]
P['P3'] = p
P['P4'] = {"piece": "a product description for a manufacturer's catalogue", "words": "380 to 500",
 "scope": "The Tanita KD-321, a digital kitchen scale that can also show millilitres.",
 "reader": "Someone who bakes bread at home and wants a scale for yeast as well as for flour.",
 "source": "High Precision Digital Scale with Liquid Measurement Mode, KD-321, Tanita Health Equipment HK, undated, https://www.tanita.asia/hk/product-pages/high-precision-kitchen-scale-with-mirco-mode/high-precision-digital-scale-with-liquid-measurement-mode-kd-321",
 "real_pieces": SP, "form": FORM % "what it is and what it's good for, how small and how large an amount it weighs, how it measures water and milk, and how it's cleaned and put away",
 "limits": "No price, no guarantee, no battery life. Don't say that batteries are included, or point out that this isn't said. Don't say up to what weight it shows tenths of a gram. Don't say that it's accurate to 0.1 g; that is the smallest step it shows. Don't say that the scale itself can be washed.",
 "facts": dict(("F%02d" % i, f) for i, f in enumerate([
  "It's a digital kitchen scale. Tanita recommends it above all for making bread.",
  "It has a micro mode that shows the weight in steps of 0.1 g. That suits yeast and seasonings, of which you need very little.",
  "It weighs up to 3 kg, so large quantities of ingredients can go on it too.",
  "At the touch of a button the display changes from grams to millilitres.",
  "In millilitres it measures water or milk, so you don't need a measuring cup. It's meant for ordinary milk.",
  "The millilitres are calculated by the scale.",
  "The tray is stainless steel. It comes off and can be washed.",
  "It comes with a case to keep it in.",
  "Figures: 150 mm wide, 35 mm high, 210 mm deep.",
  "Figures: weight 573 g.",
  "Figures: most it weighs 3 kg; smallest step 0.1 g.",
  "Figures: power, two AA batteries.",
  "Figures: colour silver; made in China; product code KD-321."], 1))}
P['P5'] = {"piece": "a product description for a manufacturer's catalogue", "words": "360 to 480",
 "scope": "The Rapesco Zero-01L in silver, a full-length desktop stapler.",
 "reader": "Someone who buys supplies for a small office or works at home, and wants to know how much paper it takes and which staples to order.",
 "source": "Rapesco Zero-01L Full Length Stapler – Silver, Rapesco Worldwide, undated, https://rapesco.com/product/rapesco-zero-01l-full-length-stapler/",
 "real_pieces": SP, "form": FORM % "what it is and where it's used, how much paper it takes and with which staples, how it's loaded, what else it does, and how it's made",
 "limits": "No price, weight or measurements. Don't say how many staples a strip has, or that staples are included, or point out that this isn't said. Don't say what weight of paper the sheets are. Don't say that it's all metal. Give no conditions for the guarantee.",
 "facts": dict(("F%02d" % i, f) for i, f in enumerate([
  "It's a desktop stapler for the office and the home office, designed to be comfortable to use.",
  "It staples up to 50 sheets.",
  "For 2 to 20 sheets it takes Rapesco 26/6 mm or 24/6 mm staples.",
  "For 15 to 50 sheets it takes 26/8 mm or 24/8 mm staples. From 15 to 20 sheets either length will do.",
  "Rapesco says to use its own staples for the best results.",
  "It takes a full strip of staples and is loaded from the front, by pressing a button.",
  "The anvil turns, so that it can pin as well as staple.",
  "The chassis is metal and the casing is ABS plastic.",
  "It has a small window for your name or initials.",
  "It has a 25-year guarantee.",
  "Figures: product code 0377; colour silver."], 1))}
p = old(W21, 'K3a')
p['asked'] = ["How a speaker hangs from a mirror or a shelf. The source: the carabiner opens easily and clips onto things, and the reviewer could easily change where it hung.", "How to make it face you when it can't stand. The source: it sounds best facing you, so you need somewhere to hang it."]
P['R1'] = p
p = old(W21, 'K10a')
p['asked'] = ["Whether 'anywhere' means anywhere in the world. The source: the login opens some databases from anywhere in Australia, and it stops opening eResources for visitors once they've gone home.", "Whether someone from abroad has to be living in Australia. The source: they can apply while they're living in Australia, or shortly before a visit."]
P['R2'] = p
if __name__ == '__main__':
    (H / 'targets.json').write_text(json.dumps({"checked": "P1, P2, P3, R1 and R2: the answers under 'asked' taken from the source pages, opened again on 23 Dec 2026, 10:42 to 10:44 UTC. P4 and P5: every fact checked by the coordinator against the page's own words, opened in the laptop's browser at the same time.",
      "swaps": "P4 and P5 are the chat's second choices. The first for P4 (an OXO scale) contradicts itself on its smallest step (0.1 oz and 1/8 oz) and has almost no figures. The first for P5 (a Novus stapler) opened through a bot check. The real pieces for all five products are wave 21's two bicycle descriptions, so that the form is the only new thing; the chat's own two were a model-kit listing and a paint-shop listing.",
      "packets": P}, indent=1, ensure_ascii=False), 'utf-8')
    o = {}
    for k, v in P.items():
        w = dict(v); a = "\n\nAn earlier text on this subject stopped its reader in these places. Write yours so that these don't come up. What the source says may be used:\n" + '\n'.join('- ' + x for x in v['asked']) if v.get('asked') else ''
        w['limits'] = v['limits'] + a
        o[k] = brief(w, ['[[REAL1]]', '[[REAL2]]'], words=v['words'], piece=v['piece'], v1=True, kind=True, form=v['form'] + V3)
    (H / 'prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    L = ['%s %s' % (k, hashlib.sha256(v.encode()).hexdigest()[:16]) for k, v in o.items()]; (H / 'brief-hashes.txt').write_text('\n'.join(L) + '\n'); print('\n'.join(L))
