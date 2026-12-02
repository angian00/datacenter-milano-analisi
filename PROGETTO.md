# Progetto: costruzione di data center, pro e contro (Italia e Milano)

## Domanda di ricerca

Quali sono i benefici e i costi documentabili della costruzione di data center in Italia, con
attenzione a Milano e all'area lombarda? Cosa dicono i dati, cosa è incerto, e come cambiano le
conclusioni al variare delle ipotesi? Caso di studio: sito dell'ex cotonificio Cederna.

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
10. Caso di studio: ex cotonificio Cederna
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
