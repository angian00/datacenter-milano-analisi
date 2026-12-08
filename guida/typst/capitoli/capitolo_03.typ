#import "/libro/typst/stile.typ": *
#capitolo("Capitolo 3", "Le parole per capire")
Chi legge un articolo, una delibera o la relazione di un'azienda su un data center incontra presto sigle e parole tecniche. Molte sono semplici, una volta spiegate; altre sembrano dire una cosa sola e ne dicono diverse. Questo capitolo le raccoglie per gruppi: l'impianto, l'elettricità, l'efficienza, il raffreddamento, la riserva, le emissioni, le autorizzazioni. In fondo c'è una tabella delle sigle.

Qui si spiegano le parole. Gli errori che nascono dal confrontare misure diverse sono l'argomento del capitolo 4.

== L'edificio e chi lo usa
<ledificio-e-chi-lo-usa>
#strong[Data center] (in italiano anche «centro dati» o «centro di elaborazione dati») è il nome generico dell'edificio che ospita i computer e gli impianti che li fanno funzionare. Non esiste una definizione unica. L'Unione europea ne usa una nata per le statistiche sull'energia; la legge lombarda del 2026 ne ha scritta una propria. Nessuna delle due fissa una dimensione minima.

I computer stanno in armadi metallici chiamati #strong[rack], allineati nelle sale. Dentro ci sono i #strong[server] (i computer veri e propri), le apparecchiature di #strong[archiviazione] dei dati e quelle di #strong[rete], che li collegano fra loro e con l'esterno. Insieme formano le #strong[apparecchiature IT], dove IT sta per tecnologie dell'informazione. Tutto il resto (raffreddamento, impianti elettrici, illuminazione, sicurezza) si chiama #strong[infrastruttura].

Le regole europee distinguono i data center per chi li gestisce:

- il data center #strong[aziendale] serve solo le esigenze dell'azienda che lo gestisce;
- in quello #strong[in coubicazione], più noto con la parola inglese #strong[colocation], il gestore affitta spazio, energia, raffreddamento e collegamenti, e i clienti vi installano i propri server;
- in quello #strong[in co-hosting] il gestore fornisce come servizio anche le apparecchiature informatiche.

Nel linguaggio di mercato si usano poi altre etichette. #strong[Hyperscale] indica i grandi operatori del cloud, con impianti molto automatizzati, presenza in tutto il mondo e decine o centinaia di megawatt di potenza IT#footnote[BEREC (organismo europeo dei regolatori delle comunicazioni elettroniche), «External study on data centres», studio di PwC e PSNC, 30 gennaio 2026. Lo stesso studio indica per gli impianti edge una potenza massima di 2 MW.]. #strong[Edge] indica impianti piccoli e distribuiti, vicini agli utenti. Sono descrizioni, non categorie con confini precisi: quando un progetto si dice «hyperscale», la parola non dice da sola quanto è grande.

== Potenza ed energia
<potenza-ed-energia>
Sono le due parole che si confondono più spesso.

La #strong[potenza] dice quanta elettricità si usa in un dato istante. Si misura in watt e nei suoi multipli: #strong[kilowatt] (kW, mille watt), #strong[megawatt] (MW, mille kilowatt), #strong[gigawatt] (GW, mille megawatt). Per avere un'idea della scala: la potenza che serve all'Italia intera nell'ora di massimo consumo dell'anno è di qualche decina di gigawatt, come si è visto nell'introduzione.

L'#strong[energia] dice quanta elettricità si consuma in un periodo di tempo. Si misura in #strong[wattora] e nei multipli: kWh (la stessa unità della bolletta di casa), MWh, GWh, TWh. Un impianto che usasse 1 megawatt senza interruzione per un anno intero consumerebbe 8.760 megawattora, perché in un anno ci sono 8.760 ore. Un gigawattora è un milione di kilowattora; un terawattora è mille gigawattora.

Anche «potenza», però, ha più significati. Nei documenti sui data center se ne trovano almeno quattro:

