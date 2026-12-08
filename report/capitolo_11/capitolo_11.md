# Capitolo 11. Scenari alternativi e analisi di sensibilità

*Nessuna fonte nuova: il capitolo ricombina parametri e calcoli dei capitoli 3-7 e 10.*

In sintesi. Il capitolo calcola energia, peso sulla rete, acqua ed emissioni di un sito ipotetico al variare di taglia, utilizzo, efficienza, tecnologia di raffreddamento e contabilità delle emissioni. Con gli intervalli scelti, il consumo elettrico va da 144,5 a 1.888,7 GWh/anno, lo 0,229-2,992% del consumo elettrico lombardo 2023 [S, C11-griglia; D, F223].[^c11-consumo-lombardia] Con gli intervalli scelti, taglia e utilizzo spostano i risultati più dell'efficienza; per l'acqua conta soprattutto la tecnologia di raffreddamento [S, C11-sensibilita]. L'ordine riflette l'ampiezza degli intervalli, non l'importanza fisica dei parametri (§ 11.8). Il singolo sito vale lo 0,229-2,992% del consumo elettrico lombardo 2023 nelle 27 combinazioni [S, C11-griglia; D, F223] e, nel caso base, circa lo 0,15% della CO2 elettrica italiana [S, C6-quote]; per l'insieme dei siti previsti o richiesti le quote possono essere più alte (le previsioni al 2030 equivalgono a 23,4-46,8 siti come il caso base; le richieste realizzate varrebbero tra l'1,3% e l'82,3% della punta di luglio 2026 secondo la serie e la frazione scelta [S, C11-siti-equivalenti, C11-frazioni]), ma quanto dipende da quote di realizzazione che nessuna fonte letta misura. Prezzi, costi di rete, effetto marginale sulle emissioni, acqua indiretta, suolo per MW e ricadute economiche locali non si possono quantificare con le fonti lette (§ 11.11).

## 11.1 Che cosa sono gli scenari, e il sito ipotetico

Uno scenario, qui, è una combinazione dichiarata di parametri con fonte, seguita da un calcolo aritmetico. Non è una previsione: nessuna combinazione ha una probabilità, e i valori minimi e massimi uniscono tutti gli estremi nello stesso caso, cosa che nella realtà può non accadere mai.[^c11-casi-limite] Servono a rispondere a due domande: di quanto cambia il risultato al variare di ciascuna ipotesi, e sotto quali ipotesi una data affermazione («il consumo è trascurabile», «il consumo è rilevante») diventa vera.

Il calcolo riguarda un **sito ipotetico**, lo stesso del capitolo 3: un centro dati con un carico informatico (carico IT) di 50, 75 o 140 MW [S; D, F002, F012]. Non descrive alcun progetto reale, in particolare non quello sull'area dell'ex cotonificio Cederna né altri progetti della rassegna del capitolo 10.[^c11-ipotetico] Le taglie sono ancorate alle richieste di connessione alla rete; il valore di 75 MW IT è il punto medio della classe più frequente.

Le grandezze del sito sono quattro:

- **energia annua** (GWh/anno) = carico IT × utilizzo × 8.760 h × PUE;
- **potenza di prelievo a pieno carico** (MW) = carico IT × PUE, cioè la potenza che il sito chiederebbe alla rete se tutte le apparecchiature lavorassero al massimo;
- **acqua diretta** in sito (m³/anno) = energia IT × WUE, distinta tra consumo (acqua che non torna) e prelievo (acqua estratta);[^c11-definizioni-acqua]
- **CO2** (t/anno) = energia × fattore di emissione.

L'**utilizzo** è il rapporto tra l'energia IT consumata in un anno e quella che il carico IT darebbe lavorando sempre al massimo (carico IT × 8.760 h). Il PUE è il rapporto tra l'energia di tutto il sito e quella delle sole apparecchiature informatiche [D, F008]; il WUE sono i litri d'acqua per kWh di energia IT [D, F129].

Il modello è moltiplicativo: ogni grandezza è un prodotto di fattori. Questa forma semplice ha una conseguenza sull'analisi di sensibilità, discussa nel § 11.8.

## 11.2 Parametri e fonti

La Tabella 11.1 elenca i parametri. Nessuno è nuovo: sono quelli dei capitoli 3, 4 e 6, riuniti sullo stesso sito.

| Parametro | Valori | Unità | Etichetta e fonte |
|---|---|---|---|
| Carico IT | 50 / 75 / 140 | MW | [S; D, F002, F012] |
| Utilizzo | 0,3 / 0,5 / 1,0; controllo 0,6 | frazione | [S; D, F019]; controllo [O, F090] |
| PUE (intervallo generale) | 1,10 / 1,30 / 1,54 | adimensionale | [D via fonte secondaria, F010, F005]; base [S] |
| PUE, aria a secco, relativo all'evaporativo | 1,25-1,40 | rapporto tra PUE | [D, F129] |
| WUE, aria a secco | circa 0 | L/kWh IT | [D, F129] |
| WUE, liquido con torre a circuito chiuso | 0,38-2,63 | L/kWh IT | [D, F128] |
| WUE, ibrido | 0,30-1,50 | L/kWh IT | [D, F129] |
| WUE, evaporativo a torre | 1,99-4,00 | L/kWh IT | [D, F129] |
| Rapporto consumo/prelievo | ibrido 40-70%; evaporativo 70-90% | % | [D, F129] |
| Esempi PUE e WUE accoppiati | aria con rigetto evaporativo 1,75 e 2,5; rack a liquido 1,04 e 0,22 | — | [D, F117] |
| Fattore di emissione, energia consumata | 192,6 (2024); 199,6 (2025 preliminare) | gCO2/kWh | [D, F135] |
| Mix residuo Italia 2025 | 420,2 | gCO2/kWh | [D, F151] |
| Copertura con strumenti contrattuali | 0 e 0,6 | frazione | [S; D via stampa, F021] |
| Consumo elettrico Lombardia 2023 | 63.123,9 | GWh | [D, F223] |
| Fabbisogno elettrico Italia 2024 | 311,9 | TWh | [D via fonte secondaria, F009; D, F003] |
| Punta di domanda, luglio 2026 | 57,94 | GW | [D, F023] |
| Prelievi per uso potabile, Lombardia 2024 | 1,42 | miliardi di m³ | [D, F125] |
| Soglia di grande derivazione, altri usi | 100 | l/s | [D, F121] |
| CO2 del settore elettrico, Italia 2024 (sola elettricità) | 56,4 | Mt | [D, F135] |
| Gas serra Lombardia 2023 | 60,5 | Mt CO2eq | [D, F145] |

*Tabella 11.1. Parametri e denominatori degli scenari, con unità ed etichetta. I valori di taglia, utilizzo e copertura sono scelte di scenario ancorate alle fonti indicate.*[^c11-tab-parametri] ⟦DA CONFERMARE: A030⟧

