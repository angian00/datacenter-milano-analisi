# Revisione indipendente del capitolo 1 (bozza C1.3)

*Revisore: sotto-agente, modello Opus 5.5 (`claude-opus-5-5`), 2026-12-03. Base: `CLAUDE.md`, `APERTI.md`, `report/capitolo_1/capitolo_1.md`, `report/capitolo_1/definizioni.md` (solo controllo di coerenza), schede `fonti/schede/` F001, F005, F008, F019, F043, F053-F058, F060-F065, F067-F073 e righe di `fonti/registro.csv`. Nessuna fonte grezza, nessun accesso web. Cifre e citazioni sugli originali non controllate (le controlla un altro agente).*

Formato: **testo attuale** (copiato esattamente) → **testo proposto**, con il motivo. Ordine: dall'impatto maggiore al minore. Tutti i testi attuali sono stati confrontati automaticamente con il file: compaiono esattamente.

---

## A. Correzioni importanti (etichette, inferenze presentate come fatti, coerenza con le schede)

### 1. Legenda: [D] definito in modo più debole di CLAUDE.md
Motivo: CLAUDE.md definisce [D] come «dato verificato su fonte». La legenda dice «riportato da una fonte», e questo permette [D] semplice su fonti secondarie (F054, F056) mentre altrove il capitolo usa varianti («[D via stampa]», «[D via indagine di settore]») non dichiarate. Va fissata una regola unica, usata poi in tutto il capitolo (vedi voci 6, 7, 18).

- Attuale: `**Come leggere le etichette.** [D] è un dato riportato da una fonte; [S] una lettura, un calcolo o una definizione nostra; [O] la posizione di un attore, a cui è attribuita.`
- Proposto: `**Come leggere le etichette.** [D] è un dato verificato su una fonte primaria (ente pubblico, atto, gestore, laboratorio pubblico). Quando il dato arriva da una fonte non primaria lo diciamo nell'etichetta: [D via stampa], [D via fonte secondaria] (commenti di studi legali, siti tecnici, studi commissionati), [D via indagine di settore]. Una proiezione o un'ipotesi della fonte è etichettata [D, proiezione della fonte] o [D sulla frase]. [S] è una lettura, un calcolo o una definizione nostra; [O] la posizione di un attore, a cui è attribuita.`

### 2. Sintesi (§1.1): affermazioni assolute che le schede non sostengono
Motivo: (a) la definizione della Dir. 2023/1791, art. 2, non è stata letta (F070, A016): «quella europea generale è statistica» va limitata a ciò che si è letto, come fa già il §1.2, oss. 1; (b) l'assenza di soglie per le etichette di mercato vale solo per la parte letta dello studio BEREC (circa un sesto, F056); (c) le grandezze definite nella tabella del §1.5 sono sette, non «almeno sei», e alcune sono collegate fra loro (disponibile, impegnata e prelevata si riferiscono allo stesso punto di prelievo e alla stessa unità), quindi «non confrontabili tra loro» è troppo forte.

- Attuale: `Nelle fonti lette non esiste una definizione unica: quella europea generale è statistica, il regolamento europeo del 2024 classifica i centri per modello di gestione e non per dimensione, la legge lombarda è stata letta solo in riproduzioni parziali. Le etichette di mercato («hyperscale», «edge») non hanno soglie formali.`
- Proposto: `Nelle fonti lette non esiste una definizione unica: l'unica definizione europea generale che abbiamo letto è statistica (quella della direttiva del 2023 non l'abbiamo letta), il regolamento europeo del 2024 classifica i centri per modello di gestione e non per dimensione, la legge lombarda è stata letta solo in riproduzioni parziali. Nelle fonti lette le etichette di mercato («hyperscale», «edge») non hanno soglie formali. ⟦DA CONFERMARE: A016⟧`

