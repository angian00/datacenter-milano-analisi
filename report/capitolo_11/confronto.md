# Capitolo 11. Confronto delle letture opposte (materiale preparatorio, blocco C11.3)

Non è la bozza. Base: `scenari/capitolo_11_calcoli.json`, `dati/cap11_*.csv`, capitoli 3-7. Sito ipotetico unico (convenzione A065): 50-75-140 MW **di carico IT**; la **potenza di prelievo** a pieno carico (carico IT × PUE) è una seconda grandezza, riportata a parte. Le letture «gestibile» e «di rischio» sono **ricostruzioni nostre**; le frasi [O] sono attribuite ad attori schedati. Nessuna combinazione ha una probabilità; l'unica soglia con fonte è 100 l/s [D, F121].

## 1. Energia

**Lettura «gestibile», versione migliore.** Un sito, anche grande, è una frazione piccola del consumo regionale: nelle 27 combinazioni il consumo va da 144,5 a 1.888,7 GWh/anno, lo 0,229-2,992% del consumo elettrico lombardo 2023 [S, C11-griglia; D via stampa, F147] ⟦DA CONFERMARE: A009⟧. Il risultato dipende soprattutto da quanto il sito lavora, che si può osservare e dichiarare: l'utilizzo sposta il consumo di un fattore 3,33, il PUE di 1,4 [S, C11-sensibilita]. Il gestore giudica «non realistici» i totali richiesti [O, Terna, F002]; IDA parla di «connessioni fantasma» [O, F007].

**Lettura «di rischio», versione migliore.** Il denominatore giusto non è il singolo sito ma l'insieme: le previsioni al 2030 corrispondono a 23,4-46,8 siti come il caso base (10-20 TWh [O, BCG, F079]), 25,8 per gli 11 TWh di Terna [O, F003], 32,8 per i 14 TWh di QualEnergia [O, F090] [S, C11-siti-equivalenti]. Se i siti lavorassero all'estremo di calcolo, ne basterebbero 5,3-10,6; se al minimo, ne servirebbero 69,2-138,4 [S, C11-siti-equivalenti].

**Condizioni.** La prima lettura regge se carico e utilizzo restano bassi o intermedi (casi 50-75 MW IT, utilizzo 0,3-0,5) e il numero di siti resta vicino a quello implicito nelle previsioni. La seconda acquista forza con molti siti di taglia alta e utilizzo vicino al limite fisico. Le due non si escludono: misurano grandezze diverse sugli stessi numeri.

**Che cosa i numeri non decidono.** Quale utilizzo avranno i siti: non c'è un utilizzo misurato in Italia, l'intervallo è una scelta [S] ⟦DA CONFERMARE: A030⟧. Quale lettura della potenza sia giusta: leggere i 75 MW come prelievo riduce energia e acqua del 23,1% (da 427,1 a 328,5 GWh nel caso base) [S, C11-lettura-potenza] ⟦DA CONFERMARE: A017⟧. Quante delle previsioni [O] si realizzeranno.

## 2. Peso sulla rete

**Lettura «gestibile», versione migliore.** Il prelievo a pieno carico del sito va da 55 a 215,6 MW, lo 0,095-0,372% della punta di luglio 2026 [S, C11-griglia; D, F023] ⟦DA CONFERMARE: A006⟧. Le richieste non sono prelievi: a fine 2024 era in realizzazione o in esercizio circa il 2,6% della potenza richiesta [S, C2-avanzamento-richieste-2024; F012]; applicato alle tre serie di richieste, quel rapporto dà 0,78-2,48 GW, l'1,3-4,3% della punta [S, C11-frazioni] ⟦DA CONFERMARE: A066⟧. Terna osserva che il prelievo non arriva tutto subito [O, F007]; IDA propone flessibilità e accumuli [O, F009].

**Lettura «di rischio», versione migliore.** Il peso è concentrato: la Lombardia raccoglieva circa il 60% della potenza richiesta a maggio 2025 [S, C03 su F002]. Con frazioni realizzate più alte, scelte da noi, i valori crescono: al 50% delle richieste il prelievo vale il 25,9-82,3% della punta [S, C11-frazioni] ⟦DA CONFERMARE: A066⟧ ⟦DA CONFERMARE: A007⟧. Terna indica che ogni 10 GW di data center corrispondono a circa il 20-25% in più del carico nazionale [O, F002]. I comitati chiedono chi paga le opere di rete [O, F011] e una sospensione fino a un piano nazionale [O, rete «Stop Data Center», F016].

**Condizioni.** La prima regge se la frazione realizzata resta vicina a quella osservata, i prelievi crescono gradualmente e la flessibilità è verificabile. La seconda se si realizza una quota ampia delle richieste concentrate sugli stessi nodi e prima delle opere di rete.

