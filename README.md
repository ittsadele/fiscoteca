# Fiscoteca 3.0 — release pubblicabile

Web app statica/PWA per consultare una libreria italiana su IVA, diritto tributario, prassi dell’Agenzia delle Entrate e principi contabili OIC. È progettata per funzionare senza backend obbligatorio e senza API AI a consumo.

## Contenuto della release
- 324 schede in 23 aree;
- corpus IVA 2026 con indice numerico del D.P.R. 633/1972 e collegamenti a Normattiva;
- D.Lgs. 10/2026 (nuovo Testo unico IVA) indicizzato negli artt. 1–171 e marcato come applicabile dal 1° gennaio 2027;
- mappa di transizione dei principali testi unici fiscali differiti al 1° gennaio 2027: sanzioni, tributi erariali minori, giustizia tributaria, versamenti/riscossione, registro/altri tributi indiretti;
- TUIR, Statuto del contribuente, accertamento, riscossione, sanzioni previgenti, contenzioso, regimi e mappe operative;
- indice OIC con rinvio alla Fondazione OIC;
- prassi Agenzia delle Entrate mantenuta separata dalla normativa.

## Funzioni
- ricerca locale e ranking, senza costo per query;
- filtri per tipologia, area e settore;
- preferiti e cronologia salvati solo nel browser;
- link profondi condivisibili alle schede;
- PWA installabile e cache offline;
- badge di decorrenza/applicabilità;
- fonti ufficiali sempre collegate;
- pagina Metodo e pagina Privacy;
- monitor giornaliero gratuito delle fonti con estrazione deterministica di nuovi collegamenti fiscalmente rilevanti;
- coda “Novità da verificare” senza interpretazione automatica;
- validatore del database e delle relazioni;
- workflow di pubblicazione GitHub Pages incluso;
- file `_headers` e `_redirects` pronto per Cloudflare Pages.

## Avvio locale
```bash
python -m http.server 8000
```
Aprire `http://localhost:8000`.

## Pubblicazione su GitHub Pages
1. Creare un repository GitHub e caricare **il contenuto di questa cartella nella root del repository**.
2. Usare `main` come branch principale.
3. In GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. Fare un push su `main` oppure avviare manualmente il workflow `Pubblica Fiscoteca su GitHub Pages`.

Non serve configurare build, database o chiavi API.

## Pubblicazione su Cloudflare Pages
- Framework preset: `None`;
- Build command: lasciare vuoto;
- Output directory: `/` (root del progetto).

Cloudflare applicherà anche le regole presenti in `_headers` e `_redirects`.

## Aggiornamenti automatici
`.github/workflows/quality.yml` esegue ogni giorno:
```bash
python scripts/validate_library.py
python scripts/build_search_index.py
python scripts/check_sources.py
```
Il monitor non usa AI: filtra i nuovi link delle fonti ufficiali tramite parole chiave fiscali e li inserisce in `data/updates.json` come candidati **da verificare**. Non sostituisce da solo una scheda vigente.

## Privacy
La release non include analytics, pubblicità, login, newsletter o form. Preferiti e cronologia sono locali. Prima di aggiungere strumenti esterni aggiornare `privacy.html`.

## Limiti dichiarati
Fiscoteca è un ausilio di ricerca. Non sostituisce Normattiva/Gazzetta Ufficiale né una verifica professionale della disciplina applicabile al caso concreto. L'indice numerico del D.P.R. 633/1972 non pretende di sostituire la struttura completa degli articoli con suffissi (bis, ter, ecc.), disponibili sulla fonte ufficiale.
