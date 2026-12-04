# Capitolo 4. Acqua, raffreddamento e calore di scarto

*Bozza del 4 dicembre 2026 (blocco C4.3). Base: le schede in `fonti/schede/` e il confronto tra fonti in `report/capitolo_4/confronto.md`. Quasi tutte le fonti sono state lette in parte, spesso con estrazione automatica; le norme tecniche solo in anteprima. Formule, parametri e risultati dei calcoli [S] sono in `scenari/capitolo_4_calcoli.json`, prodotti da `scripts/scenario_acqua.py`.*

Etichette: [D] dato su fonte, con la variante [D via stampa]; [S] calcolo o lettura nostra; [O] posizione o previsione di un attore, a cui è attribuita. Le cifre dei comunicati dei proponenti sono previsioni e portano [O] anche quando la fonte è primaria. I codici [Fxxx] rimandano a `fonti/registro.csv`; il marcatore ⟦DA CONFERMARE: Axxx⟧ segnala un punto aperto in `APERTI.md`.

## 4.1 Le domande del capitolo

Il capitolo chiede che cosa si misura quando si parla dell'acqua dei data center, quali tecnologie di raffreddamento esistono e come scambiano elettricità con acqua, quanta acqua usa un impianto, rispetto a quale denominatore lombardo e milanese, quali regole valgono per derivazioni, falda e scarichi, che cosa si può fare con il calore di scarto, e come si confrontano le posizioni.

La risposta generale anticipa il resto: le fonti lette permettono di dire **da che cosa dipende** il consumo d'acqua di un data center e di quanto può variare, non **quanto consuma** un impianto lombardo. Nessun progetto lombardo dichiara un fabbisogno idrico nelle fonti lette ⟦DA CONFERMARE: A031⟧ e i dati dei singoli centri comunicati all'Unione europea non sono pubblici [D, F008]. Per questo il capitolo ragiona per scenari su moduli ipotetici (§4.9), non su progetti.

## 4.2 Che cosa si misura

**Prelievo, ingresso, consumo.** Un preprint di ricercatori dell'Università della California distingue tre grandezze [D, F117] ⟦DA CONFERMARE: A029⟧:

- **prelievo**: acqua estratta direttamente da fonti naturali (falda, fiumi, laghi);
- **ingresso** (*input*): acqua immessa dal sistema di approvvigionamento; differisce dal prelievo per le perdite di rete;
- **consumo**: ingresso meno scarichi, cioè l'acqua che non torna al sistema, soprattutto per evaporazione.

Un impianto può prelevare molta acqua e consumarne poca, se la restituisce: le tre grandezze non vanno sommate né confrontate senza dirlo.

**Il WUE.** L'indicatore di efficienza idrica (*Water Usage Effectiveness*, WUE) della norma EN 50600-4-9 è il consumo d'acqua del data center diviso l'energia consumata dalle apparecchiature IT, con l'energia in MWh [D, F115]. Questa definizione è letta solo da un'anteprima della norma ospitata da un terzo; la definizione normativa di prelievo non è stata trovata ⟦DA CONFERMARE: A029⟧. Il Regolamento delegato (UE) 2024/1364 usa lo stesso nome per una grandezza diversa: WUE = WIN/EIT, dove WIN è l'acqua **in ingresso** [D, F008]. Un WUE «europeo» e un WUE «di consumo» quindi non si confrontano: il primo include l'acqua che rientra in fognatura o in falda, il secondo no. In questo capitolo, salvo indicazione, WUE significa consumo diretto per kWh di energia IT, espresso in litri per kWh (L/kWh IT). Un rapporto universitario commissionato da WWF Italia definisce il WUE come litri per «kWh elettrico» senza dire se il kWh è IT o totale [F127]: quella definizione non si usa.

