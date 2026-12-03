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

(nessuno al momento)

## Chiudibili dall'agente

### A012 · Stato di avanzamento del progetto Cederna dalla stampa
- Capitoli: 10, 11
- Tipo: bloccante per il capitolo 10
- Chi: agente (nessun dato dall'utente: non può fare accesso agli atti)
- Stato: agente
- Serve: raccogliere le notizie di stampa e le comunicazioni pubbliche sullo stato del progetto (proponente, potenza dichiarata, autorizzazioni, posizioni di comuni e comitati), con data e testata, distinguendo fatti [D via stampa] da posizioni [O].
- Perché: sostituisce la raccolta dei dati dal sito (A001, risolta con questa riformulazione). Il capitolo 10 diventa una cronologia documentata, non uno scenario sul sito reale.
- Assunzione provvisoria: nessuna cifra sul sito reale se non attribuita a una testata; gli scenari del capitolo 11 restano su un sito ipotetico con intervalli [S].

### A013 · Coordinate della documentazione pubblica sul caso Cederna
- Capitoli: 10
- Tipo: non bloccante
- Chi: agente
- Stato: agente
- Serve: elenco verificato di dove cercare atti pubblici consultabili da chiunque (albo pretorio, portali regionali e comunali di procedimenti e valutazioni ambientali, verbali di consiglio e commissioni, comunicati dei gestori), con indirizzo e come cercare. L'utente cercherà da sé, se vuole.
- Perché: l'utente non può presentare istanze come portatore di interesse; deve poter consultare comunque ciò che è pubblico.
- Assunzione provvisoria: nessuna; ogni indicazione sarà marcata come verificata o "non verificato".

### A005 · Modifiche regionali del 30/11/2026 sul BURL
- Capitoli: 3, 8, 9
- Tipo: non bloccante
- Chi: agente (se fallisce: umano, fornire il PDF in `fonti/forniti/`)
- Stato: agente
- Serve: il testo delle modifiche, non trovato nel pilota.
- Assunzione provvisoria: non citarle come fatto; riportarle solo se attribuite a una fonte.

### A006 · Punta di carico 2026 e valori della Lombardia
- Capitoli: 3
- Tipo: non bloccante
- Chi: agente
- Stato: agente
- Serve: la punta annuale 2026 (usata quella di luglio) e la discordanza sulla Lombardia (46 o 49 GW ad agosto 2026) da fonte primaria.
- Assunzione provvisoria: indicare entrambi i valori con la fonte.

### A007 · Cifra di 95 GW senza fonte primaria
- Capitoli: 3, 9
- Tipo: non bloccante
- Chi: agente
- Stato: agente
- Serve: una fonte primaria; il valore viene da stampa (F006).
- Assunzione provvisoria: non usarla come dato; riportarla solo come [O] attribuita.

### A008 · Approvazione delle linee di indirizzo regionali (F014)
- Capitoli: 8, 9
- Tipo: non bloccante
- Chi: agente (se fallisce: umano)
- Stato: agente
- Serve: verificare se e quando sono state approvate.
- Assunzione provvisoria: presentarle come "non verificate" finché manca la conferma.

### A009 · Consumo reale italiano e denominatore elettrico Milano/Lombardia
- Capitoli: 3, 6, 11
- Tipo: non bloccante
- Chi: agente
- Stato: agente
- Serve: dati primari (gestori di rete, regolatore, statistiche) per il consumo elettrico complessivo di Italia, Lombardia e, se esiste, Milano. Alimenta A003.
- Assunzione provvisoria: nessuna quota senza denominatore con fonte.

### A010 · Flessibilità e atti ARERA/MASE
- Capitoli: 3, 8
- Tipo: non bloccante
- Chi: agente
- Stato: agente
- Serve: atti del regolatore e del ministero sulla flessibilità del carico e sulle connessioni.
- Assunzione provvisoria: nel capitolo la flessibilità resta un'ipotesi [S] dichiarata.

### A011 · Documenti diretti dei comitati e delle associazioni
- Capitoli: 9
- Tipo: non bloccante
- Chi: agente (se non pubblici: umano)
- Stato: agente
- Serve: comunicati, osservazioni e petizioni dalle fonti dirette, non solo dalla stampa.
- Perché: nel pilota le posizioni dei proponenti hanno fonti dirette, quelle dei comitati vengono da articoli: squilibrio da correggere.
- Assunzione provvisoria: attribuire come [O] con la testata come fonte e dichiararlo.

## Risolti

### A001 · Dati del sito ex cotonificio Cederna (riformulata)
- Risposta (2026-12-03): l'utente non può chiedere l'accesso agli atti; invece del caso d'uso con dati del sito, raccogliere le notizie di stampa sullo stato di avanzamento o indicare coordinate di altra documentazione.
- Applicata: sostituita da A012 (stampa) e A013 (coordinate); il capitolo 10 diventa una cronologia documentata.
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

## Verifiche di piattaforma (non sono punti del libro)

Cosa succede a un lancio a budget esaurito, se un'attività si può collegare a un Project, il massimo di esecuzioni del piano Pro e il modello effettivo dei sotto-agenti: vedi `report/rapporto_finale_pilota.md`.
