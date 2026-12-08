# Capitolo 2. Perché si costruiscono: domanda di calcolo, cloud, IA, sovranità dei dati

## 2.1 Le domande del capitolo

Le domande del capitolo sono sei: quanto consumano oggi; quanto si usano cloud e intelligenza artificiale (IA); se la crescita del calcolo si traduce in megawatt; che cosa dicono le previsioni e perché divergono; perché si costruisce a Milano; che cosa impongono le norme sulla sovranità dei dati.[^c2-letture] Le risposte in breve sono al §2.9.

## 2.2 Tre grandezze da non confondere

Il capitolo 1 (§1.5) ha distinto le potenze che compaiono nei documenti. Qui ne servono tre, che il libro non mette mai in serie né divide l'una per l'altra:

| Grandezza | Unità | Che cosa misura | Esempio in questo capitolo |
|---|---|---|---|
| Potenza IT installata o prevista (P_IT nel capitolo 1) | MW IT, GW IT | capacità delle apparecchiature informatiche | 609 MW IT in Italia a fine 2025 [D, F091] |
| Energia consumata | TWh/anno | elettricità prelevata in un anno | 11 TWh previsti al 2030 [D, proiezione della fonte, F003][^c2-previsione-terna] |
| Potenza richiesta in connessione (potenza di connessione, P_rete nel capitolo 1) | GW di richieste | domande di allacciamento presentate al gestore della rete | circa 44 GW a maggio 2025 [D, F002] |

La terza grandezza conta domande, non impianti, e molte non arrivano a un contratto (§2.6). Le crescite si confrontano solo a parità di grandezza e di anno base; per questo non riprendiamo il rapporto, circolato sulla stampa, tra richieste di connessione e potenza IT installata [F088]. Energia e rete sono trattate nel capitolo 3.

## 2.3 Quanto consumano oggi

**Mondo.** L'Agenzia internazionale dell'energia (IEA) stima circa 415 TWh nel 2024, circa l'1,5% del consumo elettrico mondiale, con una crescita media del 12% l'anno nel quinquennio precedente [D, F001].

**Stati Uniti.** Il laboratorio pubblico LBNL stima 176 TWh nel 2023, il 4,4% del consumo elettrico nazionale [D, F019], e 192 TWh nel 2024, il 4,7% [D, F063].[^c2-lbnl-edizioni] La quota statunitense è circa tre volte quella mondiale [S, 4,4-4,7% contro 1,5%].

**Italia.** Manca un dato di consumo da fonte primaria.[^c2-consumo-dc] Le stime disponibili non concordano:[^c2-stime-italia] l'associazione di settore IDA indica da 0,5 a «2-3 TWh max» [O, F009]; Boston Consulting Group (BCG) indica circa 4 TWh l'anno, circa l'1,3% della domanda nazionale [O, F079].[^c2-bcg-comunicato] Un rapporto del centro studi I-Com riporta circa 3,91 TWh per il 2024 [D via fonte secondaria, F010] (cap. 3 §3.3).[^c2-icom-perimetro] Rispetto ai 312 TWh di domanda elettrica italiana del 2024 [D, F003], l'intervallo complessivo va da circa lo 0,2% a circa l'1,3% [S, 0,5/312 e 4/312]. La potenza IT installata è invece rilevata: 609 MW IT a fine 2025 secondo l'Osservatorio Data Center del Politecnico di Milano [D, F091].[^c2-polimi-presentazione]

## 2.4 Cloud e IA: che cosa misura l'adozione

| Indicatore (imprese con almeno 10 addetti, 2025) | Unione europea | Italia |
|---|---|---|
| Usano almeno una tecnologia di IA | 20,0% (13,5% nel 2024) [D, F075][^c2-ia-settori] | 16,4% (8,2% nel 2024; 5,0% nel 2023) [D, F084] |
| Usano servizi cloud | 52,7% «a pagamento» [D, F231][^c2-cloud-ue] | 75,6% «a pagamento» [D, F231]; 68,1% «intermedi o avanzati» [D, F084][^c2-cloud-italia] |

La quota di imprese italiane che usano l'IA è raddoppiata in un anno [S, 16,4/8,2], ma è una misura di *adozione*: non dice quanto calcolo ciascuna impresa usa, né dove quel calcolo viene svolto. Un'impresa milanese può usare un servizio erogato da un data center all'estero: l'adozione non misura la domanda di capacità sul territorio italiano [S].

## 2.5 Calcolo ed efficienza: il ponte verso i megawatt manca

