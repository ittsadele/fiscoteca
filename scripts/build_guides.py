import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
lib=json.load(open(ROOT/'data/library.json',encoding='utf-8'))['items']
byid={x['id']:x for x in lib}
def src(id,label=None):
    x=byid[id]; return {'label':label or x['title'],'url':x.get('source_url',''),'citation':x.get('citation','')}

def guide(id,title,area,summary,keywords,sections,sources,decision=None,examples=None,entries=None,warnings=None,sectors=None,regimes=None):
    return dict(id=id,title=title,area=area,summary=summary,keywords=keywords,sections=sections,sources=sources,decision=decision or [],examples=examples or [],entries=entries or [],warnings=warnings or [],sectors=sectors or ['Tutti'],regimes=regimes or [],verified_on='2026-08-12')

g=[]
g.append(guide('op-fattura-da-ricevere','Fattura da ricevere: costo di competenza, documento non ancora arrivato','Contabilità e bilancio',
'Come gestire a fine esercizio un costo già maturato o una merce/servizio già ricevuto quando la fattura del fornitore non è ancora disponibile.',
['fattura da ricevere','fatture da ricevere','costo competenza','merce ricevuta senza fattura','fornitore fattura non arrivata'],
[
 {'title':'Quando usarla','body':'La logica nasce dal principio di competenza: il costo va imputato all’esercizio cui si riferisce quando il bene o servizio è stato acquisito e il relativo debito è maturato, anche se la fattura arriverà dopo la chiusura. La verifica concreta dipende dal trasferimento dei rischi/benefici, dall’avvenuta prestazione e dalle clausole contrattuali.'},
 {'title':'Procedura operativa','body':'1. Verifica che il bene o servizio sia di competenza dell’esercizio. 2. Stima il costo attendibilmente. 3. Rileva il costo e il debito “fatture da ricevere”. 4. Quando arriva la fattura, stornala dal conto transitorio e registra il documento effettivo. 5. Tratta l’IVA sulla base delle regole di esigibilità e detrazione, senza anticiparla automaticamente nella scrittura di assestamento.'},
 {'title':'Cosa controllare','body':'Data di consegna o ultimazione, eventuali SAL, DDT, contratto/ordine, importo stimato, eventuale parte già fatturata e data effettiva di ricezione della fattura elettronica.'}
 ],
 [src('oic-19','OIC 19 — Debiti'),src('oic-13','OIC 13 — Rimanenze'),src('iva-dpr633-art-19','D.P.R. 633/1972, art. 19 — Detrazione')],
 examples=[{'title':'Esempio','body':'Servizio completato il 28 dicembre per €5.000; fattura ricevuta a gennaio. Al 31/12 il costo può essere rilevato per competenza contro “fatture da ricevere”. All’arrivo del documento si chiude il conto transitorio e si registra la fattura con la relativa IVA secondo le regole applicabili.'}],
 entries=[{'title':'Assestamento 31/12','rows':[['Costo per servizi','5.000',''],['Fatture da ricevere','','5.000']]},{'title':'All’arrivo della fattura','rows':[['Fatture da ricevere','5.000',''],['IVA a credito','secondo documento',''],['Debiti v/fornitori','','totale fattura']]}],
 warnings=['Non usare la scrittura per creare costi non maturati.','La detrazione IVA non coincide automaticamente con la sola competenza economica.']))

