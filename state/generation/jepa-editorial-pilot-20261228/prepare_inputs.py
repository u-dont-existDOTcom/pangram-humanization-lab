"""Prepare the seven exact Git blobs used by the pilot; no detector labels or raw data are published.
Usage: python prepare_inputs.py /path/to/pangram-humanization-lab /path/to/joel-articles
Requires the pinned blobs to be present in local Git objects, not their checkout versions.
"""
import json, subprocess, hashlib, sys
from pathlib import Path
root=Path(__file__).resolve().parent
repos=dict(zip(['pangram-humanization-lab','joel-articles'],sys.argv[1:]))
assert len(repos)==2
src=json.loads((root/'SOURCES.json').read_text())
data={}
for s in src:
    content=subprocess.check_output(['git','-C',repos[s['repo']],'cat-file','blob',s['git_blob_sha']])
    assert hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()==s['git_blob_sha']
    data[Path(s['path']).name]=json.loads(content)
def write(p,z):
    (root/p).write_text(json.dumps(z,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
pairs=[dict(row=i,lane=e['lane'],file=e['file'],id=e['id'],type=e['type'],before=e['before'],after=e['his'],sim=e['sim']) for i,e in enumerate(data['joel-pairs.json'])]
for i in range(0,len(pairs),20):write(f'pairs-{i//20}.json',pairs[i:i+20])
write('regression.json',[{k:e[k] for k in ('id','lane','before','after','context','kind')} for e in data['regression_cases.json']['cases']])
write('slop.json',[dict(id=e['id'],lane=e['article'],before=e['before'],after=e['his'],context=e['section']) for e in data['entries.json'] if e['confirmed']])
rates=data['rate13.json'];recent={}
for n in ['checks75.json','checks74.json','checks73.json']:
    for k,v in data[n].items():
        if k in rates:recent[k]=dict(id=k,text=v['text'],ratings=rates[k])
write('recent.json',list(recent.values()))
print(len(pairs), len(recent))
