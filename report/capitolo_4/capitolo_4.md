# Capitolo 4. Acqua, raffreddamento e calore di scarto

## 4.1 Le domande del capitolo

Che cosa si misura; come le tecnologie di raffreddamento scambiano elettricità con acqua; quanta acqua usa un impianto, rispetto a quale denominatore lombardo e milanese; quali regole valgono per derivazioni, falda e scarichi; che cosa si può fare con il calore di scarto; come si confrontano le posizioni.

In sintesi: le fonti lette permettono di dire **da che cosa dipende** il consumo d'acqua di un data center e di quanto può variare, non **quanto consuma** un impianto lombardo.[^c4-letture] Nelle fonti lette tre progetti lombardi dichiarano un fabbisogno idrico (§4.4) e i dati dei singoli centri comunicati all'Unione europea non sono pubblici [D, F008]. Il capitolo ragiona quindi per scenari su moduli ipotetici (§4.9).

## 4.2 Che cosa si misura

**Prelievo, ingresso, consumo.** Un preprint di ricercatori dell'Università della California distingue tre grandezze [D, F117]:[^c4-definizioni-acqua]

- **prelievo**: acqua estratta direttamente da fonti naturali (falda, fiumi, laghi);
- **ingresso** (*input*): acqua immessa dal sistema di approvvigionamento; differisce dal prelievo per le perdite di rete;
- **consumo**: ingresso meno scarichi, cioè l'acqua che non torna al sistema, soprattutto per evaporazione.

Le tre grandezze non si sommano né si confrontano senza dirlo: un impianto può prelevare molta acqua e consumarne poca.

**Il WUE.** Nella norma EN 50600-4-9 l'indicatore di efficienza idrica (*Water Usage Effectiveness*, WUE) è il consumo d'acqua del data center diviso l'energia delle apparecchiature IT, in MWh [D, F115].[^c4-en50600] Il Regolamento delegato (UE) 2024/1364 usa lo stesso nome per WUE = WIN/EIT, dove WIN è l'acqua **in ingresso** [D, F008]. Il WUE «europeo» include quindi l'acqua che rientra in fognatura o in falda, quello «di consumo» no: i due non si confrontano. Qui WUE significa consumo diretto in litri per kWh di energia IT (L/kWh IT). La definizione del rapporto universitario commissionato da WWF Italia (litri per «kWh elettrico») non si usa [D, F127].[^c4-wwf]

![Figura 4.1. Prelievo, ingresso e consumo d'acqua, e quale grandezza misura ciascun WUE (acqua rispetto all'energia IT). Schema senza valori [D], fonti F117, F115, F008.](../grafici/cap4_grandezze.png)

[^c4-fig41]

**Acqua diretta e indiretta.** L'acqua **diretta** è usata nel sito, in cinque categorie: servizi per il personale, umidificazione, rigetto evaporativo del calore, riempimento iniziale dei circuiti, raffreddamento adiabatico [D, F117]. L'acqua **indiretta** è quella della produzione dell'elettricità usata dal centro, misurata con un fattore di intensità idrica dell'elettricità (EWIF): i litri prelevati o consumati nella produzione per ogni kWh usato dal centro [D, F117]. Il fattore dipende dal mix e dalle convenzioni: per l'idroelettrico lo stesso preprint dà 84 oppure 4,32 L/kWh secondo come si attribuisce l'evaporazione dei bacini [D, F117]. Nelle fonti lette non c'è un EWIF per il mix italiano ⟦DA CONFERMARE: A035⟧.

**Trasparenza.** La direttiva (UE) 2023/1791 obbliga i centri con almeno 500 kW di potenza IT installata a pubblicare ogni anno anche indicatori sull'acqua (allegato VII) [D, F097]; il regolamento 2024/1364 prevede una banca dati europea che pubblica i dati aggregati per Stato e tiene riservati quelli dei singoli centri [D, F008].[^c4-aggregato] Nel rapporto 2017 sui siti aderenti al codice di condotta europeo, la misura del consumo d'acqua risultava attuata dallo 0,4% dei siti [D, F126].[^c4-coc-denominatore]

## 4.3 Tecnologie di raffreddamento: lo scambio tra elettricità e acqua

Il modo in cui si porta fuori il calore delle apparecchiature IT decide quanta acqua e quanta elettricità servono. La tabella riassume le classi trattate dalle fonti ⟦DA CONFERMARE: A030⟧.[^c4-tab-classi]

| Classe[^c4-economizzatore] | WUE diretto (L/kWh IT) | PUE o energia | Fonte e perimetro |
|---|---|---|---|
| Aria o liquido a secco (dry cooler) | circa 0 | aria a secco: PUE 1,25-1,40 volte quello evaporativo; liquido a secco: 1,07-1,08 (solo raffreddamento) | F129, sintesi USA; F128, simulazione |
| Ibrido, assistito da evaporazione | 0,30-1,50 | non riportato | F129, sintesi USA |
| Liquido con torre a circuito chiuso | 0,38-2,63 secondo il clima | 1,07-1,08 (solo raffreddamento) | F128, simulazione in 57 città |
| Torre evaporativa | 1,99-4,00 | non riportato | F129, 15 zone climatiche USA |

