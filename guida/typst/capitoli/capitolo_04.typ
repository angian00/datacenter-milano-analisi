#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 4", "Attenzione alle misure")
Nella discussione sui data center circolano molti numeri, e spesso sembrano contraddirsi. Un articolo parla di decine di gigawatt, un altro di qualche centinaio di megawatt; un comitato dice che un impianto «beve» quanto una cittadina, l'operatore risponde che l'acqua torna quasi tutta in falda; un'azienda dichiara emissioni pari a zero, un ricercatore calcola migliaia di tonnellate di anidride carbonica. Non sempre qualcuno sbaglia o mente. Molto più spesso si stanno misurando cose diverse con parole simili.

Questo capitolo non contiene dati nuovi. Raccoglie gli equivoci più frequenti, quelli che si incontrano in quasi tutti i temi, e suggerisce che cosa chiedere a un numero prima di usarlo. Le parole tecniche sono spiegate nel capitolo 3; qui interessa come si combinano, e dove si inciampa.

== Potenza ed energia
<potenza-ed-energia>
La distinzione più importante è quella tra potenza ed energia.

La #strong[potenza] dice quanta elettricità serve in un certo istante. Si misura in watt e nei suoi multipli: kilowatt (kW), megawatt (MW, mille kilowatt), gigawatt (GW, mille megawatt). Un forno di casa ha una potenza di un paio di kilowatt; un grande data center di decine o centinaia di megawatt.

L'#strong[energia] dice quanta elettricità si è usata in un certo periodo. Si misura in wattora e nei suoi multipli: kilowattora (kWh, quelli della bolletta), megawattora (MWh), gigawattora (GWh), terawattora (TWh). È la potenza moltiplicata per il tempo: un forno da due kilowatt acceso per un'ora consuma due kilowattora.

Le due grandezze servono a domande diverse. L'energia di un anno dice quanto pesa un impianto sul consumo elettrico di una regione o di un Paese, e da essa si calcolano le emissioni. La potenza dice che cosa deve reggere la rete in ogni momento, in un punto preciso: è la grandezza che conta per costruire linee e cabine. Un data center che consuma «poco» rispetto alla Lombardia in un anno può comunque richiedere, in un'area, una potenza che la rete locale non ha.

Per passare dall'una all'altra serve sapere quanto l'impianto lavora davvero rispetto al massimo. Un data center non usa sempre tutta la potenza per cui è costruito, soprattutto nei primi anni, quando le sale si riempiono un po' alla volta. Questo rapporto, il #strong[fattore di utilizzo], non è quasi mai dichiarato, ed è una delle ipotesi che più spostano le stime: lo stesso impianto può consumare in un anno il doppio o la metà a seconda di quanto è pieno.

== Quale potenza?
<quale-potenza>
Anche restando alla sola potenza, la parola copre almeno quattro cose diverse.

- La #strong[potenza IT] è quella delle apparecchiature informatiche: server, dischi, apparati di rete. È la misura che usano di solito gli operatori e gli osservatori di mercato per dire quanto è grande un data center.
- La #strong[potenza prelevata dalla rete] comprende anche raffreddamento, illuminazione e perdite. È più alta della potenza IT; di quanto dipende dall'efficienza dell'impianto (il PUE, spiegato nel capitolo 3).
- La #strong[potenza di connessione] è quella che il data center chiede al gestore della rete di poter prelevare. È un tetto contrattuale, non un consumo: l'impianto può restarne sotto per anni.
- La #strong[potenza termica] dei gruppi elettrogeni di emergenza misura il combustibile che i motori bruciano a pieno regime. Si scrive in megawatt termici (MWt) ed è la grandezza su cui la legge fissa le soglie per le autorizzazioni ambientali. Non si confronta con le altre: misura il calore del gasolio, non l'elettricità.

#figure(image("/guida/grafici/cap4_potenze.png", width: 100.0%, alt: "Figura 4.1. Dove si misurano le diverse potenze di un data center, dalla rete elettrica alla sala dei server. Schema senza valori."),
  caption: [
    Figura 4.1. Dove si misurano le diverse potenze di un data center, dalla rete elettrica alla sala dei server. Schema senza valori.
  ]
)

Spesso un articolo o un comunicato scrive solo «un data center da 100 megawatt», senza dire quale potenza intende. In questi casi il numero dice poco. Anche le soglie delle norme usano grandezze diverse: la legge lombarda del 2026 fissa le sue soglie sulla potenza di connessione, le norme ambientali nazionali sulla potenza termica dei motori, il regolamento europeo sull'obbligo di comunicare i dati sulla potenza IT. Un impianto può essere «piccolo» per una regola e «grande» per un'altra.

== Una richiesta non è un impianto
<una-richiesta-non-è-un-impianto>
Il numero che più ha colpito l'opinione pubblica è quello delle richieste di allacciamento alla rete. Sommate, in Lombardia valgono una potenza vicina a quella che serve all'Italia intera nell'ora di massimo consumo dell'anno. Ma una richiesta è una domanda presentata al gestore della rete, non un impianto in costruzione, e tanto meno un consumo.

