import json, pathlib, re
from datetime import date

ROOT=pathlib.Path(__file__).resolve().parents[1]
P=ROOT/'data/library.json'
data=json.loads(P.read_text(encoding='utf-8'))
base=[x for x in data['items'] if not (x['id'].startswith('iva-dpr633-art-') or x['id'].startswith('tu-iva-2026-art-') or x['id'] in {'tu-iva-2026','guida-transizione-iva-2026-2027','dlgs-141-2026-adempimenti-accertamento','dlgs-147-2026-tributi-locali','dlgs-148-2026-correttivo-fiscale','dlgs-149-2026-giurisdizione-tributaria'})]
verified='2026-08-12'

# Curated topical labels for the most-used DPR 633/1972 provisions. Unmapped articles remain neutral index entries.
dpr_topics={
1:('Operazioni imponibili',['presupposto','operazioni imponibili']),
2:('Cessioni di beni',['cessioni di beni','autoconsumo']),
3:('Prestazioni di servizi',['prestazioni di servizi']),
4:('Esercizio di imprese',['soggetti passivi','impresa']),
5:('Esercizio di arti e professioni',['professionisti','lavoro autonomo']),
6:('Effettuazione delle operazioni',['momento di effettuazione','esigibilità','incasso']),
7:('Territorialità dell’imposta',['territorialità','italia']),
7:('Territorialità dell’imposta',['territorialità','italia']),
8:('Cessioni all’esportazione',['esportazioni','non imponibile']),
9:('Servizi internazionali o connessi agli scambi internazionali',['servizi internazionali','non imponibile']),
10:('Operazioni esenti',['esenzione','operazioni esenti']),
11:('Operazioni permutative e dazioni in pagamento',['permuta','dazione in pagamento']),
12:('Cessioni e prestazioni accessorie',['operazioni accessorie','trasporto','imballaggio']),
13:('Base imponibile',['base imponibile','corrispettivo']),
14:('Determinazione del valore normale',['valore normale']),
15:('Esclusioni dal computo della base imponibile',['esclusioni','anticipazioni','interessi moratori']),
16:('Aliquote dell’imposta',['aliquota iva','22%','10%','5%','4%']),
17:('Debitore d’imposta e reverse charge',['reverse charge','inversione contabile','debitore imposta']),
18:('Rivalsa',['rivalsa iva']),
19:('Detrazione',['detrazione iva','iva acquisti']),
20:('Volume d’affari',['volume affari']),
21:('Fatturazione delle operazioni',['fattura','fatturazione elettronica','fattura differita']),
22:('Commercio al minuto e attività assimilate',['corrispettivi','commercio al minuto']),
23:('Registrazione delle fatture',['registro fatture emesse','vendite']),
24:('Registrazione dei corrispettivi',['registro corrispettivi']),
25:('Registrazione degli acquisti',['registro acquisti','iva acquisti']),
26:('Variazioni dell’imponibile o dell’imposta',['nota di credito','nota di variazione']),
27:('Liquidazioni e versamenti',['liquidazione iva','iva periodica','versamento']),
30:('Versamento di conguaglio e rimborso dell’eccedenza',['rimborso iva','credito iva']),
34:('Regime speciale per i produttori agricoli',['agricoltura','produttori agricoli','regime speciale']),
35:('Inizio, variazione e cessazione attività',['partita iva','inizio attività','cessazione']),
36:('Esercizio di più attività',['separazione attività','attività separate']),
38:('Esecuzione dei rimborsi',['rimborsi iva']),
39:('Tenuta e conservazione dei registri e documenti',['registri iva','conservazione']),
54:('Rettifica delle dichiarazioni e liquidazioni',['accertamento iva','rettifica']),
60:('Pagamento delle imposte accertate',['accertamento','pagamento']),
70:('Applicazione dell’imposta a operazioni con l’estero',['estero','territorialità']),
72:('Operazioni non imponibili assimilate',['non imponibile','organismi internazionali']),
73:('Modalità e termini speciali',['regimi speciali']),
74:('Disposizioni relative a particolari settori',['regimi speciali','editoria','rottami','telecomunicazioni']),
74.1:('Regime speciale per agenzie di viaggio e turismo',['agenzie viaggio','turismo']),
74.2:('Regime speciale per produttori agricoli — rinvii',['agricoltura']),
74.3:('Regime speciale per beni usati, oggetti d’arte e antiquariato',['regime del margine','beni usati','auto usate']),
74.4:('Regime speciale per servizi elettronici e commercio elettronico',['ecommerce','oss','servizi elettronici']),
}

