#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 6", "Acqua e calore")
Tutta l'elettricità che entra in un data center finisce, alla fine, in calore. I computer scaldano come qualunque apparecchio elettrico, e lo fanno in spazi stretti e senza sosta: se il calore non venisse portato fuori, in pochi minuti le macchine si spegnerebbero per proteggersi. Il raffreddamento è quindi una parte essenziale dell'impianto, e da come è fatto dipende quanta acqua serve. Questo capitolo spiega le tecnologie, che cosa si sa dei consumi d'acqua nei progetti lombardi, quali regole valgono per la falda e che cosa si può fare del calore che esce.

== Raffreddare: un baratto tra acqua ed elettricità
<raffreddare-un-baratto-tra-acqua-ed-elettricità>
Le tecnologie di raffreddamento si possono raggruppare in tre famiglie (i termini sono spiegati anche nel capitolo 3).

#strong[Aria «a secco».] L'aria calda delle sale viene raffreddata da macchine simili a grandi condizionatori, che cedono il calore all'esterno con ventilatori, senza usare acqua. Il consumo d'acqua in sito è quasi nullo, ma servono più elettricità e quindi più energia dalle centrali, specie nei giorni caldi.

#strong[Aria con acqua che evapora.] Si sfrutta lo stesso principio del sudore: l'acqua che evapora porta via calore. Torri di raffreddamento o pannelli bagnati raffreddano l'aria o l'acqua dei circuiti consumando molta meno elettricità, ma una parte dell'acqua se ne va in vapore e non torna. Spesso si usa solo nei mesi caldi, come aiuto al sistema ad aria.

#strong[Liquido.] Il liquido arriva direttamente sui componenti più caldi dei server, attraverso piastre fredde, o li avvolge. Asporta il calore in modo molto più efficiente dell'aria, consuma meno elettricità per il raffreddamento e permette di mettere molti più computer nello stesso spazio, come serve per l'intelligenza artificiale. Il calore portato fuori si può poi disperdere a secco o con evaporazione.

Il punto chiave è il #strong[baratto]: con l'aria, far evaporare acqua fa risparmiare elettricità, e viceversa. E poiché anche le centrali elettriche usano acqua, risparmiare acqua in sito può voler dire consumarne di più altrove. Su questo le fonti concordano almeno qualitativamente. Concordano anche su un altro punto: il clima conta quanto la tecnologia. Lo stesso impianto consuma più acqua d'estate che d'inverno, e la stessa tecnologia consuma molto di più in una città calda e secca che in una fresca. Le stime più dettagliate vengono però da simulazioni e da dati americani, non dal clima della pianura padana.

#figure(image("/guida/grafici/cap6_tecnologie.png", width: 100.0%, alt: "Figura 6.1. Consumo d’acqua in sito per famiglia di raffreddamento: quasi nullo con l’aria a secco e con il liquido raffreddato a secco, più alto con l’evaporazione. Valori indicativi da studi americani."),
  caption: [
    Figura 6.1. Consumo d'acqua in sito per famiglia di raffreddamento: quasi nullo con l'aria a secco e con il liquido raffreddato a secco, più alto con l'evaporazione. Valori indicativi da studi americani.
  ]
)

== Quanta acqua, nei progetti lombardi
<quanta-acqua-nei-progetti-lombardi>
Per l'Italia non c'è un dato pubblico sul consumo d'acqua dei data center nel loro insieme. Per i singoli impianti le informazioni migliori stanno nei documenti che le aziende depositano per le autorizzazioni ambientali.

Tre progetti di Microsoft nella zona di Milano e di Pavia, a Bornasco, Peschiera Borromeo e Settimo Milanese, dichiarano il loro fabbisogno: per ciascuno, qualche decina di migliaia di metri cubi d'acqua all'anno per la climatizzazione, presi soprattutto da pozzi. Tutti usano raffreddamento ad aria aiutato dall'evaporazione nei mesi caldi. Rispetto ai prelievi per l'acqua potabile della Lombardia è una frazione minima, sotto il decimillesimo#footnote[Studi preliminari ambientali depositati da Microsoft presso il Ministero dell'Ambiente per i progetti di Bornasco, Peschiera Borromeo e Settimo Milanese (circa 46.000, 44.000 e 15.000 metri cubi all'anno). Prelievi per uso potabile in Lombardia nel 2024: circa 1,4 miliardi di metri cubi (Istat).]. Il progetto di Bornasco, per esempio, chiede di prelevare in media un paio di litri al secondo, cinquanta volte meno della soglia oltre la quale la legge parla di «grandi derivazioni». Il data center ML9 di Equinix, a Settimo Milanese, prevede acqua di rete solo per riempire i circuiti la prima volta e per rabboccarli.

Sono previsioni dei proponenti, non misure. L'unico dato misurato per un impianto milanese è quello pubblicato da Microsoft per un suo data center già in funzione, descritto nel capitolo 11: consuma poca acqua rispetto all'energia che usa, ma non dice con quale tecnologia si raffredda.

Il confronto con il totale regionale dice che, per l'acqua, il problema non è la Lombardia nel suo complesso. Le domande vere sono locali: da quale pozzo si preleva, in quale falda, in quali mesi, e se quel prelievo si somma a quelli di altri impianti vicini. Sono domande a cui i dati pubblici oggi rispondono solo in parte.

== La falda di Milano e le sue regole
<la-falda-di-milano-e-le-sue-regole>
A Milano tutta l'acqua dell'acquedotto viene dalla falda sotterranea, attraverso alcune centinaia di pozzi. È anche la risorsa a cui guardano i data center, sia per raffreddare sia, in prospettiva, per scambiare calore con il sottosuolo.

