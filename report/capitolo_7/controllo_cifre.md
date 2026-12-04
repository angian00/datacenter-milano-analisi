# Capitolo 7: controllo delle cifre

*4 dicembre 2026 (blocco C7.4). Modello: Opus 5.5 (`claude-opus-5-5`), come sotto-agente di controllo. Base: schede F014, F025, F041, F078-F080, F155-F174; `scenari/capitolo_7_calcoli.json`; `confronto.md`; `APERTI.md` (A007, A011, A014, A015, A017, A046-A053).*

**Calcoli.** Tutti i 22 calcoli [S] del JSON ricalcolati con python in modo indipendente: corrispondono al JSON e al testo (609 MW; 46,4%; 2 mld; 102%; 8,47/2,33 = 3,6; 26,99 mld; 13,25-17,67 e 7,14-14,0 mln/MW; 11,0 USD/W; 0,5-0,67 addetti/MW; 26,5 mln; 8.000 ULA-anno; 10; 6,5; 3,5-5,2 FTE/MW e 5,2-10,4 volte; 4,47; 73,6%; 7,95 e 89%; IC 1,49-5,41%; 2.081.686, 5.586.472-7.774.084, 4.581.686 EUR; 0,105%; 45,4%; 1,6). Due integrazioni nel JSON (punti 6 e 7).

**Riscontro sugli originali.** Tentato WebFetch, per A053, su biblus.acca.it (F162) e www.fondazioneifel.it (F172): entrambi respinti con `PROVENANCE_REQUIRED` (richiesta di permesso senza risposta). Non ritentati; nessun'altra richiesta (rinunciato anche al riscontro di F025 su mimit.gov.it). Tutti i punti sotto sono verificati **solo sulle schede**. I due domini vanno aggiunti a `fonti/domini_da_approvare.md`.

