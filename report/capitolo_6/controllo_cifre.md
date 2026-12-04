# Capitolo 6: controllo delle cifre

*4 dicembre 2026. Modello: Opus 5.5 (`claude-opus-5-5`), come sotto-agente di controllo. Base: schede in `fonti/schede/` (F003, F017, F021, F026, F028, F029, F068, F113, F135-F154), `scenari/capitolo_6_calcoli.json`, `scripts/calcoli_emissioni.py`, `scenari/pilota_energia.json`.*

**Script.** `scripts/calcoli_emissioni.py` rieseguito: risultati identici a quelli salvati. Tutti i calcoli [S] ricontrollati in modo indipendente (energia 144,54 / 427,05 / 1.888,66 GWh; prelievo 328,5 GWh; CO2, quote, PREAC, Terna 2030, mercato, incorporate, controlli F143/MIL03/ML9): corrispondono, salvo gli arrotondamenti ai punti 1-2. Aggiunti allo script i campi `min_a` e `max_da` di `C6-quote` (quote con l'altro fattore), che servivano alla tabella 6.8.

**Riscontro sugli originali.** Tentato WebFetch su F021 (www.sbircialanotizia.it) e F151 (www.aib-net.org): entrambi respinti con `PROVENANCE_REQUIRED` (richiesta di permesso senza risposta). Non ritentati; nessun'altra richiesta. Tutti i punti sotto sono verificati **solo sulle schede**. I due domini vanno aggiunti a `fonti/domini_da_approvare.md` dal coordinatore.

| # | Punto | Esito | Intervento |
|---|---|---|---|
| 1 | Tab. 6.8, caso base | 82.249,8 t si arrotonda a 82.200, non 82.300 | Corretto |
| 2 | Tab. 6.8, massimo | Le quote erano solo col fattore 2025 (0,67%; 0,62%), mentre la CO2 è un intervallo; con il 2024: 0,65% e 0,60% | Ora 0,65-0,67% e 0,60-0,62% |
| 2b | §6.8, quota sul totale italiano | Massimo 0,1047% → «al più circa lo 0,10%», non 0,11% | Corretto |
| 3 | Altre cifre di tabella e testo | Minimo, prelievo, sensibilità (49-170, 55-159, 70-101 kt), +3,6%, PREAC (-30,1%; 48,6; 11,9 Mt; 0,69-0,72%), Lombardia energia (0,23-0,68-2,99%), Terna (2,12-2,20 Mt; 3,8-3,9%; 25,8 siti), mercato (61-179-794 kt; 72 kt), F154 (4.650-11.550 t; 0,05-0,14 anni), F143 (24,4%; 10,7%), MIL03 2,53, ML9 -86,5% | Corretti, nessun intervento |
| 4 | Copertura del 60% (F021) | Unica fonte: un articolo di testata minore; testo BURL non letto (A005). È una soglia minima che ammette anche l'autoproduzione, non solo «strumenti contrattuali» | Riformulato come ipotesi di scenario [S] ancorata a una sola fonte di stampa; «strumenti contrattuali» sostituito con «garanzie d'origine o autoproduzione». Marcatore A005 mantenuto |
| 5 | MW di F154 letti come MW IT | Ipotesi già dichiarata; la scheda dice solo «MW di capacità di calcolo» | Esplicitata come ipotesi nostra, con sensibilità: se fossero MW del sito, +4-9% (PUE 1,04-1,09 della tesi). Aggiunto CO2eq contro CO2. Nota anche nel JSON |
| 6 | «Oltre 450 MWt» | La somma è 132 + 270 + «superiore a 50» = più di 452; «superiore a 50» di Bornasco è una soglia nel titolo, non un valore; solo titoli, nessun denominatore; «tre soli» era enfatico | Riscritto: «più di 452 MWt (132 + 270 + superiore a 50)», potenza termica letta nei titoli, nessun totale regionale con fonte |
| 7 | Fattore 192,6 → 199,6 nella valutazione delle tesi (§6.9) | Una sola variazione annua su dato preliminare usata come indizio di traiettoria: selezione di un dato non rappresentativo di una tendenza | Riformulato: +3,6%, una sola variazione, serie storica non letta |
| 8 | Etichette delle cifre dei proponenti (F142, F153) | [O] nella bozza, [D] nel confronto. Secondo CLAUDE.md le fonti di parte valgono per i dati solo se confermate: nessuna conferma | Unificato a [O, dichiarazione del proponente] in `confronto.md` e nel JSON (etichetta `O` per `MIL03_gruppi`, `ML9_gruppi`) |
| 9 | `confronto.md` §4, valore di mercato che «tende a zero» | Nessuna scheda riporta il fattore attribuito alle garanzie d'origine | Sostituito con «dipende dal fattore dello strumento, non riportato dalle schede (non verificato)» |
| 10 | F143 «accademica» | Preprint non revisionato, autori tutti Google, dati di prima parte | Registro e scheda: tipo `altro` con nota (CSV controllato con `fonti_registro.py check`: 149 fonti, nessun problema; modificata una sola riga). Nella bozza: «dati di prima parte non verificati da terzi» |
| 11 | §6.9, «incorporate frazione piccola» [D, tesi, F154] | Lo 0,6-0,7% di F154 è un calcolo della scheda, non dell'autore | Ora [S, calcolo sulla scheda, F154]; la cifra F143 (<5%) resa esplicita. Stessa correzione in `confronto.md` Q5 |
| 12 | §6.9, F150 «55-85 GW aggiuntivi al 2030» | «Aggiuntivi» presuppone l'addizionalità, che per la scheda è un'ipotesi; periodo 2021-2030 | Riformulato: nuova capacità 2021-2030, addizionalità attribuita per ipotesi |
| 13 | §6.9, «molti siti pesano qualche punto percentuale» | Senza denominatore esplicito | Ora «circa il 4% delle emissioni elettriche del 2024, a fattore costante» (C6-Terna-2030) |
| 14 | §6.4, F141 «non riporta valori» [D] | La scheda dice che la lettura non ha estratto valori, non che il documento non li contenga | Riformulato «nella lettura fatta non risultano valori», tolto [D] |
| 15 | §6.2, mix residuo «sola CO2» | La scheda dà l'unità gCO2/kWh ma non descrive i gas del metodo AIB | Precisato «perimetro dei gas non verificato sul metodo AIB» |
| 16 | §6.3, 67,8 = 56,4 + 11,5 | Somma 67,9: differenza di arrotondamento della fonte | Nessuno |
| 17 | Altre cifre di F135, F139, F140, F144, F145, F146, F147, F148, F149, F152, F017, F113 | Coerenti con le schede per valore, unità, anno ed etichetta | Nessuno |

**Non verificabile in questo controllo:** il 60% di F021 e il testo delle modifiche regionali (A005); il perimetro dei gas e il metodo del mix residuo AIB (F151); il significato dei MW di F154; il valore attribuito a Rozzano (270 MWt: totale o ampliamento) e quello effettivo di Bornasco; la versione definitiva dei dati F142; tutte le cifre sugli originali, perché il riscontro web è stato respinto.

**Da decidere (non corretto):** le cifre di F143 restano [D, dati di prima parte]; con la regola sulle fonti di parte si potrebbero etichettare [O], come quelle dei proponenti. È una scelta editoriale: Google non è parte nel dibattito lombardo, ma i dati non sono verificati da terzi.

**Marcatori.** Tutti i ⟦DA CONFERMARE⟧ della bozza mantenuti (17); `controlla_aperti.py` non segnala ID sconosciuti o risolti nel capitolo 6.