Il PUE (*Power Usage Effectiveness*) è il rapporto tra energia totale del sito ed energia IT [D, F008]. I PUE di F128 riguardano solo il raffreddamento simulato di un modulo da 10 kW IT.[^c4-pue-f129] Il PUE di 1,07 di F128 non contraddice quindi le medie autodichiarate tra 1,81 e 1,89 nei 288 siti europei del 2017, che non mostrano differenze nette tra raffreddamento ad aria, ad acqua e senza free cooling [D, F126].

Tre risultati sono coerenti tra le fonti, almeno in senso qualitativo [S, F128, F129, F117]:

- **con il raffreddamento ad aria, evaporare acqua fa risparmiare elettricità**: l'aria a secco ha WUE diretto vicino a zero, ma PUE più alto e quindi più acqua indiretta [D, F129];
- **il raffreddamento a liquido riduce l'energia di raffreddamento** del 25-56% rispetto all'aria nelle condizioni simulate [D, F128] e, secondo il gestore di un sito di calcolo statunitense, consente 60 kW per rack o più [D, F057];
- **il clima pesa quanto la tecnologia**: nella stessa simulazione la torre a circuito chiuso va da 0,38 a 2,63 L/kWh IT secondo la città [D, F128]; nello stesso impianto il WUE varia da 1,3 a 2,5 L/kWh tra le stagioni [D, F129].

Con il liquido lo scambio si attenua: nella simulazione il sistema a secco ha un PUE più basso di quello evaporativo nel 75,6% delle combinazioni, con differenze piccole (PUE mediano 1,075 contro 1,083, solo raffreddamento) [D, F128].[^c4-756] Il risultato riguarda solo piastre fredde monofase, esclude l'acqua indiretta [D, F128] e non si estende al raffreddamento ad aria.[^c4-clima-padano]

![Figura 4.2. WUE diretto (consumo) per classe di raffreddamento, in litri per kWh di energia IT [D]. Barre piene: sintesi di dati USA; barra vuota: simulazione del solo raffreddamento; rombi: esempi USA al 2030. Non sono valori misurati in Lombardia. Fonti F128, F129, F117.](../grafici/cap4_wue.png)

⟦DA CONFERMARE: A030⟧[^c4-fig42]

## 4.4 Quanta acqua: che cosa dicono le fonti

Gli esempi più completi riguardano gli Stati Uniti al 2030 [D, F117]:[^c4-esempi]

- scenario alto: raffreddamento ad aria con rigetto evaporativo, WUE 2,5 L/kWh IT, PUE 1,75, EWIF 7,6;
- scenario basso: rack a liquido, WUE 0,22 L/kWh IT, PUE 1,04, EWIF 1,11.

Gli autori indicano che il risultato complessivo varia di oltre 20 volte tra le ipotesi [D, F117]. In entrambi gli esempi il prodotto PUE per EWIF (13,3 e 1,15) è circa cinque volte il WUE diretto [S, C4-F117-indiretta-su-diretta].[^c4-ewif] Il rapporto dipende dal mix statunitense: per l'Italia non si può ripetere ⟦DA CONFERMARE: A035⟧.

Altri riferimenti: stime per clima e tecnologia in 15 zone climatiche statunitensi danno ai grandi centri (*hyperscale*) un WUE di 0,09-1,80 L/kWh [D, F129];[^c4-hyperscale] il riempimento iniziale dei circuiti richiede da 468.000 a 1,5 milioni di litri per 100 MW IT [O, F117].[^c4-lbnl] Il rapporto WWF-Università di Padova non riporta valori idrici [D, F127].

**Un sito milanese.** L'unico dato misurato in clima padano tra le fonti lette è una dichiarazione del gestore: nel 2025 il data center MILESG1 di Microsoft, a Milano, ha consumato 62,1 GWh, di cui 53,0 GWh per le apparecchiature IT, e ha ricevuto 4.840 m³ d'acqua, tutta potabile [D, F256].[^c4-milesg1] Ne risultano un PUE di 1,17 e un WUE di 0,09 litri d'acqua in ingresso per kWh IT [S, C4-MILESG1-PUE-WUE]: meno dei valori minimi delle classi ibrida ed evaporativa della tabella, che però misurano il consumo e non l'ingresso. La tecnologia di raffreddamento non è dichiarata.

Per la Lombardia tre progetti, tutti di Microsoft, dichiarano un fabbisogno nei documenti presentati al Ministero. Raffreddano l'aria con acqua che in parte evapora, prelevata soprattutto da pozzi:

| Progetto | Raffreddamento | Acqua per il raffreddamento (m³/anno) | Altri usi (m³/anno) | Fonte |
|---|---|---|---|---|
| Bornasco (MIL05, MIL06) | aria con assistenza evaporativa, giugno-settembre | 46.084 da 5 pozzi; 1,46 l/s medi, picco 22,5 l/s | potabile dalla rete, fino a 2 l/s | [O, F258] |
| Peschiera Borromeo (MIL04) | unità di trattamento aria raffreddate ad acqua | 43.506 da pozzi (34.600 raffreddamento, 4.349 lavaggio filtri, 4.557 osmosi inversa) | innaffiamento 7.350 da pozzo; civili 2.810 e industriali 691 dalla rete | [O, F259] |
| Settimo Milanese (MIL03) | unità di trattamento aria raffreddate ad acqua | 14.720 da pozzi | innaffiamento 10.000 da pozzo; civili 2.810 e industriali 690 dalla rete | [O, F142] |

*Fabbisogni idrici annui dichiarati dai proponenti; previsioni, non misure [O].*[^c4-bornasco]

Per Bornasco il proponente chiede una concessione per 2 l/s medi e scarica l'acqua trattata in un canale irriguo, il Cavo Marocco [O, F258]: ben sotto la soglia di 100 l/s delle grandi derivazioni [D, F121]. Per ML9 di Equinix, sempre a Settimo Milanese, il documento ministeriale prevede acqua di rete per la climatizzazione solo per il primo riempimento e i reintegri, senza un volume annuo [O, F260]. Gli articoli su Lacchiarella-Zibido e Travagliato riportano solo che residenti e associazioni contestano il consumo d'acqua [O via stampa, F046, F048].

## 4.5 Il denominatore: Lombardia e Milano

Il denominatore disponibile è parziale ⟦DA CONFERMARE: A032⟧.

- **Prelievi per uso potabile, 2024**: Italia 8,87 miliardi di m³, pari a 150 m³ per abitante; Lombardia 1,42 miliardi di m³, il 16,0% del totale nazionale [D, F125; S, C4-quota-Lombardia-Italia]. Solo uso potabile, misurato come prelievo.
- **Prelievi per tutti gli usi** (industriali, irrigui, raffreddamento): sono nell'Elaborato 5 del Programma di tutela e uso delle acque (PTUA) 2025 [D, F119, F132].[^c4-ptua]
- **Milano**: tutta l'acqua captata dall'acquedotto viene dalla falda, con circa 400 pozzi attivi [D, F118].[^c4-volume-milano]
- **Stato della risorsa**: al 19 ottobre 2026 i grandi laghi prealpini regolati (Maggiore, Como, Iseo, Idro, Garda) erano tra l'11% (Idro) e il 52% (Iseo) del riempimento [D, F120].[^c4-laghi][^c4-po]

## 4.6 Le regole su derivazioni, falda e scarichi

**Concessioni.** Le acque sotterranee sono pubbliche. In Lombardia la Regione rilascia le grandi derivazioni, la Città metropolitana le piccole per il territorio di Milano; per gli usi diversi da idroelettrico e irriguo la soglia di grande derivazione è 100 l/s; le grandi derivazioni industriali hanno concessioni di durata massima di 15 anni [D, F121].

**Scambio termico con la falda.** Il regolamento regionale 2/2006 disciplina l'uso delle acque sotterranee «per scambio termico» e il recupero energetico con pompe di calore [D, F130]. Prevede la reimmissione in falda delle acque usate per lo scambio termico, con deroghe secondo criteri rinviati a una delibera di Giunta; chiede per le concessioni industriali una relazione sui possibili ricicli e nega la concessione se mancano impianti di riciclo quando la destinazione li consente; stabilisce che le acque restituite non modifichino i «parametri chimico-fisici» del corpo ricettore [D, F130]. Il testo letto non contiene un limite di temperatura per l'acqua restituita ⟦DA CONFERMARE: A033⟧.[^c4-rr2] Il Codice dell'ambiente vieta lo scarico diretto nelle acque sotterranee, ma consente all'autorità competente, dopo indagine preventiva, di autorizzare la restituzione nella stessa falda delle acque degli impianti di scambio termico, senza fissare una temperatura [D, F255]. Per le acque superficiali i limiti termici ci sono: in un corso d'acqua la temperatura media a valle dello scarico non può superare di oltre 3 °C quella a monte, e di oltre 1 °C su almeno metà della sezione; nei laghi lo scarico non supera i 30 °C; nei canali artificiali la temperatura media non supera i 35 °C, con l'assenso del gestore [D, F255]. In Lombardia una delibera del 2017 disciplina la restituzione in falda delle acque usate dalle pompe di calore: secondo una rassegna normativa ammette prelievo e reimmissione solo nella prima falda e fissa una differenza massima di temperatura tra l'acqua reimmessa e quella della falda [D via fonte secondaria, F262], il cui valore non è stato letto ⟦DA CONFERMARE: A033⟧.[^c4-dgr6203]

**Deflusso ecologico.** La DGR XII/3768 del 13 gennaio 2025 impone di adeguare entro il 31 dicembre 2026 le derivazioni da acque **superficiali** al rilascio del deflusso ecologico [D, F131].[^c4-deflusso]