- la #strong[potenza IT] è quella delle sole apparecchiature informatiche installate nelle sale. È la grandezza usata dalle regole europee;
- la #strong[potenza di connessione] (o potenza richiesta) è quella che il data center chiede al gestore della rete di poter prelevare. Comprende anche raffreddamento e perdite, quindi è più alta della potenza IT. È un tetto, un diritto di prelievo: l'impianto può usarne meno. Le soglie della legge lombarda sono espresse in questa grandezza;
- la #strong[potenza prelevata] è quella che il sito assorbe davvero dalla rete in un certo momento;
- la #strong[potenza termica], in megawatt termici (#strong[MWt]), misura il combustibile che un motore brucia, non l'elettricità che produce. Si usa per i gruppi elettrogeni, ed è la grandezza da cui dipendono le autorizzazioni ambientali (più avanti in questo capitolo). Un megawatt termico e un megawatt elettrico non sono la stessa cosa e non si sommano.

C'è infine il #strong[fattore di utilizzo]: quanta parte di una potenza di riferimento viene usata in media nell'anno. Serve per passare dalla potenza all'energia, ed è il parametro che si conosce peggio. Il capitolo 4 spiega perché confondere queste grandezze porta a conclusioni sbagliate.

== Quanto è efficiente: PUE e WUE
<quanto-è-efficiente-pue-e-wue>
Le regole europee chiedono ai data center con almeno 500 kilowatt di potenza IT di comunicare ogni anno alcuni indicatori#footnote[Commissione europea, Regolamento delegato (UE) 2024/1364 sul sistema comune di valutazione dei centri dati, 14 marzo 2024, art. 1; la soglia è la stessa della direttiva (UE) 2023/1791 sull'efficienza energetica, art. 12.]. I due più citati sono il PUE e il WUE; meno citati sono il #strong[FRE] (quota di energia recuperata come calore) e il #strong[REF] (quota di energia rinnovabile).

Il #strong[PUE] (dall'inglese #emph[Power Usage Effectiveness]) è il rapporto tra l'energia consumata da tutto il data center e quella consumata dalle sole apparecchiature IT. Un PUE di 1,3 vuol dire che per ogni kilowattora usato dai server il sito ne consuma 1,3: il resto va soprattutto al raffreddamento e alle perdite degli impianti elettrici. Un'indagine di settore indica una media mondiale intorno a 1,5#footnote[Uptime Institute, Global Data Center Survey 2025, luglio 2025: media ponderata di 1,54 su 681 risposte di operatori.]\; per l'Italia non c'è un valore medio misurato.

Il PUE dice come viene usata l'energia, non quanta: un impianto molto grande può avere un PUE basso e consumare comunque molto.

#figure(image("/guida/grafici/cap3_pue.png", width: 100.0%, alt: "Figura 3.1. Che cosa dice il PUE: per ogni 100 kWh che arrivano ai computer, quanti se ne consumano in tutto, in tre casi di esempio."),
  caption: [
    Figura 3.1. Che cosa dice il PUE: per ogni 100 kWh che arrivano ai computer, quanti se ne consumano in tutto, in tre casi di esempio.
  ]
)

Il #strong[WUE] (#emph[Water Usage Effectiveness]) è il rapporto tra l'acqua e l'energia delle apparecchiature IT, in litri per kilowattora. Lo stesso nome indica però due cose diverse. Nella versione del regolamento europeo si conta l'#strong[acqua in ingresso], cioè tutta quella che entra nel sito; nella versione della norma tecnica si conta l'#strong[acqua consumata], cioè quella che non torna indietro. I due valori non si confrontano tra loro.

Per l'acqua, quindi, tre parole vanno tenute distinte:

- il #strong[prelievo] è l'acqua presa dalla natura, per esempio da un pozzo nella #strong[falda], la riserva d'acqua sotterranea;
- lo #strong[scarico] è l'acqua restituita, in fognatura, in un fiume o di nuovo in falda, di solito più calda;
- il #strong[consumo] è la differenza, cioè l'acqua che non torna, soprattutto perché evapora.

Un impianto può prelevare molta acqua e consumarne poca. Si parla poi di #strong[acqua diretta], usata nel sito, e di #strong[acqua indiretta], quella usata dalle centrali per produrre l'elettricità che il data center consuma.

== Come si raffredda
<come-si-raffredda>
I computer, lavorando, producono calore, e quel calore va portato fuori. Le tecnologie principali sono queste.