**Acqua diretta e indiretta.** L'acqua **diretta** è usata nel sito, in cinque categorie: servizi per il personale, umidificazione dell'aria, rigetto evaporativo del calore, riempimento iniziale dei circuiti, raffreddamento adiabatico [D, F117]. L'acqua **indiretta** è quella consumata o prelevata per produrre l'elettricità che il centro usa; si misura con un fattore di intensità idrica della generazione (EWIF, litri per kWh generato) [D, F117]. Il fattore dipende dal mix elettrico e dalle convenzioni: per l'idroelettrico lo stesso preprint mostra 84 oppure 4,32 L/kWh secondo come si attribuisce l'evaporazione dei bacini [D, F117]. Nelle fonti lette non c'è un EWIF per il mix italiano.

**Trasparenza.** La direttiva (UE) 2023/1791 obbliga i centri con almeno 500 kW di potenza IT installata a pubblicare ogni anno anche indicatori sull'acqua (allegato VII) [D, F097]; il regolamento 2024/1364 prevede una banca dati europea che pubblica i dati in forma aggregata per Stato e tiene riservati quelli dei singoli centri [D, F008]. Nessun aggregato italiano sull'acqua è stato letto, e le linee guida tecniche del Centro comune di ricerca (JRC) collegate a questo quadro non sono state lette ⟦DA CONFERMARE: A016⟧. In un campione di 288 siti aderenti al codice di condotta europeo nel 2017, la misura del consumo d'acqua era attuata dallo 0,4% dei siti [D, F126].

## 4.3 Tecnologie di raffreddamento: lo scambio tra elettricità e acqua

Quasi tutta l'elettricità delle apparecchiature IT diventa calore da portare fuori dall'edificio; il modo in cui lo si fa decide quanta acqua e quanta elettricità servono. Le fonti lette descrivono quattro famiglie; i valori vengono da sistemi, climi e perimetri diversi e non vanno letti come valori milanesi ⟦DA CONFERMARE: A030⟧.

| Classe | WUE diretto (L/kWh IT) | PUE o energia | Fonte e perimetro |
|---|---|---|---|
| Aria o liquido a secco (dry cooler) | circa 0 | aria a secco: PUE 1,25-1,40; liquido a secco: 1,07-1,08 (solo raffreddamento) | F129, sintesi USA; F128, simulazione |
| Ibrido, assistito da evaporazione | 0,30-1,50 | non riportato | F129, sintesi USA |
| Liquido con torre a circuito chiuso | 0,38-2,63 secondo il clima | 1,07-1,08 (solo raffreddamento) | F128, simulazione in 57 città |
| Torre evaporativa | 1,99-4,00 | non riportato | F129, 15 zone climatiche USA |

Il PUE (*Power Usage Effectiveness*) è il rapporto tra energia totale del sito ed energia IT [D, F008]. La tabella mescola perimetri: i PUE di F128 riguardano solo il raffreddamento simulato di un modulo da 10 kW IT, quelli di F129 il sito. Per questo il PUE di 1,07 di F128 non contraddice le medie misurate tra 1,81 e 1,89 nei 288 siti europei del 2017, che non mostrano differenze nette tra raffreddamento ad aria, ad acqua e senza free cooling [D, F126].

Tre risultati sono coerenti tra le fonti, almeno in senso qualitativo [S, F128, F129, F117]:

- **con il raffreddamento ad aria, evaporare acqua fa risparmiare elettricità**: l'aria a secco ha WUE diretto vicino a zero, ma PUE più alto e quindi più acqua indiretta [D, F129];
- **il raffreddamento a liquido riduce l'energia di raffreddamento** del 25-56% rispetto all'aria nelle condizioni simulate [D, risultato di modello, F128] e consente densità di 60 kW per rack in un sito di calcolo statunitense [D, F057];
- **il clima pesa quanto la tecnologia**: nella stessa simulazione la torre a circuito chiuso va da 0,38 a 2,63 L/kWh IT secondo la città [D, F128], e nello stesso impianto il WUE varia da 1,3 a 2,5 L/kWh tra le stagioni [D, F129].

Con il liquido lo scambio si attenua: nella simulazione il sistema a secco ha un PUE più basso di quello evaporativo nel 75,6% delle combinazioni di clima e condizioni [D, F128], perché il liquido lavora con acqua abbastanza calda da essere raffreddata dall'aria esterna per gran parte dell'anno. Il dato riguarda un solo tipo di liquido (piastre fredde monofase) ed esclude l'acqua indiretta [F128]. Nessuna fonte tratta il clima padano: F128 cita due stazioni italiane, a Roma e in Sicilia, senza analisi specifica ⟦DA CONFERMARE: A030⟧.