Il denominatore principale per l'energia è il consumo elettrico della Lombardia, l'unico regionale disponibile;[^c11-lombardia] il fabbisogno nazionale resta un secondo termine di confronto. Per la potenza il termine di confronto è la punta di domanda di luglio 2026, che è una punta mensile.[^c11-punta] Per l'acqua è la soglia regionale di grande derivazione e, come ordine di grandezza, il prelievo potabile lombardo; per la CO2 le emissioni del settore elettrico italiano e, con un'approssimazione, i gas serra lombardi.

## 11.3 Energia

**Gli scenari.** Nelle 27 combinazioni di taglia, utilizzo e PUE il consumo va da 144,5 a 1.888,7 GWh/anno; la mediana della griglia è 481,8 GWh [S, C11-griglia].[^c11-mediana] Rispetto al consumo elettrico lombardo del 2023 l'intervallo vale lo 0,229-2,992% [S, C11-griglia; D, F223], rispetto al fabbisogno italiano 2024 lo 0,046-0,606% [S, C11-tecnologie; D via fonte secondaria, F009; D, F003]. Nel caso base (75 MW IT, utilizzo 0,5) il consumo va da 361,4 a 505,9 GWh/anno al variare del PUE tra 1,10 e 1,54, lo 0,57-0,80% del consumo lombardo [S, C11-tecnologie].

**Utilizzo di controllo.** Con l'utilizzo di 0,6 citato da una testata [O, F090] e il PUE base, il consumo è di 341,6-956,6 GWh/anno tra la taglia minima e quella massima, 512,5 GWh nel caso base [S, C11-controllo-utilizzo]:[^c11-qualenergia] il valore resta dentro l'intervallo della griglia.

**Due letture della potenza.** Le richieste di connessione su cui sono ancorate le taglie sono potenze di prelievo dalla rete, non carichi IT. Se i 75 MW del caso base si leggono come prelievo e non come carico IT, il consumo scende da 427,1 a 328,5 GWh/anno nel caso base, e da 256,2-854,1 a 197,1-657,0 GWh/anno tra utilizzo minimo e massimo: una riduzione del 23,1% in ogni regime, che si trasmette uguale ad acqua ed emissioni [S, C11-lettura-potenza]. Le due letture non sono gli estremi di un intervallo ma due definizioni diverse della stessa cifra.

**Il passaggio all'insieme.** Un sito solo non dice molto sul sistema. Le previsioni di consumo dei data center italiani al 2030 sono cifre di attori a valore singolo: 10-20 TWh secondo BCG [O, F079], 11 TWh secondo Terna [D, proiezione della fonte, F003],[^c11-previsione-terna] 14 TWh secondo QualEnergia [O, F090]. Divise per il consumo del sito, corrispondono a 23,4-46,8 siti come il caso base per la previsione BCG, 25,8 per quella di Terna e 32,8 per quella di QualEnergia [S, C11-siti-equivalenti]. Per la previsione BCG, con il sito minimo ne servirebbero 69,2-138,4, con il sito massimo 5,3-10,6 [S, C11-siti-equivalenti].[^c11-previsioni] Il numero di siti non è una previsione: dice solo quante unità di quella taglia e di quel regime servirebbero per arrivare alla cifra dichiarata.

![Figura 11.1. Numero di siti ipotetici il cui consumo annuo equivale alle previsioni di consumo dei data center italiani al 2030 (TWh), per caso minimo, base e massimo del sito, scala logaritmica; previsioni [O] F079, F090 e [D, proiezione della fonte] F003; numero di siti [S] C11-siti-equivalenti](../grafici/cap11_siti.png)[^c11-fig111]

## 11.4 Peso sulla rete

**Il sito.** La potenza di prelievo a pieno carico va da 55 a 215,6 MW nelle nove combinazioni di taglia e PUE, lo 0,095-0,372% della punta di luglio 2026 [S, C11-griglia; D, F023]. È una potenza massima: con utilizzo inferiore a 1 il prelievo medio è più basso.

**Le richieste.** Le richieste di connessione dei data center erano circa 30 GW a fine 2024 [D, F012] e circa 44 GW a maggio 2025 [D, F002]; 95,38 GW al 21 agosto 2026, cifra che la stampa attribuisce a Terna [O via stampa, F006, F024].[^c11-95gw] In un'audizione presso ARERA Terna indica circa 100 GW di richieste per data center «ad oggi» [D, F105] ⟦DA CONFERMARE: A007⟧. Le richieste non sono prelievi: a fine 2024 era in realizzazione o in esercizio circa il 2,6% della potenza richiesta [S, C2-avanzamento-richieste-2024; D, F012]. La Tabella 11.2 applica quel rapporto e tre frazioni scelte da noi alle tre serie di richieste e confronta la potenza risultante con la punta.[^c11-frazioni-ipotesi]

| Richieste (fonte) | 2,6% (osservato a fine 2024) | 10% (scelta) | 25% (scelta) | 50% (scelta) |
|---|---|---|---|---|
| 30 GW, fine 2024 [D, F012] | 0,78 GW; 1,3% | 3,0 GW; 5,2% | 7,5 GW; 12,9% | 15,0 GW; 25,9% |
| 44 GW, maggio 2025 [D, F002] | 1,14 GW; 2,0% | 4,4 GW; 7,6% | 11,0 GW; 19,0% | 22,0 GW; 38,0% |
| 95,38 GW al 21/8/2026 [O via stampa, F006, F024] | 2,48 GW; 4,3% | 9,54 GW; 16,5% | 23,84 GW; 41,2% | 47,69 GW; 82,3% |

*Tabella 11.2. Potenza richiesta realizzata (GW) e sua quota sulla punta di domanda di luglio 2026 (57,94 GW [D, F023]), per serie di richieste e frazione realizzata [S, C11-frazioni]. Nessun valore centrale; le frazioni dal 10% in su non hanno fonte.*[^c11-frazioni] ⟦DA CONFERMARE: A007⟧

Con il rapporto osservato la potenza vale l'1,3-4,3% della punta; con metà delle richieste realizzate, il 25,9-82,3% [S, C11-frazioni]. La distanza tra le righe e tra le colonne è la misura dell'incertezza: le fonti lette non dicono quale colonna descriva il futuro. Per confronto, Terna indica che ogni 10 GW di data center corrisponderebbero a circa il 20-25% in più del carico nazionale [D, proiezione della fonte, F002], e 10 GW sono circa il 17% della punta di luglio 2026 [S, C15 del capitolo 3; D, F023].

**La concentrazione.** A maggio 2025 la Lombardia raccoglieva circa il 60% della potenza richiesta in Italia [S, C03 del capitolo 3; D, F002]. Il peso sulla rete si gioca quindi soprattutto su nodi lombardi, per i quali le fonti lette non danno capacità disponibile né costi delle opere[^c11-nodi-atti]. Per la rete non esiste una soglia con fonte: le quote sulla punta sono termini di confronto, non limiti.

