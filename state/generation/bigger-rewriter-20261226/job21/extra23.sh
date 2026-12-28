# the taught writer writes almost twice the length it is asked for: the same forty drafts once more, asked for 0.6 of the length
cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false DET_MODEL=Qwen/Qwen3-4B-Base WHOLE=1; V=/root/v/bin/python; empty(){ sleep 5; pkill -9 -f "VLLM::Engin[e]"; sleep 3; }
python -c "
import json,re
G=json.load(open('gen18.json')); json.dump({k:re.sub(r'words: about (\d+)',lambda m:'words: about %d'%max(100,round(int(m[1])*.6/50)*50),p,count=1) for k,p in G.items()},open('gen23.json','w'),ensure_ascii=False)"
$V gen7.py /root/mn21 gen23.json out/texts/n21y.json 16 > g23.log 2>&1; grep -a ^WRITTEN g23.log || tail -4 g23.log; empty
python -c "import json; O=json.load(open('out/texts/n21y.json')); json.dump({'%s#%d'%(k,i):x['t'] for k,v in O.items() for i,x in enumerate(v)}, open('flat25.json','w'))"; python det.py score /root/w16 flat25.json out/texts/w16-n21y.json 2>&1 | grep ^SCORED; python det.py score w8 flat25.json out/texts/w8-n21y.json 2>&1 | grep ^SCORED; echo "SHORTER READY"
