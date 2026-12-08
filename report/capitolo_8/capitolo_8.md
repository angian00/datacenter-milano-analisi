# Capitolo 8. Quadro normativo e autorizzativo italiano ed europeo

## 8.1 Le domande del capitolo e lo stato delle regole

Il capitolo chiede quali obblighi europei valgono e quali arrivano;[^c8-perimetro] come si autorizza un data center in Italia; quando servono l'autorizzazione integrata ambientale (AIA) e la valutazione d'impatto ambientale (VIA); che cosa disciplina la Lombardia; come si regola la connessione; che cosa è in discussione; come si confrontano semplificazione e regole più strette.[^c8-letture]

Ogni regola citata porta uno di quattro stati:

- **in vigore**: atto pubblicato e letto, almeno in parte, su fonte primaria;
- **approvato ma non riscontrato**: approvazione riferita da fonti secondarie o dalla stampa, testo ufficiale non letto;
- **proposta**: atto o testo presentato ma non adottato, comprese le proposte di attori privati;
- **annuncio**: comunicazione di un'istituzione senza testo letto.

| Regola | Livello | Stato a dicembre 2026 | Fonti |
|---|---|---|---|
| Direttiva (UE) 2023/1791, art. 12: pubblicazione dei dati dei centri dati | UE | in vigore | F097 |
| Reg. delegato (UE) 2024/1364: indicatori e comunicazione | UE | in vigore | F008, F073 |
| DL 131/2024, art. 16: obblighi di pubblicità | Italia | in vigore[^c8-tab-dl131] | F111, F109 |
| Schema UE di rating dei data center | UE | proposta[^c8-tab-rating] | F095, F096 |
| Standard minimi di prestazione | UE | in preparazione, non ancora proposti | F095, F004 |
| Cloud and AI Development Act (CADA), COM(2026) 502 | UE | proposta | F094 |
| DL 21/2026, art. 8: procedimento unico | Italia | in vigore | F055, F108, F013 |
| Linee guida MASE sulla valutazione ambientale (agosto 2024) | Italia | documento di indirizzo[^c8-tab-mase] | F099 |
| L.R. Lombardia 11/2026 | Lombardia | in vigore[^c8-tab-lr11] | F013, F054, F071 |
| DGR XII/6645 e XII/6646 del 3/8/2026 | Lombardia | approvate ma non riscontrate | F102, F103 |
| Modifiche alla L.R. 11/2026 votate dal Consiglio regionale | Lombardia | approvate ma non riscontrate | F104, F021 |
| ARERA, delibera 12/2026/R/eel (modulazione dei prelievi) | Italia | in vigore, sperimentale | F107 |
| Proposte di Terna e IDA sulle regole di connessione | Italia | proposte di attori | F105, F106 |
| Delega al Governo sui centri di elaborazione dati (S. 1821) | Italia | proposta (approvata dalla sola Camera; in commissione al Senato a ottobre 2026) | F098, F110, F233 |
| Linee guida nazionali del MIMIT | Italia | annuncio di una proposta | F052 |

![Figura 8.1. Atti, termini e previsioni citati nel capitolo, 2024-2027, per livello (UE, Italia, Lombardia). La forma del segno indica lo stato a dicembre 2026; il trattino indica una scadenza o una previsione. Etichette [D]; il 17/9/2024, il 16/11/2024 e il 21/11/2026 sono calcoli [S]. Spaziatura non in scala. Fonti: F004, F008, F013, F021, F052, F055, F094, F095, F096, F097, F098, F099, F102, F103, F107, F110, F111.](../grafici/cap8_atti.png)

La figura 8.1 ordina nel tempo gli atti della tabella e le loro scadenze ⟦DA CONFERMARE: A005⟧.[^c8-fig81]

## 8.2 Grandezze e soglie: scale da non convertire

Le soglie che decidono quale regola si applica sono espresse in grandezze diverse. Il libro non le converte l'una nell'altra e non le mette in serie: un centro con 500 kW di potenza IT e uno con gruppi elettrogeni da 50 MWt non sono due punti della stessa scala [S]. Le definizioni di potenza del libro sono nel capitolo 1.

| Grandezza | Soglie trovate | Che cosa attivano | Fonti |
|---|---|---|---|
| Domanda di potenza delle tecnologie dell'informazione installate (kW IT) | almeno 500 kW[^c8-500kw] | comunicazione dei dati (UE e Italia) | F008, F097, F111 |
| | almeno 1 MW | incentivi a seguire il codice di condotta UE | F097 |
| | «capacità superiore a 500 kW» | proposta di rating UE | F096 |
| Potenza termica nominale dei gruppi elettrogeni (MWt) | oltre 50 MWt[^c8-aia-50] | AIA | F099 |
| | da 50 a 300 MWt | AIA di competenza regionale | F013, F043 |
| | oltre 300 MWt | competenza statale | F013 |
| | da 50 a 150 MWt | verifica di assoggettabilità a VIA, di competenza statale | F099 |
| | oltre 150 MWt | VIA statale | F099 |
| Potenza richiesta di connessione (MW) | oltre 5 MW | destinazione urbanistica produttiva, L.R. 11/2026, art. 5, c. 1 | F224 |
| | oltre 5 MW[^c8-tab-connessione] | variante al piano di governo del territorio se la destinazione è incompatibile (modifiche votate) | F104 |
| | oltre 10 MW | rilevanza sovracomunale, L.R. 11/2026, art. 5, c. 7 | F224 |
| | oltre 50 MW | conferenza convocata dalla Regione, L.R. 11/2026, art. 5, c. 7 | F224 |
| Tensione di connessione (kV) | oltre 220 kV | autorità competente regionale | F055[^c8-tab-220kv] |