# Sequential article index for DPR 633. Generic entries deliberately avoid inventing rubriche where not curated.
for n in range(1,95):
    title, kws = dpr_topics.get(n,(f'Articolo {n}',[]))
    art=f'art{n}'
    base.append({
      'id':f'iva-dpr633-art-{n}',
      'title':f'D.P.R. 633/1972 — Art. {n} · {title}' if title!=f'Articolo {n}' else f'D.P.R. 633/1972 — Art. {n}',
      'kind':'normativa','status':'fonte_ufficiale','area':'IVA — D.P.R. 633/1972',
      'regimes':['IVA','Ordinario'],'sectors':['Tutti'],
      'summary':('Scheda di accesso all’articolo vigente del D.P.R. 633/1972. ' + (f'Area tematica: {title}. ' if kws else '') + 'Nel 2026 il D.P.R. 633/1972 resta il riferimento operativo; il nuovo Testo unico IVA si applica dal 1° gennaio 2027.'),
      'keywords':['iva','dpr 633 1972',f'articolo {n}',f'art {n}',*kws],
      'source_name':'Normattiva','source_url':f'https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;633~{art}=',
      'verified_on':verified,'citation':f'D.P.R. 26 ottobre 1972, n. 633, art. {n}',
      'body':'Aprire la fonte ufficiale per leggere il testo vigente, le note e la multivigenza. La scheda è un indice e non riproduce automaticamente il testo normativo.',
      'applicability':'Applicabile nel 2026, salvo disposizioni speciali e modifiche successive.',
      'effective_from':'1973-01-01','temporal_status':'vigente_2026',
      'relations':['iva-dpr-633-1972','guida-transizione-iva-2026-2027']
    })

# New VAT consolidated act: full sequential index, all 171 provisions. It is in force but applies from 2027.
base.append({
 'id':'tu-iva-2026','title':'D.Lgs. 10/2026 — Nuovo Testo unico IVA','kind':'normativa','status':'fonte_ufficiale','area':'IVA — Testo unico 2027',
 'regimes':['IVA'],'sectors':['Tutti'],
 'summary':'Testo unico delle disposizioni legislative in materia di IVA. Entrato in vigore il 31 gennaio 2026; le disposizioni si applicano dal 1° gennaio 2027 (art. 171).',
 'keywords':['testo unico iva','dlgs 10 2026','iva 2027','riforma iva','nuovo testo unico'],
 'source_name':'Gazzetta Ufficiale','source_url':'https://www.gazzettaufficiale.it/eli/id/2026/01/30/26G00022/SG',
 'verified_on':verified,'citation':'D.Lgs. 19 gennaio 2026, n. 10','body':'Usare nel 2026 come corpus di transizione e preparazione. Per i casi con effetti nel 2026 verificare il D.P.R. 633/1972 e la disciplina vigente alla data dell’operazione.','applicability':'Applicazione dal 1° gennaio 2027.','effective_from':'2027-01-01','temporal_status':'futuro_2027','relations':['iva-dpr-633-1972','guida-transizione-iva-2026-2027']
})

