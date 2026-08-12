"""Monitor gratuito delle fonti istituzionali.

- Calcola un'impronta delle pagine monitorate.
- Estrae collegamenti potenzialmente rilevanti per IVA/tributario/OIC tramite
  parole chiave deterministiche (nessuna API AI).
- Inserisce soltanto i nuovi candidati in data/updates.json come "da verificare".
- Non modifica automaticamente l'interpretazione normativa.
"""
from __future__ import annotations
import json, hashlib, pathlib, urllib.request, urllib.parse, datetime, re
from html.parser import HTMLParser

ROOT=pathlib.Path(__file__).resolve().parents[1]
SOURCES=json.loads((ROOT/'data/sources.json').read_text(encoding='utf-8'))['sources']
SNAP=ROOT/'data/source_checks.json'; UPD=ROOT/'data/updates.json'; SEEN=ROOT/'data/seen_candidates.json'
KEYWORDS=(
 'iva','imposta','imposte','tribut','fiscal','accertament','riscoss','sanzion','redditi','irpef','ires',
 'dichiaraz','fattur','forfet','registro','versament','compensaz','bilancio','contabil','principio contabile','oic',
 'interpello','circolare','risoluzione','provvedimento','reverse charge','ritenut','credito d’imposta','credito d\'imposta'
)

class Links(HTMLParser):
 def __init__(self): super().__init__(); self.href=None; self.text=[]; self.links=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a': self.href=dict(attrs).get('href'); self.text=[]
 def handle_data(self,data):
  if self.href is not None: self.text.append(data)
 def handle_endtag(self,tag):
  if tag=='a' and self.href is not None:
   t=' '.join(' '.join(self.text).split())
   if t: self.links.append((self.href,t))
   self.href=None; self.text=[]

def load(path,default):
 try:return json.loads(path.read_text(encoding='utf-8'))
 except Exception:return default

def relevant(text):
 t=text.casefold()
 return any(k in t for k in KEYWORDS)

old=load(SNAP,{}).get('checks',{})
updates=load(UPD,{'items':[]})
seen=set(load(SEEN,{'urls':[]}).get('urls',[]))
checks={}; now=datetime.datetime.now(datetime.timezone.utc)
existing_urls={x.get('url') for x in updates.get('items',[]) if x.get('url')}
new_candidates=[]

for s in SOURCES:
 url=s.get('watch_url') or s['url']
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Fiscoteca/3.0 (+source-monitor; no AI API)'})
  with urllib.request.urlopen(req,timeout=35) as r:
   raw=r.read(4_000_000); final=r.geturl(); ctype=r.headers.get('Content-Type','')
  stable=re.sub(rb'\s+',b' ',raw)
  digest=hashlib.sha256(stable).hexdigest(); prev=old.get(s['id'],{}).get('sha256')
  parser=Links();
  if b'<html' in raw[:2000].lower() or 'html' in ctype:
   parser.feed(raw.decode('utf-8','ignore'))
  candidates=[]
  for href,text in parser.links:
   if not relevant(text): continue
   absolute=urllib.parse.urljoin(final,href)
   if urllib.parse.urlparse(absolute).scheme not in {'http','https'}: continue
   key=absolute.split('#',1)[0]
   candidates.append((key,text[:240]))
  # Dedup while preserving order, cap per source/run.
  ded=[]; local=set()
  for u,t in candidates:
   if u in local: continue
   local.add(u); ded.append((u,t))
  checks[s['id']]={'checked_at':now.isoformat(),'sha256':digest,'changed':bool(prev and prev!=digest),'ok':True,'candidate_links':len(ded)}
  for u,t in ded[:40]:
   if u in seen or u in existing_urls: continue
   seen.add(u); existing_urls.add(u)
   item={'id':'candidate:'+hashlib.sha1(u.encode()).hexdigest()[:16],'source':s['name'],'title':t,'summary':'Nuovo collegamento potenzialmente rilevante rilevato automaticamente. Verificare contenuto, decorrenza e classificazione prima di inserirlo nella libreria.','url':u,'detected_on':str(now.date())}
   updates.setdefault('items',[]).append(item); new_candidates.append(item)
 except Exception as e:
  checks[s['id']]={'checked_at':now.isoformat(),'ok':False,'error':str(e)[:300]}

# Ordina i candidati più recenti e limita la coda.
updates['generated_at']=str(now.date())
updates['items']=sorted(updates.get('items',[]),key=lambda x:x.get('detected_on',''),reverse=True)[:250]
SNAP.write_text(json.dumps({'generated_at':now.isoformat(),'checks':checks},ensure_ascii=False,indent=2),encoding='utf-8')
UPD.write_text(json.dumps(updates,ensure_ascii=False,indent=2),encoding='utf-8')
SEEN.write_text(json.dumps({'updated_at':now.isoformat(),'urls':sorted(seen)[-5000:]},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'checks':checks,'new_candidates':len(new_candidates)},ensure_ascii=False,indent=2))
