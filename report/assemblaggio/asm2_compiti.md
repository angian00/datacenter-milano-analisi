# ASM-2 · Compiti di uniformazione (2026-12-05)

Documento di lavoro del blocco ASM-2 (assemblaggio, passo 2). Decisioni dell'utente: A067 (2, 3), A069 (1, 3, 4, 5), scelta del 2026-12-05 sugli investimenti («tieni entrambe le cifre»). Le altre scelte sono del coordinatore e sono motivate qui.

## 1. Vocabolario unico delle etichette

Decisione dell'utente: «sempre "via stampa"; l'importante è che sia sempre la stessa espressione». Ne segue un vocabolario chiuso di sette forme. Ogni altra variante si riconduce a una di queste. Il dettaglio che la variante portava (per esempio «solo il titolo») va in nota se non c'è già.

| Forma | Quando |
|---|---|
| `[D, Fxxx]` | dato letto su una fonte primaria (ente, atto, gestore, statistica ufficiale, laboratorio pubblico, articolo scientifico) |
| `[D, proiezione della fonte, Fxxx]` | previsione o ipotesi di una fonte primaria (es. Terna, IEA) |
| `[D via stampa, Fxxx]` | dato riferito da un articolo di stampa, senza atto o documento primario letto |
| `[D via fonte secondaria, Fxxx]` | dato riferito da una fonte non primaria che non è stampa: commenti di studi legali, siti tecnici, studi commissionati, indagini di settore, associazioni |
| `[O, Fxxx]` | posizione, valutazione, previsione o cifra dichiarata da un attore (proponenti, consulenti, associazioni, comitati, partiti, autori di un preprint aziendale) |
| `[O via stampa, Fxxx]` | posizione o cifra attribuita a un attore da un articolo di stampa |
| `[S, codice]` | stima, calcolo o deduzione nostra; con il codice del calcolo quando c'è un calcolo in `scenari/` |

