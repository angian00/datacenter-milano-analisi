# Punti aperti

Elenco unico di ciò che manca o non è confermato. Si aggiorna a ogni blocco. Origine: rapporto finale del pilota (`report/rapporto_finale_pilota.md`).

## Come funziona

- Ogni voce ha un ID (`A001`, `A002`, ...). Nel testo, un'affermazione che dipende da un punto non risolto porta il marcatore `⟦DA CONFERMARE: A012⟧`.
- `python3 scripts/controlla_aperti.py` elenca i marcatori. Con `--blocca` esce con errore se ne restano: va eseguito prima di generare PDF e Artifacts.
- **Chi**: `agente` = l'agente prova da solo (altre fonti primarie, al massimo 3 tentativi, poi passa a `umano`); `umano` = serve una persona.
- **Tipo**: `bloccante` (il capitolo che ne dipende non si può chiudere senza risposta) o `non bloccante` (si prosegue con l'assunzione provvisoria indicata).
- **Stato**: `agente` o `umano` (in attesa di chi è indicato) → `risposto` (l'umano ha risposto, l'agente deve applicare) → `risolto`.
- Risposte: scrivile sotto la voce, nel campo "Risposta", oppure dillo in chat. I documenti vanno in `fonti/forniti/` citando l'ID della voce.

## Richiedono un umano

### A024 · Scelte editoriali del capitolo 2
- Capitoli: 2
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: (1) cifre Terna da stampa (95-96 GW; 46 o 49 GW in Lombardia): [O], come nel capitolo 2, o [D via stampa], come nel capitolo 1; (2) previsione BCG, letta solo nel comunicato: nel testo o in nota; (3) articolo di QualEnergia senza autore né data, unica voce critica italiana con cifre: nel testo o in nota; (4) §2.6, circa 450 parole di valutazioni: tenerle o ridurle con una tabella delle previsioni; (5) ordine Milano/sovranità: allineare piano e capitolo.
- Assunzione provvisoria: il testo resta com'è oggi.
- Risposta (2026-12-04, utente): tutto nelle note. Avvertenze su dati imprecisi o incerti e chiarimenti su ambiguità vanno in nota a piè pagina, non nel corpo né in riquadri; il corpo riporta l'affermazione al livello che la fonte sostiene. Il contenuto dubbio non si toglie (salvo dove manca un dato o un denominatore con fonte): resta con la nota. Le etichette [D]/[S]/[O] restano quelle attuali, con la nota che spiega che cosa significano in quel punto.
- Decisioni voce per voce: (1) etichetta [O] come nel capitolo 2; nota che le cifre sono riferite da stampa a Terna, senza fonte primaria (A006, A007), e allineare nel capitolo 1 la stessa cifra; (2) previsione BCG: in nota il limite «letta solo nel comunicato»; (3) QualEnergia: la cifra resta, in nota «articolo senza autore né data, non verificato su fonti primarie»; (5) ordine Milano/sovranità: si lascia l'ordine del capitolo e si allinea il piano. Il punto (4) sulla lunghezza di §2.6 passa ad A063.
- Applicazione: blocco NOTE del capitolo (vedi `STATO.md`); poi portare la voce a `risolto`.
- Applicata (2026-12-04, NOTE-2): 40 note nel capitolo 2, piano allineato. Le cifre Terna di (1) non compaiono nel capitolo 1 ma nel capitolo 3 (etichetta [D via stampa]): si allineano nel blocco NOTE-3.


### A028 · Scelte editoriali del capitolo 8
- Capitoli: 8
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: (1) leggi e delibere lombarde note solo da fonti secondarie e stampa: nel testo con avvertenze (oggi) o in un riquadro; (2) Tassonomia UE e NIS2: fuori perimetro o da aggiungere; (3) lunghezza (circa 4.260 parole): accettarla o ridurre a 3.500 in assemblaggio.
- Assunzione provvisoria: il testo resta com'è oggi.
- Risposta (2026-12-04, utente): tutto nelle note. Avvertenze su dati imprecisi o incerti e chiarimenti su ambiguità vanno in nota a piè pagina, non nel corpo né in riquadri; il corpo riporta l'affermazione al livello che la fonte sostiene. Il contenuto dubbio non si toglie (salvo dove manca un dato o un denominatore con fonte): resta con la nota. Le etichette [D]/[S]/[O] restano quelle attuali, con la nota che spiega che cosa significano in quel punto.
- Decisioni voce per voce: (1) leggi e delibere lombarde note da fonti secondarie e stampa: avvertenze in nota, nessun riquadro; (2) Tassonomia UE e NIS2: fuori perimetro, con chiarimento in nota; non si aggiungono. Il punto (3) sulla lunghezza passa ad A063.
- Applicazione: blocco NOTE del capitolo (vedi `STATO.md`); poi portare la voce a `risolto`.
- Applicata (2026-12-04, NOTE-8): 42 note nel capitolo 8; Tassonomia UE e NIS2 dichiarate fuori perimetro in nota (§8.1). La lunghezza resta in A063.

### A036 · Scelte editoriali del capitolo 4
- Capitoli: 4
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: (1) quote sui prelievi potabili lombardi e abitanti equivalenti, o solo confronto con la soglia di 100 l/s; (2) rapporto di circa cinque volte tra acqua indiretta e diretta, benché non si sappia se l'EWIF di F117 misuri consumo o prelievo; (3) aggiungere la classe «economizzatore lato aria» (0,50-1,80 L/kWh IT, F129); (4) ore equivalenti di Avalon 3, che presuppongono annui i 15 GWh; (5) reinserire il dato sul Po con il riferimento di F120.
- Assunzione provvisoria: il testo resta com'è oggi.
- Risposta (2026-12-04, utente): tutto nelle note. Avvertenze su dati imprecisi o incerti e chiarimenti su ambiguità vanno in nota a piè pagina, non nel corpo né in riquadri; il corpo riporta l'affermazione al livello che la fonte sostiene. Il contenuto dubbio non si toglie (salvo dove manca un dato o un denominatore con fonte): resta con la nota. Le etichette [D]/[S]/[O] restano quelle attuali, con la nota che spiega che cosa significano in quel punto.
- Decisioni voce per voce: (1) le quote sui prelievi potabili restano come sono, con nota sulle ipotesi (abitanti equivalenti) e sulla soglia di 100 l/s; (2) il rapporto di circa cinque volte tra acqua indiretta e diretta resta, con nota che non è noto se l'EWIF di F117 misuri consumo o prelievo; (3) la classe «economizzatore lato aria» (0,50-1,80 L/kWh IT, F129) si aggiunge solo in nota; (4) ore equivalenti di Avalon 3: restano, con nota che i 15 GWh sono assunti annui; (5) il dato sul Po si reinserisce solo in nota, con il riferimento di F120.
- Applicazione: blocco NOTE del capitolo (vedi `STATO.md`); poi portare la voce a `risolto`.

### A045 · Scelte editoriali del capitolo 6
- Capitoli: 6
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: (1) cifre del preprint Google (F143): [O], come ora, o [D, dati di prima parte]; (2) scenario di mercato con copertura al 60% (72.000 t), basato su un solo articolo di stampa (F021): tenerlo o sospenderlo; (3) quote sui gas serra lombardi e sull'obiettivo PREAC (CO2 contro CO2eq): tenerle come approssimazioni o toglierle finché A038 è aperta; (4) somma "più di 452 MWt" di gruppi elettrogeni: tenerla o lasciare le tre potenze separate; (5) scala mondiale dei PPA (270 TWh): reinserirla solo con un denominatore con fonte.
- Assunzione provvisoria: il testo resta com'è oggi.
- Risposta (2026-12-04, utente): tutto nelle note. Avvertenze su dati imprecisi o incerti e chiarimenti su ambiguità vanno in nota a piè pagina, non nel corpo né in riquadri; il corpo riporta l'affermazione al livello che la fonte sostiene. Il contenuto dubbio non si toglie (salvo dove manca un dato o un denominatore con fonte): resta con la nota. Le etichette [D]/[S]/[O] restano quelle attuali, con la nota che spiega che cosa significano in quel punto.
- Decisioni voce per voce: (1) cifre del preprint Google (F143): [O], con nota che sono dati di prima parte; (2) scenario con copertura al 60% (72.000 t): resta, con nota che si basa su un solo articolo di stampa (F021); (3) quote sui gas serra lombardi e sull'obiettivo PREAC: restano come approssimazioni, con nota su CO2 contro CO2eq e su A038; (4) somma «più di 452 MWt» di gruppi elettrogeni: resta, con nota su che cosa somma; (5) scala mondiale dei PPA (270 TWh): solo in nota, con l'avvertenza che manca un denominatore con fonte.
- Applicazione: blocco NOTE del capitolo (vedi `STATO.md`); poi portare la voce a `risolto`.
- Esito (2026-12-04, NOTE-6): applicate le cinque decisioni; 42 note in `report/capitolo_6/capitolo_6.md`.

### A054 · Scelte editoriali del capitolo 7
- Capitoli: 7
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: (1) cifre dei proponenti e stime PwC, IDA, TEHA, BCG: [O], come ora, o [D, dichiarato da]; (2) circa 26,5 mln EUR di investimento per addetto (K2, da cifre del proponente) come argomento della tesi critica: tenerlo o no; (3) «oltre 25 mld» e sette programmi strategici (A014): tenerli o sospenderli; (4) cifre della Virginia (89% dei posti in costruzione; costo netto 0,52 o 0,26 USD), con ripartizione e denominatore non chiariti: tenerle o toglierle; (5) lavoro Luiss (F167), che gli autori chiedono di non citare: indicazione qualitativa o rimozione.
- Assunzione provvisoria: il testo resta com'è oggi.
- Risposta (2026-12-04, utente): tutto nelle note. Avvertenze su dati imprecisi o incerti e chiarimenti su ambiguità vanno in nota a piè pagina, non nel corpo né in riquadri; il corpo riporta l'affermazione al livello che la fonte sostiene. Il contenuto dubbio non si toglie (salvo dove manca un dato o un denominatore con fonte): resta con la nota. Le etichette [D]/[S]/[O] restano quelle attuali, con la nota che spiega che cosa significano in quel punto.
- Decisioni voce per voce: (1) cifre dei proponenti e stime PwC, IDA, TEHA, BCG: [O], con nota che sono cifre dichiarate; (2) circa 26,5 mln EUR di investimento per addetto: resta, con nota che deriva da cifre del proponente [S] e su che cosa è calcolato; (3) «oltre 25 mld» e sette programmi strategici: restano, con nota su A014; (4) cifre della Virginia: restano, con nota che ripartizione e denominatore non sono chiariti; (5) lavoro Luiss (F167): solo indicazione qualitativa senza cifre, con nota che gli autori chiedono di non citarlo.
- Applicazione: blocco NOTE del capitolo (vedi `STATO.md`); poi portare la voce a `risolto`.
- Esito (2026-12-04, NOTE-7): applicate le cinque decisioni; 46 note in `report/capitolo_7/capitolo_7.md`.

### A060 · Scelte editoriali del capitolo 5
- Capitoli: 5
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: (1) L.R. 11/2026 letta su copia non ufficiale (F173): [D] con marcatore A015, come ora, o [D via copia non ufficiale] con meno dettaglio sugli articoli fino al BURL; (2) modifiche di novembre note solo dalla stampa («300%», «500%»): nel corpo, come ora, o in un riquadro «in attesa del testo»; (3) rapporto di Settimo Milanese (circa 1.930 m² di lotto per MWe): caso singolo in §5.3, come ora, o rimozione; (4) tesi delle procedure per progetto rafforzata dalla revisione con strumenti normativi (rilevanza sovracomunale oltre 10 MW, criteri STTM), che è una nostra ricostruzione: tenerla o ridurla alle posizioni dichiarate; (5) studio di Phoenix sul calore di superficie: nel testo come ipotesi, come ora, o in nota fino a studi in clima temperato. Dettagli in `report/capitolo_5/revisione.md`.
- Assunzione provvisoria: il testo resta com'è oggi.
- Risposta (2026-12-04, utente): tutto nelle note. Avvertenze su dati imprecisi o incerti e chiarimenti su ambiguità vanno in nota a piè pagina, non nel corpo né in riquadri; il corpo riporta l'affermazione al livello che la fonte sostiene. Il contenuto dubbio non si toglie (salvo dove manca un dato o un denominatore con fonte): resta con la nota. Le etichette [D]/[S]/[O] restano quelle attuali, con la nota che spiega che cosa significano in quel punto.
- Decisioni voce per voce: (1) L.R. 11/2026 su copia non ufficiale (F173): [D] con marcatore A015, e nota che il testo è una copia non ufficiale fino al BURL; (2) modifiche di novembre note solo dalla stampa: in nota («in attesa del testo»), non nel corpo; (3) Settimo Milanese (circa 1.930 m² di lotto per MWe): resta caso singolo in §5.3, con nota sul limite; (4) tesi delle procedure per progetto: resta, con nota che è una nostra ricostruzione sugli strumenti normativi e va distinta dalle posizioni dichiarate; (5) studio di Phoenix sul calore di superficie: solo in nota, come ipotesi fino a studi in clima temperato.
- Applicazione: blocco NOTE del capitolo (vedi `STATO.md`); poi portare la voce a `risolto`.
- Esito (2026-12-04/05, NOTE-5): applicate le cinque decisioni; 48 note in `report/capitolo_5/capitolo_5.md`.

### A063 · Lunghezza dei capitoli
- Capitoli: tutti
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: decidere se accettare le lunghezze attuali o ridurre i capitoli al tetto di 3.500 parole in assemblaggio. Parole oggi (conteggio `wc -w` dei file, con tabelle, titoli e codici): cap. 1 circa 4.060; cap. 2 circa 3.860 (di cui §2.6 circa 450 di valutazioni: tenerle o ridurle con una tabella); cap. 3 circa 4.040 (da accorciare); cap. 4 circa 3.750; cap. 5 circa 3.910; cap. 6 circa 3.940; cap. 7 circa 3.790; cap. 8 circa 4.260; cap. 9 circa 3.660. Il tetto di 3.500 si riferisce al testo senza tabelle e codici; il conteggio qui è più alto.
- Assunzione provvisoria: nessuna riduzione ora; la decisione resta all'utente e si prende all'assemblaggio (onda 4). Le note a piè pagina previste dalla decisione del 2026-12-04 non contano nel tetto.
- Risposta (2026-12-05, utente, in chat): teniamo i capitoli lunghi per ora; la riduzione si può fare più avanti. Nessun accorciamento in assemblaggio.

### A064 · Controllo dei marcatori prima del PDF di bozza
- Capitoli: tutti (assemblaggio)
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: confermare che il PDF di bozza per la revisione manuale può essere generato anche con marcatori `⟦DA CONFERMARE⟧` ancora aperti (la regola di `CLAUDE.md` oggi vieta ogni PDF finché `controlla_aperti.py --blocca` fallisce, e alcuni punti, come A029, aspettano documenti che solo tu puoi fornire).
- Perché: senza una bozza, la revisione che farai sul tuo PC non ha materiale; con la regola attuale l'assemblaggio si fermerebbe.
- Assunzione provvisoria: il blocco di assemblaggio genera il PDF di bozza con marcatori visibili e scritta «BOZZA PER REVISIONE», dichiarandolo nel rapporto; l'edizione pulita resta vincolata al controllo. Se non confermi, si fa così.
- Risposta (2026-12-05, utente, in chat): sì, generare il PDF di bozza con i marcatori aperti (scritta «BOZZA PER REVISIONE»).
- Esito (2026-12-05, ASM-4): PDF di bozza `libro/libro_bozza.pdf` generato con i marcatori visibili, filigrana «BOZZA PER REVISIONE» e appendice dei punti aperti; l'edizione pulita resta vincolata a `controlla_aperti.py --blocca` (istruzioni in `libro/LEGGIMI.md`).

### A005 · Modifiche regionali del 30/11/2026 sul BURL
- Capitoli: 3, 8, 9
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire il PDF in `fonti/forniti/`)
- Stato: umano
- Serve: il testo delle modifiche, non trovato nel pilota.
- Assunzione provvisoria: non citarle come fatto; riportarle solo se attribuite a una fonte.
- Avanzamento (C8.1): la stampa (F104, Open, 1/12/2026) riferisce l'approvazione in Consiglio (41-24-2) e i contenuti principali; data della seduta e testo non verificati. Tentativi: BURL ancora non letto.
- Note: C5.2 (2026-12-04): F194 (IDA, 27/10) commenta modifiche «appena approvate», mentre F021 (stampa) colloca il voto del Consiglio sulle modifiche al 30/11: passaggio non identificato. La base di «300%/500%» (F021, F104) è ambigua: non scrivere «triplicato». Vedi `report/capitolo_5/confronto.md`.
- Avanzamento (C9.2): testo ufficiale delle modifiche non trovato; la pagina regionale F013 (aggiornata al 24/11) non le cita (precede il voto riferito da F104).
- Tentativi (2026-12-05, interattivo): la pagina regionale F013 (con allegati la L.R. 11/2026 e le DGR) non riporta ancora la legge di modifica; una ricerca trova solo un documento di ottobre 2026 (qualenergia.it, probabile proposta) che modifica gli artt. 1, 2, 4, 5 e 8 della L.R. 11/2026, non il testo approvato; il sito del BURL non risponde a richieste automatiche. Serve all'umano: quando la legge di modifica sarà pubblicata sul BURL, salvarne il PDF in fonti/forniti/ (oppure segnalare l'URL dell'allegato sulla pagina regionale del procedimento unico).

