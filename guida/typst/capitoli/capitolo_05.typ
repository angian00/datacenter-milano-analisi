#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 5", "Elettricità e rete")
Di tutte le questioni sollevate dai data center, quella dell'elettricità è la più concreta. Un data center è, prima di ogni altra cosa, un grande utilizzatore di corrente: i computer non si spengono mai, e il raffreddamento lavora con loro. Questo capitolo prova a rispondere a tre domande: quanta elettricità usano i data center, in Italia e nel mondo; perché il problema vero è la rete più che l'energia; chi decide e chi paga.

== Quanto consumano
<quanto-consumano>
Su scala mondiale i data center usano oggi una quota piccola ma non trascurabile dell'elettricità: secondo l'Agenzia internazionale dell'energia, circa l'uno e mezzo per cento del consumo del pianeta. La stessa agenzia prevede che la quota cresca, restando comunque sotto il tre per cento alla fine del decennio, ma con scenari più lontani molto diversi tra loro a seconda di quanto crescerà l'intelligenza artificiale e di quanto miglioreranno i computer#footnote[Agenzia internazionale dell'energia (IEA), «Energy and AI», 2025: circa 415 TWh consumati dai data center nel mondo nel 2024 e, nello scenario centrale, circa 945 TWh nel 2030.].

Per l'Italia non esiste una misura pubblica del consumo attuale dei data center. Circolano stime di associazioni di settore, società di consulenza e centri studi, ma sono diverse tra loro e nessuna viene da una rilevazione ufficiale. Esiste invece una previsione del gestore della rete nazionale, Terna: alla fine del decennio i data center italiani dovrebbero consumare circa il tre per cento dell'elettricità del Paese#footnote[Terna, documento di descrizione degli scenari 2025: circa 11 TWh di consumo dei data center su 362 TWh di fabbisogno italiano previsto per il 2030.]. È una previsione, non un dato, ma dà l'ordine di grandezza: una quota simile a quella di un settore industriale di medie dimensioni, non a quella delle famiglie o della grande industria messe insieme.

Quanto consuma un singolo grande sito? Per rispondere si può costruire un sito ipotetico, con caratteristiche prese dai documenti dei progetti lombardi, e calcolarne il consumo facendo variare le ipotesi. Nel caso centrale un sito del genere consuma ogni anno circa un millesimo dell'elettricità italiana, qualche decina di volte meno di tutti i data center previsti per il 2030. Ma il risultato cambia molto con le ipotesi: tra il caso più favorevole e quello più pesante c'è un fattore dieci o poco più. A spostare le stime sono soprattutto due cose: quanto è grande l'impianto e quanto viene usato davvero rispetto al massimo (vedi il capitolo 4).

== Il problema è la rete
<il-problema-è-la-rete>
Detto così, un millesimo del consumo nazionale sembra poco. Il punto è che l'elettricità non si consuma «in media» sull'Italia: arriva in un luogo preciso, attraverso linee e stazioni elettriche che hanno una capacità limitata. Un grande data center chiede una potenza alta e costante, giorno e notte, in pochi punti della rete. Se in una stessa zona arrivano molti impianti, la rete di quella zona deve essere rafforzata, e costruire linee ad alta tensione e nuove stazioni richiede anni.

È qui che entrano in gioco le #strong[richieste di allacciamento]. Chi vuole costruire un grande impianto chiede a Terna di collegarsi alla rete ad alta tensione per una certa potenza. Negli ultimi due anni queste richieste sono cresciute molto in fretta, e circa metà di quelle italiane riguarda la Lombardia, con una concentrazione nell'area di Milano e, a seguire, nelle province di Lodi e Pavia. Le richieste lombarde, sommate, superano di diverse volte la potenza che secondo il gestore la regione riesce oggi a garantire nei momenti di massimo consumo#footnote[Terna, convegno ANCI Lombardia del 9 giugno 2025, per le richieste per provincia e le fasi delle pratiche; per novembre 2026, cifre Terna riportate da Il Giorno il 3 novembre 2026 (circa 49 GW richiesti in Lombardia, contro circa 15 GW garantiti nei momenti di picco).].

Come spiega il capitolo 4, una richiesta non è un impianto. Le pratiche passano per più fasi: la domanda, la definizione della soluzione tecnica, l'approvazione del progetto, il contratto. A metà 2025 solo una piccolissima parte della potenza richiesta in Italia aveva un contratto firmato, meno di una richiesta su cinquanta in termini di potenza. Il gestore stesso giudica il totale non realistico. Ma la rete va programmata anche in base a queste domande, e un elenco gonfiato da richieste multiple per lo stesso progetto rende più difficile capire dove servono davvero le nuove opere e chi deve aspettare.

#figure(image("/guida/grafici/cap5_connessioni.png", width: 100.0%, alt: "Figura 5.1. Le richieste di allacciamento dei data center in Italia per fase della pratica (metà 2025): la parte con un contratto firmato è una piccola frazione del totale."),
  caption: [
    Figura 5.1. Le richieste di allacciamento dei data center in Italia per fase della pratica (metà 2025): la parte con un contratto firmato è una piccola frazione del totale.
  ]
)

== Le regole sulla connessione
<le-regole-sulla-connessione>
Le norme che autorizzano un data center, quelle descritte nel capitolo 10, riguardano l'edificio e i suoi effetti sull'ambiente. L'accesso alla rete segue regole diverse, decise dal gestore della rete e dall'autorità nazionale per l'energia, ARERA. Su questo fronte le cose si stanno muovendo, ma per ora soprattutto con proposte.

