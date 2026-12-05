# Capitolo 3. Energia: consumi e allacciamento alla rete

*Bozza del 3 dicembre 2026 (pilota), rivista nel blocco P6: cifre ricontrollate sulle fonti per estratti. Le verifiche non riuscite sono indicate nelle note a piè pagina.*

**Come leggere le etichette.** [D] è un dato riportato da una fonte; [S] una stima o un calcolo nostro; [O] l'opinione, la previsione o un'affermazione di un attore, a cui è attribuita, anche quando una cifra gli è attribuita dalla stampa senza una fonte primaria tra quelle lette. I codici [F001]-[F024] rimandano a `fonti/registro.csv`, i codici [C01]-[C21] ai calcoli in `dati/calcoli_capitolo3.csv`. Quando un dato [D] ci arriva dalla stampa o da un soggetto di parte, lo diciamo. «Scenario» e «stima accademica» indicano proiezioni o modelli di agenzie e ricercatori; «[stampa]» indica affermazioni del giornale non attribuite a un attore.

## 3.1 Le domande del capitolo

Un data center è un edificio che ospita apparecchiature di calcolo, memoria e rete, insieme agli impianti che le alimentano e le raffreddano. Dal punto di vista del sistema elettrico è un prelievo concentrato in un punto. Il capitolo affronta quattro domande: quanta elettricità consumano i data center; quanta potenza chiedono di poter prelevare; quanto potrebbe consumare un singolo grande sito; che cosa è incerto o conteso. Acqua, calore di scarto ed emissioni sono trattati nei capitoli 4 e 6.

In sintesi: le richieste di allacciamento (circa 44 GW a maggio 2025, di cui circa 0,8 GW con contratto firmato [D, F002]) si concentrano in Lombardia; quale quota si realizzerà non è noto; un sito ipotetico con 75 MW informatici consumerebbe nel caso base circa 427 GWh l'anno, lo 0,14% del fabbisogno italiano 2024 [S], con un intervallo tra circa 145 e 1.889 GWh; manca un dato primario sul consumo effettivo dei data center italiani; nelle fonti lette, gli effetti su prezzi, costi e rete locale non sono quantificati per l'Italia, salvo posizioni di parte.

## 3.2 Potenza, energia ed efficienza

Due grandezze vengono spesso confuse. La **potenza** (MW, GW) misura quanto si preleva in un istante; l'**energia** (MWh, GWh, TWh) quanto si consuma in un periodo. Un impianto che assorbisse 1 MW senza interruzione per un anno consumerebbe 8.760 MWh, cioè 8,76 GWh. Un GWh è un milione di kWh; un TWh è mille GWh.

Anche «potenza» ha più significati. La **potenza IT** è quella delle apparecchiature informatiche. Il **prelievo** è quanto l'intero sito assorbe dalla rete, compresi raffreddamento, perdite e servizi. La potenza richiesta o contrattuale è un diritto di prelievo, che può non essere usato per intero. Infine la «potenza nominale» che compare in alcune fonti non sempre dichiara a quale di queste grandezze si riferisca.

Il rapporto tra energia totale ed energia informatica si chiama **PUE** (*Power Usage Effectiveness*). La definizione è fissata anche dal Regolamento delegato (UE) 2024/1364: energia totale del data center divisa per energia delle apparecchiature IT [D, F008]. Un PUE di 1,3 significa che per ogni kWh usato dai server il sito ne preleva 1,3. Un PUE basso indica meno consumi ausiliari; non dice se il consumo totale sia grande o piccolo, né se il calcolo svolto sia utile.

Il terzo elemento è il **fattore di utilizzo**: quanta parte della potenza installata viene in media usata. È il parametro che conosciamo peggio.

Lo stesso regolamento obbliga i data center con almeno 500 kW di potenza IT installata a comunicare ogni anno, tra l'altro, consumi, acqua, calore riutilizzato e quota di rinnovabili [D, F008]. La banca dati europea pubblica valori aggregati per Stato, mentre i dati dei singoli impianti restano riservati [D, F008; F004].[^c3-aggregato-ue]

## 3.3 Il quadro generale