Il centro di ricerca Epoch AI stima che il calcolo usato per addestrare i modelli linguistici di frontiera cresca di circa 5 volte l'anno dal 2020 (intervallo al 90%: 4-6 volte), che la capacità di calcolo dei chip per l'IA venduti ogni trimestre cresca di 2,5 volte l'anno, e che l'efficienza energetica delle GPU sia migliorata del 34% l'anno dal 2008 [D, F076].[^c2-epoch]

Non dividiamo la crescita del calcolo per quella dell'efficienza per ricavarne i consumi [S]: le tre serie misurano oggetti diversi (modelli di frontiera, vendite trimestrali, GPU dal 2008) e nessuna misura il parco installato o il suo utilizzo.[^c2-epoch-limite]

Il peso dell'efficienza sulle previsioni è quantificato solo dagli scenari IEA: al 2035 il consumo mondiale va da circa 970 TWh con alta efficienza a oltre 1.700 TWh nello scenario di crescita più rapida (Lift-Off) [D, proiezione della fonte, F001];[^c2-iea-scenari] il più basso (Headwinds) è di circa 700 TWh [D, proiezione della fonte, F001]. Un articolo del 2020 di Masanet e coautori su *Science* sostiene che le stime del passato, che prevedevano raddoppi nel decennio precedente e triplicazioni o quadruplicazioni in quello successivo, hanno sottovalutato l'efficienza cresciuta in parallelo [O, F089].[^c2-masanet] ⟦DA CONFERMARE: A023⟧

## 2.6 Le tesi a confronto: quanto crescerà la domanda

### La tesi di una crescita forte

Versione migliore: la capacità esistente è quasi satura, gli investimenti richiedono anni e il vincolo è la rete, non la domanda; chi non costruisce ora perde quote di mercato a favore di altri paesi.

- **Mondo.** Goldman Sachs prevede che la potenza assorbita dai data center cresca del 50% al 2027 e «fino al» 165% al 2030 rispetto al 2023, a partire da circa 55 GW nel 2023 (esclusi raffreddamento e altri servizi); l'occupazione della capacità passerebbe da circa l'85% nel 2023 a oltre il 95% a fine 2026 [O, F077]. Lo stesso articolo riconosce un rischio di sovraofferta dal 2027 e uno scostamento di 9-13 GW dallo scenario base in caso di rallentamento dell'IA, rispetto a 84 GW previsti al 2027, senza costruire uno scenario negativo completo [O, F077].[^c2-goldman]
- **Italia, BCG.** Da 0,6 GW IT[^c2-bcg-anno] a 1,2 GW IT al 2030 nello scenario tendenziale e a 1,7-1,9 GW IT nello scenario di «pieno potenziale», cioè da 2 a circa 3,2 volte [S]; consumi da circa 4 TWh a 10-20 TWh l'anno [O, F079]. L'argomento è che l'Italia ha una finestra di 12-24 mesi e che serve una regia nazionale (mappa dei nodi di rete, tariffe contro le richieste speculative) [O, F079].
- **Italia, Politecnico di Milano.** Nello scenario «best case» la potenza IT nazionale passa da 609 MW a fine 2025 a 1.483 MW nel 2028, circa 2,4 volte [D, proiezione della fonte, F091; S]. Milano ne avrebbe 1.109 MW IT, il 74,8% [S], coerente con il 75% indicato dalla fonte. La fonte riporta anche valori intermedi (823 e 1.171 MW IT)[^c2-polimi-anni] ⟦DA CONFERMARE: A019⟧. Secondo la stessa fonte, il 30% degli investimenti in programma potrebbe subire ritardi [D, F091].[^c2-polimi-metodo]

BCG cita le proiezioni dell'Osservatorio tra i propri dati di ingresso [F079]: le due previsioni italiane non sono indipendenti [S].[^c2-bcg-polimi]

### La tesi prudente

Versione migliore: le previsioni di domanda si sono già rivelate eccessive in passato, perché sottovalutavano l'efficienza; le code di allacciamento contano più volte gli stessi progetti; e la crescita annunciata urta contro vincoli fisici, dai chip alla rete.