## 4.4 Quanta acqua: che cosa dicono le fonti

Gli esempi più completi sono costruiti per gli Stati Uniti al 2030 [D, esempio illustrativo, F117]:

- scenario alto: raffreddamento ad aria con rigetto evaporativo, WUE 2,5 L/kWh IT, PUE 1,75, EWIF 7,6;
- scenario basso: rack a liquido, WUE 0,22 L/kWh IT, PUE 1,04, EWIF 1,11.

Gli autori indicano che il risultato complessivo varia di oltre 20 volte tra le ipotesi [D, F117]. In entrambi gli esempi l'acqua indiretta per kWh IT (PUE per EWIF: 13,3 e 1,15) è circa cinque volte quella diretta [S, C4-F117-indiretta-su-diretta]. Il rapporto dipende dal mix elettrico statunitense e dalla convenzione sull'idroelettrico; per l'Italia non si può ripetere senza un EWIF nazionale.

Altri riferimenti: il WUE cumulativo dei grandi operatori (*hyperscale*) negli Stati Uniti va da 0,09 a 1,80 L/kWh [D, F129]; il riempimento iniziale dei circuiti richiede da 468.000 a 1,5 milioni di litri per 100 MW IT, secondo una stima degli autori [S degli autori, F117]. La parte sull'acqua del rapporto del Lawrence Berkeley National Laboratory (F019) non è stata letta; il rapporto WWF-Università di Padova non riporta valori idrici [F127].

Per la Lombardia nessuna fonte letta riporta un fabbisogno idrico dichiarato ⟦DA CONFERMARE: A031⟧. Gli articoli su Lacchiarella-Zibido e Travagliato riportano solo che residenti e associazioni contestano il consumo d'acqua [O via stampa, F046, F048].

## 4.5 Il denominatore: Lombardia e Milano

Il denominatore disponibile è parziale ⟦DA CONFERMARE: A032⟧.

- **Prelievi per uso potabile, 2024**: Italia 8,87 miliardi di m³, pari a 150 m³ per abitante; Lombardia 1,42 miliardi di m³, il 16,0% del totale nazionale [D, F125; controllo: S, C4-quota-Lombardia-Italia]. È solo l'uso potabile, misurato come prelievo.
- **Prelievi per tutti gli usi** (industriali, irrigui, raffreddamento): sono nell'Elaborato 5 del Programma di tutela e uso delle acque (PTUA) 2025, contenuto in un archivio di circa 342 MB non letto [D, F119, F132].
- **Milano**: tutta l'acqua captata dall'acquedotto viene dalla falda, con circa 400 pozzi attivi [D, F118]. Il volume trattato, 193,4 milioni di m³, pari al 95,5% del totale, non ha anno di riferimento [D, F118]; non lo usiamo come denominatore, perché senza anno non si sa a quale periodo si riferirebbe una quota e il denominatore del 95,5% non è esplicitato.
- **Stato della risorsa**: al 18-19 ottobre 2026 il Po a Piacenza portava 380 m³/s e i grandi laghi lombardi erano tra l'11% (Idro) e il 52% (Iseo) del riempimento [D, F120]. È un'istantanea autunnale, non una media.

## 4.6 Le regole su derivazioni, falda e scarichi

**Concessioni.** Le acque sotterranee sono pubbliche. In Lombardia la Regione rilascia le grandi derivazioni, la Città metropolitana le piccole per il territorio di Milano; per gli usi diversi da idroelettrico e irriguo la soglia di grande derivazione è 100 l/s; le concessioni industriali durano al massimo 15 anni [D, F121].

**Scambio termico con la falda.** Il regolamento regionale 2/2006 disciplina espressamente l'uso delle acque sotterranee «per scambio termico» e il recupero energetico con pompe di calore [D, F130]. Prevede la reimmissione in falda delle acque usate per lo scambio termico, con deroghe secondo criteri che la Giunta doveva fissare con una delibera non letta; chiede, per le concessioni industriali, una relazione sui possibili ricicli; nega la concessione se mancano impianti di riciclo quando la destinazione li consente; stabilisce che le acque restituite non modifichino i «parametri chimico-fisici» del corpo ricettore [D, F130]. Nel testo letto non c'è un limite di temperatura per l'acqua restituita, e la versione vigente non è verificata ⟦DA CONFERMARE: A033⟧.