Le soglie di 5, 10 e 50 MW della legge lombarda sono tutte di potenza richiesta di connessione [D, F224].[^c8-soglie-lr11]

## 8.3 Regole europee in vigore e recepimento italiano

**La direttiva.** L'art. 12 della direttiva (UE) 2023/1791 sull'efficienza energetica obbliga gli Stati membri a far pubblicare ogni anno, da titolari e gestori di centri dati con potenza IT installata di almeno 500 kW, le informazioni dell'allegato VII, esclusi i dati coperti da segreto commerciale o riservatezza [D, F097]. L'allegato VII elenca dati identificativi, dati tecnici e indicatori di prestazione su energia, calore di scarto, acqua e rinnovabili; sono esclusi i centri usati solo per difesa e protezione civile [D, F097]. Per i gestori con almeno 1 MW di potenza IT gli Stati prevedono incentivi a seguire il codice di condotta europeo [D, F097]. Il termine di recepimento per l'art. 12, paragrafi 2-5, e l'allegato VII è l'11 ottobre 2025 (art. 36) [D, F097]. Per la definizione di centro dati la direttiva rinvia a quella statistica del Reg. (CE) 1099/2008 (art. 2, punto 49) [D, F097].[^c8-dir-art2]

**Il regolamento delegato.** Il Reg. delegato (UE) 2024/1364, in vigore dal 6 giugno 2024 [D, F004, F008], fissa la soglia («domanda di potenza delle tecnologie dell'informazione installate pari ad almeno 500 kW», art. 1), definisce tre tipologie di centro dati (aziendale, in coubicazione, in co-hosting: art. 2, punti 1-3) e non contiene, negli artt. 1-2, una definizione generale di centro dati [D, F008, F073].[^c8-reg-estrazione] Gli indicatori dell'allegato III comprendono PUE, WUE, FRE e REF (capitolo 1) [D, F008]. I dati dei singoli centri restano riservati; si pubblicano aggregati per Stato (art. 5) [D, F008].

**Il recepimento italiano.** Secondo la FAQ del ministero dell'Ambiente e della sicurezza energetica (MASE), l'art. 12 è recepito dall'art. 16 del decreto-legge 131/2024, «obblighi di pubblicità dei centri dati» [D, F109]. Nel decreto l'obbligo riguarda i gestori di centri dati con domanda di potenza IT installata di almeno 500 kW e chiede dati identificativi, tecnici e di prestazione secondo il Reg. 2024/1364 [D, F111].[^c8-dl131-letto] La FAQ aggiunge la pubblicazione sul sito del gestore, il caricamento nella banca dati europea e il controllo del MASE [D, F109].[^c8-dl131-soggetti]

**Tre scadenze distinte.** Le fonti indicano tre termini che non vanno fusi:

1. direttiva: entro il 15 maggio 2024 e poi ogni anno [D, F097];[^c8-scad-direttiva]
2. regolamento: prima comunicazione entro il 15 settembre 2024, poi il 15 maggio 2025 e ogni anno [D, F008, F004];
3. DL 131/2024: entro 60 giorni dall'entrata in vigore, poi entro il 15 maggio di ogni anno [D, F111]. Se l'entrata in vigore è il 17 settembre 2024, come si ricava dall'art. 18 [F111], il primo termine cade il 16 novembre 2024 [S, C8-DL131-prima-scadenza].

Gli obblighi sono documentati, il loro rispetto no: nessuna fonte letta dice quanti gestori italiani abbiano comunicato i dati né se la banca dati europea pubblichi un aggregato italiano.

## 8.4 Regole europee in arrivo

Tre iniziative sono in corso; nessuna risulta in vigore dalle schede.

**Rating dei data center (proposta).** La Commissione ha proposto il 21 settembre 2026 uno schema comune di valutazione, sotto forma di regolamento delegato soggetto a un controllo di due mesi da parte di Parlamento europeo e Consiglio [D, F095, F096]. Riguarda i singoli centri sopra 500 kW (§8.2) e chiede dati su energia e acqua, contributo alla rete e flessibilità del consumo [D, F096]. Le prime etichette sono previste per il 2027 [D, F096]. Contando due mesi dal 21 settembre, il controllo si chiuderebbe intorno al 21 novembre 2026 [S, C8-rating-fine-controllo]; qui lo schema resta una proposta.[^c8-rating-esito]

**Standard minimi di prestazione (in preparazione).** Non sono ancora proposti. La consultazione pubblica è aperta fino al 14 dicembre 2026 e la proposta legislativa è prevista nel secondo trimestre 2027 [D, F095, F004]. Nessun valore è noto.

**Cloud and AI Development Act (proposta).** La proposta COM(2026) 502 prevede almeno una «zona di accelerazione» per i data center in ogni Stato membro e un'autorizzazione entro 12 mesi all'interno delle zone [D, F094]. Triplicare la capacità europea dei data center e rilasciare permessi in meno di 18 mesi sono obiettivi politici della relazione, non norme; la stessa proposta indica due orizzonti diversi per la triplicazione, «nei prossimi cinque-sette anni» nella relazione ed entro il 2030 nella scheda finanziaria [D, F094].[^c8-cada-letto]

## 8.5 Il procedimento unico nazionale e le valutazioni ambientali

**Il procedimento unico (in vigore).** L'art. 8 del decreto-legge 21/2026, convertito dalla legge 49/2026, stabilisce che l'autorizzazione per realizzazione, ampliamento ed esercizio dei centri dati è rilasciata «nell'ambito di un procedimento unico» dall'autorità competente per l'AIA [D, F055]. Il procedimento dura al massimo dieci mesi (comma 4); la funzione non può essere delegata a enti sotto il livello provinciale nei casi previsti dal Codice dell'ambiente (comma 2); per connessioni oltre 220 kV l'autorità è la Regione interessata (comma 8) [D, F055].[^c8-comma8] Il titolo del decreto richiama anche la «risoluzione della saturazione virtuale delle reti elettriche» e l'«integrazione dei centri di elaborazione dati nel sistema elettrico» [D, F108].[^c8-dl21-rete] L'appartenenza dell'art. 8 al DL 21/2026 risulta dal testo coordinato in Gazzetta [D, F055] e dalla legge regionale [D, F224].[^c8-art8-gu]

**A chi si applica.** L'art. 8 non contiene una soglia di potenza propria né una definizione di centro dati [D, F055]. Rinvia alle tre tipologie dell'art. 2, punti 1-3, del Reg. 2024/1364 (aziendale, in coubicazione, in co-hosting) [D, F055]. Leggendo insieme i due testi, il rinvio non porta con sé la soglia di 500 kW, che sta nell'art. 1 del regolamento e riguarda l'obbligo di comunicazione [S; D, F055, F008]. Se questa lettura è corretta, il procedimento unico non ha una soglia d'ingresso in kW IT; la competenza dipende invece dalle soglie dell'AIA.

**AIA e VIA.** Le linee guida del MASE sulla valutazione ambientale dei data center, dell'agosto 2024, usano come grandezza la potenza termica nominale dei gruppi elettrogeni di emergenza [D, F099]:[^c8-mase-copia]

- oltre 50 MWt: attività soggetta ad AIA;
- da 50 a 150 MWt: verifica di assoggettabilità a VIA (art. 19 del Codice dell'ambiente);
- oltre 150 MWt: VIA;
- la competenza è statale sia per la verifica sia per la VIA (allegati II e II-bis del Codice);
- nel calcolo si sommano anche i gruppi di riserva, con un dimezzamento indicato da una risposta ministeriale del dicembre 2023 [D, F099].[^c8-risposta-2023]

La stessa copia collega a 300 MW, riferiti agli impianti di combustione, una valutazione d'impatto sanitario [D, F099].[^c8-vis-300] Per l'AIA la Regione Lombardia è competente tra 50 e 300 MWt; sopra 300 MWt e nei siti di interesse strategico nazionale la competenza è statale [D, F013, F043].

**Il nodo tra 50 e 300 MWt.** Per un centro con gruppi elettrogeni tra 50 e 300 MWt l'AIA è regionale e determina l'autorità competente per l'intero procedimento unico; la verifica di assoggettabilità a VIA (50-150 MWt) e la VIA (oltre 150 MWt) restano di competenza del ministero dell'ambiente [D, F225, F099]. Il proponente presenta l'istanza alla Regione e, contestualmente, la documentazione di VIA o di verifica sulla piattaforma del ministero [D, F225]. Il procedimento unico comprende quindi la valutazione ambientale, svolta dal ministero, con termini dimezzati (art. 8, c. 4) [D, F055]. Sotto i 50 MWt, o senza attività soggette ad AIA, il procedimento unico non si applica e servono i singoli titoli di settore [D, F225].

![Figura 8.2. Autorità per fascia di potenza termica nominale dei gruppi elettrogeni (MWt): AIA [D], verifica di assoggettabilità e VIA [D]; la colonna «livelli coinvolti» è una nostra lettura [S]. Fonti: F013, F043, F055, F099.](../grafici/cap8_competenze.png)

Il procedimento unico è rilasciato dall'autorità competente per l'AIA [D, F055]; le potenze IT non sono convertibili in MWt (§8.2).[^c8-fig82]

**Che cosa misura il tetto dei dieci mesi.** Le linee di indirizzo lombarde approvate lo fanno decorrere dalla verifica di completezza della documentazione; l'istruttoria si conclude entro 60 giorni dalla presentazione dell'istanza [D, F225]. Nessuna fonte riporta durate effettive (§8.9): il procedimento unico esiste da febbraio 2026 e la pagina regionale dei procedimenti in corso non riporta date di conclusione [D, F013].[^c8-durate]

## 8.6 Lombardia: una legge, due delibere, una modifica

**La legge regionale (in vigore).** La Lombardia ha approvato la L.R. 3 giugno 2026, n. 11, sull'insediamento dei centri dati [D, F013], pubblicata sul BURL, Supplemento n. 23 del 5 giugno 2026 [D, F224].[^c8-lr11-testo] L'art. 1 riporta una definizione propria di «centro dati» e un rinvio alle definizioni del Reg. 2024/1364 [D, F224].[^c8-lr11-art1] Oltre 5 MW di potenza richiesta di connessione il centro dati ha destinazione produttiva (art. 5, c. 1); oltre 10 MW l'insediamento ha rilevanza sovracomunale e oltre 50 MW la conferenza è convocata dalla Regione (art. 5, c. 7) [D, F224].[^c8-lr11-copia] La legge aumenta il contributo di costruzione del 100% su suolo agricolo fuori dalle aree prioritarie e del 200% nelle aree protette (art. 5, c. 4) [D, F224]; Assolombarda riporta gli stessi valori [O, F015].[^c8-assolombarda-contributo]

**Le delibere attuative.** La Giunta ha approvato il 3 agosto 2026 due delibere: la XII/6645 su priorità insediative, misure premiali e contenuti della relazione energetica, e la XII/6646 con le linee di indirizzo per i procedimenti unici, pubblicate sul BURL, Serie Ordinaria n. 35, del 28 agosto 2026 [D, F013, F225].[^c8-dgr-fonti] Le istanze presentate da quella data ricadono nella nuova disciplina [D via fonte secondaria, F103]. La bozza delle linee di indirizzo prevede [D, F014]: relazione energetica nell'istruttoria, massima produzione rinnovabile nel sito, studio di fattibilità sul recupero del calore; l'autorizzazione comprende l'impianto e le reti di utenza, non le opere di rete indicate da Terna o dal distributore.[^c8-dgr-bozza]

**Le modifiche votate dal Consiglio (approvate ma non riscontrate).** Il Consiglio regionale ha approvato modifiche con 41 voti favorevoli, 24 contrari e 2 astensioni [D via stampa, F104, F021], nella seduta del 30 novembre 2026 [F021].[^c8-modifiche-stampa] Le modifiche prevedono [D via stampa, F104, F021] ⟦DA CONFERMARE: A005⟧:

- contributo di costruzione al 300% su terreni agricoli e al 500% in aree protette;[^c8-contributo-confronto]
- almeno il 60% del fabbisogno elettrico annuo da rinnovabili, prodotte in sito o coperte da garanzie d'origine [F021];[^c8-rinnovabili-60]
- raffreddamento a circuito chiuso e recupero del calore [F104]; limiti all'acqua di raffreddamento, con eccezioni [F021];
- richiesta di connessione con soluzione di collegamento a stazioni esistenti o autorizzate;
- variante al piano di governo del territorio oltre 5 MW di potenza di connessione, se la destinazione è incompatibile [F104], e piano attuativo sui terreni agricoli [F104, F022].[^c8-variante-f021]

## 8.7 Connessione alla rete: una regola sperimentale, due proposte

Le norme lette regolano chi autorizza l'impianto, non l'accesso alla rete.

**In vigore.** La delibera ARERA 12/2026/R/eel del 3 febbraio 2026 approva il regolamento per la modulazione dei prelievi, in riduzione e in aumento, da parte di raggruppamenti di carichi, con validità sperimentale per i contratti fino al 28 febbraio 2027 [D, F107]. È una regola sulla flessibilità del carico, non sulle domande di connessione, e i data center non sono nominati [D, F107].[^c8-arera-letto] La «saturazione virtuale» richiamata nel titolo del DL 21/2026 è trattata dall'art. 7, che riguarda gli impianti a fonti rinnovabili e di accumulo, non i prelievi: Terna pubblica, e aggiorna ogni tre mesi, la capacità massima addizionale integrabile in ciascuna porzione della rete di trasmissione (comma 1); l'ARERA, entro centottanta giorni, aggiorna le regole di connessione perché Terna allochi la capacità con procedure trasparenti e non discriminatorie e la assegni in via definitiva solo a progetti abilitati o autorizzati; con quei provvedimenti perdono efficacia le soluzioni di connessione già rilasciate a progetti non autorizzati e non validate dal gestore [D, F055].[^c8-dl21-rete-2]

**Proposte.** In un'audizione presso ARERA, Terna propone di poter rilasciare soluzioni di connessione «in overbooking», riservando la capacità ai progetti con maturità dimostrabile, e chiede di rivedere le regole di connessione in linea con il DL 21/2026 [O, F105]. L'associazione di settore IDA propone di sostituire la quota fissa di 2.500 euro per la richiesta di connessione con circa 500 euro per MW, garanzie pari ad almeno metà del costo dello stallo, priorità ai progetti più maturi nel rispetto dell'ordine cronologico e decadenza dopo 90 giorni senza garanzia; oltre 100 MW chiede un progetto di fattibilità e una garanzia piena [O, F106]. Con la proposta IDA una richiesta da 5 MW pagherebbe quanto oggi, circa 2.500 euro, e una da 100 MW circa 50.000 euro, venti volte la quota attuale [S, C8-IDA-corrispettivo-richiesta]. Nessuna delle due proposte risulta adottata.

**Il contesto: i volumi richiesti.** Terna indicava circa 42 GW di richieste in alta tensione per data center a marzo 2025 [D, F003] e circa 44 GW a maggio 2025, un totale che lo stesso gestore giudicava «non realistico» [D, F002; O, F002]. Nell'audizione ARERA indica circa 100 GW «ad oggi» [D, F105] ⟦DA CONFERMARE: A007⟧.[^c8-volumi-serie]

## 8.8 Cantieri aperti in Italia

**La delega al Governo (proposta).** Il testo unificato AC 1928-A/R, che riunisce cinque proposte, è stato approvato dalla Camera il 24 febbraio 2026 e trasmesso al Senato il 26 febbraio come S. 1821 [D, F098, F110]; a ottobre 2026 era ancora in esame nella commissione competente [D, F233].[^c8-senato] I criteri di delega dell'art. 3 comprendono procedure semplificate con termini massimi, qualificazione come opera di pubblica utilità, semplificazione di VIA e AIA, priorità di accesso alla rete, priorità alle aree industriali dismesse, backup e autoproduzione a basso impatto, disciplina uniforme dei gruppi elettrogeni a gasolio e priorità al pieno utilizzo dei centri esistenti più efficienti [D, F110]. La proposta iniziale C. 1928 del 2024 [F072] è superata dal testo unificato.

**Le linee guida del MIMIT (annuncio).** Secondo un'agenzia di stampa, il 27 novembre 2026 il ministero delle Imprese ha inviato a Regioni, Comuni e all'associazione IDA una proposta di linee guida nazionali per pianificare, realizzare e gestire i data center, da valutare in conferenza dei servizi, con principi tra cui contenimento del consumo di suolo e trasparenza e un approccio proporzionato alla dimensione [D via stampa, F052].[^c8-mimit]

## 8.9 Le posizioni a confronto: semplificazione o regole più strette

**La tesi della semplificazione, nella formulazione più solida.** Per IDA, energia, reti, urbanistica e autorizzazioni non possono più essere gestite separatamente; un procedimento unico che coordini valutazioni ambientali e allacci in una conferenza di servizi rende più prevedibili i tempi e dà «certezza normativa agli investitori», accanto a «benefici concreti per le comunità locali» [O, F112]. Sempre per IDA, le code di connessione si riducono con costi e garanzie proporzionati ai MW richiesti e con priorità ai progetti maturi, senza divieti generali [O, F106]; anche Terna, gestore della rete, propone di riservare capacità ai progetti maturi [O, F105]. Secondo Urso, per il MIMIT, regole uniformi a livello nazionale darebbero «un quadro di regole chiare e condivise», nel rispetto di ambiente e paesaggio [O, F052]. Secondo Assolombarda, localizzare vicino alle reti esistenti ridurrebbe le nuove opere di connessione [O, F015]. A livello europeo la stessa logica ispira le zone di accelerazione proposte nel CADA (§8.4) [F094].

**La tesi delle regole più strette, nella formulazione più solida.** Per Legambiente Lombardia, senza una norma nazionale che pianifichi la domanda di data center, le autorizzazioni caso per caso spingono sul suolo agricolo e libero; servono piano attuativo e valutazione ambientale strategica (VAS) sulle aree libere, fotovoltaico e accumuli al posto dei gruppi diesel, valutazione ambientale, trasparenza e partecipazione; la procedura rapida della legge regionale omnibus riduce lo spazio di discussione [O, F113, F022]. La rete Stop Data Center chiede di sospendere le autorizzazioni fino a un piano nazionale su quanti centri servono e dove [O via stampa, F016]; comitati del Milanese e del Lodigiano chiedono una moratoria [O via stampa, F104]; altri comitati chiedono studi di ricaduta degli inquinanti e valutazioni cumulative [O via stampa, F017]. La Cgil Lombardia giudica le modifiche regionali un «arretramento» e chiede un percorso di partecipazione con sindaci, sindacati e cittadini [O via stampa, F104]. I Comuni, attraverso ANCI Lombardia, chiedono strumenti, competenze e un ruolo nel governo degli insediamenti [O, F114] e hanno espresso riserve sui tempi concessi loro [O via stampa, F022].

**Che cosa le fonti permettono di valutare** [S].

- *Tempi certi.* Il tetto di dieci mesi è in vigore [F055], ma nessuna fonte riporta durate effettive: l'argomento della prevedibilità non è verificabile né smentibile con i dati letti.
- *Allacci nel procedimento.* IDA descrive un procedimento che coordina anche gli allacci [F112]; la bozza lombarda esclude dall'autorizzazione le opere di rete indicate da Terna o dal distributore [F014]. Se il testo approvato lo conferma, in Lombardia il tetto dei dieci mesi non copre i tempi di quelle opere.
- *«Assenza di VIA» nella legge nazionale.* L'affermazione dei comitati [F017] non è confermata né smentita: le linee guida MASE prevedono la verifica di assoggettabilità tra 50 e 150 MWt e la VIA oltre 150 MWt [F099], e non è verificato se l'art. 8 la mantenga; la delega propone di semplificarla [F110].
- *Una cifra senza calcolo.* La quota del «10% del fabbisogno» energetico italiano attribuita a un comitato è riportata senza calcolo [O via stampa, F016]: letta come elettrica è possibile in via aritmetica ma non dimostrata (cap. 3 §3.7); il libro non la usa come dato.
- *Punto di contatto.* Industria, ambientalisti, Comuni e comitati chiedono tutti un quadro nazionale coordinato [F112, F113, F114, F016]: il disaccordo riguarda il contenuto (accelerare o programmare), non la necessità del quadro. I criteri della delega contengono elementi di entrambe le tesi: semplificazione e priorità di rete accanto ad aree dismesse e uso dei centri esistenti [F110]. Lo stesso vale per le modifiche lombarde: contributi maggiorati e requisiti su rinnovabili e acqua [F104, F021] dentro una procedura che Legambiente e Cgil criticano per tempi e partecipazione [F113, F104].[^c8-modifiche-contatto]

![Figura 8.3. Posizioni degli attori sul quadro autorizzativo come attribuite nel §8.9 [O], con il tipo di fonte (diretta o stampa). Fonti: F015, F016, F017, F022, F052, F104, F105, F106, F112, F113, F114.](../grafici/cap8_posizioni.png)

Nella figura 8.3 «non indicato» significa che le fonti lette non lo dicono ⟦DA CONFERMARE: A011⟧.[^c8-fig83]

**Squilibrio delle fonti.** Le associazioni d'impresa hanno fonti dirette (F106, F112, F015); tra le voci critiche solo Legambiente Lombardia ne ha una (F113), mentre comitati e Cgil sono documentati dalla stampa ⟦DA CONFERMARE: A011⟧.[^c8-squilibrio]

## 8.10 Che cosa non è stato possibile verificare

- **Testi ufficiali.** modifiche votate dal Consiglio regionale ⟦DA CONFERMARE: A005⟧; eventuali provvedimenti dell'ARERA attuativi dell'art. 7 del DL 21/2026 (non letti); stato dell'iter della proposta CADA (non verificato).
- **Documenti citati e non letti.** Nota MASE 155457 del 21 luglio 2026 sulle opere di rete [F014]; risposta MASE del 20 dicembre 2023 sul calcolo dei gruppi di riserva [F099]; DGR XII/6332 sullo sportello regionale [F103].
- **Applicazione.** Durate effettive dei procedimenti unici; numero di gestori italiani che hanno comunicato i dati; esito del controllo sul rating europeo.
- **Letture indirette**: F054, F071, F102, F103 (fonti secondarie); F016, F017, F021, F022, F052, F104 (stampa).

## 8.11 In breve

- In vigore: obbligo europeo di pubblicare dati da 500 kW di potenza IT, recepito dal DL 131/2024 (rispetto dell'obbligo non documentato); procedimento unico nazionale di al massimo dieci mesi presso l'autorità competente per l'AIA, con competenza decisa dalla potenza termica dei gruppi elettrogeni.
- Proposte o non riscontrate: rating e standard minimi UE, CADA, delega al Senato, linee guida MIMIT, modifiche e delibere lombarde, regole di connessione proposte da Terna e IDA.
- Le due tesi concordano sulla necessità di un quadro nazionale e divergono sul contenuto; mancano durate effettive dei procedimenti e fonti dirette dei comitati.

[^c8-letture]: Quasi tutti i testi normativi sono stati letti in parte, spesso con estrazione automatica e senza confronto visivo sull'originale; alcuni solo attraverso commenti di studi legali, associazioni o stampa. Il limite è indicato in nota dove pesa; l'elenco è al §8.10.
[^c8-perimetro]: La tassonomia UE e la direttiva NIS2, indicate nel piano come temi del quadro europeo, sono fuori dal perimetro di questo capitolo per scelta editoriale (A028): non sono state cercate né trattate.
[^c8-tab-dl131]: Testo vigente dal 15/11/2024, dopo la legge di conversione [F234].
[^c8-tab-rating]: L'esito del controllo di Parlamento europeo e Consiglio non è verificato (§8.4).
[^c8-tab-mase]: Linee guida adottate con Decreto Direttoriale n. 257 del 2/8/2024 e ancora pubblicate sul portale delle valutazioni ambientali del ministero a dicembre 2026 [F099].
[^c8-tab-lr11]: Il testo ufficiale della legge non è stato letto: contenuti noti da fonti secondarie e stampa (§8.6).
[^c8-500kw]: [S] L'atto UE scrive «pari ad almeno 500 kW» [D, F008], il comunicato sul rating «superiore a 500 kW» [D, F096]: qui si usa la formulazione dell'atto.
[^c8-aia-50]: [S] La pagina regionale scrive «pari o superiore a 50 MW» [D, F043], la copia delle linee guida MASE «superiore a 50 MW» [D, F099]: la differenza non è verificata sui testi di legge.
[^c8-tab-connessione]: La fonte non specifica se si tratti di MW elettrici o termici. La soglia viene dalle modifiche votate dal Consiglio regionale, note solo dalla stampa [F104].
[^c8-tab-220kv]: Soglia letta in un'estrazione frammentaria del testo, da riscontrare sull'originale.
[^c8-soglie-lr11]: Prima della lettura del testo ufficiale un commento legale le riferiva alla potenza termica dei gruppi elettrogeni [O, F054], un altro alla «potenza di connessione» [O, F071]; il testo conferma il secondo.
[^c8-dir-art2]: È la definizione riportata nel capitolo 1 dal regolamento di esecuzione (UE) 2022/132 [F053].
[^c8-reg-estrazione]: Gli artt. 1-2 sono gli unici letti per questo punto. Le citazioni vengono da estrazione automatica, in parte da un testo trasmesso al Consiglio [F073].
[^c8-dl131-letto]: Il testo vigente, dopo la conversione, conferma la soglia di 500 kW e rinvia alla definizione statistica del Reg. 1099/2008 come modificato dal Reg. (UE) 2024/264 [F234].
[^c8-dl131-soggetti]: Sui soggetti obbligati le fonti divergono: «titolari e gestori» nella direttiva e nella FAQ [F097, F109], solo «gestori» nella parte letta del decreto [F111].
[^c8-scad-direttiva]: La data è da verificare sul testo della direttiva.
[^c8-rating-esito]: Data di trasmissione ed esito del controllo non sono verificati: per questo lo schema è trattato come proposta.
[^c8-cada-letto]: Testo della proposta letto nel documento del Consiglio 10104/26 del 4 giugno 2026 [F094]: artt. 10 e 13, par. 5, verificati; gli obiettivi di triplicazione e dei 18 mesi sono nella relazione e nella scheda finanziaria, non negli articoli. Lo stato dell'iter legislativo non è verificato. Traduzioni nostre.
[^c8-comma8]: Estrazione frammentaria: il contenuto del comma 8 è da riscontrare sul testo.
[^c8-dl21-rete]: Nel testo coordinato con la legge di conversione i due temi corrispondono all'art. 7 (connessione degli impianti a fonti rinnovabili e di accumulo) e all'art. 8 (procedimento unico per i centri dati) [F055]; l'art. 7 è descritto più avanti, nel paragrafo sugli atti in vigore sulla rete.
[^c8-art8-gu]: Nel testo coordinato l'articolo ha la rubrica «Procedimento unico per il rilascio delle autorizzazioni ai progetti di centri dati» [F055]; la legge regionale lo richiama come «articolo 8 del decreto-legge 21/2026 convertito dalla legge 49/2026» (art. 5, c. 5) [F224].
[^c8-mase-copia]: Lette prima su una copia ospitata da un sito terzo e poi riscontrate sulla versione ufficiale del portale del ministero, con lo stesso testo sui punti citati [F099].
[^c8-risposta-2023]: La risposta ministeriale del dicembre 2023 non è stata letta: il dimezzamento è riferito dalla copia delle linee guida [F099].
[^c8-vis-300]: L'unità è scritta «MW» senza indicare se termici; la soglia non va confusa con i 300 MWt della competenza AIA.
[^c8-lr11-testo]: Fascicolo del Bollettino pubblicato sulla pagina regionale del procedimento unico [F013].
[^c8-lr11-art1]: La legge rinvia alle definizioni del regolamento senza indicare a quali punti (art. 1, c. 3) [F224].
[^c8-assolombarda-contributo]: Descrizione di una fonte di parte, non confermata sul testo di legge.
[^c8-dgr-fonti]: Le delibere e la loro pubblicazione sul BURL sono indicate dalla pagina regionale, che ne allega i testi [F013]; della XII/6646 sono stati letti la delibera e le linee approvate [F225], della XII/6645 solo il titolo. Le stesse date erano riferite dall'associazione dei costruttori ANCE [F102, F103].
[^c8-dgr-bozza]: Il contenuto noto viene dalla bozza [F014]: le differenze dal testo approvato non sono verificate.
[^c8-modifiche-stampa]: Il voto è riferito dalla stampa; F021 indica la seduta del 30 novembre 2026, F104 non indica la data. Il testo approvato non è stato letto (A005).
[^c8-contributo-confronto]: [S] Il confronto con i valori precedenti (100% e 200%) non è possibile con le fonti lette: un aumento del 100% [F015] e un contributo al 300% [F104, F021] possono indicare basi diverse.
[^c8-rinnovabili-60]: F104 parla invece di «quota di riferimento» del 60% [F104].
[^c8-variante-f021]: F021 riporta invece destinazione produttiva oltre 5 MW e conferenza di concertazione oltre 10 MW, senza indicare la grandezza.
[^c8-arera-letto]: La delibera è stata letta solo in parte: i data center non sono nominati nella parte letta [F107].
[^c8-dl21-rete-2]: Testo coordinato con la legge 49/2026 [F055]: l'art. 7 inserisce l'art. 10-bis nel d.lgs. 190/2024. La norma non nomina i data center e non prevede la pubblicazione di una capacità per nodo sul lato dei prelievi. I provvedimenti dell'ARERA che la attuano non sono stati cercati né letti.
[^c8-volumi-serie]: [S] L'audizione non ha una data esplicita [F105]. Date e perimetri delle tre cifre (42, 44 e 100 GW) sono diversi: non formano una serie.
[^c8-senato]: Scheda di iter del Senato aggiornata al 14 ottobre 2026: assegnato all'8ª Commissione in sede referente il 4 marzo 2026, «in corso di esame in commissione» [F233].
[^c8-mimit]: Notizia di agenzia: il testo della proposta non è stato letto e nessuna soglia è nota.
[^c8-modifiche-contatto]: Contenuto delle modifiche lombarde per quanto riferito dalla stampa [F104, F021].
[^c8-squilibrio]: Comitati e Cgil sono noti solo dalla stampa (A011). La posizione di ANCI Lombardia viene da un documento del giugno 2025, precedente alla legge regionale e al DL 21/2026 [F114]. Mancano singoli operatori e la Regione come attore politico (solo una dichiarazione in F022).
[^c8-fig81]: La data del 15/5/2024 è da verificare sul testo della direttiva [D, F097]. Il 17/9/2024 è ricavato dall'art. 18 del decreto [S; D, F111]. Le date delle delibere regionali sono quelle della pagina regionale [F013]; la data del voto regionale [F021] non è stata letta su atti ufficiali. Esito del controllo sul rating, stato al Senato della delega dopo febbraio 2026 e vigenza attuale delle linee guida MASE non sono verificati. Il capitolo non dà una data al DL 21/2026 [F055] né alla proposta CADA [F094].
[^c8-fig82]: La soglia è «pari o superiore a 50 MW» per l'AIA e «superiore a 50 MW» per la verifica di assoggettabilità: vengono da due allegati diversi del Codice dell'ambiente, come riportano le linee di indirizzo regionali [D, F225] (la stessa differenza c'è tra F043 e F099); la figura non mostra quindi la fascia fino a 50 MWt. Le linee guida MASE sono lette su una copia non ufficiale [D, F099]. Il calcolo della potenza comprende i gruppi di riserva, con il dimezzamento riferito al §8.5. Nei siti di interesse strategico nazionale la competenza AIA è statale [D, F013, F043]. La ripartizione delle competenze è quella delle linee di indirizzo regionali [F225]. Il comma 8 viene da un'estrazione frammentaria [F055]. La soglia di 300 MW per la valutazione d'impatto sanitario non è mostrata e non va confusa con i 300 MWt dell'AIA.
[^c8-fig83]: «Non indicato» non significa che l'attore sia contrario. La posizione di ANCI Lombardia viene da un documento del giugno 2025, precedente alla L.R. 11/2026 e al DL 21/2026 [O, F114]. Comitati e Cgil sono documentati solo dalla stampa. Mancano singoli operatori e la Regione come attore politico.
[^c8-lr11-copia]: Testo letto sul Bollettino ufficiale della Regione, Supplemento n. 23 del 5 giugno 2026 [F224]; sui punti citati coincide con la copia non ufficiale letta in precedenza [F173]. Le soglie del c. 7 si riducono della potenza del fotovoltaico installato nell'area, se l'area è tra quelle prioritarie (art. 5, c. 12).
[^c8-durate]: Pagina consultata il 5 dicembre 2026; la tabella dei procedimenti in corso, con la data di avvio, non mostrava righe nella versione letta. Le durate si potranno misurare solo sui procedimenti conclusi.
