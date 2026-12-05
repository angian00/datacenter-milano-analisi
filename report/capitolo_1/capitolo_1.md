# Capitolo 1. Che cos'è un data center: tipologie, componenti, terminologia

*Bozza del 3 dicembre 2026 (blocco C1.3), corretta il 4 dicembre 2026 secondo `controllo_cifre.md` e `revisione.md` (blocchi C1.4-C1.5). Scritta solo a partire dalle schede di fonte e da `report/capitolo_1/definizioni.md`; nessuna fonte originale è stata riaperta.[^c1-citazioni] ⟦DA CONFERMARE: A018⟧*

**Come leggere le etichette.** [D] è un dato verificato su una fonte primaria (ente pubblico, atto, gestore, laboratorio pubblico). Quando il dato arriva da una fonte non primaria lo diciamo nell'etichetta: [D via stampa], [D via fonte secondaria] (commenti di studi legali, siti tecnici, studi commissionati), [D via indagine di settore]. Una proiezione o un'ipotesi della fonte è etichettata [D, proiezione della fonte] o [D sulla frase]. [S] è una lettura, un calcolo o una definizione nostra; [O] la posizione di un attore, a cui è attribuita. I codici [F001]-[F073] rimandano a `fonti/registro.csv`. Il marcatore ⟦DA CONFERMARE: Axxx⟧ segnala che l'affermazione dipende da un punto aperto in `APERTI.md`.

## 1.1 Le domande del capitolo

Il capitolo fissa il vocabolario usato nel resto del libro. Le domande sono sei: come le norme definiscono un data center; quali tipologie esistono e se hanno soglie di dimensione; da quali parti è composto e quanto consuma ciascuna; che cosa misurano le diverse «potenze» che compaiono nei documenti; quali indicatori di prestazione sono previsti; come si classificano affidabilità e ridondanza.

In sintesi. Nelle fonti lette non esiste una definizione unica: l'unica definizione europea generale che abbiamo letto è statistica,[^c1-dir2023-sintesi] il regolamento europeo del 2024 classifica i centri per modello di gestione e non per dimensione.[^c1-lr-sintesi] Nelle fonti lette le etichette di mercato («hyperscale», «edge») non hanno soglie formali. ⟦DA CONFERMARE: A016⟧ Le quote di consumo per componente disponibili riguardano gli Stati Uniti; **per l'Italia e la Lombardia non ne abbiamo trovate**. Le fonti primarie lette definiscono sette grandezze di potenza diverse (§1.5), più altre usate senza definizione; misurano cose diverse e non si possono sostituire l'una all'altra. Per questo il libro ne adotta due, la potenza IT e la potenza di prelievo, sempre etichettate.

## 1.2 Che cosa le norme chiamano «centro dati»

| Atto | Stato | Che cosa definisce | Soglia |
|---|---|---|---|
| Reg. di esecuzione (UE) 2022/132, All. A, p. 2.6.3.1.16 [F053] | pubblicato il 28/1/2022[^c1-reg2022-vigenza]; ai fini delle statistiche sull'energia | una struttura o un gruppo di strutture per ospitare, collegare e gestire server e apparecchiature associate, incluse le «attività connesse» [D][^c1-reg2022-traduzione] | nessuna [D] |
| Reg. delegato (UE) 2024/1364, artt. 1-2 [F008, letto su F073] | vigente | nessuna definizione generale; tre tipologie: centro dati aziendale, in coubicazione, in co-hosting [D] | 500 kW di potenza IT installata, solo per l'obbligo di comunicazione (art. 1) [D] |
| Dir. (UE) 2023/1791, art. 2 e art. 12 [F070] | pubblicata nella GUUE il 20/9/2023[^c1-dir2023-vigore] | —[^c1-dir2023-tabella] ⟦DA CONFERMARE: A016⟧ | — |
| DL 21/2026, art. 8 [F055] | vigente | nessuna definizione propria; rinvio all'art. 2, nn. 1-3, del Reg. 2024/1364, cioè alle tre tipologie [D] ⟦DA CONFERMARE: A015⟧ | nessuna soglia in MW; per le connessioni oltre 220 kV l'autorità competente è la regione (c. 8) [D] |
| L.R. Lombardia 11/2026, art. 1 [F054, F071] | vigente[^c1-lr-testo] | testo riportato da un sito tecnico: «il complesso costituito dalla struttura fisica e dall'infrastruttura tecnologica…» [D via fonte secondaria, F054][^c1-lr-troncata]; rinvio al Reg. 2024/1364 (c. 3) ⟦DA CONFERMARE: A015⟧ | vedi §1.5 |
| Proposta di legge C. 1928, XIX legislatura [F072] | **non vigente**[^c1-c1928-iter] | «centri di elaborazione dati» come insieme di risorse umane, fisiche, architetturali, elettroniche e tecnologiche [D, parafrasi][^c1-c1928-parafrasi] | nessuna nel testo letto [D] |

