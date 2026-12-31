# where each rewrite goes: M[lane][live paragraph] = [(key, how, text)]; how: his | combined.  OTHER = second version of a place; CUT = the live post has dropped the point
import json,re
O={o['n']:o for o in json.load(open('pack.json'))}; L=json.load(open('live.json'))
TYPO={14:[('rather than on a drug trip','rather than a drug trip')],3:[('too little cortisol and have','too little cortisol can have')],6:[('you gain access all of','you gain access to all of'),('to as free as','to be as free as'),('here.  I','here. I')],17:[('opportunity,  it','opportunity, it')],22:[('principle ones studied','principal ones studied'),('mushroom strain seems','mushroom strain, seems'),('[Altered States Guide] (badtrips.u-dont-exist.com)','Altered States Guide')],26:[('and dow did','and how did')],37:[('like Jim Carey','like Jim Carrey'),('the Emmy’s','the Emmys')],40:[('can make help smooth','can help smooth')],51:[('more than  1.8','more than 1.8')],56:[('mechanical approach. The Imagery','mechanical approach, the Imagery'),('a trial  on','a trial on')],73:[('if your have','if you have')],79:[('this love?  Is','this love? Is')],82:[('sleep and mood.  I','sleep and mood. I')],83:[('Failed You If','Failed You: If')],90:[('it has become to carry','it has come to carry')],101:[('experience  you','experience you'),('a price  or','a price or')],102:[('but they so far they','but so far they')],105:[('good member.  Try','good member. Try')],36:[('or you a fresh perspective by','or get a fresh perspective by')],118:[('SSRIs and finasteride users','SSRI and finasteride users')],123:[('from this life.  A','from this life. A')],13:[('in a rats','in rats')],69:[]}
seen=set()
def P(n,k=0):
    t=[p for p in O[n]['his'].split('\n') if p.strip()][k].strip()
    for a,b in TYPO.get(n,[]):
        if a in t: t=t.replace(a,b); seen.add((n,a))
    return t
def sub(t,*ab):
    for a,b in ab:
        assert t.count(a)==1,(a,t[:80]); t=t.replace(a,b)
    return t