## 11.5 Acqua e tecnologia di raffreddamento

Il capitolo 4 ha calcolato l'acqua senza il PUE, il capitolo 3 il PUE senza la tecnologia. Qui le due cose sono calcolate insieme, per classe di raffreddamento. Per tre classi su quattro, però, le fonti non danno coppie di PUE e WUE misurate sullo stesso impianto: il PUE è l'intervallo generale del capitolo 3 ⟦DA CONFERMARE: A030⟧. Per l'aria a secco la fonte dà solo un PUE relativo, 1,25-1,40 volte quello dell'evaporativo [D, F129], che applichiamo all'intervallo generale [S, C11-tecnologie]. Solo i due esempi statunitensi [F117] hanno PUE e WUE dalla stessa fonte.

| Tecnologia | PUE | WUE (L/kWh IT) | Energia (GWh/anno) | Acqua consumata (m³/anno) | Portata media di prelievo (l/s) | CO2 per localizzazione (t/anno) |
|---|---|---|---|---|---|---|
| Aria a secco [F129] | 1,375-2,156 | circa 0 | 451,7-708,2 | circa 0 | — | 86.995-141.366 |
| Liquido, torre a circuito chiuso [F128] | 1,10-1,54 | 0,38-2,63 | 361,4-505,9 | 124.830-863.955 | non calcolabile | 69.596-100.976 |
| Ibrido [F129] | 1,10-1,54 | 0,30-1,50 | 361,4-505,9 | 98.550-492.750 | 4,5-39,1 | 69.596-100.976 |
| Evaporativo a torre [F129] | 1,10-1,54 | 1,99-4,00 | 361,4-505,9 | 653.715-1.314.000 | 23,0-59,5 | 69.596-100.976 |
| Esempio: aria con rigetto evaporativo [F117] | 1,75 | 2,5 | 574,9 | 821.250 | — | 110.721-114.745 |
| Esempio: rack a liquido [F117] | 1,04 | 0,22 | 341,6 | 72.270 | — | 65.800-68.191 |

*Tabella 11.3. Caso base (75 MW IT, utilizzo 0,5) per tecnologia di raffreddamento: energia, acqua diretta in sito, portata media annua di prelievo e CO2 con il fattore sull'energia consumata [S, C11-tecnologie; D, F128, F129, F117, F135]. «Da» e «a» combinano gli estremi, non sono coppie misurate.*[^c11-tab-tecnologie] ⟦DA CONFERMARE: A030⟧ ⟦DA CONFERMARE: A035⟧

**Che cosa mostra la tabella.** L'energia cambia poco tra le tre classi a cui è applicato lo stesso intervallo di PUE; con l'aria a secco è più alta del 25-40% a parità di estremi, per il PUE relativo [S, C11-tecnologie; D, F129]. L'acqua cambia molto. Con l'aria a secco il consumo diretto in sito è circa zero in tutte le combinazioni [S, C11-tecnologie; D, F129], ma l'acqua consumata nella produzione dell'elettricità, che qui non è calcolata, cresce con il PUE più alto ⟦DA CONFERMARE: A035⟧.[^c11-secco-indiretta] Il raffreddamento a liquido con scambiatori a secco (dry cooler), che il capitolo 4 indica come via per un consumo contenuto, non ha una riga propria.[^c11-drycooler] L'esempio statunitense a liquido consuma 72.270 m³/anno nel caso base [S, C11-tecnologie; D, F117].

**Sul prelievo e sulla soglia.** Con torre evaporativa, nel caso base, la portata media di prelievo è di 23,0-59,5 l/s, sotto la soglia di grande derivazione di 100 l/s [S, C11-tecnologie; D, F121], e il prelievo annuo vale lo 0,051-0,132% dei prelievi potabili lombardi del 2024 [S, C11-tecnologie; D, F125] ⟦DA CONFERMARE: A032⟧.[^c11-potabili] Il quadro cambia con la taglia e l'utilizzo: nel caso massimo (140 MW IT, utilizzo 1,0) la portata evaporativa va da 86,0 a 222,2 l/s, quella ibrida da 16,7 a 145,8 l/s; nel caso minimo da 9,2 a 23,8 l/s e da 1,8 a 15,6 l/s [S, C11-tecnologie].[^c11-rapporto-consumo] Per la classe a liquido con torre a circuito chiuso le fonti non danno un rapporto tra consumo e prelievo, quindi la portata non si calcola.

![Figura 11.2. Portata media annua di prelievo del sito ipotetico (l/s) con torre evaporativa o raffreddamento ibrido, nei casi minimo, base e massimo (carico IT e utilizzo), rispetto alla soglia di grande derivazione di 100 l/s; portate [S] C11-tecnologie, su [D] F129; soglia [D] F121](../grafici/cap11_portata.png)[^c11-fig112] ⟦DA CONFERMARE: A030⟧ ⟦DA CONFERMARE: A033⟧

**Il contesto.** A Milano tutta l'acqua captata dall'acquedotto viene dalla falda [D, F118]; al 19 ottobre 2026 i grandi laghi prealpini regolati erano tra l'11% e il 52% del riempimento [D, F120].[^c11-laghi] Secondo la stampa le modifiche regionali del 30 novembre 2026 pongono limiti all'acqua di raffreddamento, con eccezioni [D via stampa, F021]; secondo un'altra testata prevederebbero il raffreddamento a circuito chiuso [D via stampa, F104] ⟦DA CONFERMARE: A005⟧. Dei fabbisogni idrici dichiarati dai progetti lombardi sono stati trovati solo quelli di tre progetti Microsoft, tra 14.720 e 46.084 m³ l'anno per la climatizzazione secondo i proponenti (cap. 4 §4.4) [O, F142, F258, F259] ⟦DA CONFERMARE: A031⟧.

## 11.6 Emissioni

**Per localizzazione.** Con il fattore medio sull'energia consumata, il sito emette 27.838,4-376.975,7 t CO2/anno nelle 27 combinazioni, lo 0,049-0,668% della CO2 dell'elettricità italiana 2024 [S, C11-griglia; D, F135]; il caso base vale 82.250-85.239 t, circa lo 0,15% [S, C6-localizzazione, C6-quote]. Rispetto ai gas serra lombardi del 2023 l'intervallo vale lo 0,046-0,623% [S, C11-griglia; D, F145].[^c11-co2eq] Nel 2024 il 49,9% della produzione elettrica italiana era rinnovabile [D, F135]. Il fattore è medio, non marginale: non dice quale centrale produce l'energia in più.

**Con il metodo di mercato.** Il secondo metodo attribuisce al sito il mix residuo italiano calcolato da AIB [F151] per l'energia non coperta da garanzie d'origine o contratti. Senza coperture il conto è di 60.736-793.613 t CO2/anno, 179.446 t nel caso base; con il 60% dell'energia coperto, come previsto dalle modifiche regionali secondo la stampa [D via stampa, F021] ⟦DA CONFERMARE: A005⟧, è di 24.294-317.445 t, 71.779 t nel caso base [S, C11-mercato; D, F151].[^c11-mercato] Le due attribuzioni rispondono a domande diverse e non si sommano né si sottraggono. Una revisione di studi modellistici trova che i certificati con abbinamento annuale non producono riduzioni significative delle emissioni di sistema [D, F149].[^c11-f149]