**Norme sui data center.** Le modifiche alla legge regionale 11/2026 votate dal Consiglio regionale comprenderebbero il raffreddamento a circuito chiuso[^c4-circuito-chiuso] e il recupero del calore [D via stampa, F104] e limiti all'acqua di raffreddamento con eccezioni [D via stampa, F021] ⟦DA CONFERMARE: A005⟧.[^c4-lr-modifiche] La legge originaria indica tra le priorità un raffreddamento che escluda i prelievi da acquedotto e da acque potabili o irrigue e che privilegi «tecnologie ad elevata efficienza idrica», e rinvia criteri e soglie alla Giunta (art. 2, c. 1, lett. d, e c. 2) [D, F224].[^c4-commento-legale] Le linee di indirizzo regionali approvate ad agosto 2026 chiedono, dove è compatibile con l'intervento, uno studio di fattibilità tecnico-economica sul recupero del calore [D, F225].

## 4.7 Il calore di scarto

**Temperature.** Una rassegna accademica riporta 50-60 °C per il ritorno dei sistemi a liquido e 25-47 °C per l'aria di ritorno, contro 45-55 °C di mandata delle reti di teleriscaldamento; per arrivare alla temperatura di rete servono pompe di calore, che consumano elettricità [D, F123][^c4-studi-originali]. Il sito statunitense a liquido di F057 restituisce acqua a circa 38 °C [D, F057], sotto la mandata tipica [S]. Le quote di recupero della letteratura vanno dal 20% al 96% secondo lo studio [D, F123].[^c4-quote-recupero]

![Figura 4.3. Temperature del calore in uscita dai data center e della mandata delle reti di teleriscaldamento (fascia), in gradi Celsius [D]. Fonti F123, F057.](../grafici/cap4_temperature.png)[^c4-fig43]

**Avalon 3 (Milano, Municipio 6).** Secondo il comunicato congiunto A2A-Retelit dell'agosto 2024, il centro avrebbe reso disponibili alla rete di teleriscaldamento 2,5 MW termici, 15 GWh di energia recuperabile in più e il calore per 1.250 famiglie in più, con esercizio previsto nei primi mesi del 2026 [O, F122].[^c4-avalon-stato] Assumendo 15 GWh all'anno, a 2,5 MWt corrispondono circa 6.000 ore a piena potenza, il 68% dell'anno [S, C4-F122-ore-equivalenti]: compatibile con un'erogazione quasi continua.[^c4-avalon-ore] Il comunicato attribuisce al centro anche 3,2 MW, che non mettiamo in rapporto con i 2,5 MWt.[^c4-avalon-32]

**A2A-Equinix (Settimo Milanese).** Il 2 luglio 2026 A2A ed Equinix hanno firmato un *agreement on terms* per recuperare il calore del campus di Settimo Milanese: «fino a 225 GWh/anno» a regime, quattro pompe di calore per 72 MW complessivi,[^c4-equinix-72] due sistemi di accumulo termico da 6.000 m³,[^c4-equinix-accumulo] circa il 20% in più del calore distribuito dalla rete di Milano [O, F133]. Il comunicato avverte che i risultati possono differire in modo sostanziale e non dà una data di esercizio [D, F133].

## 4.8 Le tesi a confronto

### Quanta acqua consuma un data center

**La tesi del consumo rilevante, nella formulazione più solida.** Con raffreddamento evaporativo il WUE diretto arriva a 2-4 L/kWh IT [D, F129]; negli esempi statunitensi l'acqua indiretta della produzione elettrica è circa cinque volte quella diretta [S, C4-F117-indiretta-su-diretta].[^c4-ewif-tesi] Il WUE varia con le stagioni [D, F129] e la risorsa può essere scarsa: al 19 ottobre 2026 i grandi laghi prealpini erano tra l'11% e il 52% di riempimento [D, F120]. Residenti e associazioni a Lacchiarella-Zibido e Travagliato contestano il consumo d'acqua dei progetti [O via stampa, F046, F048] ⟦DA CONFERMARE: A011⟧.

**La tesi del consumo contenibile, nella formulazione più solida.** Il consumo dipende dalla tecnologia scelta più che dalla presenza del data center: il liquido con dry cooler elimina l'evaporazione in sito con un PUE di raffreddamento simile a quello evaporativo [D, F128]; l'esempio basso statunitense dà 0,22 L/kWh IT [D, F117]. Gli strumenti di trasparenza esistono, con il WUE tra gli indicatori da comunicare [D, F008].

**Valutazione** [S]. Entrambe le tesi usano intervalli documentati, ma di sistemi diversi. La prima usa valori statunitensi, legati a clima e mix elettrico che non si trasferiscono, e che il consumo coincida con i periodi di scarsità in Lombardia non è documentato; la seconda sposta una parte del consumo sull'acqua indiretta e sull'elettricità [D, F129]. Nessuna delle due si può verificare per la Lombardia, per mancanza di fabbisogni dichiarati e di dati pubblici per centro [D, F008]. A parità di taglia, la tecnologia sposta il consumo diretto da circa zero a 1,75 milioni di m³/anno per 100 MW IT (§4.9).

### Aria, evaporativo o liquido

**Versioni migliori.** *Evaporativo*: evaporare acqua riduce l'elettricità del raffreddamento; uno studio citato da una rassegna riporta -21% di consumo totale in un container [D, F123].[^c4-container] *Aria a secco*: nessun consumo diretto d'acqua [D, F129]. *Liquido*: meno energia di raffreddamento, nessuna evaporazione con dry cooler [D, F128], densità elevate per rack [D, F057] e temperature di recupero più alte [D, F123].

