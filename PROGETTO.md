# Progetto: costruzione di data center, pro e contro (Italia e Milano)

## Domanda di ricerca

Quali sono i benefici e i costi documentabili della costruzione di data center in Italia, con
attenzione a Milano e all'area lombarda? Cosa dicono i dati, cosa è incerto, e come cambiano le
conclusioni al variare delle ipotesi? Caso di studio: rassegna dei progetti previsti (tra cui l'ex cotonificio Cederna) con stato di avanzamento da fonti pubbliche e stampa; gli scenari quantitativi usano un sito ipotetico con intervalli dichiarati.

## Prodotti finali

1. Libro in PDF.
2. Versione alternativa sotto forma di Claude Artifacts, costruita dagli stessi dati strutturati del libro.

## Principi

- Evidence-based: ogni cifra ha una fonte nel registro, ogni stima ha formula e parametri versionati.
- Posizioni a confronto: la versione migliore di ciascuna tesi, poi la valutazione.
- Separazione netta tra dati, stime proprie e opinioni di attori.
- Nessuna conclusione obbligata: il libro mostra sotto quali ipotesi ciascuna posizione regge.

## Indice provvisorio (da rivedere)

1. Che cos'è un data center: tipologie, componenti, terminologia
2. Perché si costruiscono: domanda di calcolo, cloud, IA, sovranità dei dati
3. **Energia: consumi e allacciamento alla rete** (capitolo pilota)
4. Acqua, raffreddamento e calore di scarto
5. Territorio, suolo e urbanistica
6. Emissioni e bilancio climatico
7. Economia e lavoro: investimenti, occupazione, gettito
8. Quadro normativo e autorizzativo italiano ed europeo
9. Milano e Lombardia: progetti, attori, posizioni
10. Rassegna dei progetti di data center previsti (Italia, con focus Lombardia e Milano): proponente, località, potenza (IT e prelievo), stato autorizzativo e di avanzamento, posizioni; l'ex cotonificio Cederna è una riga della rassegna. Base: `dati/progetti_data_center.csv` (vedi A012, A013)
11. Scenari alternativi e analisi di sensibilità
12. Sintesi: cosa dicono le prove

## Capitolo pilota (3: Energia)

Scopo del pilota: misurare il consumo reale di budget su un capitolo completo e verificare il
protocollo di ripartenza.

Prodotti attesi:
- Almeno 12 fonti schedate, per lo più primarie (gestori di rete, regolatore, enti statistici, agenzie internazionali, studi accademici, documenti dei proponenti, posizioni dei comitati). Candidati da cercare e verificare: Terna (piano di sviluppo, richieste di connessione), ARERA, IEA sul tema energia e data center, obblighi di rendicontazione dell'UE sui data center, dati di efficienza (PUE) di operatori e studi indipendenti, documenti pubblici dei progetti a Milano.
- Parametri dello scenario in `scenari/pilota_energia.json`, ognuno con fonte.
- Calcolo con `scripts/scenario_energia.py` e due grafici.
- Bozza del capitolo di 2.500-3.500 parole con sezione "Le tesi a confronto".
- Rapporto finale del pilota con consumo di budget e problemi incontrati.

## Output del libro e degli Artifacts

Il capitolo e i dati dei grafici sono scritti in formati strutturati (Markdown e CSV/JSON in `report/` e `dati/`)
da cui si generano sia il PDF sia le pagine degli Artifacts, così il lavoro non si fa due volte.

## Piano a ondate (2026-12-03, storico: concluso con l'assemblaggio del 2026-12-05)

- Onda 1: capitoli 1, 2, 8. Onda 2: 4, 6, 7, 5. Onda 3: 9, 10, 11, 12. Onda 4: assemblaggio (accorciare il capitolo 3, revisione complessiva, PDF, Artifacts).
- Ogni capitolo: 5-8 blocchi (ricerca e schede; confronto posizioni; bozza; controllo cifre e artifici; chiusura).

- Modifica 2026-12-03: il capitolo 10 non è più un caso singolo ma una rassegna dei progetti previsti. La rassegna (dataset + schede) parte subito, in blocchi R1-R4 prima del capitolo 1, perché alimenta i capitoli 9, 10 e 11.

## Assemblaggio (onda 4): consegna all'utente

- Uscite: `libro/` con i sorgenti Typst e markdown, `libro/LEGGIMI.md` (font, compilazione, struttura), PDF di bozza per revisione (variante Typst T3) (marcatori `⟦DA CONFERMARE⟧` visibili, scritta «BOZZA PER REVISIONE» in copertina, elenco dei punti aperti in appendice) e, solo a controllo superato (`controlla_aperti.py --blocca`), l'edizione pulita. Le versioni Artifacts seguono dopo la revisione dell'utente.
- La revisione editoriale e il fine-tuning li fa l'utente sul suo PC; le lunghezze (A063) si decidono lì.

## Decisioni editoriali e visualizzazioni (2026-12-04)

- Impaginazione scelta: V2 (note a piè pagina, riferimenti espansi, bibliografia per capitolo). Vedi `CLAUDE.md`.
- Visualizzazioni: blocchi VIS-1 ... VIS-9 per i capitoli già scritti, poi un blocco VIS dentro ogni capitolo ancora da scrivere (10, 11, 12). Almeno due elementi per capitolo, dati in `dati/`, script in `scripts/`.