**L'insieme.** Le previsioni 2030, a fattore 2024-2025 invariato, darebbero 1,93-2,00 Mt di CO2 per 10 TWh, 2,12-2,20 Mt per 11 TWh, 2,70-2,79 Mt per 14 TWh e 3,85-3,99 Mt per 20 TWh [S, C11-siti-equivalenti]; le 11 TWh di Terna valgono il 3,8-3,9% della CO2 dell'elettricità italiana 2024 [S, C6-Terna-2030]: sono ordini di grandezza.[^c11-quote-previsioni] La Lombardia deve ancora ridurre circa 11,9 Mt CO2eq per l'obiettivo regionale al 2030 [S, C6-PREAC; D, F145].

**Tecnologia.** Nel caso base, per la CO2 la tecnologia conta solo attraverso il PUE: 69.596-100.976 t per le tre classi con l'intervallo generale, 86.995-141.366 t per l'aria a secco [S, C11-tecnologie]. Le emissioni dei gruppi elettrogeni di emergenza non sono incluse ⟦DA CONFERMARE: A039⟧.

## 11.7 Suolo ed economia, in breve

**Suolo.** Per il suolo nessuno scenario è possibile. I data center valgono almeno lo 0,44% del consumo lordo di suolo nazionale del 2024 [S, C5-dc-su-consumo-nazionale; D, F175], un limite inferiore di una quota non nota. L'associazione di settore IDA dichiara l'80% delle superfici su aree già urbanizzate o dismesse [O, F194]; almeno due casi lombardi, Arcene e il campus K2, sono su suolo agricolo [D via stampa, F188; D, F047, F171], e secondo CIA Lombardia anche in area dismessa servono linee e cabine [O via stampa, F192]. L'unico rapporto disponibile, circa 1.931 m² di lotto per MW elettrico dichiarato a Settimo Milanese, è un caso singolo con una terza grandezza di potenza, non convertibile in carico IT o in prelievo [S, C5-F182-lotto-per-MWe] ⟦DA CONFERMARE: A056⟧.[^c11-suolo]

**Economia.** Nessuno scenario economico sul sito ipotetico è possibile. Le sole cifre per MW riguardano casi con definizioni diverse: 13,3-17,7 mln EUR/MW per il campus K2, con MW non definiti, e 7,1-14 mln EUR/MW IT ricavati da una previsione BCG [S, C7-K2-costo-MW, C7-BCG-capex-MW]. Per K2 il proponente dichiara cifre che danno 8.000 ULA-anno di cantiere e 0,5-0,67 addetti diretti per MW in esercizio, circa 26,5 mln EUR di investimento per addetto diretto [S, C7-K2-cantiere-ULA, C7-K2-diretti-MW, C7-K2-capitale-per-addetto; O, F025, F169].[^c11-economia] Negli Stati Uniti uno studio causale trova effetti positivi sull'occupazione delle contee [D, F158]; in Virginia la commissione di audit legislativo stima che lo Stato recuperi 0,48 USD per ogni dollaro di esenzione fiscale [D, F164]. Nessuna di queste cifre si trasferisce al sito ipotetico.

## 11.8 Analisi di sensibilità

L'analisi «un parametro alla volta» fa variare ciascun parametro tra il minimo e il massimo, tenendo gli altri al caso base, e misura di quanto cambia il risultato (Tabella 11.4).

| Grandezza | Parametro | Minimo sul caso base | Massimo sul caso base | Rapporto massimo/minimo |
|---|---|---|---|---|
| Energia, CO2, acqua | Utilizzo (0,3-1,0) | −40,0% | +100,0% | 3,33 |
| Energia, CO2, acqua | Carico IT (50-140 MW) | −33,3% | +86,7% | 2,8 |
| Energia, CO2 | PUE (1,10-1,54) | −15,4% | +18,5% | 1,4 |
| Energia, CO2, acqua | Potenza letta come prelievo | −23,1% | — | 1,3 (due letture) |
| CO2 | Fattore 2024 o 2025 preliminare | — | — | 1,04 |
| Acqua | WUE tra le classi che consumano acqua | — | — | 13,33 |
| Acqua | WUE dentro la classe liquido con torre | — | — | 6,92 |
| Acqua | WUE dentro la classe ibrido | — | — | 5,0 |
| Acqua | WUE dentro la classe evaporativo | — | — | 2,01 |

*Tabella 11.4. Sensibilità di energia, CO2 per localizzazione e acqua diretta a un parametro alla volta, in percentuale del caso base e come rapporto tra estremi [S, C11-sensibilita]. Per il WUE e il fattore di emissione non c'è un valore base.*[^c11-tab-sensibilita] ⟦DA CONFERMARE: A030⟧

Con gli intervalli scelti, utilizzo (rapporto 3,33) e taglia (2,8) spostano energia, CO2 e acqua più del PUE (1,4) e del fattore di emissione (1,04); per l'acqua la tecnologia di raffreddamento pesa più di tutto, con un rapporto di 13,33 tra le classi che consumano acqua, e l'aria a secco esclusa perché vicina a zero [S, C11-sensibilita].

![Figura 11.3. Variazione del consumo elettrico annuo del sito ipotetico (% sul caso base: 75 MW IT, utilizzo 0,5, PUE 1,30) facendo variare un parametro alla volta; vale anche per la CO2 per localizzazione; [S] C11-sensibilita](../grafici/cap11_sensibilita.png)[^c11-fig113] ⟦DA CONFERMARE: A030⟧

**Nota di metodo.** Il modello è moltiplicativo: energia, acqua e CO2 sono prodotti di fattori, e ogni fattore entra con esponente 1. Un aumento del 10% di un fattore qualsiasi aumenta il risultato del 10%. Ne segue che l'ordine dei fattori nella Tabella 11.4 non dice quale parametro sia fisicamente più «importante»: riflette soltanto l'ampiezza degli intervalli scelti per ciascuno. L'utilizzo è in cima perché il suo intervallo (0,3-1,0) è ampio, e lo è perché non esiste una misura italiana che lo restringa;[^c11-utilizzo] il PUE è più in basso perché le fonti lo delimitano meglio. Con intervalli diversi l'ordine cambierebbe. L'analisi dice quindi dove l'incertezza delle fonti pesa di più sul risultato, non quale leva conti di più nella realtà.

