import argparse,json,hashlib,random
from pathlib import Path
ap=argparse.ArgumentParser(); ap.add_argument('--selection',type=Path,required=True); ap.add_argument('--packet-dir',type=Path,default=Path(__file__).parent); args=ap.parse_args(); P=args.packet_dir
topics=['F01','F05','F09','F11']
def read(name): return json.loads((P/name).read_text())
def save(name,blob): (P/name).write_text(json.dumps(blob,ensure_ascii=False,indent=2)+'\n')
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
sel=json.loads(args.selection.read_text())
patches={a:read(f'{a}-patches.json') for a in ('C','S')}
rng=random.Random(1282026)
result={}
for d in topics:
    r=read(d+'-base.json'); original=read(d+'-original.json'); source=r['source']
    t=sel['topics'][d]; b=next(x for x in t['candidates'] if x['label']==t['picks']['B0'])
    assert sha(original)==b['sha256'], (d,'sha mismatch')
    lines=original.splitlines(keepends=True)
    assert [{'id':i,'text':l.rstrip('\r\n')} for i,l in enumerate(lines) if l.strip()]==r['candidate_lines'],(d,'line mismatch')
    texts={'O':original}; info={}
    for arm,ps in patches.items():
        p=ps[d]; assert len(p)<=3
        assert len({x['id'] for x in p})==len(p)
        out=list(lines)
        for x in p:
            i=x['id'];assert isinstance(i,int) and 0<=i<len(lines) and lines[i].strip()
            term='\r\n' if lines[i].endswith('\r\n') else '\n' if lines[i].endswith('\n') else ''
            out[i]=x['replacement'].rstrip('\r\n')+term
        text=''.join(out);assert len(text.split())-len(original.split())<=120,(arm,d,len(text.split())-len(original.split()))
        texts[arm]=text
        info[arm]={'changed_line_ids':[x['id'] for x in p],'changed_lines':len(p),'net_word_delta':len(text.split())-len(original.split()),'sha256':sha(text)}
    arms=list(texts);rng.shuffle(arms); labels={chr(65+i):v for i,v in enumerate(arms)}
    save(f'{d}-blind.json',{'topic':d,'source':source,'options':{l:texts[a] for l,a in labels.items()}})
    result[d]={'source_sha256':sha(source),'original_sha256':sha(original),'original_candidate_id':b['id'],'map':labels,'changes':info}
save('IDENTITIES.json',result)
print('Validated patches and wrote blinded packets for',len(result),'topics.')
