# Regole di lavoro del repository

Progetto: analisi evidence-based sui data center in Italia e a Milano (vedi `PROGETTO.md`).
Lingua di tutti i testi: italiano. Lo stato del lavoro vive nei file (`STATO.md`, `APERTI.md`), non nel contesto.

## Modo di lavorare

1. All'inizio di una sessione leggi `STATO.md` e `APERTI.md`: applica le voci con stato `risposto` (poi portale a `risolto`) e leggi i file nuovi in `fonti/forniti/`.
2. Al massimo 3 sotto-agenti in parallelo; nessuna rilettura di fonti già schedate.
3. A fine lavoro: aggiorna `STATO.md`, scrivi un rapporto breve in `report/avanzamento/AAAA-MM-GG-HHMM.md`, fai commit e push su `main`.
4. Non cancellare né riscrivere lavoro già consolidato senza motivarlo nel rapporto.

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
- Decisione dell'utente (2026-12-03): il budget non è un vincolo stretto; usare il modello Opus 5.5 (`opus`) dove dà valore aggiunto: sintesi di capitolo, confronto tra fonti con posizioni opposte, controllo delle cifre sui punti critici, scenari, revisione. Estrazione e schede restano sul modello piccolo.
- Se un modello non è disponibile o rifiuta, scala al successivo disponibile e annotalo nel rapporto. Annota sempre il modello usato per ogni fase in `STATO.md`.

## Regole sulle prove

- Ogni affermazione quantitativa rimanda a un ID in `fonti/registro.csv` (formato `[F012]`). Niente cifre senza fonte.
- Etichetta ogni affermazione: **[D]** dato verificato su fonte, **[S]** stima o calcolo proprio (con formula e parametri in `scenari/`), **[O]** opinione di un attore, attribuita.
- Distingui il tipo di fonte: primaria (enti, gestori, atti), accademica, stampa, advocacy a favore, advocacy contro. Le fonti di parte si usano per le posizioni, non per i dati, salvo conferma da fonte primaria.
- Dai sempre l'unità e un termine di confronto con denominatore (per esempio MW rispetto al carico di una rete o di una città, non una cifra isolata).
- Riporta incertezza come intervalli o scenari, non come numeri puntuali, quando i dati lo richiedono.
- Se una fonte non è accessibile o un dato non si trova, scrivilo ("non verificato"). Non inventare e non completare a memoria.
- Presenta la versione migliore di ciascuna posizione prima di valutarla.

## Scelte editoriali del PDF (decise dall'utente, 2026-12-04)

