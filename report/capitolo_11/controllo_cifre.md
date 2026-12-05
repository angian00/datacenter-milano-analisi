# Capitolo 11: controllo delle cifre (blocco C11.5, prima fase)

Data: 2026-12-05. Modello: Opus 5.5 (`claude-opus-5-5`). Nessun accesso web, nessuna fonte nuova.

Base del controllo: `scenari/capitolo_11_calcoli.json`, `scripts/scenari_capitolo_11.py`, `dati/cap11_*.csv`, `confronto.md`, `piano.md`, `scenari/capitolo_{2,5,6,7}_calcoli.json`, `scripts/calcoli_capitolo.py` (C03, C15), schede citate in `fonti/schede/`, `fonti/registro.csv`, `APERTI.md`.

**Riproducibilità.** Lo script, rieseguito prima delle modifiche, riproduce senza differenze tutti i file `dati/cap11_*.csv` e il JSON. Dopo la modifica (a) cambia solo `cap11_soglie.csv` (quattro colonne nuove) e il JSON corrispondente; i valori esistenti restano uguali.

| Punto | Esito | Correzione |
|---|---|---|
| Cifre del § 11.3-11.9 (griglia, tecnologie, frazioni, siti equivalenti, lettura della potenza, mercato, controllo 0,6, sensibilità, soglie) | Tutte coincidenti con CSV e JSON, arrotondamenti corretti | Nessuna |
| Cifre da altri capitoli (C6-localizzazione, C6-quote, C6-Terna-2030, C6-PREAC, C5, C7, C2-avanzamento, C03, C15) | Coincidenti (C15: 10/57,94 = 17,3%; C7: 13,25-17,67 → 13,3-17,7) | Nessuna |
| Dati [D] contro schede (F002, F005, F010, F012, F023, F117, F118, F120, F121, F125, F128, F129, F135, F145, F147, F151, F164, F090, F021, F079, F003) | Coincidenti | Nessuna |
| Codici Fxxx | Tutti presenti nel registro e con scheda | Nessuna |
| Marcatori ⟦DA CONFERMARE⟧ | 27 ID, tutti esistenti e non risolti; note a piè pagina definite e usate una volta | Nessuna |
| (a) «Prelievo alto/basso» in `cap11_soglie.csv` | La legenda mancava nei dati; il capitolo lo diceva solo nella didascalia della Tabella 11.5, non per le portate del § 11.5 | Colonne `WUE_prelievo_*` e `rapporto_consumo_prelievo_*` generate dallo script; avvertenza in C11-soglie; nuovo `dati/LEGGIMI_cap11.md`; frasi aggiunte alle note `c11-soglia` e `c11-rapporto-consumo` |
| (b) 341,6 GWh (utilizzo 0,6, taglia minima) = esempio F117 a liquido | Nota corretta (coincidenza aritmetica) ma generica | Nota `c11-qualenergia`: precisato «rack a liquido» [F117] e l'identità 50 × 0,6 × 1,30 = 75 × 0,5 × 1,04 = 39 MW medi |
| (c) Mercato con PUE 1,30 contro Tabella 11.3 con 1,10-1,54 | Dichiarato, ma impreciso: solo il caso base di mercato usa 1,30; minimo e massimo (60.736-793.613 t) usano 1,10 e 1,54 | Nota `c11-mercato` riscritta su questo punto |
| (d) CO2 delle previsioni a 10, 14 e 20 TWh senza quota | Non motivato | Nuova nota `c11-quote-previsioni`: quota solo per Terna (già nel cap. 6); per BCG e QualEnergia perimetri diversi e confronto 2030 su 2024; nessun numero nuovo |
| (e) 1.931 m² contro «circa 1.930» | Valore di calcolo C5-F182: 1.931,0 | `confronto.md` uniformato a «circa 1.931» |
| Estremi della griglia contro esempi F117 (segnalato in `confronto.md`, non ancora nel capitolo) | Il capitolo non diceva che 144,5-1.888,7 GWh non sono gli estremi assoluti | Nota `c11-mediana`: 136,7 e 2.146,2 GWh degli esempi F117 [S, C11-tecnologie] |
| Siti equivalenti con sito minimo e massimo (§ 11.3) | Ambiguo: 69,2-138,4 e 5,3-10,6 valgono per la previsione BCG | Aggiunto «Per la previsione BCG» |

Restano invariate, perché già dichiarate in nota: F010 è secondaria e F009 è di un'associazione (confermata da F003); il denominatore lombardo viene dalla stampa (A009); la punta è mensile (A006).