**Che cosa i numeri non decidono.** La capacità dei singoli nodi, i costi di rete e chi li paga, la flessibilità disponibile ⟦DA CONFERMARE: A010⟧. Per la rete non esiste una soglia con fonte: le quote sulla punta sono termini di confronto, non limiti. Le frazioni oltre la prima non hanno fonte.

## 3. Acqua

**Lettura «gestibile», versione migliore.** Il consumo dipende dalla tecnologia più che dalla presenza del data center: con raffreddamento a secco il consumo diretto in sito è circa zero in tutte le combinazioni [S, C11-tecnologie; D, F129]; l'esempio statunitense a liquido (WUE 0,22) dà 72.270 m³/anno nel caso base [S, C11-tecnologie; D, F117]. Anche con torre evaporativa, nel caso base la portata media di prelievo è 23,0-59,5 l/s, sotto la soglia di grande derivazione di 100 l/s [S, C11-tecnologie; D, F121], e il prelievo vale lo 0,051-0,132% dei prelievi potabili lombardi [S, C11-tecnologie; D, F125] ⟦DA CONFERMARE: A032⟧. Con il sito da 50 MW IT nessuna combinazione evaporativa o ibrida supera la soglia [S, C11-soglie]. Le modifiche regionali comprenderebbero il circuito chiuso [D via stampa, F104] ⟦DA CONFERMARE: A005⟧.

**Lettura «di rischio», versione migliore.** Il WUE evaporativo arriva a 2-4 L/kWh IT [D, F129]; tra le classi che consumano acqua il WUE varia di un fattore 13,33 [S, C11-sensibilita]. Con 140 MW IT e torre evaporativa la soglia di 100 l/s si raggiunge già con un utilizzo di 0,45 nell'ipotesi di prelievo alto, e 4 combinazioni su 12 la superano; all'estremo di calcolo la portata va da 86,0 a 222,2 l/s [S, C11-soglie, C11-tecnologie]. A Milano l'acqua potabile viene tutta dalla falda [D, F118]; al 19 ottobre 2026 i grandi laghi prealpini erano tra l'11% e il 52% del riempimento [D, F120]. Residenti e associazioni contestano il consumo d'acqua di progetti lombardi [O via stampa, F046, F048] ⟦DA CONFERMARE: A011⟧.