- Attuale: `Le fonti usano almeno sei grandezze di potenza diverse, non confrontabili tra loro: per questo il libro ne adotta due, la potenza IT e la potenza di prelievo, sempre etichettate.`
- Proposto: `Le fonti primarie lette definiscono sette grandezze di potenza diverse (§1.5), più altre usate senza definizione; misurano cose diverse e non si possono sostituire l'una all'altra. Per questo il libro ne adotta due, la potenza IT e la potenza di prelievo, sempre etichettate.`

### 3. §1.3: la legge lombarda non è sostenuta dalla scheda F054 e manca il marcatore
Motivo: la scheda F054 (ricontrollo C1.2) dice «Non verificato quali punti richiami la legge regionale». Il capitolo afferma invece che la L.R. richiama le tre tipologie. Inferenza presentata come dato, senza ⟦DA CONFERMARE⟧.

- Attuale: `Sono le uniche che le norme italiane lette richiamano [D, F055; F054 via fonte secondaria].`
- Proposto: `Il DL 21/2026 richiama solo queste tre tipologie [D, F055] ⟦DA CONFERMARE: A015⟧. La legge lombarda rinvia alle definizioni del regolamento [D via fonte secondaria, F054], ma non sappiamo a quali punti: non verificato.`

### 4. §1.2, osservazione 3: generalizza al plurale ciò che vale per un solo atto
Motivo: stesso punto della voce 3. La lettura combinata riguarda solo F055 e F008; per la legge lombarda la portata del rinvio non è nota (F054).

- Attuale: `3. **Il rinvio delle norme italiane non porta con sé la soglia di 500 kW.**`
- Proposto: `3. **Il rinvio del DL 21/2026 non porta con sé la soglia di 500 kW.**`

E in coda all'osservazione aggiungere: `Per la legge lombarda non sappiamo a quali punti del regolamento rinvii [F054].`

### 5. §1.5, soglie lombarde: il nesso con il Codice dell'ambiente non è solo un'ipotesi nostra, e «un dato primario c'è per una sola soglia» è fuorviante
Motivo: secondo la scheda F054, Osborne Clarke collega l'intervallo 50-300 MW all'AIA regionale «art. 7 comma 4-ter D.Lgs. 152/2006». Quindi il collegamento con la norma ambientale è già nel commento: presentarlo come «ipotesi nostra» non è corretto. Inoltre F043 non è un dato primario su una soglia della L.R. 11/2026 ma su una soglia di un'altra norma; la frase attuale fa pensare che una delle soglie della legge sia confermata, e la frase successiva lo contraddice.

- Attuale: `Un dato primario c'è per una sola soglia: la pagina della Regione assegna alla competenza regionale i centri dati con gruppi elettrogeni di potenza termica nominale totale «pari o superiore a 50 MW e inferiore a 300 MWt», in base al Codice dell'ambiente [D, F043]. Ipotesi nostra, non verificata: l'intervallo 50-300 dei commenti potrebbe venire da questa soglia ambientale e non dall'articolo urbanistico della legge [S] ⟦DA CONFERMARE: A015⟧.`
- Proposto: `Nessuna delle soglie della legge è confermata da una fonte primaria. Una fonte primaria esiste per un intervallo simile, ma in un'altra norma: la pagina della Regione assegna alla competenza regionale i centri dati con gruppi elettrogeni di potenza termica nominale totale «pari o superiore a 50 MW e inferiore a 300 MWt», in base al Codice dell'ambiente [D, F043]. Lo stesso commento Osborne Clarke collega l'intervallo 50-300 all'autorizzazione integrata ambientale regionale prevista dal Codice dell'ambiente (art. 7, c. 4-ter, D.Lgs. 152/2006) [O, F054]. È quindi probabile, ma non verificato, che i 50-300 MW vengano da questa norma ambientale e non dall'articolo urbanistico della legge [S] ⟦DA CONFERMARE: A015⟧.`

