#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 1", "Che cos'è un data center")
== Un edificio costruito per i computer
<un-edificio-costruito-per-i-computer>
Un data center, in italiano «centro dati», è un edificio, o un gruppo di edifici, fatto per ospitare computer che lavorano senza sosta e tutto ciò che serve a tenerli accesi, collegati e freschi. Non è un ufficio con qualche computer in una stanza: qui i computer sono la ragione dell'edificio, e le persone che ci lavorano sono poche rispetto allo spazio occupato.

Può sembrare strano, ma non esiste una definizione unica di data center valida per tutti. L'Unione europea ne ha una generale, nata però per le statistiche sull'energia: serve a contare quanta elettricità consumano queste strutture, non a decidere dove e come si possono costruire. Un regolamento europeo del 2024, quello che obbliga i data center più grandi a comunicare i propri consumi, non dà una definizione generale ma distingue i centri in base a chi li gestisce. La legge della Regione Lombardia del 2026 ne dà una sua, molto ampia, e insieme rinvia alle definizioni europee. Il decreto nazionale dello stesso anno si rifà invece al regolamento europeo.

Per chi legge questa guida la conseguenza pratica è semplice: «data center» può indicare una sala in un edificio aziendale come un campus di diversi capannoni su decine di ettari. Quando si discute di un progetto, conviene sempre chiedere di che cosa si parla esattamente.

== Che cosa c'è dentro
<che-cosa-cè-dentro>
Dentro un data center si possono riconoscere alcune parti principali. Non tutte sono descritte con lo stesso dettaglio nei documenti pubblici, ma l'insieme è abbastanza chiaro.

#strong[Le apparecchiature informatiche.] Sono il cuore dell'edificio. Il regolamento europeo le divide in tre famiglie: i #strong[server], cioè i computer che fanno i calcoli e fanno funzionare i servizi; le #strong[apparecchiature di archiviazione], che conservano i dati; le #strong[apparecchiature di rete], che collegano i server tra loro e con il resto del mondo. Stanno in armadi metallici chiamati #emph[rack], allineati in file nelle sale dei server. Nei documenti tecnici tutto questo insieme si chiama «IT», dall'inglese #emph[information technology].

#strong[L'alimentazione elettrica.] L'elettricità arriva dalla rete e deve raggiungere ogni armadio senza interruzioni. Per questo, tra la rete e le sale ci sono trasformatori e quadri elettrici, e soprattutto due sistemi di riserva:

- i #strong[gruppi di continuità], chiamati UPS, che funzionano come una grande riserva a batteria: se la corrente manca, intervengono subito e tengono accesi i computer;
- i #strong[gruppi elettrogeni], cioè motori che producono elettricità nel sito quando la rete non la fornisce. Sono i motori diesel che si vedono nei cortili dei data center.

#strong[Il raffreddamento.] Tutta l'elettricità che entra nei computer esce sotto forma di calore. Se non lo si porta via, le macchine si surriscaldano e si fermano. Il calore si può togliere con l'aria oppure con l'acqua, e le diverse tecnologie consumano in proporzioni diverse elettricità e acqua (se ne parla nei capitoli 3 e 6). Un esempio ben documentato è un centro di calcolo pubblico negli Stati Uniti raffreddato ad acqua: l'acqua arriva ai computer tiepida, intorno ai 24 gradi, ne esce intorno ai 38 e viene poi raffreddata con torri evaporative, senza bisogno di frigoriferi.#footnote[National Laboratory of the Rockies (già NREL), pagina «Warm-water liquid cooling», 4 dicembre 2025.].

#strong[Gli impianti di servizio.] Illuminazione, sistemi di sicurezza, sorveglianza, controllo degli accessi. Spiegano, tra l'altro, perché questi edifici hanno recinzioni alte e telecamere.

#strong[Le connessioni.] Un data center ha senso solo se è collegato: alla rete elettrica, con una linea dedicata che nei casi più grandi è ad alta tensione, e alle reti di telecomunicazione, attraverso cui passano i dati. La vicinanza a queste reti è una delle ragioni per cui i data center si concentrano in poche città, come Milano (vedi il capitolo 2).

#figure(image("/guida/grafici/cap1_componenti.png", width: 100.0%, alt: "Figura 1.1. Le parti di un data center: le apparecchiature informatiche nelle sale dei server, l’alimentazione con i sistemi di riserva, il raffreddamento e le connessioni con l’esterno."),
  caption: [
    Figura 1.1. Le parti di un data center: le apparecchiature informatiche nelle sale dei server, l'alimentazione con i sistemi di riserva, il raffreddamento e le connessioni con l'esterno.
  ]
)

