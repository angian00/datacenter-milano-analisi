# Capitolo 2: revisione (blocco C2.4, 2026-12-04)

Modello: Claude Opus 5.5 (`opus`), sotto-agente di revisione. Base: `capitolo_2.md`, `piano.md`, `controllo_cifre.md` (non rifatto), `report/capitolo_1/capitolo_1.md`, schede F001, F009, F077, F082 e `fonti/registro.csv` (campo tipo). Nessun accesso web, nessuna fonte nuova, nessuna fonte grezza.

Perimetro: artifici retorici (elenco di CLAUDE.md), bilanciamento delle tesi, etichette e attribuzioni, denominatori, chiarezza, ripetizioni, coerenza con il capitolo 1 e con il piano. Lunghezza: da 3.633 a circa 3.870 parole. Marcatori ⟦DA CONFERMARE⟧ tutti mantenuti; nessuno aggiunto o tolto; `controlla_aperti.py` non segnala ID sconosciuti o risolti nel capitolo 2.

## Correzioni applicate

| § | Rilievo | Correzione | Motivo |
|---|---|---|---|
| intestazione | la nota diceva solo «blocco C2.3» | aggiunto il rinvio a `controllo_cifre.md` e a questa revisione | coerenza con l'intestazione del capitolo 1 |
| 2.1 | «cinque domande», ma il piano ne ha sei e il capitolo ha sei sezioni di merito (2.3-2.8); Milano e sovranità erano fuse in una domanda | sei domande, Milano e sovranità separate | coerenza con `piano.md` (Q1-Q6) e con la struttura |
| 2.2 | nomi delle grandezze diversi da quelli fissati nel §1.5 | aggiunti tra parentesi P_IT e «potenza di connessione, P_rete» | convenzione del libro (A002) |
| 2.3 | IDA e BCG definite «fonti di parte»; nel registro BCG è «secondaria» (consulenza), IDA «advocacy_pro» | «fonti non primarie con interessi nel settore» | precisione della classificazione delle fonti |
| 2.6, tesi forte | Goldman Sachs presentato solo con le cifre di crescita; la scheda F077 riporta che l'articolo riconosce un rischio di sovraofferta dal 2027 e uno scostamento di 9-13 GW in caso di rallentamento | aggiunta la frase, con denominatore (84 GW al 2027) | evitare la selezione di dati favorevoli; la fonte è più cauta di come appariva |
| 2.6, valutazione 3 | IEEFA (F078) chiamato «advocacy ambientale» | «advocacy per la transizione energetica e ambientale» | coerenza con la descrizione nella stessa sezione |
| 2.6, valutazione 4 | «Le prove sostengono di meno» poco chiaro | «un'affermazione più limitata» | chiarezza |
| 2.7, valutazione | 68% della potenza IT e 29% delle richieste messi in relazione senza dire che i perimetri di «Milano» non sono verificati (segnalato in `controllo_cifre.md`, «Non verificabile») | aggiunta la cautela nel §2.7 e nella sintesi | evitare un confronto non omogeneo |
| 2.8, prima tesi | la valutazione parla di dati «strategici e, in parte, critici», ma la tesi citava solo gli strategici | aggiunta la collocazione dei dati critici (F082, sez. 4.2) | coerenza interna |
| 2.8, seconda tesi | «versione migliore»: «il diritto europeo vieta di confinare i dati entro i confini nazionali» è più ampio di F081 (solo dati non personali, eccezione di pubblica sicurezza; avvertenza già in `piano.md`) | formulazione limitata ai dati non personali, con l'eccezione | una versione migliore resta fedele alle fonti |
| 2.8, valutazione | il CLOUD Act era elencato a sostegno della prima tesi ma la valutazione lo usava per la seconda senza dirlo | esplicitato: «citato a sostegno della prima tesi, pesa soprattutto a favore della seconda» | trasparenza del passaggio argomentativo |
| 2.9 | la domanda sul passaggio calcolo-MW (§2.5) non aveva risposta in sintesi, benché il §2.1 rinvii al §2.9 | aggiunto un punto, con la forbice IEA al 2035 (F001) | copertura delle domande |
| 2.9 | le previsioni italiane in sintesi non distinguevano l'unica fonte primaria (Terna, 11 TWh) dalle fonti di parte; cifre senza ID | aggiunti Terna e gli ID (F079, F009, F090, F003) e il denominatore (362 TWh) | regola delle prove; bilanciamento |
| 2.9 | «il diritto europeo letto guarda al controllo del fornitore» attribuiva al diritto vigente ciò che è nella proposta CADA | «limita la localizzazione nazionale dei dati non personali e, nella proposta CADA, guarda al controllo» | distinguere norma vigente e proposta |
| 2.10 | mancavano tre lacune emerse: perimetro di Milano, cifre MIX da riscontrare (scheda F085), efficienza algoritmica ed effetto rimbalzo (lacune di Q3 nel piano) | aggiunte alla voce «Dati» | completezza rispetto a `piano.md` e `controllo_cifre.md` |