**Deflusso ecologico.** La DGR XII/3768 del 13 gennaio 2025 impone di adeguare entro il 31 dicembre 2026 le derivazioni da acque **superficiali** al rilascio del deflusso ecologico [D, F131]; la pagina regionale letta non contiene disposizioni sulla falda.

**Norme sui data center.** Le modifiche alla legge regionale 11/2026 votate dal Consiglio regionale comprenderebbero il raffreddamento a circuito chiuso e il recupero del calore [D via stampa, F104] e limiti all'acqua di raffreddamento con eccezioni [D via stampa, F021]; il testo approvato non è stato letto e le due testate lo descrivono in modo diverso ⟦DA CONFERMARE: A005⟧. Secondo un commento legale non registrato, la legge originaria dà priorità a un raffreddamento «ad alta efficienza idrica» e rinvia i criteri alla Giunta (non verificato) ⟦DA CONFERMARE: A015⟧. La bozza delle linee di indirizzo regionali chiede uno studio di fattibilità sul recupero del calore [D, F014] ⟦DA CONFERMARE: A008⟧. Che cosa significhi «circuito chiuso» in queste norme non è definito nelle fonti: una torre a circuito chiuso può comunque evaporare acqua (§4.3, F128).

## 4.7 Il calore di scarto

**Temperature.** Il calore dei data center esce a temperature basse rispetto a quelle delle reti di teleriscaldamento. Una rassegna accademica riporta 50-60 °C per il ritorno dei sistemi a liquido e 25-47 °C per l'aria di ritorno, contro 45-55 °C di mandata delle reti; per arrivare alla temperatura di rete servono pompe di calore, che consumano elettricità [D, da studi originali, F123]. Il sito statunitense a liquido con acqua calda restituisce acqua a circa 38 °C [D, F057]: sotto la mandata tipica, quindi con pompa di calore [S].

**Avalon 3 (Milano, Municipio 6).** Secondo il comunicato congiunto A2A-Retelit dell'agosto 2024, il centro avrebbe reso disponibili alla rete di teleriscaldamento 2,5 MW termici, 15 GWh di energia recuperabile in più e il calore per 1.250 famiglie in più, con esercizio previsto nei primi mesi del 2026 [O, previsione dei proponenti, F122]. Il comunicato attribuisce al centro 3,2 MW senza dire di quale potenza si tratti; solo la stampa la descrive come potenza elettrica assorbita [D via stampa, F134]. Le due previsioni sono coerenti tra loro: 15 GWh a 2,5 MWt corrispondono a circa 6.000 ore a piena potenza, il 68% dell'anno [S, C4-F122-ore-equivalenti]. Lo stato nel 2026 non è verificato ⟦DA CONFERMARE: A034⟧. Non mettiamo in rapporto i 2,5 MWt con i 3,2 MW, perché la base dei 3,2 MW non è definita da fonte primaria.

**A2A-Equinix (Settimo Milanese).** Il 2 luglio 2026 A2A ed Equinix hanno firmato un *agreement on terms* per recuperare il calore del campus di Settimo Milanese: «fino a 225 GWh/anno» a regime, quattro pompe di calore per 72 MW complessivi (il comunicato non dice se termici o elettrici), due accumuli da 6.000 m³, circa il 20% in più del calore distribuito dalla rete di Milano [O, previsione dei firmatari, F133]. Il comunicato avverte che i risultati effettivi possono differire in modo sostanziale e non indica una data di esercizio [D, F133].

Le quote di recupero della letteratura vanno dal 20% al 96% secondo lo studio, spesso senza denominatore [D, F123].

## 4.8 Le tesi a confronto

### Quanta acqua consuma un data center