**Che cosa non dice.** Non dà probabilità: la mediana della griglia descrive la griglia, non il caso più probabile [S, C11-griglia]. Non copre i parametri che non hanno un intervallo con fonte: capacità dei nodi di rete, fattore marginale, acqua indiretta. Tratta i parametri come indipendenti: un modello in cui PUE e WUE si muovono insieme con la tecnologia richiederebbe coppie misurate che le fonti non danno ⟦DA CONFERMARE: A030⟧. Non si è fatta una simulazione con distribuzioni casuali, perché le fonti non danno distribuzioni.

## 11.9 Analisi delle soglie

L'analisi delle soglie rovescia la domanda: invece di chiedere quale risultato dà una combinazione, chiede quali combinazioni superano un riferimento. Solo per l'acqua esiste una soglia con fonte, la portata di 100 l/s che, per gli usi diversi da quello irriguo e idroelettrico, separa le grandi derivazioni, di competenza regionale, dalle piccole [D, F121]. Per energia, CO2 e rete non c'è una soglia con fonte: le quote del § 11.3-11.6 sono termini di confronto, non limiti.

La Tabella 11.5 riporta, per taglia e tecnologia, l'utilizzo al quale la portata media annua di prelievo raggiunge 100 l/s.

| Tecnologia | Carico IT | Utilizzo di soglia, prelievo alto | Utilizzo di soglia, prelievo basso | Combinazioni sopra soglia | Utilizzo di soglia, prelievo alto, potenza letta come prelievo |
|---|---|---|---|---|---|
| Evaporativo a torre | 50 MW | 1,26 | 3,26 | 0 su 12 | 1,64 |
| Evaporativo a torre | 75 MW | 0,84 | 2,17 | 1 su 12 | 1,09 |
| Evaporativo a torre | 140 MW | 0,45 | 1,16 | 4 su 12 | 0,59 |
| Ibrido | 50 MW | 1,92 | 16,8 | 0 su 12 | 2,5 |
| Ibrido | 75 MW | 1,28 | 11,2 | 0 su 12 | 1,66 |
| Ibrido | 140 MW | 0,69 | 6,0 | 1 su 12 | 0,89 |

*Tabella 11.5. Utilizzo al quale la portata media annua di prelievo raggiunge la soglia di 100 l/s [D, F121], «prelievo alto» combina il WUE massimo della classe con il rapporto consumo/prelievo minimo, «prelievo basso» il WUE minimo con il rapporto massimo [D, F129]. Un valore sopra 1 indica che la soglia non è raggiungibile. Le combinazioni sono 12 per riga (tre utilizzi, due WUE, due rapporti) [S, C11-soglie].*[^c11-soglia] ⟦DA CONFERMARE: A033⟧

Per il sito piccolo la risposta non dipende dalle ipotesi; per quello grande sì. Con il sito da 50 MW IT nessuna combinazione evaporativa o ibrida raggiunge la soglia. Con 140 MW IT e torre evaporativa la soglia si raggiunge da un utilizzo di 0,45 nell'ipotesi di prelievo alto, e 4 combinazioni su 12 la superano; con l'ibrido a 140 MW IT servono un utilizzo di 0,69 e l'ipotesi di prelievo alto [S, C11-soglie]. Se la taglia si legge come prelievo e non come carico IT, gli utilizzi di soglia salgono: a 140 MW con torre evaporativa da 0,45 a 0,59, con l'ibrido da 0,69 a 0,89 [S, C11-soglie]. La soglia dice quale ente rilascia la concessione, non se il prelievo sia sostenibile per il corpo idrico: questo dipende dal punto di presa e dallo stato della falda, che le fonti lette non descrivono per un sito specifico ⟦DA CONFERMARE: A033⟧.

## 11.10 Le tesi a confronto

Per ogni grandezza si presentano due letture opposte, ciascuna nella sua formulazione più solida, poi le condizioni sotto cui ciascuna regge. Le letture «gestibile» e «di rischio» sono ricostruzioni nostre a partire dalle posizioni attribuite agli attori; non sono posizioni di un singolo attore.[^c11-letture]

**Energia.** *Lettura «gestibile».* Un sito, anche della taglia massima, vale lo 0,229-2,992% del consumo regionale nelle 27 combinazioni [S, C11-griglia; D, F223]. Il risultato dipende soprattutto da quanto il sito lavora, e l'utilizzo si potrebbe misurare e rendere pubblico (oggi in Italia non lo è, § 11.11). Il gestore della rete, Terna, giudica «non realistici» i totali richiesti [O, F002]; l'associazione dei gestori di data center, IDA, parla di «connessioni fantasma» [O via stampa, F007]. *Lettura «di rischio».* Il denominatore giusto non è il singolo sito ma l'insieme: le previsioni al 2030 corrispondono a 23,4-46,8 siti come il caso base, e ne basterebbero 5,3-10,6 se fossero tutti della taglia massima e lavorassero sempre a pieno carico con il PUE più alto [S, C11-siti-equivalenti]. Un comitato, citato dalla stampa, afferma che i 30 data center lombardi in valutazione ambientale consumerebbero il 10% del «fabbisogno energetico» italiano [O via stampa, F016].[^c11-comitato] *Condizioni.* La prima lettura regge per il singolo sito con taglia e utilizzo bassi o intermedi, e se i siti realizzati sono pochi; la seconda acquista forza quando si guarda all'insieme, tanto più con molti siti di taglia alta e utilizzo vicino al limite fisico. Le due letture non si escludono: misurano grandezze diverse sugli stessi numeri.

**Rete.** *Lettura «gestibile».* Il sito preleva a pieno carico lo 0,095-0,372% della punta [S, C11-griglia; D, F023]; con il rapporto osservato a fine 2024 le richieste realizzate valgono l'1,3-4,3% della punta [S, C11-frazioni]. Terna osserva, secondo la stampa, che i data center non prelevano subito tutta la potenza richiesta [O via stampa, F007]; IDA propone di offrire flessibilità della domanda e accumuli [O, F009]. *Lettura «di rischio».* Il peso è concentrato in Lombardia; con metà delle richieste realizzate la potenza varrebbe il 25,9-82,3% della punta [S, C11-frazioni]. I comitati chiedono chi paghi le opere di rete [O via stampa, F011] e, con la rete «Stop Data Center», una sospensione fino a un piano nazionale [O via stampa, F016]. *Condizioni.* La prima regge se la frazione realizzata resta vicina a quella osservata, i prelievi crescono gradualmente e la flessibilità è verificabile; la seconda se si realizza una quota ampia delle richieste sugli stessi nodi e prima delle opere di rete.