- **Precedenti.** L'argomento di Masanet e coautori (§2.5) [O, F089].
- **Richieste multiple, Stati Uniti.** Secondo l'istituto IEEFA, orientato alla transizione dai combustibili fossili, Georgia Power ha rimosso in 18 mesi 5.445 MW su 12.135 MW di crescita prevista legata ai data center (il 45% [S]), secondo una testimonianza davanti al regolatore; l'amministratore delegato della società elettrica Vistra ha stimato le code di allacciamento forse da 3 a 5 volte superiori alla realtà [O, F078].
- **Vincolo dei chip.** Uno studio di London Economics per un ente di advocacy ambientale (SELC) sostiene che le proiezioni statunitensi richiederebbero oltre il 90% della nuova produzione mondiale di chip 2025-2030 [O, F080].[^c2-lei]
- **Italia.** Terna definisce «non realistico» il totale delle richieste [O, F002]. Un articolo di analisi della testata QualEnergia stima circa 2 GW IT effettivi al 2030 (1,4-2,0 GW) e circa 14 TWh l'anno, e chiama le richieste di connessione in gran parte «rumore» [O, F090];[^c2-qualenergia] per passare da 2 GW IT a 14 TWh con l'utilizzo medio del 60% dichiarato serve un PUE implicito di circa 1,33 [S, 14 / (2 × 8,76 × 0,6)], che l'articolo non indica.[^c2-qualenergia-fonti]

### I dati primari

- **IEA, mondo.** 945 TWh al 2030 nello scenario di base, sotto il 3% del consumo elettrico mondiale, circa 2,3 volte il 2024 [D, proiezione della fonte, F001; S].
- **LBNL, Stati Uniti.** 325-580 TWh nel 2028, tra il 6,7% e il 12,0% del consumo nazionale, cioè da 1,8 a 3,3 volte il 2023 [D, proiezione della fonte, F019; S].
- **Terna, Italia.** 11 TWh di consumo dei data center al 2030, il 3% dei 362 TWh di fabbisogno nazionale previsto [D, proiezione della fonte, F003; S, 11/362 = 3,0%].
- **Terna, richieste di connessione.** Circa 30 GW in alta tensione al 31 dicembre 2024, di cui 0,6 GW in realizzazione e 170 MW in esercizio [D, F012]; circa 42 GW a marzo 2025 [D, F003]; circa 44 GW a maggio 2025, di cui circa 0,8 GW con contratto firmato [D, F002]. In un'audizione presso ARERA Terna indica circa 100 GW di richieste per data center «ad oggi» [D, F105]. Nel 2026 la stampa riporta, attribuendoli a Terna, valori tra 95,4 e 96 GW [O via stampa, F006, F024, F035, F088].[^c2-terna-stampa] ⟦DA CONFERMARE: A007⟧

### Valutazione

**1. La divergenza principale è tra grandezze, non tra previsioni.** In potenza IT, le stime italiane al 2030 stanno tra 1,2 GW (BCG tendenziale) e circa 2 GW (IDA, F009; QualEnergia, F090) [O].[^c2-ida-definizione] In energia, tra 10 e 20 TWh (BCG), con 11 TWh di Terna e circa 14 TWh di QualEnergia al loro interno. Le richieste di connessione sono un'altra grandezza e non sono una previsione: al 31 dicembre 2024 la potenza degli impianti in realizzazione o in esercizio valeva circa il 2,6% della potenza richiesta [S, (0,6 + 0,17) / 30; D, F012], e il gestore stesso considera il totale non realistico [O, F002]. Non confrontiamo quindi le richieste con le previsioni in GW IT o in TWh.

La Figura 2.1 mette sullo stesso asse, in GW IT, la potenza rilevata o di partenza e le previsioni; non comprende le richieste di connessione, che sono un'altra grandezza [S].[^c2-fig21]

![Figura 2.1. Potenza IT in Italia, rilevata o di partenza e prevista al 2028 e al 2030, GW IT; confronto con i 0,609 GW IT di fine 2025; [D], proiezione di fonte [D], [O]; fonti F091, F079, F090.](../grafici/cap2_potenza_it.png)

**2. BCG presenta un'incongruenza interna.** Se 10-20 TWh valgono il 5-10% della domanda nazionale, il denominatore implicito è 200 TWh [S, 10/0,05], mentre Terna prevede 362 TWh al 2030 [D, proiezione della fonte, F003]. Sul denominatore di Terna le stesse cifre darebbero il 2,8-5,5% [S]. Il dato attuale (4 TWh = 1,3%) implica invece circa 308 TWh [S], vicino ai 312 TWh del 2024: il problema riguarda il 2030.[^c2-bcg-denominatore]

**3. Le cause documentate della divergenza sono sei** [S]: grandezze e anni base diversi (GW assorbiti dal 2023 in F077, GW IT da un anno non indicato in F079, TWh dal 2024 in F001: i moltiplicatori al 2030 non vanno confrontati); richieste multiple, documentate per gli Stati Uniti da atti regolatori riportati (F078) e per l'Italia solo da opinioni (F002, F088, F090); l'efficienza, sostenuta da una fonte accademica (F089);[^c2-masanet-sintesi] i vincoli di chip e di rete, invocati da entrambe le tesi (F080, F077); metodi non dichiarati (F079, F091); interessi diversi degli autori: banca d'investimento (F077), consulenza (F079), associazione di settore (F009), advocacy per la transizione energetica e ambientale (F078, F080).

