import json,re
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml.ns import qn
T=json.load(open('todo.json')); w=lambda s:len(s.split())
N={'inner-signal':'Inner Signal','neuro-de-armoring':'Neuro de-armoring','romance':'Romance','bad-trips':'Bad trips','inner-child-therapy':'Inner child','healing-the-gut':'Gut','somatic-therapies':'Somatic therapies','intentional-communities':'Communities','hearthwork':'Hearthwork'}
d=Document(); s=d.sections[0]; s.page_width,s.page_height=Cm(21),Cm(29.7); s.left_margin=s.right_margin=Cm(2.3); s.top_margin=s.bottom_margin=Cm(2)
st=d.styles
def f(x,size,bold=None,color=None,before=0,after=6,keep=None):
    x.font.name='Calibri'; x.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Calibri'); [x.element.rPr.rFonts.attrib.pop(qn('w:'+a),None) for a in ('asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme')]; x.font.size=Pt(size)
    if bold is not None: x.font.bold=bold
    if color: x.font.color.rgb=RGBColor(*color)
    x.paragraph_format.space_before=Pt(before); x.paragraph_format.space_after=Pt(after)
    if keep: x.paragraph_format.keep_with_next=True
f(st['Normal'],11.5); st['Normal'].paragraph_format.line_spacing=1.15; f(st['Title'],22,True,(0x1f,0x2d,0x3d),0,8); f(st['Heading 1'],16,True,(0x1f,0x2d,0x3d),18,4,True); f(st['Heading 2'],11.5,True,(0x44,0x55,0x66),14,3,True)
def runs(p,t,M,off):   # M: marked spans of the whole text; join neighbours when only punctuation or spaces lie between
    i=0
    for a,b in M:
        a,b=max(a-off,0),min(b-off,len(t))
        if b<=0 or a>=len(t) or a>=b: continue
        if a>i: p.add_run(t[i:a])
        r=p.add_run(t[a:b]); r.font.highlight_color=WD_COLOR_INDEX.YELLOW; i=b
    if i<len(t): p.add_run(t[i:])
def joined(x):
    O=[]
    for a,b in x['mark']:
        if O and not re.search(r'[A-Za-z0-9]',x['text'][O[-1][1]:a]): O[-1][1]=b
        else: O.append([a,b])
    return O
d.add_paragraph('Paragraphs with Claude’s wording left in them',style='Title')
for t in ('These are your own versions from the review pages. Yellow marks wording that still stands as it was in the draft you were given.',
          'Rewrite the yellow parts the way you’d say them. Change, move or cut anything else you like. You don’t need to check anything on Pangram.',
          'Type straight into the text and leave the numbered lines above each paragraph as they are, so that I can match them. Skip whatever you don’t feel like doing. Names, numbers and quotations may stay even if they’re yellow.',
          'Part 1 is worth the most for the least work: only a little yellow in each text. You can stop after any part.'): d.add_paragraph(t)
G=[('Part 1: a little yellow',0,.3),('Part 2: about half yellow',.3,.6),('Part 3: mostly yellow',.6,1.01)]; n=0; key=[]
for g,lo,hi in G:
    S=sorted([x for x in T if lo<=x['share']<hi],key=lambda x:x['share']); d.add_paragraph(g,style='Heading 1'); d.add_paragraph('%d texts, %s words, of which %s are yellow.'%(len(S),format(sum(w(x['text']) for x in S),','),format(sum(x['nm'] for x in S),',')))
    for x in S:
        n+=1; key.append(dict(n=n,lane=x['lane'],id=x['id'],file=x['file'],share=x['share'])); d.add_paragraph('%d. %s, %s'%(n,N[x['lane']],x['id']),style='Heading 2'); M=joined(x); off=0
        for q in x['text'].split('\n'):
            if q.strip(): runs(d.add_paragraph(),q,M,off)
            off+=len(q)+1
d.core_properties.title='Paragraphs with Claude’s wording left in them'; d.core_properties.author=''; d.save('out/claude-wording-to-rewrite.docx'); json.dump(key,open('out/key.json','w'),indent=1); print(n)
