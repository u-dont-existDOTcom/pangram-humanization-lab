import argparse,json,hashlib,random
from pathlib import Path
ap=argparse.ArgumentParser(); ap.add_argument('--packet-dir',type=Path,default=Path(__file__).parent); ap.add_argument('--topics',nargs='*'); args=ap.parse_args(); P=args.packet_dir
topics=['F02','F04','F06','F07','F08','F12']
def read(name): return json.loads((P/name).read_text())
def save(name,blob): (P/name).write_text(json.dumps(blob,ensure_ascii=False,indent=2)+'\n')
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
ledger=read('SOURCE-LEDGER.json')
patches={a:read(f'{a}-patches.json') for a in ('C','L')}
rng=random.Random(1282026)
result={}
for d in topics:
    arms=['O','C','L']; rng.shuffle(arms); labels={chr(65+i):v for i,v in enumerate(arms)}
    if args.topics is not None and d not in args.topics: continue
    if d not in patches['L']: raise ValueError(f'{d}: missing frozen ledger patch')
    r=read(d+'-base.json'); original=read(d+'-original.json'); source=r['source']
    b=read(d+'-provenance.json')
    assert len({x['id'] for x in ledger[d]})==len(ledger[d])
    assert all(x['source_line'] in {l['id'] for l in r['source_lines']} for x in ledger[d])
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
    save(f'{d}-blind.json',{'topic':d,'source':source,'options':{l:texts[a] for l,a in labels.items()}})
    result[d]={'source_sha256':sha(source),'original_sha256':sha(original),'original_candidate_id':b['key'],'map':labels,'changes':info}
old=read('IDENTITIES.json') if (P/'IDENTITIES.json').exists() else {}
for d,v in result.items():
    if d in old: assert old[d]==v,(d,'frozen identity changed')
old.update(result); save('IDENTITIES.json',old)
print('Validated patches and wrote blinded packets for',len(result),'topics.')