**4. Che cosa le prove non sostengono.** Per l'Italia nessuna delle due tesi estreme ha un dato primario: né che le richieste anticipino la domanda reale, né che la crescita sia in gran parte una bolla. Manca una serie di Terna sulle richieste ritirate o decadute ⟦DA CONFERMARE: A007⟧. Le prove sostengono un'affermazione più limitata: i consumi italiani al 2030 resterebbero, in tutte le stime lette espresse in TWh, tra circa il 2,8% e il 5,5% del fabbisogno nazionale previsto [S, C2-quote-2030-su-Terna; D, proiezione della fonte, F003; O, F079, F090], con un massimo del 10% solo nel calcolo di BCG che abbiamo segnalato come incongruente.

La Figura 2.2 riunisce le stime di consumo, attuali e al 2030, con la quota sul consumo o fabbisogno elettrico nazionale dove disponibile.[^c2-fig22]

![Figura 2.2. Consumo elettrico dei data center in Italia, stime attuali e previsioni al 2030, TWh/anno; denominatori 312 TWh (domanda 2024) e 362 TWh (fabbisogno 2030 previsto da Terna); proiezione di fonte [D], [O], quote [S]; fonti F003, F009, F079, F090.](../grafici/cap2_stime_consumi.png)

## 2.7 Perché Milano

### La tesi favorevole

Versione migliore: un data center si costruisce dove ci sono già clienti, reti e altri data center, perché la vicinanza riduce tempi di trasmissione e costi di collegamento; Milano li ha, e la domanda europea cerca spazio fuori dai mercati saturi.

- **Concentrazione esistente.** Milano ospita 414 MW IT su 609, il 68% della potenza nazionale [D, F091]; un comunicato dello stesso ateneo conta 33 data center attivi nella Città metropolitana su 49 in Lombardia [D via fonte secondaria, F018].[^c2-potenza-nominale]
- **Interconnessione.** Il punto di interscambio MIX contava a fine 2025 oltre 445 reti connesse e un picco di traffico di 3,44 Tb/s, in crescita del 20% in dodici mesi [D, F085].[^c2-mix]
- **Mercato.** Il broker immobiliare CBRE prevede che nel 2028 Milano superi Dublino come quinto mercato europeo della colocation, con 255 MW di nuova offerta tra 2027 e 2028; nei cinque mercati principali (FLAP-D: Francoforte, Londra, Amsterdam, Parigi, Dublino) la capacità sfitta era il 5,8% nel terzo trimestre 2026 [O, F087].[^c2-cbre]
- **Logica di localizzazione.** Uno studio statunitense su dati 2018-2019 indica che la colocation cerca la vicinanza ai clienti (finanza, sanità, bassa latenza), gli operatori hyperscale energia, terreni, dorsali di rete e scala [O, F086].[^c2-studio-usa]
- **Scelta pubblica.** Il Consiglio dei ministri ha dichiarato di preminente interesse strategico nazionale sette programmi per oltre 25 miliardi di euro; cinque hanno sedi in comuni dell'area milanese o lodigiana, uno è in Piemonte e uno in Sardegna [D, F025].

### Le obiezioni

Versione migliore: la concentrazione è un'eredità, non un vantaggio da replicare senza limiti; l'energia in Italia costa più che nei paesi vicini; i nuovi impianti, più grandi, occupano suolo libero.

- **Localizzazione alternativa.** L'associazione di settore IDA propone di localizzare nel Mezzogiorno o dove c'è produzione rinnovabile [O, F009].
- **Costo dell'energia.** BCG riporta un prezzo all'ingrosso italiano di 116 €/MWh tra gennaio e ottobre 2025, contro 61 in Francia e 65 in Spagna [D via fonte secondaria, F079].[^c2-bcg-costo]
- **Suolo.** Ricercatori del Politecnico osservano che gli impianti più grandi si installano su aree ancora verdi [O, F018] (il tema è nel capitolo 5).

### Valutazione

Le fonti sostengono che a Milano ci sono già capacità e interconnessione e che lì si concentra la domanda di connessione: a maggio 2025 l'area di Milano valeva 12,93 GW su circa 44 GW di richieste nazionali (29% [S]) e la Lombardia 26,25 GW (circa 60%) [D, F002].[^c2-perimetro-milano] Per il 2026 la stampa attribuisce alla Lombardia 46 GW [O via stampa, F024] oppure 49 GW [O via stampa, F006].[^c2-terna-lombardia] ⟦DA CONFERMARE: A007⟧