g.append(guide('op-fattura-da-emettere','Fattura da emettere: ricavo di competenza, fattura non ancora emessa','Contabilità e bilancio',
'Come gestire ricavi già maturati alla chiusura dell’esercizio quando la fattura sarà emessa successivamente.',
['fattura da emettere','ricavo competenza','prestazione ultimata non fatturata','merce venduta fattura gennaio'],
[
 {'title':'Quando usarla','body':'Se il ricavo è maturato nell’esercizio ma il documento sarà emesso successivamente, la contabilità di competenza può richiedere una rilevazione per fatture da emettere. Va distinta la competenza economica dal momento di effettuazione IVA e dai termini di fatturazione.'},
 {'title':'Procedura','body':'1. Verifica quando il ricavo è maturato. 2. Determina l’importo di competenza. 3. Rileva il credito transitorio e il ricavo. 4. All’emissione della fattura, chiudi il conto transitorio e registra il documento fiscale.'}
 ],
 [src('iva-dpr633-art-6','D.P.R. 633/1972, art. 6 — Effettuazione delle operazioni'),src('iva-dpr633-art-21','D.P.R. 633/1972, art. 21 — Fatturazione')],
 entries=[{'title':'Assestamento','rows':[['Fatture da emettere','10.000',''],['Ricavi','','10.000']] }],
 warnings=['Verificare separatamente il momento di effettuazione IVA e il termine di emissione della fattura.']))

g.append(guide('op-reverse-charge-edilizia','Reverse charge in edilizia: come capire se applicarlo','IVA e fatturazione',
'Percorso operativo per distinguere le principali ipotesi di inversione contabile nel settore edile e nei servizi relativi agli edifici.',
['reverse charge edilizia','subappalto','impianto elettrico','impianto idraulico','demolizione','completamento edifici','art 17 a-ter'],
[
 {'title':'Regola di base','body':'Nel settore edile esistono più ipotesi di reverse charge. Tra quelle più frequenti rientrano specifiche prestazioni rese da subappaltatori nel comparto edile e, ai sensi dell’art. 17, comma 6, lett. a-ter), servizi di pulizia, demolizione, installazione di impianti e completamento relativi ad edifici. La qualificazione concreta della prestazione resta decisiva.'},
 {'title':'Procedura','body':'1. Identifica esattamente la prestazione. 2. Verifica che il committente sia soggetto passivo IVA quando richiesto. 3. Distingui l’ipotesi a-ter dalle regole sul subappalto. 4. Verifica eventuali esclusioni o regimi speciali. 5. Solo dopo definisci il trattamento in fattura.'},
 {'title':'Attenzione','body':'Il fatto che il lavoro avvenga “in edilizia” non basta da solo. Una manutenzione o fornitura con posa deve essere qualificata correttamente prima di concludere che si applichi il reverse charge.'}
 ],
 [src('iva-dpr633-art-17','D.P.R. 633/1972, art. 17'),{'label':'Agenzia Entrate — Circolare 37/E/2015','url':'https://www.agenziaentrate.gov.it/portale/documents/20143/298389/Circolare%2B37E%2Bdel%2B22%2Bdicembre%2B2015_CIR37e%2Bdel%2B22.12.15.pdf/0f55fde8-2630-dd0c-97c3-4424db26b0a0','citation':'Circolare 37/E del 22 dicembre 2015'}],
 decision=[{'q':'La prestazione riguarda un edificio?','yes':1,'no':'stop:Il percorso a-ter sui servizi relativi agli edifici non è quello corretto; verifica altre eventuali ipotesi di reverse charge.'},{'q':'Si tratta di pulizia, demolizione, installazione di impianti o completamento?','yes':'result:Possibile applicazione dell’art. 17, comma 6, lett. a-ter). Verifica la classificazione concreta della prestazione e il soggetto committente.','no':2},{'q':'È un subappalto nel comparto edile?','yes':'result:Verifica l’ipotesi specifica di reverse charge per subappalto e i requisiti soggettivi/oggettivi.','no':'stop:Non emerge una delle ipotesi principali qui mappate. Consulta l’art. 17 e la prassi collegata.'}],
 sectors=['Edilizia','Impianti','Pulizie']))