Quattro osservazioni [S].

1. **L'unica definizione europea generale letta è statistica.** Serve a classificare i consumi di energia [F053] e include anche le «attività connesse»; non è stata scritta per autorizzare impianti.
2. **Il regolamento del 2024 classifica per gestione, non per dimensione.** Un centro dati *aziendale* è «gestito da un'azienda, il cui unico scopo è soddisfare e gestire le esigenze dell'azienda stessa»; *in coubicazione* è un centro in cui i clienti installano e gestiscono propri server, reti e apparecchiature di archiviazione; *in co-hosting* è un centro in cui il gestore fornisce come servizio sia le apparecchiature informatiche sia l'infrastruttura di sostegno [D, F008 su F073].[^c1-reg2024-testo]
3. **Il rinvio del DL 21/2026 non porta con sé la soglia di 500 kW.** La soglia sta nell'art. 1 del regolamento e riguarda la comunicazione dei dati; l'art. 8 del DL 21/2026 rinvia invece all'art. 2 [S, lettura combinata di F055 e F008].[^c1-dl-lettura] ⟦DA CONFERMARE: A015⟧[^c1-lr-rinvio]
4. **Sulla definizione della legge lombarda le due fonti secondarie che ne parlano non concordano.** Il sito tecnico Certifico riporta un testo dell'art. 1 [F054]; il commento dello studio Osborne Clarke afferma che la legge «non riporta la definizione letterale» [O, F054]. Decide solo il Bollettino ufficiale (BURL n. 23 del 5 giugno 2026).[^c1-burl] ⟦DA CONFERMARE: A015⟧

La proposta C. 1928 [F072] è un esempio di definizione italiana più ampia di quelle europee lette, perché comprende anche le risorse umane [S]; non è una norma in vigore.[^c1-c1928-iter-bis]

## 1.3 Tipologie

Le fonti usano due classificazioni diverse, che conviene tenere separate.

**Per modello di gestione (giuridica).** Sono le tre tipologie del regolamento del 2024 descritte sopra [D, F008]. Il DL 21/2026 richiama solo queste tre tipologie [D, F055] ⟦DA CONFERMARE: A015⟧. La legge lombarda rinvia alle definizioni del regolamento [D via fonte secondaria, F054].[^c1-lr-punti]

**Per modello di mercato (descrittiva).** Uno studio esterno commissionato dall'organismo europeo dei regolatori delle comunicazioni elettroniche (BEREC), redatto da PwC e PSNC [F056],[^c1-berec-tipo] descrive queste categorie:

| Etichetta | Descrizione nella fonte | Cifra associata | Grandezza |
|---|---|---|---|
| Enterprise | solo etichetta, non definita | nessuna | — |
| Colocation | modello di servizio in cui un fornitore affitta spazio fisico, energia, raffreddamento e connettività | nessuna | — |
| Hyperscale | operatori con capacità IT molto elevata, automazione avanzata e presenza globale | «tens or even hundreds of megawatts of IT capacity» (decine o anche centinaia di MW di capacità IT; traduzione nostra)[^c1-hyperscale-ordine] | potenza IT dichiarata[^c1-hyperscale-def] |
| Edge | centri più piccoli e distribuiti, vicini agli utenti | potenza massima richiesta non superiore a 2 MW | grandezza non dichiarata (IT o intero sito) |
| HPC (calcolo ad alte prestazioni), modulari, pubblici, telco (degli operatori di telecomunicazioni), ibridi | descrizioni qualitative | nessuna | — |

Fonte: [D via fonte secondaria, F056].[^c1-berec-parziale]

Le due cifre della tabella non si possono confrontare tra loro, perché la fonte non dichiara se si riferiscono alla stessa grandezza [S]. Nella parte letta lo studio non fissa soglie in MW, in numero di server o in metri quadrati per enterprise, colocation e hyperscale [D via fonte secondaria, F056]. Le parole «hyperscale» o «edge» nei documenti di progetto o di stampa vanno quindi lette come descrizioni, non come categorie con confini definiti [S].