### 6. §1.3: lo studio BEREC è fonte secondaria ma porta [D] semplice
Motivo: il registro classifica F056 come `secondaria`; il capitolo lo dice, ma poi usa [D, F056]. Con la regola della voce 1 l'etichetta va adeguata (anche per coerenza con F054, che il capitolo etichetta «via fonte secondaria»). Nota per il coordinatore: la scheda F056 dice invece «Tipo: primaria (ente regolatore UE), con autori esterni»; scheda e registro vanno allineati. La scheda avverte anche che le citazioni «sono tratte dal riassunto del modello e vanno riscontrate sul PDF».

- Attuale: `Fonte: [D, F056]; lettura parziale (circa 100.000 caratteri su circa 647.000).`
- Proposto: `Fonte: [D via fonte secondaria, F056]; lettura parziale (circa 100.000 caratteri su circa 647.000); le citazioni vanno riscontrate sul PDF.`

- Attuale: `Nella parte letta lo studio non fissa soglie in MW, in numero di server o in metri quadrati per enterprise, colocation e hyperscale [D, F056].`
- Proposto: `Nella parte letta lo studio non fissa soglie in MW, in numero di server o in metri quadrati per enterprise, colocation e hyperscale [D via fonte secondaria, F056].`

- Attuale: `Lo studio BEREC usa «contracted grid capacity» senza definirla [D, F056].`
- Proposto: `Lo studio BEREC usa «contracted grid capacity» (capacità di rete contrattualizzata) senza definirla [D via fonte secondaria, F056].`

### 7. §1.2, tabella: «vigente» non verificato per due atti
Motivo: per la Dir. 2023/1791 la scheda F070 dice «Entrata in vigore: NON LETTA. Non verificato». Per il Reg. 2022/132 la scheda F053 dice che il testo consolidato del Reg. (CE) 1099/2008 non è stato letto. Il resto della riga già marca ciò che non è letto; lo stato va trattato allo stesso modo.

- Attuale: `| Dir. (UE) 2023/1791, art. 2 e art. 12 [F070] | vigente | non letto [F070] ⟦DA CONFERMARE: A016⟧ | non verificato |`
- Proposto: `| Dir. (UE) 2023/1791, art. 2 e art. 12 [F070] | pubblicata nella GUUE il 20/9/2023; entrata in vigore non verificata | non letto [F070] ⟦DA CONFERMARE: A016⟧ | non verificato |`

- Attuale: `| Reg. di esecuzione (UE) 2022/132, All. A, p. 2.6.3.1.16 [F053] | vigente; ai fini delle statistiche sull'energia |`
- Proposto: `| Reg. di esecuzione (UE) 2022/132, All. A, p. 2.6.3.1.16 [F053] | pubblicato il 28/1/2022 (vigenza del testo consolidato non verificata); ai fini delle statistiche sull'energia |`

### 8. §1.5, convenzione: «potenza di prelievo» unisce due grandezze diverse, manca il marcatore A017 e manca il limite «reti di distribuzione» di F067
Motivo: (a) «richiesta o assegnata» mette sotto un'unica etichetta la potenza chiesta in connessione (F069) e quella disponibile o impegnata (F067), che il capitolo stesso presenta come grandezze distinte; (b) la definizione di connessione viene da un glossario del 2013 forse superato e il TICA non è letto: la convenzione dipende da A017; (c) `definizioni.md` annota che le definizioni ARERA valgono nel «contesto distribuzione», mentre Terna scrive che i data center si allacciano in alta tensione (F062): il capitolo ha perso questa avvertenza; (d) «È un limite superiore al prelievo» è una nostra deduzione senza etichetta; (e) per il lettore, «potenza di prelievo» (convenzione) e «potenza prelevata» (ARERA, picco di 15 minuti) sono quasi omonime ma diverse.

