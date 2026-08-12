import json,pathlib,re,unicodedata
root=pathlib.Path(__file__).resolve().parents[1]; p=root/'data/library.json'; d=json.loads(p.read_text(encoding='utf-8'))
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s or '') if unicodedata.category(c)!='Mn').lower()
index={x['id']:sorted(set(re.findall(r'[a-z0-9]{2,}',norm(' '.join([x['title'],x['summary'],x['area'],x.get('citation',''),' '.join(x.get('keywords',[]))]))))) for x in d['items']}
(root/'data/search_index.json').write_text(json.dumps(index,ensure_ascii=False,separators=(',',':')),encoding='utf-8');print(f'Indice: {len(index)} documenti')