**Condizioni.** La prima regge con raffreddamento a secco o a basso WUE, oppure con taglia 50-75 MW IT e utilizzo intermedio. La seconda con torre evaporativa, taglia alta e utilizzo da 0,45 in su (o ibrido a 140 MW IT e utilizzo da 0,69 in su, nell'ipotesi di prelievo alto) [S, C11-soglie]. La classe a liquido con torre a circuito chiuso consuma fino a 863.955 m³/anno nel caso base [S, C11-tecnologie] ma non ha un rapporto consumo/prelievo nelle fonti: per essa la soglia non si verifica.

**Che cosa i numeri non decidono.** L'effetto locale sul corpo idrico da cui si preleva; se l'acqua venga da una derivazione o dall'acquedotto; se la soglia valga sulla portata media o massima ⟦DA CONFERMARE: A033⟧; i PUE accoppiati per tecnologia ⟦DA CONFERMARE: A030⟧; l'acqua indiretta ⟦DA CONFERMARE: A035⟧; la definizione di prelievo ⟦DA CONFERMARE: A029⟧; i fabbisogni dichiarati dei progetti lombardi ⟦DA CONFERMARE: A031⟧.

## 4. Emissioni

**Lettura «gestibile», versione migliore.** Per localizzazione il sito emette 27.838,4-376.975,7 t CO2/anno, lo 0,049-0,668% della CO2 dell'elettricità italiana 2024 [S, C11-griglia; D, F135]; il caso base vale circa lo 0,15% [S, C6-quote]. Nel 2024 il 49,9% della produzione era rinnovabile [D, F135]. Con il 60% dell'energia coperto da strumenti contrattuali, il conto di mercato attribuisce all'energia non coperta 71.779 t nel caso base [S, C11-mercato; D, F151; D via stampa, F021] ⟦DA CONFERMARE: A005⟧ ⟦DA CONFERMARE: A040⟧.

**Lettura «di rischio», versione migliore.** Le 11 TWh previste da Terna [O, F003], a fattore costante, darebbero 2,1-2,2 Mt di CO2, il 3,8-3,9% delle emissioni elettriche 2024 [S, C6-Terna-2030]. La Lombardia deve ancora ridurre di circa 11,9 Mt CO2eq per l'obiettivo 2030 [S, C6-PREAC; F145] ⟦DA CONFERMARE: A038⟧. Senza strumenti contrattuali il conto di mercato attribuisce 60.736-793.613 t [S, C11-mercato]. Una revisione di studi modellistici trova che i certificati con abbinamento annuale non producono riduzioni significative [D, risultato di modelli, F149].

**Condizioni.** La prima regge per il singolo sito e se il fattore medio continua a scendere; la seconda per l'aggregato e se il nuovo carico assorbe rinnovabili che avrebbero sostituito fonti fossili. Il fattore 2024 o 2025 sposta il risultato di un fattore 1,04 [S, C11-sensibilita]: meno di taglia e utilizzo.

**Che cosa i numeri non decidono.** L'effetto marginale del nuovo carico ⟦DA CONFERMARE: A044⟧; l'addizionalità dei contratti; le emissioni dei gruppi elettrogeni ⟦DA CONFERMARE: A039⟧. Le due grandezze (localizzazione e mercato) non si sottraggono.

## 5. Suolo (in breve)

**«Gestibile».** I data center valgono almeno lo 0,44% del consumo lordo di suolo nazionale 2024 [S, C5-dc-su-consumo-nazionale; D, F175] ⟦DA CONFERMARE: A055⟧; IDA dichiara l'80% delle superfici su aree già urbanizzate o dismesse [O, F194]. **«Di rischio».** Lo 0,44% è un limite inferiore; almeno due casi lombardi, Arcene e K2, sono su suolo agricolo [D via stampa, F188; D, F047, F171]; anche in area dismessa servono linee e cabine [O, CIA Lombardia, F192]. **Non decidibile:** non c'è una superficie per MW con definizioni omogenee; l'unico rapporto, circa 1.931 m² di lotto per MWe a Settimo Milanese [S, C5-F182-lotto-per-MWe], è un caso e usa una terza grandezza di potenza (MWe), non convertibile in carico IT o prelievo ⟦DA CONFERMARE: A056⟧. Nessuno scenario sul suolo è possibile.

## 6. Economia (in breve)

**«Benefici».** Cantiere di 8.000 ULA-anno per K2 [S, C7-K2-cantiere-ULA; O, F025]; effetti causali positivi negli Stati Uniti [D, F158]. **«Critica».** 0,5-0,67 addetti diretti per MW e circa 26,5 mln EUR per addetto diretto a K2 [S, C7-K2-diretti-MW, C7-K2-capitale-per-addetto; O, F025, F169] ⟦DA CONFERMARE: A050⟧; in Virginia lo Stato recupera 0,48 USD per dollaro di esenzione [D, F164]. **Non decidibile:** costi per MW in valute, perimetri e MW non omogenei (13,3-17,7 mln EUR/MW per K2, 7,1-14 mln EUR/MW IT per BCG) [S, C7-K2-costo-MW, C7-BCG-capex-MW] ⟦DA CONFERMARE: A017⟧; nessuno scenario economico sul sito ipotetico.

## 7. Che cosa dice e non dice l'analisi di sensibilità

**Dice:** con gli intervalli scelti, taglia (fattore 2,8) e utilizzo (3,33) spostano energia, CO2 e acqua più del PUE (1,4) e del fattore di emissione (1,04); per l'acqua la classe di raffreddamento (fattore 13,33 tra le classi che consumano acqua) pesa più di tutto [S, C11-sensibilita].

**Non dice:** il modello è moltiplicativo, ogni parametro ha elasticità 1, quindi l'ordine riflette l'ampiezza degli intervalli scelti, non la fisica. Non dà probabilità: la mediana della griglia (481,8 GWh) descrive la griglia, non il caso più probabile [S, C11-griglia]. Non copre parametri senza intervallo (nodo di rete, fattore marginale, acqua indiretta). Minimi e massimi combinano tutti gli estremi insieme e sono casi limite.

## 8. Dimensioni non quantificabili (piano §2.4)

- Effetto su prezzi e costi di rete: nessuna analisi del mercato italiano.
- Capacità dei nodi e flessibilità: dati non pubblicati (A010).
- Emissioni marginali: nessun fattore marginale italiano utilizzabile (A044).
- Acqua indiretta: manca l'intensità idrica del mix italiano (A035).
- Superficie per MW: definizioni non omogenee tra i casi (A056).
- Occupazione per MW e contenuto locale: cifre solo del proponente, nessuna ripartizione dei costi (A047, A051).
- Gettito IMU: nessuna rendita né gettito per un data center (A048).
- Calore recuperabile: solo previsioni, nessuna misura (A034).
- CO2 e NOx annui dei gruppi elettrogeni: ore dichiarate dai proponenti, densità del gasolio senza fonte (A039).
- Rumore e calore locale: un solo caso acustico, nessuna misura del calore in clima temperato (A058).

## 9. Cautele da mettere in nota nella bozza

1. Il sito è ipotetico, non rappresenta alcun progetto, in particolare non il Cederna.
2. L'utilizzo è una scelta [S]; il 50% coincide con un'ipotesi di LBNL per gli Stati Uniti [F019], non con una misura.
3. Nelle righe per tecnologia «da» e «a» combinano estremi (PUE, WUE, e per la CO2 anche fattore 2024 e 2025): non sono coppie misurate; solo il secco [F129] e gli esempi [F117] hanno PUE e WUE dalla stessa fonte.
4. Gli esempi F117 sono illustrativi statunitensi al 2030; l'esempio ad aria evaporativa ha PUE 1,75, fuori dall'intervallo del capitolo 3.
5. Il consumo lombardo [F147] viene da un quotidiano che cita Terna (A009); la punta [F023] è di luglio, non annuale (A006).
6. Le 95,38 GW [F006] sono riferite dalla stampa a Terna (A007).
7. Le frazioni oltre il 2,6% sono scelte da noi; il 2,6% è un rapporto a una data, non un tasso di conversione; il risultato è potenza richiesta realizzata, non prelievo alla punta (A066).
8. La soglia di 100 l/s: non verificato se valga sulla portata media o massima; il calcolo presuppone una sola derivazione e non l'acquedotto; utilizzo di soglia sopra 1 significa soglia non raggiungibile.
9. Prelievo del sito contro prelievi potabili: grandezze non omogenee (A029, A032).
10. CO2 contro CO2eq lombarda: approssimazione (A038).
11. Localizzazione e mercato: due attribuzioni, mai sottratte (A040).
12. Le previsioni 2030 sono [O] a valore singolo con perimetri diversi; i «siti equivalenti» non sono una previsione di siti.

## 10. Problemi trovati e calcoli mancanti (per il coordinatore)

**Problemi.**
- La classe «a secco» del capitolo 11 è l'aria a secco (PUE 1,25-1,40 [F129]); il liquido con dry cooler [F128], su cui il capitolo 4 fonda la tesi del consumo contenibile, non è rappresentato (i PUE di F128 sono di solo raffreddamento, non usabili). Unico sostituto: l'esempio F117 a liquido.
- `cap11_tecnologie.csv`: `CO2_localizzazione_t_da/a` combina PUE e fattore estremi; l'avvertenza di C11-tecnologie cita solo PUE e WUE.
- `cap11_frazioni.csv`: la colonna `prelievo_GW` è potenza richiesta realizzata, non prelievo; la riga F006 non porta [O] né A006/A007.
- `cap11_sensibilita.csv`: manca la lettura «come prelievo» per l'acqua, che C11-lettura-potenza invece dichiara (-23,1%).
- C11-mercato usa il caso base con PUE 1,30, che non compare in C11-tecnologie (361,4-505,9 GWh): due basi diverse.
- Il massimo della griglia energia (1.888,7 GWh) non è il massimo del capitolo: l'esempio F117 ad aria evaporativa dà 2.146,2 GWh.
- Nomi `siti_equivalenti_caso_min/max`: il caso minimo dà più siti; serve una legenda.
- Arrotondamenti diversi della stessa quota (0,23 in tecnologie, 0,229 in griglia).

**Calcoli mancanti (non fatti).**
- Acqua e soglia di 100 l/s nella lettura «come prelievo».
- Utilizzo di controllo 0,6 [O, F090] previsto nel piano §2.1, assente dagli output.
- CO2 per localizzazione delle previsioni di 10, 14 e 20 TWh (esiste solo 11 TWh, C6-Terna-2030).
- Eventuale griglia delle frazioni sulle richieste lombarde, se l'utente la vuole (A066).

---

## Nota del coordinatore (C11.3, dopo il confronto)

Script corretto dopo la stesura di questo file; la bozza (C11.4) usa i dati aggiornati: aggiunti `C11-controllo-utilizzo` (u = 0,6), acqua e soglie in lettura «prelievo» (`dati/cap11_sensibilita.csv`, colonne `*_lettura_prelievo` di `dati/cap11_soglie.csv`), CO2 delle quattro previsioni 2030, colonna `potenza_richiesta_realizzata_GW` (non «prelievo») con etichetta per F006, avvertenze su CO2 «da/a», dry cooler [F128] ed esempi F117. Restano da dire in nota: il raffreddamento a liquido con dry cooler non ha righe proprie (manca il PUE nella scheda); C11-mercato usa il PUE base 1,30; il massimo della griglia (PUE del capitolo 3) non è il massimo assoluto, perché l'esempio F117 ad aria con rigetto evaporativo lo supera. La griglia sulle richieste lombarde non è stata calcolata (dipende da A066).