**Valutazione** [S]. Lo scambio tra acqua ed elettricità è documentato in modo coerente, ma i numeri vengono da simulazioni e da dati statunitensi, non dal clima padano: ogni classe va usata come intervallo di scenario.

### Acqua di falda

**Versione migliore dell'uso della falda.** Le norme lombarde prevedono l'uso delle acque sotterranee per scambio termico e recupero energetico, con reimmissione, riciclo e restituzione senza alterare i parametri chimico-fisici [D, F130] (§4.6).

**Versione migliore della cautela.** A Milano tutta l'acqua potabile viene dalla falda [D, F118]; nessuna fonte letta fissa un limite di temperatura per l'acqua restituita in falda ⟦DA CONFERMARE: A033⟧ e il deflusso ecologico copre solo i prelievi superficiali [D, F131]. Alcuni comitati chiedono studi di dispersione termica per ogni insediamento [O via stampa, F017].

**Valutazione** [S]. Nessuna fonte riporta un data center lombardo raffreddato con acqua di falda né posizioni dirette di operatori o comitati: le due versioni sono ricostruite dalle norme, e il punto decisivo, i limiti termici allo scarico, non è verificato.

### Recupero del calore

**Versione migliore della tesi favorevole.** Il calore dei data center è prodotto con continuità: in un caso della letteratura è utilizzato nel 95-99% delle ore [D, F123]; un solo accordo milanese prevede circa il 20% di calore in più per la rete [O, F133]; Avalon 3 è presentato come primo caso italiano [O, F122]; l'associazione di settore IDA presenta i data center come fornitori di calore per il teleriscaldamento [O, F009].

**Versione migliore della tesi scettica.** Le temperature di uscita sono sotto quelle di rete [D, F123, F057]: servono pompe di calore che consumano elettricità (nel caso Equinix 72 MW [O, F133])[^c4-equinix-72-tesi]. Le quote di recupero della letteratura vanno dal 20% al 96% [D, F123] e le cifre milanesi sono previsioni con clausola di cautela [D, F133].

**Valutazione** [S]. Il recupero è tecnicamente documentato e a Milano ha due iniziative con soggetti identificati [D, F122, F133], ma nessuna cifra misurata; un bilancio netto (calore utile meno elettricità delle pompe di calore) non si può fare con le fonti lette.

## 4.9 Scenari sull'acqua diretta [S]

**Impostazione.** Lo scenario calcola il consumo d'acqua diretto in sito di due moduli **ipotetici** di 10 e 100 MW di potenza IT, non di progetti reali.

> consumo diretto (m³/anno) = potenza IT (MW) × 8.760 h × utilizzo × WUE (L/kWh IT)

- **Utilizzo**: 30-100%, centrale 50%, come nel capitolo 3. Il 50% coincide con un'ipotesi del Lawrence Berkeley National Laboratory per gli Stati Uniti al 2028 [D, F019];[^c4-utilizzo] il 100% è un limite fisico di calcolo. L'intervallo principale è quello al 50%.
- **WUE**: le quattro classi del §4.3 [F128, F129], con gli esempi di F117 come controllo ⟦DA CONFERMARE: A030⟧.[^c4-wue-scenari]

| Classe (WUE, L/kWh IT) | 10 MW IT, utilizzo 50% | 100 MW IT, utilizzo 50% | 100 MW IT, estremo di calcolo* |
|---|---|---|---|
| A secco (circa 0) | circa 0 | circa 0 | circa 0 |
| Ibrido (0,30-1,50) | 13.000-66.000 | 131.000-657.000 | 1,31 milioni |
| Liquido, torre a circuito chiuso (0,38-2,63) | 17.000-115.000 | 166.000-1,15 milioni | 2,30 milioni |
| Torre evaporativa (1,99-4,00) | 87.000-175.000 | 872.000-1,75 milioni | 3,50 milioni |

*Utilizzo al 100% e WUE massimo della classe. Valori in m³/anno, arrotondati [S, C4-acqua-diretta]. Con i WUE di controllo di F117 il modulo da 100 MW consumerebbe tra 96.000 e 1,1 milioni di m³/anno [S, C4-controllo-F117], dentro gli intervalli della tabella.

**Lettura.** A parità di potenza e utilizzo, la classe di raffreddamento sposta il consumo da circa zero a 1,75 milioni di m³/anno per 100 MW IT [S]. Il riempimento iniziale dei circuiti, 468-1.500 m³ per 100 MW [O, F117], vale meno dell'1,2% del consumo annuo centrale della classe ibrida e meno dello 0,2% di quella evaporativa [S, C4-riempimento].