- #strong[Ad aria.] L'aria passa tra i server e si scalda; poi va raffreddata. Spesso lo fanno i refrigeratori, chiamati con la parola inglese #strong[chiller].
- #strong[Evaporativo.] Si fa evaporare acqua, per esempio in una #strong[torre evaporativa]: l'evaporazione sottrae calore. Consuma acqua ma fa risparmiare elettricità. Esistono anche sistemi #strong[ibridi], assistiti solo in parte dall'evaporazione.
- #strong[A secco.] Il calore si cede all'aria esterna attraverso scambiatori con ventilatori (in inglese #emph[dry cooler]), senza evaporare acqua. Consuma quasi niente acqua nel sito, ma in genere più elettricità.
- #strong[A liquido.] Un liquido arriva vicino ai componenti più caldi, per esempio attraverso piastre appoggiate ai processori, oppure i server sono immersi in un liquido. Toglie il calore meglio dell'aria e permette di mettere più potenza in ogni armadio, come richiedono i server per l'intelligenza artificiale.

La scelta comporta uno #strong[scambio tra acqua ed elettricità]: di solito, meno acqua si evapora nel sito, più elettricità serve, e viceversa. Il clima pesa quanto la tecnologia. Le tecnologie a liquido attenuano lo scambio.

Il calore che esce dai data center si chiama #strong[calore di scarto]. Si potrebbe usare per il #strong[teleriscaldamento], cioè le reti che portano acqua calda alle case di un quartiere. Ma esce di solito più freddo di quanto serve alla rete, e per scaldarlo ancora servono #strong[pompe di calore], macchine che alzano la temperatura dell'acqua consumando elettricità. Se ne parla nel capitolo 6.

== Come resta acceso
<come-resta-acceso>
Un data center non deve spegnersi nemmeno se manca la corrente. Per questo ha due livelli di riserva.

Il primo sono i #strong[gruppi di continuità] (indicati con la sigla inglese #strong[UPS]): batterie che intervengono subito, appena manca la corrente.

Il secondo sono i #strong[gruppi elettrogeni]: grandi motori, quasi sempre alimentati a #strong[gasolio], che producono elettricità quando la rete si interrompe. Restano quasi sempre fermi, ma vanno provati con regolarità. In alcuni progetti si prevede di usare, al posto del gasolio, un combustibile ricavato da oli vegetali (#strong[HVO]). I motori emettono anidride carbonica e #strong[ossidi di azoto] (NOx), inquinanti dell'aria; per ridurre questi ultimi si montano sui fumi dei catalizzatori (#strong[SCR]).

La #strong[ridondanza] è proprio questo: avere più componenti di quanti ne servano, perché il guasto di uno non fermi l'impianto. Nei progetti si legge spesso la formula #strong[N+1]: N componenti necessari al funzionamento, più almeno uno di riserva.

Per descrivere quanto un impianto è affidabile il settore usa spesso i #strong[Tier], quattro livelli definiti da un'organizzazione privata, l'Uptime Institute, che rilascia certificazioni su richiesta dei gestori#footnote[DatacenterDynamics, «Understanding data center tier classifications», articolo senza data che riporta la classificazione dell'Uptime Institute.]. Si va dal livello I, senza ridondanza, al livello IV, con sistemi di riserva separati e interruzioni che in un anno si misurano in minuti; dal livello III la manutenzione si fa senza spegnere i server. La rete elettrica pubblica non conta come riserva: per ottenere un livello Tier la riserva deve essere prodotta nel sito, di solito con motori propri.

== Quanto emette
<quanto-emette>
Le emissioni di gas serra di un data center si possono raggruppare in tre famiglie:

- #strong[dirette]: i fumi dei gruppi elettrogeni e le perdite dei gas refrigeranti degli impianti di raffreddamento;
- #strong[elettriche]: quelle delle centrali che producono l'elettricità consumata dal sito;
- #strong[incorporate]: quelle per costruire, trasportare e smaltire i server e i materiali dell'edificio.

Si misurano in tonnellate di #strong[CO2] (anidride carbonica) oppure di #strong[CO2 equivalente] (CO2eq), un'unità che somma anche gli altri gas serra, come il metano. Le due unità non coincidono.