L'Agenzia internazionale dell'energia (IEA) stima che nel 2024 i data center abbiano consumato nel mondo circa 415 TWh, circa l'1,5% dell'elettricità, e proietta nello scenario centrale circa 945 TWh nel 2030, meno del 3% del totale [D per la stima 2024, scenario IEA per il 2030, F001]. Gli scenari al 2035 vanno da circa 700 a oltre 1.700 TWh [F001]: l'ampiezza segnala quanto dipenda dalle ipotesi su domanda ed efficienza. Per l'Europa lo scenario centrale indica 45 TWh in più tra 2024 e 2030, pari a un aumento del 70% [scenario IEA, F001]. A livello mondiale, i data center spiegherebbero meno del 10% della crescita della domanda elettrica nello stesso periodo [F001]. Una quota globale contenuta non esclude effetti locali, che vanno misurati dove gli impianti si concentrano [S].

In Italia il fabbisogno elettrico è stato di circa 312 TWh nel 2024 [D, F003]; Terna, il gestore della rete di trasmissione, prevede 362 TWh di fabbisogno nel 2030 e 11 TWh di consumo dei data center, il 3% [D, proiezione della fonte, F003].[^c3-previsione-terna] Sono previsioni. Come ordine di grandezza, 11 TWh l'anno equivalgono a circa 1,26 GW prelevati in continuo [S, C01], e la crescita totale del fabbisogno attesa tra 2024 e 2030 è di circa 50 TWh [S, C14].

E oggi? Non abbiamo trovato un dato primario. L'associazione di settore IDA scrive di valori tra 0,5 e 2-3 TWh al massimo [O, F009].[^c3-ida-fonte] BCG indica circa 4 TWh l'anno [O, F079] (cap. 2 §2.3). Un rapporto del centro studi I-Com riporta circa 3,91 TWh per il 2024 [D via fonte secondaria, F010].[^c3-icom-perimetro] Il consumo reale italiano è quindi **non verificato**,[^c3-consumo-dc] e non usiamo nessuna di queste cifre nei calcoli.

In Italia la potenza IT installata era di 609 MW a fine 2025, di cui 414 MW a Milano, il 68% [D, F091].[^c3-potenza-it]

## 3.4 Le richieste di allacciamento

Chi vuole realizzare un grande impianto chiede a Terna una connessione per una certa potenza. La serie disponibile è questa.

| Riferimento | Italia | Lombardia | Fonte |
|---|---|---|---|
| fine 2024 | circa 30 GW, 198 richieste | 18,59 GW | Terna [D, F012] |
| marzo 2025 | circa 42 GW | non indicato | Terna [D, F003] |
| maggio 2025 | circa 44 GW | 26,25 GW | Terna [D, F002] |
| 21/8/2026 | 95,38 GW | 46 o 49 GW, secondo la testata | stampa che cita Terna [O via stampa, F006, F024] |
| audizione ARERA (data non esplicita) | circa 100 GW | non indicato | Terna [D, F105] |
| novembre 2026 | non indicato | 48,6 GW, 316 richieste | stampa su dati Terna [D via stampa, F007] |

Le cifre di agosto 2026 sono quelle che la stampa attribuisce a Terna.[^c3-terna-agosto] ⟦DA CONFERMARE: A007⟧ ⟦DA CONFERMARE: A006⟧

**Dove.** A maggio 2025 la Lombardia raccoglieva circa il 60% della potenza richiesta in Italia [S, C03, su F002] e l'area di Milano 12,93 GW, circa il 29% [S, C04, su F002]; seguivano, tra le province, Lodi (2,94 GW) e Pavia (2,93 GW) [D, F002]. A fine 2024 la provincia di Milano contava circa 9,2 GW su 30, circa il 31% [S, C05, su F012].[^c3-perimetri-milano]

**Quanto grandi.** La taglia media delle richieste era di circa 140 MW a fine 2024 [D, F012]. A maggio 2025 la classe più frequente era quella tra 50 e 100 MW, con il 42% delle richieste; quattro superavano i 500 MW, una arrivava a 1.500 MW [D, F002].

