# builds v11-prompts.json: wave 21's prompt (locked-test-wave21-20261223/prompts.json, K3a) with E09's and E07's claims in place of the facts
import json,re,hashlib
P=json.load(open('../locked-test-wave21-20261223/prompts.json'))['K3a']; R=json.load(open('v11-real.json'))
tail=P[P.index('Where one thing depends on another'):]
COMMON=" End when the last fact is told. Give each fact a sentence with room for its condition. Don't pack two or three facts into one sentence to save words; if the facts need more words than this, use them. Don't write about what isn't known. You decide the order. The reader has to be able to do or understand what it is for from it. The facts above are notes; write the section in your own sentences."
assert COMMON.strip() in P
T={}
T['E09']=dict(kind="Write a practical guide for a website, about 580 to 760 words, for this reader. It will be labelled as written by a model.",
 subject="Getting a bicycle ready for riding to work in the rain.",
 reader="Someone who rides to work, puts the bicycle away when rain is forecast, and wants to know what to change on it.",
 facts=["On a wet ride, the dirty water the tires throw up from the road usually soaks you more than the rain itself.",
 "The biggest improvement for wet weather is full-coverage fenders, also called mudguards: full-length ones that follow the curve of both wheels closely. The short clip-on kind does very little.",
 "A flexible mudflap at the bottom of the front fender keeps water from splashing straight onto your feet and the chain.",
 "An example, and it has to be called fictional: Alex, a commuter, rides a standard hybrid bike four miles each day through a rainy coastal town to an architecture firm. With the fenders, Alex only has to hang up a damp rain jacket at the office; before, it took a complete change of clothes. With a few adjustments Alex gets to work dry and safe, with no mechanical failures.",
 "Many riders put their bikes away as soon as the forecast looks bad.",
 "Besides keeping the spray off, a bike for all the year needs grip on the road, a protected drivetrain, and to be seen.",
 "Wet pavement takes away a good deal of traction, and rain washes broken glass and sharp bits of metal into the lane you ride in.",
 "If your tires are worn, or are narrow racing tires, replace them with wider, puncture-resistant commuter tires. A supple rubber compound grips better on wet asphalt and slick painted surfaces.",
 "Lowering the tire pressure slightly puts a little more rubber on the road and makes the ride more stable. Stay within the manufacturer's recommended range.",
 "Water on the rims or rotors reduces stopping power, and road grit wears brake pads away like sandpaper.",
 "With rim brakes, switch to softer pads made for wet weather, which channel water away from the rims. With disc brakes, check the thickness of the pads regularly so that the brakes keep working consistently.",
 "In a downpour ordinary dry lubricant soon washes off the chain, which leaves it prone to rust and early wear.",
 "Clean the chain thoroughly with a degreaser, then apply a lubricant made for wet conditions.",
 "The oil in a wet lubricant is thicker. It repels water and clings to the metal rollers even in heavy rain, but it picks up more dirt. So wipe the chain with an old rag after particularly wet rides; otherwise oil and dirt can form a grinding paste.",
 "Rain and fog make it harder for drivers and cyclists alike to see, so use lights even in daylight: a bright white one on the handlebars and a red one on the seatpost or rear fender.",
 "Both lights need reliable rubber seals against water. A leak can short-circuit the electronics in inexpensive lights.",
 "Reflective tape on the frame and wheel rims needs no power. It catches the light of car headlights as they sweep across an intersection.",
 "With the bike set up this way you can trust it on wet streets, and a rainy morning needn't mean a crowded bus or a traffic jam."],
 limits="Name no brands, prices or pressures. Don't say the changes make riding in the rain free of danger. Don't write as if you had ridden the bicycle.",
 order="Tell the reader what they would want to know in the order they would ask it: how to stay dry, how to keep a grip on the road and stop, how to look after the chain, and how to be seen.")
