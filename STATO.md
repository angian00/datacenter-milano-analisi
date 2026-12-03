# Stato del lavoro

Ultimo aggiornamento: 2026-12-02 23:50 (P1 completato, seconda esecuzione)

## Esecuzione in corso

dal 2026-12-03 02:35. (Blocco di sicurezza: ogni esecuzione scrive qui "dal AAAA-MM-GG HH:MM" appena parte e rimette "Nessuna" alla fine. Un'esecuzione che trova un'altra iniziata da meno di 3 ore termina subito.)

## Fase corrente

PILOTA, capitolo 3 (Energia). P1 completato: 12 fonti schedate (F001-F012). Prossimo: P2.

## Prossimo blocco

**Blocco P2: compilare i parametri dello scenario in `scenari/pilota_energia.json`**, ognuno con ID fonte ed etichetta [D]/[S]/[O], leggendo solo le schede F001-F012.
Punti aperti da P1: (1) F001 titolo/data; (2) confermare su EUR-Lex soglia 500 kW e scadenze del Reg. 2024/1364 (F008); (3) consumo reale italiano: nessun dato primario trovato (F009 e F010 sono di parte/secondari, F010 incoerente su 3,91 TWh): trattare come incertezza, intervallo; (4) definizioni diverse di potenza: 287 MW IDA (F010), 800 MW nominali connessi Terna (F007), 170 MW in esercizio al 31/12/2024 (F012); (5) conferma Terna primaria dei 95 GW (F006) non trovata: restano 30 GW a fine 2024 (F012) e 48,6 GW Lombardia (F007); (6) ARERA, documenti dei proponenti a Milano e rapporto Terna >100 GW (Teleborsa 14 ott 2026, pagina non leggibile) non schedati: eventuali fonti extra in P4.

## Piano dei blocchi del pilota

- [x] P1 Ricerca e schedatura fonti (12/12, due esecuzioni)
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

## Note

- 2026-12-02: creata l'attività pianificata "Data center Milano pilota", un lancio al giorno alle 20:34 (Europe/Rome). Primo lancio previsto la sera stessa, blocco P1. Il consumo va annotato a mano nella tabella sopra.
- Il modello principale dell'attività pianificata risulta fisso: claude-sonnet-5-5 (dalla configurazione dell'attività). Resta da verificare se i sotto-agenti possano usare modelli diversi.

- 2026-12-02 20:50: WebFetch restituisce estratti già sintetizzati da un modello piccolo: i dati vanno controllati nelle schede come "da verificare" quando la pagina non mostra titolo/data.