**Quanto avanzate.** A maggio 2025, dei circa 44 GW, 6,8 erano solo richiesti, 24,2 avevano una soluzione di connessione definita, 11,9 un progetto approvato e circa 0,8 un contratto firmato [D, F002]: quest'ultimo gruppo è meno del 2% del totale [S, C06]. A fine 2024 risultavano 0,6 GW in realizzazione e 170 MW in esercizio [D, F012]. Per la sola Lombardia, a novembre 2026 la stampa riporta, su dati Terna, 9 GW con il corrispettivo di progettazione accettato, 1,6 GW vicini alla connessione finale e 14 grandi data center in esercizio, sotto 1 GW complessivo; scrive inoltre che nei periodi di picco la regione riesce oggi a garantire al massimo 15 GW [stampa, F007].[^c3-15gw]

![Figura 3.1. Richieste di connessione di data center in Italia per stadio della pratica, maggio 2025, GW su circa 44 GW totali; il contratto firmato è meno del 2% del totale. [D, F002; S sulla quota].](../grafici/cap3_connessioni.png)

**Che cosa non sono.** Le richieste non sono consumi, né impianti autorizzati. Terna stessa definisce «non realistici» i valori complessivi, senza indicare quale quota lo sia [O, F002]. Un calcolo limite aiuta a vedere la distanza: 44 GW prelevati senza interruzione per un anno farebbero circa 385 TWh [S, C02], più dell'intero fabbisogno italiano del 2024. Non è uno scenario: mostra che potenza richiesta, potenza realizzata ed energia consumata vanno tenute separate.

**Perché contano comunque.** La rete va dimensionata e programmata anche in base alle domande di connessione. Terna indica che ogni 10 GW di data center corrisponderebbero a circa il 20-25% in più del carico nazionale [D, proiezione della fonte, F002].[^c3-quale-carico] 10 GW sono circa il 17% della punta di domanda del mese di luglio 2026, 57,94 GW [S, C15, su F023] ⟦DA CONFERMARE: A006⟧, e circa il 28% del carico medio del 2024 [S, C16]. Secondo la stampa, in audizione regionale Terna ha anche osservato che i data center non prelevano subito tutta la potenza richiesta [O, F007]. Lo stesso articolo, con parole del giornalista, afferma che per accogliere i 48,6 GW bisognerebbe «quadruplicare la capacità» [stampa, F007];[^c3-quadruplicare] rispetto ai 15 GW citati sopra, 48,6 GW sono circa 3,2 volte [S, C20].

**Che cosa si vede sul territorio.** Il Politecnico conta 33 data center attivi nella Città metropolitana di Milano sui 49 della Lombardia, con potenze medie sotto i 10 MW; quelli in costruzione sono tra 20 e 60 MW e quelli in valutazione tra 24 e 300 MW. Indica altri 318 MW con apertura prevista nel 2028 e circa 600 MW in valutazione con orizzonte 2030 [D via fonte secondaria, F018].[^c3-polimi-comunicato] Il passaggio a impianti più grandi è l'elemento che collega il dibattito di oggi allo scenario che segue.

## 3.5 Quanto consumerebbe un grande sito

### Il modello

Usiamo un'identità contabile [S]:

> energia annua (GWh) = carico IT (MW) × fattore di utilizzo × 8.760 × PUE / 1.000

Il sito è ipotetico: non rappresenta alcun progetto, e in particolare non l'ex cotonificio Cederna, per il quale questo capitolo non usa dati (lo stato pubblico del progetto è trattato nel capitolo 10).

| Parametro | Minimo | Base | Massimo | Su che cosa si appoggia |
|---|---|---|---|---|
| Carico IT (MW) | 50 | 75 | 140 | scelta nostra, ancorata alle taglie richieste [F002, F012] |
| Fattore di utilizzo | 30% | 50% | 100% | scelta nostra; il base coincide con un'ipotesi di LBNL [F019] |
| PUE | 1,10 | 1,30 | 1,54 | hyperscale [F010], scelta nostra, media dell'indagine Uptime [F005] |

Tre avvertenze. Primo, il **carico**: le taglie di Terna sono potenze in prelievo, non potenze IT. Leggerle come IT, come facciamo nel caso base, può gonfiare il risultato di un fattore pari al PUE; più sotto mostriamo la lettura alternativa. Secondo, il **fattore di utilizzo**: il Lawrence Berkeley National Laboratory (LBNL) *assume* un 50% medio per i data center statunitensi al 2028 [F019]: è un'ipotesi, non una misura.[^c3-lbnl-utilizzo] L'estremo del 100% è un limite fisico di calcolo, non un'ipotesi di esercizio ordinario. Terzo, il **PUE**: la media di 1,54 viene da un'indagine su 681 operatori;[^c3-uptime] solo il 15% dei rispondenti dichiarava 1,3 o meno [F005]. Il nostro base di 1,3 è quindi migliore della media di quell'indagine: è una scelta per un impianto nuovo, non un dato misurato a Milano. Per Italia ed Europa I-Com riporta circa 1,5 [F010].