g.append(guide('op-regime-margine-auto','Auto usate: quando può applicarsi il regime del margine','IVA e fatturazione',
'Percorso pratico per una rivendita di autoveicoli usati: la provenienza del veicolo è il primo elemento da controllare.',
['auto usata privato','regime margine auto','commercio auto usate','margine globale','dl 41 1995'],
[
 {'title':'Idea chiave','body':'Il regime del margine non dipende solo dal fatto che il bene sia “usato”. Occorre verificare come il rivenditore ha acquistato il veicolo e se ricorrono i presupposti previsti dalla disciplina speciale.'},
 {'title':'Controlli essenziali','body':'Conserva e verifica il documento di acquisto, la natura del cedente, l’eventuale indicazione del regime del margine nella fattura ricevuta, il prezzo di acquisto e quello di rivendita, oltre alla provenienza nazionale o UE.'},
 {'title':'Fatturazione','body':'Quando il regime speciale è applicabile, l’IVA non viene esposta separatamente come in una normale cessione imponibile. La corretta dicitura dipende dalla specifica disciplina applicata e dal tipo di operazione.'}
 ],
 [src('margine-dl-41-1995','D.L. 41/1995 — disciplina del regime del margine')],
 decision=[{'q':'Il veicolo è usato e acquistato per la rivendita?','yes':1,'no':'stop:Questo percorso riguarda beni usati acquistati nell’ambito dell’attività di rivendita.'},{'q':'Il venditore originario è un privato?','yes':'result:È una delle provenienze tipicamente compatibili con il regime del margine. Verifica gli altri requisiti e la modalità di calcolo applicabile.','no':2},{'q':'La fattura di acquisto indica già il regime del margine o proviene da un soggetto per il quale l’IVA non è stata detratta nei casi previsti?','yes':'result:Il regime del margine può essere applicabile; verifica la specifica fattispecie dell’art. 36 e la documentazione di acquisto.','no':'stop:Non presumere il regime del margine. Potrebbe trattarsi di acquisto con IVA ordinaria o di altra fattispecie.'}],
 examples=[{'title':'Esempio semplificato','body':'Acquisto da privato €10.000, rivendita €13.000. Il dato di partenza del metodo analitico è la differenza di €3.000; l’imposta incorporata nel margine va scorporata secondo l’aliquota applicabile. L’esempio è solo illustrativo: costi accessori e modalità specifiche possono incidere.'}],
 sectors=['Commercio auto']))

g.append(guide('op-acquisto-auto-privato','Commerciante auto: acquisto di veicolo da privato','Commercio auto',
'Cosa controllare quando una concessionaria o un commerciante acquista un’autovettura usata da un soggetto privato.',
['acquisto auto da privato','concessionaria privato','documento acquisto auto usata','regime margine'],
[
 {'title':'Documento e tracciabilità','body':'L’acquisto deve essere documentato in modo idoneo e riconciliabile con il pagamento e con il veicolo (targa/telaio, dati delle parti, prezzo e data). La successiva rivendita richiede poi di valutare il regime IVA applicabile.'},
 {'title':'IVA','body':'L’acquisto da un privato non genera una normale IVA detraibile a monte. Per il rivenditore professionale, la provenienza da privato è uno degli elementi centrali nella valutazione del regime del margine alla successiva cessione.'},
 {'title':'Contabilità','body':'Il veicolo destinato alla rivendita è normalmente trattato come bene-merce/rimanenza, non come immobilizzazione strumentale, salvo che la destinazione economica effettiva sia diversa.'}
 ],
 [src('margine-dl-41-1995'),src('oic-13','OIC 13 — Rimanenze')],sectors=['Commercio auto']))