T['E07']=dict(kind="Write a piece for the public that explains how something works, for a science website, about 600 to 780 words, for this reader. It will be labelled as written by a model.",
 subject="How vaccination leaves the body with an immune memory.",
 reader="An adult without training in biology who has been vaccinated and wonders how the body can remember it.",
 facts=["When a vaccinated person meets the real virus or bacterium, the immune system may already know how to recognize it. Some cells that learned to recognize it during vaccination can survive long after the material they responded to has gone.",
 "What it learns to recognize is a distinctive structure on the pathogen, called an antigen.",
 "A vaccine presents a carefully chosen part of the pathogen, or instructions for making that part, in a form too weak or incomplete to cause the disease itself. So the body can rehearse its response.",
 "Cells that normally patrol the body for signs of danger detect the foreign material and sound the alarm. Specialized cells display fragments of the antigen to white blood cells called lymphocytes. That gives the adaptive immune system a precise target, which it can learn to recognize for a long time.",
 "There are a great many different lymphocytes, but only a few have receptors that fit a particular antigen well. Those few are selected to multiply.",
 "This first response is called the primary response. In it, helper T cells coordinate the work of other cells. Depending on the vaccine's design, cytotoxic T cells may also learn to destroy infected cells.",
 "B cells begin to make antibodies, proteins that bind to the antigen. An antibody can mark its target for removal or block its entry into cells.",
 "Some of the B cells that responded move into specialized areas of lymphoid tissue. There the genes for their antibodies go through repeated rounds of mutation, and each round favors the cells whose antibodies bind more tightly.",
 "Vaccines vary in how strongly they stimulate that process, and different pathogens call for different combinations of antibodies and T cells.",
 "Once the antigen is gone, a fraction of the cells survive as memory B cells and memory T cells. They live long and can still recognize the particular targets their receptors learned during vaccination.",
 "So the memory is a different population of cells from the one at the start, not a copy of the vaccine stored somewhere. Often antibodies also go on circulating for months or years.",
 "If the same antigen turns up again, memory B cells can quickly become cells that turn out large quantities of antibodies. Memory T cells can resume their work as helpers or killers with less delay than naive T cells, which haven't met their target yet.",
 "So the secondary response is quicker and usually stronger than the first. The immune system may stop the pathogen before it can multiply freely; then the person may have a milder illness or never develop symptoms.",
 "Vaccination doesn't always protect, and the protection may not last. Some antigens change so much that the receptors of memory cells formed against an earlier version no longer fit very well.",
 "Some immune responses also fade with time. That is why certain vaccines are given in a series or repeated later. The first dose may serve mainly to establish recognition; a later dose can increase the number of memory cells and help them mature.",
 "Live attenuated vaccines, inactivated vaccines and those based on proteins or nucleic acids differ in which parts of the immune response they emphasize. All make use of immunological memory.",
 "By choosing antigens the immune system can meet safely the first time, a vaccine gives the body that experience without the full cost of infection. It can then recognize the real pathogen when it arrives."],
 limits="Name no particular vaccine, disease or company. Give no figures for how well vaccines protect or how long. Don't tell the reader whether to be vaccinated.",
 order="Tell the reader what they would want to know in the order they would ask it: what the body learns to recognize, what happens after the injection, which cells stay and how they remember, what happens when the real germ comes, and why the protection sometimes fails or fades.")
out={}
for k,t in T.items():
    s="This is an isolated test prompt. Do not load saved instructions, memory or repositories, and do not search the web. Everything you need is here.\n\n"
    s+=t['kind']+"\n\nSubject: "+t['subject']+"\nReader: "+t['reader']+"\n\nFacts. Use every one, with its conditions and numbers, and add none:\n"
    s+="\n".join("F%02d. %s"%(i+1,f) for i,f in enumerate(t['facts']))+"\n\nLimits: "+t['limits']+"\n\n"+t['order']+COMMON+"\n\n"+tail
    s=s.replace('[[REAL1]]',R[k][0]).replace('[[REAL2]]',R[k][1]); assert '[[' not in s
    out[k]=s; print(k,len(s),len(t['facts']),hashlib.sha256(s.encode()).hexdigest())
json.dump(out,open('v11-prompts.json','w'),ensure_ascii=False,indent=1)
