# Capitolo 8: revisione (blocco C8.4, 2026-12-04)

Modello: Claude Opus 5.5 (`claude-opus-5-5`), sotto-agente di revisione. Nessun accesso web, nessuna fonte nuova, nessuna cifra nuova (l'unica cifra aggiunta, 2.500 euro per 5 MW, è già nel calcolo C8-IDA-corrispettivo-richiesta di `scenari/capitolo_8_calcoli.json`). Letti: CLAUDE.md, PROGETTO.md, capitolo, piano, confronto, controllo cifre, voci di APERTI.md citate; scheda F112 per verificare una citazione.

## Correzioni applicate a `capitolo_8.md`

| Punto | Problema | Intervento |
|---|---|---|
| §8.2, titolo | «quattro scale che non si sommano»: il conteggio non torna con la tabella (cinque righe, una controversa) e «sommano» non è il problema (lo è la conversione) | «scale da non convertire» |
| §8.6, F015 | Fonte `advocacy_pro` etichettata [D via fonte secondaria]: contrasta con la regola sulle fonti di parte | Riformulata come descrizione attribuita ad Assolombarda, senza [D], non confermata sul testo di legge (alternativa già indicata in `controllo_cifre.md`) |
| §8.7, titolo | «poche regole, molte proposte»: aggettivi quantitativi senza base | «una regola sperimentale, due proposte» (quante ne documenta la sezione) |
| §8.7, calcolo IDA | Solo il caso da 100 MW («venti volte»): selezione del caso più sfavorevole | Aggiunto il caso da 5 MW (stessa cifra di oggi), già nel calcolo |
| §8.9, tesi A | «benefici concreti», «certezza» parafrasati come affermazioni; «rende prevedibili» più forte della fonte («più prevedibili») | Virgolettati come in F112; «più prevedibili» |
| §8.9, tesi A | Versione migliore incompleta rispetto a `confronto.md` | Aggiunto il richiamo alle zone di accelerazione CADA [F094] |
| §8.9, valutazione | Mancava la discordanza 7 di `confronto.md` (procedimento che coordina gli allacci secondo IDA, opere di rete escluse nella bozza lombarda) | Nuovo punto «Allacci nel procedimento», condizionato al testo approvato |
| §8.9, punto di contatto | Il confronto mostrava la convergenza solo sulla delega | Aggiunte le modifiche lombarde come secondo caso misto (requisiti più stretti dentro una procedura criticata) |
| §8.10 | Il piano (Q1) indicava Tassonomia e NIS2 «non cercate»; il capitolo lo taceva | Aggiunta la voce «Non cercato» |
| §8.11 | «sopra 500 kW» contro «almeno 500 kW» dell'atto; il rispetto dell'obbligo non è documentato (§8.3) | «da 500 kW» e inciso sul rispetto non documentato |
| Varie | Frasi ridondanti | Accorciati §8.1, §8.3 (F073), §8.4 (rating), §8.5 (attribuzione art. 8), §8.6 (bozza), §8.8, §8.9 (squilibrio) |

Verificato senza interventi: etichette [D]/[S]/[O] per sezione; stati delle regole coerenti tra tabella §8.1 e testo; ogni marcatore usa un ID aperto e pertinente; nessun aggettivo valutativo non attribuito; le due tesi sono presentate prima della valutazione e con lunghezza comparabile; le sette domande del piano hanno ciascuna una sezione (Q1: §8.3-8.4; Q2-Q3: §8.5; Q4: §8.6; Q5: §8.7; Q6: §8.8; Q7: §8.9).

Parole: 4.260 con `wc -w` (tabelle comprese), contro 4.178 della bozza controllata.

## `scripts/controlla_aperti.py`

Nessun marcatore con ID sconosciuto o risolto; 122 marcatori, 23 voci non risolte, 1 bloccante (fuori dal capitolo 8). `--blocca` fallisce (marcatori aperti): non generare PDF né Artifacts.

## Per il coordinatore

- A026: allargare il titolo a «50-300 MWt» (già segnalato in `controllo_cifre.md`).
- A007: il titolo («95 GW») non descrive più l'uso nel capitolo 8 (data dei «circa 100 GW» di F105); valutare una voce separata o un titolo più generale.
- A015, avanzamento C1.2: aggiornare con la conferma di F013.

## Scelte editoriali per l'utente

1. **Tono sulle leggi non lette.** Il capitolo descrive la L.R. 11/2026, le DGR e le modifiche di novembre solo da fonti secondarie e stampa. Tenerle nel corpo del testo con avvertenze (scelta attuale) o ridurle a un riquadro finché il BURL non è letto? Fornire i PDF del BURL in `fonti/forniti/` chiuderebbe A015, A005, A008.
2. **Accesso web per i testi ufficiali.** Senza GU, BURL ed EUR-Lex leggibili, restano aperte A015, A016, A025, A026: approvare l'accesso o fornire i PDF?
3. **Tassonomia UE e NIS2.** Fuori perimetro o da aggiungere in un blocco successivo?
4. **Fonti dirette dei comitati (A011).** Se l'utente conosce documenti pubblici di comitati o della Cgil, indicarli; altrimenti lo squilibrio resta dichiarato.
5. **Lunghezza.** Il capitolo è a circa 4.200 parole: accettabile, o da portare a 3.500 in fase di assemblaggio (onda 4)?