### I risultati

![Figura 3.2. Consumo elettrico annuo di un sito ipotetico in tre scenari, GWh per anno. Minimo e massimo combinano tutti gli estremi e non hanno una probabilità associata. [S], parametri da F002, F012, F019, F010, F005.](../grafici/cap3_scenari.png)

| Scenario [S] | Energia annua | Quota del fabbisogno 2024 | Potenza media | Prelievo a pieno carico |
|---|---|---|---|---|
| Minimo | 145 GWh | 0,05% | 16,5 MW | 55 MW |
| Base | 427 GWh | 0,14% | 49 MW | 98 MW |
| Massimo | 1.889 GWh | 0,61% | 216 MW | 216 MW |

Minimo e massimo combinano tutti gli estremi insieme: sono casi limite, senza una probabilità associata.

Con altri denominatori [S]:

- il caso base vale lo 0,12% del fabbisogno previsto da Terna per il 2030 [F003];
- vale circa il 3,9% degli 11 TWh previsti per tutti i data center italiani nel 2030 [C08]: circa 26 siti così esaurirebbero quella previsione [C09];
- il suo prelievo a pieno carico, 98 MW, è lo 0,17% della punta di domanda di luglio 2026 (intervallo 0,09-0,37%) [S, su F023].[^c3-punta-luglio] ⟦DA CONFERMARE: A006⟧

**Tabella 3.1.** Il sito ipotetico rispetto a quattro denominatori nazionali, in percentuale del denominatore [S]. Le prime tre righe confrontano energie annue, l'ultima potenze.

| Denominatore | Minimo | Base | Massimo |
|---|---|---|---|
| Fabbisogno elettrico 2024, circa 312 TWh [D, F003] | 0,05% | 0,14% | 0,61% |
| Fabbisogno previsto 2030, 362 TWh [D, proiezione della fonte, F003] | 0,04% | 0,12% | 0,52% |
| Consumo previsto 2030 di tutti i data center, 11 TWh [D, proiezione della fonte, F003] | 1,3% | 3,9% | 17,2% |
| Punta di domanda di luglio 2026, 57,94 GW [F023] ⟦DA CONFERMARE: A006⟧, contro il prelievo a pieno carico del sito | 0,09% | 0,17% | 0,37% |

Lo stesso numero si presta a due letture, entrambe corrette: un singolo sito è una frazione piccola del sistema nazionale; poche decine di siti di questa taglia hanno un peso pari alla previsione per l'intero settore. E nessuna delle due dice se il nodo di rete a cui il sito si collega possa reggerlo: per questo servono dati locali. Per la Lombardia il consumo elettrico 2023 è di 63.123,9 GWh [D, F223]: il caso base ne vale circa lo 0,68% [S, C6-energia-Lombardia] (cap. 6 §6.8).[^c3-consumo-lombardia] Per Milano non abbiamo un denominatore, quindi non facciamo confronti a quella scala.

### Che cosa sposta il risultato

![Figura 3.3. Consumo annuo del sito ipotetico al variare di un parametro per volta, GWh per anno; la linea indica il caso base, 427 GWh. [S], parametri da F002, F012, F019, F010, F005.](../grafici/cap3_sensibilita.png)

Cambiando un parametro per volta rispetto al base [S]:

- il fattore di utilizzo porta il consumo tra 256 e 854 GWh;
- il carico IT tra 285 e 797 GWh;
- il PUE tra 361 e 506 GWh;
- leggere i 75 MW come prelievo anziché come IT lo riduce a 328,5 GWh.

L'ordine dipende dagli intervalli che abbiamo scelto. Con questi, sapere quanto è grande e quanto lavora un impianto conta più dell'efficienza degli ausiliari. Ne segue un'indicazione pratica: per valutare un progetto servono almeno potenza IT, prelievo massimo richiesto, profilo di utilizzo atteso e PUE di progetto, dichiarati separatamente.

