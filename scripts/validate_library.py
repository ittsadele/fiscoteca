import json, pathlib, sys, urllib.parse
root=pathlib.Path(__file__).resolve().parents[1]
data=json.loads((root/'data/library.json').read_text(encoding='utf-8'))
req={'id','title','kind','status','area','summary','source_name','source_url','verified_on','relations'}; ids=set(); err=[]
for n,x in enumerate(data.get('items',[]),1):
 m=req-set(x); err += [f'{n}: campi mancanti {sorted(m)}'] if m else []
 if x.get('id') in ids: err.append(f'id duplicato: {x.get("id")}')
 ids.add(x.get('id'))
 if x.get('kind') not in {'normativa','prassi','oic','guida'}: err.append(f'{x.get("id")}: kind non valido')
 if x.get('source_url') and urllib.parse.urlparse(x['source_url']).scheme!='https': err.append(f'{x.get("id")}: fonte non HTTPS')
for x in data.get('items',[]):
 for r in x.get('relations',[]):
  if r not in ids: err.append(f'{x["id"]}: relazione inesistente {r}')
if err: print('\n'.join(err));sys.exit(1)
print(f'OK: {len(ids)} schede, {len(set(x["area"] for x in data["items"]))} aree, relazioni valide')