g.append(guide('op-rimanenze-auto','Commercio auto: rimanenze di veicoli a fine anno','Contabilità e bilancio',
'Come inquadrare i veicoli acquistati per la rivendita e ancora presenti a fine esercizio.',
['rimanenze auto','concessionaria magazzino','veicoli invenduti fine anno','OIC 13 auto'],
[
 {'title':'Classificazione','body':'Se il veicolo è acquistato con destinazione alla rivendita nell’ordinaria attività, la logica è quella delle rimanenze di magazzino. La classificazione dipende dalla destinazione effettiva del bene, non dal solo tipo di cespite.'},
 {'title':'Valutazione','body':'OIC 13 disciplina criteri di rilevazione, classificazione e valutazione delle rimanenze. Occorre mantenere una distinta analitica dei veicoli e riconciliare costo, eventuali costi direttamente attribuibili e valore di realizzo secondo le regole applicabili.'}
 ],[src('oic-13','OIC 13 — Rimanenze')],sectors=['Commercio auto']))

g.append(guide('op-detrazione-iva','IVA sugli acquisti: quando nasce e quando esercitare la detrazione','IVA e fatturazione',
'Mappa operativa per evitare di confondere costo di competenza, ricezione del documento e diritto alla detrazione IVA.',
['detrazione iva','iva a credito','fattura ricevuta dopo','competenza iva','art 19 iva'],
[
 {'title':'Principio','body':'Il diritto alla detrazione segue la disciplina IVA, non la sola competenza civilistica del costo. Occorre verificare il momento in cui l’imposta diviene esigibile e il possesso/ricezione della fattura o del documento richiesto, oltre ai requisiti sostanziali della detraibilità.'},
 {'title':'Procedura','body':'1. Verifica che l’acquisto sia inerente e detraibile. 2. Individua il momento di effettuazione/esigibilità. 3. Verifica la ricezione del documento. 4. Registra ed esercita la detrazione nel periodo consentito dalla disciplina vigente.'}
 ],[src('iva-dpr633-art-19')],warnings=['Non anticipare la detrazione solo perché il costo è stato imputato per competenza.']))

g.append(guide('op-nota-credito-iva','Nota di credito e variazioni IVA','IVA e fatturazione',
'Quando una fattura già emessa può richiedere una variazione dell’imponibile o dell’imposta.',
['nota credito','variazione iva','fattura errata','storno fattura','cliente insolvente','art 26'],
[
 {'title':'Regola','body':'L’art. 26 disciplina le variazioni dell’imponibile e dell’imposta. Le condizioni e i termini cambiano a seconda della causa: errore, annullamento, risoluzione, sconto/abbuono, mancato pagamento in procedure previste dalla norma e altre fattispecie.'},
 {'title':'Procedura','body':'1. Individua la causa della variazione. 2. Verifica se la variazione è obbligatoria o facoltativa. 3. Controlla i termini specifici. 4. Emetti il documento con riferimento alla fattura originaria. 5. Registra coerentemente la variazione.'}
 ],[src('iva-dpr633-art-26')],warnings=['Il semplice mancato pagamento non consente sempre, da solo e immediatamente, di recuperare l’IVA: bisogna verificare la fattispecie normativa.']))

g.append(guide('op-acconto-iva','Acconti e anticipi: quando scatta l’IVA e quando fatturare','IVA e fatturazione',
'Come orientarsi quando il cliente paga prima della consegna del bene o del completamento del servizio.',
['acconto fattura','anticipo cliente iva','pagamento prima prestazione','art 6 iva'],
[
 {'title':'Regola pratica','body':'Il pagamento anticipato può anticipare il momento di effettuazione dell’operazione, nei limiti dell’importo pagato, secondo le regole dell’art. 6. Per questo un acconto non va trattato automaticamente come semplice movimento finanziario fuori campo IVA.'},
 {'title':'Procedura','body':'1. Distinguere acconto da deposito/cauzione o caparra con diversa funzione. 2. Verificare il momento del pagamento. 3. Applicare la disciplina IVA sulla quota incassata quando ne ricorrono i presupposti. 4. Collegare la fattura di saldo agli acconti già documentati.'}
 ],[src('iva-dpr633-art-6'),src('iva-dpr633-art-21')]))

