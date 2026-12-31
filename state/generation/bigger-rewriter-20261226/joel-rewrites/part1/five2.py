import json,hashlib
L=json.load(open('live.json')); M=json.load(open('merged.json')); T='/home/claude/lab27/state/generation/bigger-rewriter-20261226/'
N={('neuro-de-armoring',9):'Another thing to check before you start is your kidneys, because this protocol has you eating way more potassium than you’re probably used to. If they’re weak, they can’t get rid of the extra and it builds up in your blood. That can also happen if you take an ACE inhibitor or an ARB for your blood pressure, since those make your body hold on to potassium. So consult a doctor first if any of that is you, or if you’ve got a heart condition.',
('neuro-de-armoring',64):'Food instead of capsules: If you hate swallowing capsules, there’s fish. Most supplements you could never get enough of that way, but about 170g of Atlantic mackerel gives you the whole 800mg, since it has more PS than any of the others (~480mg/100g). Herring has ~360mg, so you’d have to eat more of it. Tuna only has ~194mg, and with all the mercury in it, it’s not one to eat every day anyway. The studies did all use capsules though, not fish.',
('neuro-de-armoring',91):'The Target: Aim for 4,700mg of potassium a day. That’s what the official recommendation used to be, before they came down to the Adequate Intake above, and it’s still far less than people were eating in the Stone Age. You’ve probably seen the old number without knowing it: when a food label in the US says 10% of your Daily Value of potassium, it means 10% of 4,700mg. If you’re losing potassium, you’ll need even more than that, like when you have diarrhea, or you’re on a water pill that flushes it out, or you were born with kidneys that pass too much of it (NIH, 2022; Cruz, et al, 2001).',
('inner-child-therapy',341):L['inner-child-therapy'][341]['t'].split(' But what if the attacks')[0]+' Of course, if you’re getting attacks almost every day, you can’t just move into the ER.',
('inner-child-therapy',342):'In that case I’d ask to see a chronic pain specialist, and get them to write down a plan with you for the flare-ups you already know are coming, including which new or severe signs mean you go to the ER right away. And if your tests come back normal, that doesn’t mean you’re imagining the pain. If something finally helps, great, but that doesn’t tell you what’s been causing it, so don’t let amelioration of symptoms be the end of the investigation.'}
def cur(l,i): 
    if (l,i) in N: return N[(l,i)]
    v=M[l].get(str(i)); return '\n\n'.join(x[2] for x in v) if v else L[l][i]['t']
out={}
for l,a,b in (('neuro-de-armoring',8,12),):
    t='\n\n'.join(cur(l,i) for i in range(a,b) if L[l][i]['tag'][0]!='h'); out['%s|%d-%d'%(l,a,b)]=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest())
json.dump(out,open(T+'checks271.json','w'),ensure_ascii=False,indent=0); print({k:len(v['text'].split()) for k,v in out.items()})
json.dump({'%s|%d'%k:v for k,v in N.items()},open('five.json','w'),ensure_ascii=False,indent=1)
