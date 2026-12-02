# Stato del lavoro

Ultimo aggiornamento: 2026-12-02 (creazione del pacchetto pilota)

## Esecuzione in corso

dal 2026-12-02 20:35. (Blocco di sicurezza: ogni esecuzione scrive qui "dal AAAA-MM-GG HH:MM" appena parte e rimette "Nessuna" alla fine. Un'esecuzione che trova un'altra iniziata da meno di 3 ore termina subito.)

## Fase corrente

PILOTA, capitolo 3 (Energia). Nessun blocco ancora eseguito.

## Prossimo blocco

**Blocco P1: ricerca e schedatura delle fonti del capitolo 3.**
- Cercare fonti primarie su consumi dei data center, richieste di connessione alla rete, efficienza (PUE), situazione italiana e lombarda.
- Per ogni fonte: aggiungerla con `scripts/fonti_registro.py add`, scrivere la scheda in `fonti/schede/F###.md` (massimo 300 parole), annotare i dati utili con unità e anno.
- Tetto: 10 fonti per esecuzione. Obiettivo del blocco: 12 fonti in totale (quindi 2 esecuzioni).

## Piano dei blocchi del pilota

- [ ] P1 Ricerca e schedatura fonti (2 esecuzioni)
- [ ] P2 Compilazione parametri scenario con fonti in `scenari/pilota_energia.json`
- [ ] P3 Calcolo scenari e due grafici (`scripts/scenario_energia.py`)
- [ ] P4 Posizioni a confronto: schede per attore (proponenti, istituzioni, comitati, accademici)
- [ ] P5 Bozza del capitolo
- [ ] P6 Revisione: controllo cifre sulle fonti, controllo artifici retorici
- [ ] P7 Rapporto finale del pilota

## Registro dei consumi (compilare a mano dopo ogni esecuzione)

Leggere in Impostazioni > Utilizzo la percentuale di sessione e di settimana prima e dopo ogni esecuzione.

| Blocco | Data e ora | Modello/i | Sessione prima | Sessione dopo | Settimana prima | Settimana dopo | Note |
|---|---|---|---|---|---|---|---|

## Verifiche aperte (da chiarire nel pilota)

- [ ] Le sessioni pianificate vedono questo repository e riescono a fare push?
- [ ] Cosa succede a una pianificazione che scatta a budget esaurito?
- [ ] Si può scegliere il modello per sotto-agente nelle sessioni pianificate?
- [ ] Un'attività pianificata può essere collegata a un Project?
- [ ] Quante esecuzioni pianificate consente il piano Pro?
- [ ] Il consumo per fonte schedata (media) e per capitolo: base per stimare il libro intero.

## Note

- 2026-12-02: creata l'attività pianificata "Data center Milano pilota", un lancio al giorno alle 20:34 (Europe/Rome). Primo lancio previsto la sera stessa, blocco P1. Il consumo va annotato a mano nella tabella sopra.
- Il modello principale dell'attività pianificata risulta fisso: claude-sonnet-5-5 (dalla configurazione dell'attività). Resta da verificare se i sotto-agenti possano usare modelli diversi.
