#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 10", "Le regole")
Fino a pochi anni fa, in Italia, nessuna legge parlava espressamente di data center. Si costruivano come capannoni produttivi, con le autorizzazioni di qualunque edificio industriale e, per i motori di emergenza, quelle previste per gli impianti di combustione. Tra il 2023 e il 2026 sono arrivate regole europee sulla trasparenza, un procedimento nazionale dedicato, una legge lombarda e le sue modifiche, mentre altre norme sono in preparazione. Il risultato è un quadro a più piani, in cui ogni livello di governo ha un pezzo della decisione. Questo capitolo prova a spiegare chi decide che cosa, e intorno a che cosa si discute.

#figure(image("/guida/grafici/cap10_atti.png", width: 100.0%, alt: "Figura 10.1. Le principali tappe delle regole sui data center tra il 2024 e il 2027, per livello: Unione europea, Italia, Lombardia."),
  caption: [
    Figura 10.1. Le principali tappe delle regole sui data center tra il 2024 e il 2027, per livello: Unione europea, Italia, Lombardia.
  ]
)

== L'Europa: trasparenza ed efficienza
<leuropa-trasparenza-ed-efficienza>
L'Unione europea non decide dove si costruiscono i data center, ma chiede di sapere quanto consumano.

La #strong[direttiva sull'efficienza energetica] del 2023 obbliga i gestori dei data center di una certa dimensione, dai cinquecento kilowatt di potenza dei computer in su, a comunicare ogni anno una serie di informazioni: quanta energia usano, quanta acqua, quanta energia rinnovabile, quanto calore recuperano, insieme agli indicatori di efficienza come il PUE e il WUE (capitolo 3). Un regolamento del 2024 stabilisce come calcolarli. I dati dei singoli impianti vanno in una banca dati europea e restano in gran parte riservati; si pubblicano aggregati per Paese, e i gestori devono renderne pubblica una parte sul proprio sito. L'Italia ha recepito l'obbligo con un decreto del 2024. Se e quanti gestori italiani lo rispettino, le fonti non lo dicono.

Altre regole europee sono in arrivo. La Commissione ha proposto nel 2026 un sistema comune di valutazione, una sorta di «etichetta» per i data center, con le prime valutazioni previste nel 2027. Sono in preparazione standard minimi di prestazione, cioè livelli di efficienza da rispettare. E una proposta di regolamento sul cloud e l'intelligenza artificiale chiede a ogni Stato almeno una «zona di accelerazione» in cui autorizzare i data center più in fretta, con l'obiettivo politico di triplicare in pochi anni la capacità europea. L'Europa spinge quindi in due direzioni insieme: più trasparenza ed efficienza, ma anche più velocità nel costruire.

== Lo Stato: un procedimento unico e le valutazioni ambientali
<lo-stato-un-procedimento-unico-e-le-valutazioni-ambientali>
#strong[Il procedimento unico.] Un decreto-legge del 2026 ha stabilito che l'autorizzazione per costruire e far funzionare un data center si rilascia in un unico procedimento, che dura al massimo dieci mesi e mette insieme le diverse autorizzazioni. A guidarlo è l'autorità competente per l'autorizzazione integrata ambientale (AIA), il permesso che riguarda gli impianti con maggiori effetti sull'ambiente. Quale sia questa autorità dipende non dalla potenza dei computer ma da quella dei motori di emergenza.

#strong[Le soglie dei motori.] Le norme ambientali misurano i data center attraverso la potenza termica complessiva dei loro gruppi elettrogeni (capitolo 4).

- Sotto una certa soglia bastano autorizzazioni più semplici, e il procedimento unico non si applica.
- Sopra quella soglia serve l'AIA. In Lombardia la rilascia la Regione per gli impianti intermedi; per i più grandi e per quelli dichiarati di interesse strategico nazionale è competente lo Stato.
- Oltre certe potenze serve anche una valutazione ambientale statale: prima una verifica, per capire se il progetto debba essere esaminato a fondo, e oltre un'altra soglia una vera valutazione d'impatto ambientale (VIA).

#figure(image("/guida/grafici/cap10_competenze.png", width: 100.0%, alt: "Figura 10.2. Chi decide, secondo la potenza dei motori di emergenza: autorizzazioni generali, autorizzazione ambientale regionale o statale, verifica e valutazione d’impatto ambientale."),
  caption: [
    Figura 10.2. Chi decide, secondo la potenza dei motori di emergenza: autorizzazioni generali, autorizzazione ambientale regionale o statale, verifica e valutazione d'impatto ambientale.
  ]
)

Ne viene un incastro: per molti progetti lombardi la Regione guida il procedimento unico, mentre la valutazione ambientale la fa il Ministero dell'Ambiente, con tempi dimezzati. I documenti che i proponenti depositano presso il ministero sono oggi la fonte pubblica più ricca sui singoli progetti (capitolo 12).

#strong[L'interesse strategico nazionale.] Il ministero delle Imprese può dichiarare un programma di data center «di preminente interesse strategico nazionale». La dichiarazione non è un'autorizzazione, ma porta la competenza allo Stato e accelera le procedure. Nel 2026 è stata usata per diversi programmi, a partire dal campus K2 a sud di Milano.