## 1.4 Componenti e che cosa consumano

### Le parti di un data center

Le fonti lette descrivono i componenti in modo frammentario. Quello che segue è ciò che le schede permettono di dire.[^c1-componenti]

- **Apparecchiature IT.** Il regolamento europeo le identifica in reti, server e apparecchiature di archiviazione installati nella sala computer [D, F008 su F073]. Un rapporto statunitense del 2007 scompone il consumo di picco di un server tipico del 2006 (251 W): processore 31,9%, memoria 14,3%, perdite dell'alimentatore 15,1%, dischi 4,8% [D, F065]. Il dato mostra che anche dentro il server una parte dell'energia è persa nella conversione [S].[^c1-server2006]
- **Infrastruttura.** Il rapporto LBNL del 2016 la definisce come le apparecchiature del data center non usate solo per il calcolo, e vi include raffreddamento, illuminazione, alimentazione e sicurezza [D, F064].
- **Continuità dell'alimentazione (UPS).** Il rapporto del 2007 la descrive come riserva a batteria («The UPS acts as a battery backup») [D, F065].[^c1-ups]
- **Gruppi elettrogeni.** Compaiono nelle fonti come componenti ridondanti [D via stampa, F061] e, in Lombardia, come criterio di competenza autorizzativa, misurati in potenza termica [D, F043].[^c1-gruppi]
- **Trasformatori.** Compaiono solo come colonna di una tabella del 2016 [F064].[^c1-trasformatori]
- **Raffreddamento.** Secondo LBNL è la voce che domina il consumo dell'infrastruttura [D, F063]. L'unica tecnologia descritta da una scheda è il raffreddamento a liquido ad acqua calda di un centro di calcolo pubblico statunitense: acqua in ingresso fino a circa 24 °C, in uscita a circa 38 °C, calore dissipato con torri evaporative indirette, senza refrigerazione meccanica [D, F057]. La stessa pagina dichiara che con questa tecnica si possono raggiungere «60 kilowatts (kW) per rack or more» (60 kW o più per rack, cioè per armadio di server) [D, F057].[^c1-rack60][^c1-aria]

La Figura 1.1 riunisce in uno schema le parti elencate e i confini delle due energie usate nel PUE (§1.6): quella dell'intero centro (EDC) e quella delle apparecchiature IT (EIT) [S].[^c1-fig11]

![Figura 1.1. Componenti di un data center e confini delle energie EDC ed EIT usate nel PUE; schema qualitativo senza valori, [S] costruito su F008, F057, F061, F064, F065.](../grafici/cap1_componenti.png)

### Quanto consuma ciascuna parte

Le quote disponibili riguardano tutte gli Stati Uniti, oppure non indicano paese e anno. Le fonti non definiscono «infrastruttura» allo stesso modo:[^c1-infrastruttura] le righe del 2006 e quelle del 2018-2024 non vanno lette come una serie storica [S].