## 3.6 Regole e autorizzazioni

In Lombardia la legge regionale 3 giugno 2026, n. 11 disciplina l'insediamento dei centri dati, nel quadro del procedimento unico previsto dal D.L. 21/2026 [D, F013]. L'autorizzazione integrata ambientale spetta alla Regione per generatori da 50 a meno di 300 MW termici e allo Stato da 300 MW in su o per i siti di interesse strategico nazionale [D, F013]. Secondo la copia non ufficiale della legge, oltre 10 MW di potenza di connessione un data center ha rilevanza sovracomunale (art. 5, c. 7); il contributo di costruzione aumenta del 100% su suolo agricolo fuori dalle aree prioritarie e del 200% nelle aree protette (art. 5, c. 4) [D, F173] ⟦DA CONFERMARE: A015⟧.[^c3-lr11-copia] Sono soglie sulla potenza termica dei generatori, non sul prelievo elettrico.

Le linee di indirizzo regionali, approvate con DGR XII/6646 del 3/8/2026 secondo ANCE [D via fonte secondaria, F102, F103] ⟦DA CONFERMARE: A008⟧,[^c3-linee-giunta] prevedono una relazione energetica nell'istruttoria, la massimizzazione delle rinnovabili nel sito, la valutazione delle possibilità di recupero del calore e una durata non superiore a dieci mesi dalla verifica di completezza, prorogabile di non oltre tre mesi in casi eccezionali. L'autorizzazione unica comprende le reti di utenza, ma non le opere di rete indicate da Terna o dal distributore [D sul contenuto del documento, F014].

Il 30 novembre 2026 il Consiglio regionale ha approvato modifiche alla legge. Secondo la stampa includono: almeno il 60% del fabbisogno elettrico annuo da fonti rinnovabili, con autoproduzione o garanzie d'origine; connessione alla rete di trasmissione su stazioni esistenti, autorizzate o con progetto già depositato per l'autorizzazione; concertazione oltre i 10 MW di potenza di connessione richiesta [F021; F022 per il contesto precedente al voto].[^c3-burl] ⟦DA CONFERMARE: A005⟧

Va chiarito che cosa implica il requisito del 60% così come descritto. È una quota annuale e ammette le garanzie d'origine, cioè certificati sull'origine rinnovabile di una quantità di energia. Non richiede quindi, di per sé, che il consumo sia coperto da rinnovabili ora per ora, né che si costruiscano nuovi impianti [S, ragionamento sulla definizione]. Se lo faccia in pratica dipenderà dal testo e dall'attuazione.

## 3.7 Le tesi a confronto

Per ciascun gruppo presentiamo la tesi nella forma più solida che riusciamo a ricostruire dalle fonti, poi la valutazione. La ricostruzione è nostra; le frasi etichettate [O] sono le posizioni attribuite.[^c3-asimmetria] ⟦DA CONFERMARE: A011⟧

### I proponenti

**La tesi.** L'Italia, secondo IDA, ospita il 4% dei data center europei e sta recuperando un ritardo; alcune richieste di connessione non corrispondono a progetti concreti («connessioni fantasma») [O, F007]. IDA stima 2 GW di domanda in più in cinque anni [O, F007] e 12-15 TWh in più dopo dieci [O, F009]. Propone di localizzare gli impianti nel Mezzogiorno o dove ci sono rinnovabili, di accelerare gli iter per generazione e accumuli e di offrire a Terna flessibilità della domanda e accumuli; sostiene che il prezzo unico nazionale pagato dagli utenti finali non cambierebbe [O, F009]. Assolombarda, associazione di imprese, in una nota informativa riporta tra i criteri della legge regionale la vicinanza alle reti esistenti e l'uso del sito per fonti a impatto carbonico neutrale [D via associazione, F015].[^c3-assolombarda] Nella nostra ricostruzione, l'argomento complessivo è che con queste condizioni la nuova domanda sia gestibile.

