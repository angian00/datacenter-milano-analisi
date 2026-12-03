# Documenti forniti dall'utente

Cartella versionata (a differenza di `fonti/raw/`, che è esclusa da git): le sessioni pianificate la vedono.
Qui vanno PDF, testi o appunti che l'agente non riesce a ottenere da solo (atti non accessibili, documenti
ricevuti, risposte a richieste di accesso agli atti).

Regole:
- Nome file: `AAAA-MM-GG_ente_titolo-breve.ext`; se risponde a un punto aperto, premettere l'ID (`A001_...`).
- Dimensione: file di poche decine di MB al massimo. Il repository è privato, ma niente dati personali di terzi.
- Dopo l'aggiunta, scrivere due righe nella voce di `APERTI.md` (campo "Risposta") e portare lo stato a `risposto`.
- L'agente schedaera il documento con `scripts/fonti_registro.py add` e lo tratta come qualunque altra fonte
  (tipo, affidabilità, scheda in `fonti/schede/`).