== Quattro tipi, nessun confine netto
<quattro-tipi-nessun-confine-netto>
Chi legge articoli o documenti sui data center incontra spesso alcune parole inglesi. Indicano modi diversi di gestire un data center e di venderne i servizi.

- #strong[Enterprise], cioè aziendale: un'azienda, per esempio una banca, costruisce e gestisce un data center per le proprie esigenze, e solo per quelle.
- #strong[Colocation], cioè «coubicazione»: un operatore costruisce l'edificio e affitta ai clienti lo spazio, l'energia, il raffreddamento e i collegamenti. I clienti portano i propri server e li gestiscono. È un po' come un condominio per computer: l'operatore pensa ai muri e agli impianti, ogni inquilino all'arredamento.
- #strong[Hyperscale]: i grandi campus delle aziende che forniscono servizi cloud a livello mondiale. Uno studio commissionato dall'organismo europeo dei regolatori delle telecomunicazioni li descrive come impianti con una potenza informatica di decine o anche centinaia di megawatt, molto automatizzati. Per avere un'idea, a fine 2025 tutti i data center italiani insieme arrivavano a circa 600 megawatt di potenza informatica: un solo grande campus può valerne una parte non piccola.
- #strong[Edge], cioè «di margine»: impianti piccoli e distribuiti, vicini agli utenti, per i servizi che devono rispondere in fretta. Lo stesso studio li colloca entro un paio di megawatt.

Sono etichette di mercato, utili per orientarsi, ma senza confini fissati da una norma: nessuno stabilisce da quanti megawatt in su un data center diventa «hyperscale». Quando un progetto viene presentato con una di queste parole, la parola descrive, non classifica.

Il regolamento europeo del 2024 usa invece una classificazione giuridica, basata su chi gestisce che cosa: il centro #strong[aziendale], che serve solo l'azienda che lo gestisce; il centro #strong[in coubicazione], dove i clienti installano e gestiscono i propri server; il centro #strong[in co-hosting], dove l'operatore fornisce come servizio sia l'edificio e gli impianti sia i computer. Anche questa classificazione non dice nulla sulla dimensione. Le soglie che contano per le regole, per esempio quelle della legge lombarda, sono espresse in potenza, e se ne parla nei capitoli 4 e 10.

== Dove va l'energia
<dove-va-lenergia>
Un data center consuma elettricità per due grandi usi: far funzionare le apparecchiature informatiche e far funzionare tutto il resto, cioè soprattutto il raffreddamento e le perdite lungo il percorso dell'elettricità, dalla rete fino ai computer.

Quanta energia va al «resto»? Per l'Italia e per la Lombardia nessuno lo ha misurato e pubblicato: i dati disponibili vengono quasi tutti dagli Stati Uniti. Lì un rapporto del governo stima che nel 2024 il raffreddamento e la distribuzione dell'energia abbiano assorbito circa un terzo dell'elettricità dei data center, poco meno di qualche anno prima#footnote[Lawrence Berkeley National Laboratory per il Dipartimento dell'energia degli Stati Uniti, «United States Data Center Energy Usage Report, 2025 Update», giugno 2026: raffreddamento e distribuzione dell'energia al 36% nel 2018 e al 31% nel 2024; nel 2024 i data center statunitensi hanno usato il 4,7% dell'elettricità del Paese.]. Vent'anni fa, secondo un rapporto al Congresso americano, la quota era più alta: circa metà dell'energia che entrava in un data center non arrivava ai computer#footnote[US EPA con Lawrence Berkeley National Laboratory, «Report to Congress on Server and Data Center Energy Efficiency», agosto 2007, con dati del 2006.].

Il peso del raffreddamento cambia molto da un impianto all'altro. Secondo l'Agenzia internazionale dell'energia, nei grandi centri più efficienti vale una piccola parte del consumo, nell'ordine di un ventesimo o poco più; nei centri aziendali meno efficienti supera il trenta per cento, quasi un terzo#footnote[Agenzia internazionale dell'energia (IEA), «Energy and AI», 2025: circa il 7% negli hyperscale efficienti, oltre il 30% nei centri aziendali meno efficienti.].

