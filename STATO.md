# Stato del lavoro

Ultimo aggiornamento: 2026-12-03 02:45 (P2 completato)

## Esecuzione in corso

dal 2026-12-03 05:35. (Blocco di sicurezza: ogni esecuzione scrive qui "dal AAAA-MM-GG HH:MM" appena parte e rimette "Nessuna" alla fine. Un'esecuzione che trova un'altra iniziata da meno di 3 ore termina subito.)

## Fase corrente

PILOTA, capitolo 3 (Energia). P1 e P2 completati. Prossimo: P3.

## Prossimo blocco

**Blocco P3: calcolo scenari e due grafici** con `scripts/scenario_energia.py` (esiste già uno scheletro: verificarlo e adattarlo al nuovo formato del JSON: `fonte` è una lista, `etichetta`, parametri con `"escluso": true` e valori null da saltare; `consumo_dc_italia_2024_twh` ha base null). Formule: energia IT = carico_it_mw × fattore_utilizzo × 8760 / 1000 [GWh]; totale = IT × PUE; quota = totale / consumo_riferimento. Output in `dati/` (CSV) e grafici in `report/` (leggere prima la skill dataviz). Scenari: min/base/max e sensibilità a un parametro per volta; confronto con denominatori (fabbisogno nazionale, picco 58,5 GW, 11 TWh Terna al 2030 = ~1,26 GW medi).
Avvertenze da portare nel capitolo: fattore di utilizzo senza fonte (ipotesi [S]); carico IT derivato da richieste di prelievo Terna (sovrastima ~PUE); manca denominatore Milano/Lombardia; WUE e calore escluse (capitolo 4).
Punti aperti da P1 ancora validi: F001 titolo/data; conferma EUR-Lex di soglia 500 kW; consumo reale italiano senza dato primario; definizioni di potenza (287 MW IDA, 800 MW Terna, 170 MW in esercizio); 95 GW (F006) non confermati.

## Piano dei blocchi del pilota

- [x] P1 Ricerca e schedatura fonti (12/12, due esecuzioni)
- [x] P2 Compilazione parametri scenario con fonti in `scenari/pilota_energia.json` (2026-12-03)
- [ ] P3 Calcolo scenari e due grafici (`scripts/scenario_energia.py`)
- [ ] P4 Posizioni a confronto: schede per attore (proponenti, istituzioni, comitati, accademici)
- [ ] P5 Bozza del capitolo
- [ ] P6 Revisione: controllo cifre sulle fonti, controllo artifici retorici
- [ ] P7 Rapporto finale del pilota

## Registro dei consumi (compilare a mano dopo ogni esecuzione)

Leggere in Impostazioni > Utilizzo la percentuale di sessione e di settimana prima e dopo ogni esecuzione.

| Blocco | Data e ora | Modello/i | Sessione prima | Sessione dopo | Settimana prima | Settimana dopo | Note |
|---|---|---|---|---|---|---|---|
| P2 | 2026-12-03 02:35-02:45 | claude-sonnet-5-5 (coordinatore, nessun sotto-agente) | n.d. | n.d. | n.d. | n.d. | solo lettura schede, 0 chiamate web |
| P1 (2/2) | 2026-12-02 23:35-23:50 | claude-sonnet-5-5 (coordinatore, nessun sotto-agente) | n.d. | n.d. | n.d. | n.d. | 5 fonti, ~11 chiamate web |
| P1 (1/2) | 2026-12-02 20:35-20:50 | claude-sonnet-5-5 (coordinatore, nessun sotto-agente) | n.d. | n.d. | n.d. | n.d. | 7 fonti, ~10 chiamate web |

## Verifiche aperte (da chiarire nel pilota)

- [x] Le sessioni pianificate vedono questo repository e riescono a fare push? Sì (2026-12-02: repo già nel workspace, push del marcatore riuscito).
- [ ] Cosa succede a una pianificazione che scatta a budget esaurito?
- [x] 2026-12-02 23:35: repo gia' nel workspace (HEAD staccato, ripristinato main), push riuscito, nessun errore di limite. Nessun sotto-agente usato (modello unico claude-sonnet-5-5). Consumo per fonte: ~2 chiamate web a fonte; WebFetch spesso restituisce solo metadati (EUR-Lex) o pagine errate (Borsa Italiana).
- [ ] (2026-12-02: nessun sotto-agente usato, tutto nel coordinatore claude-sonnet-5-5) Si può scegliere il modello per sotto-agente nelle sessioni pianificate?
- [ ] Un'attività pianificata può essere collegata a un Project?
- [ ] Quante esecuzioni pianificate consente il piano Pro?
- [ ] Il consumo per fonte schedata (media) e per capitolo: base per stimare il libro intero.

- [x] 2026-12-03 02:35: repo già nel workspace (HEAD staccato, ripristinato main), push del marcatore riuscito, nessun errore di limite, nessun sotto-agente (blocco di sola compilazione, non necessario).

## Note

- 2026-12-02: creata l'attività pianificata "Data center Milano pilota", un lancio al giorno alle 20:34 (Europe/Rome). Primo lancio previsto la sera stessa, blocco P1. Il consumo va annotato a mano nella tabella sopra.
- Il modello principale dell'attività pianificata risulta fisso: claude-sonnet-5-5 (dalla configurazione dell'attività). Resta da verificare se i sotto-agenti possano usare modelli diversi.

- 2026-12-02 20:50: WebFetch restituisce estratti già sintetizzati da un modello piccolo: i dati vanno controllati nelle schede come "da verificare" quando la pagina non mostra titolo/data.
