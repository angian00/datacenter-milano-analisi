# Capitolo 2: controllo delle cifre (2026-12-04)

Modello: Claude Opus 5.5 (`opus`), sotto-agente di controllo. Base: `capitolo_2.md`, `confronto.md`, schede F001-F003, F006, F009, F012, F018, F019, F023-F025, F035, F063, F074-F094, `fonti/registro.csv`, `scenari/capitolo_2_calcoli.json`. Nessun accesso web, nessuna fonte nuova, nessuna fonte grezza letta.

## Che cosa è stato controllato

- Ogni cifra, data, citazione, etichetta [D]/[S]/[O], attribuzione e denominatore di `capitolo_2.md` (§2.2-2.10) contro la scheda citata.
- Le stesse voci in `confronto.md`.
- Tutti i 13 calcoli di `capitolo_2_calcoli.json`, ricalcolati: risultati e arrotondamenti corretti (per esempio 1.483/609 = 2,435; 1.109/1.483 = 0,748; 14/(2 × 8,76 × 0,6) = 1,332; (168/70)^(1/5) − 1 = 0,191; 13,13/0,137 = 95,8; 11,79/0,123 = 95,9; 0,77/30 = 0,026; 5.445/12.135 = 0,449; 325/176 = 1,85, 580/176 = 3,30; 4/0,013 = 307,7; da 10/362 a 20/362 = da 0,028 a 0,055).
- Tutti i rapporti [S] nel testo hanno un calcolo nel file JSON, tranne quelli aggiunti con questo controllo (vedi sotto, ora inclusi).

Esito generale: le cifre del capitolo corrispondono alle schede. Nessun numero sbagliato; le correzioni riguardano interpretazione, etichette, attribuzioni e un confronto tra grandezze in `confronto.md`.

## Punti richiesti

1. **LBNL 176 TWh 2023 [F019] e 192 TWh 2024 [F063].** Cifre e quote (4,4% e 4,7%) corrispondono alle schede. Vengono da due edizioni diverse (dicembre 2024 e giugno 2026); la scheda F063 non riporta il valore 2023 rivisto. Correzione: aggiunta nel §2.3 e in `confronto.md` la precisazione che la differenza non è una crescita annua [S]; nota in F019 e F063. Il moltiplicatore 2028 (1,8-3,3) resta riferito al 2023 della stessa edizione, quindi è coerente.
2. **F025, programmi strategici.** Dalla scheda: K2 (Zibido, Lacchiarella), Amazon (Rho/Pero, Zibido), Vantage (Melegnano, Settimo Milanese, Cornaredo, Tavazzano), EdgeConneX (Opera, Pieve Emanuele, Bertonico), Equinix (Settimo Milanese, Cusago): 5 in area milanese o lodigiana; TechBau (Trino, Piemonte); Energy Vault (Gonnesa, Sardegna). Il capitolo era già corretto («cinque»); `confronto.md` diceva «quasi tutti»: corretto in «cinque su sette», con elenco e marcatore A014. Somma degli importi elencati circa 27 mld [S], coerente con «oltre 25 mld». L'integrazione della scheda (R2, sotto-agente haiku) non è ancora riscontrata: resta in A014.
3. **F002, «+10 GW = +20-25% del carico».** Etichetta scelta: **[D, stima della fonte]**. Motivo: è un'affermazione quantitativa di una fonte primaria (gestore della rete), non un giudizio; il capitolo etichetta allo stesso modo le altre proiezioni di fonti primarie (Terna 11 TWh, IEA, LBNL: [D, proiezione della fonte]). [O] resta per il giudizio «non realistico». Il denominatore «carico nazionale» non è definito: quello implicito è 40-50 GW [S], tra la potenza media 2024 (circa 36 GW [S], 312 TWh / 8.760 h, F003) e la punta di luglio 2026 (57,94 GW, F023). Correzioni in scheda F002, `confronto.md` (Q4 e Incongruenze, punto 8), registro e calcoli. Il capitolo non usa questa cifra.
4. **F090, «quasi 50 GW» a giugno 2025 contro circa 44 GW a maggio [F002].** Cifra di terza mano (Terna via Reuters via QualEnergia). Ritmo di crescita delle richieste [S]: circa 3 GW al mese tra dicembre 2024 e maggio 2025 (F012, F002), circa 1 GW al mese tra marzo e maggio 2025 (F003, F002); +6 GW in un mese sarebbe fuori da entrambi. Si usa F002. Il capitolo non riporta i 50 GW; aggiunte nota in `confronto.md` (punto 7 delle incongruenze), scheda F090 e registro.
5. **BCG e Politecnico non indipendenti.** Il capitolo lo diceva già; aggiunto che non è verificato quali proiezioni BCG abbia usato, perché la presentazione F091 non arriva al 2030 (A019). `confronto.md` non lo diceva: aggiunto in Q4 (BCG), nella valutazione 2 e alla causa (e). Anche QualEnergia attribuisce la sua stima in GW IT al Politecnico: la vicinanza delle stime non è una conferma indipendente; solo Terna è distinta.
   **1,26 GW medi.** Il calcolo (11.000 GWh / 8.760 h = 1,256 GW) è giusto; la scheda F003 diceva 1,25 (arrotondamento corretto in 1,26). È una potenza media annua prelevata dall'intera struttura, non potenza IT né potenza di punta. Il rapporto con i 95-96 GW richiesti (1,3%) mescolava due grandezze della convenzione A002, anni diversi (2030 contro 2026) e una cifra non primaria (A007), contro la regola dichiarata nel §2.2 e nella valutazione 1 del capitolo: rimosso da `confronto.md`. Conversione documentata in `capitolo_2_calcoli.json`.