**La tesi del consumo rilevante, nella versione migliore.** Con raffreddamento evaporativo il WUE diretto arriva a 2-4 L/kWh IT [D, F129]; l'acqua indiretta della produzione elettrica può superare quella diretta, come negli esempi statunitensi [D, F117]. Il consumo si concentra nelle stagioni calde [D, F129], quando la risorsa è più scarsa, e nel 2026 la Lombardia ha attraversato un autunno con laghi tra l'11% e il 52% di riempimento [D, F120]. Residenti e associazioni a Lacchiarella-Zibido e Travagliato contestano il consumo d'acqua dei progetti [O via stampa, F046, F048] ⟦DA CONFERMARE: A011⟧.

**La tesi del consumo contenibile, nella versione migliore.** Il consumo dipende dalla tecnologia scelta più che dalla presenza del data center: il liquido con dry cooler elimina l'evaporazione in sito con un PUE di raffreddamento simile a quello evaporativo [D, F128]; l'esempio basso statunitense dà 0,22 L/kWh IT [D, F117]. Gli strumenti di trasparenza esistono, con il WUE tra gli indicatori obbligatori [D, F008]. L'associazione di settore IDA presenta i data center come fornitori di calore per il teleriscaldamento [O, IDA, F009].

**Valutazione** [S]. Entrambe le tesi usano intervalli documentati, ma di sistemi diversi. La prima usa valori statunitensi, legati a clima e mix elettrico che non si trasferiscono; la seconda sposta una parte del consumo sull'acqua indiretta e sull'elettricità [F129]. Nessuna delle due può essere verificata per la Lombardia: mancano fabbisogni dichiarati ⟦DA CONFERMARE: A031⟧ e dati pubblici per centro [F008]. Gli scenari del §4.9 mostrano che, a parità di taglia, la tecnologia sposta il consumo diretto da circa zero a oltre un milione di m³/anno per 100 MW IT.

### Aria, evaporativo o liquido

**Evaporativo, versione migliore.** Evaporare acqua riduce l'elettricità del raffreddamento; uno studio citato da una rassegna riporta -21% di consumo totale in un container [D, studio originale non letto, F123]. **Aria a secco, versione migliore.** Nessun consumo diretto d'acqua [D, F129]. **Liquido, versione migliore.** Meno energia di raffreddamento (25-56%), nessuna evaporazione con dry cooler [D, F128], densità elevate per rack [D, F057] e temperature di recupero più alte [D, F123].

**Valutazione** [S]. Lo scambio tra acqua ed elettricità è documentato in modo coerente, ma i numeri vengono da simulazioni e da dati statunitensi. Nessuna fonte confronta le tecnologie nel clima padano ⟦DA CONFERMARE: A030⟧; ogni classe va quindi usata come intervallo di scenario.

### Acqua di falda

**Versione migliore dell'uso della falda.** L'ordinamento lombardo prevede l'uso delle acque sotterranee per scambio termico e recupero energetico con pompe di calore, con reimmissione come regola, obblighi di riciclo e restituzione senza alterazione dei parametri chimico-fisici [D, F130]; le derivazioni sotto i 100 l/s restano di competenza metropolitana [D, F121].

**Versione migliore della cautela.** A Milano tutta l'acqua potabile viene dalla falda [D, F118]; nessuna fonte letta fissa un limite di temperatura per l'acqua restituita ⟦DA CONFERMARE: A033⟧, e il deflusso ecologico copre solo i prelievi superficiali [D, F131]. Alcuni comitati chiedono studi di dispersione termica per ogni insediamento [O via stampa, F017].

**Valutazione** [S]. Nessuna fonte riporta un data center lombardo raffreddato con acqua di falda, né posizioni dirette di operatori o comitati su questo punto: entrambe le versioni sono ricostruite dalle norme. Il punto che deciderebbe la questione, i limiti termici allo scarico, non è verificato.

### Recupero del calore

**Versione migliore della tesi favorevole.** Il calore dei data center è disponibile tutto l'anno; un solo accordo milanese prevede circa il 20% di calore in più per la rete [O, F133]; Avalon 3 è presentato come primo caso italiano [O, F122]; in un caso della letteratura il calore è utilizzato nel 95-99% delle ore [D, F123].