**La valutazione.** L'idea che il totale richiesto sovrastimi quanto si realizzerà trova riscontro nel giudizio del gestore di rete sui valori complessivi [O, F002], che però non parla di connessioni senza progetto concreto né dice quale quota si realizzerà. Negli estratti raccolti le stime di crescita di IDA non sono accompagnate da un metodo. Per darne l'ordine di grandezza: 2 GW prelevati in continuo farebbero circa 17,5 TWh l'anno, mentre 12-15 TWh equivalgono a 1,4-1,7 GW medi [S, C17-C19]; le due cifre coincidono solo con ipotesi sull'utilizzo che non conosciamo.[^c3-ida-terna] La tesi sul prezzo non è verificata da fonti indipendenti. Un working paper di ricercatori della Dallas Fed e di UC Davis stima, con un modello, che negli Stati Uniti i data center esistenti abbiano alzato i prezzi all'ingrosso del 2-6% in media [stima accademica, F020]. Mercato e grandezza sono diversi da quelli di cui parla IDA, e la cifra non si trasferisce; il risultato mostra che un effetto sui prezzi è possibile e che serve un'analisi del mercato italiano. Sulla flessibilità non abbiamo fonti che misurino quanta sia disponibile o impegnata per contratto ⟦DA CONFERMARE: A010⟧.

### Istituzioni e gestore di rete

**La tesi.** Nella nostra ricostruzione, gli insediamenti si possono accogliere se vengono programmati: la rete va pianificata tenendo conto delle richieste concentrate, distinguendo quelle mature, e le condizioni localizzative ed energetiche vanno fissate in un procedimento unico con tempi certi. In questa direzione vanno la legge lombarda, che il presidente della Regione presenta come la prima di una Regione in materia [O, F022], le linee di indirizzo [F014] e le modifiche di novembre [F021]. Terna osserva che il prelievo non arriva tutto subito [O, F007].

**La valutazione.** In linea di principio, un procedimento unico con criteri dichiarati rende le decisioni più leggibili [S, giudizio nostro]; l'effetto in pratica non è verificato. Restano quattro limiti. Le opere di rete a monte restano fuori dall'autorizzazione unica secondo le linee di indirizzo [F014]. Il requisito sulle rinnovabili, per come è descritto, non garantisce copertura oraria né nuova capacità. A fine 2024 Terna osservava che il settore dei data center non aveva un riconoscimento a livello regolatorio [O, F012].[^c3-regolazione] Infine una regola regionale non governa da sola la rete nazionale: Legambiente chiede per questo una norma nazionale [O, F022].

### Comitati e associazioni critiche

**La tesi.** Le autorizzazioni procedono progetto per progetto, mentre gli effetti si sommano. La rete «Stop Data Center»[^c3-nome-rete] chiede di sospendere le autorizzazioni fino a un piano nazionale che stabilisca quanti impianti servono e dove, richiesta inviata il 9 ottobre 2026 a Governo e Ministero dell'Ambiente [O, F016]; i comitati pongono anche il tema delle garanzie e di chi paga le opere di rete [O, F011]. Nella nostra ricostruzione, la sospensione serve a decidere prima che le scelte diventino difficili da invertire. Il Comitato Salviamo il Suolo chiede di valutare gli effetti cumulativi [O, F007], come i comitati tra Milano e Pavia, che chiedono anche studi su inquinanti e calore [O, F017]. Legambiente Lombardia non chiede la moratoria:[^c3-legambiente] propone una norma nazionale, il contributo degli operatori a fotovoltaico e accumuli e di evitare il diesel di riserva [O, F022].

**La valutazione.** La concentrazione territoriale che motiva la preoccupazione è documentata [D, F002; D via fonte secondaria, F018]. La richiesta di una valutazione cumulativa non dipende dall'esattezza delle cifre più contestate: gli impianti che condividono nodi di rete e territorio possono avere effetti che l'esame separato non coglie. Sono invece da dimostrare i singoli effetti quantitativi. Un comitato, citato dalla stampa, afferma che i 30 data center lombardi in valutazione ambientale consumerebbero il 10% del «fabbisogno energetico» italiano [O via stampa, F016].[^c3-comitato-calcolo] Se si intende il fabbisogno elettrico, sono circa 31 TWh [S, C10], cioè in media circa 1.040 GWh per sito, pari a 119 MW prelevati in continuo [S, C12, C13]: un valore compreso nell'intervallo del nostro sito ipotetico, pari a circa 2,4 volte il caso base [S, C21]. Il totale è quasi tre volte la previsione Terna per tutti i data center italiani al 2030 [S, C11].[^c3-perimetro-c11] È possibile in via aritmetica, non dimostrato. Sulla moratoria, la scelta dipende anche da come si pesano il rischio di decidere male e il costo di rinviare: le fonti lette non quantificano né l'uno né l'altro.

