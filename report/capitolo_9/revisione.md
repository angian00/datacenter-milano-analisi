# Capitolo 9: revisione (blocco C9.4, 2026-12-04)

Modello: Claude Opus 5.5 (`claude-opus-5-5`), sotto-agente di revisione. Nessun accesso web, nessuna fonte nuova, nessuna cifra nuova. Letti: CLAUDE.md, capitolo, piano, confronto (sezioni 2-5), controllo cifre; schede F018, F030, F041 per tre riscontri. Le avvertenze restano nel corpo del testo: lo spostamento in nota spetta al blocco successivo.

## Correzioni applicate a `capitolo_9.md`

| Punto | Problema | Intervento |
|---|---|---|
| Intestazione | «quasi tutte le schede» da letture parziali: quantificatore senza base; il piano dice «in gran parte» | «gran parte delle schede»; citata anche questa revisione |
| §9.1, serie non riconciliate | «Non è plausibile»: giudizio senza appoggio esplicito | «Una perdita del genere non è documentata in nessuna fonte letta, e le basi sono diverse» |
| §9.2, Opera | «60 MW indicati come consumo»: la scheda F041 scrive «definizione non indicata»; «consumo» è solo nel dataset (punto lasciato aperto in `controllo_cifre.md`) | «senza definizione nella scheda della fonte (il dataset li registra come consumo)» |
| §9.3, geografia | «Molte righe»: quantificatore senza conteggio | «Le località delle righe ricorrono in due aree» |
| §9.3, suolo | Pari trattamento: l'80% di IDA porta «senza campione dichiarato», l'osservazione del Politecnico nessuna avvertenza analoga | Aggiunto «senza un conteggio indicato nel comunicato» (la scheda F018 non riporta dati a sostegno) |
| §9.5, operatori | Cifre di parte (36,9 miliardi, 26.000 occupati, 2 GW) senza denominatore | Dichiarato che non hanno termine di confronto nelle fonti lette |
| §9.6, disaccordi di valore | Posizioni attribuite senza etichetta (a differenza dei disaccordi di fatto) | Etichetta [O] su ogni posizione; le maggiorazioni del contributo restano senza [O] perché sono norme (F173) o riferite come tali dalla stampa (F104) |
| §9.7 | «filtrate da giornalisti che selezionano frasi e titoli»: suona come attribuzione di intenzione | «arrivano attraverso la scelta di frasi e titoli fatta dalle redazioni» |
| §9.8, parere di Terna | Il passaggio non è nella scheda F030, solo nella nota R4 di P006 (punto aperto di `controllo_cifre.md`) | Contenuto mantenuto, con avvertenza sulla sua provenienza |
| §9.9 | Cifre senza etichetta; «il disaccordo principale è di valore» detto come fatto | Etichette [D] e [D via stampa]; «Nella nostra lettura»; aggiunto che sul suolo mancano i dati per entrambe le tesi, come in §9.6 |

## Verificato senza interventi

- **Bilanciamento.** §9.5 presenta tutti gli attori con lo stesso schema (argomento, fonte) prima della valutazione di §9.6; ogni argomento corrisponde alla «versione migliore» di `confronto.md` §3. Per la Regione e per gli operatori il capitolo segnala le affermazioni senza dato (primato «per numero e capacità», cifre economiche); per i comitati le cifre non verificate (+2 °C, +4 °C, 1.300 generatori) sono in §9.6 con la stessa avvertenza. La valutazione riconosce i punti di contatto (sovrastima delle richieste, quadro sovracomunale) e dichiara che i dati sul suolo non bastano a nessuna delle due tesi. Lo squilibrio delle fonti è dichiarato (§9.7) e ripreso nella valutazione.
- **Artifici retorici.** Nessun aggettivo valutativo non attribuito; «follia», «guerra», «assalto», «rivolta» sono citazioni attribuite o titoli dichiarati come tali; «fino a circa 400 MW» è virgolettato dalla fonte.
- **Denominatori.** Le cifre principali hanno un termine di confronto (quota nazionale, punta di domanda, totale lombardo); restano senza denominatore, come dati di singolo caso, gli 8,5 ettari di Zibido e i 23 ettari di Apto (nessuna superficie di riferimento nelle schede).
- **Coerenza interna.** Cifre, stati e conteggi coerenti tra §9.1-9.3 e §9.9; date delle modifiche di novembre coerenti tra §9.4 e §9.5.
- **Marcatori.** 29 marcatori su 13 ID (A005, A007, A008, A011, A012, A013, A014, A015, A017, A021, A050, A056, A061), tutti esistenti e non risolti; `controlla_aperti.py` non segnala ID sconosciuti o risolti. `--blocca` fallisce per i marcatori aperti: non generare PDF né Artifacts.

## Correzione in `report/capitolo_10/sintesi_progetti.md`

P007 (Casalpusterlengo): data dello stato da 2026-11-02 a **2026-11-16**, fonti [F032] [F203] [F195]. Motivo: il controllo cifre (punto 3) ha mostrato che «2/11» in F032 è un decreto senza anno (2025 o 2026, non determinabile) e ha corretto il dataset fissando la data dell'articolo (16/11/2026), come per P010 e P011; la sintesi non era stata rigenerata. Rigenerata con `scripts/sintesi_progetti.py`: il diff tocca solo la riga di P007.

## Scelte editoriali per l'utente

1. **Etichetta della valutazione.** «Valutazione [S]» (§9.6, come nel capitolo 7) indica un giudizio degli autori, non un calcolo con ID in `scenari/`, mentre CLAUDE.md riserva [S] a stime e calcoli. Tenere la convenzione per tutto il libro o introdurre un'etichetta distinta (per esempio «Valutazione degli autori», senza [S])?
2. **Fonti dirette dei critici (A011).** Lo squilibrio resta dichiarato; se l'utente conosce documenti pubblici della rete dei comitati, della CGIL Lombardia o di Coldiretti, indicarli in `fonti/forniti/`.
3. **Modifiche di novembre (A005).** Restano nel corpo del testo come «note solo dalla stampa». Fornire il testo approvato o il BURL chiuderebbe A005 e A015.
4. **Comune di Milano (A061).** L'assenza di posizioni è dichiarata in tre punti (§9.5, §9.7, §9.8): sufficiente così, o ridurre a uno in fase di assemblaggio?
5. **Lunghezza.** Circa 3.950 parole; nessun taglio fatto (A063).

## Parole

3.953 con `wc -w` (tabelle comprese), contro 3.865 della bozza controllata.