Per riassumere questo rapporto il settore usa un indicatore chiamato #strong[PUE]: l'energia totale del data center divisa per l'energia usata dai soli computer. Un PUE di 1 vorrebbe dire che tutta l'energia va ai computer; un PUE di 1,5 che per ogni 100 unità che vanno ai computer, altre 50 vanno al raffreddamento e al resto. Secondo un'indagine di settore, in cui gli operatori dichiarano da sé i propri valori, la media mondiale è intorno a 1,5 ed è ferma da sei anni. Un PUE medio misurato per l'Italia non esiste. Il PUE ha anche un limite importante: dice quanto un centro è efficiente, non quanto consuma in tutto. Un centro enorme con un ottimo PUE consuma comunque molto più di un centro piccolo con un PUE mediocre. Il capitolo 3 torna su questo indicatore e sui suoi parenti per l'acqua e per il calore recuperato.

Un'altra avvertenza riguarda le parole. «Potenza» ed «energia» non sono la stessa cosa, e nei documenti sui data center la parola «potenza» indica almeno sette grandezze diverse: quella dei soli computer, quella chiesta al gestore della rete, quella dei motori di riserva, e altre ancora. Per questo questa guida ne usa soprattutto due: la #strong[potenza IT], cioè quella delle apparecchiature informatiche installate, e la #strong[potenza di prelievo], cioè quella che il data center chiede di poter prendere dalla rete, compreso il raffreddamento. La seconda è un tetto, non un consumo: l'impianto può usarne meno. Il capitolo 4 spiega perché confonderle porta a conclusioni sbagliate.

== Ridondanza: perché c'è sempre un motore di riserva
<ridondanza-perché-cè-sempre-un-motore-di-riserva>
Molti dei servizi ospitati in un data center non possono fermarsi: pagamenti, comunicazioni, servizi pubblici. Per questo un data center è progettato con la #strong[ridondanza]: ogni componente importante ha almeno un doppione pronto a sostituirlo, che si tratti di un'alimentazione, di una batteria o di un impianto di raffreddamento. Se un pezzo si guasta, o va fermato per la manutenzione, un altro ne prende il posto e i computer continuano a lavorare.

Il settore misura l'affidabilità con una scala in quattro livelli, chiamati #emph[Tier], proposta da un'organizzazione privata statunitense, l'Uptime Institute, che rilascia certificazioni ai gestori che le chiedono. Secondo la descrizione riportata dalla stampa specializzata#footnote[DatacenterDynamics, «Understanding data center tier classifications», articolo senza data.]:

- al #strong[primo livello] c'è solo la capacità di base, senza doppioni: per fare manutenzione bisogna spegnere una parte dell'impianto;
- al #strong[secondo] ci sono componenti di riserva (motori, batterie, raffreddamento), ma un solo percorso per portare energia e freddo ai computer;
- al #strong[terzo] sono doppi anche i percorsi, e la manutenzione si può fare senza spegnere i computer;
- al #strong[quarto] i sistemi di riserva sono separati tra loro e funzionano in parallelo, e le interruzioni in un anno si misurano in minuti.

C'è una regola che spiega molte delle discussioni sui data center lombardi: per raggiungere questi livelli valgono solo gli impianti installati nel sito. La rete elettrica pubblica, per quanto affidabile, non conta come riserva. Ne segue che un data center che punta a un livello alto deve poter produrre da sé l'elettricità che gli serve se la rete si ferma, e in pratica lo fa con i gruppi elettrogeni. Non a caso diversi progetti presentati in Lombardia per la valutazione ambientale prevedono gruppi elettrogeni di emergenza.

Questi motori stanno fermi quasi sempre, ma devono essere abbastanza potenti da reggere l'intero edificio. È per questo che, nelle regole lombarde e nazionali, la loro potenza conta per stabilire chi deve autorizzare il progetto e con quale procedura (vedi il capitolo 10), e che rumore ed emissioni dei motori compaiono tra le preoccupazioni dei vicini (vedi i capitoli 7 e 8).

== In breve
<in-breve>
- Un data center è un edificio costruito per ospitare computer che lavorano senza sosta, insieme agli impianti che li alimentano, li raffreddano e li collegano. Non esiste una definizione unica.
- Le parti principali sono le apparecchiature informatiche (server, archiviazione, rete), l'alimentazione con batterie e gruppi elettrogeni di riserva, il raffreddamento e le connessioni alla rete elettrica e alle telecomunicazioni.
- «Enterprise», «colocation», «hyperscale» ed «edge» indicano modi di gestione e ordini di grandezza, non categorie con confini fissati per legge.
- Una parte dell'energia, oggi negli Stati Uniti circa un terzo, non va ai computer ma soprattutto al raffreddamento; per l'Italia non ci sono misure pubbliche.
- La ridondanza spiega la presenza dei gruppi elettrogeni: per i livelli di affidabilità più alti, la rete pubblica non conta come riserva.