## Altre correzioni al capitolo (minime)

- §2.4, tabella: il 52,7% Eurostat sul cloud stava sotto l'intestazione «imprese con almeno 10 addetti», ma la scheda F074 dice che la classe dimensionale non è indicata: aggiunta la precisazione.
- §2.5: «La fonte stessa avverte che il calcolo di frontiera non rappresenta il consumo» era un'attribuzione errata; la frase è nei limiti scritti dalla scheda F076, non di Epoch. Riformulata come nostra [S]; nota in F076.
- §2.5: gli scenari IEA al 2035 (970 contro 1.700 TWh) differiscono anche per ipotesi diverse dall'efficienza; aggiunto lo scenario più basso (Headwinds, circa 700 TWh) per non selezionare l'intervallo.
- §2.5: Masanet e coautori criticano previsioni di raddoppio nel decennio precedente e di triplicazione o quadruplicazione nel successivo (F089); il testo diceva «raddoppi e triplicazioni».
- §2.6: Vistra: aggiunto «forse», presente nella scheda F078.
- §2.6, valutazione 3: «GW IT dal 2025 in F079» contraddiceva «anno non indicato» dello stesso capitolo: corretto. Stessa correzione in `confronto.md`, dove anche i moltiplicatori «2,3-2,7» escludevano BCG: ora IEA circa 2,3, Goldman Sachs fino a circa 2,65, BCG 2,0-3,2.
- §2.7: «Il comunicato elenca tra i vantaggi il costo energetico» attribuiva al comunicato ciò che è nella «versione migliore» scritta dalla scheda F079: riformulato come dubbio tra comunicato e scheda (A019).
- §2.9: «convergono su 1,2-2 GW IT e 10-20 TWh» sostituito con «stanno tra»: un fattore 2 e previsioni non indipendenti non sono una convergenza.

## Verificato senza correzioni

- Etichetta [O] per i 95-96 GW del 2026 e per i 46/49 GW della Lombardia: diversa dalla convenzione [D via stampa] del capitolo 1, ma conforme all'assunzione provvisoria di A007 («riportarla solo come [O] attribuita»). Lasciata; da riallineare quando A007 sarà chiusa.
- Marcatori ⟦DA CONFERMARE⟧: tutti con ID esistenti e non risolti; ne è stato aggiunto uno (A019, §2.6) e uno in `confronto.md` (A014).
- Registro: `python3 scripts/fonti_registro.py check` → OK, 92 fonti.

## Non verificabile con le schede

- Valore 2023 nell'edizione LBNL 2025 (F063) e le sue proiezioni 2028-2030.
- Quali proiezioni del Politecnico usi BCG e l'anno base dei 0,6 GW IT (F079; A019).
- Perimetro di «Milano» nelle tre cifre del §2.7 e della sintesi: 68% della potenza IT (F091, «Milano»; F018, Città metropolitana) e 29% delle richieste («area Milano», F002). Il confronto nella sintesi presuppone perimetri simili: non verificato.
- Cifre MIX (F085): la scheda chiede di ricontrollarle sulla tabella originale prima dell'uso.
- Integrazione R2 di F025 (sette programmi, importi, comuni): non riscontrata (A014).
- Le cause della discordanza 44/50 GW (punto 4).

## Segnalazione fuori perimetro

`scenari/pilota_energia.json` etichetta «O» la previsione Terna di 11 TWh al 2030, che il capitolo 2 etichetta [D] (F003). Non modificato: riguarda il capitolo 3.