**Acqua.** *Lettura «gestibile».* Il consumo dipende dalla tecnologia più che dalla presenza del data center: con aria a secco è circa zero, con l'esempio a liquido 72.270 m³/anno nel caso base [S, C11-tecnologie; D, F129, F117]; anche con torre evaporativa il caso base resta sotto la soglia di 100 l/s, e il sito da 50 MW IT non la raggiunge in nessuna combinazione [S, C11-tecnologie, C11-soglie]. *Lettura «di rischio».* Il WUE evaporativo è di 1,99-4,00 L/kWh IT [D, F129] e, con gli intervalli scelti, la tecnologia sposta l'acqua di un fattore 13,33 tra le classi che consumano acqua [S, C11-sensibilita]; con 140 MW IT e torre evaporativa la soglia si supera da un utilizzo di 0,45 [S, C11-soglie]; tutta l'acqua dell'acquedotto di Milano viene dalla falda [D, F118]. Residenti e associazioni contestano il consumo d'acqua di progetti lombardi [O via stampa, F046, F048] ⟦DA CONFERMARE: A011⟧. *Condizioni.* La prima regge con raffreddamento a secco o a basso WUE, oppure con taglia di 50-75 MW IT e utilizzo intermedio; la seconda con torre evaporativa, taglia alta e utilizzo da 0,45 in su, o con ibrido a 140 MW IT e utilizzo da 0,69 in su nell'ipotesi di prelievo alto [S, C11-soglie].

**Emissioni.** *Lettura «gestibile».* Per localizzazione il caso base vale circa lo 0,15% della CO2 elettrica italiana [S, C6-quote; D, F135], la produzione è per metà rinnovabile [D, F135], e il requisito regionale del 60% riduce il conto di mercato a 71.779 t nel caso base [S, C11-mercato]. *Lettura «di rischio».* Le 11 TWh previste da Terna darebbero il 3,8-3,9% della CO2 elettrica 2024 [S, C6-Terna-2030]; senza coperture il conto di mercato è di 60.736-793.613 t [S, C11-mercato]; i certificati con abbinamento annuale, secondo una revisione di studi modellistici, non producono riduzioni significative [D, F149]. *Condizioni.* La prima regge per il singolo sito e se il fattore medio scende; la seconda per l'insieme dei siti e se il nuovo carico assorbe produzione rinnovabile che avrebbe sostituito fonti fossili, effetto che il fattore medio non misura.

**Suolo ed economia.** Qui le letture opposte non si possono mettere alla prova sugli scenari: mancano superfici per MW con definizioni omogenee ⟦DA CONFERMARE: A056⟧ e cifre economiche che non vengano dal proponente ⟦DA CONFERMARE: A051⟧. Le posizioni restano quelle esposte nei capitoli 5 e 7.

La Tabella 11.6 riassume le condizioni. Non contiene un verdetto: indica quali ipotesi rendono vera ciascuna lettura, e quindi quali dati servirebbero per scegliere.

| Grandezza | Regge la lettura «gestibile» se… | Regge la lettura «di rischio» se… | Dato che deciderebbe |
|---|---|---|---|
| Energia | taglia 50-75 MW IT e utilizzo 0,3-0,5; pochi siti | molti siti di taglia alta con utilizzo vicino a 1 | utilizzo misurato; numero di siti realizzati |
| Rete | frazione realizzata vicina al 2,6% osservato; prelievi graduali; flessibilità verificata | frazione ampia delle richieste sugli stessi nodi lombardi, prima delle opere | capacità dei nodi; conversione delle richieste in prelievi |
| Acqua | aria a secco o WUE basso; oppure 50-75 MW IT con utilizzo intermedio | torre evaporativa a 140 MW IT con utilizzo da 0,45 | tecnologia dichiarata; punto di presa; regole sulla portata |
| Emissioni | sito singolo; fattore medio che scende | insieme dei siti; nuovo carico che sposta produzione rinnovabile | fattore marginale italiano; addizionalità dei contratti |
| Suolo, economia | non verificabile sugli scenari | non verificabile sugli scenari | superfici per MW omogenee; addetti e spesa locale non dichiarati dal proponente |

*Tabella 11.6. Condizioni sotto cui reggono le due letture, per grandezza; sintesi dei § 11.3-11.9 [S, C11-griglia, C11-frazioni, C11-tecnologie, C11-soglie, C11-sensibilita].*

## 11.11 Che cosa non si può quantificare

Con le fonti lette le dimensioni seguenti non hanno un calcolo, e il capitolo non ne propone uno. Per ciascuna si indica il motivo.

- **Effetto su prezzi dell'elettricità e costi di rete.** Nelle fonti lette non c'è un'analisi del mercato italiano che lo misuri; c'è solo la posizione dell'associazione di settore sull'invarianza del prezzo unico nazionale [O, F009].
- **Capacità dei nodi e flessibilità della domanda.** I dati per nodo non sono pubblicati nelle fonti lette, e gli atti del regolatore sulla flessibilità non sono stati trovati.
- **Emissioni marginali del nuovo carico.** L'unico fattore marginale trovato per l'Italia è zonale, su dati del mercato del giorno prima di un solo anno e letto in un manoscritto: non è aggiornato né di lungo periodo [F218].
- **Acqua indiretta.** Manca l'intensità idrica del mix elettrico italiano; quella trovata misura un'altra grandezza ⟦DA CONFERMARE: A035⟧.
- **Superficie per MW.** I casi hanno definizioni non omogenee di superficie e di potenza ⟦DA CONFERMARE: A056⟧.
- **Occupazione per MW e contenuto locale della spesa.** Le cifre vengono solo dai proponenti e manca una ripartizione dei costi ⟦DA CONFERMARE: A047⟧ ⟦DA CONFERMARE: A051⟧.
- **Gettito locale.** Nessuna fonte letta dà rendita catastale o gettito di un data center ⟦DA CONFERMARE: A048⟧, e mancano i bilanci dei Comuni come denominatore; occupati, PIL e investimenti lombardi sono nel capitolo 7 [F247, F248, F249].
- **Calore recuperabile.** Ci sono solo previsioni dei progetti, nessuna misura.
- **CO2 e ossidi di azoto dei gruppi elettrogeni di emergenza.** Le ore di funzionamento sono dichiarate dai proponenti e manca un parametro di conversione con fonte ⟦DA CONFERMARE: A039⟧.
- **Rumore e calore locale.** Esiste un solo caso acustico e nessuna misura dell'aria sul calore disperso in clima temperato; c'è una stima mondiale sulla temperatura di superficie, in un preprint [O, F242].
- **Utilizzo reale dei data center italiani.** La statistica ufficiale irlandese misura i consumi ma non la potenza installata, quindi non dà un utilizzo [F213]; per l'Italia nessuna misura è stata trovata.
- **Quota delle richieste che diventerà prelievo.** L'unico dato è un rapporto a una data; le frazioni più alte sono scelte da noi.