new_titles={
5:'Cessioni di beni',37:'Operazioni esenti dall’imposta',65:'Scissione dei pagamenti (split payment)',95:'Tenuta e conservazione dei registri e dei documenti',100:'Dichiarazione e versamento per enti non commerciali e prodotti soggetti ad accisa',102:'Definizioni sui prestatori di servizi di pagamento',137:'Raccolta e cessione di prodotti selvatici non legnosi',171:'Decorrenza'
}
new_keywords={
5:['cessioni di beni'],37:['operazioni esenti','esenzione'],65:['split payment','scissione pagamenti'],95:['registri','conservazione'],100:['enti non commerciali','accise'],102:['servizi di pagamento'],137:['prodotti selvatici'],171:['decorrenza','1 gennaio 2027']
}
for n in range(1,172):
    t=new_titles.get(n)
    base.append({
      'id':f'tu-iva-2026-art-{n}',
      'title':f'D.Lgs. 10/2026 — Art. {n}' + (f' · {t}' if t else ''),
      'kind':'normativa','status':'fonte_ufficiale','area':'IVA — Testo unico 2027','regimes':['IVA'],'sectors':['Tutti'],
      'summary':('Indice dell’articolo del nuovo Testo unico IVA. ' + (f'{t}. ' if t else '') + 'Le disposizioni del testo unico si applicano dal 1° gennaio 2027.'),
      'keywords':['iva','testo unico iva','dlgs 10 2026',f'articolo {n}',f'art {n}','iva 2027',*new_keywords.get(n,[])],
      'source_name':'Gazzetta Ufficiale',
      'source_url':f'https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.codiceRedazionale=26G00022&art.dataPubblicazioneGazzetta=2026-01-30&art.flagTipoArticolo=1&art.idArticolo={n}&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.progressivo=0&art.versione=1',
      'verified_on':verified,'citation':f'D.Lgs. 19 gennaio 2026, n. 10, art. {n}',
      'body':'Consultare la Gazzetta Ufficiale per il testo originario e Normattiva per la multivigenza e le modifiche. Questa scheda è un indice strutturato.',
      'applicability':'Applicazione dal 1° gennaio 2027.','effective_from':'2027-01-01','temporal_status':'futuro_2027',
      'relations':['tu-iva-2026','guida-transizione-iva-2026-2027']
    })

base.append({
 'id':'guida-transizione-iva-2026-2027','title':'Transizione IVA 2026 → 2027: quale testo consultare','kind':'guida','status':'mappa','area':'IVA','regimes':['IVA'],'sectors':['Tutti'],
 'summary':'Mappa temporale per evitare di confondere il D.P.R. 633/1972 applicabile nel 2026 con il D.Lgs. 10/2026, le cui disposizioni si applicano dal 1° gennaio 2027.',
 'keywords':['iva 2026','iva 2027','transizione','dpr 633','dlgs 10 2026','testo unico iva'],
 'source_name':'Gazzetta Ufficiale + Normattiva','source_url':'https://www.gazzettaufficiale.it/eli/id/2026/01/30/26G00022/SG','verified_on':verified,
 'citation':'D.Lgs. 19 gennaio 2026, n. 10, art. 171','body':'Per operazioni e adempimenti riferiti al 2026 partire dalla disciplina vigente del D.P.R. 633/1972 e dalle norme speciali applicabili. Il D.Lgs. 10/2026 è entrato in vigore il 31 gennaio 2026, ma l’art. 171 stabilisce che le sue disposizioni si applicano dal 1° gennaio 2027. Verificare sempre eventuali norme transitorie e modifiche intervenute successivamente.',
 'applicability':'Mappa operativa di transizione 2026-2027.','temporal_status':'transizione','relations':['iva-dpr-633-1972','tu-iva-2026','tu-iva-2026-art-171']
})