Lo stesso progetto può presentare più richieste in punti diversi della rete, per vedere dove l'allacciamento è più rapido o meno caro; molti progetti si fermano prima di arrivare a un contratto. Il gestore della rete nazionale ha detto esplicitamente che il totale delle richieste non è realistico, e alla fine del 2024 solo pochi punti percentuali della potenza richiesta in Italia risultavano in costruzione o in funzione#footnote[Terna, intervento al convegno ANCI Lombardia del 9 giugno 2025; quota delle richieste in realizzazione o in esercizio a fine 2024 calcolata dai dati Terna.]. Per capire quanto spazio occuperanno davvero i data center sulla rete servono le richieste che hanno superato le fasi successive, quelle con un preventivo accettato o vicine all'allacciamento: sono una piccola parte del totale.

C'è poi un secondo passaggio: anche un impianto allacciato non preleva subito tutta la potenza del contratto. Tra le richieste e il consumo reale ci sono quindi due filtri, quanti progetti si realizzano e quanto si riempiono, e nessuna fonte pubblica dice oggi quanto valgano.

== Prelevare acqua non è consumarla
<prelevare-acqua-non-è-consumarla>
Per l'acqua l'equivoco è simile. Tre grandezze si confondono spesso.

- Il #strong[prelievo] è l'acqua tolta da una fonte naturale: un pozzo, un fiume, un canale.
- L'#strong[acqua in ingresso] è quella che arriva al data center da qualunque fonte, compreso l'acquedotto.
- Il #strong[consumo] è la parte che non torna all'ambiente, perché evapora nelle torri di raffreddamento o resta nei processi.

Un impianto che preleva molta acqua di falda per raffreddare e poi la restituisce, più calda, in falda o in un canale, ha un prelievo alto e un consumo basso. Un impianto che raffredda facendo evaporare l'acqua può prelevarne meno, ma ne consuma una quota maggiore. Gli effetti sono diversi: nel primo caso contano la temperatura e la qualità dell'acqua restituita, nel secondo l'acqua che viene a mancare.

#figure(image("/guida/grafici/cap4_acqua.png", width: 100.0%, alt: "Figura 4.2. Prelievo, acqua in ingresso, consumo e scarico: che cosa misura ciascuna grandezza. Schema senza valori."),
  caption: [
    Figura 4.2. Prelievo, acqua in ingresso, consumo e scarico: che cosa misura ciascuna grandezza. Schema senza valori.
  ]
)

Anche gli indicatori ufficiali non misurano la stessa cosa: l'indice di consumo d'acqua della norma tecnica internazionale si basa sull'acqua consumata, quello che il regolamento europeo chiede di comunicare sull'acqua in ingresso. Due valori con lo stesso nome, calcolati su basi diverse, non si confrontano. E c'è anche l'acqua che non si vede: quella usata dalle centrali elettriche per produrre l'elettricità che il data center consuma. Alcuni studi la sommano, altri no. Il capitolo 6 torna su questi punti.

== Due modi di contare le emissioni
<due-modi-di-contare-le-emissioni>
Le emissioni dovute all'elettricità di un data center si possono calcolare in due modi, entrambi previsti dallo standard internazionale più diffuso per i bilanci delle aziende.

Il #strong[metodo per localizzazione] moltiplica l'energia consumata per le emissioni medie della rete elettrica del luogo: in Italia, il mix di fonti rinnovabili, gas e altre fonti che alimenta la rete nazionale.

Il #strong[metodo di mercato] tiene conto dei contratti che l'azienda ha firmato: se ha comprato energia rinnovabile con un contratto di lungo periodo o con certificati di origine, quella parte conta come energia senza emissioni. La parte non coperta da contratti si calcola con il «mix residuo», cioè quello che resta della rete dopo aver tolto l'energia rinnovabile già venduta ad altri, ed è quindi più ricco di fonti fossili della media.

Lo stesso impianto, nello stesso anno, può avere emissioni vicine a zero con il metodo di mercato e di molte migliaia di tonnellate con quello per localizzazione. Le due cifre rispondono a domande diverse: la prima dice che cosa l'azienda ha comprato, la seconda che cosa succede sulla rete dove l'impianto si trova. Non si sottraggono l'una dall'altra, e la differenza tra le due non è di per sé una riduzione delle emissioni del Paese: lo diventa solo se i contratti fanno costruire impianti rinnovabili che altrimenti non ci sarebbero. Su questo il disaccordo è aperto, e lo racconta il capitolo 8.

== Annunciato, previsto, realizzato
<annunciato-previsto-realizzato>
Per gli investimenti e i posti di lavoro la domanda da fare è: «di che fase stiamo parlando?».