- Attuale: `- **Potenza di prelievo (P_rete, MW):** la potenza richiesta o assegnata in connessione al punto di prelievo [F069; F067 per disponibile e impegnata]. È un limite superiore al prelievo, non un consumo.`
- Proposto: `- **Potenza di prelievo (P_rete, MW):** la potenza per cui il data center chiede l'accesso alla rete (potenza di connessione) [F069, versione 2013] ⟦DA CONFERMARE: A017⟧. Se la fonte riporta invece la potenza disponibile o impegnata [F067], la indichiamo con il suo nome e non la sommiamo né la confrontiamo con la potenza di connessione. Le definizioni ARERA lette riguardano i clienti allacciati alle reti di distribuzione, mentre i grandi data center si allacciano in alta tensione [F062]: la loro applicazione ai data center è una nostra estensione [S]. La P_rete è un tetto, non un consumo: il prelievo effettivo può essere molto più basso [S]. Da non confondere con la «potenza prelevata» di ARERA, che è il picco di un quarto d'ora.`

- Attuale (tabella): `| Potenza di connessione (MW) | «Potenza dell'impianto per la quale è richiesto l'accesso alle infrastrutture della rete» [D, F069, versione 2013] | rete di trasmissione; non è un prelievo effettivo |`
- Proposto: `| Potenza di connessione (MW) | «Potenza dell'impianto per la quale è richiesto l'accesso alle infrastrutture della rete» [D, F069, versione 2013] ⟦DA CONFERMARE: A017⟧ | rete di trasmissione; non è un prelievo effettivo |`

- Attuale (tabella): `| Potenza disponibile (kW) | «la massima potenza prelevabile in un punto di prelievo senza che il cliente finale sia disalimentato» [D, F067] | punto di prelievo di un cliente finale |`
- Proposto: `| Potenza disponibile (kW) | «la massima potenza prelevabile in un punto di prelievo senza che il cliente finale sia disalimentato» [D, F067] | punto di prelievo di un cliente finale delle reti di distribuzione |`

### 9. §1.5, tabella delle grandezze: la terza colonna è una nostra lettura ma non è etichettata
Motivo: frasi come «non è un consumo misurato e non comprende il raffreddamento» o «è un picco di 15 minuti, non una media annua» sono deduzioni nostre (corrette ma [S]); la tabella porta solo [D] nella seconda colonna.

- Attuale: `| Grandezza | Definizione nella fonte | A che cosa si applica |`
- Proposto: `| Grandezza | Definizione nella fonte | A che cosa si applica (nostra lettura [S]) |`

### 10. §1.5, «che cosa manca»: inferenza etichettata [D]
Motivo: che la potenza totale «compaia in modo implicito» nel rapporto tra energie è una nostra lettura; inoltre il PUE è un rapporto tra energie, non tra potenze.

- Attuale: `compare solo in modo implicito nel rapporto tra energie del PUE [D, F008] ⟦DA CONFERMARE: A017⟧.`
- Proposto: `il regolamento definisce solo l'energia totale del centro, usata nel PUE [D, F008]; l'equivalente in potenza non è definito [S] ⟦DA CONFERMARE: A017⟧.`

### 11. §1.6: da un rapporto tra potenze a un PUE, che è un rapporto tra energie
Motivo: il capitolo insiste (giustamente) sulla distinzione potenza/energia; qui la salta. La frase di F065 parla di potenza («power entering»), il PUE di energia annua.

- Attuale: `cioè un PUE intorno a 2 [S, 1/0,5].`
- Proposto: `cioè, se lo stesso rapporto valesse per l'energia consumata in un anno, un PUE intorno a 2 [S, 1/0,5].`

### 12. §1.7: «la più citata» senza fonte, e motivazione attribuita ai gestori
Motivo: superlativo senza base (nessuna scheda conta le citazioni); «è uno dei motivi per cui i grandi centri prevedono gruppi elettrogeni propri» generalizza a «i grandi centri» e attribuisce un motivo senza fonte (le schede MASE F026-F029 mostrano gruppi elettrogeni in alcuni progetti, non il perché). Il Tier è una certificazione volontaria (F061).