Riconduzioni:
- `[stampa, F007]`, `[stampa]` → `[D via stampa, F007]` (o `[O via stampa]` se è una posizione).
- `[D via indagine di settore]`, `[D via associazione]` → `[D via fonte secondaria]`.
- `[D sulla frase]`, `[D (solo titolo)]`, `[D per la stima 2024]`, `[D sul contenuto del documento]`, `[D per l'atto]` → `[D]`, con il limite in nota (se la nota non c'è già).
- `[S degli autori]` → `[O]` se è una stima dichiarata dagli autori di una fonte (non nostra); `[O degli autori]` → `[O]`.
- Le combinazioni con punto e virgola, come `[S, C11-griglia; D, F223]`, restano.
- [S] per giudizi o deduzioni senza calcolo (capp. 9, 10, 12): resta (A069, punto 1), ma la frase deve far capire che è una deduzione nostra. Nessun codice inventato.

## 2. Intestazioni e legende dei capitoli

- **Riga «Bozza del…» (A067.3, A069.5).** Si toglie la riga in corsivo sotto il titolo nei capitoli 1-11. Se contiene informazioni utili al lettore sul contenuto (es. cap. 11 «Nessuna fonte nuova: il capitolo ricombina parametri e calcoli dei capitoli 3-7 e 10»), quella frase resta, senza date, blocchi, nomi di file o del repository. Il cap. 12 conserva la sua frase introduttiva, che non è una riga di bozza. Note (`[^…]`) e marcatori (⟦DA CONFERMARE⟧) che stanno nella riga non si perdono: si spostano sulla prima frase pertinente del capitolo.
- **Legende «Come leggere le etichette» / «Etichette: …».** Si tolgono da tutti i capitoli. Il libro ha una sola legenda, negli apparati iniziali (`libro/apparati/come_leggere.md`, scritta dal coordinatore secondo la §1). Motivo: le legende dei capitoli si contraddicono (il cap. 3 etichetta [O] le cifre di stampa; il cap. 11 le etichetta [D via stampa]) e citano intervalli di codici e file del repository.

## 3. Cifre degli investimenti (scelta dell'utente, 2026-12-05)

«Tieni entrambe le cifre»: nel corpo, con lo stesso peso, 10,5 mld EUR 2023-2025 [D, F091] e 7 mld EUR 2023-2025 [D via stampa, F156] (o l'etichetta che il capitolo già usa per F156), con una nota unica che dice che le due cifre vengono da edizioni diverse (ottobre 2026 e gennaio 2026) e che il perimetro dei 10,5 mld non è dichiarato. Luoghi: cap. 2 §2.10, cap. 7 §7.2 e §7.11, cap. 12 (riga sugli investimenti), cap. 3 se ne parla. La Figura 7.1 mostra già entrambe le barre: non toccarla.

## 4. Compiti per capitolo

Valgono per tutti: applicare §1 e §2; non introdurre cifre nuove; non accorciare (A063: lunghezze tenute) e non togliere ripetizioni tra figura, tabella e testo (le valuta l'utente nella revisione a mano); note su una riga a fine capitolo, non annidate; non toccare i marcatori se non per spostarli.

- **Cap. 1.** Unificare le due coppie di note quasi uguali (`c1-c1928-iter` / `-bis`, `c1-codice2013` / `-bis`): una nota per coppia, richiami aggiornati. §1.2 e §1.3 ripetono il punto sul rinvio della legge lombarda: tenere il punto in un solo paragrafo e nell'altro un rinvio breve. Dove il capitolo dice «non verificato» sulle linee di indirizzo (F014) e sulle modifiche regionali: le linee risultano approvate con DGR XII/6646 secondo ANCE [D via fonte secondaria, F102, F103] ⟦DA CONFERMARE: A008⟧; le modifiche regionali approvate secondo la stampa ⟦DA CONFERMARE: A005⟧ (vedi APERTI.md, voci A005 e A008: usare solo ciò che lì è scritto).
- **Cap. 2.** §1, §2, §3.
- **Cap. 3.** Come cap. 1 per A005 e A008 (§3.6 e dove dice «non verificato»). Le cifre di novembre 2026 riferite dalla stampa su dati Terna (F007: circa 800 MW connessi, 9 GW, 1,6 GW): `[D via stampa, F007]`.
- **Cap. 4.** §1, §2.
- **Cap. 5.** §1, §2.
- **Cap. 6.** §1, §2. §6.2 (quota operativa 70%, flotta TPU) e §6.6 (quota incorporata 24%, singola macchina): esplicitare in nota che i perimetri sono diversi.
- **Cap. 7.** §1, §2, §3.
- **Cap. 8.** §1, §2. §8.6: la citazione [F104, F022] sulla variante oltre 5 MW: verificare sulle schede `fonti/schede/F021.md`, `F022.md`, `F104.md` quale fonte riporta i 5 MW e correggere il codice. §8.10: le «letture indirette» devono elencare anche F016, F017, F022 se sono usate nel capitolo come letture indirette (verifica sulle schede).
- **Cap. 9.** §1, §2. §9.2 e §9.3: 12,93 GW, una sola dicitura per il perimetro, quella della fonte (vedi scheda citata). §9.9: i 414 MW [F091] riferiti alla Città metropolitana mentre la nota `c9-f091-perimetro` dice che il perimetro non è precisato: allineare il corpo alla nota (o la nota al corpo, secondo la scheda F091). §9.5-9.6: per la posizione ANCI citare il documento diretto [F114] come nel cap. 8, con F022 in nota se serve.
- **Cap. 10.** §1, §2. Etichette di prova nelle Tabelle 10.2, 10.4, 10.6: stesse parole del dataset `dati/progetti_data_center.csv` (colonna del tipo di prova; vedi `dati/LEGGIMI_progetti.md`).
- **Cap. 11.** §1, §2. A069.3 (decide l'agente): la frase «Il singolo sito pesa poco» (apertura e §11.10) va riformulata con le quote, come al §12.8: dire le quote [S] con il loro codice, senza aggettivo valutativo.
- **Cap. 12.** §1, §3.

## 5. Fuori dai capitoli (coordinatore)

- `scenari/pilota_energia.json`: gli 11 TWh di Terna da [O] a previsione del gestore (proiezione della fonte).
- `fonti/registro.csv`: affidabilità di F025 e F169 da rendere coerente (vedi schede).
- «ibid.» nelle note: si applica nel build (ASM-3, `scripts/riferimenti.py`), non nei markdown.
- Legenda unica `libro/apparati/come_leggere.md`.