| Quota | Valore | Denominatore | Paese, anno | Fonte |
|---|---|---|---|---|
| Infrastruttura (raffreddamento e distribuzione dell'energia) | 36% → 31% | consumo elettrico totale dei data center | USA, 2018 → 2024 | [D, F063] |
| Rete | 3,4% → 4,5% | idem | USA, 2018 → 2024 | [D, F063] |
| Server per l'intelligenza artificiale | 55% | idem | USA, 2030, scenario di riferimento | [D, proiezione della fonte, F063] |
| Infrastruttura di sito (alimentazione e raffreddamento insieme) | 50% | 61,4 miliardi di kWh | USA, 2006 | [D, F065] |
| Server (volume, fascia media, fascia alta) | 34% + 4% + 2% | idem | USA, 2006 | [S, quote calcolate sui valori della Fig. 2-1 di F065] |
| Archiviazione; rete | 5%; 5% | idem | USA, 2006 | [S, quote calcolate sui valori della Fig. 2-1 di F065] |
| Raffreddamento | circa 7% negli hyperscale efficienti; oltre 30% negli enterprise meno efficienti | consumo del data center[^c1-base-f001] | paese e anno non indicati | [D, F001] |

Per dare un denominatore di sistema: nel 2024 i data center statunitensi hanno consumato 192 TWh, il 4,7% dell'elettricità degli Stati Uniti [D, F063].

La Figura 1.2 mostra le sole quote del 2006, che hanno un'unica fonte e un unico denominatore.[^c1-fig12]

![Figura 1.2. Consumo elettrico dei data center degli Stati Uniti nel 2006 per componente, percentuale su 61,4 miliardi di kWh; infrastruttura [D], altre quote [S], fonte F065.](../grafici/cap1_quote2006.png)

Tre limiti. Primo, **mancano quote di consumo per componente riferite all'Italia o alla Lombardia**: nessuna fonte letta le fornisce, e il dato non si può trasferire dagli Stati Uniti senza ipotesi su clima, tecnologie e tipo di impianti [S]. Secondo, l'unica fonte recente letta sulle quote (LBNL 2025) non dà quote separate per UPS, trasformatori e gruppi elettrogeni [F063]. Terzo, la tabella del 2016 che separa UPS e raffreddamento per tipo di spazio [F064] ha una base di calcolo non chiara e non viene usata finché la pagina non è riletta.

## 1.5 Potenza ed energia: le grandezze

Nei documenti sui data center la parola «potenza» indica cose diverse. La tabella raccoglie quelle definite da una fonte primaria letta.

| Grandezza | Definizione nella fonte | A che cosa si applica (nostra lettura [S]) |
|---|---|---|
| Domanda di potenza IT installata (kW) | «la somma della domanda di potenza nominale, espressa in kW» di reti, server e apparecchiature di archiviazione «installati nella superficie coperta della sala computer del centro dati» (art. 2, p. 14) [D, F008 su F073] | apparecchiature IT; non è un consumo misurato e non comprende il raffreddamento |
| Carico nominale IT (kW) | carico massimo di reti, server e apparecchiature di archiviazione installati nella sala computer che l'infrastruttura di distribuzione dell'energia e di controllo ambientale «è in grado di gestire» con la disponibilità di servizio desiderata (p. 15) [D, F008 su F073] | capacità dell'infrastruttura |
| Potenza disponibile (kW) | «la massima potenza prelevabile in un punto di prelievo senza che il cliente finale sia disalimentato» [D, F067] | punto di prelievo di un cliente finale delle reti di distribuzione |
| Potenza impegnata | se consentito, la potenza contrattualmente impegnata; altrimenti «il valore massimo della potenza prelevata nel mese» [D, F067] | idem |
| Potenza prelevata | «il valore medio della potenza prelevata nel quarto d'ora fisso in cui tale valore è massimo» [D, F067] | idem; è un picco di 15 minuti, non una media annua (la delibera prevede in alternativa il 70% della potenza massima istantanea) |
| Potenza di connessione (MW) | «Potenza dell'impianto per la quale è richiesto l'accesso alle infrastrutture della rete» [D, F069][^c1-codice2013] ⟦DA CONFERMARE: A017⟧ | rete di trasmissione; non è un prelievo effettivo |
| Potenza termica nominale (MWt) | potere calorifico inferiore del combustibile per la portata massima dichiarata dal costruttore, «espressa in Watt termici o suoi multipli» (D.Lgs. 152/2006, art. 268, c. 1, lett. hh) [D, F068] | singolo impianto di combustione, per esempio un gruppo elettrogeno |
| Energia (MWh, TWh) | energia totale del data center (EDC) ed energia IT (EIT), alla base del PUE, l'indicatore di efficienza spiegato nel §1.6 [D, F008] | un periodo, di solito l'anno |

La Figura 1.3 colloca le grandezze di potenza dalla rete alla sala computer; la posizione di ciascuna è una nostra lettura [S].[^c1-fig13] ⟦DA CONFERMARE: A017⟧

![Figura 1.3. Dove si applicano le grandezze di potenza, dalla rete alla sala computer; schema senza valori di scala, definizioni [D], collocazione [S], fonti F008, F062, F067, F068, F069.](../grafici/cap1_potenze.png)

**Che cosa manca.** Nessuna fonte primaria letta definisce la *potenza totale della struttura* (IT più raffreddamento e perdite): il regolamento definisce solo l'energia totale del centro, usata nel PUE [D, F008]; l'equivalente in potenza non è definito [S] ⟦DA CONFERMARE: A017⟧. Non abbiamo letto la definizione di «potenza richiesta» nelle regole di connessione di ARERA (Testo integrato delle connessioni attive, TICA) né la revisione vigente del Codice di rete Terna ⟦DA CONFERMARE: A017⟧. Lo studio BEREC usa «contracted grid capacity» (capacità di rete contrattualizzata) senza definirla [D via fonte secondaria, F056].

**Grandezze senza definizione.** Terna scrive che «la potenza media standard associata ai Data Center supera i 100 MW, anche a causa del forte sviluppo» delle applicazioni di intelligenza artificiale, e che «l'elevato fabbisogno di potenza elettrica, assorbita in modo costante», richiede una connessione diretta in alta tensione [D, F062, p. 48]. Il testo non dice se si tratti di potenza IT, di potenza richiesta in connessione o di potenza prelevata: la grandezza è **non dichiarata**, e la cifra non va confrontata né con le soglie in MWt né con la potenza IT [S].

**La convenzione del libro** [S, definizione nostra, coerente con la decisione A002]:

- **Potenza IT (P_IT, MW):** la domanda di potenza IT installata del Reg. 2024/1364 quando la fonte la usa; altrimenti «potenza IT dichiarata», con la definizione data dalla fonte o con la dicitura «non specificata».
- **Potenza di prelievo (P_rete, MW):** la potenza per cui il data center chiede l'accesso alla rete (potenza di connessione) [F069].[^c1-codice2013-bis] ⟦DA CONFERMARE: A017⟧ Se la fonte riporta invece la potenza disponibile o impegnata [F067], la indichiamo con il suo nome e non la sommiamo né la confrontiamo con la potenza di connessione.[^c1-arera-estensione] La P_rete è un tetto, non un consumo: il prelievo effettivo può essere più basso [S]. Da non confondere con la «potenza prelevata» di ARERA, che è il picco di un quarto d'ora.
- **Energia (MWh/anno)** e **potenza media** (energia annua divisa per 8.760 ore), sempre separate dalle due precedenti.
- **MWt:** solo per i gruppi elettrogeni e per le soglie ambientali; mai sommati o confrontati con MW elettrici. Il passaggio da MWt a MW elettrici richiede il rendimento dei gruppi.[^c1-rendimento]
- Ogni cifra porta l'etichetta della grandezza; se la fonte non la dichiara, scriviamo «grandezza non dichiarata».

**Dalla potenza all'energia.** Il fattore di utilizzo è il rapporto tra energia consumata in un anno e una potenza di riferimento moltiplicata per 8.760 ore [S]; il valore cambia a seconda che la potenza di riferimento sia la potenza IT o la potenza di prelievo, e va sempre detto quale si usa.[^c1-utilizzo-misura] Il rapporto statunitense LBNL del 2024, per convertire le sue proiezioni in TWh in GW, lo **assume** pari al 50% («Assuming an average capacity utilization rate of 50%» (ipotizzando un utilizzo medio della capacità del 50%)) [D sulla frase, F019, p. 7].[^c1-utilizzo-50]

**Le soglie lombarde.** Sulle soglie della L.R. 11/2026 abbiamo solo due commenti di studi legali, che non concordano sulla grandezza ⟦DA CONFERMARE: A015⟧:

| Soglia riportata | Effetto riportato | Grandezza secondo Osborne Clarke [O, F054] | Grandezza secondo un'altra newsletter legale [O, F071] |
|---|---|---|---|
| oltre 5 MW | insediamento produttivo | potenza termica dei gruppi elettrogeni | «potenza di connessione»[^c1-f071-mw] |
| oltre 10 MW | rilevanza sovracomunale | idem | idem |
| oltre 50 MW | ruolo diretto della Regione | idem | idem |
| 50-300 MW | autorizzazione integrata ambientale regionale | idem | non riportata |

La copia non ufficiale della legge riferisce la soglia di 10 MW alla potenza di connessione (art. 5, c. 7) [D, F173] ⟦DA CONFERMARE: A015⟧.[^c1-lr11-copia]

Le due grandezze non sono equivalenti né convertibili con le fonti lette [S]. Nessuna soglia è stata letta sul BURL. Una fonte primaria esiste per un intervallo simile, ma in un'altra norma: la pagina della Regione assegna alla competenza regionale i centri dati con gruppi elettrogeni di potenza termica nominale totale compresa tra 50 (incluso) e 300 MWt (escluso), in base al Codice dell'ambiente (D.Lgs. 152/2006, All. VIII, Parte II, cat. 1.1) [D, F043].[^c1-f043-mwt] Lo stesso commento Osborne Clarke collega l'intervallo 50-300 all'autorizzazione integrata ambientale regionale prevista dal Codice dell'ambiente (art. 7, c. 4-ter, D.Lgs. 152/2006) [O, F054]. È quindi probabile che i 50-300 MW vengano da questa norma ambientale e non dall'articolo urbanistico della legge [S].[^c1-50-300] ⟦DA CONFERMARE: A015⟧ Fino alla lettura del BURL, nel libro le soglie 5 e 50 MW restano «riportate da commenti», con la grandezza indicata come incerta; la soglia di 10 MW è letta sulla copia non ufficiale.

## 1.6 Indicatori di prestazione

Il Reg. 2024/1364 elenca nell'Allegato III gli indicatori che i centri con almeno 500 kW di potenza IT installata devono comunicare [D, F008]:

| Indicatore | Formula | Che cosa misura |
|---|---|---|
| PUE (efficacia nell'uso dell'energia) | EDC / EIT | energia totale del centro rispetto all'energia delle apparecchiature IT |
| WUE (efficacia nell'uso dell'acqua) | WIN / EIT | acqua in ingresso per unità di energia IT |
| FRE (fattore di riutilizzo dell'energia) | EREUSE / EDC | quota di energia recuperata come calore riutilizzato |
| REF (fattore di energia rinnovabile) | ERES-TOT / EDC | quota di energia rinnovabile |

Fonte: [D, F008]. Il regolamento chiede anche dati su capacità IT e traffico [D, F008]. La banca dati europea pubblica valori aggregati per Stato; i dati dei singoli centri restano riservati (art. 5) [D, F008]. Il PUE è oggetto anche della norma ISO/IEC 30134-2, seconda edizione, gennaio 2026 [D, F060].[^c1-iso30134]

Dalla formula del PUE segue che la quota di energia non IT sul totale è pari a 1 − 1/PUE [S]. Con i PUE medi statunitensi di 1,55 (2018) e 1,45 (2024) [D, F063] si ottengono circa 35% e 31% [S], valori vicini alle quote dell'infrastruttura riportate dalla stessa fonte (36% e 31%) [D, F063]. Il rapporto statunitense del 2007 osservava, su 24 siti di riferimento, che «only about half the power entering the data center is used by the IT equipment» (solo circa metà della potenza in ingresso è usata dalle apparecchiature IT) [D, F065], cioè, se lo stesso rapporto valesse per l'energia consumata in un anno, un PUE intorno a 2 [S, 1/0,5].

Un'indagine di settore[^c1-indagine] riporta un PUE medio mondiale ponderato di 1,54 nel 2025 (681 risposte), stabile da sei anni, e un 15% di rispondenti con PUE pari o inferiore a 1,3 [D via indagine di settore, F005]. Non abbiamo un PUE medio misurato per l'Italia.

Il PUE non dice quanto consuma un centro in assoluto, né quale lavoro di calcolo svolge [S].

## 1.7 Affidabilità e ridondanza

Una classificazione dell'affidabilità usata nel settore è quella in quattro livelli («Tier») dell'Uptime Institute, un'organizzazione privata che rilascia certificazioni su richiesta dei gestori [D via stampa, F061].[^c1-uptime-fonte]

| Livello | Descrizione riportata [D via stampa, F061] |
|---|---|
| Tier I | capacità di base, senza ridondanza; la manutenzione richiede di spegnere parte dell'infrastruttura |
| Tier II | componenti ridondanti (generatore, UPS, raffreddamento) su un unico percorso di distribuzione |
| Tier III | componenti e percorsi ridondanti; la manutenzione non richiede di spegnere l'IT, ma il progetto «may inherently contain single points of failure» (può contenere per sua natura punti singoli di guasto) |
| Tier IV | sistemi ridondanti isolati e più percorsi attivi; interruzioni annue «measured in minutes» (misurate in minuti) |

Secondo lo stesso articolo, i requisiti si soddisfano solo con componenti installati stabilmente nel sito: l'alimentazione dalla rete non conta come ridondanza [D via stampa, F061]. Ne segue che, per ottenere un livello Tier, la riserva di energia deve essere prodotta nel sito, per esempio con gruppi elettrogeni [S]. Diversi progetti lombardi in valutazione ambientale prevedono gruppi elettrogeni di emergenza [F026-F029].[^c1-progetti-lombardi][^c1-tier-limiti]

## 1.8 Che cosa non è stato possibile verificare

- **Citazioni.** Le citazioni tra virgolette non sono state confrontate con i documenti originali ⟦DA CONFERMARE: A018⟧.
- **Testi ufficiali.** La L.R. Lombardia 11/2026 sul BURL: definizione dell'art. 1 e grandezza delle soglie (art. 5 secondo F071) ⟦DA CONFERMARE: A015⟧. L'art. 8 del DL 21/2026 non è stato riletto sulla Gazzetta Ufficiale ⟦DA CONFERMARE: A015⟧. Il Reg. 2024/1364 è stato letto sul testo trasmesso al Consiglio, non sulla Gazzetta dell'UE [F073].
- **Direttiva (UE) 2023/1791.** Abbiamo letto solo i considerando: la definizione di centro di dati (art. 2) e l'art. 12 non sono verificati, come le linee guida JRC del Codice di condotta europeo [F058] ⟦DA CONFERMARE: A016⟧.
- **Definizioni di potenza.** Mancano la potenza totale della struttura, la «potenza richiesta» nel TICA e la revisione vigente del Codice di rete (letta la versione 2013) ⟦DA CONFERMARE: A017⟧. La «potenza media standard» di Terna resta non definita [F062].
- **Componenti.** Funzionamento di UPS, trasformatori, gruppi elettrogeni e raffreddamento ad aria: nessuna fonte letta li descrive.
- **Quote di consumo.** Nessuna quota per componente riferita all'Italia o alla Lombardia; nessuna quota recente per UPS, trasformatori e gruppi elettrogeni. Nessun PUE né fattore di utilizzo misurato in Italia.
- **Soglie di tipologia.** Nessuna soglia formale per enterprise, colocation e hyperscale nelle parti lette; lo studio BEREC è stato letto per circa un sesto [F056].
- **Norme tecniche.** ISO/IEC 30134 (testo), EN 50600, ISO/IEC TS 22237 e la fonte primaria Uptime sui Tier: non lette.
- **Letture parziali** dichiarate nelle schede o nel registro: F019, F053, F054, F055, F056, F060, F062, F063, F064, F065, F067, F069, F070, F072, F073.

[^c1-citazioni]: Le citazioni tra virgolette vengono da estrazioni automatiche e non sono ancora state riscontrate sul documento: i due tentativi di riscontro non hanno avuto accesso web.
[^c1-dir2023-sintesi]: La definizione della direttiva (UE) 2023/1791 non l'abbiamo letta [F070].
[^c1-lr-sintesi]: La legge lombarda (L.R. 11/2026) è stata letta solo in riproduzioni parziali [F054, F071].
[^c1-reg2022-vigenza]: Vigenza del testo consolidato non verificata.
[^c1-reg2022-traduzione]: Traduzione nostra dal testo spagnolo.
[^c1-dir2023-vigore]: Entrata in vigore non verificata.
[^c1-dir2023-tabella]: Gli articoli 2 e 12 non sono stati letti [F070]: definizione e soglia non verificate.
[^c1-lr-testo]: Testo ufficiale non letto.
[^c1-lr-troncata]: Citazione troncata.
[^c1-c1928-iter]: Iter non verificato.
[^c1-c1928-parafrasi]: Parafrasi da estrazione automatica, non verificata.
[^c1-reg2024-testo]: Il testo letto è quello italiano trasmesso al Consiglio, non la Gazzetta ufficiale dell'UE [F073].
[^c1-dl-lettura]: Lettura da confermare con un commento giuridico. L'attribuzione dell'art. 8 al DL 21/2026 è confermata per ora solo da un commento legale non registrato.
[^c1-lr-rinvio]: Per la legge lombarda non sappiamo a quali punti del regolamento rinvii [F054].
[^c1-burl]: Il BURL non l'abbiamo letto.
[^c1-c1928-iter-bis]: Lo stato del suo iter non è verificato.
[^c1-lr-punti]: Non sappiamo a quali punti del regolamento rinvii: non verificato.
[^c1-berec-tipo]: Lo studio è classificato nel registro come fonte secondaria.
[^c1-hyperscale-ordine]: Ordine di grandezza, non soglia.
[^c1-hyperscale-def]: Definizione non data dalla fonte.
[^c1-berec-parziale]: Lettura parziale (circa 100.000 caratteri su circa 647.000); le citazioni vanno riscontrate sul PDF.
[^c1-componenti]: Per il resto la descrizione dei componenti è non verificata.
[^c1-server2006]: È un dato vecchio e riferito agli Stati Uniti, utile solo a questo scopo [S].
[^c1-ups]: Funzionamento, rendimento e perdite tipiche degli UPS: non verificati.
[^c1-gruppi]: Nessuna fonte letta descrive il funzionamento o le ore di esercizio dei gruppi elettrogeni.
[^c1-trasformatori]: La tabella ha una base di calcolo ambigua; nessuna descrizione dei trasformatori è verificata.
[^c1-rack60]: È una capacità dichiarata per un singolo rack di un singolo sito, non un valore medio di mercato [S].
[^c1-aria]: Il raffreddamento ad aria non è descritto in nessuna scheda: non verificato.
[^c1-infrastruttura]: F063: raffreddamento e distribuzione dell'energia; F065: alimentazione e raffreddamento.
[^c1-base-f001]: Base non precisata dalla fonte.
[^c1-codice2013]: Letta la versione 2013 del Codice di rete; la revisione vigente non è stata letta.
[^c1-codice2013-bis]: Definizione letta nella versione 2013 del Codice di rete.
[^c1-arera-estensione]: Le definizioni ARERA lette riguardano i clienti allacciati alle reti di distribuzione, mentre i grandi data center si allacciano in alta tensione [F062]: la loro applicazione ai data center è una nostra estensione [S].
[^c1-rendimento]: Nessuna fonte letta fornisce il rendimento dei gruppi elettrogeni.
[^c1-utilizzo-misura]: Nessuna fonte letta misura il fattore di utilizzo.
[^c1-utilizzo-50]: È un'ipotesi della fonte, non una misura, e riguarda gli Stati Uniti. La fonte non dice a quale potenza si riferisca il 50% [F019].
[^c1-f071-mw]: La newsletter non dice se si tratti di MW elettrici o termici.
[^c1-f043-mwt]: Nella pagina, secondo l'estrazione, il primo estremo è scritto «50 MW» senza «t»: non riscontrato.
[^c1-50-300]: Non verificato.
[^c1-iso30134]: Abbiamo letto solo la pagina di catalogo, quindi la formula della norma e il periodo di misura non sono verificati [F060].
[^c1-indagine]: Indagine su rispondenti volontari, con valori autodichiarati.
[^c1-uptime-fonte]: Non abbiamo letto la fonte primaria: la descrizione viene da un articolo di stampa specializzata [F061].
[^c1-progetti-lombardi]: Delle fonti F026-F029 abbiamo letto solo i titoli dei procedimenti; le ragioni dei proponenti non sono verificate.
[^c1-tier-limiti]: Le percentuali di disponibilità associate a ciascun livello non sono nella fonte letta. Le norme europee EN 50600 e ISO/IEC TS 22237 non sono state lette: il loro rapporto con i Tier non è verificato.
[^c1-fig11]: Le frecce indicano solo la direzione, non la quantità, e lo schema non è uno schema elettrico di un impianto. Il funzionamento di UPS e gruppi elettrogeni non è verificato; il calore in uscita è descritto da una fonte per un solo sito, con torri evaporative [F057]. L'attribuzione di alimentazione, raffreddamento, illuminazione e sicurezza all'infrastruttura segue LBNL [F064].
[^c1-fig12]: Dati del 2006, riferiti agli Stati Uniti: non sono quote attuali né trasferibili all'Italia, e non formano una serie con i valori 2018-2024 della tabella. La fonte non separa alimentazione e raffreddamento. Le quote diverse dal 50% sono calcolate da noi sui valori della Fig. 2-1 [F065].
[^c1-fig13]: Le grandezze non sono annidate né sottraibili tra loro. La potenza di connessione è letta nella versione 2013 del Codice di rete [F069]; le definizioni ARERA riguardano i clienti delle reti di distribuzione e la loro applicazione ai data center è una nostra estensione [F067]. Il valore di Terna sulla «potenza media standard» è discusso nel testo [F062].
[^c1-lr11-copia]: Il testo letto è una copia non ufficiale della legge [F173]; il BURL non è stato letto. Le soglie di 5 e 50 MW sono note solo da commenti legali, che le riferiscono a grandezze diverse [F054, F071], e da Assolombarda [F015]; i capitoli 5 e 9 non le riportano dalla copia.
