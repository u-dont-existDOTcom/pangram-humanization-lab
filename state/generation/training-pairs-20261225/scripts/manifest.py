# the public list: which texts are in the training file, where they are from and under what licence (no texts)
import collections, gzip, json
C={}
for f in ('chosen-1.jsonl','chosen.jsonl'):
    for l in open(f): r=json.loads(l); C[r['id']]=r
T={json.loads(l)['id']:'train' for l in open('gpu/train.jsonl')}; T.update({json.loads(l)['id']:'kept apart' for l in open('kept-apart.jsonl')})
L=[dict(id=i,use=u,url=C[i]['url'],date=C[i]['date'],title=C[i]['title'],author=C[i]['author'],licence=C[i]['licence'],kind=C[i]['kind'],source=C[i]['source'],words=C[i]['words']) for i,u in sorted(T.items())]
with gzip.GzipFile('manifest.jsonl.gz','wb',mtime=0) as g: g.write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in L).encode())
print(len(L),'latest date',max(x['date'] for x in L),'without address',sum(not x['url'] for x in L)); print(collections.Counter(x['licence'].split(',')[0] for x in L)); print(collections.Counter(x['kind'] for x in L)); print(collections.Counter(x['source'] for x in L).most_common(12))