Le aziende contano le emissioni seguendo il #strong[GHG Protocol], uno standard volontario che le divide in ambiti (#emph[scope]). Il più discusso per i data center è lo #strong[Scope 2], quello delle emissioni elettriche; nei rapporti aziendali si trovano anche lo Scope 1 e lo Scope 3, per le altre emissioni. Lo Scope 2 si può contare in due modi:

- #strong[per localizzazione] (#emph[location-based]): l'energia consumata si moltiplica per le emissioni medie della rete elettrica del luogo;
- #strong[di mercato] (#emph[market-based]): si tiene conto dei contratti con cui l'azienda ha comprato energia rinnovabile.

I contratti sono di due tipi. Le #strong[garanzie d'origine] sono certificati che attestano che una certa quantità di energia è stata prodotta da fonte rinnovabile; si comprano separatamente dall'elettricità. I #strong[PPA] sono contratti di acquisto di energia a lungo termine, di solito con un impianto preciso. Quando una parte dell'energia rinnovabile viene «venduta» con i certificati, ciò che resta per tutti gli altri, il #strong[mix residuo], è più ricco di fonti fossili della media.

Con il metodo di mercato un operatore può dichiarare emissioni elettriche vicine a zero. Se questo corrisponda a una riduzione reale dipende dall'#strong[addizionalità]: cioè se il contratto ha fatto costruire impianti rinnovabili che altrimenti non sarebbero nati. È uno dei punti più dibattuti, e il capitolo 8 lo racconta.

Infine i #strong[gas fluorurati], tra cui gli #strong[HFC], sono i gas usati in molti impianti di refrigerazione. Hanno un forte effetto serra, misurato da un indice chiamato #strong[GWP]. Un regolamento europeo del 2024 ne prevede l'abbandono graduale entro il 2050 e vieta, dal 2027, i nuovi refrigeratori che usano i gas con l'indice più alto.

== Come si autorizza
<come-si-autorizza>
Le parole delle autorizzazioni sono queste.

- #strong[VIA, valutazione d'impatto ambientale.] È l'esame degli effetti di un progetto sull'ambiente prima che sia autorizzato.
- #strong[Verifica di assoggettabilità a VIA.] È un esame preliminare, più breve, che decide se un progetto deve passare o no per la VIA completa.
- #strong[AIA, autorizzazione integrata ambientale.] Riunisce in un solo atto le condizioni ambientali per far funzionare un impianto, per esempio i limiti alle emissioni dei motori.
- #strong[AUA, autorizzazione unica ambientale.] È l'autorizzazione prevista per i gruppi elettrogeni sotto la soglia dell'AIA, quando funzionano molte ore l'anno.

Per i data center, quale di queste serve non dipende dalla potenza dei server ma dalla #strong[potenza termica dei gruppi elettrogeni]. Secondo le linee guida del ministero dell'Ambiente (MASE), sopra i 50 MWt serve l'AIA; tra 50 e 150 MWt la verifica di assoggettabilità, sopra 150 la VIA, entrambe nazionali. L'AIA è della Regione tra 50 e 300 MWt e dello Stato sopra#footnote[MASE, Linee guida per le procedure di valutazione ambientale dei data center, agosto 2024; Regione Lombardia, «Procedimento Unico Centri Dati: riferimenti normativi e procedimenti in corso», 24 novembre 2026.].

Dal 2026 c'è anche il #strong[procedimento unico]: una sola procedura, della durata massima di dieci mesi, che riunisce le autorizzazioni necessarie per costruire e far funzionare un data center. La guida l'autorità che rilascia l'AIA, e comprende la valutazione ambientale. Alcuni grandi programmi sono stati dichiarati dal governo di #strong[interesse strategico nazionale]: in quel caso l'AIA spetta allo Stato.

Sul piano urbanistico conta il #strong[PGT], il piano di governo del territorio di ciascun Comune lombardo, che dice dove si può costruire che cosa. A livello europeo, infine, la #strong[direttiva sull'efficienza energetica] del 2023 e il regolamento che la attua obbligano i data center sopra i 500 kilowatt di potenza IT a comunicare ogni anno consumi, acqua, calore riutilizzato e rinnovabili. I dati dei singoli impianti restano però riservati: si pubblicano solo i totali per Paese. Chi decide che cosa è il tema del capitolo 10.

