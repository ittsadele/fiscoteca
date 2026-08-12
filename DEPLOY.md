# Deploy rapido

## GitHub Pages — consigliato per partire a costo zero
- carica tutti i file di questa cartella nella root del repository;
- imposta il branch `main`;
- Settings → Pages → Source: **GitHub Actions**;
- avvia il workflow `Pubblica Fiscoteca su GitHub Pages`.

## Cloudflare Pages
- framework: None;
- nessun comando di build;
- directory pubblicata: root del progetto.

## Dopo la pubblicazione
Apri la pagina **Fonti** e verifica che il monitor, dopo la prima esecuzione pianificata, risulti attivo. Controlla periodicamente la sezione **Novità** prima di promuovere un candidato nella libreria principale.
