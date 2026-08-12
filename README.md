# Fiscoteca v4.0 — Manuale operativo

Questa release cambia il modello del progetto: la normativa resta come biblioteca di supporto, mentre l'esperienza principale parte dai **casi pratici**.

## Struttura
- `data/guides.json`: guide operative verificate e collegate a fonti ufficiali.
- `data/library.json`: corpus normativo/OIC/prassi usato come biblioteca di supporto.
- `scripts/build_guides.py`: rigenera le guide operative.

## Funzioni
- ricerca per linguaggio pratico;
- percorsi guidati per alcuni casi;
- esempi e scritture contabili;
- fonti ufficiali direttamente nella scheda;
- preferiti locali;
- biblioteca normativa separata;
- nessuna API a consumo.

## Pubblicazione
Sostituire nel repository GitHub Pages i file della release precedente con quelli di questa cartella e mantenere Pages su `main / (root)`.
