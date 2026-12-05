# Capitolo 10: controllo delle cifre (blocco C10.4, 2026-12-05)

Modello: Claude Opus 5.5 (`claude-opus-5-5`), sotto-agente di controllo. Nessun accesso web (0 WebFetch), nessuna fonte nuova, nessuna lettura di `fonti/raw` o `fonti/testo_completo`.

**Che cosa è stato controllato.** Cifre, date, soglie, stati, etichette, attribuzioni, codici Fxxx e marcatori di `capitolo_10.md`, confrontati con le 48 schede citate (dopo le correzioni), con `fonti/registro.csv`, con `dati/progetti_data_center.csv`, con `APERTI.md`; ricalcolo di `scripts/calcoli_capitolo_10.py`. Tutte le righe P001-P033 sono presenti nelle tabelle 10.2-10.8 (P013-P016 nella 10.8) e coincidono con il dataset per stato, data, prova, potenza, investimento e fonti, salvo le correzioni sotto. Conteggi coerenti con il capitolo 9 (27 righe lombarde: 8 annunci, 8 istanze, 3 ipotesi, 1 cantiere, 7 non verificati) e con `sintesi_progetti.md`.

## Punti obbligatori

| Punto | Esito | Correzione |
|---|---|---|
| (1) P019, 2 mld nella colonna «investimento dichiarato» | Confermato: F041 (e la rilettura R4) attribuisce i 2 mld a F. Di Pino (Opera Prima, opposizione), non al proponente. Una cifra di parte non va nella colonna | Dataset: `investimento_mld_eur` = non verificato, cifra nelle note. LEGGIMI: colonna = importi dichiarati da proponente o ente. Righe con investimento **11 → 10** (sei di sito): script, JSON, `sintesi_progetti.md` rigenerati; §10.2 e tabella 10.3 corretti; nuova nota `c10-investimento-terzi` |
| (2) P023, «da ottenere» (dataset) contro «non verificato» (F038) | La nota R4 attribuiva a F038 «autorizzazione unica e commissario da ottenere», che vengono da F051 (proponente) e, per la sola autorizzazione non rilasciata, da F025. F038 non riporta lo stato | Nota di P023 riscritta con le fonti giuste; scheda F038 annotata; §10.5 e nota `c10-sulcis`: «alla data del comunicato l'autorizzazione unica non era rilasciata [D, F025]», stato successivo non verificato |
| (3) F204 rimanda a F206, eliminata | Confermato. F206 era la pagina «Procedimento Unico Centri Dati: … procedimenti in corso», cioè F013 (stesso titolo e URL nel registro) | Scheda F204: rimando a F013. Nessun altro rimando a F206/F209 fuori dai rapporti storici e dallo script C10.2 (che lo dichiara) |
| (4) Cap. 9: ordine dei codici presso i MWt; 64 MWt di MIL03 [O] contro prova D | Ordine errato: F026 è Segrate, F027 Lacchiarella, F028 Rozzano; mancava l'etichetta. Su MIL03 nessuna contraddizione reale: la colonna `prova` riguarda lo stato della riga (procedura letta su documenti pubblicati dal MASE), mentre la cifra è dichiarata dal proponente in una bozza, quindi [O] secondo la convenzione dei capitoli 9 e 10 | Cap. 9: «[D, F027, F028, F026]», «[O, F142, F182]» e nota `c9-mil03` che spiega la differenza. Cap. 10: procedura [D, F142], 64 MWt [O, F142, F182]; F182 non è datata (solo F142 è del 2023). LEGGIMI: definizione di `prova` precisata. Nota a P031 |
| (5) F025, Gonnesa «fino a 30 MW» | La scheda dice «fino a 30 MW», senza definizione; capitolo (nota `c10-tab-regioni`) e dataset scrivevano «circa 30». F051 dice «up to approximately 30 MW» di capacità IT per la fase 1 | Dataset: «fino a circa 30». Capitolo: «fino a circa 30 MW IT» (F051), «fino a 30 MW» (F025), «fino a 100 MW» totali. Nota di controllo nella scheda F025 |
| (6) Undici legami tra righe | Uno provato, sei probabili, quattro incerti; il conteggio regge. Per ciascuno che cosa dice la fonte è ora nel JSON (`C10-sovrapposizioni`, campo `dettaglio`). In sintesi: **P024/P014** sigla MXP2 in F044 e F049 (provato); **P009/P014** F025 (R2) e F032, F044 non cita Tavazzano; **P027/P013** F045 (proponente Amazon), F025 (R2), F046, e F174 (il Comune di Rho richiama l'art. 13 DL 104/2023 per l'intervento, senza nominare Amazon: indizio nuovo); **P028/P013** F191, F025, F046; **P010/P015** F032, F025; **P019/P015** F041, F025; **P032/P016** F153, F025, F039; **P005/P029** solo F207 (bassa affidabilità); **P005/P030** nessuna fonte; **P001/P002** F191 li dice distinti; **P008/P009** F032 li tratta come distinti senza escludere un legame. Nessuna fonte letta collega un singolo sito «probabile» al programma | §10.6 riscritto con le fonti per gruppo e nota `c10-coppie-probabili`; tolta l'etichetta [S] (giudizio, non calcolo). Nota a P027 |
| (7) Trino, 2027/2028 | Le date vengono solo da F036 (notizia della Regione Piemonte, scheda haiku non ricontrollata) come «previsti»; non è detto se il calendario sia della Regione o di TechBau. F212 (aggregatore) indica il 2029 | Etichetta da [D, F036] a **[O, F036]** con «sono previsioni, non atti»; nota `c10-trino` estesa. Nota di P017 attribuita |
| (8) Elenco dei programmi in F025 (A014); definizione di «investimento» (A046) | A014: l'elenco resta non riscontrato sulla pagina, ma altre schede ne confermano una parte (Amazon F046; Equinix e Trino F039; Trino F036; siti Vantage F044; Tavazzano e Bertonico F032; Rho/Pero F174). Senza conferma: 8 mld Vantage, circa 3 mld EdgeConneX con Opera e Pieve Emanuele, numero dei programmi e totale «oltre 25 mld». A046: nessuna scheda definisce perimetro, anni o apparecchiature degli importi dichiarati; la voce riguardava il rapporto PoliMi, ma copre anche il capitolo 10 | Nota `c10-tab-programmi` estesa; note in F025 e in `APERTI.md` (A014, A046). Marcatori invariati |
| (9) MW IT di progetto rispetto alla potenza installata [F091] | Stessa grandezza (MW IT) e denominatore dichiarato; ma il numeratore è capacità di progetto [O] e il denominatore stock a fine 2025. Regge come ordine di grandezza per MXP2 (32/414 = 7,7%, esercizio atteso dopo il 2025) e Sulcis (30/609 = 4,9%). **Non regge** per i 96 MW di MXP1+MXP2 (23,2%): lo stato di esercizio di MXP1 a fine 2025 non è verificato, quindi il numeratore può essere già nel denominatore. Errore anche nella nota: i 414 MW IT sono un dato di F091, la «ricostruzione» riguarda il perimetro (cap. 9) | Tolto il 23% da script, JSON e §10.6 (nota `c10-vantage-96` spiega perché). Riformulati i due rapporti rimasti («di progetto», «secondo l'Osservatorio», etichette [S] e [D, F091] separate) e la nota `c10-mxp2` |

## Calcoli [S] ricalcolati

Lo script riproduce tutti i conteggi del capitolo. Cambiano solo: `C10-investimenti` (sei righe di sito, senza P019), `C10-completezza` (investimento 10 su 33), `C10-IT-su-installato` (senza 96/414), `C10-sovrapposizioni` (aggiunti `per_grado` e `dettaglio`). Confermati: 33 righe (4 programmi); stati 14/8/3/1/7; Lombardia 27, altre 6; province MI 13, LO 5, MI;LO 2, PV 4, BS 3, 24 in MI-LO-PV; prova D 11, operatore 1, solo titolo 3, stampa 16 (13 in Lombardia), non verificato 2; potenza IT 2, MWt 5, altra 12, nessuna 15; date 23 (2023: 1, 2024: 1, 2025: 5, 2026: 16; ultima 26/11/2026); completezza 27/26/23/15/11.

**Script rigenerati:** `calcoli_capitolo_10.py` (modificato) e `sintesi_progetti.py`. `calcoli_capitolo_9.py` rieseguito: JSON invariato. `figure_cap9.py` non rieseguito: usa solo gli stati lombardi, che non cambiano.

## Altre correzioni

| Punto | Esito | Correzione |
|---|---|---|
| Competenza statale «da 300 MWt» attribuita a F043 (§10.2, §10.3, §10.10) | F043 non dice nulla sopra 300 MWt (lo nota anche il dataset); lo dice F013. F043 copre la fascia 50-300 e i siti strategici | Codici ridistribuiti: F013 per la soglia di 300, F013 e F043 per la fascia e i siti strategici |
| Casalpusterlengo, «la società Cimi» [F203, F195] | Cimi è nominata solo da F032 | Aggiunto F032 |
| Nota `c10-tab-stati` | Anche gli stati «istanza» di Apto (P002) e Amazon a Zibido (P028) vengono dalla stampa [F191] | Aggiunti |
| Opera, «60 MW indicati come consumo» e nota che diceva «definizione non indicata dalla fonte» | Contraddizione interna. Il dataset riporta la rilettura R4 (registro: «contenuto riletto e precisato in P019»); la scheda F041 non era stata aggiornata | Scheda F041: trascritta la correzione R4 dal dataset. Nota `c10-opera` riscritta |
| Adriatic DC, MW come [D via stampa] | Sono cifre del proponente riportate dalla stampa | Aggiunto [O, F037] alle cifre |
| Cederna, parere di Terna [D via stampa, F030] | Il dato è nella nota R4 di P006, non nella scheda F030 (già segnalato in C9.4) | Nota `c10-cederna-terna` |
| Intestazione del capitolo | Dataset «congelato in C10.2» | «corretto in C10.4», rimando a questo file |

## Resta non verificato

- Elenco dei sette programmi e importi di Vantage (8 mld) ed EdgeConneX (circa 3 mld) sulla pagina F025 (A014).
- Se il calendario di Trino sia della Regione o del proponente; data di F038 e F182.
- Se MXP1 fosse in esercizio a fine 2025 e se rientri nei 414 MW IT di F091; perimetro di «Milano» in F091 (A017).
- Che cosa comprendono gli importi dichiarati (A046).
- I «60 MW come consumo» di Opera e il parere di Terna per il Cederna dipendono dalla sola rilettura R4 registrata nel dataset, non da una scheda completa.
- `controlla_aperti.py`: nessun marcatore con ID sconosciuto o risolto nel capitolo 10 (A012, A013, A014, A017, A027, A031, A034, A039, A046, A050, A061). `fonti_registro.py check`: nessun problema. Tutti i codici Fxxx del capitolo hanno riga nel registro e scheda.

Nessuna nuova voce in `APERTI.md`; aggiunte note ad A014 e A046.