# Major fiscal acts published immediately before this release (official Gazzetta Ufficiale).
recent_acts=[
 ('dlgs-141-2026-adempimenti-accertamento','D.Lgs. 141/2026 — Testo unico adempimenti e accertamento','Adempimenti e accertamento','Approvazione del testo unico delle disposizioni legislative in materia di adempimenti e accertamento e disposizioni di coordinamento/correttive.','https://www.gazzettaufficiale.it/eli/id/2026/08/06/26G00160/sg','D.Lgs. 5 agosto 2026, n. 141','2026-08-07','vigente_2026',['adempimenti','accertamento','testo unico','riforma fiscale']),
 ('dlgs-147-2026-tributi-locali','D.Lgs. 147/2026 — Tributi regionali e locali e federalismo fiscale','Tributi regionali e locali','Disposizioni in materia di tributi regionali e locali e di federalismo fiscale regionale.','https://www.gazzettaufficiale.it/eli/id/2026/08/11/26G00168/sg','D.Lgs. 7 agosto 2026, n. 147','2026-08-12','vigente_2026',['tributi locali','tributi regionali','federalismo fiscale']),
 ('dlgs-148-2026-correttivo-fiscale','D.Lgs. 148/2026 — Correttivo fiscale','Riforma fiscale','Disposizioni integrative e correttive in materia di imposte sui redditi, successioni e donazioni, IVA, accise, controlli, adempimento collaborativo e semplificazione.','https://www.gazzettaufficiale.it/eli/id/2026/08/11/26G00169/sg','D.Lgs. 7 agosto 2026, n. 148','2026-08-12','vigente_2026',['correttivo fiscale','iva','imposte redditi','successioni','accise','semplificazione']),
 ('dlgs-149-2026-giurisdizione-tributaria','D.Lgs. 149/2026 — Ordinamento della giurisdizione tributaria','Contenzioso tributario','Disposizioni in materia di ordinamento della giurisdizione tributaria. Entrata in vigore prevista il 26 agosto 2026.','https://www.gazzettaufficiale.it/eli/id/2026/08/11/26G00170/sg','D.Lgs. 7 agosto 2026, n. 149','2026-08-26','futuro_2026',['giurisdizione tributaria','contenzioso','giudici tributari'])
]
for rid,title,area,summary,url,cit,effective,temp,kws in recent_acts:
    base.append({'id':rid,'title':title,'kind':'normativa','status':'fonte_ufficiale','area':area,'regimes':['Tributario'],'sectors':['Tutti'],'summary':summary,'keywords':kws,'source_name':'Gazzetta Ufficiale','source_url':url,'verified_on':verified,'citation':cit,'body':'Atto ufficiale di recente pubblicazione. Consultare il testo completo e le disposizioni di decorrenza/coordinamento prima dell’applicazione a casi concreti.','applicability':f'Entrata in vigore: {effective}.','effective_from':effective,'temporal_status':temp,'relations':[]})

# Link the root DPR card to the transition guide.
for x in base:
    if x['id']=='iva-dpr-633-1972':
        x['relations']=list(dict.fromkeys((x.get('relations') or [])+['guida-transizione-iva-2026-2027','tu-iva-2026']))
        x['summary']='D.P.R. 633/1972, corpus IVA operativo nel 2026. Fiscoteca include ora un indice articolo per articolo e una mappa di transizione verso il D.Lgs. 10/2026 applicabile dal 1° gennaio 2027.'
        x['area']='IVA — D.P.R. 633/1972'
        x['verified_on']=verified

# Stable ordering: guides/roots first, then article corpora, then everything else.
def key(x):
    if x['id']=='iva-dpr-633-1972': return (0,0)
    if x['id']=='guida-transizione-iva-2026-2027': return (0,1)
    if x['id'].startswith('iva-dpr633-art-'): return (1,int(x['id'].split('-')[-1]))
    if x['id']=='tu-iva-2026': return (2,0)
    if x['id'].startswith('tu-iva-2026-art-'): return (3,int(x['id'].split('-')[-1]))
    return (4,x.get('title',''))
base.sort(key=key)
data['items']=base
data['meta'].update({'version':'3.0.0','last_updated':verified,'corpus_note':'Indice numerico D.P.R. 633/1972 + indice artt. 1-171 D.Lgs. 10/2026; testo integrale e articoli con suffissi restano sulla fonte ufficiale.'})
P.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print('items',len(base))