### A007 · Cifra di 95 GW senza fonte primaria
- Capitoli: 3, 9
- Tipo: non bloccante
- Chi: agente
- Stato: umano
- Serve: una fonte primaria; il valore viene da stampa (F006).
- Assunzione provvisoria: non usarla come dato; riportarla solo come [O] attribuita.
- Aggiornamento (C2.2): valori vicini ma diversi per le richieste totali (95,38, 95,9, 96 GW a date diverse; vedi `report/capitolo_2/confronto.md`). Serve la serie primaria di Terna, con le richieste ritirate.
- Avanzamento (C8.2): Terna, in un documento di audizione presso ARERA, indica circa 100 GW di richieste per data center (F105, data non esplicita). È una fonte diretta del gestore, ma non la serie con le richieste ritirate.
- Nota (C8.4): nel capitolo 8 il punto riguarda anche la data del valore di circa 100 GW (F105).
- Nota (C12.1): i capitoli 3 e 11 dicono «senza fonte primaria» senza richiamare F105 (circa 100 GW, usato nel capitolo 8): allineare (vedi A068).
- Tentativi (2026-12-05, interattivo): la serie è sul cruscotto Terna Econnextion (dati.terna.it/econnextion, aggiornamento mensile), che si carica via JavaScript e non è leggibile da qui. La stampa riporta: 95,86 GW nazionali e 44,96 GW lombardi al 31/7/2026; 95,38 GW al 21/8; Lombardia da 49,32 a 47,25 GW tra settembre e ottobre; 48,6 GW e 316 pratiche al 3/11; 108,2 GW nazionali a fine novembre (MF, 26/11/2026); non schedate. Terna (Lightbox) riporta 69,05 GW a fine 2025 e 78,79 GW a fine gennaio 2026. Serve all'umano: aprire Econnextion in un browser e annotare in fonti/forniti/ il totale nazionale e lombardo dei data center con data di riferimento (e, se c'è, il dato delle richieste ritirate). Comprende ora anche i valori lombardi (ex A006).

### A011 · Documenti diretti dei comitati e delle associazioni
- Capitoli: 9
- Tipo: non bloccante
- Chi: agente (se non pubblici: umano)
- Stato: umano
- Serve: comunicati, osservazioni e petizioni dalle fonti dirette, non solo dalla stampa.
- Perché: nel pilota le posizioni dei proponenti hanno fonti dirette, quelle dei comitati vengono da articoli: squilibrio da correggere.
- Assunzione provvisoria: attribuire come [O] con la testata come fonte e dichiararlo.
- Avanzamento (R3): un comunicato diretto di un ente locale (Zibido, F047); nessun documento diretto di comitati.
- Avanzamento (C8.2): documenti diretti di Legambiente Lombardia (F113) e ANCI Lombardia (F114); comitati e Cgil ancora solo via stampa.
- Avanzamento (C9.1): nessun documento diretto di comitati trovato; posizioni di CasaleRespira, CGIL e di un presidio solo via stampa (F195-F198). Tentativo non esaustivo; tracce da aprire in `report/capitolo_9/piano.md`.
- Avanzamento (C9.2): petizione diretta (F201) e mozione di una lista civica a sostegno della moratoria della rete dei comitati (F202). Non trovati documenti propri della rete, di CasaleRespira, della rete del Pavese o di Coldiretti. Nessun atto diretto di Tavazzano, Borgarello, Bertonico, Turano.
- Esito (2026-12-08): terzo tentativo (ricerca su Rete Stop Data Center, CasaleRespira, moratoria): solo articoli di stampa (Domani, Il Giorno, Avvenire, L'Espresso), nessun sito o comunicato proprio dei comitati. Probabilmente i documenti stanno su pagine social o canali non leggibili da qui. Richiesta all'utente: se li trovi (sito o pagina della Rete Stop Data Center, di CasaleRespira, della rete del Pavese; testo della richiesta di moratoria inviata alle istituzioni), salva PDF o testo in fonti/forniti/. Fino ad allora vale l'assunzione provvisoria: posizioni [O via stampa], con la testata come fonte.

### A019 · Dati primari su adozione del cloud e dell'IA, e previsioni italiane oltre il comunicato
- Capitoli: 2, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: tabella Eurostat sul cloud 2025 (oggi solo F074, secondaria; la pagina Eurostat rimanda a un indirizzo di cortesia, non seguito); valore italiano sull'IA nella base Eurostat; rapporto BCG completo (F079) e proiezioni dell'Osservatorio Data Center del Politecnico di Milano come fonte diretta.
- Assunzione provvisoria: citare F074 come dato riportato da terzi; presentare le cifre F079 come [O] di BCG.
- Esito parziale (2026-12-08, interattivo): (1) tabella Eurostat sul cloud letta via API [F231]: 2025 Italia 75,6%, UE 52,74% (imprese con almeno 10 addetti), uguale a F074; valori IA coincidenti con F075/F084. (2) Rapporto BCG completo letto [F232]: cifre confermate; i 4 TWh sono attribuiti a uno studio UniPD-WWF; 116 EUR/MWh confermato; il «vantaggio» è di tempi, non di costo (errore della scheda del comunicato); BCG cita l'Osservatorio come input. Riporta anche che i 7,1 mld 2023-2025 dell'Osservatorio sono il 68% dei 10,5 mld «inizialmente pianificati» (vedi A046). Note dei capitoli 2, 11 e 12 aggiornate, marcatori BCG tolti. Resta: nota metodologica e proiezioni al 2030 dell'Osservatorio del Politecnico, non trovate pubblicamente (probabile registrazione su osservatori.net). Serve all'umano: se ha accesso, salvare il rapporto 2026 dell'Osservatorio in fonti/forniti/.

### A021 · Fattori di localizzazione a Milano e in Italia
- Capitoli: 2, 9
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: umano
- Serve: dati su latenza, prezzi zonali, nodi di rete, costo del suolo e confronto con gli altri poli europei (report CBRE completo, oggi solo pagina F087).
- Assunzione provvisoria: descrivere concentrazione e interconnessione senza affermare nessi causali non documentati.
- Esito (2026-12-08): non lavorata a fondo in questa esecuzione (tetto di fonti quasi raggiunto). Il rapporto CBRE completo (oggi solo la pagina F087) si scarica dopo registrazione con dati personali, che l'agente non fornisce. Richiesta all'utente: se vuoi, scarica il rapporto CBRE sui mercati europei dei data center (con Milano) e salvalo in fonti/forniti/. Le altre parti (prezzi zonali GME, latenza, costo del suolo) restano all'agente in una prossima esecuzione: per riprenderle riporta lo stato a «agente». Resta l'assunzione provvisoria.

### A023 · Articolo integrale di Masanet e coautori (F089)
- Capitoli: 2, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: umano
- Serve: testo dell'articolo su Science (oggi solo la pagina di sintesi LBNL).
- Assunzione provvisoria: riportare l'argomento qualitativo, senza cifre.
- Esito (2026-12-08): l'articolo (Science 367, 984-986, febbraio 2020, DOI 10.1126/science.aba3758) è a pagamento; LBNL pubblica solo citazione e sintesi; l'unica copia integrale trovata è di terzi, non autorizzata, e non è stata usata. Richiesta all'utente: se hai accesso (biblioteca o abbonamento), salva il PDF in fonti/forniti/. Fino ad allora vale l'assunzione provvisoria (solo argomento qualitativo, senza cifre).

### A046 · Investimenti realizzati e annunciati: rapporto originale e definizioni
- Capitoli: 7, 10
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: rapporto dell'Osservatorio PoliMi (non slide o stampa) con definizione di investimento, perimetro e metodo; confronto con la potenza IT di IDA (F161).
- Assunzione provvisoria: riportare le cifre come dell'Osservatorio via stampa o slide [F155, F156], distinguendo realizzati e annunciati, senza costruire serie.
- Avanzamento (C7.2): nessuna fonte nuova sul rapporto PoliMi. Tentativo 1 di 3.
- Nota (C10.4): il marcatore nel capitolo 10 riguarda anche la definizione degli investimenti dichiarati per singolo progetto o programma (F025, F032, F037, F049): nessuna scheda indica perimetro, anni o inclusione delle apparecchiature IT. Le cifre citate da terzi non stanno nella colonna dell'investimento del dataset (P019).
- Avanzamento (2026-12-08, interattivo): il rapporto BCG completo [F232], citando l'Osservatorio 2026, scrive «7,1 miliardi di euro di investimenti nel triennio 2023-2025 (pari al 68% dei 10,5 miliardi inizialmente pianificati)»: i 10,5 mld della presentazione F091 sarebbero quindi pianificati, non realizzati. Aggiunto in nota nei capitoli 2, 7 e 12 come dato da fonte secondaria; il corpo del testo (scelta dell'utente: tenere entrambe le cifre, 10,5 nel corpo) non è stato toccato. DA DECIDERE (utente): se riformulare nel corpo «10,5 mld investiti» come «10,5 mld pianificati, 7,1 realizzati». Resta il rapporto originale dell'Osservatorio con definizioni e perimetro, non pubblico tra le fonti trovate (vedi A019): serve all'umano salvarlo in fonti/forniti/ se vi ha accesso. La definizione degli investimenti dichiarati per progetto non è indicata da nessuna fonte (comunicati CdM F226-F229 compresi).

