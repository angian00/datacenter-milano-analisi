# Punti aperti

Elenco unico di ciò che manca o non è confermato. Si aggiorna a ogni blocco. Origine: rapporto finale del pilota (`report/rapporto_finale_pilota.md`).

## Come funziona

- Ogni voce ha un ID (`A001`, `A002`, ...). Nel testo, un'affermazione che dipende da un punto non risolto porta il marcatore `⟦DA CONFERMARE: A012⟧`.
- `python3 scripts/controlla_aperti.py` elenca i marcatori. Con `--blocca` esce con errore se ne restano: va eseguito prima di generare PDF e Artifacts.
- **Chi**: `agente` = l'agente prova da solo (altre fonti primarie, al massimo 3 tentativi, poi passa a `umano`); `umano` = serve una persona.
- **Tipo**: `bloccante` (il capitolo che ne dipende non si può chiudere senza risposta) o `non bloccante` (si prosegue con l'assunzione provvisoria indicata).
- **Stato**: `agente` o `umano` (in attesa di chi è indicato) → `risposto` (l'umano ha risposto, l'agente deve applicare) → `risolto`.
- Risposte: scrivile sotto la voce, nel campo "Risposta", oppure dillo in chat. I documenti vanno in `fonti/forniti/` citando l'ID della voce.

## Richiedono un umano (in ordine di priorità)

### A001 · Dati del sito ex cotonificio Cederna
- Capitoli: 10, 11
- Tipo: bloccante
- Chi: umano
- Stato: umano
- Serve: proprietà, superficie, stato autorizzativo, eventuale progetto proposto (potenza, raffreddamento, allacciamento) e i documenti pubblici o gli atti disponibili.
- Perché: il capitolo 10 e gli scenari del capitolo 11 dipendono da questi parametri. Alcuni atti hanno tempi lunghi (per esempio un accesso agli atti): conviene chiederli subito.
- Assunzione provvisoria: il sito è trattato come caso ipotetico con intervalli di parametri dichiarati [S]; nessun dato attribuito al sito reale.
- Risposta:

### A002 · Convenzione di potenza per tutto il libro
- Capitoli: 3, 4-11
- Tipo: bloccante per il capitolo 11; non bloccante prima
- Chi: umano
- Stato: umano
- Serve: scegliere quale grandezza usare come riferimento: potenza IT, potenza di prelievo (con PUE) o potenza richiesta in connessione.
- Perché: il capitolo 3 cita cifre con definizioni diverse; senza una convenzione unica i capitoli non sono confrontabili.
- Assunzione provvisoria: riportare sempre due grandezze etichettate (potenza IT e potenza di prelievo) e dichiarare la definizione usata da ciascuna fonte.
- Risposta:

### A003 · Denominatore di riferimento per le quote di consumo
- Capitoli: 3, 6, 11
- Tipo: non bloccante
- Chi: umano (decisione); i dati li cerca l'agente in A009
- Stato: umano
- Serve: decidere se le quote si calcolano rispetto a Milano, alla Lombardia o all'Italia.
- Perché: il capitolo 3 non ha un denominatore elettrico per Milano e Lombardia; la quota dipende dalla scelta.
- Assunzione provvisoria: mostrare entrambe le quote (Lombardia e Italia) con la fonte del denominatore.
- Risposta:

### A004 · Misura del consumo di quota del piano
- Capitoli: tutti (decide il ritmo del libro)
- Tipo: non bloccante
- Chi: umano
- Stato: umano
- Serve: leggere in Impostazioni > Utilizzo la percentuale di sessione e di settimana prima e dopo il prossimo capitolo.
- Perché: nel pilota non è stato misurato; senza questo dato non si sa se il libro entra nel budget.
- Assunzione provvisoria: stima [S] in `scenari/stima_libro.json` (63-103 esecuzioni e 4,4-9,9 milioni di token di sotto-agenti, base di un solo capitolo).
- Risposta:

## Chiudibili dall'agente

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

(nessuno)

## Verifiche di piattaforma (non sono punti del libro)

Cosa succede a un lancio a budget esaurito, se un'attività si può collegare a un Project, il massimo di esecuzioni del piano Pro e il modello effettivo dei sotto-agenti: vedi `report/rapporto_finale_pilota.md`.