**Versione migliore della tesi scettica.** Le temperature di uscita sono sotto quelle di rete [D, F123, F057]: servono pompe di calore che consumano elettricità, 72 MW nel caso Equinix, di natura non chiarita [D, F133]. Le quote di recupero della letteratura variano molto [D, F123] e le cifre milanesi sono previsioni con clausola di cautela [F133].

**Valutazione** [S]. Il recupero è tecnicamente documentato e a Milano ha due iniziative con soggetti identificati [F122, F133]. Nessuna cifra misurata è disponibile ⟦DA CONFERMARE: A034⟧; un bilancio netto (calore utile meno elettricità delle pompe di calore) non si può fare con le fonti lette.

## 4.9 Scenari sull'acqua diretta [S]

**Impostazione.** Lo scenario calcola il consumo d'acqua diretto in sito di due moduli **ipotetici** di 10 e 100 MW di potenza IT. Non sono progetti reali ⟦DA CONFERMARE: A031⟧.

> consumo diretto (m³/anno) = potenza IT (MW) × 8.760 h × utilizzo × WUE (L/kWh IT)

Parametri e loro motivazione:

- **Utilizzo**: 30-100%, centrale 50%, lo stesso intervallo del capitolo 3. Il 50% coincide con un'ipotesi del Lawrence Berkeley National Laboratory per gli Stati Uniti al 2028, non con una misura né con un dato italiano [F019]; il 100% è un limite fisico di calcolo. Riportiamo come intervallo principale quello con utilizzo al 50%.
- **WUE**: le quattro classi del §4.3 [F128, F129], con gli esempi di F117 come controllo [F117]. Valori statunitensi o simulati ⟦DA CONFERMARE: A030⟧.

| Classe (WUE, L/kWh IT) | 10 MW IT, utilizzo 50% | 100 MW IT, utilizzo 50% | 100 MW IT, estremo di calcolo* |
|---|---|---|---|
| A secco (circa 0) | circa 0 | circa 0 | circa 0 |
| Ibrido (0,30-1,50) | 13.000-66.000 | 131.000-657.000 | 1,31 milioni |
| Liquido, torre a circuito chiuso (0,38-2,63) | 17.000-115.000 | 166.000-1,15 milioni | 2,30 milioni |
| Torre evaporativa (1,99-4,00) | 87.000-175.000 | 872.000-1,75 milioni | 3,50 milioni |

*Utilizzo al 100% e WUE massimo della classe. Valori in m³/anno, arrotondati [S, C4-acqua-diretta]. Con i WUE di controllo di F117 il modulo da 100 MW consumerebbe tra 96.000 e 1,1 milioni di m³/anno [S, C4-controllo-F117], dentro gli intervalli della tabella.

**Lettura.** A parità di potenza e utilizzo, la classe di raffreddamento sposta il consumo da circa zero a oltre un milione di m³/anno per 100 MW IT [S]. Il riempimento iniziale dei circuiti, 468-1.500 m³ per 100 MW [S degli autori, F117], vale meno dell'1,2% del consumo annuo centrale della classe ibrida e meno dello 0,2% di quella evaporativa [S, C4-riempimento].

**Confronto con i prelievi potabili lombardi: come e con quali limiti.** Gli scenari calcolano un **consumo**, mentre il dato lombardo è un **prelievo** per il solo uso potabile [F125]. Confrontare direttamente le due grandezze sottostimerebbe l'acqua che l'impianto deve ricevere. Per portare lo scenario sulla stessa grandezza dividiamo il consumo per il rapporto di consumo (consumo su prelievo) che F129 indica per due classi: 70-90% per la torre evaporativa, 40-70% per l'ibrido [D, F129]. Per la torre a circuito chiuso il rapporto non è nelle fonti e il confronto non si fa. Restano due differenze di base, che rendono il confronto un ordine di grandezza e non una quota: il denominatore comprende solo l'uso potabile, non tutti gli usi ⟦DA CONFERMARE: A032⟧; un impianto servito dall'acquedotto è già dentro quel denominatore, uno con pozzi propri no.