**Confronto con i prelievi potabili lombardi.** Gli scenari calcolano un **consumo**, il dato lombardo è un **prelievo** per il solo uso potabile [D, F125]. Portiamo lo scenario a prelievo dividendo per il rapporto di consumo (consumo su prelievo) che F129 indica per due classi: 70-90% per la torre evaporativa, 40-70% per l'ibrido [D, F129]; per la torre a circuito chiuso il rapporto non è nelle fonti e il confronto non si fa. Il risultato è un ordine di grandezza ⟦DA CONFERMARE: A032⟧.[^c4-ordine-grandezza]

Per il modulo da 100 MW IT al 50% di utilizzo [S, C4-prelievo-diretto, C4-quota-potabile-Lombardia, C4-abitanti-equivalenti]:

- **torre evaporativa**: prelievo stimato di 0,97-2,5 milioni di m³/anno, pari allo 0,07-0,18% dei prelievi potabili lombardi del 2024, o ai prelievi potabili medi di 6.500-16.700 abitanti italiani (a 150 m³ per abitante);[^c4-abitanti] all'estremo di calcolo 5,0 milioni di m³, lo 0,35%;
- **ibrido**: 0,19-1,6 milioni di m³/anno, pari allo 0,01-0,12%; all'estremo 3,3 milioni di m³, lo 0,23%.

Il modulo da 10 MW vale un decimo. Una quota regionale piccola non dice nulla sull'effetto locale, che si misura sul corpo idrico da cui si preleva (pozzo, tratto di falda, canale).[^c4-effetto-locale]

**Confronto con la soglia di grande derivazione.** Se l'acqua fosse derivata direttamente da falda o da acque superficiali, il modulo da 100 MW con torre evaporativa avrebbe una portata media di 31-79 l/s, sotto la soglia di 100 l/s, e di circa 159 l/s all'estremo di calcolo; con l'ibrido 6-52 l/s, e circa 104 l/s all'estremo [S, C4-portata-media; D, F121]. Sono medie annue.[^c4-soglia]

![Figura 4.4. Portata media annua del prelievo stimato per un modulo ipotetico da 100 MW IT, in litri al secondo [S], rispetto alla soglia di grande derivazione di 100 l/s [D]. Barra: utilizzo 50%; cerchio: estremo di calcolo. Fonti F129, F019, F121.](../grafici/cap4_portata.png)

⟦DA CONFERMARE: A030⟧[^c4-fig44]

**Acqua indiretta: sospesa.** Lo scenario indiretto richiede un EWIF per il mix elettrico italiano, assente nelle fonti lette ⟦DA CONFERMARE: A035⟧; i valori statunitensi di F117 non hanno base italiana. Le tabelle non sono quindi il consumo idrico complessivo.

## 4.10 Che cosa non si sa

- Fabbisogni idrici dei progetti lombardi oltre Bornasco: prelievo, consumo, fonte e scarico.
- Testo normativo di EN 50600-4-9 o ISO/IEC 30134-9 e definizione di prelievo: norme a pagamento, non consultate (si usano le definizioni operative dichiarate).
- WUE e PUE per tecnologia in clima padano; dati europei misurati (A030).
- Prelievi lombardi per tutti gli usi; volume annuo di Milano con anno; livello della falda (A032).
- Limiti termici allo scarico in falda, delibera sulle deroghe, versione vigente del regolamento 2/2006 (A033); testo delle modifiche alla legge regionale (A005).
- Stato di Avalon 3, quantità effettive, costi e distanza dalla rete: non trovati nelle fonti lette.
- EWIF del mix italiano (A035); aggregato italiano dei dati idrici UE.
- Documenti diretti di comitati e operatori sull'acqua (A011).

## 4.11 In breve

- Prelievo, ingresso e consumo sono grandezze diverse; il WUE europeo (ingresso) non coincide con quello della norma tecnica (consumo).
- Il consumo diretto va da circa 0 a circa 4 L/kWh IT secondo tecnologia e clima (dati statunitensi o simulati); con l'aria meno acqua costa più elettricità, con il liquido a secco lo scambio si attenua nelle simulazioni.
- Modulo ipotetico da 100 MW IT al 50% di utilizzo: da circa zero a 1,75 milioni di m³/anno di consumo diretto secondo la classe, cioè per la torre evaporativa lo 0,07-0,18% dei prelievi potabili lombardi espresso come prelievo; nessun fabbisogno lombardo dichiarato; acqua indiretta sospesa.
- Falda per scambio termico prevista dalle norme, limiti termici non verificati; recupero del calore a Milano solo come previsione dei proponenti.

