# Stato del lavoro

Ultimo aggiornamento: 2026-12-03 08:38 (P5 completato)

## Esecuzione in corso

dal 2026-12-03 09:35. (Blocco di sicurezza: ogni esecuzione scrive qui "dal AAAA-MM-GG HH:MM" appena parte e rimette "Nessuna" alla fine. Un'esecuzione che trova un'altra iniziata da meno di 90 minuti termina subito.)

## Fase corrente

PILOTA, capitolo 3 (Energia). P1-P5 completati. Prossimo: P6.

## Prossimo blocco

**Blocco P6: revisione** di `report/capitolo_3/capitolo_3.md`: controllo delle cifre sulle fonti (a partire dai punti aperti sotto) e controllo degli artifici retorici. Bozza P5: circa 3.500 parole di testo (3.730 con le tabelle), calcoli derivati in `dati/calcoli_capitolo3.csv` (`scripts/calcoli_capitolo.py`). Nessuna fonte nuova in P5.

Punti aggiunti in P5: la scheda F012 dà la provincia di Milano al "~49% del totale", ma 9,2/18,59 fa pensare alla quota sulla Lombardia (il capitolo usa 31% su 30 GW): verificare e correggere la scheda; F002, riferimento del "+20-25% del carico"; F007, significato di "quadruplicare la capacità" e dei "15 GW"; F016, "fabbisogno energetico" o elettrico; grafico 1 mostra 144 GWh, testo 145 (valore 144,5); F006/F007, nome della rete di comitati.

Risultati scenario (aggiornati in P4): base 427 GWh/anno (0,14% del fabbisogno 2024), intervallo 145-1.889 GWh/anno [S]; con lettura come prelievo il base scende a 328 GWh. Base del fattore di utilizzo 0,5 (era 0,6), allineato all'ipotesi LBNL [F019], che non è una misura.

Avvertenze per il capitolo: carico IT derivato da richieste di prelievo Terna; manca denominatore elettrico Milano/Lombardia; WUE e calore esclusi (capitolo 4); modifiche del 30/11/2026 alla L.R. 11/2026 note solo da stampa [F021].

Punti aperti per P6: ricontrollare sulla pagina le schede da sotto-agente (F013-F017, F020); testo delle modifiche sul BURL; picco 58,5 GW solo da F009; F001 titolo/data; soglia 500 kW su EUR-Lex; consumo reale italiano; definizioni di potenza (287 MW IDA, ~609 MW impliciti PoliMi, 800 MW Terna, 170 MW); 95 GW non confermati. Lacune: flessibilità (studio Duke non accessibile), atti ARERA/MASE sui costi di rete, documenti propri dei comitati, sito Cederna.

## Piano dei blocchi del pilota

- [x] P1 Ricerca e schedatura fonti (12/12, due esecuzioni)
- [x] P2 Compilazione parametri scenario con fonti in `scenari/pilota_energia.json` (2026-12-03)
- [x] P3 Calcolo scenari e due grafici (`scripts/scenario_energia.py`, 2026-12-03)
- [x] P4 Posizioni a confronto: `report/posizioni_energia.md`, fonti F013-F022 (2026-12-03)
- [x] P5 Bozza del capitolo: `report/capitolo_3/capitolo_3.md` (2026-12-03)
- [ ] P6 Revisione: controllo cifre sulle fonti, controllo artifici retorici
- [ ] P7 Rapporto finale del pilota

## Registro dei consumi (compilare a mano dopo ogni esecuzione)

Leggere in Impostazioni > Utilizzo la percentuale di sessione e di settimana prima e dopo ogni esecuzione.

| Blocco | Data e ora | Modello/i | Sessione prima | Sessione dopo | Settimana prima | Settimana dopo | Note |
|---|---|---|---|---|---|---|---|
| P5 | 2026-12-03 08:38 | coordinatore claude-sonnet-5-5; 1 sotto-agente revisore richiesto con modello opus | n.d. | n.d. | n.d. | n.d. | 0 fonti, 0 chiamate web; revisore ~67k token, 4 chiamate strumento |
| P4 | 2026-12-03 07:38 | coordinatore claude-sonnet-5-5; 3 sotto-agenti richiesti con modello haiku | n.d. | n.d. | n.d. | n.d. | 10 fonti; sotto-agenti ~178k token, 33 chiamate strumento |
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

- [x] 2026-12-03 07:38 (P4): repo già nel workspace (HEAD staccato, riallineato con `git fetch` e `git checkout -B main origin/main`), push del marcatore riuscito. Tre sotto-agenti `general-purpose` avviati con parametro modello `haiku`: parametro accettato, tutti conclusi; il modello effettivo non è verificabile dal coordinatore. Errori: studio Duke bloccato da anti-bot (non aggirato), pagine CEPR e StartupItalia non leggibili, Prealpina non letta (robots.txt non leggibile). Nessun errore di limite. Tetto di 10 fonti: 10 registrate, ma 11 pagine aperte come nuove (la raccolta Change.org è stata letta e scartata), più i tentativi falliti.

- [x] 2026-12-03 08:38 (P5): repo già nel workspace (HEAD staccato, riallineato con `git checkout -B main origin/main`), push del marcatore riuscito; `add_repo`/`register_repo_root` non necessari. Un sotto-agente `general-purpose` con parametro modello `opus` (bilanciamento tesi e revisione): parametro accettato, concluso; modello effettivo non verificabile dal coordinatore. Nessun errore di limite.

## Note

- 2026-12-02: creata l'attività pianificata "Data center Milano pilota", un lancio al giorno alle 20:34 (Europe/Rome). Primo lancio previsto la sera stessa, blocco P1. Il consumo va annotato a mano nella tabella sopra.
- Il modello principale dell'attività pianificata risulta fisso: claude-sonnet-5-5 (dalla configurazione dell'attività). Resta da verificare se i sotto-agenti possano usare modelli diversi.

- 2026-12-02 20:50: WebFetch restituisce estratti già sintetizzati da un modello piccolo: i dati vanno controllati nelle schede come "da verificare" quando la pagina non mostra titolo/data.