- Un decreto del 2026 ha introdotto, per gli impianti di produzione rinnovabile e di accumulo, un meccanismo per liberare la capacità di rete prenotata da progetti non autorizzati. Non riguarda direttamente i data center, ma indica la direzione: assegnare la rete a chi ha un progetto maturo.
- Terna ha proposto di poter accettare più richieste della capacità disponibile, riservando la capacità a chi dimostra che il progetto è avanzato.
- L'associazione di settore degli operatori, IDA, ha proposto di far pagare le richieste in proporzione alla potenza chiesta, invece di una quota fissa, e di chiedere garanzie economiche, così da scoraggiare le richieste solo esplorative.
- ARERA ha avviato una sperimentazione che permette a gruppi di grandi utilizzatori di ridurre o aumentare i propri prelievi su richiesta del gestore, in cambio di un compenso. I data center non sono nominati, ma sono tra i candidati naturali.

Nessuna di queste proposte sulle richieste risulta adottata alla fine del 2026.

In Lombardia la legge regionale del 2026 e le linee di indirizzo della Giunta chiedono, tra l'altro, una relazione energetica nel progetto, il massimo uso possibile di rinnovabili nel sito e la valutazione del recupero del calore. Le modifiche approvate a fine novembre 2026, secondo la stampa, aggiungono che almeno il sessanta per cento dell'elettricità dell'anno venga da fonti rinnovabili, anche tramite certificati, e che la connessione avvenga su stazioni elettriche esistenti o già in via di autorizzazione. Il requisito sulle rinnovabili, per come è descritto, non chiede che il consumo sia coperto ora per ora, né che si costruiscano nuovi impianti: dipenderà da come verrà applicato. E le opere di rete a monte, le linee e le stazioni che servono a Terna, restano fuori dall'autorizzazione unica del data center.

== Le posizioni
<le-posizioni>
#strong[Gli operatori e le loro associazioni] sostengono che l'Italia sta recuperando un ritardo rispetto ad altri Paesi europei, che molte richieste sono «connessioni fantasma» senza un progetto dietro e che la nuova domanda reale è gestibile. Propongono di indirizzare gli impianti dove ci sono rinnovabili o nel Mezzogiorno, di accelerare le autorizzazioni per nuova produzione e accumuli e di mettere a disposizione della rete la propria flessibilità. Sostengono anche che il prezzo pagato dai consumatori non ne risentirebbe.

L'idea che il totale delle richieste sovrastimi quanto si costruirà è confermata dal gestore. Sul resto le prove sono più deboli: le stime di crescita delle associazioni non dichiarano un metodo, la flessibilità promessa non è ancora misurabile e nessuno studio ha analizzato l'effetto dei data center sui prezzi italiani. Uno studio americano, su un mercato diverso, ha trovato un effetto piccolo ma non nullo sui prezzi all'ingrosso: non si trasferisce all'Italia, ma dice che la domanda va posta.

#strong[Le istituzioni e il gestore della rete], in sostanza, sostengono che gli impianti si possono accogliere se vengono programmati: distinguere le richieste mature, pianificare la rete dove le domande si concentrano, fissare condizioni chiare in un procedimento unico con tempi certi. È la linea della legge lombarda. Un procedimento con criteri dichiarati rende le decisioni più leggibili; restano però fuori le opere di rete, e una legge regionale non governa da sola una rete nazionale. Anche per questo Legambiente chiede una norma nazionale.

#strong[I comitati e le associazioni critiche] osservano che i progetti vengono autorizzati uno per uno mentre gli effetti si sommano sugli stessi nodi della rete e sullo stesso territorio. Una rete di comitati ha chiesto di sospendere le autorizzazioni finché un piano nazionale non stabilisca quanti impianti servono e dove; altri chiedono una valutazione degli effetti cumulativi e regole chiare su chi paga le opere. La concentrazione che motiva queste richieste è documentata, e la richiesta di una valutazione d'insieme non dipende dall'esattezza delle cifre più contestate. Alcune stime circolate, come quella che attribuisce ai progetti lombardi in valutazione un decimo del fabbisogno nazionale, sono possibili in via di calcolo ma non dimostrate.

== Che cosa decide chi ha ragione
<che-cosa-decide-chi-ha-ragione>
Le due letture principali, «l'effetto è gestibile» e «il rischio è alto», non si escludono: dipendono da condizioni che oggi nessuno è in grado di verificare del tutto.

La prima regge meglio se si costruisce solo una parte limitata dei progetti richiesti, se i consumi crescono gradualmente, se le opere di rete vengono programmate e pagate con regole chiare e se la flessibilità promessa diventa un impegno verificabile.

La seconda acquista forza se molti progetti grandi si concentrano sugli stessi punti della rete, entrano in funzione prima che le linee e le centrali siano pronte, prelevano senza pause e i costi per adeguare la rete ricadono su tutti gli utenti.

Per sapere quale delle due si sta realizzando servirebbero dati che oggi non sono pubblici: quante richieste arrivano davvero all'allacciamento, quanta potenza prelevano gli impianti in esercizio, chi paga le opere a monte, quanta flessibilità è impegnata per contratto.

== In breve
<in-breve>
- I data center usano oggi una piccola parte dell'elettricità mondiale; per l'Italia il gestore della rete prevede circa il tre per cento entro il 2030, ma un dato misurato sui consumi attuali non c'è.
- Il problema principale non è l'energia di un anno, ma la potenza da portare in pochi punti della rete, dove le opere richiedono anni.
- Le richieste di allacciamento sono molto più grandi di quanto si costruirà: solo una piccola frazione arriva a un contratto, ma la loro quantità complica la programmazione della rete.
- Le regole sull'accesso alla rete sono in discussione; le principali proposte puntano a dare priorità ai progetti maturi.
- Operatori, istituzioni e comitati concordano sul fatto che le richieste siano gonfiate; divergono su quanto il resto sia gestibile e su chi debba pianificarlo.