lv=lambda l,i:L[l][i]['t']
M={l:{} for l in list(L)+['intentional-communities']}
def his(l,i,n,k=0,): M[l].setdefault(i,[]).append((n,'his',P(n,k)))
def com(l,i,n,t): M[l].setdefault(i,[]).append((n,'combined',t))
R='romance'
his(R,201,1); com(R,444,4,sub(P(4),('to remember that show).','to remember that show, he taught how to reframe attacks as unskillful attempts to help).')))
his(R,196,10); his(R,85,12); his(R,179,16); his(R,133,21); com(R,182,25,sub(P(25),('toward their actual dad.','toward their actual dad (as I did with Ann, my first wife).')))
a,b=P(26).split(' Has your judgment'); com(R,144,26,a+lv(R,144)[lv(R,144).index(' Not doing can'):]); his_145='Has your judgment'+b; M[R][145]=[(26,'his',his_145)]
t=P(30); com(R,269,30,t[:t.index(' Reduced breathing')]+lv(R,269)[lv(R,269).index(' Even without work'):].replace('  I explain',' I explain'))
his(R,213,31); his(R,47,49); com(R,377,54,sub(lv(R,377),('can get away without much outside support','can manage just fine without much help from other people'))); com(R,382,54,'And if both people are really falling apart, there is only so much anyone else can do.')
his(R,261,57); his(R,217,58); his(R,441,59); his(R,38,65); t=P(67); M[R][126]=[(67,'his',t[t.index('When we have sex'):])]
his(R,214,68); his(R,442,71); his(R,262,78); his(R,445,81); his(R,198,96)
N='neuro-de-armoring'
t=lv(N,65); com(N,65,3,sub(t,('PS probably won’t do much for you if your cortisol isn’t high.','we shouldn’t assume your cortisol level is high. If it’s not, PS probably won’t do much for you.')))
h=P(3); com(N,66,3,'Being “wired but tired” can indicate high cortisol, but too little cortisol can have many of the same symptoms as when it’s too high, and other things can cause it too, so how you feel can’t tell you for sure. Only a lab test can tell the difference, like a 4-point salivary cortisol test, which samples your saliva 4 times from morning to night. Adrenal disease does show physical signs though. '+sub(h[h.index('When cortisol goes too low'):],('darkening of skin or gums, GI distress','darkening of skin or gums, and GI distress'))+' If you have any of these, see a doctor instead of taking PS.')
his(N,12,19); com(N,13,19,sub(P(19,1),('under 90 BPM, since','under 90 BPM (Systema breathing helps), since')))
his(N,49,119); his(N,50,22,1)
t=P(28); com(N,73,28,sub(t,('The thing people complain about most is the “choline headache”','What people complain about fairly often in forums is the “choline headache”'),(t[t.index('Other stop signs include'):],'Stop taking UMP if you get racing thoughts or jitteriness (which can lead to insomnia), irritability, emotional flatness, nausea, stomach cramps, or loose stools.')))
t=re.sub(r' +',' ',P(34)); com(N,15,34,sub(t,('Agmatine Warning (The “Voltage Regulator”): Agmatine acts','Agmatine, the “voltage regulator”, acts'),('on the imidazoline and alpha-2 adrenergic tone','on imidazoline/alpha-2 adrenergic receptors')))
com(N,10,38,sub(P(38),('Behavioral Warning (watch out for isolation): In this','In this'),('don’t isolate completely, because','don’t isolate completely (the isolation trap), because')))
his(N,92,41); his(N,62,43); com(N,38,48,sub(P(48),('While NMDA receptor opening is the main spark that starts up neuronal excitation','While NMDA receptors are the main door calcium comes in through when glutamate fires'),('This time it’s D-serine','This time what opens it is D-serine')))
his(N,97,51); com(N,98,51,sub(lv(N,98),('Broccoli sprouts are the easy way to get sulforaphane.','Broccoli sprouts are a convenient way to get your sulforaphane.')))
his(N,80,61); com(N,18,66,sub(P(66),('Uridine & 5-HTP Warning if you use psychedelics: We’re using these two supplements here','We’re using uridine and 5-HTP here'),('Do not use it anywhere','Do not use 5-HTP anywhere')))
t=P(113); com(N,48,113,sub(t,('Why don’t these drugs work for calcified PTSD?','Why do these drugs so often fail on calcified PTSD?'),('[brain injury repair]','brain injury repair'),(t[t.index('And the salts work for rats'):],'And BHB injections work for rats with trauma, although in humans it’s still an open question whether the salts work as well as the keto diet (Engelhardt, et al, 2026).')))
his(N,149,73); his(N,150,73,1); his(N,151,73,2)
com(N,17,75,sub(P(75),('cause dizziness,','cause dizziness (it can lower your blood pressure),')))
t=P(82); com(N,76,82,sub(t,('helped his sleep and mood. I’d','helped his sleep and mood. 5-HTP skips over that bottleneck, because your body uses it to make serotonin directly, so people who respond to it can feel it quickly, although it’s not as strong for sleep or mood as some hype it up to be (see this broad review of 5-HTP). I’d'),(t[t.index(' And watch out for serotonin'):],'')))
his(N,47,83)
t=P(98); com(N,83,98,sub(t,('how you handle salt.','how you handle salt (see Electrolytes in the Shield).'),('there’s Strategy A, the “Crisis Mode”. You drink BHB (beta-hydroxybutyrate) salts','you can’t wait the few days it takes a keto diet to get your liver making ketones. So there’s Strategy A, the “Crisis Mode”: you drink BHB (beta-hydroxybutyrate) salts'),('clear quickly, while you’re in a crisis,','clear quickly, because you’re in a crisis,'),(t[t.index(' And one study shows'):],lv(N,83)[lv(N,83).index(' But the ketones from one drink'):])))
his(N,71,106); t=P(111); com(N,82,111,sub(t,('there’s much more research on the possible relationship between brain energy and anxiety or depression.','there’s much broader research on keto for mental illness, like the PTSD case reports in the “Hardened” Circuit section.')))
com(N,142,114,sub(P(114),('To get a sense of what the agmatine does for you, pick a day to introduce it when you’re not also starting any of the other things I’ve suggested.','Pick a day to introduce it when you’re not also starting any of the other things I’ve suggested, so you can get a sense of what the agmatine does for you.'))); his(N,143,114,1); his(N,144,114,2); his(N,28,116); com(N,29,116,sub(P(116,1),('slow breathing,','slow breathing or Systema breathing,'))); his(N,14,118); his(N,39,124)
B='bad-trips'
his(B,112,5,1)
t=P(13); com(B,81,13,sub(t,('I would also use topical','During the seizure, alongside any rescue medicine, I would also use topical'),('Oral CBD isolate is approved for Lennox-Gastaut seizures, Dravet syndrome and','Purified oral CBD is approved for the seizures of Lennox-Gastaut syndrome, Dravet syndrome and'),(t[t.index(' For focal seizures like'):],'')))
com(B,84,13,sub(lv(B,84).replace("'",'’'),('As for topical CBD, it hasn’t been well-studied.','And topical CBD hasn’t been well-studied.')))
com(B,85,13,sub(P(13,2),('while a seizure continues.','while a seizure continues, since the rescue medicine comes first.')))
com(B,36,14,sub(P(14,6),('with professional integration counselors','with trained professionals'))); com(B,39,14,sub(P(14,9),('is the number for suicidal or mental-health crisis','is the number for a suicidal or mental-health crisis'),('Another text-only option is Crisis Text Line, which','Another option, which is all text (WhatsApp included), is Crisis Text Line, which')))
t=P(17); com(B,360,17,t[:t.index(' And even though every')]+t[t.index(' It’s like if someone'):]); his(B,361,17,1)
t=P(18); com(B,47,18,sub(t[t.index('Also try having'):],('give them a 5mg lick of it (See humic acid evidence here.).','give them a 5mg lick of it. It can help a lot, in my experience, but I’m still collecting data from others. (See humic acid evidence here.)'),(', although I find it works best with ayahuasca, loveyhuasca, DMT and 5-MeO-DMT. More info at sniffrelax.com','. More info at sniffrelax.com. I find these work best with ayahuasca, loveyhuasca, DMT and 5-MeO-DMT. With shrooms, iboga, or LSD they can still be somewhat helpful, but not nearly as amazing.')))
for k in (1,2,3): his(B,300+k,32,k)
his(B,294,70,1); his(B,285,74); his(B,286,74,1); his(B,379,84); com(B,229,89,sub(P(89),('of the extract paste.','of the extract paste (the dried juice).')))
his(B,208,102); his(B,306,122); his(B,307,122,1); his(B,308,122,2)
C='inner-child-therapy'
his(C,532,15); his(C,466,20); his(C,467,20,1); t=P(45); M[C][257]=[(45,'his',t[:t.index(' “God, grant')])]
his(C,529,55); his(C,494,90); his(C,495,90,1); his(C,74,93); his(C,440,105); his(C,184,109); his(C,181,121); his(C,343,112)
G='healing-the-gut'
t=P(8); com(G,25,8,sub(t,(', while your small intestinal epithelium runs on glutamine','')))
t=P(11); t=t[:t.index(' [again')]; q=lv(G,26); com(G,26,11,sub(t,('Glutamine also fuels that same cycle','But glutamine is still the main thing those cells need. It also fuels that same cycle'))+' '+sub(q[q.index('Those acids do help'):],('Those acids do help you absorb iron,','The acids do help you absorb iron,')))
t=lv(G,23); i,j,k=t.index('L-Glutamine (watch'),t.index('Take 5g a day as a baseline'),len(t); D='Start with a baseline of 5g a day, to keep your enterocytes fed. Take it away from meals, so it doesn’t have to compete with the amino acids in your food to get absorbed. High-intensity or high-volume training, like CrossFit or intense cardio, causes a breakdown of the gut lining, because your body sends blood away from your gut to the muscles you’re working, so your enterocytes get less oxygen and fuel. '
D+=sub(t[t.index('Glutamine taken two hours before'):],('or your whole system is under a lot of stress, raise it to 10-30g','or if your whole system is under a lot of stress, raise it gradually to 10-30g'))
M[G][23]=[(29,'live',t[:i]),(29,'his',P(29,1)),(29,'combined',D)]
com(G,24,29,sub(lv(G,24),('CAUTION: a lot of cancers feed on glutamine too, to fuel their growth.','CAUTION: bear in mind that a lot of cancers feed on glutamine too.')))
his(G,71,39); com(G,55,117,sub(P(117,1),('keeping the infection from','keeping the overgrowth from'))); com(G,56,117,sub(P(117,2),('(which requires 36 hours of fermentation)','(which requires 36 hours of fermentation at home)'),('boosts oxytocin.','boosts oxytocin (a bonding hormone).'))); his(G,57,117,3); his(G,58,117,4)
com(G,59,117,sub(P(117,5),('(glutamine, butyrate and TCA intermediates)','(glutamine and butyrate)'))); com(G,60,117,sub(P(117,6),('zinc carnosine, BPC-157, ozonated zeolite and the fuels back','zinc carnosine, BPC-157 and ozonated zeolite back')))
S='somatic-therapies'
his(S,126,56,1); his(S,127,56,2)
for k in range(5): his(S,115+k,120,k)
I='inner-signal'
his(I,140,2,5); his(I,126,6,1); his(I,127,6,2)
his(I,458,7,0); his(I,459,7,1); his(I,459,7,2); his(I,460,7,3); his(I,460,7,4); his(I,461,7,5); his(I,462,7,6); his(I,462,7,7); com(I,463,7,P(7,8)+' Like oh your hand dropped real fast, so you ARE gay.'); his(I,464,7,9); com(I,465,7,sub(P(7,10),('look at the script.','look at the script (or the methods they use, since they probably aren’t exactly reading a script).')))
his(I,597,23,4)
t=P(24,5); q=lv(I,165); com(I,165,24,sub(t,(' Then check how much',' '+q[q.index('If being alone was'):q.index(' Check how much grown-up')]+' Then check how much')))
his(I,311,27); his(I,312,27,1); his(I,737,33,4); his(I,733,87,1); his(I,378,107); his(I,380,107,2); his(I,381,35,5); his(I,382,35,6)
com(I,232,36,lv(I,232)[:lv(I,232).index(' Here')]+' '+P(36,10))
for k in range(11,18): M[I].setdefault(233 if k==11 else 234 if k==12 else 235 if k==13 else 236 if k==14 else 237 if k==15 else 238 if k==16 else 239,[]).append((36,'his',P(36,k)))
for k,i in ((7,247),(8,248),(9,249),(10,250),(11,251)): his(I,i,37,k)
his(I,504,40); com(I,285,46,sub(P(46),('doing this with intention.','doing this with intention, like this:')))
com(I,531,47,P(47,0)+' This is another kind of more subtle presupposition technique.'); com(I,532,47,'We can use this technique to support communion and agency: '+P(47,2)[P(47,2).index('“'):])
his(I,364,53); t=P(60); q=lv(I,534); com(I,534,60,sub(t,('a separate sentence.','a separate sentence, like when you put a pill inside a little food to swallow it easier.'),(t[t.index(': e.g. “And I can'):],'. '+q[q.index('Nudges give more'):])))
his(I,582,76); his(I,403,79); com(I,257,80,sub(P(80),('“Already open? Contain before you deepen” below','“Already Trancey?” below')))
his(I,63,85); t=P(86); t=t[t.index('Put one hand'):].rstrip('”')+('”' if False else ''); com(I,638,86,sub(t,('on your solar plexus, and see','on your solar plexus (the two-hand practice in Working With Your Inner Child), and see')))
his(I,155,88); t=P(88,2); com(I,281,88,sub(t,('Normally after this practice, we’d','Sleep induction is different. Normally after inner work, we’d'),('if this was done as pre-sleep-hypnosis','if you’re doing this as pre-sleep hypnosis'))); his(I,282,88,3)
t=P(91); com(I,279,91,sub(t,('there’s a trick for that. Use the hypnosis to wake','there’s a trick for that. Aside from focusing on things in your direct experience, you can also use the hypnosis to wake'),('Keep eyes open','Keep your eyes open'),(t[t.index(' Here’s an example of something'):],' Then stop the hand movement and see where your mind is at.')))
his(I,551,92); his(I,552,92,1); his(I,271,94); his(I,668,101); his(I,17,104); his(I,150,108,1); com(I,260,110,sub(P(110),('the section Let the next response guide you below','the section Let the Response Guide You below')))
for k in range(1,6): his(I,677+k,123,k)
OTHER={9:'the same place as no. 37',44:'the same place as no. 37',72:'the same place as no. 37 (writing the script), where he left the live wording as it is',42:'the same place as no. 36; the version he marked "100% high conf human" there goes in',22:'its first paragraph has the same place as no. 119, which has every fact the live paragraph has',63:'the same place as the second paragraph of no. 29',69:'the same place as no. 113, which also has the newer studies',35:'"Nothing happens" and the first paragraph of "It feels fake" have the same place as no. 107, which has the live 15% (not 50%)',77:'the same place as no. 107',24:'what to say to the little one has the same place as no. 133, saved on 30 December'}
OTHER[100]='the same place as the paragraph “How do I do this?” in no. 142, saved on 30 December'; OTHER[115]='the same place as “You don’t have to wait for some great revelation” in no. 142, saved on 30 December'
OV={100:[0],115:[0],22:[0],35:[2,4],24:[2],9:[1],44:[0],72:[0],42:[4,5,8],63:[0],69:[0],77:[0,1]}
CUT={52:([0],'the live post tells it through Bee\'s words instead ("Loved, or Just Useful?")'),62:([0],'not in the live post any more'),50:([0],'the live "Hardened" Circuit paragraph says it now'),97:([0],'the live post has other words for this under "Alone at 3 in the Morning"'),103:([0],'not in the live post any more'),99:([0],'not in the live post any more'),88:([1],'no. 128, saved on 30 December, says it at the same place'),91:([1],'the live post has cut the spoken example'),47:([1],'the live post has cut the example')}
BITS={30:'“Reduced breathing or just continuous/circular Systema breathing …” up to “… I’m already lost” is not in the live post any more.',54:'“Sometimes it’s somebody who knows both of us who sees what’s going on between us before we do” is not in the live post any more.',67:'“What I say about attachment theory comes partly from what I’ve read and partly from what I’ve experienced” is not in the live post any more.',98:'The Parkinson’s and Alzheimer’s sentence: the live post has both, with their sources, under “The ‘Lagging’ System”.',82:'The serotonin syndrome sentence at the end: the live post says it three paragraphs further on.',17:'“And even though every difficult experience can be a learning or healing opportunity …” is not in the live post any more.',13:'“For focal seizures like we often see in drug overdoses …” goes: the live post has since found that overdose seizures are usually generalized. The same for “works like oral CBD’s but the dosing was too low”: in the trial the gel did no better than placebo.',29:'The doses are the live ones; his rewrite had the older ones. “Special caution is needed with intestinal or liver cancers …” is not in the live post any more.',18:'The DMSO sentences are the same in the live post, as items of their own.'}
if __name__=='__main__':
    for n,v in TYPO.items():
        for a,b in v:
            if (n,a) not in seen: print('typo not used',n,a)
    used={x[0] for l in M for i in M[l] for x in M[l][i]}; print('without a place:',sorted(set(range(1,125))-used-set(OTHER)-set(CUT)),'n his',sum(x[1]=='his' for l in M for i in M[l] for x in M[l][i]),'combined',sum(x[1]=='combined' for l in M for i in M[l] for x in M[l][i]))
    json.dump({l:{str(i):v for i,v in M[l].items()} for l in M},open('merged.json','w'),ensure_ascii=False,indent=1)