- Impaginazione V2 (caratteri con grazie, titoli senza grazie, accento arancio, formato 16,5 x 24 cm; note a piè pagina).
- Strumento: Typst, scelta dell'utente (2026-12-04); base `scripts/prova_typst.py` e `scripts/typst/prova.typ` (varianti T1-T3, scritte dall'utente). Variante scelta dall'utente (2026-12-04): T3 (IBM Plex Serif per il testo e IBM Plex Sans per titoli ed etichette); per l'assemblaggio si usa T3. I font IBM Plex hanno licenza OFL e si installano con `--installa-font`. La pipeline LaTeX (`scripts/prova_impaginazione.py`) resta solo come prova. In questo ambiente `pip install typst` installa il compilatore (0.15.2 provato); pandoc c'è già.
- Dopo l'assemblaggio l'utente fa a mano, sul suo PC, la revisione editoriale e il fine-tuning: l'assemblaggio deve lasciare nel repository tutto ciò che serve (capitoli in markdown, sorgenti `.typ`, script, elenco dei font e come installarli, istruzioni di compilazione in `libro/LEGGIMI.md`) e un PDF di bozza.
- Le etichette [D], [S], [O] restano nel testo; le fonti vanno in nota a piè pagina e non come codici nel testo.
- Nelle note i codici Fxxx sono espansi in riferimenti leggibili (ente, «titolo», data), costruiti dal registro con `scripts/riferimenti.py`; a fine capitolo c'è l'elenco completo (con indirizzo e tipo di fonte). Per questo `fonti/registro.csv` deve avere sempre ente, titolo e data corretti (A062). Nei capitoli (markdown) si continua a scrivere il codice `[D, F091]`.
- Decisioni dell'utente (2026-12-05): nel PDF accanto al segno compare solo [D], [O] o [S], senza postille («via stampa», «via fonte secondaria», «proiezione della fonte»); il qualificatore apre la nota («Dato riferito dalla stampa: …»). Nei markdown si continua a scrivere l'etichetta completa (`[D via stampa, F007]`), che il build traduce. Richiami di nota consecutivi separati da una virgola in apice. Le tesi a confronto si presentano «nella formulazione più solida» (non «versione migliore»), spiegata nella legenda.
- Note: quando un riferimento bibliografico in nota è uguale a quello della nota immediatamente precedente si scrive «ibid.» (decisione dell'utente, 2026-12-05).
- Copertina e apparati iniziali (decisione dell'utente, 2026-12-05): in copertina il marchio di Claude (`libro/risorse/claude-logo.svg`) e un'avvertenza breve «realizzato con Claude», che chiarisce che Claude è lo strumento usato e che il libro non è materiale ufficiale Anthropic né approvato da Anthropic; l'avvertenza, in forma estesa, si ripete negli apparati iniziali. Scelta (2026-12-05): variante C1 (marchio piccolo sotto il sottotitolo, «Realizzato con Claude») con la riga «Pubblicazione indipendente, non affiliata ad Anthropic né da essa approvata.»; nota sulla realizzazione negli apparati come in prova. Sorgente `scripts/typst/prova_copertina.typ` (`--input scelta=1`).

## Guida divulgativa (decisione dell'utente, 2026-12-08)

- Oltre al libro si scrive una guida breve e discorsiva per non tecnici, in `guida/` (indice in `guida/indice.md`). Si basa sugli stessi materiali del libro (capitoli, schede, figure), senza ricerche nuove.
- Nella guida: quasi nessun numero (solo ordini di grandezza che aiutano a capire), poche note, nessuna etichetta [D]/[S]/[O], nessun marcatore ⟦DA CONFERMARE⟧ e nessuna avvertenza sull'affidabilità dei dati. Qualche figura esplicativa sì, ricavata da quelle del libro.
- Le note della guida citano la fonte in forma leggibile (ente, titolo o occasione, data), non con i codici Fxxx. Restano valide le regole sugli artifici retorici e sulla presentazione delle posizioni nella forma più solida.
- Contenuti: contesto e storia, variabili in gioco, terminologia, tranelli delle misure, legislazione, data center esistenti, uno o due progetti con dati sufficienti.

## Note, avvertenze e chiarimenti (decisione dell'utente, 2026-12-04)

- Tutte le avvertenze su dati imprecisi o incerti, i limiti di lettura delle fonti («letta solo nel comunicato», copia non ufficiale, articolo senza data) e i chiarimenti su ambiguità vanno in nota a piè pagina, non nel corpo del testo e non in riquadri. Il corpo dice ciò che la fonte sostiene, con l'etichetta [D]/[S]/[O].
- Il contenuto dubbio non si elimina: resta con la nota. Non si inserisce solo ciò che manca di fonte o di denominatore (neppure in nota come cifra senza avvertenza).
- Sintassi nei capitoli: riferimento `[^nome]` e, a fine capitolo, definizione su una sola riga `[^nome]: testo`; dentro la nota si possono usare le etichette e i codici `[O, F090]` (il build li espande). Non annidare note.
- Restano aperte, per scelta dell'utente, le decisioni sulle lunghezze eccessive (A063): non accorciare capitoli per decisione propria.

## Visualizzazioni

- Ogni capitolo ha almeno due elementi visuali (grafici, diagrammi o tabelle impaginate di sintesi).
- Ogni grafico ha un dato in `dati/capN_*.csv`, uno script in `scripts/` e il file in `report/grafici/capN_*.png` (300 dpi, larghezza 11,7 cm). Nessun valore che non sia già nel capitolo, nei calcoli [S] (`scenari/`) o in una scheda: le figure non introducono numeri nuovi.
- Nel capitolo: `![Figura N.k. Che cosa mostra, unità, denominatore, etichetta [D]/[S]/[O], fonti Fxxx](../grafici/capN_nome.png)`.
- Stile: palette V2 (inchiostro 1E2A38, accento C0561B; [D] 0F8A6A, [S] B05E00, [O] 7B3F8C), un solo asse, segni sottili, etichette dirette, niente 3D né decorazioni; il tipo dell'informazione si legge anche dalla forma del segno e dall'etichetta, non solo dal colore. Se disponibile, usare lo skill `dataviz` e validare la palette (`validate_palette.js`). Esempio: `scripts/figura_cap2_stime_consumi.py`.
- Un grafico non sostituisce il testo e non deve suggerire più certezza dei dati: intervalli come intervalli, stime di parte con etichetta [O].

## Artifici retorici da evitare

Aggettivi valutativi non supportati ("enorme", "devastante", "rivoluzionario"), appelli all'emozione, falsi dilemmi, selezione di dati favorevoli, cifre senza denominatore, "fino a" e "oltre" senza base, attribuzione di intenzioni, analogie al posto di prove, autorità citata senza contenuto verificabile.

## Punti aperti e interventi umani

- `APERTI.md` è l'unico elenco dei punti aperti. Ogni voce ha ID, tipo (bloccante o non), chi (agente o umano), assunzione provvisoria e stato.
- Prima di passare una voce all'umano, prova a chiuderla da solo: altre fonti primarie, al massimo 3 tentativi. Solo ciò che richiede una persona (scelte editoriali, documenti non accessibili, misure sul suo account) va a stato `umano`. Il caso Cederna si tratta solo con fonti pubbliche e stampa: l'utente non può chiedere accessi agli atti.
- Non fermare mai il lavoro per un punto aperto. Prosegui con l'assunzione provvisoria scritta nella voce e marca nel testo ogni affermazione che ne dipende con `⟦DA CONFERMARE: Axxx⟧` (un marcatore per ID). Una voce bloccante ferma solo il capitolo che ne dipende: passa a un altro capitolo.
- Apri subito, non a fine capitolo, le voci a lunga latenza (ricerche lunghe di documenti pubblici) e quelle che fissano parametri o convenzioni centrali (definizione di potenza, denominatore).
- Prima di generare l'edizione pulita del PDF o gli Artifacts esegui `python3 scripts/controlla_aperti.py --blocca`: se fallisce, non generarli. Il PDF di bozza (`scripts/costruisci_libro.py`, marcatori visibili e filigrana «BOZZA PER REVISIONE») si genera anche con marcatori aperti (A064). Il controllo segnala anche marcatori con ID sconosciuto o già risolto.
- Quando passi voci all'utente, riepilogale in chat con al massimo 5 domande in ordine di impatto.
- I documenti forniti dall'utente stanno in `fonti/forniti/` (vedi `fonti/forniti/LEGGIMI.md`).

## Git

Commit piccoli e frequenti, messaggi in italiano, push su `main`. Gli script restano in `scripts/` con in testa un commento che dichiara scopo, input e output.