- Attuale: `La classificazione più citata è quella in quattro livelli («Tier») dell'Uptime Institute.`
- Proposto: `Una classificazione dell'affidabilità usata nel settore è quella in quattro livelli («Tier») dell'Uptime Institute, un'organizzazione privata che rilascia certificazioni su richiesta dei gestori [D via stampa, F061].`

- Attuale: `È uno dei motivi per cui i grandi centri prevedono gruppi elettrogeni propri [S].`
- Proposto: `Ne segue che, per ottenere un livello Tier, la riserva di energia deve essere prodotta nel sito, per esempio con gruppi elettrogeni [S]. Diversi progetti lombardi in valutazione ambientale prevedono gruppi elettrogeni di emergenza [F026-F029, solo titoli dei procedimenti]; le ragioni dei proponenti non sono verificate.`

Nota per il coordinatore: non esiste una voce in `APERTI.md` per la fonte primaria Uptime sui Tier; valutare se aprirla (non bloccante).

### 13. §1.2, tabella: la parafrasi della proposta C. 1928 porta [D]
Motivo: la scheda F072 dice che la definizione «è una parafrasi, non una citazione letterale verificata»; e l'assenza di soglie vale solo per il testo letto.

- Attuale: `| Proposta di legge C. 1928, XIX legislatura [F072] | **non vigente** | «centri di elaborazione dati» come insieme di risorse umane, fisiche, architetturali, elettroniche e tecnologiche (parafrasi dell'estrazione) [D] | nessuna [D] |`
- Proposto: `| Proposta di legge C. 1928, XIX legislatura [F072] | **non vigente**; iter non verificato | «centri di elaborazione dati» come insieme di risorse umane, fisiche, architetturali, elettroniche e tecnologiche (parafrasi da estrazione automatica, non verificata) [D, parafrasi] | nessuna nel testo letto [D] |`

---

## B. Correzioni di media importanza

### 14. §1.4, tabella delle quote: etichetta fuori schema
- Attuale: `| Server per l'intelligenza artificiale | 55% | idem | USA, 2030, scenario di riferimento | [proiezione, F063] |`
- Proposto: `| Server per l'intelligenza artificiale | 55% | idem | USA, 2030, scenario di riferimento | [D, proiezione della fonte, F063] |`

### 15. §1.4: definizioni di «infrastruttura» diverse fra le fonti, affiancate senza avvertenza
Motivo: F063 = raffreddamento e distribuzione dell'energia; F064 include anche illuminazione e sicurezza; F065 = alimentazione e raffreddamento. La tabella mette 36%/31% (2018-2024) accanto al 50% (2006) e il lettore può leggerla come serie storica.

- Attuale: `Le quote disponibili riguardano tutte gli Stati Uniti, oppure non indicano paese e anno.`
- Proposto: `Le quote disponibili riguardano tutte gli Stati Uniti, oppure non indicano paese e anno. Le fonti non definiscono «infrastruttura» allo stesso modo (F063: raffreddamento e distribuzione dell'energia; F065: alimentazione e raffreddamento): le righe del 2006 e quelle del 2018-2024 non vanno lette come una serie storica [S].`

### 16. §1.4: generalizzazione da una sola fonte
- Attuale: `Secondo, nelle fonti recenti non ci sono quote separate per UPS, trasformatori e gruppi elettrogeni [F063].`
- Proposto: `Secondo, l'unica fonte recente letta sulle quote (LBNL 2025) non dà quote separate per UPS, trasformatori e gruppi elettrogeni [F063].`

### 17. §1.6: «sopra i 500 kW» contro «pari ad almeno 500 kW» dell'art. 1
Motivo: incoerenza interna con la tabella del §1.2 e con la scheda F008 (soglia ≥ 500 kW).

- Attuale: `Il Reg. 2024/1364 elenca nell'Allegato III gli indicatori che i centri sopra i 500 kW di potenza IT devono comunicare [D, F008]:`
- Proposto: `Il Reg. 2024/1364 elenca nell'Allegato III gli indicatori che i centri con almeno 500 kW di potenza IT installata devono comunicare [D, F008]:`