### A047 · Occupazione per MW o per sito (cantiere ed esercizio)
- Capitoli: 7
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: addetti con denominatore per siti italiani o lombardi (relazioni dei proponenti, atti VIA, convenzioni) e fonte primaria sui sussidi per posto.
- Assunzione provvisoria: nessun parametro di addetti per MW; riportare i totali delle fonti con il loro perimetro.
- Avanzamento (C7.2): addetti dichiarati per il campus K2 [F169], in contrasto con F025 (vedi A050); nessun altro sito con fasi separate. Tentativo 1 di 3.
- Nota (C7.4): denominatore della tabella 2-2 JLARC (F164) non chiarito dalla scheda.
- Esito (2026-12-08): cifra di Good Jobs First confermata sul comunicato dell'organizzazione [F237] (marcatore rimosso nel cap. 7 §Good Jobs First). Addetti per sito italiano da atti: nessuno trovato in tre tentativi (C7.2, C7.4, questa sessione); gli atti VIA letti non danno addetti per fase. Richiesta all'utente: se trovi relazioni di progetto o convenzioni comunali con addetti per fase (cantiere, esercizio) di un sito lombardo, salvale in fonti/forniti/. Fino ad allora vale l'assunzione provvisoria.

### A048 · Gettito locale: IMU, imbullonati, oneri
- Capitoli: 7, 5
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: testo della circolare 2/E del 2016 e trattamento degli impianti di un data center; atti comunali con oneri e compensazioni; testo delle maggiorazioni nella legge regionale.
- Assunzione provvisoria: nessuna stima del gettito IMU; riportare solo la regola generale come da fonte secondaria.
- Avanzamento (C7.2): regola sugli imbullonati da fonte istituzionale secondaria [F172]; maggiorazioni della L.R. 11/2026 lette solo in copia non ufficiale [F173]; nessun atto comunale con importi (F174 non ne contiene). Tentativo 1 di 3.
- Esito (2026-12-08): circolare 2/E letta per intero [F238] (impianti elettrici e di climatizzazione inclusi; condizionamento potenziato solo entro il valore ordinario; trasformatori esclusi per centrali e stazioni elettriche; data center non nominati); maggiorazioni del contributo di costruzione lette sul testo ufficiale della L.R. 11/2026 (art. 5, c. 4, F224). Cap. 7 riscritto, marcatore rimosso. Atti comunali con importi di IMU, oneri o compensazioni: non trovati in tre tentativi. Richiesta all'utente: se trovi una convenzione urbanistica o una delibera comunale con importi per un data center lombardo, salvala in fonti/forniti/.

### A051 · Ripartizione del costo per MW e spesa che resta in Italia
- Capitoli: 7
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: fonte con le quote di edificio, impianti e apparati IT e con il contenuto locale o importato.
- Assunzione provvisoria: nessuna stima della quota che resta in Italia.
- Esito (2026-12-08): la ricerca IDA 2026 (F161, tab. 4-1-1) separa il costo dell'edificio e degli impianti (circa 9 mln EUR per MW IT, benchmark Turner & Townsend per Milano) dagli apparati IT esclusi, ma non dà quote per componente né la parte di spesa locale o importata. Nessun'altra fonte pubblica trovata. Richiesta all'utente: se disponi di uno studio input-output o di un rapporto di settore con il contenuto locale della spesa (per esempio il rapporto completo Turner & Townsend o studi di Banca d'Italia), salvalo in fonti/forniti/. Resta l'assunzione provvisoria: nessuna stima della quota che resta in Italia.

### A056 · Superfici per sito e per MW, e suolo di origine (lunga latenza)
- Capitoli: 5
- Tipo: non bloccante
- Chi: agente
- Stato: umano
- Serve: per i progetti della rassegna, superficie di lotto, coperta e impermeabilizzata, MW IT o di prelievo, uso precedente dell'area (agricolo o dismesso), da studi ambientali, VIA o atti comunali.
- Assunzione provvisoria: nessun valore medio di superficie per MW; solo casi singoli con definizioni.
- Note: C5.2: casi parziali da stampa o fonti di parte (F188-F191); fascicoli VIA MASE 8791, 10977, 11503, 11715 in `client_error`. Nessuna superficie per MW utilizzabile.
- Note (C5.4): il dato IDA dell'80% di superfici su aree urbanizzate o dismesse [F194] non ha campione né denominatore. F191 (stampa) collega il procedimento MASE 11503 al campus Apto di Lacchiarella, distinto da K2: indizio sulla relazione P001-P002 della rassegna, da confermare sul fascicolo. Il rapporto di F182 (circa 1.930 m² di lotto per MWe) resta caso singolo, fuori dalla sintesi.
- Risposta:
- Esito (2026-12-08): le superfici per sito stanno negli studi ambientali dei fascicoli VIA, che da qui non si aprono (schede MASE 8791, 10977, 11503 e 11715 in errore; solo singoli documenti raggiungibili come va.mite.gov.it/File/Documento/<numero>, F045). Richiesta all'utente: dal portale https://va.mite.gov.it apri le schede dei procedimenti 8791 (Bornasco), 10977 (Segrate), 11503 (Lacchiarella, Apto secondo F191) e 11715 (Rozzano) e salva in fonti/forniti/ lo studio preliminare ambientale o la relazione di progetto (superficie del lotto, coperta e impermeabilizzata; MW; uso precedente dell'area). Resta l'assunzione provvisoria: nessun valore medio per MW, solo casi singoli.

### A057 · Stato della variante STTM 3 e delle regole sulla localizzazione
- Capitoli: 5
- Tipo: non bloccante
- Chi: agente
- Stato: umano
- Serve: data di adozione e approvazione della variante (F178), tavola «aree idonee», coordinamento con la L.R. 11/2026 (F173, vedi A005), norme del Parco Agricolo Sud.
- Assunzione provvisoria: descrivere la variante come adottata, approvazione non verificata.
- Note: C5.2: F186 (album cartografico, tav. 16 solo legenda; decreto con numero e data in bianco). Approvazione non verificata. Da chiarire anche il dato sui parcheggi: 20% (F178) rispetto a riduzione 50-75% (F173).
- Risposta:
- Esito (2026-12-08): la ricerca non trova notizie di un'approvazione definitiva; secondo il quadro normativo adottato (F186) l'approvazione avviene con decreto del Sindaco metropolitano, insieme alle controdeduzioni. Il decreto di adozione è pubblicato a https://opencms10.cittametropolitana.mi.it/export/sites/default/PTM/STTM/variante2025/DSM_adozione_variante_STTM3-QN_datacenter.pdf, ma il server rifiuta la connessione sia da qui sia dall'agente web (le pagine PTM rispondono 404). Richiesta all'utente: apri quel PDF e la sezione PTM/STTM del sito da browser; salva in fonti/forniti/ il decreto di adozione ed eventuale decreto di approvazione (numero, data, BURL). Resta l'assunzione provvisoria: variante adottata, approvazione non verificata.

### A030 · PUE e WUE per tecnologia di raffreddamento
- Capitoli: 4, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: fonte primaria o accademica che confronti aria, evaporativo, liquido, circuito chiuso e acqua di falda, possibilmente in clima simile a quello padano.
- Assunzione provvisoria: scenari [S] con intervalli ampi; nessun valore puntuale.
- Aggiornamento (C4.2): Coperto in parte: PUE autodichiarati 2017 per tecnologia [F126]; WUE e PUE simulati [F128]; tabella WUE USA [F129]. Manca: clima padano (zona ASHRAE di Milano non verificata; F128 cita solo stazioni di Roma e Sicilia), dati idrici europei per tecnologia. Prossimo tentativo: tabelle per città di F128 e fonti europee recenti. Assunzione: quattro classi di WUE a intervallo (§ 5), nessun valore puntuale.
- Avanzamento (C11.1): nessun PUE-WUE accoppiato per tecnologia (F220 solo medie UE; F221 senza valori numerici).
- Avanzamento (2026-12-08): primo dato misurato in clima padano: sito Microsoft MILESG1 a Milano, 2025, PUE 1,17 e WUE 0,09 L/kWh IT sull'acqua in ingresso [S, C4-MILESG1-PUE-WUE; F256], tecnologia di raffreddamento non dichiarata. Aggiunto al cap. 4 §4.4. Mancano coppie PUE-WUE per tecnologia.
- Esito (2026-12-08, quinta esecuzione): tentativo 3 senza coppie PUE-WUE per tecnologia in clima padano. Unico dato misurato: MILESG1 (F256), tecnologia non dichiarata; i progetti Microsoft (F142, F258, F259) dichiarano raffreddamento ad aria con acqua ma non la potenza IT. Ricerca sulle dichiarazioni EED italiane: nessun altro operatore pubblica dati per sito. Richiesta all'utente: se disponibili, dati PUE e WUE misurati per tecnologia di impianti in Nord Italia (rapporti di operatori, studi) in fonti/forniti/. Assunzione invariata.

### A032 · Denominatore idrico di Lombardia e Milano
- Capitoli: 4, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: prelievi per tutti gli usi in Lombardia (PTUA, Elaborato 5, F119); volume annuo con anno per Milano; livello della falda.
- Assunzione provvisoria: solo uso potabile (F125, 2024), sempre dichiarato.
- Aggiornamento (C4.2): Il bilancio per tutti gli usi risulta nell'archivio "Elaborati PTUA 2025" (circa 342 MB) [F132], non letto: cercare una versione in PDF singolo dell'Elaborato 5; se non c'è, serve il file in `fonti/forniti/`. Milano: volume senza anno [F118]; livello della falda non trovato. Assunzione: solo uso potabile [F125], sempre dichiarato.
- Esito (2026-12-08): tentativi 2 e 3. Estratto l'Elaborato 5 «Bilancio idrico e uso delle acque» dall'archivio Elaborati PTUA 2025 (richieste HTTP parziali, script nello scratchpad): descrive il modello di bilancio (taratura 2001-2015) e le strategie di adattamento, ma non riporta totali dei prelievi per uso; rimanda per i dati al portale SIDRO di ARPA Lombardia (https://idro.arpalombardia.it), che richiede JavaScript e non è leggibile dall'agente. Richiesta all'utente: scaricare da SIDRO i prelievi (o le portate concesse) per uso in Lombardia, con anno, e, se disponibile, il livello della falda a Milano, e metterli in fonti/forniti/. Assunzione invariata: solo uso potabile [F125].

### A033 · Regole su derivazioni, falda e restituzione del calore
- Capitoli: 4, 8
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: R.R. 2/2006, DGR 3768/2025, disciplina degli scarichi termici in falda e in acque superficiali, criteri idrici attuativi della L.R. 11/2026.
- Assunzione provvisoria: descrivere solo competenze e soglie di F121.
- Aggiornamento (C4.2): Letti R.R. 2/2006 [F130] e la pagina sulla DGR 3768/2025 [F131]. Manca: limiti di temperatura per lo scarico in falda e in acque superficiali (D.lgs. 152/2006), la delibera di Giunta prevista dall'art. 3, c. 6, del R.R. 2/2006, versione vigente del regolamento, criteri idrici della L.R. 11/2026. Assunzione: competenze e soglie [F121] e principi del R.R. 2/2006 [F130], senza limiti termici.
- Avanzamento (2026-12-08): tentativo 2 di 3. Letti nel D.lgs. 152/2006 vigente (F255) art. 104 (divieto di scarico in falda, deroga per gli impianti di scambio termico, senza temperatura) e nota 1 della tabella 3 dell'allegato 5 (limiti termici per corsi d'acqua, laghi, canali, mare); testo aggiunto al cap. 4 §4.6. Mancano: delibera di Giunta prevista dall'art. 3, c. 6, del R.R. 2/2006, versione vigente del regolamento, criteri idrici della L.R. 11/2026, eventuale limite termico per la restituzione in falda.
- Esito (2026-12-08, quinta esecuzione): tentativo 3. Trovata la D.G.R. X/6203 dell'08/02/2017 (indagini preventive per lo scarico in falda delle acque di scambio termico: solo prima falda, differenza massima di temperatura) tramite una rassegna (F262); testo e valore non letti (BURL non trovato in copia leggibile; documenti della Città metropolitana non raggiungibili). Aggiunto al cap. 4 §4.6. Richiesta all'utente: fornire in fonti/forniti/ il testo della D.G.R. X/6203/2017 (con allegato) e, se esiste, la delibera di Giunta prevista dall'art. 3, c. 6, del R.R. 2/2006 e i criteri idrici della L.R. 11/2026.

