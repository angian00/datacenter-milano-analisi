# Regole di lavoro del repository

Progetto: analisi evidence-based sui data center in Italia e a Milano (vedi `PROGETTO.md`).
Lingua di tutti i testi: italiano. Ogni esecuzione parte da zero: lo stato vive nei file, non nel contesto.

## Protocollo di ogni esecuzione

1. Leggi `STATO.md` e `APERTI.md`: applica le voci con stato `risposto` (poi portale a `risolto`) e leggi i file nuovi in `fonti/forniti/`. Esegui **un solo blocco** di lavoro: quello indicato in "Prossimo blocco".
2. Rispetta i tetti: al massimo 10 fonti nuove per esecuzione, al massimo 3 sotto-agenti in parallelo, nessuna rilettura di fonti già schedate.
3. Prima di terminare (o se il budget sta finendo): aggiorna `STATO.md`, scrivi un rapporto breve in `report/avanzamento/AAAA-MM-GG-HHMM.md`, fai commit e push su `main`.
4. Se un blocco resta a metà, salva un checkpoint esplicito in `STATO.md` (cosa è fatto, cosa manca). L'esecuzione successiva riparte da lì.
5. Non cancellare né riscrivere lavoro già consolidato senza motivarlo nel rapporto.

## Economia di token

- Il contesto principale non legge mai fonti grezze. Ogni fonte passa da `scripts/estrai_testo.py` e `scripts/riduci_testo.py`, oppure da un sotto-agente che restituisce una **scheda** strutturata (massimo 300 parole, con ID fonte).
- Il coordinatore legge solo schede (`fonti/schede/`), mai il testo completo.
- Le pagine web si leggono con WebFetch e un prompt mirato (estrai solo dati, definizioni e posizioni rilevanti), non intere.
- `fonti/raw/` e `fonti/testo_completo/` non vanno in git (diritti d'autore, dimensioni).
- Se un compito è ripetitivo o meccanico, scrivi uno script in `scripts/` invece di ripeterlo a mano nel contesto.

## Modelli per sotto-agente (se disponibili sul piano)

- Estrazione, normalizzazione, schede di fonte: modello piccolo e veloce.
- Sintesi di capitolo, confronto tra fonti, controllo delle cifre: modello intermedio.
- Impostazione degli scenari quantitativi, bilanciamento delle tesi opposte, revisione finale: modello più forte, solo in questi punti.
- Decisione dell'utente (2026-12-03): il budget non è un vincolo stretto; usare il modello Opus 5.5 (`opus`) dove dà valore aggiunto: sintesi di capitolo, confronto tra fonti con posizioni opposte, controllo delle cifre sui punti critici, scenari, revisione. Estrazione e schede restano sul modello piccolo. Il coordinatore dei lanci pianificati resta Sonnet 5.5.
- Se un modello non è disponibile o rifiuta, scala al successivo disponibile e annotalo nel rapporto. Annota sempre il modello usato per ogni fase in `STATO.md`.

## Regole sulle prove

- Ogni affermazione quantitativa rimanda a un ID in `fonti/registro.csv` (formato `[F012]`). Niente cifre senza fonte.
- Etichetta ogni affermazione: **[D]** dato verificato su fonte, **[S]** stima o calcolo proprio (con formula e parametri in `scenari/`), **[O]** opinione di un attore, attribuita.
- Distingui il tipo di fonte: primaria (enti, gestori, atti), accademica, stampa, advocacy a favore, advocacy contro. Le fonti di parte si usano per le posizioni, non per i dati, salvo conferma da fonte primaria.
- Dai sempre l'unità e un termine di confronto con denominatore (per esempio MW rispetto al carico di una rete o di una città, non una cifra isolata).
- Riporta incertezza come intervalli o scenari, non come numeri puntuali, quando i dati lo richiedono.
- Se una fonte non è accessibile o un dato non si trova, scrivilo ("non verificato"). Non inventare e non completare a memoria.
- Presenta la versione migliore di ciascuna posizione prima di valutarla.

## Artifici retorici da evitare

Aggettivi valutativi non supportati ("enorme", "devastante", "rivoluzionario"), appelli all'emozione, falsi dilemmi, selezione di dati favorevoli, cifre senza denominatore, "fino a" e "oltre" senza base, attribuzione di intenzioni, analogie al posto di prove, autorità citata senza contenuto verificabile.

## Punti aperti e interventi umani

- `APERTI.md` è l'unico elenco dei punti aperti. Ogni voce ha ID, tipo (bloccante o non), chi (agente o umano), assunzione provvisoria e stato.
- Prima di passare una voce all'umano, prova a chiuderla da solo: altre fonti primarie, al massimo 3 tentativi. Solo ciò che richiede una persona (scelte editoriali, documenti non accessibili, misure sul suo account). Il caso Cederna si tratta solo con fonti pubbliche e stampa (l'utente non può chiedere accessi agli atti) va a stato `umano`.
- Non fermare mai il lavoro per un punto aperto. Prosegui con l'assunzione provvisoria scritta nella voce e marca nel testo ogni affermazione che ne dipende con `⟦DA CONFERMARE: Axxx⟧` (un marcatore per ID). Una voce bloccante ferma solo il capitolo che ne dipende: passa a un altro capitolo.
- Apri subito, non a fine capitolo, le voci a lunga latenza (ricerche lunghe di documenti pubblici) e quelle che fissano parametri o convenzioni centrali (definizione di potenza, denominatore).
- Prima di generare PDF o Artifacts esegui `python3 scripts/controlla_aperti.py --blocca`: se fallisce, non generare. Il controllo segnala anche marcatori con ID sconosciuto o già risolto.
- Notifiche all'utente (SendUserMessage): subito solo per voci bloccanti nuove; per il resto un riepilogo di una pagina a fine capitolo, con al massimo 5 domande in ordine di impatto.
- I documenti forniti dall'utente stanno in `fonti/forniti/` (vedi `fonti/forniti/LEGGIMI.md`).

## Git

Commit piccoli e frequenti, messaggi in italiano, push su `main`. Gli script restano in `scripts/` con in testa un commento che dichiara scopo, input e output.