### 18. §1.5, fattore di utilizzo: denominatore non specificato
Motivo: «potenza di riferimento» è vaga proprio dove il capitolo distingue più potenze; la scheda F019 nota che neppure LBNL definisce il denominatore.

- Attuale: `Il fattore di utilizzo è il rapporto tra energia consumata in un anno e potenza di riferimento moltiplicata per 8.760 ore [S].`
- Proposto: `Il fattore di utilizzo è il rapporto tra energia consumata in un anno e una potenza di riferimento moltiplicata per 8.760 ore [S]; il valore cambia a seconda che la potenza di riferimento sia la potenza IT o la potenza di prelievo, e va sempre detto quale si usa.`

E dopo «e riguarda gli Stati Uniti.» aggiungere: `La fonte non dice a quale potenza si riferisca il 50% [F019].`

### 19. §1.2, osservazione 4: «due fonti secondarie» ma le schede sulla legge lombarda sono tre
Motivo: F071 (grplex) non riporta la definizione, ma è una terza fonte secondaria sulla legge; il lettore del §1.5 la ritrova e può pensare a un'incoerenza.

- Attuale: `4. **Sulla legge lombarda le due fonti secondarie non concordano.**`
- Proposto: `4. **Sulla definizione della legge lombarda le due fonti secondarie che ne parlano non concordano.**`

### 20. §1.2, nota sulla C. 1928: comparativo senza etichetta
- Attuale: `La proposta C. 1928 [F072] è un esempio di definizione italiana più ampia, che comprende anche le risorse umane;`
- Proposto: `La proposta C. 1928 [F072] è un esempio di definizione italiana più ampia di quelle europee lette, perché comprende anche le risorse umane [S];`

### 21. §1.8: elenco delle letture parziali incompleto
Motivo: le schede dichiarano letture parziali anche per F019 (circa metà, registro), F054 (testo fermato al comma 3), F055 (estrazione parziale), F060 (solo catalogo), F072 (estrazione automatica), F073 (solo artt. 1-2).

- Attuale: `- **Letture parziali** dichiarate nelle schede: F053, F056, F062, F063, F064, F065, F067, F069, F070.`
- Proposto: `- **Letture parziali** dichiarate nelle schede o nel registro: F019, F053, F054, F055, F056, F060, F062, F063, F064, F065, F067, F069, F070, F072, F073.`

### 22. §1.8: la grandezza delle soglie va attribuita
- Attuale: `definizione dell'art. 1 e grandezza delle soglie dell'art. 5 ⟦DA CONFERMARE: A015⟧.`
- Proposto: `definizione dell'art. 1 e grandezza delle soglie (art. 5 secondo F071) ⟦DA CONFERMARE: A015⟧.`

---

## C. Leggibilità per un lettore non tecnico

### 23. Sigle usate prima di essere spiegate o mai spiegate
- PUE compare nella tabella del §1.5 («alla base del PUE») prima della spiegazione nel §1.6.
  - Attuale: `| Energia (MWh, TWh) | energia totale del data center (EDC) ed energia IT (EIT), alla base del PUE [D, F008] |`
  - Proposto: `| Energia (MWh, TWh) | energia totale del data center (EDC) ed energia IT (EIT), alla base del PUE, l'indicatore di efficienza spiegato nel §1.6 [D, F008] |`