== In breve
<in-breve>
- «Potenza» ed «energia» non sono la stessa cosa: la prima si misura in megawatt, la seconda in megawattora. E di potenze ce ne sono diverse: dei server, richiesta alla rete, prelevata, termica dei motori.
- Il PUE dice quanta energia va al contorno dei computer, non quanta se ne consuma in tutto. Il WUE ha due versioni che non si confrontano.
- Prelevare acqua non è consumarla: conta quanta ne evapora e quanta torna indietro.
- Le emissioni elettriche si contano in due modi; i contratti di energia rinnovabile cambiano il conto, ma se riducano le emissioni reali dipende dall'addizionalità.
- Le autorizzazioni ambientali di un data center dipendono dalla potenza termica dei suoi motori di emergenza, non da quella dei server.

== Le sigle in breve
<le-sigle-in-breve>
#figure(
  align(center)[#table(
    columns: (33.33%, 33.33%, 33.33%),
    align: (auto,auto,auto,),
    table.header([Sigla], [Per esteso], [Che cosa vuol dire],),
    table.hline(),
    [AIA], [Autorizzazione integrata ambientale], [Atto unico con le condizioni ambientali per far funzionare un impianto; per i data center scatta sopra 50 MWt di gruppi elettrogeni],
    [ARERA], [Autorità di regolazione per energia reti e ambiente], [Regola energia e reti, comprese le regole per allacciarsi],
    [AUA], [Autorizzazione unica ambientale], [Autorizzazione ambientale per i casi sotto la soglia dell'AIA],
    [CO2eq], [CO2 equivalente], [Unità che somma tutti i gas serra, pesati sul loro effetto],
    [FRE], [Fattore di riutilizzo dell'energia], [Quota dell'energia recuperata come calore riutilizzato],
    [GHG Protocol], [Greenhouse Gas Protocol], [Standard volontario per contare le emissioni delle aziende],
    [GW, GWh], [Gigawatt, gigawattora], [Mille megawatt; mille megawattora],
    [GWP], [Potenziale di riscaldamento globale], [Indice dell'effetto serra di un gas refrigerante],
    [HFC], [Idrofluorocarburi], [Gas refrigeranti fluorurati, da abbandonare entro il 2050],
    [HVO], [Olio vegetale idrotrattato], [Combustibile alternativo al gasolio per i motori di emergenza],
    [IDA], [Italian Datacenter Association], [Associazione di settore degli operatori],
    [IT], [Tecnologie dell'informazione], [Server, archiviazione e rete: i computer del data center],
    [kW, MW], [Kilowatt, megawatt], [Unità di potenza: quanta elettricità si usa in un istante],
    [kWh, MWh, TWh], [Kilowattora, megawattora, terawattora], [Unità di energia: quanta elettricità si consuma in un periodo],
    [MASE], [Ministero dell'Ambiente e della sicurezza energetica], [Svolge le valutazioni ambientali nazionali],
    [MWt], [Megawatt termico], [Potenza del combustibile bruciato da un motore; non si somma ai MW elettrici],
    [N+1], [---], [Un componente di riserva oltre a quelli necessari],
    [NOx], [Ossidi di azoto], [Inquinanti dell'aria emessi dai motori a gasolio],
    [PGT], [Piano di governo del territorio], [Piano urbanistico di un Comune lombardo],
    [PPA], [Contratto di acquisto di energia a lungo termine], [Accordo per comprare per anni l'energia di un impianto, di solito rinnovabile],
    [PUE], [Power Usage Effectiveness], [Energia totale del sito divisa per energia dei server],
    [REF], [Fattore di energia rinnovabile], [Quota di energia rinnovabile sul totale],
    [SCR], [Catalizzatore selettivo], [Dispositivo che riduce gli ossidi di azoto nei fumi],
    [UPS], [Gruppo di continuità], [Batterie che intervengono subito se manca la corrente],
    [VIA], [Valutazione d'impatto ambientale], [Esame degli effetti ambientali di un progetto prima dell'autorizzazione],
    [WUE], [Water Usage Effectiveness], [Acqua per kWh di energia IT; in ingresso o consumata, secondo la definizione],
  )]
  , kind: table
  )