Le acque sotterranee sono pubbliche: per usarle serve una concessione. In Lombardia la rilascia la Regione per i prelievi grandi e, nel territorio milanese, la Città metropolitana per quelli piccoli. Un regolamento regionale del 2006 disciplina proprio l'uso della falda «per scambio termico»: chi preleva acqua per raffreddare o scaldare deve, di regola, restituirla nella stessa falda, prevedere il riciclo dove possibile e non alterarne le caratteristiche chimiche e fisiche. Una delibera regionale del 2017 ammette la restituzione solo nella prima falda, quella più vicina alla superficie, e fissa un limite alla differenza di temperatura tra l'acqua prelevata e quella restituita.

La legge regionale sui data center del 2026 chiede di evitare l'acqua dell'acquedotto e quella destinata all'irrigazione e di preferire tecnologie che ne usino poca; secondo la stampa, le modifiche di novembre aggiungono il raffreddamento a circuito chiuso e limiti all'acqua di raffreddamento, con eccezioni.

== Le posizioni
<le-posizioni>
#strong[Chi teme un consumo importante] ricorda che con l'evaporazione un data center può consumare litri d'acqua per ogni kilowattora di energia dei computer, che a questi si aggiunge l'acqua usata dalle centrali elettriche e che il consumo cresce proprio d'estate, quando la risorsa scarseggia: nell'autunno 2026 i grandi laghi prealpini erano in gran parte lontani dal pieno. Residenti e associazioni di alcuni comuni interessati dai progetti contestano il consumo d'acqua, e alcuni comitati chiedono studi sugli effetti termici sulla falda per ogni impianto.

#strong[Chi lo ritiene contenibile] risponde che il consumo dipende dalla tecnologia scelta più che dalla presenza del data center: il raffreddamento a liquido o a secco elimina quasi del tutto l'evaporazione, e le norme europee obbligano ormai a comunicare i dati sull'acqua.

Entrambe le posizioni si appoggiano a dati veri, ma di sistemi diversi. I valori più alti vengono da impianti e climi americani e non si trasferiscono alla Lombardia; quelli più bassi spostano una parte del problema sull'elettricità. I tre progetti lombardi documentati stanno nella parte bassa delle stime, ma sono previsioni di un solo operatore. Il punto più delicato, quanto si scalda la falda quando l'acqua viene restituita, è regolato da norme i cui valori non sono facili da reperire.

== Il calore di scarto
<il-calore-di-scarto>
Il calore che i data center espellono è prodotto tutto l'anno, giorno e notte. L'idea di usarlo per scaldare le case attraverso il teleriscaldamento è attraente, e a Milano, dove una rete di teleriscaldamento esiste, se ne parla molto.

Il problema è la temperatura. L'aria che esce dalle sale è tiepida; l'acqua dei sistemi a liquido è più calda, ma in genere resta sotto la temperatura a cui lavorano le reti di teleriscaldamento. Per colmare la differenza servono pompe di calore, che a loro volta consumano elettricità. Il recupero è tecnicamente possibile e documentato, ma il bilancio netto, calore utile meno elettricità spesa per alzarne la temperatura, dipende da ogni impianto.

#figure(image("/guida/grafici/cap6_temperature.png", width: 100.0%, alt: "Figura 6.2. Temperature del calore in uscita da un data center (ad aria e a liquido) e temperatura a cui lavorano le reti di teleriscaldamento."),
  caption: [
    Figura 6.2. Temperature del calore in uscita da un data center (ad aria e a liquido) e temperatura a cui lavorano le reti di teleriscaldamento.
  ]
)

A Milano ci sono due iniziative con nomi e cognomi. La prima è un accordo tra A2A, che gestisce il teleriscaldamento cittadino, e Retelit, per un data center nella zona sud-ovest della città, che secondo l'annuncio del 2024 avrebbe fornito calore a circa un migliaio di famiglie in più a partire dal 2026. La seconda è un accordo preliminare firmato nel luglio 2026 tra A2A ed Equinix per il campus di Settimo Milanese: a regime potrebbe aumentare di circa un quinto il calore distribuito dalla rete milanese, con grandi pompe di calore e serbatoi di accumulo#footnote[A2A e Retelit, comunicato congiunto dell'agosto 2024 sul data center Avalon 3; A2A ed Equinix, comunicato del 2 luglio 2026 sul campus di Settimo Milanese.]. Sono previsioni delle aziende: non ci sono ancora dati misurati, e il secondo annuncio non indica una data di avvio.

Chi è favorevole vede nel calore dei data center una fonte continua e locale per il riscaldamento urbano; chi è scettico ricorda che le pompe di calore necessarie consumano molta elettricità e che le quote di calore effettivamente recuperato, negli studi, variano moltissimo da un caso all'altro. Le linee di indirizzo regionali chiedono ai progetti uno studio di fattibilità sul recupero del calore dove è compatibile: un passo per sapere quanto la promessa sia realizzabile, impianto per impianto.

== In breve
<in-breve>
- Raffreddare un data center è un baratto tra acqua ed elettricità: l'evaporazione fa risparmiare corrente ma consuma acqua; aria a secco e liquido consumano poca acqua in sito.
- Il clima conta quanto la tecnologia, e le stime più dettagliate vengono da studi americani, non dalla pianura padana.
- Tre progetti lombardi documentati dichiarano qualche decina di migliaia di metri cubi l'anno ciascuno, quasi tutti da pozzi: poco rispetto alla regione, ma le domande vere sono locali.
- A Milano l'acqua potabile viene tutta dalla falda; chi la usa per raffreddare deve, di regola, restituirla senza alterarla, con limiti di temperatura.
- Il recupero del calore per il teleriscaldamento è possibile ma richiede pompe di calore; a Milano esistono due accordi, senza ancora dati misurati.

