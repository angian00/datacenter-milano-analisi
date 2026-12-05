# Capitolo 10: revisione (blocco C10.4, 2026-12-05)

Modello: Claude Opus 5.5 (`claude-opus-5-5`), sotto-agente di revisione. Nessun accesso web, nessuna fonte nuova, nessuna cifra nuova; il controllo delle cifre (`controllo_cifre.md`) non è stato rifatto. Letti: CLAUDE.md, capitolo, piano, controllo cifre, revisione del capitolo 9 (modello), passaggi del capitolo 9 sui punti di contatto; schede F032, F047, F048, F163, F171, F189, F195, F202, F205, F210 (solo intestazione e posizioni) per i riscontri sul bilanciamento. Cifre, etichette esistenti, codici fonte e marcatori ⟦DA CONFERMARE⟧ invariati (28 marcatori su 11 ID, stessi conteggi prima e dopo).

## Correzioni applicate a `capitolo_10.md`

| Punto | Problema | Intervento |
|---|---|---|
| Intestazione | Non citava la revisione | Aggiunto `revisione.md` |
| §10.1, completezza | Criterio e periodo di ricerca dichiarati, ma non la data a cui la rassegna è aggiornata | «La rassegna riflette le fonti lette fino al 5 dicembre 2026; la data di stato più recente è del 26 novembre 2026 [S, C10-date]» (conteggio già presente in §10.2) |
| §10.2, prova | Chiarimento su «fonte primaria» nel corpo | Spostato in nota `c10-prova-primaria` |
| §10.2, potenza | Cifre in MW non definiti senza dire perché manca un denominatore | Dichiarato che un termine di confronto omogeneo c'è solo per la potenza IT [D, F091]; per i MW non definiti nessuno; i MWt solo rispetto alle soglie di competenza |
| §10.2, investimento | Importi senza denominatore, senza dichiararlo (come in §9.5) | Nota `c10-investimento-terzi`: le fonti lette non danno agli importi un termine di confronto |
| §10.3, sud di Milano | Bilanciamento: del report F171 si usava solo la destinazione agricola; mancavano le posizioni del proponente e degli enti | Aggiunte, attribuite [O, F171]: Zibido senza posizione definitiva, Lacchiarella e Città metropolitana senza motivi ostativi, Regione per la restituzione del suolo, K2 disponibile alle aree compensative |
| §10.4, Lodigiano | Limite di lettura nel corpo («in gran parte da un solo articolo») | Spostato nella nota `c10-tab-province`. Aggiunte le posizioni opposte su Bertonico, già nella scheda: sindaci favorevoli, lista di opposizione critica [O, F032] |
| §10.4, Bornasco | Chiarimento di ambiguità nel corpo (coincidenza non provata) | Spostato in apertura della nota `c10-bornasco`, con rimando a §10.6 |
| §10.5, Sulcis | Rapporto 30/609 senza l'avvertenza data per MXP2 (capacità di progetto contro stock installato) | «MW IT di progetto»; nuova nota `c10-sulcis-quota` |
| §10.7, Cederna | «Ipotesi» presentata come «prova più debole»: confondeva stato e prova (la prova di P006 è D via stampa) | «righe allo stadio meno avanzato, senza atti» |
| §10.9, apertura | «La rassegna è usata da due letture»: gli attori non usano la rassegna; squilibrio delle fonti non dichiarato all'inizio | «Sui progetti della rassegna si confrontano…»; dichiarato lo squilibrio (ministero e proponenti letti direttamente; comitati quasi solo da stampa, salvo F202 e F189) |
| §10.9, tesi 1 | Tesi non attribuita; «Diversi progetti», «per diversi siti» senza base; «I Comuni ricevono compensazioni» generalizzato da un caso | Attribuita (governo, proponenti, Regione Piemonte per Trino, alcuni sindaci); «Tra le righe ci sono progetti…», «per una parte dei siti»; «Alcuni Comuni ottengono o chiedono compensazioni» (Opera F041, Segrate F205) |
| §10.9, tesi 2 | Tesi non attribuita; geografia diversa dal §9.3 (mancava l'ovest milanese); la mozione «finché non ci sia un piano» non risulta dalla scheda F202 (moratoria temporanea, durata non indicata, motivo il cumulo); «aggiungono» senza fonte | Attribuita (comitati, liste civiche, consiglieri di opposizione); tre aree come nel §9.3; mozione descritta come nella scheda (lista civica di Zibido, rete Stop Data Center); l'assenza di dati su acqua ed emissioni diventa un dato della rassegna (§10.8), non una posizione attribuita |
| §10.10, portale MASE | Limite degli strumenti nel corpo | Spostato in nota `c10-portale-mase` |

## Verificato senza interventi

- **Struttura.** Segue il piano (criterio, lettura, Lombardia in due sezioni, altre regioni, programmi, Cederna, dove controllare, cosa non si sa), con due sezioni in più utili (§10.8 acqua, calore, gruppi; §10.9 tesi). Confine con il capitolo 9 rispettato.
- **Potenza.** IT, MWt e MW non definiti sono tenuti separati in tutte le tabelle e nel testo; nessuna somma; P023 in due gruppi spiegato in nota; 96 MW IT di Vantage non rapportati al 414 (nota).
- **Coerenza con il capitolo 9.** 27 righe lombarde e stati (8/8/3/1/7), una sola potenza IT lombarda (P024), MIL03 [O] con procedura D, Terna/Cederna da R4, assenza di posizioni del Comune di Milano (A061): coincidenti.
- **Artifici.** «fino a» e «oltre» sono soglie di legge, titoli di procedimento o cifre del proponente attribuite [O]; nessun aggettivo valutativo non attribuito; i titoli di stampa enfatici (F032, F048, F195) non sono ripresi nel corpo.
- **Note.** 31 definizioni, una riga ciascuna, nessuna annidata, nessun riferimento orfano.
- **Visualizzazioni.** Ci sono otto tabelle; i grafici previsti (righe per stato e regione, completezza dei campi) spettano al blocco VIS-10.
- `controlla_aperti.py` (senza `--blocca`): nessun ID sconosciuto o risolto; `--blocca` fallisce per i marcatori aperti, quindi niente PDF né Artifacts.

## Scelte editoriali per l'utente (in ordine di impatto)

1. **Etichetta della valutazione** (come nel capitolo 9): «Che cosa dicono i dati della rassegna [S]» e la deduzione «[S]» di §10.10 sono giudizi o deduzioni, non calcoli con ID in `scenari/`. Tenere [S] o introdurre «Valutazione degli autori»?
2. **Etichetta [D via stampa].** Il capitolo la usa come quarta etichetta, oltre a [D], [S], [O] di CLAUDE.md. Tenerla in tutto il libro o ricondurla a [D] con avvertenza in nota?
3. **Peso delle note.** Molte avvertenze sono in nota come richiesto, ma alcune note (`c10-tab-programmi`, `c10-tab-milano`) sono lunghe: lasciarle così o spostare parte del dettaglio nel JSON o nell'appendice dati?
4. **Fonti dirette dei comitati (A011).** Lo squilibrio è dichiarato in §10.9; se l'utente conosce documenti pubblici dei comitati locali (CasaleRespira, Osservatorio Datacenter Rho, Segrate), indicarli in `fonti/forniti/`.
5. **Lunghezza (A063).** Circa 6.640 parole, nessun taglio fatto.

## Parole

6.637 con `wc -w` (tabelle e note comprese), contro 6.281 della bozza controllata.
