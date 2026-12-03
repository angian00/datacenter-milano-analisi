# Capitolo 1. Che cos'è un data center: tipologie, componenti, terminologia

*Bozza del 3 dicembre 2026 (blocco C1.3). Scritta solo a partire dalle schede di fonte e da `report/capitolo_1/definizioni.md`; nessuna fonte originale è stata riaperta. Le citazioni tra virgolette vengono da estrazioni automatiche e vanno riscontrate sul documento (blocco C1.4).*

**Come leggere le etichette.** [D] è un dato riportato da una fonte; [S] una lettura, un calcolo o una definizione nostra; [O] la posizione di un attore, a cui è attribuita. I codici [F001]-[F073] rimandano a `fonti/registro.csv`. Quando un dato arriva dalla stampa, da un commento di studio legale o da un'indagine di settore lo diciamo nel testo. Il marcatore ⟦DA CONFERMARE: Axxx⟧ segnala che l'affermazione dipende da un punto aperto in `APERTI.md`.

## 1.1 Le domande del capitolo

Il capitolo fissa il vocabolario usato nel resto del libro. Le domande sono sei: come le norme definiscono un data center; quali tipologie esistono e se hanno soglie di dimensione; da quali parti è composto e quanto consuma ciascuna; che cosa misurano le diverse «potenze» che compaiono nei documenti; quali indicatori di prestazione sono previsti; come si classificano affidabilità e ridondanza.

In sintesi. Nelle fonti lette non esiste una definizione unica: quella europea generale è statistica, il regolamento europeo del 2024 classifica i centri per modello di gestione e non per dimensione, la legge lombarda è stata letta solo in riproduzioni parziali. Le etichette di mercato («hyperscale», «edge») non hanno soglie formali. Le quote di consumo per componente disponibili riguardano gli Stati Uniti; **per l'Italia e la Lombardia non ne abbiamo trovate**. Le fonti usano almeno sei grandezze di potenza diverse, non confrontabili tra loro: per questo il libro ne adotta due, la potenza IT e la potenza di prelievo, sempre etichettate.

## 1.2 Che cosa le norme chiamano «centro dati»

