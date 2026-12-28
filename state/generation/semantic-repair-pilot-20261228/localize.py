import argparse,json,re,hashlib
from pathlib import Path
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer
parser=argparse.ArgumentParser()
parser.add_argument('--pretrained-pilot',type=Path,required=True,help='Prior pilot directory (model/ and selection.json)')
parser.add_argument('--rewriter-root',type=Path,required=True,help='Saved run12 and run13 directories')
parser.add_argument('--out',type=Path,default=Path(__file__).parent)
a=parser.parse_args(); P=a.out; P.mkdir(parents=True,exist_ok=True); M=a.pretrained_pilot; D=a.rewriter_root
SRC=D/'run12/out/texts/drafts-all.json'; TEXT=D/'run13/out/texts/n16.json'
sel=json.loads((M/'selection.json').read_text())
source=json.loads(SRC.read_text()); texts=json.loads(TEXT.read_text())
def sha(x): return hashlib.sha256(x.encode()).hexdigest()
def lines(t): return [{'id':i,'text':x} for i,x in enumerate(t.splitlines()) if x.strip()]
def sents(li):
    res=[]
    for x in li:
        for s in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“"\'(])',x['text']):
            if len(re.findall(r"\b[\w’'-]+\b",s))>=6:res.append((x['id'],s))
    return res
tok=Tokenizer.from_file(str(M/'model/tokenizer.json'));tok.enable_truncation(max_length=256);tok.enable_padding()
o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
ss=ort.InferenceSession(str(M/'model/model.onnx'),o,providers=['CPUExecutionProvider'])
def encode(s):
    out=[]
    for i in range(0,len(s),16):
        a=tok.encode_batch(s[i:i+16]); mask=np.array([e.attention_mask for e in a],dtype=np.int64)
        f={'input_ids':np.array([e.ids for e in a],dtype=np.int64),'attention_mask':mask,'token_type_ids':np.array([e.type_ids for e in a],dtype=np.int64)}
        y=ss.run(None,f)[0];v=(y*mask[:,:,None]).sum(1)/mask.sum(1)[:,None];v=v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-12);out.extend(v)
    return np.stack(out)
for d in ('F01','F05','F09','F11'):
    t=sel['topics'][d]; b=next(x for x in t['candidates'] if x['label']==t['picks']['B0']); q=b['id'][4:];k,i=q.rsplit('#',1)
    orig=texts[k][int(i)]['t']; ref=source[d]
    assert sha(orig)==b['sha256']
    a,z=lines(ref),lines(orig); a_s,z_s=sents(a),sents(z); a_v,z_v=encode([v for _,v in a_s]),encode([v for _,v in z_s])
    sim=a_v@z_v.T
    def lowest(mat,row,col):
        flags=[];seen=set()
        for ix in np.argsort(mat.max(axis=1)):
            if row[ix][0] in seen:continue
            seen.add(row[ix][0]);j=int(mat[ix].argmax())
            flags.append({'line':row[ix][0],'sentence':row[ix][1],'closest_line':col[j][0],'closest_sentence':col[j][1],'cosine':round(float(mat[ix,j]),4)})
            if len(flags)==4:break
        return flags
    packet={'topic':d,'source':ref,'candidate':orig,'source_lines':a,'candidate_lines':z,'source_sha256':sha(ref),'candidate_sha256':sha(orig)}
    flags={'source_low_matches':lowest(sim,a_s,z_s),'candidate_low_matches':lowest(sim.T,z_s,a_s)}
    (P/f'{d}-base.json').write_text(json.dumps(packet,ensure_ascii=False,indent=2))
    (P/f'{d}-original.json').write_text(json.dumps(orig,ensure_ascii=False))
    (P/f'{d}-flags.json').write_text(json.dumps(flags,ensure_ascii=False,indent=2))
    print(d,len(a_s),len(z_s),'source flags', [x['cosine'] for x in flags['source_low_matches']], 'candidate flags', [x['cosine'] for x in flags['candidate_low_matches']],flush=True)