g.append(guide('op-spese-anticipate-art15','Spese anticipate in nome e per conto del cliente: art. 15 IVA','IVA e fatturazione',
'Quando un rimborso spese può essere escluso dalla base imponibile e quando invece resta un normale componente del corrispettivo.',
['spese anticipate','articolo 15 iva','rimborso spese cliente','nome e per conto'],
[
 {'title':'Regola','body':'Non basta chiamare una voce “rimborso spese”. Per l’esclusione dalla base imponibile occorre ricadere nelle condizioni dell’art. 15, tra cui le somme anticipate in nome e per conto della controparte e regolarmente documentate.'},
 {'title':'Controlli','body':'Verifica a chi è intestato il documento originario, per conto di chi è stata sostenuta la spesa, la documentazione e l’esatta natura dell’esborso. Se la spesa è sostenuta in proprio dal prestatore e riaddebitata, può concorrere al corrispettivo imponibile.'}
 ],[src('iva-dpr633-art-15')]))

g.append(guide('op-immobilizzazione-o-rimanenza','Bene acquistato: immobilizzazione o rimanenza?','Contabilità e bilancio',
'La destinazione economica del bene determina se trattarlo come cespite da utilizzare durevolmente o come bene destinato alla vendita.',
['immobilizzazione o rimanenza','bene merce o cespite','auto cespite o rimanenza','OIC 13 OIC 16'],
[
 {'title':'Domanda chiave','body':'Il bene è destinato ad essere utilizzato durevolmente nell’attività oppure è acquistato per essere venduto/trasformato nell’ordinario ciclo operativo? La risposta guida la classificazione contabile.'},
 {'title':'Conseguenza','body':'I beni destinati alla vendita seguono la disciplina delle rimanenze; i beni destinati all’uso durevole seguono quella delle immobilizzazioni materiali, con ammortamento quando previsto.'}
 ],[src('oic-13'),src('oic-16','OIC 16 — Immobilizzazioni materiali')],
 decision=[{'q':'Il bene è acquistato principalmente per essere rivenduto nel normale ciclo dell’attività?','yes':'result:La classificazione da approfondire è normalmente quella delle rimanenze (OIC 13).','no':1},{'q':'Il bene è destinato a essere utilizzato durevolmente nell’attività?','yes':'result:La classificazione da approfondire è normalmente quella delle immobilizzazioni materiali (OIC 16).','no':'stop:La fattispecie richiede una valutazione specifica della destinazione economica e delle clausole contrattuali.'}]))

g.append(guide('op-crediti-clienti','Crediti verso clienti: rilevazione e valutazione','Contabilità e bilancio',
'Riferimento operativo per crediti commerciali, incassi, svalutazioni e riconciliazione con le fatture.',
['crediti clienti','svalutazione crediti','fondo svalutazione crediti','OIC 15'],
[
 {'title':'Rilevazione','body':'OIC 15 disciplina rilevazione, classificazione e valutazione dei crediti. Per i crediti commerciali occorre riconciliare fatture, note di credito, incassi, anticipi e partite contestate.'},
 {'title':'Valutazione','body':'A chiusura dell’esercizio occorre considerare l’esigibilità e le eventuali perdite di valore secondo i criteri previsti dal principio, distinguendo il profilo civilistico da quello fiscale.'}
 ],[src('oic-15','OIC 15 — Crediti')]))

g.append(guide('op-debiti-fornitori','Debiti verso fornitori: quando rilevarli e come riconciliarli','Contabilità e bilancio',
'Gestione di fatture, pagamenti, fatture da ricevere e partite aperte verso fornitori.',
['debiti fornitori','partitario fornitori','fatture da ricevere','OIC 19'],
[
 {'title':'Rilevazione','body':'OIC 19 disciplina i debiti. Per gli acquisti di beni e servizi, il momento di rilevazione contabile dipende dalla sostanza dell’operazione e dal momento in cui l’obbligazione è maturata.'},
 {'title':'Riconciliazione','body':'A fine periodo confronta mastrino fornitori, estratti conto, fatture ricevute, note di credito, pagamenti successivi e fatture da ricevere. Le differenze vanno spiegate, non semplicemente azzerate.'}
 ],[src('oic-19')]))

