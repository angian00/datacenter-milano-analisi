# Capitolo 1 – Controllo cifre e citazioni (blocco C1.4)

Eseguito il 2026-12-03 da sotto-agente (modello: Opus 5.5, `claude-opus-5-5`). Oggetto: `report/capitolo_1/capitolo_1.md` (non modificato).

## Esito del riscontro sui documenti originali

**Nessuna citazione è stata riscontrata sul documento originale.** Le richieste WebFetch sono state respinte dal sistema di permessi («permission request not answered in time», nessun nuovo tentativo, nessun aggiramento) per: F073 (data.consilium.europa.eu), F067 (arera.it, 231-21alla.pdf), F069 (download.terna.it), F043 (regione.lombardia.it), F057 (nrel.gov), F062 (arera.it, PdS 2025). Le altre fonti non sono state tentate, perché il blocco riguardava tutte le richieste. `fonti/raw/` è vuota: nessun PDF locale da estrarre.

Di conseguenza tutte le citazioni hanno esito **non riscontrabile** sull'originale. Il controllo che segue è di **coerenza tra bozza e schede** (e tra schede e registro). Dove la bozza diverge dalla scheda, si propone la correzione. Il riscontro sull'originale va ripetuto in un'esecuzione con accesso web concesso (proposta: nuova voce in `APERTI.md`, non bloccante, con assunzione provvisoria «citazioni come da schede»).

Legenda: **C** = coerente con la scheda; **DC** = da correggere; **NR** = non riscontrabile sull'originale.

## 1. Citazioni e cifre prioritarie

