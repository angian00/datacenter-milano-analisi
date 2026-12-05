# Capitolo 10: rassegna dei progetti previsti. Piano di lavoro (blocco C10.1, 2026-12-05)

Nessuna bozza in questo blocco. Base: `dati/progetti_data_center.csv` (27 righe), `report/capitolo_10/sintesi_progetti.md`, schede esistenti, voci A012-A014, A017, A027, A031, A034, A039, A046, A050, A061. Nessuna fonte nuova e nessun accesso web. Le schede indicate sotto sono state individuate dai titoli e da righe estratte, non rilette per intero.

Confine con il capitolo 9: là il quadro territoriale e gli attori; qui i progetti, riga per riga, con definizioni, stato, data e prova.

## Domande e copertura

| Domanda | Fonti disponibili | Copertura | Cosa manca |
|---|---|---|---|
| Q1. Quali progetti risultano da fonti pubbliche e con quale criterio sono stati cercati? | dataset, `dati/LEGGIMI_progetti.md`, F025-F052 | parziale | rassegna non completa: nessuna riga per Como, Campania, Sicilia, Abruzzo; Veneto, Emilia-Romagna, Lazio, Toscana non coperte |
| Q2. A che punto è ciascun progetto, a quale data, con quale prova? | dataset | parziale | P003-P005 solo titoli; P008, P009 senza data; «in costruzione» (P010) solo da stampa |
| Q3. Quale potenza è dichiarata, e con quale definizione? | dataset, F049, F051, F142, F153, F182, F188, F189, F191 | scarsa | IT in colonna per 2 righe su 27, prelievo per nessuna; MWt, «MW non definiti» e IT non si sommano né si convertono (A017) |
| Q4. Quali investimenti sono dichiarati? | F025, dataset (11 righe con valore) | parziale | programmi e siti si sovrappongono; definizione di investimento (A046) |
| Q5. Quali sono programmi e quali siti, e quali relazioni sono provate? | F025, F044, F049, F191 | parziale | P014/P009, P015/P010/P019, P013/P027; P001 e P002 distinti solo secondo la stampa |
| Q6. Cosa si sa di acqua, calore, gruppi di emergenza, rumore per progetto? | F047, F142, F153, F182, F183, F189, F190 | scarsa | fabbisogno idrico (A031), recupero di calore (A034), ore dei gruppi (A039) |
| Q7. Quali posizioni di enti e comitati, e da quale fonte? | dataset, F163, F171, F174, F189, F195, F202, F203 | parziale | documenti diretti dei comitati pochi (A011); Comune di Milano senza atti trovati (A061) |
| Q8. Ex cotonificio Cederna | F030, F031 | scarsa | nessuna istanza riportata; aggiornamento da cercare |
| Q9. Dove può un lettore controllare da sé? | A013, F013, F043 | parziale | albo e portali comunali; portale MASE spesso non leggibile |

## Aggiornamento del dataset fatto in C10.1

- P001: aggiunte F171, F191, F202 (posizioni del report del 26/5/2026; mozione per la moratoria; aree agricole; sottostazione condivisa).
- P002: aggiunta F191. Stato da «non verificato» a **istanza** (VIA in corso secondo la stampa, 1/9/2026), nome «Campus Apto»; i 300 MW non definiti stanno solo in nota.
- P007: in nota i dati di progetto e le tappe VAS di giugno-agosto 2026 [F203, F195].
- P009: corretto il refuso. P006: tolto lo spazio nell'elenco delle fonti.
- P014: i 96 MW IT [F049] restano in nota e non entrano nella colonna `potenza_it_mw`, come deciso in C9.4 (coprono MXP1 e MXP2, non l'intero programma). La voce «potenza IT di P014» è chiusa così.

## Lavoro per C10.2

**A. Da schede esistenti (prima di cercare fonti nuove).** Un sotto-agente `haiku` estrae, `opus` controlla:

- siti non ancora in tabella: Amazon a Zibido, via Longarone (61,9 MW, VIA, stampa [F191]); Bornasco, progetti Microsoft e Vld [F188]; Settimo Milanese MIL03 [F142, F182] e ML9 [F153]; Rho, area ATU4 [F163]; Brescia, via Milano, Data Center Intred [F183]; verificare per ciascuno se coincide con una riga esistente (per esempio P005 o P027);
- righe da completare: P003 ex CISE Segrate [F189]; P004 Rozzano [F190]; P013/P027 Rho e Pero [F174].

**B. Fonti nuove (al massimo 10).** In ordine: (1) stato di P003-P005; (2) Cederna dopo il 1/11/2026; (3) esito VAS di Casalpusterlengo (P007); (4) Adriatic DC nel 2026 (P020-P022); (5) Trino dopo luglio 2026 (P017); (6) regioni non coperte; (7) atti dei programmi (A014); (8) K2 (A050). Prima di ogni WebFetch controllare `fonti/domini_da_approvare.md`.

**C. Dopo il congelamento del dataset.** Rigenerare `scripts/sintesi_progetti.py`, `scripts/calcoli_capitolo_9.py` e `scripts/figure_cap9.py` e riallineare nel capitolo 9 i conteggi (oggi riportano 21 righe lombarde con 4 istanze e 5 non verificate; dopo C10.1 sono 5 e 4), una volta sola, spiegandolo nel rapporto.

## Esito C10.2 (2026-12-05)

Fatti A e B (fonti F204, F205, F207, F208, F210-F212; non coperte: regioni mancanti, atti dei programmi A014, K2 A050). Dataset: 33 righe, congelato per C10.3a. Cederna: novità di stampa del 10/11/2026 [F208], nessuna istanza riportata. Il punto C resta da fare (blocco C10.3a). La tabella delle domande sopra descrive la situazione prima di C10.2.

## Struttura proposta (da confermare nella bozza)

1. Criterio di ricerca, data e limiti. 2. Come leggere la tabella: stati, tipi di prova, grandezze di potenza. 3. Lombardia: Milano, Pavia, Lodi, altre province. 4. Altre regioni. 5. Programmi multi-sito e sovrapposizioni. 6. Il caso Cederna, una riga tra le altre. 7. Dove controllare. 8. Cosa non si sa.

Elementi visuali previsti (blocco VIS-10): tabella della rassegna impaginata; righe per stato e regione; completezza dei campi (quante righe hanno potenza IT, prelievo, investimento, data).

Blocchi successivi: C10.2 (dataset e fonti), C10.3 (bozza), C10.4 (controllo cifre e revisione, chiusura di A012), VIS-10.