### La ricerca

La ricerca disponibile non forma un fronte unico e non arbitra la disputa. Il Politecnico di Milano descrive la distribuzione e la crescita delle potenze e osserva che gli impianti più grandi si collocano su aree ancora verdi [O, F018]. LBNL stima per gli Stati Uniti 176 TWh nel 2023, il 4,4% del consumo elettrico [D, F019], e per il 2028 un intervallo di 325-580 TWh [scenario, F019]: l'ampiezza dell'intervallo è essa stessa un'informazione. Il lavoro sui prezzi riguarda il mercato statunitense [F020]. L'IEA offre scenari globali [F001]. Tra le fonti raccolte non c'è uno studio italiano sottoposto a revisione su consumi o effetti sulla rete.

### Dove stanno i disaccordi

| Questione | Che cosa servirebbe per decidere |
|---|---|
| Quanta domanda si realizzerà | tasso di passaggio da richiesta ad allacciamento e profilo di prelievo |
| Effetti su prezzi e bollette | un'analisi del mercato italiano |
| Chi paga la rete | le regole sui contributi di connessione e sulle opere a monte |
| Flessibilità | impegni contrattuali e dati di esercizio |
| Effetti cumulativi | valutazione per nodo di rete e per area |
| Contributo alle rinnovabili | distinzione tra certificati, copertura oraria e nuova capacità |

## 3.8 Sotto quali ipotesi reggono le diverse letture [S]

La lettura «l'effetto è gestibile» è più solida se si realizza una parte limitata delle richieste, il consumo resta vicino agli 11 TWh previsti per il 2030, i prelievi crescono gradualmente, le opere di rete sono programmate e pagate secondo regole chiare e la flessibilità promessa è verificabile.

La lettura «il rischio è elevato» acquista forza se molti progetti grandi si concentrano sugli stessi nodi, entrano in esercizio più in fretta delle opere di rete e della nuova generazione, prelevano con continuità e i costi di adeguamento ricadono sulla generalità degli utenti.

Le fonti raccolte non permettono di stabilire quale insieme di condizioni si stia verificando. Permettono di indicare che cosa controllare.

## 3.9 Che cosa non sappiamo

Mancano: il consumo effettivo dei data center in Italia e a Milano; il consumo elettrico di riferimento per Milano; fattore di utilizzo e PUE misurati in Italia; tempi e quota di trasformazione delle richieste in prelievi; la capacità dei singoli nodi di rete; la ripartizione dei costi di rete; la flessibilità disponibile; gli effetti sui prezzi; il testo definitivo delle modifiche regionali.

Alcune di queste lacune potrebbero essere colmate con fonti pubbliche non ancora lette; altre richiedono dati che oggi, per quanto risulta dalle fonti raccolte, non sono pubblicati.