| # | Punto | Esito | Intervento |
|---|---|---|---|
| 1 | IMU, grandi trasformatori (A053) | Schede: F172 (relazione IFEL) li cita come esempio di elemento che caratterizza il fabbricato, quindi **incluso**; F162 (riassunto BibLus della circolare 2/E) li elenca tra gli esempi di **esclusione** (con turbine, aerogeneratori, linee produttive) e dice inclusi gli impianti elettrici e di climatizzazione «strutturalmente connessi». La bozza riportava la divergenza correttamente, ma ometteva l'informazione di F162 sulla climatizzazione e diceva «non verificata» la classificazione del raffreddamento senza distinguere. `confronto.md` Q5 attribuiva l'inclusione dei trasformatori a entrambe le schede: errato | Bozza §7.6 riscritta con le due letture attribuite e marcatore A053; precisato che resta da verificare se il raffreddamento di un data center sia climatizzazione dell'edificio o impianto di processo. Corretto `confronto.md` Q5 |
| 2 | Etichette K2, PwC, IDA, TEHA | [O] nella bozza, [D] nel confronto per K2 (F169, F025) e PwC (F159). Regola di CLAUDE.md: fonti di parte per le posizioni, non per i dati, salvo conferma primaria; nessuna conferma | Mantenuto [O] nella bozza e dichiarato in testa al capitolo (vale anche per BCG); `confronto.md` uniformato a [O] (K2, PwC) |
| 3 | §7.2, K2 5,3 mld [D, F025] | Incoerente con la regola del punto 2: l'importo è del proponente | Ora [D per l'atto, O per l'importo] |
| 4 | §7.2, «sette programmi, oltre 25 mld» | Nella scheda F025 il corpo descrive due progetti (6,8 mld); i sette programmi e gli «oltre 25 mld» vengono solo dall'integrazione R2 non riscontrata. Il marcatore A014 copriva solo l'elenco | Marcatore A014 esteso alla cifra (§7.1, §7.2, §7.11) |
| 5 | §7.4, cifre K2 di agosto attribuite a F025 | La scheda F025 non registra addetti: 2.000 ULA, 200 e 1.300 si trovano solo nella scheda F169, nel confronto tra i comunicati | Segnalato nel testo e in `confronto.md`; nota aggiunta alla scheda F025 (da riscontrare, A050) |
| 6 | §7.4, moltiplicatore «operativo» 3,8 di PwC | (1.005.080 + 2.778.900) / 1.005.080 = 3,76: il 3,8 sembra includere il posto diretto, il 4,5 no | Testo e JSON (`C7-PwC-moltiplicatore`): interpretazione dichiarata come nostra, non verificata |
| 7 | §7.7, Virginia costo netto 0,52 | Vale solo se il «dollaro di esenzione» è la quota statale; se è l'esenzione totale (928,6 mln, di cui 73,6% statale) il costo netto statale è circa 0,26. La scheda non chiarisce. «Benefici non fiscali» esclusi dal modello: non nella scheda | Testo: due letture (0,52; 0,26) e denominatore non chiarito; tolti i «benefici non fiscali». JSON e `confronto.md` aggiornati |
| 8 | §7.2, BCG «capex aggiuntivo per passare dal tendenziale al pieno potenziale» | La scheda dice solo «con 5-7 mld di capex aggiuntivo»; §7.3 stessa bozza dichiarava che il comunicato non lo dice | Riformulato senza attribuire la base del confronto |
| 9 | §7.2, 46% contro 68% «i perimetri spiegano la differenza» | Anche gli anni sono diversi; spiegazione non verificata. 46% di F157 senza etichetta | «possono spiegare», non verificato; [O, F157] |
| 10 | §7.8, sottostazione «a Zibido» | F171 non dà la posizione (Zibido la chiede); richieste in connessione confrontate con GW IT | Riformulato; dichiarata la non omogeneità (A017) |
| 11 | §7.9, 89% di posti di costruzione in Virginia | Usato senza la riserva sulla ripartizione JLARC (4.400 contro «oltre 8.000» in esercizio) | Aggiunta la riserva |
| 12 | §7.1 e §7.11, effetti «concentrati nelle aree metropolitane» attribuiti a F158 e F168 | Solo F168 ha la distinzione metropolitana; F158 solo direzione | Attribuzione separata |
| 13 | §7.11, «9,79 mln USD/MW per la sola costruzione» | Perimetro non indicato nella scheda F165 | «perimetro non indicato» |
| 14 | §7.9, Città Metropolitana e Lacchiarella | F171: «nessun motivo tecnico ostativo all'avvio della variante»; Lacchiarella «allo stato» | Citazioni precisate |
| 15 | §7.9, 0,8-4,6 mln EUR per caso | Voci eterogenee (bonifica; monetizzazione più contributo) | Dichiarato nel testo |
| 16 | Marcatori A053 | Assenti nonostante la voce copra denominatori e IMU | Aggiunti in §7.2, §7.4, §7.6 (due); Good Jobs First ora con marcatore A047 al posto di «(voce A047)» |
| 17 | Altre cifre (F155, F156, F157, F161, F164, F165, F166, F167, F168, F170, F173, F041, F163, F171, F078-F080) | Coerenti con le schede per valore, unità, anno, perimetro e attribuzione | Nessuno |

**Non verificabile in questo controllo:** divergenza sui trasformatori (circolare 2/E non letta; WebFetch respinto); cifre K2 di agosto sulla pagina F025; ripartizione JLARC (4.400 contro «oltre 8.000») e denominatore della Tabella 2-2; definizione del 3,8 PwC; numero di contee trattate di F168 (301 o 447); numerazione degli articoli della L.R. 11/2026 (F173, A015).

**Da decidere (non corretto):** registro: F025 affidabilità «alta» e F169 «media», pur essendo comunicati MIMIT con cifre del proponente; F161 etichetta [D] nella scheda le cifre IDA, che nel capitolo sono [O]; F166 «primaria per l'ente» nella scheda e «altro» nel registro.

**Marcatori.** `controlla_aperti.py`: nessun ID sconosciuto o risolto nel capitolo 7; marcatori del capitolo da 12 a 20.
