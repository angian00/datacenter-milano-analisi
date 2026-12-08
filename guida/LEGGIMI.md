# La guida: regole di stesura

La guida «Data center a Milano. Una guida per orientarsi» è la versione breve e discorsiva del libro, per lettori non tecnici (decisione dell'utente, 2026-12-08). Indice e piano dei capitoli: `indice.md`. Modello di tono: `introduzione.md`.

## File

- Un file per capitolo: `guida/capitolo_N.md` (N = 1..12), `guida/chiusura.md` (Per chiudere. Le domande da fare), `guida/approfondire.md` (Per saperne di più).
- Titolo di primo livello `# N. Titolo` come nell'indice; sezioni di secondo livello con titoli parlanti (non numerati).

## Materiali

- Solo i materiali del libro: capitoli in `report/capitolo_N/capitolo_N.md` (e introduzione), schede in `fonti/schede/`, registro `fonti/registro.csv`, calcoli in `scenari/`, figure in `report/grafici/`. Nessuna ricerca nuova, nessun dato preso a memoria.
- Ogni affermazione deve trovare riscontro nel libro o nelle schede. Se il libro dice che un fatto è incerto, la guida non lo presenta come certo: lo dice in modo semplice («non si sa ancora», «secondo la stampa») senza note di cautela.
- Le cose segnate nel libro con ⟦DA CONFERMARE⟧ si possono usare solo se dette in modo prudente o generico.

## Stile

- Lettore: una persona curiosa senza formazione tecnica (cittadino, consigliere comunale, giornalista non specializzato). Frasi brevi, parole comuni; ogni termine tecnico si spiega la prima volta (il capitolo 3 è il glossario ragionato, gli altri capitoli possono rimandarvi).
- Pochissimi numeri: solo ordini di grandezza che aiutano a capire, arrotondati («circa due terzi», «qualche decina di megawatt»), sempre con un termine di paragone. Niente tabelle di cifre.
- Niente etichette [D]/[S]/[O], niente codici Fxxx nel testo, niente marcatori ⟦DA CONFERMARE⟧, niente avvertenze sull'affidabilità dei dati.
- Le posizioni opposte si presentano nella loro forma più convincente, attribuite a chi le sostiene (operatori, comitati, gestore della rete, Regione...), prima di dire dove reggono e dove no. Niente aggettivi valutativi non sostenuti, appelli all'emozione, attribuzione di intenzioni.
- Note poche (al massimo 3-5 per capitolo): solo per dare la fonte di un numero o di una citazione. Sintassi `[^nome]` nel testo, definizione su una riga a fine file `[^nome]: testo`. Fonte in forma leggibile: ente, titolo o occasione, data (dal registro), senza codici Fxxx.
- Rimandi interni: «vedi il capitolo 4».
- Figure: al massimo 1-2 per capitolo, come nell'indice. Sintassi `![Figura N.k. Didascalia semplice](grafici/nome.png)`. Le figure della guida stanno in `guida/grafici/` e si derivano da quelle del libro, semplificate (senza etichette D/S/O e con pochi valori). Finché la figura non esiste, il riferimento resta e la figura si produce nel passaggio sulle figure.
- Ogni capitolo chiude con un breve riquadro «In breve» (3-5 punti) in elenco puntato.

## Figure e PDF

- Figure: `python3 scripts/figure_guida.py` (richiede matplotlib e i font IBM Plex) scrive `guida/grafici/*.png`. Sono schemi e grafici semplificati, con valori presi dai dati e dalle schede del libro (fonti nei commenti dello script).
- PDF: `python3 scripts/costruisci_guida.py` converte i markdown, scrive `guida/typst/capitoli/*.typ` e `guida/guida.typ` e compila `guida/guida.pdf`, con lo stesso stile e la stessa copertina del libro (`libro/typst/stile.typ`; titolo, nota sulla realizzazione e testi di copertina sono nei metadati in testa allo script). Requisiti come per il libro (vedi `libro/LEGGIMI.md`). Per ricompilare senza riconvertire: `typst compile --root . guida/guida.typ guida/guida.pdf`.