[^c3-aggregato-ue]: Per questo capitolo non abbiamo consultato l'aggregato italiano della banca dati europea.
[^c3-ida-fonte]: IDA indica questi valori senza precisare la fonte.
[^c3-icom-perimetro]: Perimetro non chiaro: I-Com riporta la cifra citando un'altra fonte, e il testo non permette di capire se si riferisca a tutti i data center o alla sola intelligenza artificiale.
[^c3-potenza-it]: Altre cifre hanno date, definizioni o fonti diverse e non si confrontano direttamente: 513 MW IT nel 2024 nell'edizione precedente dell'Osservatorio [D, F155]; circa 600 MW a fine 2024 e circa 760 MW a fine 2025 secondo l'associazione di settore IDA [O, F161]; 287 MW nel 2024 secondo IDA riportata da I-Com [D via fonte secondaria, F010]; circa 800 MW «nominali connessi» in Lombardia, altra grandezza [D via stampa, F007]. I 414 MW «nominali» del comunicato del Politecnico [F018] divisi per 0,68 danno circa 609 MW [S, C07].
[^c3-terna-agosto]: Le cifre sono riferite dalla stampa a Terna; la cifra esatta non ha una fonte primaria; Terna indica circa 100 GW in un'audizione presso ARERA [D, F105]. La data (21 agosto) è riportata da una sola delle due testate [F024]; sulla Lombardia le due testate non coincidono. L'etichetta [O] indica affermazioni attribuite, non un dato verificato sul gestore.
[^c3-15gw]: L'articolo non definisce tecnicamente la grandezza.
[^c3-quale-carico]: La presentazione non specifica quale carico. I due denominatori che seguono sono nostri; la punta del mese di luglio 2026 non è necessariamente la punta annuale.
[^c3-quadruplicare]: Le parole sono del giornalista, che non precisa rispetto a quale grandezza andrebbe quadruplicata la capacità.
[^c3-polimi-comunicato]: Si tratta di un comunicato universitario, non di uno studio sottoposto a revisione.
[^c3-lbnl-utilizzo]: Il valore non è una misura, non è italiano e il rapporto non definisce con precisione il denominatore.
[^c3-uptime]: Gli operatori partecipano su base volontaria e i valori sono autodichiarati.
[^c3-punta-luglio]: Il denominatore è la punta di luglio 2026, non necessariamente la punta annuale.
[^c3-linee-giunta]: Le delibere sono note da ANCE [F102, F103]; il contenuto citato viene dalla bozza [F014] e le differenze dal testo approvato non sono verificate.
[^c3-burl]: Il contenuto è riferito dalla stampa: il testo pubblicato sul Bollettino ufficiale non è stato verificato.
[^c3-asimmetria]: Per i comitati dipendiamo dalla stampa, per l'associazione di settore da un suo documento: è un'asimmetria da tenere presente.
[^c3-assolombarda]: Abbiamo letto solo la parte pubblica della nota informativa; quella parte non esprime un giudizio argomentato.
[^c3-ida-terna]: Rispetto agli 11 TWh di Terna al 2030, orizzonti e perimetri differiscono: il confronto non è diretto.
[^c3-regolazione]: La situazione può essere cambiata con le norme del 2026, ma non abbiamo letto atti di ARERA o del Ministero sui costi di rete.
[^c3-nome-rete]: Così nella fonte citata; altrove la rete è indicata come «No Data Center» [F007].
[^c3-legambiente]: Il «non chiede» si riferisce alle fonti lette.
[^c3-comitato-calcolo]: La cifra è riportata senza un calcolo.
[^c3-perimetro-c11]: La previsione Terna è riferita però a un orizzonte e a un perimetro che possono differire.
[^c3-previsione-terna]: È una previsione del gestore della rete pubblicata nel Piano di sviluppo 2025, con dati a marzo 2025: verificata come previsione, non come misura [F003].
[^c3-consumo-dc]: Nessuna fonte primaria letta dà il consumo dei data center italiani; le statistiche Terna per categoria di utilizzazione non li distinguono [F223].
[^c3-perimetri-milano]: Le quote milanesi delle richieste hanno perimetri e denominatori diversi: l'«area di Milano» vale 12,93 GW a maggio 2025, circa il 29% dei circa 44 GW nazionali [S, C04, su F002] e circa il 49% dei 26,25 GW lombardi [S, C9-F002-province]; la provincia di Milano circa 9,2 GW su circa 30 a fine 2024, circa il 31% [S, C05, su F012]; l'«area milanese» estesa ai comuni limitrofi 31,1 su 68,5 GW al 30/11/2025, circa il 45% [S, C7-Terna-quote, su F156]. Non è verificato che questi perimetri coincidano con la «Milano» delle cifre di potenza IT [F091, F018].
[^c3-consumo-lombardia]: Consumo per categoria di utilizzazione di Terna, nella tavola riprodotta dall'Annuario statistico della Valle d'Aosta [F223]; conferma la cifra riferita dalla stampa [F147]. Non comprende le perdite di rete e non è la domanda nazionale di 312 TWh [F003]: sullo stesso perimetro l'Italia vale 287.372,0 GWh nel 2023 [F223]. Il dato per Milano non è disponibile.
[^c3-lr11-copia]: Il testo letto è una copia non ufficiale della legge [F173]; il BURL non è stato letto. Le soglie di 5 e 50 MW sono note solo da commenti legali, che le riferiscono a grandezze diverse [F054, F071], e da Assolombarda [F015]; i capitoli 5 e 9 non le riportano dalla copia.
