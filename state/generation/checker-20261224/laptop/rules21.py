import re
from difflib import SequenceMatcher
import judge as J
W=J.words
def toks(t): return re.findall(r"[a-z0-9']+",W(t))
def copied(src,cand,run=3):
    a,b=toks(src),toks(cand); m=SequenceMatcher(None,a,b,autojunk=False)
    return sum(x.size for x in m.get_matching_blocks() if x.size>=run)/max(1,len(b))
# small words that carry amount, time or certainty: each needs one of its counterparts in the rewrite
KEEP={'most':'most|majority|usually|mostly','many':'many|a lot|lots|plenty|numerous|much','plenty':'many|a lot|lots|plenty|numerous','some':'some|certain|several|a few|part|parts|sometimes',
'few':'few|several|handful|not many','couple':'couple|two|pair','another':'another|more|further|again|other|additional|extra','several':'several|a few|some|many|number of','almost':'almost|nearly|practically|virtually|just about','nearly':'almost|nearly|practically|close to|just about',
'just':'just|only|simply|barely|merely|a little|slightly|recently','only':'only|just|alone|nothing but|sole|not until|unless|except|exclusively|solely','all':'all|every|everything|whole|entire|each|full|completely|total','every':'every|everything|everyone|everybody|each|all|any|always|per','always':'always|constantly|all the time|every time|forever|ever','never':'never|not once|ever|n\'t|not|no',
'often':'often|frequently|a lot|usually|many times|commonly|regularly|tend','sometimes':'sometimes|at times|occasionally|can be|may|might|now and then|once in a while','usually':'usually|normally|generally|typically|most|tends|often','frequently':'frequently|often|a lot|regularly|constantly|keep',
'early':'early|young|soon|start|beginning|childhood|ahead|too fast|premature','eventually':'eventually|in the end|at some point|one day|ultimately|sooner or later|finally|in time|someday','forever':'forever|always|eternally|permanently|for good','already':'already|previously|before|by then|had been|was',
'may':'may|might|could|can|maybe|perhaps|possibly|probably','might':'may|might|could|can|maybe|perhaps|possibly|probably','could':'could|can|may|might|able|maybe|possible','probably':'probably|likely|i think|most likely|chances|i\'d say','perhaps':'perhaps|maybe|may|might|possibly','possibly':'perhaps|maybe|may|might|possibly',
'lean':'lean|probably|likely|incline|tend|guess','up to':'up to|maximum|at most|max|as much as|as many as|no more than','around':'about|around|roughly|approximately|surrounding|near|at|or so|in','unless':'unless|if|except|only','until':'until|till|before|then|by|once','except':'except|but|apart|other than|only','especially':'especially|particularly|above all|even more|specially|in particular|mostly|most of all','particularly':'particularly|especially|very|really|specially|most|in particular'}
# strong words the rewrite may not bring in
ADD={'almost':'almost|nearly|most|virtually|practically|about|just under','always':'always|constantly|every|forever|all|stays|permanently|never','never':'never|not|n\'t|no|without|nobody|nothing|none','only':'only|just|alone|unless|until|sole|except|few','every':'every|everything|everyone|everybody|each|all|any|everything|everybody|everyone|whole|wide','all':'all|every|each|everything|whole|entire|any|full','must':'must|have to|need|has to|should|got to','completely':'completely|entirely|totally|all|full|whole|absolutely','nobody':'nobody|no one|none|never|not|n\'t','everyone':'everyone|everybody|all|every|people','intentionally':'intentionally|deliberately|on purpose|purposely'}
def has(t,alts): return any(re.search(r"(?<![a-z])%s(?![a-z])"%re.escape(a),t) if not a.startswith("n'") else a in t for a in alts.split('|'))
def small_words(src,cand):
    a,b=W(src),W(cand); p=[]
    for k,v in KEEP.items():
        if has(a,k) and not has(b,v): p.append('small word lost: '+k)
    for k,v in ADD.items():
        if has(b,k) and not has(a,v): p.append('small word added: '+k)
    return p
NUMW=r'(?:\d|a couple|a few|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|half|a hundred|a dozen|another)'
APP='about|around|roughly|approximately|some|or so|nearly|almost|just over|just under|just|over|under|more than|less than|close to|up to|at least|at most'
ATT='quote|quotes|quoted|claim|claims|claimed|according|say|says|said|reckons|reckon|states|stated|gives|found|find|finds|thought|think|felt|feel|report|reported|reports|told|tell|advertised|concluded|considered|believes|believed|believe|view|opinion|figure|figures|estimate|estimates|official|officially|rated|lists|listed'
def nums_hedged(src,cand):
    p=[]
    for a in ('about','around','roughly','approximately','just over','just under','nearly','almost','over','under','more than','less than','up to','at least'):
        if re.search(r'(?<![a-z])%s\s+%s'%(a,NUMW),W(src)) and not has(W(cand),APP): p.append('hedged amount lost: '+a)
    a=set(re.findall(r'(?<![a-z])(quote|quotes|quoted|claim|claims|claimed|according to|reckons|states|says)(?![a-z])',W(src)))
    if a and not has(W(cand),ATT): p.append('source of a claim lost')
    return p
def marks(src,cand):
    p=[]
    for s,alts in (('%','%|percent|per cent'),('$','$|dollar'),('£','£|pound'),('€','€|euro')):
        if s in src and not any(x in cand.lower() for x in alts.split('|')): p.append('sign lost: '+s)
        n=src.count(s); 
        if s in src and cand.count(s)<n and not any(x in cand.lower() for x in alts.split('|')[1:]): p.append('sign lost: '+s)
    q=lambda t:len(re.findall(r'["“”]',t))
    if q(cand)%2 or (q(cand) and not q(src)): p.append('stray quote marks')
    if src.rstrip()[-1:] =='?' and cand.rstrip().rstrip('"”')[-1:]!='?': p.append('question lost')
    if src.rstrip()[-1:] !='?' and '?' not in src and '?' in cand: p.append('question added')
    return p
def rules(src,cand,bef,terms):
    return J.code_check(src,cand,bef)+J.term_check(src,cand,terms)+marks(src,cand)+small_words(src,cand)+nums_hedged(src,cand)