Non sostengono ancora il *perché*. Nessuna fonte letta misura la latenza in millisecondi, i prezzi della zona di mercato Nord, il costo dei terreni, la disponibilità di nodi della rete elettrica o il confronto con i mercati FLAP-D ⟦DA CONFERMARE: A021⟧. Applicare a Milano lo studio statunitense è un'ipotesi nostra [S], non un risultato: la vicinanza ai clienti si adatta alla colocation, meno a campus di centinaia di MW come quello dichiarato a Zibido San Giacomo e Lacchiarella, «fino a circa 400 MW» [D, F025].[^c2-zibido]

## 2.8 Sovranità: che cosa impongono le norme lette

### La tesi «la sovranità richiede capacità sul territorio»

Versione migliore: se i dati pubblici sensibili devono restare sotto giurisdizione italiana o europea, serve capacità sul territorio, gestita da soggetti sottoposti a quella giurisdizione.

- La Strategia Cloud Italia prevede che i dati «strategici» della pubblica amministrazione, la cui compromissione può incidere sulla sicurezza nazionale, vadano su soluzioni private o ibride che consentono la localizzazione in Italia (per i dati «critici» queste soluzioni sono un'alternativa al cloud criptato), e descrive il Polo Strategico Nazionale come infrastruttura «localizzata sul territorio nazionale» [D, F082]. La strategia indica criteri di scelta, non obblighi giuridici. Il regolamento dell'Agenzia per la cybersicurezza nazionale sulle infrastrutture digitali e i servizi cloud della pubblica amministrazione, che è vincolante, chiede che i dati dell'amministrazione siano trattati in infrastrutture «localizzate sul territorio dell'Unione europea», salvo «motivate e documentate ragioni di natura normativa o tecnica»; il requisito è nei livelli minimi richiesti per tutte e tre le classi di dati, ordinari, critici e strategici [D, F235]. La norma letta chiede quindi l'Unione, non l'Italia.[^c2-acn]
- La legge statunitense (CLOUD Act, 18 U.S.C. § 2713) obbliga un fornitore soggetto alla sua giurisdizione a consegnare i dati sotto il suo controllo «regardless of whether [they are] located within or outside of the United States» (ovunque si trovino; traduzione nostra) [D, F093].

### La tesi «la sovranità non coincide con la localizzazione»

Versione migliore: conta chi controlla il fornitore, non dove sta il server; e il diritto europeo vieta di imporre la localizzazione nazionale dei dati non personali, salvo motivi di pubblica sicurezza.

- Il regolamento (UE) 2018/1807 vieta i requisiti nazionali di localizzazione dei dati non personali, salvo motivi di pubblica sicurezza (art. 4) [D, F081].
- Il capo V del GDPR (artt. 44-49) regola le condizioni di trasferimento dei dati personali verso paesi terzi (decisioni di adeguatezza, garanzie adeguate, deroghe); non contiene un obbligo generale di conservarli nell'Unione [D, F092].[^c2-gdpr]
- La proposta di regolamento europeo su cloud e IA (CADA) introduce livelli di garanzia («assurance levels») che i fornitori devono soddisfare per servire il settore pubblico; la scheda finanziaria che la accompagna afferma che la localizzazione ha risolto «only partially» (solo in parte) alcuni requisiti di sovranità, soprattutto nel settore pubblico, e il considerando 64 indica che i dati non vanno confinati nel territorio di un solo Stato membro [D, F094].[^c2-cada]

### Valutazione

Le prove lette sostengono un legame tra sovranità e capacità in Italia solo per una parte dei dati pubblici (strategici e, in parte, critici), e su base di strategia: la norma vincolante letta, il regolamento dell'Agenzia per la cybersicurezza nazionale, chiede infrastrutture nell'Unione europea, non in Italia [D, F235]. Il diritto europeo letto va contro la localizzazione nazionale dei dati non personali (F081) e la proposta CADA sposta il criterio dal luogo al controllo del fornitore (F094). Il CLOUD Act, citato a sostegno della prima tesi, pesa soprattutto a favore della seconda: la sola collocazione in Italia non esclude l'accesso di autorità estere se l'operatore è soggetto alla legge statunitense [S, F093].[^c2-colocation]

Nessuna fonte letta quantifica la capacità richiesta dai dati della pubblica amministrazione: con le prove disponibili, la sovranità non spiega la scala delle richieste di connessione [S]. La proposta CADA introduce invece un fattore di localizzazione diverso: almeno una zona di accelerazione per i data center in ogni Stato membro e autorizzazioni entro 12 mesi nelle zone (artt. 10 e 13, par. 5) [D, F094].[^c2-cada-articoli] È una proposta, non una norma in vigore.

## 2.9 Sintesi

Che cosa le prove sostengono [S]:

- Per l'Italia manca un dato primario sul consumo attuale.
- Nessuna fonte letta collega la crescita del calcolo ai megawatt installati; il peso dell'efficienza è quantificato solo dagli scenari IEA al 2035, da circa 700 a oltre 1.700 TWh nel mondo (F001).
- Le previsioni italiane al 2030 stanno tra 1,2 e 2 GW IT e tra 10 e 20 TWh (F079, F009, F090); l'unica da fonte primaria, di Terna, indica 11 TWh (F003). I 10-20 TWh valgono circa il 2,8-5,5% dei 362 TWh di fabbisogno previsto (F003); le due previsioni di crescita forte (BCG e Politecnico) non sono indipendenti.
- Le richieste di connessione sono una grandezza diversa e, come dichiara il gestore, non indicano ciò che sarà costruito: a fine 2024 era in realizzazione o in esercizio il 2,6% della potenza richiesta.
- L'adozione di cloud e IA cresce, ma non misura la domanda di capacità in Italia.
- Milano concentra il 68% della potenza IT nazionale (F091) e il 29% delle richieste di connessione di maggio 2025 (F002);[^c2-sintesi-perimetro] le cause misurabili della concentrazione non sono state documentate.
- La sovranità giustifica capacità nazionale solo per una parte dei dati pubblici, su base di strategia e non di norma letta; il diritto europeo letto limita la localizzazione nazionale dei dati non personali e, nella proposta CADA, guarda al controllo del fornitore più che al luogo.

## 2.10 Che cosa non è stato possibile verificare

- **Dati.** Consumo attuale dei data center italiani da fonte primaria; serie Terna 2026 delle richieste, con le pratiche ritirate e i valori lombardi ⟦DA CONFERMARE: A007⟧; fattori di localizzazione misurati per Milano ⟦DA CONFERMARE: A021⟧; perimetro di «Milano» nelle cifre su potenza IT e richieste; cifre MIX da riscontrare sulla tabella originale (F085); efficienza algoritmica ed effetto rimbalzo, che nessuna fonte letta quantifica.
- **Documenti.** Nota metodologica del Politecnico ⟦DA CONFERMARE: A019⟧. Per gli investimenti in Italia nel 2023-2025 le fonti lette danno due cifre: 10,5 mld EUR secondo l'Osservatorio Data Center del Politecnico [D, F091] e 7 mld EUR secondo un articolo sull'edizione precedente dello stesso Osservatorio [D via stampa, F156] (cap. 7 §7.2).[^c2-investimenti] Articolo integrale di Masanet e coautori ⟦DA CONFERMARE: A023⟧.
- **Norme.** Stato dell'iter della proposta CADA e allegati tecnici (II e III), non letti; capacità del Polo Strategico Nazionale, non pubblicata nei documenti trovati;[^c2-psn] applicazione del CLOUD Act alla colocation, che nessuna fonte giuridica letta stabilisce.
- **Letture parziali.** Diverse fonti del capitolo sono state lette solo in parte.[^c2-letture-parziali]

[^c2-letture]: Diverse fonti sono state lette in parte (comunicati al posto dei rapporti, pagine di sintesi, porzioni di testi normativi): il limite è indicato in nota dove pesa sulla conclusione; l'elenco è al §2.10.
[^c2-lbnl-edizioni]: [S] I due valori vengono da due edizioni diverse del rapporto LBNL (dicembre 2024 [F019] e giugno 2026 [F063]) e la scheda della seconda non riporta il valore 2023 rivisto: la differenza tra 176 e 192 TWh non va letta come crescita annua.
[^c2-stime-italia]: Le due stime vengono da fonti non primarie con interessi nel settore: IDA è un'associazione di settore e indica la cifra senza fonte [O, F009]; BCG è una società di consulenza e indica i 4 TWh senza un anno esplicito [O, F079].
[^c2-bcg-comunicato]: Le cifre sono le stesse nel comunicato e nel rapporto completo [F232]. Il rapporto attribuisce i 4 TWh (1,3%) a uno studio dell'Università di Padova con WWF, che non abbiamo letto; valgono come posizione della società [O], non come dato verificato.
[^c2-polimi-presentazione]: Dato letto nella presentazione dell'Osservatorio [F091]; la nota metodologica non è stata letta (A019).
[^c2-ia-settori]: [S] I dati sull'IA europeo [F075] e italiano [F084] coprono settori in parte diversi: il confronto tra le due colonne non è diretto.
[^c2-cloud-ue]: Imprese con almeno 10 addetti, esclusi agricoltura, estrattivo e settore finanziario; nel 2023 i valori erano 45,3% (UE) e 61,4% (Italia) [F231]. Gli stessi valori del 2025 erano riportati da un sito di notizie [F074].
[^c2-cloud-italia]: [S] Le due cifre italiane sul cloud misurano cose diverse (servizi «a pagamento» e servizi «intermedi o avanzati»).
[^c2-epoch]: Le stime di Epoch AI si basano su dati propri, non sottoposti a revisione paritaria [F076].
[^c2-epoch-limite]: Che il calcolo di frontiera non rappresenti il consumo dei data center è un limite annotato da noi nella scheda [S, F076], non un avvertimento della fonte.
[^c2-iea-scenari]: [S] I due scenari IEA (alta efficienza e Lift-Off) differiscono anche per ipotesi diverse dall'efficienza [F001]: la loro distanza non misura solo l'effetto dell'efficienza.
[^c2-masanet]: Dell'articolo di Masanet e coautori [F089] abbiamo letto solo la pagina di sintesi: l'argomento è riportato, le cifre no.
[^c2-goldman]: Letto l'articolo di Goldman Sachs [F077], non il rapporto.
[^c2-bcg-anno]: Il rapporto parla di capacità «servita oggi» e non indica l'anno degli 0,6 GW IT [O, F232].
[^c2-polimi-anni]: [S] Gli anni a cui si riferiscono i valori intermedi (823 e 1.171 MW IT) sono una nostra ricostruzione [F091].
[^c2-polimi-metodo]: La fonte non descrive il metodo né scenari centrali o bassi [F091].
[^c2-bcg-polimi]: Il rapporto indica tra le fonti l'«Osservatorio Data Center 2026» del Politecnico [F232]; quali proiezioni abbia usato non è indicato, e la presentazione letta non arriva al 2030 [F091].
[^c2-lei]: Il rapporto di London Economics [F080] non è stato letto e la conversione da chip a potenza non è dichiarata.
[^c2-qualenergia]: Articolo senza autore né data, non verificato su fonti primarie [O, F090].
[^c2-qualenergia-fonti]: [S] L'articolo attribuisce la stima anche al Politecnico e ad «analisti», senza riferimenti [F090]: neppure questa stima è sicuramente indipendente da quelle del Politecnico.
[^c2-terna-stampa]: Le cifre sono riferite dalla stampa a Terna [F006, F024, F035, F088]; la cifra esatta non ha una fonte primaria tra quelle lette (A007). L'etichetta [O] indica che sono riportate come affermazioni attribuite, non come dato verificato sul gestore. L'audizione di Terna non ha una data esplicita, probabilmente settembre 2026 [F105]. Altre cifre, di fonti e date diverse, sono dello stesso ordine di grandezza ma non formano una serie: 68,5 GW al 30/11/2025 [D via stampa, F156], 95,9 GW al 31/7/2026 [O, F079], 95,38 GW al 21/8/2026 [O via stampa, F006, F024].
[^c2-ida-definizione]: IDA non dichiara la definizione della grandezza che stima [F009].
[^c2-bcg-denominatore]: Anche il rapporto completo scrive «10 e 20 TWh, equivalenti al 5-10% della domanda nazionale», senza indicare il denominatore [F232].
[^c2-masanet-sintesi]: Dell'articolo [F089] abbiamo letto solo la pagina di sintesi.
[^c2-potenza-nominale]: Il comunicato [F018] chiama i 414 MW «potenza nominale», senza definirla.
[^c2-mix]: Sono dati del gestore, non indipendenti [F085]; il picco di traffico si riferisce all'insieme dei punti MIX, non solo a Milano.
[^c2-cbre]: Letta la pagina di sintesi di CBRE [F087]; la fonte non indica la grandezza a cui si riferiscono i 255 MW.
[^c2-studio-usa]: Dello studio [F086] è stato letto il comunicato.
[^c2-bcg-costo]: Prezzi day-ahead medi da AleaSoft e GME, secondo il rapporto completo, che indica il costo dell'energia come «il principale fattore di gap competitivo»; il «vantaggio» dell'Italia di cui parla BCG riguarda i tempi (12-24 mesi sul time-to-revenue), non il costo [F232]. La nostra prima scheda del comunicato era imprecisa su questo punto.
[^c2-perimetro-milano]: Non è verificato che l'«area di Milano» di Terna [F002] abbia lo stesso perimetro della «Milano» delle cifre sulla potenza IT [F091, F018].
[^c2-terna-lombardia]: Le cifre sono riferite dalla stampa a Terna, senza una fonte primaria di Terna tra quelle lette (A007) [F006, F024]; le due testate riportano valori diversi. L'etichetta [O] indica affermazioni attribuite, non un dato verificato sul gestore.
[^c2-zibido]: La fonte [F025] non indica la definizione dei «circa 400 MW» dichiarati.
[^c2-acn]: Regolamento adottato ai sensi dell'art. 33-septies, comma 4, del DL 179/2012, letto nel PDF pubblicato dall'Agenzia [F235]: il requisito è nella misura PR.DS-01 della sezione 2 dell'Allegato 2, cioè tra i livelli minimi per i dati ordinari, che il regolamento richiede anche per i critici e gli strategici. Nel PDF letto la data dell'atto non compare. La Strategia Cloud Italia è stata presentata il 7 settembre 2021 [F082].
[^c2-gdpr]: Capo V letto per intero nella copia del Garante per la protezione dei dati personali [F092]. È un argomento dall'assenza: il capo V non esclude obblighi di localizzazione in norme di settore, come quello del regolamento dell'Agenzia per i dati della pubblica amministrazione [F235].
[^c2-cada]: Testo della proposta trasmesso al Consiglio il 4 giugno 2026 (documento 10104/26, fascicolo 2026/0138 (COD)) [F094]; la frase citata è nella scheda finanziaria legislativa, §1.5.3. La valutazione d'impatto (SWD(2026) 502) è un documento separato e non è stata letta.
[^c2-colocation]: La norma vale per i fornitori di servizi di comunicazione elettronica o di elaborazione remota e per i dati sotto la loro disponibilità, custodia o controllo [F093]. Un operatore di colocation che affitta spazio e non gestisce i dati dei clienti non sembra rientrare in questa condizione: è una lettura nostra del testo [S], che nessuna fonte giuridica letta conferma né smentisce.
[^c2-psn]: La relazione sul piano economico-finanziario dei proponenti (dicembre 2021) prevede quattro data center, due nel Lazio e due in Lombardia, senza una potenza in MW [D, F236]; neppure la brochure del Polo riporta una potenza.
[^c2-cada-articoli]: Artt. 10, par. 1, e 13, par. 5, verificati sul testo [F094]. L'obbligo di designare una zona vale per lo Stato membro sul cui territorio «data centre capacity is being deployed»; i 12 mesi decorrono dalla presentazione di una domanda completa.
[^c2-sintesi-perimetro]: I perimetri di «Milano» nelle due cifre non sono verificati come identici [F091, F002].
[^c2-investimenti]: Le due cifre vengono da edizioni diverse dell'Osservatorio: i 10,5 mld dalla presentazione di ottobre 2026 [F091], i 7 mld da un articolo di gennaio 2026 sull'edizione precedente [F156]. Il perimetro dei 10,5 mld non è dichiarato nella presentazione. Secondo il rapporto BCG di novembre 2026, che cita l'Osservatorio, i 7,1 mld sono gli investimenti del 2023-2025 e corrispondono al 68% dei 10,5 mld «inizialmente pianificati» [D via fonte secondaria, F232]: se è così, le due cifre misurano spesa realizzata e spesa pianificata, non due stime della stessa grandezza. I valori ricavati dai 7 mld (circa 2 mld nel 2025, circa 2,3 mld l'anno) non valgono con i 10,5.
[^c2-letture-parziali]: Lette in parte: F019, F063, F077, F079, F080, F086, F087, F089, F091.
[^c2-fig21]: Le previsioni non sono omogenee né indipendenti: il «best case» del Politecnico si riferisce al 2028 e la fonte non ne descrive il metodo [F091]; BCG cita le proiezioni del Politecnico e non indica l'anno degli 0,6 GW IT [O, F232]; l'articolo di QualEnergia non ha autore né data [O, F090]. La figura non include la stima di circa 2 GW di IDA, che non dichiara la definizione della grandezza [O, F009].
[^c2-fig22]: I due gruppi non formano una serie storica. Per il consumo attuale manca un dato primario; il 5-10% al 2030 di BCG implica un denominatore diverso da quello di Terna, come discusso al punto 2 [O, F232]; l'articolo di QualEnergia non ha autore né data [O, F090].
[^c2-previsione-terna]: È una previsione del gestore della rete pubblicata nel Piano di sviluppo 2025, con dati a marzo 2025: verificata come previsione, non come misura [F003].
[^c2-consumo-dc]: Nessuna fonte primaria letta dà il consumo dei data center italiani; le statistiche Terna per categoria di utilizzazione non li distinguono [F223].
[^c2-icom-perimetro]: Perimetro non chiaro: I-Com riporta la cifra citando un'altra fonte, e il testo non permette di capire se si riferisca a tutti i data center o alla sola intelligenza artificiale.