| Atto | Stato | Che cosa definisce | Soglia |
|---|---|---|---|
| Reg. di esecuzione (UE) 2022/132, All. A, p. 2.6.3.1.16 [F053] | vigente; ai fini delle statistiche sull'energia | una struttura o un gruppo di strutture per ospitare, collegare e gestire server e apparecchiature associate, incluse le «attività connesse» [D; traduzione nostra dal testo spagnolo] | nessuna [D] |
| Reg. delegato (UE) 2024/1364, artt. 1-2 [F008, letto su F073] | vigente | nessuna definizione generale; tre tipologie: centro dati aziendale, in coubicazione, in co-hosting [D] | 500 kW di potenza IT installata, solo per l'obbligo di comunicazione (art. 1) [D] |
| Dir. (UE) 2023/1791, art. 2 e art. 12 [F070] | vigente | non letto [F070] ⟦DA CONFERMARE: A016⟧ | non verificato |
| DL 21/2026, art. 8 [F055] | vigente | nessuna definizione propria; rinvio all'art. 2, nn. 1-3, del Reg. 2024/1364, cioè alle tre tipologie [D] ⟦DA CONFERMARE: A015⟧ | nessuna soglia in MW; 220 kV per la competenza (c. 8) [D] |
| L.R. Lombardia 11/2026, art. 1 [F054, F071] | vigente; testo ufficiale non letto | testo riportato da un sito tecnico: «il complesso costituito dalla struttura fisica e dall'infrastruttura tecnologica…», citazione troncata [D via fonte secondaria, F054]; rinvio al Reg. 2024/1364 (c. 3) ⟦DA CONFERMARE: A015⟧ | vedi §1.5 |
| Proposta di legge C. 1928, XIX legislatura [F072] | **non vigente** | «centri di elaborazione dati» come insieme di risorse umane, fisiche, architetturali, elettroniche e tecnologiche (parafrasi dell'estrazione) [D] | nessuna [D] |

Quattro osservazioni [S].

1. **L'unica definizione europea generale letta è statistica.** Serve a classificare i consumi di energia [F053] e include anche le «attività connesse»; non è stata scritta per autorizzare impianti.
2. **Il regolamento del 2024 classifica per gestione, non per dimensione.** Un centro dati *aziendale* è «gestito da un'azienda, il cui unico scopo è soddisfare e gestire le esigenze dell'azienda stessa»; *in coubicazione* è un centro in cui i clienti installano e gestiscono propri server, reti e apparecchiature di archiviazione; *in co-hosting* è un centro in cui il gestore fornisce come servizio sia le apparecchiature informatiche sia l'infrastruttura di sostegno [D, F008 su F073]. Il testo letto è quello italiano trasmesso al Consiglio, non la Gazzetta ufficiale dell'UE [F073].
3. **Il rinvio delle norme italiane non porta con sé la soglia di 500 kW.** La soglia sta nell'art. 1 del regolamento e riguarda la comunicazione dei dati; l'art. 8 del DL 21/2026 rinvia invece all'art. 2 [S, lettura combinata di F055 e F008, da confermare con un commento giuridico]. L'attribuzione dell'art. 8 al DL 21/2026 è confermata per ora solo da un commento legale non registrato ⟦DA CONFERMARE: A015⟧.
4. **Sulla legge lombarda le due fonti secondarie non concordano.** Il sito tecnico Certifico riporta un testo dell'art. 1 [F054]; il commento dello studio Osborne Clarke afferma che la legge «non riporta la definizione letterale» [O, F054]. Decide solo il Bollettino ufficiale (BURL n. 23 del 5 giugno 2026), che non abbiamo letto ⟦DA CONFERMARE: A015⟧.

La proposta C. 1928 [F072] è un esempio di definizione italiana più ampia, che comprende anche le risorse umane; non è una norma in vigore e lo stato del suo iter non è verificato.

## 1.3 Tipologie

Le fonti usano due classificazioni diverse, che conviene tenere separate.

**Per modello di gestione (giuridica).** Sono le tre tipologie del regolamento del 2024 descritte sopra [D, F008]. Sono le uniche che le norme italiane lette richiamano [D, F055; F054 via fonte secondaria].

**Per modello di mercato (descrittiva).** Uno studio esterno commissionato dall'organismo europeo dei regolatori delle comunicazioni elettroniche (BEREC), redatto da PwC e PSNC e classificato nel registro come fonte secondaria [F056], descrive queste categorie:

| Etichetta | Descrizione nella fonte | Cifra associata | Grandezza |
|---|---|---|---|
| Enterprise | solo etichetta, non definita | nessuna | — |
| Colocation | modello di servizio in cui un fornitore affitta spazio fisico, energia, raffreddamento e connettività | nessuna | — |
| Hyperscale | operatori con capacità IT molto elevata, automazione avanzata e presenza globale | «tens or even hundreds of megawatts of IT capacity» (ordine di grandezza, non soglia) | potenza IT dichiarata, definizione non data |
| Edge | centri più piccoli e distribuiti, vicini agli utenti | potenza massima richiesta non superiore a 2 MW | grandezza non dichiarata (IT o intero sito) |
| HPC, modulari, pubblici, telco, ibridi | descrizioni qualitative | nessuna | — |

Fonte: [D, F056]; lettura parziale (circa 100.000 caratteri su circa 647.000).

Le due cifre della tabella non si possono confrontare tra loro, perché la fonte non dichiara se si riferiscono alla stessa grandezza [S]. Nella parte letta lo studio non fissa soglie in MW, in numero di server o in metri quadrati per enterprise, colocation e hyperscale [D, F056]. Le parole «hyperscale» o «edge» nei documenti di progetto o di stampa vanno quindi lette come descrizioni, non come categorie con confini definiti [S].

## 1.4 Componenti e che cosa consumano

### Le parti di un data center

Le fonti lette descrivono i componenti in modo frammentario. Quello che segue è ciò che le schede permettono di dire; per il resto la descrizione è **non verificata**.

- **Apparecchiature IT.** Il regolamento europeo le identifica in reti, server e apparecchiature di archiviazione installati nella sala computer [D, F008 su F073]. Un rapporto statunitense del 2007 scompone il consumo di picco di un server tipico del 2006 (251 W): processore 31,9%, memoria 14,3%, perdite dell'alimentatore 15,1%, dischi 4,8% [D, F065]. È un dato vecchio e riferito agli Stati Uniti, utile solo per mostrare che anche dentro il server una parte dell'energia è persa nella conversione [S].
- **Infrastruttura.** Il rapporto LBNL del 2016 la definisce come le apparecchiature del data center non usate solo per il calcolo, e vi include raffreddamento, illuminazione, alimentazione e sicurezza [D, F064].
- **Continuità dell'alimentazione (UPS).** Il rapporto del 2007 la descrive come riserva a batteria («The UPS acts as a battery backup») [D, F065]. Funzionamento, rendimento e perdite tipiche: non verificati.
- **Gruppi elettrogeni.** Compaiono nelle fonti come componenti ridondanti [D via stampa specializzata, F061] e, in Lombardia, come criterio di competenza autorizzativa, misurati in potenza termica [D, F043]. Nessuna fonte letta ne descrive il funzionamento o le ore di esercizio.
- **Trasformatori.** Compaiono solo come colonna di una tabella del 2016 con base di calcolo ambigua [F064]: nessuna descrizione verificata.
- **Raffreddamento.** Secondo LBNL è la voce che domina il consumo dell'infrastruttura [D, F063]. L'unica tecnologia descritta da una scheda è il raffreddamento a liquido ad acqua calda di un centro di calcolo pubblico statunitense: acqua in ingresso fino a circa 24 °C, in uscita a circa 38 °C, calore dissipato con torri evaporative indirette, senza refrigerazione meccanica [D, F057]. La stessa pagina dichiara che con questa tecnica si possono raggiungere «60 kilowatts (kW) per rack or more» [D, F057]: è una capacità dichiarata per un singolo rack di un singolo sito, non un valore medio di mercato [S]. Il raffreddamento ad aria non è descritto in nessuna scheda: non verificato.

### Quanto consuma ciascuna parte

Le quote disponibili riguardano tutte gli Stati Uniti, oppure non indicano paese e anno.

| Quota | Valore | Denominatore | Paese, anno | Fonte |
|---|---|---|---|---|
| Infrastruttura (raffreddamento e distribuzione dell'energia) | 36% → 31% | consumo elettrico totale dei data center | USA, 2018 → 2024 | [D, F063] |
| Rete | 3,4% → 4,5% | idem | USA, 2018 → 2024 | [D, F063] |
| Server per l'intelligenza artificiale | 55% | idem | USA, 2030, scenario di riferimento | [proiezione, F063] |
| Infrastruttura di sito (alimentazione e raffreddamento insieme) | 50% | 61,4 miliardi di kWh | USA, 2006 | [D, F065] |
| Server (volume, fascia media, fascia alta) | 34% + 4% + 2% | idem | USA, 2006 | [D, F065] |
| Archiviazione; rete | 5%; 5% | idem | USA, 2006 | [D, F065] |
| Raffreddamento | circa 7% negli hyperscale efficienti; oltre 30% negli enterprise meno efficienti | consumo del data center (base non precisata) | paese e anno non indicati | [D, F001] |

Per dare un denominatore di sistema: nel 2024 i data center statunitensi hanno consumato 192 TWh, il 4,7% dell'elettricità degli Stati Uniti [D, F063].

Tre limiti. Primo, **mancano quote di consumo per componente riferite all'Italia o alla Lombardia**: nessuna fonte letta le fornisce, e il dato non si può trasferire dagli Stati Uniti senza ipotesi su clima, tecnologie e tipo di impianti [S]. Secondo, nelle fonti recenti non ci sono quote separate per UPS, trasformatori e gruppi elettrogeni [F063]. Terzo, la tabella del 2016 che separa UPS e raffreddamento per tipo di spazio [F064] ha una base di calcolo non chiara e non viene usata finché la pagina non è riletta.

## 1.5 Potenza ed energia: le grandezze

Nei documenti sui data center la parola «potenza» indica cose diverse. La tabella raccoglie quelle definite da una fonte primaria letta.

| Grandezza | Definizione nella fonte | A che cosa si applica |
|---|---|---|
| Domanda di potenza IT installata (kW) | «la somma della domanda di potenza nominale, espressa in kW» di reti, server e archiviazione installati nella sala computer (art. 2, p. 14) [D, F008 su F073] | apparecchiature IT; non è un consumo misurato e non comprende il raffreddamento |
| Carico nominale IT (kW) | carico massimo IT che l'infrastruttura elettrica e di controllo ambientale «è in grado di gestire» con la disponibilità di servizio desiderata (p. 15) [D, F008 su F073] | capacità dell'infrastruttura |
| Potenza disponibile (kW) | «la massima potenza prelevabile in un punto di prelievo senza che il cliente finale sia disalimentato» [D, F067] | punto di prelievo di un cliente finale |
| Potenza impegnata | quella contrattuale o, se non prevista, «il valore massimo della potenza prelevata nel mese» [D, F067] | idem |
| Potenza prelevata | «il valore medio della potenza prelevata nel quarto d'ora fisso in cui tale valore è massimo» [D, F067] | idem; è un picco di 15 minuti, non una media annua |
| Potenza di connessione (MW) | «Potenza dell'impianto per la quale è richiesto l'accesso alle infrastrutture della rete» [D, F069, versione 2013] | rete di trasmissione; non è un prelievo effettivo |
| Potenza termica nominale (MWt) | potere calorifico inferiore del combustibile per la portata massima dichiarata dal costruttore, «espressa in Watt termici» (D.Lgs. 152/2006, art. 268, c. 1, lett. hh) [D, F068] | singolo impianto di combustione, per esempio un gruppo elettrogeno |
| Energia (MWh, TWh) | energia totale del data center (EDC) ed energia IT (EIT), alla base del PUE [D, F008] | un periodo, di solito l'anno |

**Che cosa manca.** Nessuna fonte primaria letta definisce la *potenza totale della struttura* (IT più raffreddamento e perdite): compare solo in modo implicito nel rapporto tra energie del PUE [D, F008] ⟦DA CONFERMARE: A017⟧. Non abbiamo letto la definizione di «potenza richiesta» nelle regole di connessione (TICA) né la revisione vigente del Codice di rete Terna ⟦DA CONFERMARE: A017⟧. Lo studio BEREC usa «contracted grid capacity» senza definirla [D, F056].

**Grandezze senza definizione.** Terna scrive che «la potenza media standard associata ai Data Center supera i 100 MW, anche a causa del forte sviluppo» delle applicazioni di intelligenza artificiale, e che «l'elevato fabbisogno di potenza elettrica, assorbita in modo costante», richiede una connessione diretta in alta tensione [D, F062]. Il testo non dice se si tratti di potenza IT, di potenza richiesta in connessione o di potenza prelevata: la grandezza è **non dichiarata**, e la cifra non va confrontata né con le soglie in MWt né con la potenza IT [S].

**La convenzione del libro** [S, definizione nostra, coerente con la decisione A002]:

- **Potenza IT (P_IT, MW):** la domanda di potenza IT installata del Reg. 2024/1364 quando la fonte la usa; altrimenti «potenza IT dichiarata», con la definizione data dalla fonte o con la dicitura «non specificata».
- **Potenza di prelievo (P_rete, MW):** la potenza richiesta o assegnata in connessione al punto di prelievo [F069; F067 per disponibile e impegnata]. È un limite superiore al prelievo, non un consumo.
- **Energia (MWh/anno)** e **potenza media** (energia annua divisa per 8.760 ore), sempre separate dalle due precedenti.
- **MWt:** solo per i gruppi elettrogeni e per le soglie ambientali; mai sommati o confrontati con MW elettrici. Il passaggio da MWt a MW elettrici richiede il rendimento dei gruppi, che nessuna fonte letta fornisce.
- Ogni cifra porta l'etichetta della grandezza; se la fonte non la dichiara, scriviamo «grandezza non dichiarata».

**Dalla potenza all'energia.** Il fattore di utilizzo è il rapporto tra energia consumata in un anno e potenza di riferimento moltiplicata per 8.760 ore [S]. Nessuna fonte letta lo misura. Il rapporto statunitense LBNL del 2024, per convertire le sue proiezioni in TWh in GW, lo **assume** pari al 50% («Assuming an average capacity utilization rate of 50%») [D sulla frase, F019]: è un'ipotesi della fonte, non una misura, e riguarda gli Stati Uniti.

**Le soglie lombarde.** Sulle soglie della L.R. 11/2026 abbiamo solo due commenti di studi legali, che non concordano sulla grandezza ⟦DA CONFERMARE: A015⟧:

| Soglia riportata | Effetto riportato | Grandezza secondo Osborne Clarke [O, F054] | Grandezza secondo un'altra newsletter legale [O, F071] |
|---|---|---|---|
| oltre 5 MW | insediamento produttivo | potenza termica dei gruppi elettrogeni | «potenza di connessione» (MW elettrici o termici non detto) |
| oltre 10 MW | rilevanza sovracomunale | idem | idem |
| oltre 50 MW | ruolo diretto della Regione | idem | idem |
| 50-300 MW | autorizzazione integrata ambientale regionale | idem | non riportata |

Le due grandezze non sono equivalenti né convertibili con le fonti lette [S]. Un dato primario c'è per una sola soglia: la pagina della Regione assegna alla competenza regionale i centri dati con gruppi elettrogeni di potenza termica nominale totale «pari o superiore a 50 MW e inferiore a 300 MWt», in base al Codice dell'ambiente [D, F043]. Ipotesi nostra, non verificata: l'intervallo 50-300 dei commenti potrebbe venire da questa soglia ambientale e non dall'articolo urbanistico della legge [S] ⟦DA CONFERMARE: A015⟧. Fino alla lettura del BURL, nel libro le soglie 5, 10 e 50 MW restano «riportate da commenti», con la grandezza indicata come incerta.

## 1.6 Indicatori di prestazione

Il Reg. 2024/1364 elenca nell'Allegato III gli indicatori che i centri sopra i 500 kW di potenza IT devono comunicare [D, F008]:

| Indicatore | Formula | Che cosa misura |
|---|---|---|
| PUE | EDC / EIT | energia totale del centro rispetto all'energia delle apparecchiature IT |
| WUE | WIN / EIT | acqua in ingresso per unità di energia IT |
| FRE | EREUSE / EDC | quota di energia recuperata come calore riutilizzato |
| REF | ERES-TOT / EDC | quota di energia rinnovabile |

Fonte: [D, F008]. Il regolamento chiede anche dati su capacità IT e traffico [D, F008]. La banca dati europea pubblica valori aggregati per Stato; i dati dei singoli centri restano riservati (art. 5) [D, F008]. Il PUE è oggetto anche della norma ISO/IEC 30134-2, seconda edizione, gennaio 2026 [D, F060]; abbiamo letto solo la pagina di catalogo, quindi la formula della norma e il periodo di misura non sono verificati [F060].

Dalla formula del PUE segue che la quota di energia non IT sul totale è pari a 1 − 1/PUE [S]. Con i PUE medi statunitensi di 1,55 (2018) e 1,45 (2024) [D, F063] si ottengono circa 35% e 31% [S], valori vicini alle quote dell'infrastruttura riportate dalla stessa fonte (36% e 31%) [D, F063]. Il rapporto statunitense del 2007 osservava, su 24 siti di riferimento, che «only about half the power entering the data center is used by the IT equipment» [D, F065], cioè un PUE intorno a 2 [S, 1/0,5].

Un'indagine di settore su rispondenti volontari, con valori autodichiarati, riporta un PUE medio mondiale ponderato di 1,54 nel 2025 (681 risposte), stabile da sei anni, e un 15% di rispondenti con PUE pari o inferiore a 1,3 [D via indagine di settore, F005]. Non abbiamo un PUE medio misurato per l'Italia.

Il PUE non dice quanto consuma un centro in assoluto, né quale lavoro di calcolo svolge [S].

## 1.7 Affidabilità e ridondanza

La classificazione più citata è quella in quattro livelli («Tier») dell'Uptime Institute. Non abbiamo letto la fonte primaria: la descrizione viene da un articolo di stampa specializzata [F061].

| Livello | Descrizione riportata [D via stampa, F061] |
|---|---|
| Tier I | capacità di base, senza ridondanza; la manutenzione richiede di spegnere parte dell'infrastruttura |
| Tier II | componenti ridondanti (generatore, UPS, raffreddamento) su un unico percorso di distribuzione |
| Tier III | componenti e percorsi ridondanti; la manutenzione non richiede di spegnere l'IT, ma il progetto «may inherently contain single points of failure» |
| Tier IV | sistemi ridondanti isolati e più percorsi attivi; interruzioni annue «measured in minutes» |

Secondo lo stesso articolo, i requisiti si soddisfano solo con componenti installati stabilmente nel sito: l'alimentazione dalla rete non conta come ridondanza [D via stampa, F061]. È uno dei motivi per cui i grandi centri prevedono gruppi elettrogeni propri [S]. Le percentuali di disponibilità associate a ciascun livello non sono nella fonte letta. Le norme europee EN 50600 e ISO/IEC TS 22237 non sono state lette: il loro rapporto con i Tier non è verificato.

## 1.8 Che cosa non è stato possibile verificare

- **Testi ufficiali.** La L.R. Lombardia 11/2026 sul BURL: definizione dell'art. 1 e grandezza delle soglie dell'art. 5 ⟦DA CONFERMARE: A015⟧. L'art. 8 del DL 21/2026 non è stato riletto sulla Gazzetta Ufficiale ⟦DA CONFERMARE: A015⟧. Il Reg. 2024/1364 è stato letto sul testo trasmesso al Consiglio, non sulla Gazzetta dell'UE [F073].
- **Direttiva (UE) 2023/1791.** Abbiamo letto solo i considerando: la definizione di centro di dati (art. 2) e l'art. 12 non sono verificati, come le linee guida JRC del Codice di condotta europeo [F058] ⟦DA CONFERMARE: A016⟧.
- **Definizioni di potenza.** Mancano la potenza totale della struttura, la «potenza richiesta» nel TICA e la revisione vigente del Codice di rete (letta la versione 2013) ⟦DA CONFERMARE: A017⟧. La «potenza media standard» di Terna resta non definita [F062].
- **Componenti.** Funzionamento di UPS, trasformatori, gruppi elettrogeni e raffreddamento ad aria: nessuna fonte letta li descrive.
- **Quote di consumo.** Nessuna quota per componente riferita all'Italia o alla Lombardia; nessuna quota recente per UPS, trasformatori e gruppi elettrogeni. Nessun PUE né fattore di utilizzo misurato in Italia.
- **Soglie di tipologia.** Nessuna soglia formale per enterprise, colocation e hyperscale nelle parti lette; lo studio BEREC è stato letto per circa un sesto [F056].
- **Norme tecniche.** ISO/IEC 30134 (testo), EN 50600, ISO/IEC TS 22237 e la fonte primaria Uptime sui Tier: non lette.
- **Letture parziali** dichiarate nelle schede: F053, F056, F062, F063, F064, F065, F067, F069, F070.