[^c4-letture]: Quasi tutte le schede vengono da letture parziali; le norme tecniche sono state lette solo in anteprima.
[^c4-en50600]: La definizione è letta solo da un'anteprima ospitata da un terzo; la definizione normativa di prelievo non è stata consultata, perché le norme sono a pagamento.
[^c4-wwf]: Il rapporto non dice se il kWh sia di energia IT o totale: per questo la sua definizione non si usa.
[^c4-aggregato]: Non è stato letto alcun aggregato italiano sull'acqua. Le linee guida 2025 del Centro comune di ricerca (JRC) per il Codice di condotta europeo raccomandano di rendicontare l'efficacia d'uso dell'acqua (WUE) secondo la norma ISO/IEC 30134-9, richiesta anche per la rendicontazione della direttiva [F058]; non contengono dati aggregati.
[^c4-coc-denominatore]: Il denominatore di questa tabella (su quanti siti si calcola lo 0,4%) non è indicato nella scheda.
[^c4-tab-classi]: I valori della tabella vengono da sistemi, climi e perimetri diversi e non sono valori milanesi.
[^c4-economizzatore]: La stessa sintesi di F129 riporta anche la classe «economizzatore lato aria», con WUE diretto di 0,50-1,80 L/kWh IT, dipendente da clima e umidità [D, F129]; come le altre classi di F129 è una sintesi di fonti diverse, con dati prevalentemente statunitensi. Non entra nella tabella né negli scenari del §4.9.
[^c4-pue-f129]: I valori di F129 per l'aria a secco non sono PUE assoluti ma rapporti con il PUE della torre evaporativa, posta a 1,0, ripresi da Lei e Masanet e da Karimi e coautori; la stessa tabella indica una penalità di potenza del 25-35% [D, F129].
[^c4-756]: Il denominatore sono 589 combinazioni di zona climatica e temperatura dell'acqua in ingresso ai rack; gli autori attribuiscono il risultato alla potenza dei ventilatori, che cresce con il cubo della velocità, e al consumo fisso delle pompe a spruzzo dell'evaporativo [D, F128]. Un'ipotesi del modello sfavorisce l'evaporativo: la pompa a spruzzo della torre è sempre in funzione, scelta che gli autori dichiarano cautelativa [D, F128].
[^c4-clima-padano]: Nessuno studio tratta il clima padano: F128 cita due stazioni italiane, a Roma e in Sicilia, senza analisi specifica. L'unico dato di un sito milanese è la dichiarazione di un gestore (§4.4) [F256].
[^c4-ewif]: I due EWIF dell'esempio, 7,6 e 1,11 L/kWh, sono medie nazionali statunitensi di consumo: il primo è una proiezione al 2030, il secondo un valore 2026 che esclude l'idroelettrico, esteso al 2030 [D, F117]. Il rapporto di circa cinque volte confronta quindi due consumi. L'intervallo «da 0 a meno di 5 L/kWh» che il preprint cita altrove riguarda combinazioni di tecnologie di generazione e raffreddamento, non medie nazionali [D, F117].
[^c4-hyperscale]: F129 riprende il valore da Lei e Masanet, nello stesso insieme di stime che dà 1,99-4,00 L/kWh per i sistemi evaporativi tradizionali [D, F129].
[^c4-lbnl]: La parte sull'acqua del rapporto del Lawrence Berkeley National Laboratory (F019) non è stata letta.
[^c4-ptua]: L'Elaborato 5 è in un archivio di circa 342 MB, non letto: i suoi valori non sono riportati.
[^c4-volume-milano]: La fonte riporta anche un volume d'acqua trattato, senza anno di riferimento né denominatore esplicito: non lo usiamo [D, F118].
[^c4-laghi]: È un'istantanea autunnale, non una media.
[^c4-po]: Lo stesso bollettino riporta, al 18 ottobre 2026, portate del Po di 380 m³/s a Piacenza (-66% rispetto al riferimento), 470 m³/s a Cremona (-58%) e 627 m³/s a Pontelagoscuro (-68%); come riferimento indica 1.967 m³/s, media giornaliera storica 1991-2020 [D, F120]. Il bollettino non associa il riferimento a una stazione, quindi i deficit per stazione non sono verificabili con il solo testo; non sono stati letti bollettini successivi.
[^c4-rr2]: La versione vigente del regolamento non è verificata e la delibera di Giunta sui criteri di deroga non è stata letta.
[^c4-deflusso]: La pagina regionale letta non tratta la falda.
[^c4-circuito-chiuso]: Le fonti non definiscono «circuito chiuso» in queste norme: una torre a circuito chiuso può comunque evaporare acqua (§4.3, F128).
[^c4-lr-modifiche]: Il testo approvato non è stato letto e le due testate lo descrivono in modo diverso.
[^c4-commento-legale]: Testo letto sul Bollettino ufficiale della Regione, Supplemento n. 23 del 5 giugno 2026 [F224]; la stessa lettura era in un commento legale non registrato.
[^c4-esempi]: Gli autori li presentano come esempi illustrativi [F117].
[^c4-studi-originali]: La rassegna riprende i valori da studi originali, che non abbiamo letto [F123].
[^c4-quote-recupero]: Le quote sono spesso riportate senza denominatore.
[^c4-avalon-stato]: Lo stato dell'impianto nel 2026 non è verificato: tre ricerche, l'ultima l'8 dicembre 2026, hanno trovato solo gli annunci del 2024 e nessuna fonte che confermi l'avvio o il calore effettivamente ceduto.
[^c4-avalon-ore]: Il calcolo assume che i 15 GWh siano annui: il comunicato non indica periodo né anno di riferimento. È un controllo di coerenza tra previsioni dei proponenti, non un dato di esercizio.
[^c4-avalon-32]: Il comunicato non dice di quale potenza si tratti; solo la stampa la descrive come potenza elettrica assorbita [D via stampa, F134].
[^c4-equinix-72]: Il comunicato non dice se i 72 MW siano termici o elettrici.
[^c4-equinix-accumulo]: Non è chiarito se i 6.000 m³ siano di ciascun sistema o in totale.
[^c4-ewif-tesi]: Il rapporto ha i limiti indicati al §4.4: vale per due esempi statunitensi costruiti dagli autori, con EWIF medi nazionali di consumo.
[^c4-container]: Lo studio originale, citato dalla rassegna, non è stato letto.
[^c4-equinix-72-tesi]: Il comunicato non dice se i 72 MW siano termici o elettrici.
[^c4-utilizzo]: È un'ipotesi di scenario, non una misura né un dato italiano.
[^c4-wue-scenari]: Sono valori statunitensi o simulati, non misure in clima padano.
[^c4-ordine-grandezza]: Non è una quota in senso proprio: il denominatore comprende solo l'uso potabile, e un impianto servito dall'acquedotto è già dentro quel denominatore, uno con pozzi propri no.
[^c4-abitanti]: Gli abitanti equivalenti dividono il prelievo stimato per il prelievo potabile medio italiano del 2024, 150 m³ per abitante all'anno [D, F125]: è una media nazionale, non lombarda, e serve solo come termine di confronto, non indica una popolazione servita. Quote e abitanti equivalenti dipendono inoltre dai rapporti di consumo di F129, assunti costanti.
[^c4-effetto-locale]: Su questo le fonti lette non danno dati.
[^c4-soglia]: D'estate la portata sarebbe più alta. Non è verificato se la soglia di 100 l/s valga per la portata media o massima: il confronto con la soglia va letto con questo limite.
[^c4-fig41]: La definizione della norma EN 50600-4-9 è letta solo in anteprima [D, F115]; non è stata trovata una definizione normativa di prelievo. Le definizioni di prelievo, ingresso e consumo sono quelle del preprint [D, F117].
[^c4-fig42]: I perimetri non coincidono: la barra vuota è una simulazione del solo raffreddamento di un modulo da 10 kW IT [D, F128]; le barre piene sono una sintesi di fonti diverse, prevalentemente statunitensi [D, F129]; i rombi sono esempi illustrativi degli autori [D, F117]. Per il raffreddamento a secco «circa 0» esclude i servizi per il personale e altri usi minori. È un consumo, non l'acqua in ingresso del regolamento europeo, e non comprende l'acqua indiretta. Nessun valore è misurato in clima padano.
[^c4-fig43]: Le temperature dei sistemi a liquido, dell'aria di ritorno e della mandata sono riprese da una rassegna che cita studi originali, non letti [D, F123]; il valore di circa 38 °C riguarda un solo sito di calcolo statunitense [D, F057]. Sotto la temperatura di mandata servono pompe di calore, che consumano elettricità [D, F123].
[^c4-fig44]: Medie annue: nei periodi caldi la portata può essere più alta. Non è verificato se la soglia si riferisca alla portata media o massima [D, F121]; il confronto vale per una derivazione diretta da falda o acque superficiali, non per l'allacciamento all'acquedotto. Il prelievo è ricavato dal consumo con rapporti statunitensi assunti costanti [S, F129]; la torre a circuito chiuso manca perché il rapporto non è nelle fonti. Il modulo da 10 MW IT vale un decimo.
[^c4-definizioni-acqua]: Si usano le definizioni operative dichiarate in un preprint accademico [F117] e nell'anteprima della norma [F115]: il testo di EN 50600-4-9 e ISO/IEC 30134-9 non è stato consultato perché disponibile solo a pagamento.
[^c4-milesg1]: Dati autodichiarati nella comunicazione prevista dalla direttiva europea sull'efficienza energetica, senza verifica di terzi indicata. Il sito è identificato con il codice LAU 15146, che corrisponde al codice Istat del Comune di Milano [F257]. Il WUE è calcolato sull'acqua in ingresso, cioè sul prelievo, non sul consumo; nell'anno il sito ha registrato 422 gradi giorno di raffrescamento e un'aria in ingresso alle apparecchiature IT di 29,4 °C in media [D, F256]. È un solo sito, di tipo «enterprise», con 5.474 m² di sale IT: non rappresenta i campus da decine di MW.
[^c4-bornasco]: Documenti dei proponenti pubblicati sul portale delle valutazioni ambientali del Ministero (2023); per Bornasco non è verificato a quale procedimento appartenga il documento, per nessuno dei tre l'esito. Nel documento di MIL03 gli usi civili sono 2.810 m³ in tabella e circa 3.000 nel testo. La potenza IT non è indicata nelle parti lette, quindi i fabbisogni non si possono tradurre in WUE né confrontare con gli scenari del §4.9.
[^c4-dgr6203]: È la D.G.R. X/6203 dell'8 febbraio 2017, attuativa della legge regionale 38/2015; il testo della delibera non è stato letto. La rassegna che la descrive è pubblicata in una rubrica non revisionata di una rivista scientifica [F262]. Non è verificato se la delibera si applichi anche all'acqua di raffreddamento di un data center restituita in falda.