- WUE, FRE, REF: aggiungere il nome per esteso nella colonna «Indicatore».
  - Attuale: `| PUE | EDC / EIT |` → Proposto: `| PUE (efficacia nell'uso dell'energia) | EDC / EIT |`
  - Attuale: `| WUE | WIN / EIT |` → Proposto: `| WUE (efficacia nell'uso dell'acqua) | WIN / EIT |`
  - Attuale: `| FRE | EREUSE / EDC |` → Proposto: `| FRE (fattore di riutilizzo dell'energia) | EREUSE / EDC |`
  - Attuale: `| REF | ERES-TOT / EDC |` → Proposto: `| REF (fattore di energia rinnovabile) | ERES-TOT / EDC |`
  (Traduzioni dei nomi da verificare sul testo italiano dell'Allegato III, non letto in F073.)
- TICA mai sciolto.
  - Attuale: `Non abbiamo letto la definizione di «potenza richiesta» nelle regole di connessione (TICA)` → Proposto: `Non abbiamo letto la definizione di «potenza richiesta» nelle regole di connessione di ARERA (Testo integrato delle connessioni attive, TICA)`
- HPC mai sciolto.
  - Attuale: `| HPC, modulari, pubblici, telco, ibridi | descrizioni qualitative |` → Proposto: `| HPC (calcolo ad alte prestazioni), modulari, pubblici, telco (degli operatori di telecomunicazioni), ibridi | descrizioni qualitative |`
- «rack» mai spiegato.
  - Attuale: `«60 kilowatts (kW) per rack or more» [D, F057]: è una capacità dichiarata per un singolo rack di un singolo sito` → Proposto: `«60 kilowatts (kW) per rack or more» (60 kW o più per rack, cioè per armadio di server) [D, F057]: è una capacità dichiarata per un singolo rack di un singolo sito`

### 24. Citazioni in inglese senza traduzione
Per un lettore italiano non tecnico, aggiungere tra parentesi una traduzione (marcata come nostra) a: «tens or even hundreds of megawatts of IT capacity» (decine o anche centinaia di megawatt di capacità IT); «The UPS acts as a battery backup» (l'UPS funge da riserva a batteria: qui la frase italiana precede già, basta tenerla); «may inherently contain single points of failure» (può contenere per sua natura punti singoli di guasto); «measured in minutes» (misurate in minuti); «only about half the power entering the data center is used by the IT equipment» (solo circa metà della potenza che entra nel data center è usata dalle apparecchiature IT); «Assuming an average capacity utilization rate of 50%» (ipotizzando un tasso medio di utilizzo della capacità del 50%).

Esempio:
- Attuale: `ma il progetto «may inherently contain single points of failure» |`
- Proposto: `ma il progetto «may inherently contain single points of failure» (può contenere per sua natura punti singoli di guasto) |`

### 25. DL 21/2026, «220 kV per la competenza»: poco chiaro
- Attuale: `nessuna soglia in MW; 220 kV per la competenza (c. 8) [D]`
- Proposto: `nessuna soglia in MW; per le connessioni oltre 220 kV l'autorità competente è la regione (c. 8) [D]`

### 26. Nota di lavoro nell'intestazione
La frase «Le citazioni tra virgolette vengono da estrazioni automatiche e vanno riscontrate sul documento (blocco C1.4)» è corretta per la bozza ma va tolta o riscritta per il lettore nella versione finale, dopo il riscontro (es. «Le citazioni sono state riscontrate sui documenti originali il …»).

---

## D. Note per il coordinatore (fuori dal testo del capitolo)

- **Registro e scheda F056 discordano sul tipo** (registro: secondaria; scheda: primaria). Allineare; questa revisione segue il registro.
- **Voci aperte mancanti**, non bloccanti: fonte primaria Uptime sui Tier (§1.7); testo italiano ufficiale del Reg. 2022/132 (F053, oggi traduzione nostra dallo spagnolo); confronto della copia ISPRA del D.Lgs. 152/2006 con la GU (F068). Decidere se aprirle in `APERTI.md`.
- **Marcatori**: dopo le correzioni 2, 3, 8 il capitolo ha nuovi marcatori A015, A016, A017, tutti ID esistenti e non risolti in `APERTI.md`.
- **Nessun artificio retorico grave** trovato: niente aggettivi come «enorme» o appelli all'emozione; gli unici casi sono il superlativo «più citata» (voce 12) e le formulazioni assolute della sintesi (voce 2). «oltre 30%» (F001) e «supera i 100 MW» (F062) riportano la formulazione della fonte e sono attribuiti: accettabili.