## Rilievi verificati senza correzione

- **Artifici retorici.** Nessun aggettivo valutativo né appello all'emozione. I «fino al» e «oltre» presenti (Goldman Sachs 165%, MIX 445 reti, IEA 1.700 TWh, Goldman 95%, LEI 90%, CdM 25 miliardi) riportano la formulazione della fonte e hanno un anno base o sono tra virgolette; lasciati.
- **Etichette.** Coerenti con il capitolo 1, salvo [O] per le cifre Terna riportate dalla stampa (95-96 GW; 46/49 GW in Lombardia), già discusso in `controllo_cifre.md` (assunzione di A007). Il prezzo all'ingrosso dell'energia riportato da BCG è etichettato [D via fonte secondaria] mentre le altre cifre BCG sono [O]: scelta difendibile (è un dato di mercato, non una stima di BCG), ma va riscontrato con A019.
- **Ripetizioni.** La forbice 2,8-5,5% compare nelle valutazioni 2 e 4 e nella sintesi: lasciata, perché ogni volta serve a un passaggio diverso.
- **Denominatori mancanti, non colmabili con le schede.** 255 MW di nuova offerta a Milano (CBRE, grandezza non indicata: non confrontabile con i 414 MW IT); oltre 25 miliardi di euro per sette programmi strategici (nessun termine di confronto sugli investimenti nel capitolo, perché le cifre dell'Osservatorio sono state escluse); 400 MW di Zibido San Giacomo e Lacchiarella (definizione non indicata); picco MIX di 3,44 Tb/s (solo crescita annua).

## Questioni aperte

1. **Squilibrio delle obiezioni su Milano (§2.7).** La tesi favorevole ha cinque punti, le obiezioni tre, di cui due di una riga e uno (costo dell'energia) incerto (A019). Non è colmabile senza fonti nuove: servono una fonte primaria sui prezzi zonali (Nord) e una voce critica documentata sulla concentrazione (A021).
2. **Voce critica italiana sulle previsioni.** La tesi prudente per l'Italia si regge su Terna (un giudizio, [O]) e su un articolo di stampa senza autore né data (F090, affidabilità «da_verificare»). Il piano lo indicava già come lacuna di Q4.
3. **Perimetro di «Milano».** Le cifre 68% (F091/F018) e 29% (F002) potrebbero riferirsi a perimetri diversi (comune, Città metropolitana, «area» Terna); non verificabile con le schede.
4. **Efficienza algoritmica ed effetto rimbalzo (Q3).** Nessuna fonte letta; la risposta alla domanda 3 resta «il ponte manca».

## Scelte editoriali per l'utente (in ordine di impatto)

1. **Etichetta delle cifre Terna riportate dalla stampa** (95-96 GW; 46/49 GW in Lombardia): tenere [O], come nel capitolo 2 per l'assunzione di A007, o uniformare a [D via stampa] come nel capitolo 1? Oggi i due capitoli usano convenzioni diverse.
2. **Uso del comunicato BCG** (solo comunicato letto, incongruenza sul denominatore 2030, dubbio sul «vantaggio di costo energetico»): mantenerlo come una delle tre previsioni italiane in attesa del rapporto (A019), o relegarlo a nota finché il rapporto non è letto?
3. **Peso di QualEnergia (F090)**, articolo senza autore né data, oggi unica voce critica italiana con cifre: tenerlo nel testo come [O] o solo in nota?
4. **Lunghezza e struttura delle valutazioni del §2.6** (quattro punti, circa 450 parole): accettabile o da ridurre a favore di una tabella delle previsioni (fonte, grandezza, anno base, valore 2030)?
5. **Ordine Milano-sovranità**: il capitolo tratta Milano prima della sovranità; il piano le elenca al contrario (Q5 sovranità, Q6 Milano). Nessun effetto sui contenuti; da decidere solo se si vuole allineare l'ordine al piano.