| # | Riga | Fonte | Esito | Testo attuale → testo proposto |
|---|---|---|---|---|
| 1 | 27 | F008/F073 | NR; C | «gestito da un'azienda, il cui unico scopo è soddisfare e gestire le esigenze dell'azienda stessa»: identico alla scheda F008 (Ricontrollo C1.2). Nessuna modifica. |
| 2 | 90 | F008/F073 | NR; DC (parafrasi) | `di reti, server e archiviazione installati nella sala computer (art. 2, p. 14)` → `di reti, server e apparecchiature di archiviazione «installati nella superficie coperta della sala computer del centro dati» (art. 2, p. 14)`. La virgolettata «la somma della domanda di potenza nominale, espressa in kW» è C. |
| 3 | 91 | F008/F073 | NR; DC (parafrasi) | `carico massimo IT che l'infrastruttura elettrica e di controllo ambientale «è in grado di gestire»` → `carico massimo di reti, server e apparecchiature di archiviazione installati nella sala computer che l'infrastruttura di distribuzione dell'energia e di controllo ambientale «è in grado di gestire»`. La virgolettata è C. |
| 4 | 18 | F008 | C | `500 kW di potenza IT installata` è un'abbreviazione; per coerenza con la convenzione (riga 105) si propone `500 kW di domanda di potenza IT installata`. Facoltativo. |
| 5 | 59 | F008/F073 | C | `reti, server e apparecchiature di archiviazione installati nella sala computer` è parafrasi coerente; facoltativo aggiungere `(nella superficie coperta della sala computer)`. |
| 6 | 92 | F067 | NR; C | «la massima potenza prelevabile in un punto di prelievo senza che il cliente finale sia disalimentato»: identica alla scheda. |
| 7 | 93 | F067 | NR; DC (parafrasi) | `quella contrattuale o, se non prevista, «il valore massimo della potenza prelevata nel mese»` → `se consentito, la potenza contrattualmente impegnata; altrimenti «il valore massimo della potenza prelevata nel mese»`. |
| 8 | 94 | F067 | NR; DC (omissione) | `idem; è un picco di 15 minuti, non una media annua` → `idem; è un picco di 15 minuti, non una media annua (la delibera prevede in alternativa il 70% della potenza massima istantanea)`. La virgolettata è C. |
| 9 | 95 | F069 | NR; C | «Potenza dell'impianto per la quale è richiesto l'accesso alle infrastrutture della rete»: identica alla scheda (Glossario, p. 19, versione 8/7/2013). |
| 10 | 96 | F068 | NR; DC (troncatura) | `«espressa in Watt termici»` → `«espressa in Watt termici o suoi multipli»`. Facoltativo aggiungere `(copia ISPRA, non confrontata con la GU)`. |
| 11 | 101 | F062 | NR; C | Le due virgolettate coincidono con la scheda (Ricontrollo C1.2, p. 48), salvo la maiuscola iniziale di «L'elevato» (adattamento ammesso). Proposta: aggiungere la pagina: `[D, F062]` → `[D, F062, p. 48]`. |
| 12 | 122 | F043 | NR; C con la scheda; **da segnalare** | «pari o superiore a 50 MW e inferiore a 300 MWt»: la scheda F043 riporta la stessa stringa, con «MW» nel primo estremo e «MWt» nel secondo. Non è possibile stabilire se l'incoerenza è nella pagina regionale o nell'estrazione. Proposta, per non attribuire alla fonte un'unità incerta: `di potenza termica nominale totale «pari o superiore a 50 MW e inferiore a 300 MWt», in base al Codice dell'ambiente [D, F043]` → `di potenza termica nominale totale compresa tra 50 (incluso) e 300 MWt (escluso), in base al Codice dell'ambiente (D.Lgs. 152/2006, All. VIII, Parte II, cat. 1.1) [D, F043; nella pagina, secondo l'estrazione, il primo estremo è scritto «50 MW» senza «t»: non riscontrato]`. |
| 13 | 117-120 | F054, F071 | C | Soglie 5/10/50 e 50-300 MW e grandezze attribuite coincidono con le schede F054 e F071; 300 MW «non riportata» in F071: C. |
| 14 | 21, 29 | F054 | NR; C | «il complesso costituito dalla struttura fisica e dall'infrastruttura tecnologica…» e «non riporta la definizione letterale» coincidono con la scheda. Etichette corrette ([D via fonte secondaria], [O]). |
| 15 | 39, 45-46, 99 | F056 | NR; C | «tens or even hundreds of megawatts of IT capacity», 2 MW per l'edge, «contracted grid capacity», definizione di colocation: coincidono con la scheda. Attenzione: la scheda avverte che le citazioni «sono tratte dal riassunto del modello»; il riscontro sul PDF resta necessario. Tipo «secondaria»: ora coerente tra registro e scheda (vedi §3). |
| 16 | 64 | F057 | NR; C | «60 kilowatts (kW) per rack or more»; 75 °F ≈ 24 °C; 100 °F ≈ 38 °C (37,8): coerenti con la scheda. |
| 17 | 111 | F019 | NR; C | «Assuming an average capacity utilization rate of 50%»: coincide con la scheda (p. 7). Proposta: `[D sulla frase, F019]` → `[D sulla frase, F019, p. 7]`. |
| 18 | 59, 61, 137 | F065 | NR; C | 251 W; 31,9%, 14,3%, 15,1%, 4,8%; «The UPS acts as a battery backup» (p. 18); «only about half the power entering the data center is used by the IT equipment» (p. 21, 24 siti): coerenti. |
| 19 | 75-77 | F065 | NR; DC (etichetta) | La scheda dice che le quote 34%, 4%, 2%, 5%, 5% sono un «calcolo di percentuali da tabella riportata nel testo» (Figura 2-1, p. 26); solo il 50% dell'infrastruttura è citato testualmente («comprising 50% of total annual electricity use», p. 25). Proposta: nelle righe 76 e 77, `[D, F065]` → `[S, quote calcolate sui valori della Figura 2-1 di F065]`; la riga 75 resta `[D, F065]`. Somma di controllo: 50+34+4+2+5+5 = 100 [S]. |
| 20 | 145-154 | F061 | NR; C | Descrizioni dei Tier, «may inherently contain single points of failure», «measured in minutes», componenti «permanently installed onsite»: coerenti con la scheda. |

## 2. Altre cifre (F001, F005, F063) e calcoli

| # | Riga | Fonte | Esito | Nota |
|---|---|---|---|---|
| 21 | 72-74, 80 | F063 | NR; C | 36% → 31%, 3,4% → 4,5%, 55% (2030, riferimento), 192 TWh = 4,7%: coerenti con la scheda. |
| 22 | 137 | F063 | C (calcolo) | 1 − 1/1,55 = 0,355 → «circa 35%»; 1 − 1/1,45 = 0,310 → «31%»: corretti [S]. |
| 23 | 78 | F001 | NR; C | circa 7% (hyperscale efficienti), oltre 30% (enterprise meno efficienti): coerente con la scheda («>30%»). |
| 24 | 139 | F005 | NR; C | 1,54, n = 681, stabile da sei anni, 15% con PUE ≤ 1,3: coerenti. |
| 25 | 11 | — | DC (conteggio) | `Le fonti usano almeno sei grandezze di potenza diverse` → `Le fonti usano almeno sette grandezze di potenza diverse` (la tabella del §1.5 ne elenca sette, energia esclusa; più la «potenza media standard» di Terna, non definita). |
| 26 | 165 | — | DC (completezza) | `F053, F056, F062, F063, F064, F065, F067, F069, F070.` → `F019, F053, F056, F062, F063, F064, F065, F067, F069, F070, F073.` (F019: letta circa metà del testo, registro; F073: letti solo artt. 1-2, scheda). |

## 3. Incongruenze tra schede, registro e definizioni (corrette in questa esecuzione)

| Punto | Prima | Dopo | File |
|---|---|---|---|
| Tipo di F056 | scheda: primaria; registro: secondaria | scheda allineata a «secondaria» (studio esterno commissionato, redatto da PwC e PSNC); affidabilità scheda allineata a «media» | `fonti/schede/F056.md` |
| F070 e Reg. 2024/1364 | la scheda indicava il regolamento come fonte della «definizione "centro di dati"» | correzione: il regolamento non contiene una definizione generale (solo tre tipologie e grandezze, art. 2); il registro non conteneva l'attribuzione | `fonti/schede/F070.md` |
| Definizione L.R. 11/2026 | `[D su F054]` | `[D via fonte secondaria, F054: testo riportato da un sito tecnico, non verificato sul BURL]` | `report/capitolo_1/definizioni.md` |
| Intestazione F008 | «Letto via copia BOE della GUUE; da confermare su EUR-Lex» (contraddetta dalle sezioni successive) | stato delle letture: art. 1, art. 5, All. III su EUR-Lex (P6); artt. 1-2 sul testo del Consiglio (F073); BOE bloccata | `fonti/schede/F008.md`, nota F008 in `fonti/registro.csv` |
| Affidabilità F058 | scheda: alta (identità) / registro: da_verificare | scheda allineata a «da_verificare» (contenuto non letto) | `fonti/schede/F058.md` |
| Affidabilità F062 | scheda: alta / registro: media | scheda allineata a «media» (lettura parziale, estrazione automatica); nota del registro aggiornata (frase ricontrollata in C1.2) | `fonti/schede/F062.md`, `fonti/registro.csv` |

`python3 scripts/fonti_registro.py check`: OK, 71 fonti, nessun problema.

## 4. Riepilogo

- Da correggere nella bozza (parafrasi, etichette, conteggi): punti 2, 3, 7, 8, 10, 12, 19, 25, 26; facoltativi 4, 5, 11, 17.
- Nessuna cifra della bozza contraddice le schede.
- Riscontro sugli originali: **non eseguito** per blocco dei permessi; tutte le citazioni restano «da estrazione automatica».

## 5. Secondo tentativo di riscontro (A018, 2026-12-04)

Eseguito da sotto-agente (modello: Opus 5.5, `claude-opus-5-5`), solo con WebFetch. Tre domini diversi respinti dal sistema di permessi; per regola il tentativo si è fermato al terzo rifiuto. Nessun nuovo tentativo sugli stessi URL, nessun aggiramento. `fonti/raw/`, `fonti/testo_completo/` e `fonti/forniti/` non contengono copie locali.

| Fonte | Esito | Differenze trovate | Correzione proposta |
|---|---|---|---|
| F073 (data.consilium.europa.eu) | NR: «permission request not answered in time» | nessuna verificabile | nessuna nuova; restano i punti 1-5 del §1 |
| F067 (arera.it) | NR: richiesta non inoltrata (permesso precedente non risposto) | nessuna verificabile | nessuna nuova; restano i punti 6-8 |
| F069 (download.terna.it) | NR: come sopra | nessuna verificabile | nessuna nuova; resta il punto 9 |
| F008, F068, F062, F043, F057, F056, F065, F061, F063, F054, F071, F005, F001, F019 | non tentate (arresto dopo 3 domini respinti) | — | restano le correzioni dei §1-2 (coerenza con le schede) |

Esito: 0 citazioni riscontrate sull'originale. Il riscontro richiede che l'utente approvi le richieste WebFetch durante l'esecuzione (o pre-autorizzi i domini), oppure che fornisca i PDF in `fonti/forniti/`. A018 resta aperta; assunzione provvisoria invariata («citazioni come da schede»).