Con queste avvertenze, per il modulo da 100 MW IT con utilizzo al 50% [S, C4-prelievo-diretto, C4-quota-potabile-Lombardia, C4-abitanti-equivalenti]:

- **torre evaporativa**: prelievo stimato di 0,97-2,5 milioni di m³/anno, pari allo 0,07-0,18% dei prelievi potabili lombardi del 2024, o ai prelievi potabili medi di 6.500-16.700 abitanti italiani (a 150 m³ per abitante); all'estremo di calcolo 5,0 milioni di m³, lo 0,35%;
- **ibrido**: 0,19-1,6 milioni di m³/anno, pari allo 0,01-0,12%; all'estremo 3,3 milioni di m³, lo 0,23%.

Il modulo da 10 MW vale un decimo di queste cifre. Una quota regionale piccola non dice nulla sull'effetto locale: un prelievo si misura contro il corpo idrico da cui viene (un pozzo, un tratto di falda, un canale), e per questi le fonti lette non danno dati.

**Confronto con la soglia di grande derivazione.** Se l'acqua fosse derivata direttamente da falda o da acque superficiali, il prelievo del modulo da 100 MW con torre evaporativa corrisponderebbe a una portata media di 31-79 l/s, sotto la soglia di 100 l/s; all'estremo di calcolo a circa 159 l/s, sopra [S, C4-portata-media; F121]. Sono medie annue: nei mesi caldi la portata sarebbe più alta. La fonte non dice se la soglia si riferisce alla portata media o massima.

**Acqua indiretta: sospesa.** Lo scenario indiretto richiederebbe un EWIF per il mix elettrico italiano, che nelle fonti lette non c'è; usare i valori statunitensi di F117 produrrebbe un numero senza base italiana. Le tabelle sull'acqua diretta non vanno quindi lette come consumo idrico complessivo.

## 4.10 Che cosa non si sa

- **Fabbisogni dei progetti lombardi**: prelievo, consumo, fonte dell'acqua e scarico per singolo progetto non sono stati trovati in documenti pubblici ⟦DA CONFERMARE: A031⟧.
- **Definizioni normative**: testo completo di EN 50600-4-9 o ISO/IEC 30134-9; definizione normativa di prelievo ⟦DA CONFERMARE: A029⟧.
- **Tecnologie nel clima padano**: WUE e PUE per classe in condizioni climatiche simili a quelle milanesi; dati europei misurati ⟦DA CONFERMARE: A030⟧.
- **Denominatore**: prelievi per tutti gli usi in Lombardia; volume annuo con anno per Milano; livello della falda ⟦DA CONFERMARE: A032⟧.
- **Regole**: limiti di temperatura per lo scarico in falda e in acque superficiali; delibera sulle deroghe alla reimmissione; versione vigente del regolamento 2/2006 ⟦DA CONFERMARE: A033⟧; testo delle modifiche alla legge regionale ⟦DA CONFERMARE: A005⟧.
- **Recupero del calore**: stato di Avalon 3 nel 2026, quantità effettive, temperature, costi, distanza dalla rete ⟦DA CONFERMARE: A034⟧.
- **Acqua indiretta e dati aggregati**: EWIF del mix elettrico italiano; aggregato italiano degli indicatori idrici della banca dati UE.
- **Posizioni dirette**: documenti di comitati e operatori sull'acqua; le voci critiche sono note solo dalla stampa ⟦DA CONFERMARE: A011⟧.

## 4.11 In breve

- Prelievo, ingresso e consumo sono grandezze diverse; il WUE europeo (ingresso) non coincide con quello della norma tecnica (consumo).
- Il consumo diretto va da circa 0 a circa 4 L/kWh IT secondo tecnologia e clima (dati statunitensi o simulati); con l'aria meno acqua costa più elettricità, con il liquido a secco lo scambio si attenua nelle simulazioni.
- Modulo ipotetico da 100 MW IT al 50% di utilizzo: da circa zero a 1,75 milioni di m³/anno di consumo diretto secondo la classe; nessun fabbisogno lombardo dichiarato; acqua indiretta sospesa.
- Falda per scambio termico prevista dalle norme, limiti termici non verificati; recupero del calore a Milano solo come previsione dei proponenti.
