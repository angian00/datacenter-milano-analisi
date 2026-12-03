# Stato del lavoro

Ultimo aggiornamento: 2026-12-03 05:36 (P3 completato)

## Esecuzione in corso

dal 2026-12-03 07:34 (P4). (Blocco di sicurezza: ogni esecuzione scrive qui "dal AAAA-MM-GG HH:MM" appena parte e rimette "Nessuna" alla fine. Un'esecuzione che trova un'altra iniziata da meno di 90 minuti termina subito.)

## Fase corrente

PILOTA, capitolo 3 (Energia). P1, P2 e P3 completati. Prossimo: P4.

## Prossimo blocco

**Blocco P4: posizioni a confronto**, una scheda per gruppo di attori (proponenti, istituzioni, comitati, accademici), con la versione migliore di ciascuna posizione prima di valutarla, tesi attribuite [O] e ID fonte. Partire dalle schede esistenti (F007, F009, F011 e istituzionali), senza rileggere fonti già schedate; cercare le fonti mancanti (in particolare accademiche), entro 10 nuove. Se emerge un dato sul fattore di utilizzo, annotarlo e aggiornare lo scenario.

Risultati di P3 (per P5): `dati/*_energia.csv`, `report/grafici/energia_*.png`; base 512 GWh/anno (0,16% del fabbisogno 2024), intervallo 145-1.889 GWh/anno [S]. Rigenerare con `python3 scripts/scenario_energia.py`.
Avvertenze da portare nel capitolo: fattore di utilizzo senza fonte (ipotesi [S]); carico IT derivato da richieste di prelievo Terna (con lettura come prelievo il base scende a 394 GWh); manca denominatore Milano/Lombardia; WUE e calore esclusi (capitolo 4).
Punti aperti per P6: picco 58,5 GW solo da F009 (di parte), da confermare su fonte primaria; F001 titolo/data; conferma EUR-Lex di soglia 500 kW; consumo reale italiano senza dato primario; definizioni di potenza (287 MW IDA, 800 MW Terna, 170 MW in esercizio); 95 GW (F006) non confermati.

## Piano dei blocchi del pilota

- [x] P1 Ricerca e schedatura fonti (12/12, due esecuzioni)
- [x] P2 Compilazione parametri scenario con fonti in `scenari/pilota_energia.json` (2026-12-03)
- [x] P3 Calcolo scenari e due grafici (`scripts/scenario_energia.py`, 2026-12-03)
- [ ] P4 Posizioni a confronto: schede per attore (proponenti, istituzioni, comitati, accademici)
- [ ] P5 Bozza del capitolo
- [ ] P6 Revisione: controllo cifre sulle fonti, controllo artifici retorici
- [ ] P7 Rapporto finale del pilota

## Registro dei consumi (compilare a mano dopo ogni esecuzione)

Leggere in Impostazioni > Utilizzo la percentuale di sessione e di settimana prima e dopo ogni esecuzione.

| Blocco | Data e ora | Modello/i | Sessione prima | Sessione dopo | Settimana prima | Settimana dopo | Note |
|---|---|---|---|---|---|---|---|
| P3 | 2026-12-03 05:35-05:36 | claude-sonnet-5-5 (coordinatore, nessun sotto-agente) | n.d. | n.d. | n.d. | n.d. | solo calcolo e grafici, 0 chiamate web |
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

- [x] 2026-12-03 05:35 (P3): repo già nel workspace; `add_repo`/`register_repo_root` non necessari. Ramo `main` locale vecchio: primo push rifiutato (non fast-forward), riallineato a `origin/main`, push riuscito. Controllare sempre `git fetch` e `git checkout -B main origin/main` prima di lavorare. Nessun sotto-agente (scelta modello non verificata), nessun errore di limite.

## Note

- 2026-12-02: creata l'attività pianificata "Data center Milano pilota", un lancio al giorno alle 20:34 (Europe/Rome). Primo lancio previsto la sera stessa, blocco P1. Il consumo va annotato a mano nella tabella sopra.
- Il modello principale dell'attività pianificata risulta fisso: claude-sonnet-5-5 (dalla configurazione dell'attività). Resta da verificare se i sotto-agenti possano usare modelli diversi.

- 2026-12-02 20:50: WebFetch restituisce estratti già sintetizzati da un modello piccolo: i dati vanno controllati nelle schede come "da verificare" quando la pagina non mostra titolo/data.