#strong[I cantieri aperti.] In Parlamento è in esame una legge delega che chiede al governo di riordinare tutta la materia: procedure semplificate con tempi massimi, priorità di accesso alla rete, priorità alle aree industriali dismesse, regole uniformi per i motori diesel e priorità all'uso pieno dei data center esistenti. Approvata dalla Camera all'inizio del 2026, in autunno era ancora all'esame del Senato. A fine novembre 2026 il ministero delle Imprese, secondo un'agenzia di stampa, ha inviato a Regioni, Comuni e operatori una proposta di linee guida nazionali. Le regole sull'accesso alla rete elettrica, infine, seguono un percorso proprio, descritto nel capitolo 5.

== La Lombardia: una legge, due delibere, una modifica
<la-lombardia-una-legge-due-delibere-una-modifica>
La Lombardia è stata la prima Regione a dotarsi di una legge sui data center, approvata a fine maggio 2026 e pubblicata a giugno. I suoi punti principali:

- Le soglie si misurano sulla #strong[potenza richiesta per l'allacciamento], non su quella dei motori. Oltre una soglia bassa, pochi megawatt, il data center deve stare in un'area a destinazione produttiva; oltre un'altra il progetto ha «rilevanza sovracomunale» e va discusso con i Comuni vicini; per i più grandi la discussione la convoca la Regione.
- La legge indica #strong[aree prioritarie], come quelle dismesse o già urbanizzate, e rende più caro costruire altrove: il contributo di costruzione raddoppia su suolo agricolo fuori dalle aree prioritarie e triplica nelle aree protette.
- Tra le priorità c'è un raffreddamento che non usi acqua dell'acquedotto o destinata all'irrigazione.

Ad agosto la Giunta ha approvato due delibere attuative: una sulle priorità di insediamento e sui contenuti della relazione energetica, l'altra con le linee di indirizzo per i procedimenti. Chiedono, tra l'altro, di massimizzare le rinnovabili nel sito e di studiare la fattibilità del recupero del calore; fissano le regole per i motori di emergenza e chiariscono che l'autorizzazione unica non comprende le opere della rete elettrica a monte.

A fine novembre 2026 il Consiglio regionale ha approvato alcune #strong[modifiche] alla legge. Secondo la stampa prevedono contributi di costruzione molto più alti su terreni agricoli e in aree protette, almeno il sessanta per cento di energia rinnovabile, anche tramite certificati, raffreddamento a circuito chiuso e recupero del calore, limiti all'acqua di raffreddamento con eccezioni, connessioni su stazioni elettriche esistenti o autorizzate e un piano attuativo per costruire su terreni agricoli.

== La Città metropolitana e i Comuni
<la-città-metropolitana-e-i-comuni>
Il territorio, alla fine, lo governano i piani urbanistici. La #strong[Città metropolitana di Milano] ha approvato una variante del proprio piano territoriale con criteri per individuare le aree adatte ai data center, e chiede tra l'altro che il gestore della rete attesti le misure per inserire le opere elettriche nel paesaggio. I #strong[Comuni] decidono con i loro piani di governo del territorio: un data center su un'area non prevista richiede una variante, e quindi un voto del Consiglio comunale. Per questo molti conflitti passano dalle aule consiliari dei comuni dell'hinterland.

== Semplificare o regolare più strettamente?
<semplificare-o-regolare-più-strettamente>
#strong[Chi chiede di semplificare], soprattutto le associazioni degli operatori e delle imprese, sostiene che energia, reti, urbanistica e autorizzazioni non possono più essere gestite separatamente. Un procedimento unico con tempi certi darebbe certezza agli investitori e benefici concreti alle comunità; le code di allacciamento si ridurrebbero con costi e garanzie proporzionati alla potenza richiesta e con priorità ai progetti maturi, senza divieti generali. Il ministero delle Imprese presenta la velocità come condizione per non perdere investimenti.

#strong[Chi chiede regole più strette], come Legambiente Lombardia, sostiene che senza una pianificazione nazionale le autorizzazioni caso per caso spingono verso i terreni agricoli; chiede valutazioni ambientali strategiche sulle aree libere, fotovoltaico e batterie al posto dei motori diesel, più trasparenza e partecipazione, e critica la procedura rapida con cui la legge regionale è stata modificata. Una rete di comitati chiede di sospendere le autorizzazioni finché un piano nazionale non stabilisca quanti data center servono e dove.

Le fonti permettono di valutare alcuni punti. Il tetto dei dieci mesi è in vigore, ma nessuno ha ancora misurato quanto durino davvero i procedimenti: l'argomento dei tempi certi non si può né confermare né smentire. In Lombardia le opere di rete restano fuori dal procedimento unico, quindi i dieci mesi non coprono i tempi delle linee elettriche. E c'è un punto di contatto: industria, ambientalisti, Comuni e comitati chiedono tutti un quadro nazionale coordinato. Il disaccordo riguarda il contenuto, accelerare o programmare, non la necessità di quel quadro. Anche le norme in discussione contengono elementi di entrambe le posizioni.

== In breve
<in-breve>
- L'Europa chiede ai data center di comunicare consumi di energia e acqua e prepara etichette e standard minimi, ma spinge anche a costruire più in fretta.
- Lo Stato ha introdotto un procedimento unico di al massimo dieci mesi; chi decide dipende dalla potenza dei motori di emergenza, non da quella dei computer.
- La legge lombarda del 2026 misura i progetti sulla potenza di allacciamento, indica aree prioritarie e rende più caro costruire su suolo agricolo; le modifiche di novembre stringono le condizioni.
- Città metropolitana e Comuni decidono attraverso i piani urbanistici: molti conflitti passano dai consigli comunali.
- Tutti chiedono un quadro nazionale; si discute se debba soprattutto accelerare o soprattutto programmare.