[^c11-casi-limite]: Il caso minimo unisce taglia, utilizzo e PUE minimi, il massimo i tre valori massimi; sono casi limite, non il «migliore» e il «peggiore» atteso.
[^c11-ipotetico]: Le taglie vengono dalle richieste di connessione: la classe più frequente a maggio 2025 è 50-100 MW (42% delle richieste) [D, F002], la taglia media a fine 2024 circa 140 MW [D, F012]. Le richieste sono potenze di prelievo, non carichi IT: leggerle come carico IT sovrastima il carico di circa un fattore pari al PUE (§ 11.3).
[^c11-tab-parametri]: Il PUE di 1,10 è quello degli impianti hyperscale riportato da una fonte secondaria [F010]; 1,54 è la media globale 2025 autodichiarata da 681 rispondenti a un'indagine [F005]; il valore base di 1,30 è una scelta di scenario. Il WUE del liquido con torre viene da un modello di simulazione su 57 città, senza clima padano [F128]; i WUE di F129 sono una tabella sintetica di fonti diverse, prevalentemente statunitensi. Lo 0,6 di controllo viene da un articolo senza autore né data, non verificato su fonti primarie [F090]. Il fabbisogno 2024 è riportato da un'associazione di settore [F009]; Terna dà 312 TWh [F003].
[^c11-lombardia]: Il dato di 63.123,9 GWh è del 2023 [F223] (conferma F147); il numeratore usa parametri del 2024-2026: anni diversi. Consumi per categoria, senza perdite di rete: non sono confrontabili con il fabbisogno nazionale di 311,9 TWh usato nella stessa tabella.
[^c11-punta]: La punta di 57,94 GW è quella del 15 luglio 2026, ore 16-17 [F023]; il rapporto mensile non la definisce punta annuale.
[^c11-mediana]: La mediana dipende da quali valori si sono messi nella griglia (tre per parametro): descrive la griglia, non il caso più probabile. La griglia usa l'intervallo di PUE del capitolo 3; gli esempi statunitensi di F117 ne sono fuori e danno 136,7 GWh/anno (rack a liquido, PUE 1,04, taglia e utilizzo minimi) e 2.146,2 GWh/anno (aria con rigetto evaporativo, PUE 1,75, taglia e utilizzo massimi) [S, C11-tecnologie]: gli estremi della griglia non sono quindi gli estremi assoluti del capitolo.
[^c11-qualenergia]: Lo 0,6 è citato in un articolo senza autore né data [O, F090]. Il valore per la taglia minima (341,6 GWh) coincide con quello dell'esempio statunitense «rack a liquido» nel caso base della Tabella 11.3 [F117]: è una coincidenza aritmetica tra due combinazioni diverse, perché il prodotto carico IT × utilizzo × PUE è lo stesso (50 × 0,6 × 1,30 = 75 × 0,5 × 1,04 = 39 MW medi).
[^c11-previsioni]: Le previsioni di BCG e QualEnergia sono [O], quella di Terna è una proiezione del gestore; tutte sono a valore singolo e con perimetri diversi; la previsione BCG è letta nel rapporto completo [F232]; l'articolo di QualEnergia è senza autore né data [F090]. Il «caso base» per i siti equivalenti ha PUE 1,30, il minimo e il massimo sono quelli della griglia.
[^c11-95gw]: La cifra di 95,38 GW è riferita dalla stampa a Terna con dati al 21/8/2026 [F006, F024]; la cifra esatta non ha fonte primaria, ma Terna indica circa 100 GW in audizione presso ARERA [D, F105].
[^c11-frazioni]: Il 2,6% è il rapporto tra potenza in realizzazione o in esercizio e potenza richiesta alla fine del 2024, su 30 GW [F012]; qui è applicato per confronto anche alle altre serie, che sono di date diverse. Non è un tasso di conversione. Il risultato è potenza richiesta realizzata, non prelievo alla punta: un sito connesso non preleva tutta la sua potenza nell'ora di punta.
[^c11-tab-tecnologie]: In ogni riga «da» combina PUE e WUE bassi, «a» quelli alti; nella colonna CO2 «da» e «a» combinano anche il fattore 2024 (192,6 gCO2/kWh) e il 2025 preliminare (199,6) [F135]. Per l'aria a secco il PUE è l'intervallo generale (1,10-1,54) moltiplicato per il PUE relativo all'evaporativo di F129 (1,25 per l'estremo basso, 1,40 per l'alto): il valore alto, 2,156, è un caso limite costruito combinando gli estremi; F129 è una sintesi di fonti prevalentemente statunitensi. La portata è la media annua; il WUE varia con le stagioni, anche tra 1,3 e 2,5 L/kWh nello stesso impianto [D, F129].
[^c11-secco-indiretta]: La fonte segnala che con il raffreddamento a secco l'acqua indiretta aumenta, senza quantificarla per tipo di raffreddamento [F129].
[^c11-drycooler]: Lo studio di simulazione che descrive il liquido con dry cooler [F128] dà un consumo in sito circa nullo, ma il suo PUE riguarda il solo raffreddamento e non è confrontabile con il PUE di sito: per questo la classe non ha una riga. L'esempio a liquido di F117 è l'unico sostituto.
[^c11-potabili]: Il prelievo del sito e i prelievi per uso potabile [F125] non sono grandezze omogenee: il secondo comprende il solo uso potabile, e le definizioni di prelievo delle due fonti non coincidono (definizioni operative di F117 e F115; norma non consultata). Il confronto dà solo un ordine di grandezza.
[^c11-rapporto-consumo]: Il rapporto tra consumo e prelievo è preso costante agli estremi indicati dalla fonte (40-70% per l'ibrido, 70-90% per l'evaporativo) [F129]; la fonte avverte che nella realtà varia. In ogni intervallo di portata il valore basso combina il WUE minimo con il rapporto massimo, quello alto il WUE massimo con il rapporto minimo: WUE e rapporto variano insieme, come nelle ipotesi di «prelievo basso» e «prelievo alto» della Tabella 11.5 (legenda in `dati/LEGGIMI_cap11.md`).
[^c11-laghi]: Il dato sui laghi è un aggiornamento settimanale dell'Autorità di bacino [F120] e descrive una data, non una tendenza; non riguarda la falda milanese.
[^c11-co2eq]: Il numeratore è in CO2, il denominatore lombardo in CO2 equivalente e riferito al 2023: il rapporto è un'approssimazione. Il totale lombardo conta l'elettricità ai consumi, come emissioni indirette, con un fattore non dichiarato [F145].
[^c11-mercato]: Il conto di mercato usa il mix residuo italiano 2025 (420,2 gCO2/kWh) [F151] e i tre casi della griglia: il caso base ha il PUE 1,30, il minimo e il massimo uniscono taglia, utilizzo e PUE estremi (1,10 e 1,54). La Tabella 11.3, invece, per il caso base usa per tre classi l'intervallo 1,10-1,54 e non il valore 1,30: le due basi non coincidono, e il caso base di mercato non va confrontato con le righe della tabella. Il requisito del 60% viene da un articolo; il testo di legge non è stato letto [F021]. Le due attribuzioni (localizzazione e mercato) non si sottraggono.
[^c11-quote-previsioni]: Il fattore di emissione al 2030 sarà diverso da quello 2024-2025 e nessuna fonte letta lo stima. La quota sulla CO2 elettrica 2024 è riportata solo per le 11 TWh di Terna, perché è il rapporto già calcolato e commentato nel capitolo 6 [S, C6-Terna-2030]. Per le previsioni di BCG (10-20 TWh) [O, F079] e di QualEnergia (14 TWh) [O, F090] non si calcola: hanno perimetri diversi e non dichiarati per intero (BCG letta solo nel comunicato, QualEnergia senza autore né data), e ogni quota metterebbe a confronto un consumo previsto al 2030 con le emissioni elettriche del 2024. Lo stesso limite vale per la quota di Terna, che è solo un ordine di grandezza.
[^c11-f149]: È un risultato di modelli, non una misura. Il risultato della revisione dipende dalla politica modellata; la stessa revisione trova riduzioni significative per contratti con impianti nuovi e locali abbinati su base oraria [F149]. Nessuna fonte letta riguarda le garanzie d'origine italiane.
[^c11-suolo]: Lo 0,44% è un limite inferiore: il numeratore comprende solo gli interventi più significativi [F175]. Il rapporto di Settimo Milanese viene da un documento del proponente con incongruenze interne; la superficie è di lotto, non coperta né impermeabilizzata, e i MW sono descritti come energia acquistata [F182].
[^c11-economia]: Le cifre su addetti e investimenti di K2 sono del proponente; la potenza è indicata come 400 MW in un comunicato [F025] e 300 MW in un altro [F169], senza definizione; il costo per MW di BCG si basa su un'ipotesi nostra sulla parte di investimento associata alla differenza tra scenari, coerente con i 5-7 mld di capex per 0,5-0,7 GW indicati nel rapporto [F232]. Valute e perimetri sono diversi.
[^c11-tab-sensibilita]: Per l'utilizzo e la taglia la sensibilità è identica per energia, CO2 e acqua perché il modello è moltiplicativo; il PUE non agisce sull'acqua, perché il WUE è riferito all'energia IT. La riga «potenza letta come prelievo» confronta due definizioni, non due estremi di un intervallo.
[^c11-utilizzo]: L'utilizzo di 0,5 coincide con un'ipotesi del Lawrence Berkeley National Laboratory per i data center statunitensi [F019], non con una misura; il denominatore di quell'ipotesi non è definito nel rapporto. La ricerca di un utilizzo misurato non ha dato risultati (§ 11.11).
[^c11-soglia]: Le due ipotesi variano insieme WUE e rapporto consumo/prelievo, quindi non isolano l'effetto di ciascuno; i valori usati sono nelle colonne di `dati/cap11_soglie.csv`, descritte in `dati/LEGGIMI_cap11.md`. L'ultima colonna legge la taglia come potenza di prelievo, cioè con un carico IT pari alla taglia divisa per il PUE base 1,30. Non è verificato se la soglia si applichi alla portata media o a quella massima; la portata media annua è inferiore alla punta. Il calcolo presuppone che tutta l'acqua venga da una sola derivazione e non dall'acquedotto. La classe a liquido con torre non è nella tabella perché manca il rapporto tra consumo e prelievo.
[^c11-letture]: Ogni lettura riunisce argomenti di attori diversi, attribuiti con l'etichetta [O]; nessun attore sostiene necessariamente tutta la lettura così come è ricostruita.
[^c11-comitato]: La cifra è riportata senza un calcolo e non è verificata; «fabbisogno energetico» non coincide con fabbisogno elettrico. Letta come elettrica, equivale a circa 31 TWh l'anno, in media circa 1.040 GWh per sito, circa 2,4 volte il caso base del sito ipotetico (calcoli C10, C12 e C21 del capitolo 3) [S]: è possibile in via aritmetica, non dimostrato. Il numero di 30 siti e il totale non entrano nei nostri scenari ⟦DA CONFERMARE: A011⟧.
[^c11-fig111]: Le previsioni di BCG e QualEnergia sono [O], quella di Terna è una proiezione del gestore; tutte sono a valore singolo, con perimetri diversi; quella di BCG (10 e 20 TWh) è nel rapporto completo [O, F232], l'articolo di QualEnergia è senza autore né data [O, F090]. Il numero di siti non prevede quanti ne saranno costruiti: divide una previsione per il consumo di un sito di quella taglia e di quel regime. I casi minimo e massimo uniscono tutti gli estremi (taglia, utilizzo, PUE).
[^c11-fig112]: Gli estremi di ogni segmento non sono coppie misurate e il segmento non ha un valore centrale. Il calcolo suppone un'unica derivazione, non l'acquedotto; non è verificato se la soglia si applichi alla portata media o a quella massima, e la media annua è inferiore alla punta. La soglia indica quale ente rilascia la concessione, non se il prelievo sia sostenibile. Mancano l'aria a secco (consumo diretto circa zero) e la torre a circuito chiuso (le fonti non danno il rapporto tra consumo e prelievo).
[^c11-fig113]: La lunghezza delle barre dipende dagli intervalli scelti per ciascun parametro e non indica quale parametro conti di più nella realtà. L'ultima riga confronta due definizioni della stessa cifra (carico IT o potenza di prelievo), non gli estremi di un intervallo. Nessuna variazione ha una probabilità.
[^c11-consumo-lombardia]: Consumo per categoria di utilizzazione di Terna, nella tavola riprodotta dall'Annuario statistico della Valle d'Aosta [F223]; conferma la cifra riferita dalla stampa [F147]. Non comprende le perdite di rete e non è la domanda nazionale di 312 TWh [F003]: sullo stesso perimetro l'Italia vale 287.372,0 GWh nel 2023 [F223]. Il dato per Milano non è disponibile.
[^c11-definizioni-acqua]: Si usano le definizioni operative dichiarate in un preprint accademico [F117] e nell'anteprima della norma [F115]: il testo di EN 50600-4-9 e ISO/IEC 30134-9 non è stato consultato perché disponibile solo a pagamento.
[^c11-frazioni-ipotesi]: Le frazioni del 10%, 25% e 50% sono ipotesi senza fonte; l'unico dato osservato è la quota in realizzazione o in esercizio a fine 2024, circa il 2,6% [S, C2-avanzamento-richieste-2024; D, F012]. La griglia non ha valore centrale e non è una previsione; il confronto è con la punta di domanda di luglio 2026 [F023].
[^c11-previsione-terna]: È una previsione del gestore della rete pubblicata nel Piano di sviluppo 2025, con dati a marzo 2025: verificata come previsione, non come misura [F003].
[^c11-nodi-atti]: Dopo tre ricerche non risulta un atto dell'ARERA o del Ministero sulla flessibilità o sulle connessioni specifico per i data center; l'unico atto letto sulla flessibilità del carico è la delibera 12/2026/R/eel, che non li nomina [F107]. Il DL 21/2026 obbliga Terna a pubblicare, e aggiornare ogni tre mesi, la capacità massima addizionale per porzione di rete solo per gli impianti a fonti rinnovabili e di accumulo (art. 7, comma 1) [D, F055], non per i prelievi: un dato per nodo sul lato dei consumi non è pubblicato nelle fonti lette.