### A035 · Intensità idrica dell'elettricità (EWIF) per il mix italiano
- Capitoli: 4, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: fonte primaria o accademica con l'EWIF del mix elettrico italiano e la convenzione sull'idroelettrico.
- Assunzione provvisoria: scenario sull'acqua indiretta sospeso; solo esempi USA di F117, dichiarati.
- Avanzamento (C11.1): nessun EWIF del mix italiano; F222 riguarda il prelievo di impianti termoelettrici, grandezza diversa.
- Esito (2026-12-08): tentativi 2 e 3 senza esito. Miglietta e coautori, Sustainability 2018 (Italia 2007-2016): usa intervalli globali per fonte (Mekonnen e coautori, m3/TJ) e dà i totali solo in grafico, senza EWIF per kWh. Mekonnen e coautori 2015 (PDF dell'autore, 8 pagine): nessun valore per paese nel testo, solo media globale; i valori per paese sono forse nei materiali supplementari (non trovati). Richiesta all'utente: fornire in fonti/forniti/ uno studio o un dataset con l'EWIF di consumo del mix italiano (per esempio i supplementari di Mekonnen 2015) e la convenzione sull'idroelettrico. Fino ad allora lo scenario sull'acqua indiretta resta sospeso.

### A039 · Ore di funzionamento ed emissioni annue dei gruppi di emergenza (lunga latenza)
- Capitoli: 6, 10
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: t/anno di NOx, PM e CO2, ore autorizzate ed effettive per sito (AIA, VIA); fattore di emissione del gasolio da fonte primaria.
- Assunzione provvisoria: riportare solo numero, potenza, prove e g/s del proponente [F142]; nessuna stima annua senza ore con fonte.
- Nota (C6.3): manca anche il fattore di emissione dell'HVO.
- Avanzamento (C6.2): fattore del gasolio trovato per la voce da riscaldamento, media 2013-2015 (F152); mancano densità e versione vigente. Dati del proponente su un secondo sito (ML9, F153); nessun atto autorizzativo con ore. Tentativo 1 di 3.
- Avanzamento (2026-12-08): tentativo 2 di 3. Letti nelle linee di indirizzo approvate (DGR XII/6646, BURL 28/08/2026; F225 tramite la copia F103) soglie di 150 e 500 ore per sito, regimi AUA/AIA, prove indicative (brevi mensili 10-20 min, lunghe annuali 1-4 h), limiti di concentrazione per i gruppi nuovi (NOx 190 mg/Nm3): testo aggiunto al cap. 6 §6.5. Le linee non fissano ore annue per sito né t/anno. Mancano: atti autorizzativi con ore per sito, densità del gasolio, fattore dell'HVO.
- Avanzamento (2026-12-08, bis): energia dai gruppi elettrogeni del sito MILESG1 nel 2025, 151.907 kWh (0,25% del totale; F256), senza ore né numero dei gruppi. Aggiunta al cap. 6 §6.5.
- Avanzamento (2026-12-08, quinta esecuzione): tentativo 3. Gasolio dichiarato: MIL04 circa 97.000 l/anno (F259); ML9 118,1 m3/anno con 176 ore a pieno carico (F260, da riconciliare con le 226 ore di F153). Densità del gasolio non trovata nel NID 2026 (F252) né nel D.lgs. 152/2006 (F255): CO2 dei gruppi ancora non stimata.
- Esito (2026-12-08, quinta esecuzione): dopo tre tentativi. Ottenuto un limite superiore della CO2 da manutenzione (99-315 t/anno per MIL03, MIL04, ML9) con densità massima del diesel 845 kg/m3 (F261) e fattore F152 [S, C6-gruppi-CO2-limite]; soglie regionali di ore (F225); gasolio dichiarato (F142, F259, F260); energia dei gruppi di MILESG1 (F256). Mancano e servono all'utente: atti autorizzativi (AIA/AUA) con ore autorizzate ed effettive per sito; fattore di emissione dell'HVO. Richiesta: se disponibili, decreti AIA dei siti lombardi in fonti/forniti/.

### A041 · Dati Scope 2 di operatori in Lombardia, residual mix e letteratura sui PPA
- Capitoli: 6
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: umano
- Serve: rapporti di sostenibilità con Scope 2 nei due metodi; residual mix italiano; studi accademici con posizioni diverse sull'efficacia di PPA e certificati.
- Assunzione provvisoria: nessuna cifra di singoli operatori; F140 solo come [O].
- Avanzamento (C6.2): residual mix Italia 2025 (F151); studi sui certificati e PPA (F149, F150), nessuno sull'Italia. Mancano i dati Scope 2 di operatori in Lombardia. Tentativo 1 di 3.
- Avanzamento (2026-12-08): tentativo 2 di 3. Trovata la dichiarazione EED 2025 di Microsoft per il sito MILESG1 a Milano (F256; comune verificato con F257): 62,1 GWh, 99,7% da PPA, garanzie d'origine 0; nessuna emissione Scope 2. Aggiunta al cap. 6 §6.4. Ricerche su Aruba ed Equinix senza dati per l'Italia (Equinix solo per regione EMEA). Mancano: Scope 2 in tCO2 di operatori in Lombardia; studi sulle garanzie d'origine italiane.
- Esito (2026-12-08, quinta esecuzione): tentativo 3. Nessun rapporto di operatori attivi in Lombardia con Scope 2 nei due metodi trovato (Aruba, Retelit, Data4, Equinix Italia; Equinix pubblica solo l'aggregato EMEA); dati di gruppo di altre aziende non pertinenti. Unico dato di sito: MILESG1, 99,7% da PPA, senza emissioni (F256). Richiesta all'utente: rapporti di sostenibilità con Scope 2 location-based e market-based di operatori con siti in Lombardia e, se esistono, studi sull'effetto delle garanzie d'origine italiane, in fonti/forniti/.

## Chiudibili dall'agente

Nessuna voce aperta (2026-12-08).

## Risolti

### A012 · Rassegna dei progetti di data center previsti e loro stato di avanzamento
- Capitoli: 9, 10, 11
- Tipo: bloccante per il capitolo 10
- Chi: agente
- Stato: risolto
- Serve: dataset `dati/progetti_data_center.csv` con una riga per progetto (Italia; priorità Lombardia e Milano; Cederna inclusa): proponente, località, potenza dichiarata con definizione (IT, prelievo o connessione) e unità, investimento dichiarato, stato (annuncio, istanza, autorizzato, in costruzione, operativo, sospeso, ritirato), data dello stato, posizioni di enti locali e comitati, fonte con ID e tipo (primaria o stampa). Fatti [D] solo da fonte primaria; il resto è [D via stampa] o [O].
- Perché: sostituisce il caso singolo Cederna (A001, risolta). L'utente non può chiedere accessi agli atti; si usano elenchi pubblici dei procedimenti (per esempio F013), albi, comunicati e stampa.
- Assunzione provvisoria: nessuna cifra senza fonte; progetti con dati incompleti elencati con "non verificato"; la completezza della rassegna non è garantita e va dichiarata (criterio di ricerca e data).

- Avanzamento (R1): 12 righe; la maggior parte dei campi di potenza resta "non verificato".
- Avanzamento (R3): 27 righe (F043-F052); prime potenze IT, solo dichiarate dai proponenti (P023, P024). Nessuna potenza di prelievo. Restano non verificati lo stato di P002-P005 e la relazione P001-P002; Adriatic DC non aggiornato.
- Avanzamento (R2): 23 righe (Lombardia, Piemonte, Puglia, Sardegna), di cui alcune di programma, sovrapposte a singoli siti. Nessuna fonte letta in R2 dà potenza IT o di prelievo per un progetto.
- Avanzamento (R4): controllo cifre eseguito (sotto-agenti opus), correzioni applicate; sintesi in `report/capitolo_10/sintesi_progetti.md` con le lacune dichiarate. La rassegna resta aperta per aggiornamenti in sede di scrittura del capitolo 10.
- Avanzamento (C10.1): aggiornate P001, P002 (stato «istanza» da stampa), P006, P007, P009 da schede esistenti; piano e lacune in `report/capitolo_10/piano.md`. Restano non verificati gli stati di P003-P005.
- Avanzamento (C10.2): 33 righe (P028-P033 da schede esistenti, con possibili sovrapposizioni non provate); fonti F204, F205, F207, F208, F210-F212. Stato di P003-P005 non trovato (tentativo con fonti web: fascicoli sul portale MASE non letto); Casalpusterlengo senza esito VAS; Adriatic DC e Trino senza atti 2026.
- Avanzamento (C10.3): bozza del capitolo 10 scritta; la voce si chiude in C10.4.
- Chiusura (C10.4, 2026-12-05): dataset a 33 righe e capitolo 10 controllati e rivisti. La completezza non è garantita: criterio, data e lacune sono dichiarati in §10.1 e §10.10. Marcatori A012 tolti dai capitoli 9 e 10; i dati mancanti restano scritti come «non verificato».

### A009 · Consumo reale italiano e denominatore elettrico Milano/Lombardia
- Capitoli: 3, 6, 11
- Tipo: non bloccante
- Chi: umano (fornire le tavole regionali Terna in `fonti/forniti/` o approvare download.terna.it)
- Stato: risolto
- Serve: dati primari (gestori di rete, regolatore, statistiche) per il consumo elettrico complessivo di Italia, Lombardia e, se esiste, Milano. Alimenta A003.
- Assunzione provvisoria: nessuna quota senza denominatore con fonte.
- Avanzamento (C6.1): consumo Italia 2025 di 311,3 TWh solo da stampa (F137, dato Terna); Lombardia non trovato. Tentativo 1 di 3.
- Avanzamento (C6.2): consumo Lombardia 2023 di 63.123,9 GWh, solo da stampa che cita Terna (F147). Tentativo 2 di 3.
- Avanzamento (C11.1): tentativo 3 di 3. Dato regionale non ottenuto (la ricerca porta a download.terna.it, da approvare; dati.terna.it dà solo il nazionale, F215). Resta il dato da stampa [F147].
- Risposta (2026-12-05, utente, in chat): provare da qui (sessione interattiva) tutti i domini di `fonti/domini_da_approvare.md`: l'utente concede il permesso.
- Esito (2026-12-05, sessione interattiva): consumi per regione Terna 2022-2023 letti nella tavola riprodotta dall'Annuario statistico della Valle d'Aosta [F223]: Lombardia 63.123,9 GWh e Italia 287.372,0 GWh nel 2023 (conferma F147). Milano non disponibile (Istat capoluoghi 2024 solo in grafici, tep/100 ab.). Dati regionali 2024 non trovati (dati.terna.it solo grafici interattivi). Da applicare in assemblaggio (ASM-1): sostituire nei capitoli 3, 6, 11 il dato da stampa con F223 e togliere i marcatori A009 dove il denominatore è ora coperto; resta «non verificato» per Milano.

### A018 · Riscontro delle citazioni del capitolo 1 sui documenti originali
- Capitoli: 1
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/` o concedere l'accesso web all'attività)
- Stato: risolto
- Serve: confronto letterale delle citazioni su F008/F073, F067, F069, F068, F062, F043, F057 e le altre elencate in `report/capitolo_1/controllo_cifre.md`.
- Perché: in C1.4 le richieste WebFetch del sotto-agente sono state respinte («permission request not answered in time»), senza aggiramenti; `fonti/raw/` era vuota.
- Assunzione provvisoria: citazioni come da schede, da estrazione automatica, dichiarate tali nel capitolo.
- Tentativi: 2 di 3. Secondo tentativo (C1.5, 2026-12-04): tre domini richiesti (F073, F067, F069), tutti respinti dal sistema di permessi (nessuno ha approvato la richiesta); fermato senza aggiramenti. Dettaglio in `report/capitolo_1/controllo_cifre.md`, §5. Per chiudere serve che l'utente approvi l'accesso web dell'attività o fornisca i PDF.
- Esito (2026-12-05, sessione interattiva, terzo tentativo): documenti scaricati e confrontati in locale con uno script (testo estratto, ricerca normalizzata delle citazioni). Identiche all'originale tutte le citazioni di F073 (testo italiano del Reg. 2024/1364; F008 è la copia spagnola), F067, F068, F062, F043, F056, F019, F065, F069; F053 confermata sul testo spagnolo («actividades conexas»). F043: l'incoerenza «50 MW … 300 MWt» è nella pagina regionale. Non raggiungibili: F057 (timeout) e F061 (403, non aggirato): citazioni come da schede, dichiarato in nota. Marcatori A018 tolti dal capitolo 1; note c1-citazioni e c1-f043-mwt aggiornate.

### A068 · Allineamento delle cifre e dei testi superati tra capitoli
- Capitoli: 1, 2, 3, 5, 7, 8, 9, 11, 12
- Tipo: non bloccante
- Chi: agente (in assemblaggio)
- Stato: risolto
- Serve: risolvere le divergenze elencate in `report/capitolo_12/piano.md` §4 (serie delle richieste; potenza IT installata; etichetta delle previsioni Terna; L.R. 11/2026 e linee di indirizzo; cifra del comitato sul 10%; investimenti; differenze minori).
- Assunzione provvisoria: il capitolo 12 usa la versione più recente e documentata e cita l'altra in nota; gli altri capitoli restano invariati fino all'assemblaggio.

- Esito (2026-12-05, ASM-1): applicata la tabella `report/assemblaggio/allineamento.md` (R1-R7) a tutti i capitoli (il 10 non richiedeva modifiche); note A068 del capitolo 12 riscritte (13) o tolte (2). Restano all'utente due scelte, con assunzione provvisoria applicata: investimenti (10,5 mld nel corpo, 7 mld in nota) e riga 95,38 GW della Tabella 11.2 (resta, con nota su F105).
- Scelte dell'utente (2026-12-05): investimenti, «tieni entrambe le cifre» (applicato in ASM-2, `report/assemblaggio/asm2_compiti.md` §3); Tabella 11.2, «tieni così» (riga 95,38 GW con nota su F105).

### A031 · Fabbisogno idrico dichiarato dei progetti in Lombardia (lunga latenza)
- Capitoli: 4, 10
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: documenti pubblici di valutazione o autorizzazione con prelievo, consumo, fonte dell'acqua e scarico per singolo progetto. Un allegato regionale individuato non era raggiungibile (403 del proxy, non aggirato).
- Assunzione provvisoria: fabbisogno per progetto "non verificato".
- Aggiornamento (C4.2): Nessun fabbisogno dichiarato nelle fonti C4.2; F046 e F048 riportano solo contestazioni. Prossimo tentativo: documentazione di VIA o verifica dei progetti sui portali MASE e regionale (un allegato regionale ha dato 403). Assunzione: fabbisogno per progetto "non verificato"; scenari per moduli di potenza IT.
- Avanzamento (2026-12-08): tentativo 2. Trovato sul portale ministeriale delle valutazioni ambientali il primo fabbisogno dichiarato: Microsoft, Bornasco (MIL05, MIL06), 46.083,8 m³/anno di falda da 5 pozzi (1,46 l/s medi; picco 22,5 l/s; concessione richiesta 2 l/s), raffreddamento ad aria con assistenza evaporativa giugno-settembre, scarico nel Cavo Marocco (F258). Testo aggiornato in cap. 4, 10, 11, 12. Documenti scaricati ma non schedati (limite di 10 fonti): SPA MIL04 Peschiera Borromeo (va.mite.gov.it/File/Documento/852315), SPA MIL03 vol. 2 (787969), SIA Amazon Rho/Pero (1170410), documento 1165807: da leggere nella prossima esecuzione.
- Avanzamento (2026-12-08, quinta esecuzione): tentativo 3. Fabbisogni dichiarati anche per MIL04 Peschiera Borromeo (43.506 m3/anno per la climatizzazione da pozzi, F259) e MIL03 Settimo Milanese (14.720, F142); ML9 di Equinix solo primo riempimento e reintegri, senza volume (F260); il SIA Amazon Rho/Pero (allegato 2) non riporta volumi. Tabella dei fabbisogni nel cap. 4 §4.4; capp. 10, 11, 12 aggiornati.
- Esito (2026-12-08): dopo tre tentativi, fabbisogni dichiarati trovati per tre progetti Microsoft (Bornasco F258, MIL04 F259, MIL03 F142) e assenza di volumi per ML9 (F260). Per gli altri progetti il testo dice «non trovato nelle fonti lette». Marcatori tolti in cap. 4, 10, 11, 12.

### A061 · Posizione del Comune di Milano sui data center
- Capitoli: 9, 10
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: risolto
- Serve: atti, dichiarazioni ufficiali o risposte in Consiglio del Comune di Milano (anche su PGT ed ex cotonificio Cederna).
- Assunzione provvisoria: scrivere che nella ricerca non sono stati trovati atti del Comune; non dedurre che non esistano.
- Avanzamento (C9.1): ricerca web senza esito. Tentativo 1 di 3.
- Avanzamento (C9.2): tentativo 2 di 3. Letti tre atti urbanistici del Comune senza riferimenti ai data center; nessuna dichiarazione in ambito trovata; due pagine non leggibili (`client_error`, vedi `fonti/domini_da_approvare.md`).
- Esito (2026-12-08): tentativo 3 di 3. Trovato un solo atto del Comune: la variante parziale alle norme del PGT (avviata a fine 2025, verifica VAS 2026) che secondo Assolombarda esclude logistica, produttivo e data center nel Parco Nord (F254; documento comunale non letto; la stampa parla di Parco Agricolo Sud, perimetro in nota). Nessuna dichiarazione del Comune sui data center in generale o sul Cederna. Testo aggiornato in cap. 9 e 10; marcatori tolti in cap. 9, 10, 12 e introduzione.

### A034 · Recupero del calore: stato dei progetti milanesi
- Capitoli: 4, 10
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: stato di Avalon 3 nel 2026 (F122 è del 2024), accordo A2A-Equinix, quantità effettive, temperature, costi, distanza dalla rete.
- Assunzione provvisoria: presentare le cifre come previsioni dei proponenti [O].
- Aggiornamento (C4.2): Trovato l'accordo A2A-Equinix del 2/7/2026 [F133]; 3,2 MW di Avalon 3 descritti come elettrici solo dalla stampa [F134]. Stato di Avalon 3 nel 2026: non verificato dopo due ricerche. Prossimo tentativo: rapporti di sostenibilità A2A o Retelit 2026; al terzo esito negativo, "non verificato" nel testo. Assunzione: cifre come previsioni dei proponenti [O]; nessun rapporto MWt/MW.
- Esito (2026-12-08): terzo tentativo (ricerca web) senza fonti 2026 sullo stato di Avalon 3: solo annunci 2024 e una presentazione A2A 2025. Come previsto nella voce, nel testo «non verificato» (nota c4-avalon-stato) e cifre dei proponenti come [O]. Marcatori tolti in cap. 4, 10, 11, 12.

### A040 · Convenzione di contabilità delle emissioni elettriche
- Capitoli: 6, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: confermare la convenzione con il testo della guida Scope 2 e lo stato 2026 della revisione.
- Assunzione provvisoria: due grandezze etichettate (per localizzazione e di mercato); scenari per localizzazione con il fattore sul consumato [F135].
- Avanzamento (C6.2): revisione Scope 2 ancora aperta; consultazione prevista nel secondo trimestre 2027 (F148). Non letti gli esiti del workshop del 30/10/2026.
- Esito (2026-12-08): convenzione confermata sul testo della Scope 2 Guidance 2015 (F253): doppio rendiconto obbligatorio, per localizzazione e di mercato, con etichetta. Stato della revisione: nessun testo rivisto pubblicato al 2026-12-08 (pagina delle consultazioni, F253; calendario in F148). Esito del workshop di ottobre e della riunione ISB del 15/12/2026 non disponibili. Marcatori tolti in cap. 6, 11, 12.

### A037 · Riscontro dei punti critici del capitolo 4 sui documenti originali
- Capitoli: 4
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/` o concedere l'accesso web all'attività)
- Stato: risolto
- Serve: unità e base dell'EWIF (F117); direzione del rapporto di consumo e area del dato hyperscale (F129); denominatore del 75,6% (F128); base della soglia di 100 l/s (F121); periodo dei 15 GWh di Avalon 3 (F122).
- Assunzione provvisoria: valori come da schede; limiti dichiarati in `report/capitolo_4/controllo_cifre.md`.
- Tentativi: 1 di 3 (C4.4: WebFetch su arxiv.org per F117, F128, F129 respinto dal sistema di permessi, non aggirato).
- Esito (2026-12-08): riscontro sugli originali di F117, F128, F129, F122 (PDF) e F121 (pagina). Confermati: EWIF di consumo per kWh usato dal centro; direzione consumo/prelievo F129; denominatore del 75,6% (589 combinazioni). Corretti: PUE di F129 per l'aria a secco, che è relativo all'evaporativo (cap. 4 e riga del cap. 11 ricalcolata, C11-tecnologie); dato hyperscale (15 zone climatiche USA). Non indicati nelle fonti: base media/massima della soglia di 100 l/s e periodo dei 15 GWh di Avalon 3 (restano in nota). Dettaglio in report/capitolo_4/controllo_cifre.md.

### A038 · Emissioni totali di gas serra di Lombardia e Italia (denominatore climatico)
- Capitoli: 6, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: totale CO2 equivalente con anno e perimetro (rapporto INEMAR 2023, inventario nazionale e regionale ISPRA).
- Assunzione provvisoria: nessuna quota sulle emissioni regionali finché manca il denominatore; confronto con le emissioni del solo settore elettrico nazionale [F135].
- Nota (C6.3): serve anche il criterio con cui l'inventario lombardo attribuisce le emissioni dell'elettricità.
- Avanzamento (C6.2): Lombardia 2023, 60,5 Mt CO2eq senza LULUCF (F145, report PREAC; INEMAR non letto); Italia 2024 solo arrotondato (F146). Manca il valore esatto nazionale (NID 2026). Tentativo 1 di 3.
- Esito (2026-12-08): totale italiano 2024 dal NID 2026 ISPRA, 363.490 kt CO2eq escluso LULUCF (F252); criterio lombardo dalla tabella 1 del report PREAC (F145): elettricità attribuita ai consumi come emissioni indirette (14,4 Mt su 60,5 nel 2023), industria solo non-ETS. Non indicati il fattore per l'elettricità e il trattamento delle centrali ETS (in nota). Quote sul totale italiano ricalcolate (C6-quote: base 0,023%, massimo 0,10%). Marcatori tolti in cap. 6, 11, 12.

### A043 · Metodo dell'obiettivo PNIEC sulle rinnovabili elettriche
- Capitoli: 6
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: verificare se il 63,4% al 2030 (F138) usa lo stesso metodo delle quote ISPRA 2024 (49,9% della produzione; 40,7% sul consumo finale lordo, F135).
- Assunzione provvisoria: non confrontare le tre quote.
- Esito (2026-12-08): PNIEC 2024 letto [F251]: il 63,4% è la quota FER-E con criteri RED (idro ed eolico normalizzati) sul consumo interno lordo di elettricità, 227,8/359,3 TWh; 37,1% nel 2022. Non confrontabile con il 49,9% ISPRA (quota della produzione); il 40,7% ISPRA è più vicino, normalizzazione non verificata. Capitolo 6 aggiornato.

### A042 · Testo del Regolamento (UE) 2024/573 sui gas fluorurati
- Capitoli: 6, 8
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: disposizioni applicabili ai refrigeratori dei data center (EUR-Lex non letto: permesso non concesso, non aggirato).
- Assunzione provvisoria: citare solo la pagina di sintesi della Commissione [F144].
- Esito (2026-12-08): EUR-Lex risponde 202 senza contenuto sia da qui sia dall'agente web. Divieti per i refrigeratori fissi letti sulla pagina della Commissione [F250]: dal 2027 GWP < 750 oltre 12 kW e < 150 fino a 12 kW; dal 2032 niente gas fluorurati fino a 12 kW. Cap. 6 aggiornato; in nota: testo giuridico e soglie dei controlli delle perdite non verificati.

### A053 · Denominatori economici del capitolo 7
- Capitoli: 7
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: occupati di Milano e Lombardia, PIL, investimenti fissi lordi e bilanci comunali da fonte primaria, per dare un termine di confronto a investimenti, addetti e gettito. Nella stessa verifica: F162 e F172 divergono sull'inclusione dei grandi trasformatori nella rendita IMU.
- Assunzione provvisoria: scrivere "non verificato"; mostrare le due letture sull'IMU come divergenti.
- Nota (C7.4): secondo F172 i grandi trasformatori restano nella rendita; secondo F162 sono tra gli esclusi, mentre restano inclusi impianti elettrici e climatizzazione. Originali non riscontrati (biblus.acca.it e fondazioneifel.it respinti).
- Risposta:
- Avanzamento (2026-12-08): divergenza sui trasformatori chiusa con la circolare 2/E [F238] (esclusi per centrali e stazioni elettriche; cap. 7 aggiornato). Denominatori: il report ISTAT «Conti economici territoriali 2022-2024» (22/12/2025) dà solo variazioni e valori per abitante, non i livelli; da cercare nella banca dati IstatData (PIL, investimenti fissi lordi e occupati per regione e provincia) e nei bilanci comunali (BDAP). Tentativo 1 di 3.
- Avanzamento (2026-12-08, tentativo 2 di 3): PIL lombardo 2024, 505.153 mln EUR [F247], usato nel cap. 7 §7.2 come ordine di grandezza [S, C7-25mld-su-PIL-lombardo]. Mancano ancora: numero di occupati di Lombardia e Città metropolitana (in livelli), investimenti fissi lordi, bilanci comunali. Da provare: banca dati IstatData (forze di lavoro per provincia) e OpenBDAP o OpenCivitas per i bilanci di Rho, Opera, Zibido, Lacchiarella.
- Esito (2026-12-08, tentativo 3): occupati 2025 da Istat [F248] (provincia di Milano 1.569.000, Lombardia 4.567.000; costruzioni 66.000 e 293.000), investimenti fissi lordi 2023 [F249] (Lombardia 101,2 mld EUR, 20,8% dell'Italia), PIL lombardo [F247]. Calcoli C7-K2-addetti-su-occupati-MI, C7-K2-ULA-su-costruzioni, C7-IFL-Lombardia, C7-25mld-su-PIL-lombardo. Capitoli 7, 11, 12 aggiornati; didascalie delle figure 7.1 e 7.3 rinviano al testo. Bilanci comunali: non trovati nelle banche dati Istat, dichiarato «non verificato» in nota.

### A059 · Posizioni dirette su suolo e localizzazione
- Capitoli: 5
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: testi propri recenti di operatori, agricoltori (Coldiretti, CIA), comitati, Legambiente (originale dell'appello di F180) ed enti locali.
- Assunzione provvisoria: attribuire le posizioni riportate dalla stampa come tali.
- Note: C5.2: trovati CIA Lombardia (F192), Legambiente (F193), IDA 2026 (F194), Parco Sud (F187), in parte via stampa. Coldiretti non trovato; originali di CIA e Legambiente non letti.
- Note (C5.4): restano da leggere gli originali di Legambiente, CGIL (dichiarazione all'Ansa riportata da F104) e CIA.
- Risposta:
- Esito (2026-12-08): letti i testi originali della CGIL Lombardia: comunicato congiunto con Legambiente e Ambiente e Lavoro dell'11 maggio [F245] e giudizio CGIL del 28 maggio [F246]; capitolo 5 aggiornato («risibili» resta attribuito alla stampa, F180, perché non compare nell'originale). Non trovati: originali di CIA e di Legambiente da sola (sito di Legambiente Lombardia non raggiungibile da qui), posizione di Coldiretti: dichiarato in nota.

### A049 · Metodo degli studi di impatto italiani (TEHA, IDA)
- Capitoli: 7
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: documenti originali TEHA-A2A e sezione metodologica della ricerca IDA.
- Assunzione provvisoria: presentare PIL e occupazione previsti come [O] dei proponenti degli studi.
- Avanzamento (C7.2): nessun documento originale TEHA-A2A o metodo IDA letto. Tentativo 1 di 3.
- Esito (2026-12-08): metodi letti sui documenti originali. TEHA-A2A (F244): circa 33 occupati per MW IT (diretti, indiretti, indotti) da letteratura, applicati alla capacità al 2035: 77.517 e 152.055 addetti; le percentuali sul PIL sono quote della crescita annua. IDA (F161, sezione 5): diretti 2,1-2,8 FTE/MW (EUDCA), indiretti e indotti da KPMG Irlanda 2026. Cap. 7 note riscritte, calcolo C7-TEHA-MW-impliciti; cap. 12 aggiornato.

### A055 · Consumo di suolo dell'area milanese e dato sui data center
- Capitoli: 5
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: ettari e quota per Città metropolitana e comune di Milano (rapporto SNPA 2025 completo o dati provinciali ISPRA); periodo dei 37 ha dei data center (F175 «nel 2024», F177 «2023-2024»).
- Assunzione provvisoria: usare Lombardia e Italia; dire che il dato milanese non è verificato.
- Note: C5.2: dato di Città metropolitana e comune di Milano non trovato (F185 non lo contiene). La differenza «nel 2024» / «2023-2024» sembra di dicitura (F177 etichetta allo stesso modo il consumo lombardo): da confermare.
- Tentativi (C5.4): per il dato milanese 1 tentativo (F185, pp. 44-45, esito negativo).
- Risposta:
- Esito (2026-12-08): foglio dati SNPA 2025 letto [F243]: Città metropolitana di Milano 50.345 ha consumati (32,0%), +161 ha lordi nel 2023-2024; comune di Milano 10.667 ha (58,7%), lordo 13,1, netto -7,8. Quota della CM sull'incremento lordo lombardo circa 19% [S, C5-CMMI-quota-lordo-lombardo]. Dicitura «nel 2024» / «2023-2024»: stesso periodo (il foglio etichetta 2023-2024 i valori che la sintesi chiama 2024). Capitoli 5, 11 e 12 aggiornati. Restano non indicati il metodo dei 37 ha e la quota dei data center nel consumo milanese.

### A058 · Rumore e calore locale: norme ed evidenze
- Capitoli: 5
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: norma italiana sui limiti acustici citati in F183 (testo primario), un secondo caso di valutazione acustica, studi sul calore locale con misure dell'aria in climi temperati.
- Assunzione provvisoria: presentare F183 e F184 come casi singoli, non generalizzabili.
- Note: C5.2: nessuna fonte nuova.
- Risposta:
- Esito (2026-12-08): norma acustica letta (DPCM 14/11/1997, F241): i limiti della valutazione di Brescia coincidono con tabelle B-C e art. 4. Calore: aggiunto un preprint mondiale sulla temperatura di superficie (F242, stima [O]); nessuno studio con misure dell'aria in clima temperato trovato; nessun secondo caso acustico trovato (dichiarato nei capitoli 5, 11, 12).

### A052 · Agevolazioni: applicabilità ai beni dei data center
- Capitoli: 7
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: testo del DI 7/5/2026 e allegato dei beni [F170]; regime di accise ed energivori per i data center.
- Assunzione provvisoria: descrivere la misura generale senza affermare che si applichi ai data center.
- Esito (2026-12-08): letti i commi 427-429 della L. 199/2025 [F239] e il gruppo IV dell'Allegato IV [F240]: server GPU, HPC, storage e continuità operativa ammessi se interconnessi e destinati a software o beni dell'elenco; beni prodotti in UE/SEE; tetto di 20 mln EUR di investimento; data center e impianti di raffreddamento non nominati. Cap. 7 riscritto con nota; nel cap. 12 il rinvio è sostituito. Non verificati in nota: uso effettivo da parte degli operatori di colocation, regime energivori e accise.

### A022 · Sovranità: dati della PA e CLOUD Act
- Capitoli: 2, 8
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: risolto
- Serve: capacità richiesta dai dati della PA (Polo Strategico Nazionale); applicabilità del CLOUD Act ai diversi tipi di operatore, compresa la colocation; testo integrale di GDPR artt. 44-49 e parti non lette della proposta CADA.
- Assunzione provvisoria: limitarsi a F081, F082, F092-F094 con i limiti dichiarati nelle schede.
- Esito (2026-12-08): GDPR capo V e CADA chiusi con A020; norma vincolante letta (regolamento ACN, F235): dati della PA su infrastrutture nell'UE, non in Italia. Capacità del PSN: nessuna potenza in MW nei documenti pubblici trovati (relazione PEF dei proponenti, F236; brochure del PSN): dichiarato in nota. CLOUD Act e colocation: nessuna fonte giuridica trovata; in nota la lettura del testo (dati sotto disponibilità, custodia o controllo del fornitore, F093) come [S]. Marcatori rimossi dai capitoli 2 e 12.

### A020 · Testi su sovranità e localizzazione dei dati
- Capitoli: 2, 8
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: risolto
- Serve: testo della proposta COM(2026) 502 (F083, letta solo la pagina di sintesi), regolamento ACN sul cloud della PA (pagina AgID non leggibile, non aggirata), GDPR capo V, data della Strategia Cloud Italia (F082).
- Assunzione provvisoria: non attribuire contenuti ai testi non letti; F081 vale solo per i dati non personali.
- Esito (2026-12-08): proposta CADA verificata sul PDF integrale [F094] (artt. 10 e 13 par. 5, considerando 64; «only partially» è nella scheda finanziaria §1.5.3, non nella valutazione d'impatto: testo corretto); capo V del GDPR letto per intero [F092]; data della Strategia Cloud Italia, 7 settembre 2021, dalla pagina del Dipartimento [F082]; regolamento ACN letto [F235]: dati della PA su infrastrutture nell'UE, non in Italia, per tutte le classi. Capitoli 2, 8 e 12 aggiornati. Restano non letti la valutazione d'impatto, gli allegati II-III della CADA e lo stato dell'iter (in nota).

### A013 · Coordinate della documentazione pubblica sul caso Cederna
- Capitoli: 10
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: elenco verificato di dove cercare atti pubblici consultabili da chiunque (albo pretorio, portali regionali e comunali di procedimenti e valutazioni ambientali, verbali di consiglio e commissioni, comunicati dei gestori), con indirizzo e come cercare. L'utente cercherà da sé, se vuole.
- Perché: l'utente non può presentare istanze come portatore di interesse; deve poter consultare comunque ciò che è pubblico (vale per tutta la rassegna dei progetti, non solo per Cederna).
- Assunzione provvisoria: nessuna; ogni indicazione sarà marcata come verificata o "non verificato".

- Avanzamento (R1), coordinate:
  - Regione Lombardia, procedimenti per data center e valutazione ambientale (pagina letta il 2026-12-03; rimanda a legge, DGR e guide, non elenca progetti): https://www.regione.lombardia.it/ambiente-e-territorio/red-procedimenti-autorizzatori-progetti-data-center
  - Regione Lombardia, procedimento unico centri dati (F013).
  - MASE, portale Valutazioni ambientali, https://va.mite.gov.it : una scheda per procedimento (F026-F029); non leggibile con WebFetch, "non verificato" come modalità di consultazione.

- Avanzamento (R3): Regione Lombardia, pagina di presentazione del procedimento unico, con competenza regionale per 50-300 MWt (F043); decreti di nomina dei commissari su presidenza.governo.it, sezione Amministrazione trasparente (F044); documenti MASE raggiungibili come singolo file `va.mite.gov.it/File/Documento/<numero>` (F045) anche quando la scheda del procedimento non si legge; comunicati comunali (F047).
- Esito (2026-12-08): l'elenco richiesto è nel capitolo 10 §10.10, con indirizzo e stato (verificato o non verificato) per ogni canale: portale VA del MASE (schede non leggibili, documenti singoli sì), pagine regionali (F013, F043, F204), Amministrazione trasparente della Presidenza del Consiglio (F044) e comunicati CdM (F225-F229), comunicati MIMIT, siti comunali verificati (Zibido, Rho, Brescia). L'albo pretorio del Comune di Milano resta da verificare sotto A061. Marcatori rimossi dai capitoli 9, 10 e 12.

### A010 · Flessibilità e atti ARERA/MASE
- Capitoli: 3, 8
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: atti del regolatore e del ministero sulla flessibilità del carico e sulle connessioni.
- Assunzione provvisoria: nel capitolo la flessibilità resta un'ipotesi [S] dichiarata.
- Avanzamento (C8.1): nessun atto ARERA o Terna sulle connessioni dei data center identificato (F100 non pertinente); tentativo 1 di 3. Da cercare: DL 21/2026 oltre l'art. 8, proposta di modifica del Codice di Rete.
- Avanzamento (C8.2): delibera ARERA 12/2026/R/eel sulla modulazione dei prelievi, non specifica per data center (F107); proposte di Terna (F105) e IDA (F106) sulle connessioni; DL 21/2026, solo metadati (F108). Non letti: decreto sulla saturazione virtuale annunciato dalla stampa a settembre 2026, articoli del DL 21/2026, delibere ARERA 2026 trovate in ricerca (300, 408, 434). Dossier Camera non accessibile (ROBOTS_UNREACHABLE, non aggirato). Tentativo 2 di 3.
- Esito (2026-12-08): letti nel testo coordinato [F055] l'art. 7 (saturazione virtuale: capacità addizionale per porzione di rete pubblicata da Terna solo per rinnovabili e accumuli; art. 10-bis d.lgs. 190/2024 su allocazione e assegnazione della capacità) e l'art. 8. Terzo tentativo di ricerca: nessun atto ARERA o MASE su flessibilità o connessioni specifico per i data center; unico atto letto resta la delibera 12/2026/R/eel [F107]. Capitolo 8 integrato; nei capitoli 3, 11 e 12 i marcatori sono sostituiti da una nota che dichiara il dato per nodo sui prelievi non pubblicato. I provvedimenti ARERA attuativi dell'art. 7 non sono stati letti (non incidono sui data center).

### A025 · Recepimento, delega al Senato e testi ufficiali del quadro normativo
- Capitoli: 8
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: recepimento italiano dell'art. 12 della direttiva 2023/1791 (FAQ MASE individuata, non letta); stato al Senato e articolato della delega (F098); versione ufficiale e vigente delle linee guida MASE sulla valutazione ambientale (F099); posizioni dirette di operatori (IDA) e di ANCI sul quadro di regole.
- Assunzione provvisoria: dichiarare "non verificato" ciò che non è letto; la delega non è legge vigente.
- Avanzamento (C8.2): recepimento dell'art. 12 individuato nell'art. 16 del DL 131/2024 (F111, lettura parziale; FAQ MASE F109), conversione non letta. Delega: S. 1821, stato noto solo al 26/02/2026 (F110, criteri di delega all'art. 3). Posizioni dirette: IDA (F112), ANCI Lombardia 2025 (F114).
- Esito (2026-12-08, interattivo): (1) art. 16 del DL 131/2024 nel testo vigente dal 15/11/2024 letto su Normattiva [F234]: soglia di 500 kW di potenza IT confermata, rinvio alla definizione del Reg. 1099/2008 come modificato dal Reg. 2024/264. (2) Linee guida MASE: versione ufficiale (DD n. 257 del 2/8/2024) sul portale VA, ancora elencata; testo coincidente con la copia F099 sui punti usati (registro aggiornato). (3) S. 1821: in esame nell'8ª Commissione in sede referente, aggiornamento al 14/10/2026 [F233]. Le posizioni dirette di IDA e ANCI erano già acquisite (F112, F114). Capitoli 8 e 12 aggiornati; marcatori tolti.

### A044 · Fattore di emissione marginale per l'Italia
- Capitoli: 6, 11
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: stima dell'effetto marginale di un nuovo carico sulle emissioni del sistema elettrico italiano (fonte primaria o accademica).
- Assunzione provvisoria: scenari solo con il fattore medio, dichiarato come non marginale.
- Avanzamento (C11.1): trovato un fattore marginale zonale accademico (F218, dati 2018, manoscritto); F219 è attribuzionale. Usabile solo con questi limiti.
- Esito (2026-12-08, interattivo): la stima accademica F218 (Beltrami, Fontini, Giulietti, Grossi; manoscritto accettato, dati 2018) è ora riportata anche nel capitolo 6, che diceva ancora «nessuna fonte»: Italia 0,392 tCO2/MWh, zona Nord 0,202 (trimestri 0,274-0,394), stime solo fossili 0,5-0,65. Il capitolo dichiara che è un solo anno, di breve periodo, e che l'effetto di un nuovo carico resta non verificato. Una stima più recente o di lungo periodo non è stata trovata (una ricerca, 2026-12-08). Marcatori tolti nei capitoli 6, 11 e 12.

### A017 · Definizioni di potenza da fonte primaria
- Capitoli: 1, 3, 10, 11
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: definizioni di potenza IT, potenza totale della struttura, potenza richiesta in connessione, potenza prelevata, potenza termica dei gruppi (MWt). Completa la convenzione A002.
- Assunzione provvisoria: definizioni operative dichiarate come proprie, distinte da quelle delle fonti.
- Avanzamento (C1.2): chiusa in parte: potenza IT installata (F008, F073), disponibile/impegnata/prelevata (F067), connessione (F069, versione 2013), MWt (F068). Restano il TICA, la revisione vigente del Codice di rete e la potenza totale della struttura.
- Note (C9.3): il comunicato F018 appare incoerente (414 MW su 33 impianti attivi darebbero circa 12,5 MW ciascuno, ma riporta una media sotto 10 MW); da controllare in C9.4.
- Esito (2026-12-08, interattivo): letto il Codice di rete completo del 19/10/2021 con glossario di maggio 2021 [F230], edizione più recente trovata (stessa voce nel glossario di marzo 2020): «Potenza di connessione/disponibile in immissione/prelievo: livello di potenza in immissione/prelievo indicato nel contratto di connessione». Le voci del TICA («potenza ai fini della connessione», «potenza in immissione richiesta») riguardano le immissioni, non i prelievi. Nessuna fonte primaria letta (Reg. 2024/1364, Dir. 2023/1791, linee JRC 2025, Codice di rete) definisce la potenza totale della struttura: il libro lo dichiara e usa la propria definizione operativa (A002). Vigenza dell'edizione 2021 dichiarata come non verificata in nota. Marcatori tolti (capitoli 1, 3, 7, 9, 10, 11, 12).

### A050 · Campus K2: cifre divergenti su potenza e addetti
- Capitoli: 7, 10
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: conciliare F169 (giugno 2026) e F025 (agosto 2026): potenza, definizione, addetti e durata del cantiere.
- Assunzione provvisoria: mostrare entrambe le versioni, datate e attribuite al proponente.
- Nota (C7.4): le cifre di agosto sono da riscontrare sulla pagina di F025; gli addetti di agosto stanno nella scheda F169.
- Esito (2026-12-08, interattivo): le cifre di agosto (fino a circa 400 MW, circa 2.000 ULA medie per quattro anni, circa 200 diretti, circa 1.300 nell'indotto) sono riscontrate sulla pagina MIMIT F025, letta il 5/12. Una conciliazione da fonte non esiste: si tratta di due dichiarazioni del proponente a due date, senza definizione dei MW. Gli 8.000 occupati di giugno coincidono con 2.000 ULA × 4 anni [S, C7-K2-cantiere-ULA], indicato in nota come coincidenza compatibile, non come prova. Il libro riporta entrambe le versioni (assunzione resa definitiva); marcatori tolti nei capitoli 7, 9, 10, 11 e 12.

### A016 · Direttiva (UE) 2023/1791 e linee guida JRC: testi non letti
- Capitoli: 1, 4, 8
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: art. 12 della direttiva; PDF JRC "2025 Best Practice Guidelines" (F058, JRC141521). EUR-Lex ha restituito solo metadati; il PDF JRC 2024 è stato rifiutato.
- Assunzione provvisoria: usare il Reg. delegato 2024/1364 (F008) e non attribuire contenuti ai testi non letti.
- Avanzamento (C1.2): Direttiva 2023/1791: letti solo i considerando (F070); art. 2 e 12 non letti. Linee guida JRC ancora non lette. Il Reg. delegato 2024/1364, artt. 1-2, ora letto (F073).
- Avanzamento (C8.1): art. 12 e allegato VII della direttiva 2023/1791 letti (F097); art. 2 e linee guida JRC ancora non letti.
- Esito (2026-12-05, interattivo): art. 2 della direttiva letto su EUR-Lex [F097]: punto 49, «centro dati» come definito nell'allegato A, punto 2.6.3.1.16, del Reg. (CE) 1099/2008, cioè la definizione statistica già letta in F053; entrata in vigore il ventesimo giorno dalla pubblicazione (art. 39). Linee guida JRC 2025 lette [F058]: WUE da rendicontare secondo ISO/IEC 30134-9, nessun dato aggregato, nessuna soglia per «hyperscale». Capitoli 1, 4, 8 e 12 aggiornati; marcatori tolti.

### A027 · Durate effettive dei procedimenti unici
- Capitoli: 8, 10
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: dati su tempi effettivi di autorizzazione, da confrontare con i termini di legge.
- Assunzione provvisoria: riportare solo i termini normativi, dichiarando che le durate effettive non sono note.
- Esito (2026-12-05, interattivo): il dato non esiste ancora. Il procedimento unico (art. 8 DL 21/2026) è in vigore da febbraio 2026; la pagina regionale F013 ha la tabella dei procedimenti in corso con data di avvio, ma nella versione letta non mostra righe né date di conclusione. Il libro dice già che le durate non sono note: marcatori tolti, aggiunta nota nel capitolo 8. Da riaprire quando ci saranno procedimenti conclusi.

### A026 · VIA statale e procedimento unico regionale tra 150 e 300 MWt
- Capitoli: 8
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: come si coordinano la VIA statale (oltre 150 MWt, F099) e il procedimento unico con AIA regionale (50-300 MWt, F013, F043).
- Assunzione provvisoria: segnalare il punto come non chiarito dalle fonti lette.
- Aggiornamento (C8.4): il punto va esteso a 50-300 MWt: secondo F099 anche la verifica di assoggettabilità (50-150 MWt) è di competenza statale.
- Esito (2026-12-05, interattivo): le linee di indirizzo approvate con DGR XII/6646 [F225] riassumono le competenze per soglia di potenza termica dei gruppi elettrogeni: 50-150 MWt AIA e procedimento unico regionali, verifica di assoggettabilità a VIA del MASE; 150-300 MWt AIA regionale, VIA del MASE; oltre 300 MWt AIA statale. L'AIA determina l'autorità competente per l'intero procedimento; la documentazione VIA va trasmessa contestualmente sulla piattaforma del MASE; termini di VIA dimezzati (art. 8, c. 4, DL 21/2026, F055). Sotto 50 MWt il procedimento unico non si applica. Capitoli 8 e 12 aggiornati.

### A014 · Atti sui programmi strategici (Vantage e altri)
- Capitoli: 10
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: risolto
- Serve: data del decreto di nomina del commissario Vantage (F044); atto che include Tavazzano nel programma (F025 lo cita, F044 no); date delle delibere per Amazon, EdgeConneX ed Equinix.
- Assunzione provvisoria: citare comuni e importi come nel comunicato F025 e segnalare la differenza con F044.
- Nota (C7.4): anche il conteggio dei sette programmi e «oltre 25 mld» dipendono da un'aggiunta alla scheda F025 non riscontrata.
- Nota (C10.4): conferme parziali da altre schede (Amazon a Rho/Pero e Zibido F046; Equinix e Trino F039; Trino F036; siti Vantage F044; Tavazzano e Bertonico strategici F032; Rho/Pero richiamato all'art. 13 DL 104/2023 da F174). Senza conferma esterna: 8 mld Vantage, circa 3 mld e siti di Opera e Pieve Emanuele per EdgeConneX, numero dei programmi e totale. Dettaglio in `report/capitolo_10/controllo_cifre.md`.
- Esito (2026-12-05, interattivo): la pagina MIMIT F025 (4/8/2026) contiene davvero l'elenco dei sette programmi per oltre 25 mld, con comuni e importi (Amazon 1,2; Vantage 8 con Tavazzano; EdgeConneX circa 3 a Opera, Pieve Emanuele/Fizzonasco e Bertonico; Equinix circa 4; Techbau circa 4; K2 5,3; Sulcis 1,49): l'integrazione della scheda è riscontrata. Date delle delibere da comunicati ufficiali: Amazon 29/11/2024 [F228]; Vantage 2/10/2025 [F044] ed estensione a Tavazzano 4/6/2026 [F226]; EdgeConneX 14/5/2026 [F227]; Equinix e Trino 24/7/2026 [F229]. Il decreto F044 non riporta la propria data (firma digitale; premesse fino al 17/3/2026): data lasciata vuota. Decreti di nomina per gli altri programmi non trovati nella pagina della Presidenza (5/12/2026): dichiarato nel capitolo 10 senza marcatore. Capitoli 2, 7, 9, 10, 12 aggiornati.

### A008 · Approvazione delle linee di indirizzo regionali (F014)
- Capitoli: 8, 9
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: risolto
- Serve: verificare se e quando sono state approvate.
- Assunzione provvisoria: presentarle come "non verificate" finché manca la conferma.
- Avanzamento (C8.1): approvate con DGR XII/6646 del 3/8/2026, BURL SO n. 35 del 28/8/2026, secondo ANCE (F102, F103). Manca il riscontro su BURL o Regione: citare come [D da fonte secondaria]. Da correggere nel capitolo 3 in revisione del libro.
- Esito (2026-12-05, interattivo): la pagina regionale F013 elenca la DGR n. 6645 e la DGR n. 6646 del 3/8/2026 (linee di indirizzo, art. 4, c. 8, L.R. 11/2026), pubblicate sul BURL SO n. 35 del 28/08/2026, e la DGR n. 6814 del 28/9/2026 (BURL n. 40 dell'1/10/2026), e ne allega i testi. Delibera e linee approvate lette per passi mirati [F225]: i contenuti citati nel libro (studio di fattibilità sul recupero del calore, 60 giorni per l'istruttoria, dieci mesi dalla verifica di completezza prorogabili di tre, opere di rete escluse) coincidono con la bozza F014. Capitoli 3, 4, 8, 9 e 12 aggiornati; marcatori tolti.

### A015 · Testi ufficiali di L.R. Lombardia 11/2026 e art. 8 del DL 21/2026
- Capitoli: 1, 8, 9
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire i PDF in `fonti/forniti/`)
- Stato: risolto
- Serve: BURL n. 23 del 5/6/2026 (definizione e soglie 5/10/50/300 MW, oggi solo da F054) e conferma che l'art. 8 letto in F055 appartiene al DL 21/2026.
- Assunzione provvisoria: citare le soglie solo come riportate da un commento legale, non come testo di legge.
- Avanzamento (C1.2): BURL non letto (normelombardia rifiuta la richiesta, non aggirato). Punto principale ora: la grandezza delle soglie 5/10/50 MW, potenza termica dei gruppi secondo F054, "potenza di connessione" secondo F071; i 300 MW compaiono solo in F054. Parametro centrale per i capitoli 1, 8, 10. Art. 8 del DL 21/2026: attribuzione confermata solo da un commento legale non registrato (LCA, marzo 2026), testo GU non riletto. Tentativi: 2 di 3. Se il terzo fallisce: serve il PDF del BURL n. 23 del 5/6/2026 in `fonti/forniti/`.
- Avanzamento (C8.2): la pagina GU (F108) riporta la conversione del DL 21/2026 con L. 49/2026; testo di conversione non letto.
- Aggiornamento (C8.4): l'attribuzione dell'art. 8 al DL 21/2026 è confermata anche da F013, oltre che dal commento legale; il testo di legge resta non letto. Restano aperti BURL e grandezza delle soglie.
- Avanzamento (C7.2): copia non ufficiale della L.R. 11/2026 [F173]: numerazione delle maggiorazioni e della soglia di 10 MW diversa da un commento di terzi; confermare sul BURL.
- Nota (C5.4): la «DGR 6332/2026» della scheda F173 non compare nella copia della legge (riscontro mirato); le delibere attuative sono note solo da ANCE [F102]: DGR XII/6645 e XII/6646 del 3/8/2026, BURL n. 35 del 28/8/2026, da verificare sul BURL. La copia indica in calce la deliberazione consiliare n. XII/1532 del 26/05/2026; il voto era annunciato per il 12/05 [F180]: causa dello slittamento non indicata.
- Esito (2026-12-05, interattivo): testo ufficiale trovato come allegato della pagina regionale F013: fascicolo del BURL, Supplemento n. 23 del 5/6/2026 [F224]. Le soglie di 5, 10 e 50 MW sono di potenza richiesta di connessione (art. 5, cc. 1 e 7); la potenza termica dei gruppi elettrogeni è solo un parametro indicativo (art. 5, c. 5); non c'è una soglia di 300 MW. Le soglie del c. 7 si riducono della potenza del fotovoltaico in sito (c. 12). La numerazione coincide con la copia F173. L'art. 8 del DL 21/2026 è confermato dal testo coordinato in GU (F055, rubrica «Procedimento unico...», durata massima di dieci mesi) e dalla legge regionale stessa (art. 5, c. 5). Capitoli 1, 3, 4, 5, 7, 8, 9, 12 e introduzione aggiornati; marcatori tolti.

### A006 · Punta di carico 2026 e valori della Lombardia
- Capitoli: 3
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: la punta annuale 2026 (usata quella di luglio) e la discordanza sulla Lombardia (46 o 49 GW ad agosto 2026) da fonte primaria.
- Assunzione provvisoria: indicare entrambi i valori con la fonte.
- Esito (2026-12-05, interattivo): il testo usa la punta di luglio 2026 (57,94 GW, F023) dichiarandola mensile, con nota in ogni capitolo; la punta annuale 2026 sarà pubblicata da Terna solo nel 2027 (dati statistici annuali). Marcatori A006 tolti (14). La parte sui valori lombardi delle richieste (46 o 49 GW) è una questione di serie delle richieste e passa ad A007.

### A062 · Date e testate mancanti nel registro delle fonti
- Capitoli: tutti (bibliografia finale)
- Tipo: non bloccante
- Chi: agente
- Stato: risolto
- Serve: completare `data_pubblicazione` (e per la stampa la testata in `ente`) per le 38 fonti senza data (per esempio F006, F014, F026-F029, F034, F038, F044, F047, F050, F061, F068, F071, F082, F085, F090, F095, F098, F105, F106, F109, F117, F128, F131, F140, F141, F144-F146, F153, F162, F170, F178, F181, F182, F185, F199; 5 sono articoli di stampa). Prima dalle schede in `fonti/schede/`, poi con una WebFetch mirata solo se il dominio non è in `fonti/domini_da_approvare.md` come "da approvare".
- Perché: i riferimenti nelle note del PDF sono costruiti dal registro (`scripts/riferimenti.py`: ente, titolo, data); senza data compare "senza data".
- Assunzione provvisoria: nelle note e nella bibliografia la fonte appare con "senza data"; nessuna data dedotta.
- Esito (2026-12-05, interattivo): date aggiunte per F090, F117 e F128 dai metadati delle pagine; «non indicata» normalizzato a vuoto (F211, F212, F215, F221). Per le altre 35 fonti la data non compare nel documento letto (schede) oppure la pagina non è raggiungibile (DatacenterDynamics 403: F006, F050, F061; Unione Sarda 404: F038). Restano «senza data» nelle note, come da assunzione; le testate della stampa erano già in `ente`. Chiusa: altre date richiederebbero deduzioni.

### A001 · Dati del sito ex cotonificio Cederna (riformulata)
- Risposta (2026-12-03): l'utente non può chiedere l'accesso agli atti; invece del caso d'uso con dati del sito, raccogliere le notizie di stampa sullo stato di avanzamento o indicare coordinate di altra documentazione. Poi: invece di Cederna, una rassegna dei progetti previsti con stato di avanzamento.
- Applicata: sostituita da A012 (rassegna dei progetti) e A013 (coordinate); il capitolo 10 diventa la rassegna.
- Stato: risolto

### A002 · Convenzione di potenza per tutto il libro
- Risposta (2026-12-03): confermata l'assunzione provvisoria. Riportare sempre due grandezze etichettate (potenza IT e potenza di prelievo) e dichiarare la definizione usata da ciascuna fonte.
- Stato: risolto

### A003 · Denominatore di riferimento per le quote di consumo
- Risposta (2026-12-03): rispetto alla Lombardia. Il dato primario è cercato in A009; l'Italia resta come termine di confronto secondario.
- Stato: risolto

### A004 · Misura del consumo di quota del piano
- Risposta (2026-12-03): non necessaria; consumo di quota molto basso finora. Si aumenta la frequenza dei lanci (ogni 30 minuti) e si usa il modello Opus 5.5 dove dà valore aggiunto (vedi CLAUDE.md). Continuare ad annotare il modello usato.
- Stato: risolto

### A029 · Definizioni di prelievo, consumo e WUE
- Capitoli: 4, 10, 11
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: testo ufficiale di EN 50600-4-9 o ISO/IEC 30134-9 (oggi solo anteprima, F115); definizione normativa di prelievo. La pagina ISO è stata bloccata dai permessi, non aggirata.
- Assunzione provvisoria: definizioni operative di F117 e F115, dichiarate; WIN del Reg. 2024/1364 (F008) tenuto distinto.
- Aggiornamento (C4.2): Serve: PDF di EN 50600-4-9 o ISO/IEC 30134-9 in `fonti/forniti/`. Assunzione provvisoria: definizioni di F117; WUE di consumo [F115] e WUE in ingresso [F008] tenuti distinti; la definizione di F127 non si usa.
- Risposta (2026-12-05, utente, in chat): le copie della norma sono a pagamento e non si acquistano. Restano le definizioni operative dichiarate (F117, F115) con nota.

### A065 · Convenzione unica di sito e fattore di utilizzo per gli scenari
- Capitoli: 3, 4, 11
- Tipo: non bloccante
- Chi: agente (l'utente può correggere)
- Stato: risolto
- Serve: un solo sito di riferimento e una sola definizione di utilizzo tra i capitoli.
- Assunzione provvisoria: sito del capitolo 3 (50-75-140 MW IT; utilizzo 0,3-0,5-1,0; PUE 1,10-1,30-1,54, `scenari/pilota_energia.json`); moduli del capitolo 4 letti per MW IT; utilizzo = energia IT annua / (carico IT × 8.760); nei JSON la chiave è `base`.
- Esito (C11.3): convenzione applicata in `scripts/scenari_capitolo_11.py` e nei JSON (chiave `base`, definizione di utilizzo nel capitolo 4). Per la bozza del capitolo 11 non servono marcatori. L'utente può correggere.

### A066 · Griglia su frazioni realizzate delle richieste di connessione
- Capitoli: 11, 12
- Tipo: non bloccante
- Chi: umano
- Stato: risolto
- Serve: scelta se mostrare scenari «se si realizzasse una frazione delle richieste di connessione», dato che le frazioni non hanno fonte (unico dato osservato: quota in realizzazione o in esercizio a fine 2024, F012).
- Assunzione provvisoria: griglia mostrata come [S] dichiarata, senza valore centrale, confrontata con la punta di domanda (F023).
- Risposta (2026-12-05, utente): «decidi tu». Decisione dell'agente: si conferma l'assunzione provvisoria. La griglia resta come [S] dichiarata, senza valore centrale, confrontata con la punta di domanda [F023]; una nota dice che le frazioni sono ipotesi senza fonte e che l'unico dato osservato è la quota in realizzazione o in esercizio a fine 2024 [F012]. Motivo: mostra l'ordine di grandezza senza suggerire una previsione. In ASM-1 i marcatori A066 si sostituiscono con questa nota.

### A067 · Scelte editoriali del capitolo 11
- Capitoli: 11
- Tipo: non bloccante
- Chi: umano (l'agente porta le domande nel riepilogo di chiusura, C11.6)
- Stato: risolto
- Serve: (1) nel §11.10 la lettura «di rischio» sui consumi non cita attori, quella «gestibile» ne cita due: cercare una posizione [O] nei capitoli precedenti? (2) le posizioni riportate dalla stampa vanno sempre etichettate «[O via stampa]»? (3) togliere il paragrafo iniziale «Bozza del...» nella versione finale?
- Assunzione provvisoria: testo invariato su tutti e tre i punti; in C11.6 l'agente può chiudere il punto 1 se una posizione già schedata esiste nei capitoli precedenti, senza fonti nuove.
- Esito (C11.6, 2026-12-05): punto 1 chiuso: aggiunta in §11.10 la posizione di un comitato sui consumi (F016, già usata nel §3.7), con nota. Restano all'utente i punti 2 e 3, inviati nel riepilogo di chiusura.
- Risposta (2026-12-05, utente, in chat): (2) sempre «via stampa»: conta che l'espressione sia sempre la stessa; (3) togliere la riga «Bozza del...». Punto 1 già chiuso in C11.6.
- Esito (2026-12-05, ASM-2): «via stampa» uniforme (vocabolario di sette etichette, `report/assemblaggio/asm2_compiti.md` §1); righe «Bozza del…» tolte da tutti i capitoli.

### A069 · Scelte editoriali del capitolo 12
- Capitoli: 12 (punti 3-5: anche 11 e gli altri capitoli)
- Tipo: non bloccante
- Chi: umano (l'agente porta le domande nel riepilogo di chiusura, C12.4)
- Stato: risolto
- Serve: (1) cinque righe della Tabella 12.2 hanno condizioni «regge se» ricavate dal capitolo 12, non formulate dai capitoli di origine: tenerle come [S] o scrivere «non formulate dal capitolo»? (2) le 15 note che rinviano ad A068 descrivono divergenze interne: toglierle dopo l'allineamento? (3) allineare apertura e §11.10 del capitolo 11 («Il singolo sito pesa poco») alla formulazione con le quote del §12.8? (4) usare ovunque «via stampa» e «via fonte secondaria»? (5) togliere da tutti i capitoli la riga «Bozza del...» (vedi A067, punto 3)?
- Assunzione provvisoria: (1) restano [S] con nota `c12-condizioni-ricavate`; (2) restano finché A068 è aperta; (3), (4), (5) si applicano in assemblaggio come indicato in `report/capitolo_12/revisione.md`.
- Invio (C12.4, 2026-12-05): domande portate nel riepilogo di chiusura insieme a A064 e A063; in attesa di risposta.
- Risposta (2026-12-05, utente, in chat): (1) restano [S]; (2) «non so»: vale l'assunzione provvisoria (le note restano finché A068 è aperta; dopo l'allineamento l'agente valuta caso per caso e lo scrive nel rapporto); (3) decide l'agente; (4) sempre «via stampa» (e «via fonte secondaria»), espressione uniforme; (5) togliere da tutti i capitoli la riga «Bozza del...».
- Esito (2026-12-05, ASM-1 e ASM-2): (1) condizioni ricavate restano [S]; (2) note A068 riscritte o tolte in ASM-1; (3) «pesa poco» del cap. 11 e «frazione piccola» del §12.4 riformulati con le quote; (4) vocabolario unico; (5) righe «Bozza del…» tolte.

## Verifiche di piattaforma (non sono punti del libro)

Cosa succede a un lancio a budget esaurito, se un'attività si può collegare a un Project, il massimo di esecuzioni del piano Pro e il modello effettivo dei sotto-agenti: vedi `report/rapporto_finale_pilota.md`.