Un #strong[investimento annunciato] è una cifra comunicata da un'azienda o da un ente, spesso per un programma di più anni e più siti. Un #strong[investimento realizzato] è spesa effettivamente sostenuta. Le stime di mercato più citate mostrano che gli annunci per i prossimi anni valgono, in media all'anno, alcune volte la spesa realizzata negli anni passati#footnote[Osservatorio Data Center del Politecnico di Milano, edizione 2026, come riportata dalla stampa (gennaio 2026): circa 25 miliardi di euro previsti nel 2026-2028 da progetti annunciati, contro circa 7 miliardi realizzati nel 2023-2025.]. Non è un'anomalia: gli annunci comprendono progetti che slitteranno o non si faranno. Ma vuol dire che sommare gli annunci e chiamarli «investimenti» porta fuori strada.

Per il lavoro conta distinguere tra il #strong[cantiere], che dura qualche anno e occupa molte persone, e l'#strong[esercizio], che dura decenni con poche persone per edificio; e tra posti diretti, posti presso i fornitori e posti generati dalla spesa dei redditi. Contano anche le unità di misura: «occupati», «posti di lavoro», «unità di lavoro annue». Un esempio aiuta. Per uno stesso campus il proponente, tramite il ministero, ha parlato in un comunicato di «fino a 8.000 occupati» nel cantiere e, qualche mese dopo, di circa 2.000 unità di lavoro all'anno per quattro anni#footnote[Ministero delle Imprese e del made in Italy, comunicati di giugno e agosto 2026 sul campus K2 di Zibido San Giacomo e Lacchiarella, con cifre del proponente.]. Potrebbero essere la stessa cifra contata in due modi: 2.000 per quattro fa 8.000. Il titolo di giornale, però, è molto diverso.

== Di quale Milano parliamo?
<di-quale-milano-parliamo>
Anche i confini cambiano da una fonte all'altra. «Milano» può voler dire il Comune, la Città metropolitana, l'«area di Milano» del gestore della rete, che segue i confini della rete elettrica e non quelli amministrativi, oppure un perimetro non dichiarato. Una quota «milanese» del settanta per cento e una del cinquanta per cento possono essere entrambe corrette, se misurano territori o anni diversi. Lo stesso vale per le date: cifre di anni diversi messe in fila possono sembrare una crescita o un calo che in realtà non c'è.

== Un numero va sempre confrontato
<un-numero-va-sempre-confrontato>
L'ultimo equivoco è il numero isolato. «Cinquecento gigawattora l'anno» non dice nulla a chi non sa quanti ne consuma la Lombardia; «quarantamila metri cubi d'acqua» non dice se sono tanti o pochi per la falda di quella zona. Ogni cifra ha senso solo accanto a un termine di paragone: il consumo elettrico della regione, la capacità della rete in quel punto, i prelievi d'acqua dello stesso territorio, le emissioni del Paese.

Il paragone giusto dipende dalla domanda. Una quota piccola sul totale regionale non esclude un problema locale: una cabina elettrica satura, un pozzo in una zona dove la falda è già sfruttata. Al contrario, un numero grande in assoluto può essere poco rilevante rispetto al sistema in cui si inserisce. Conviene diffidare sia di chi presenta un numero senza confronto, sia di chi sceglie solo il confronto che fa più effetto.

== Che cosa chiedere a un numero
<che-cosa-chiedere-a-un-numero>
Prima di usare una cifra sui data center, conviene porsi alcune domande.

+ #strong[Che cosa misura?] Potenza o energia; quale potenza; prelievo o consumo d'acqua; emissioni con quale metodo.
+ #strong[Di quale fase si tratta?] Richiesta, progetto, autorizzazione, cantiere, impianto in funzione.
+ #strong[Su quale territorio e in quale anno?]
+ #strong[Chi la dice?] Un ente pubblico, l'operatore, un'associazione di categoria, un comitato, un giornale che riporta una di queste voci.
+ #strong[Rispetto a che cosa?] Qual è il termine di confronto, e se è quello adatto alla domanda.

Non sempre si trovano tutte le risposte. Ma anche sapere che una cifra non dice quale potenza misura, o non ha un termine di confronto, è un'informazione utile.

== In breve
<in-breve>
- Potenza ed energia sono grandezze diverse: la prima conta per la rete, la seconda per i consumi e le emissioni di un anno.
- «Potenza» può indicare la potenza dei computer, quella prelevata dalla rete, quella chiesta in allacciamento o quella termica dei motori di emergenza: non si confrontano tra loro.
- Le richieste di allacciamento non sono impianti: solo una piccola parte diventa un data center in funzione.
- Prelevare acqua non è consumarla, e le emissioni dell'elettricità si contano in due modi che rispondono a domande diverse.
- Annunci e spesa realizzata, cantiere ed esercizio, confini e anni diversi: prima di usare un numero, chiedersi che cosa misura e rispetto a che cosa.