g.append(guide('op-ratei-risconti','Ratei e risconti: quando servono davvero','Contabilità e bilancio',
'Distinguere ratei/risconti da fatture da ricevere, fatture da emettere e normali debiti o crediti.',
['ratei risconti','costo a cavallo anno','ricavo a cavallo anno','OIC 18'],
[
 {'title':'Logica','body':'Ratei e risconti servono a ripartire componenti economici comuni a due o più esercizi in funzione del tempo, quando il corrispettivo è anticipato o posticipato rispetto alla competenza.'},
 {'title':'Differenza importante','body':'Una fattura da ricevere non è automaticamente un rateo: se il costo è già integralmente maturato per un bene o servizio ricevuto, si tratta normalmente di un debito/fattura da ricevere; il rateo riguarda una quota maturata nel tempo di un componente comune a più esercizi.'}
 ],[src('oic-18','OIC 18 — Ratei e risconti')]))

g.append(guide('op-forfettario-fattura','Regime forfetario: come impostare la fattura','Regimi fiscali',
'Promemoria operativo per la fatturazione di un contribuente che applica il regime forfetario.',
['forfettario fattura','fattura senza iva','regime forfetario ritenuta','legge 190 2014'],
[
 {'title':'IVA','body':'Il regime forfetario applica regole speciali IVA. La fattura non segue la normale esposizione dell’IVA propria del regime ordinario; va utilizzata la corretta natura/dicitura prevista per la fattispecie e per la fatturazione elettronica.'},
 {'title':'Ritenuta','body':'Il trattamento delle ritenute va verificato secondo le regole del regime e la natura del rapporto. Non copiare automaticamente impostazioni di un professionista in regime ordinario.'},
 {'title':'Controlli','body':'Prima di emettere il documento verifica permanenza nel regime, operazione nazionale/estera, eventuale bollo, natura del cliente e specifiche tecniche della fattura elettronica applicabili.'}
 ],[src('forfettario-legge-190-2014','Legge 190/2014 — regime forfetario')],regimes=['Forfetario']))

g.append(guide('op-errore-fattura-soggetto','Fattura emessa dal soggetto sbagliato: come ragionare sulla correzione','IVA e fatturazione',
'Percorso logico quando una società ha fatturato e incassato un’operazione che avrebbe dovuto essere fatturata da un altro soggetto.',
['fattura società sbagliata','incasso soggetto sbagliato','nota credito nuova fattura','giroconto incasso'],
[
 {'title':'Principio','body':'La correzione deve riallineare sia il documento fiscale sia l’incasso alla reale operazione. Non è corretto “compensare” il problema creando una fattura interna priva di una reale operazione sottostante.'},
 {'title':'Percorso tipico','body':'1. Individua chi ha realmente effettuato l’operazione. 2. Valuta l’emissione della nota di variazione da parte del soggetto che ha fatturato erroneamente. 3. Fai emettere la fattura dal soggetto corretto. 4. Regolarizza il flusso finanziario tra chi ha incassato e chi ne ha diritto con una causale/documentazione coerente, senza inventare una prestazione inesistente.'},
 {'title':'Da verificare','body':'La soluzione concreta dipende da data, liquidazioni IVA già effettuate, eventuale fattura elettronica, rapporti tra le società e documentazione contrattuale.'}
 ],[src('iva-dpr633-art-26'),src('iva-dpr633-art-21')],warnings=['Caso sensibile: prima di operare va verificata la sequenza documentale e contabile concreta.']))

out={'meta':{'version':'4.0','last_updated':'2026-08-12','count':len(g),'purpose':'manuale operativo fiscale e contabile per casi concreti'},'guides':g}
json.dump(out,open(ROOT/'data/guides.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('guides',len(g))
