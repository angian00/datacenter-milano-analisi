# Capitolo 6: revisione (blocco C6.4, 2026-12-04)

*Modello: Opus 5.5 (`claude-opus-5-5`), sotto-agente di revisione. Base: `capitolo_6.md` dopo il controllo cifre, `controllo_cifre.md`, `piano.md`, `confronto.md`, schede F140, F143, F149, F150. Nessuna fonte nuova, nessuna cifra nuova, nessun accesso web.*

| # | Punto | Problema | Intervento |
|---|---|---|---|
| 1 | F143 (preprint di autori Google), punto lasciato aperto dal controllo | Cifre di prima parte di un'impresa del settore, non verificate da terzi, ancora [D] | Applicata la lettura più prudente della regola sulle fonti di parte: **[O, dati di prima parte dichiarati da Google]** in §6.2, §6.6, §6.9; le quote 24%/11% restano [S] ma «su cifre dichiarate». Allineati `confronto.md` (Q5) e `scenari/capitolo_6_calcoli.json` (`F143_TPU_v6e_kgCO2e`, etichetta O). Legenda estesa: [O] vale per le cifre che un'impresa dichiara su sé stessa o sui propri progetti. Motivo: Google non è parte nel caso lombardo, ma è un gestore di data center e le cifre (incorporate piccole, peso del metodo di mercato) sostengono una delle tesi del §6.9 |
| 2 | §6.9, tesi favorevole sui PPA | «oltre 270 TWh di PPA nel 2024» [F140]: «oltre» senza base, nessun denominatore, cifra da una fonte non revisionata, non necessaria all'argomento | Tolta (nota 1) |
| 3 | §6.9, «la revisione più critica riconosce» | Superlativo valutativo | «la revisione di studi modellistici citata sotto trova» |
| 4 | §6.9, valutazione PPA | «convergono più di quanto sembri»: formula retorica | «coincidono su un punto: l'effetto dipende dalla costruzione di impianti nuovi» |
| 5 | §6.9, tesi dei proponenti sui gruppi | Prima frase senza attribuzione | Inclusa nella frase attribuita [O, F153] |
| 6 | §6.8, Terna al 2030 | «Il fattore al 2030 sarà diverso»: previsione senza fonte | «Il fattore al 2030 non è noto e le fonti lette non lo stimano» |
| 7 | §6.5, Bornasco | «oltre 50 MWt»: nel titolo è una soglia | «superiore a 50» tra virgolette, come in §6.9 |
| 8 | §6.11 | «quelli annuali hanno effetti modesti», «le fonti convergono»: più forte e diverso da F149 («non significative»); punti senza etichetta o ID; mancava il dato Terna 2030, presente nelle tesi | Riformulato su F149 con il limite dell'addizionalità [F140, F150]; etichette e ID aggiunti; aggiunta la quota Terna 3,8-3,9% |
| 9 | Marcatori | A040, A038, A039 ripetuti nella stessa sezione (3 volte ciascuno) | Convenzione del capitolo 4: al massimo uno per ID per sezione. Ora 16 marcatori (prima 19 secondo `controlla_aperti.py`), tutti gli ID mantenuti; aggiunto il rinvio (A044) in §6.10 |
| 10 | §6.4, altri valori AIB (276,57 e 225,04 gCO2/kWh) | Cifre riportate e dichiarate non riconciliabili, non usate | Tolte dal capitolo (restano in `confronto.md` §4) |
| 11 | Chiarezza | PUE, TPU, HVO non spiegati | Brevi definizioni tra parentesi |
| 12 | §6.1 e §6.11 | Il sommario iniziale ripeteva anche la cifra di mercato e i passaggi di §6.11 | §6.1 accorciato; la cifra di mercato resta in §6.8 e §6.11 |
| 13 | Lunghezza | Frasi ridondanti in §6.3, §6.5, §6.6 (incorporate edificio), §6.7, §6.8, §6.9 | Compresse senza togliere cautele né cifre usate |
| 14 | Bilanciamento | Le tre coppie di tesi sono presentate in versione migliore prima della valutazione; le fonti di parte (Legambiente, comitati, proponenti, F140, F143) sono [O]. Q7 resta squilibrata (nessun operatore, comitati solo via stampa, A011), dichiarato nel testo | Nessuno |
| 15 | Coerenza tabelle-testo | Tabella 6.8, sensibilità, §6.9 e §6.11 coerenti (0,15%; 82.000-85.000 t; 179.000 t; 3,8-3,9%; 86,5%/circa 86%) | Nessuno |

**Parole:** testo senza tabelle, titoli, testata e formula 3.520 (prima 3.754); file intero 3.937 con `wc -w` (prima 4.165). `python3 scripts/controlla_aperti.py` (senza `--blocca`): nessun ID sconosciuto o risolto. `scripts/calcoli_emissioni.py` rieseguito: JSON valido, etichetta F143 conservata.

## Scelte editoriali per l'utente (in ordine di impatto)

1. **Etichetta delle cifre F143.** Applicata la scelta prudente: [O] come per i proponenti. Alternativa: [D, dati di prima parte] perché Google non è parte nel caso lombardo e il preprint è l'unica fonte sull'hardware. Cambia il peso dell'argomento «incorporate piccole» nella tesi del peso contenuto.
2. **Copertura al 60% nello scenario di mercato (§6.8).** Tenere la cifra di 72.000 t, ancorata a un solo articolo di stampa (F021, A005), o sospenderla finché non si legge il testo regionale?
3. **Rapporto con i gas serra lombardi (ultima colonna della tabella 6.8 e 0,7% della distanza PREAC).** Tenerli come approssimazioni CO2 su CO2eq, o toglierli finché A038 non chiarisce il criterio di attribuzione delle emissioni elettriche?
4. **Somma «più di 452 MWt» (§6.9).** Tenerla nella tesi critica (potenza termica letta solo nei titoli, senza denominatore) o lasciare solo le tre potenze separate in §6.5?
5. **Scala del mercato dei PPA (270 TWh, F140).** Tolta per mancanza di denominatore: reinserirla se si trova un totale con fonte (per esempio la domanda elettrica mondiale)?

## Note per il coordinatore

1. La cifra «oltre 270 TWh» resta nella scheda F140 e in `confronto.md`; tolta solo dal capitolo.
2. `confronto.md` §4 conserva i valori AIB 276,57 e 225,04: documento di lavoro, non modificato oltre l'etichetta F143.
3. Punti rimasti aperti dal controllo cifre: 60% di F021 e testo regionale (A005); perimetro dei gas del mix residuo AIB (F151); significato dei MW di F154; 270 MWt di Rozzano (totale o ampliamento) e valore effettivo di Bornasco; versione definitiva di F142; riscontro sugli originali (WebFetch respinto per F021 e F151, domini da approvare).
4. Nessuna voce bloccante per il capitolo 6. Voci marcate: A005, A009, A011, A038-A044.
5. Copia del capitolo prima della revisione solo nello scratchpad della sessione; la differenza si vede con `git diff`.
