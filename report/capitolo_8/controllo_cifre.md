# Capitolo 8: controllo delle cifre (blocco C8.4, 2026-12-04)

Modello: Claude Opus 5.5 (`claude-opus-5-5`), sotto-agente di controllo. Nessun accesso web, nessuna fonte nuova, nessuna lettura di `fonti/raw` o `fonti/testo_completo`.

**Che cosa è stato controllato.** Tutte le cifre, date, soglie, scadenze, citazioni, etichette e attribuzioni di `capitolo_8.md` e `confronto.md`, confrontate con le schede F002-F004, F008, F013-F017, F021, F022, F043, F052, F054, F055, F071-F073, F094-F099, F102-F114 e con `fonti/registro.csv`; ricalcolo dei tre calcoli [S] di `scenari/capitolo_8_calcoli.json`; voci A005, A007, A008, A010, A011, A015, A016, A017, A020, A025, A026, A027 di `APERTI.md`.

## Punti obbligatori

| Punto | Esito | Intervento |
|---|---|---|
| Art. 8 DL 21/2026, comma 8 (220 kV) | Corrisponde a F055, ma da estrazione frammentaria | Aggiunta l'avvertenza nel testo (§8.5), nella tabella §8.2 e in `confronto.md` |
| Attribuzione dell'art. 8 al DL 21/2026 | F013 (primaria) la conferma: «procedimento unico ex art. 8 D.L. 21/2026 (conv. L. 49/2026)». `confronto.md` diceva «solo un commento legale»: **errato** | Corretto `confronto.md`; nel capitolo precisato che a mancare è la conferma sull'estrazione del testo GU (F055), non la conferma in sé; nota in F055 e nel registro |
| Tra 150 e 300 MWt (A026) | Il nodo è reale, ma più ampio: secondo F099 la competenza statale vale per gli allegati II **e II-bis**, quindi anche per la verifica di assoggettabilità 50-150 MWt. Il doppio livello (valutazione statale, AIA regionale) vale da 50 MWt | Corretti l'elenco puntato in §8.5, la tabella §8.2 e la discordanza 4 di `confronto.md`; aggiunto il marcatore A026. **Da fare per il coordinatore:** allargare il titolo di A026 a "50-300 MWt" |
| Valutazione d'impatto sanitario a 300 MW (F099) | La scheda scrive «MW» per impianti di combustione, senza "t" | Nel capitolo: unità dichiarata ambigua e distinta dai 300 MWt della competenza AIA. In `confronto.md` la frase «300 MW solo in F054» era **errata** (300 compare anche in F013, F043, F099): corretta |
| Soglia AIA | F043 «pari o superiore a 50 MW» (e «inferiore a 300 MWt»); F099 «superiore a 50 MW»; F013 «50-300 MWt» | Il capitolo (§8.2) lo diceva già correttamente; aggiunta la nota in `confronto.md` e in F099 |
| Contributo di costruzione F015 contro F104/F021 | F015: +100% / +200%; F104 e F021: «al 300%» / «al 500%». Le basi possono differire | Capitolo già corretto nel merito; tolte le virgolette («aumento del 100%», «contributo al 300%») che simulavano citazioni letterali assenti nelle schede; aggiunta l'avvertenza in `confronto.md` |
| Acqua e rinnovabili F021 contro F104 | Circuito chiuso e recupero del calore solo in F104; limiti all'acqua con eccezioni solo in F021; 60% «almeno» in F021, «quota di riferimento» in F104 | Capitolo già corretto; `confronto.md` attribuiva il circuito chiuso a entrambe: **corretto** |
| Data del 30/11 | Solo F021. F022 è del 30/11 e precede il voto, senza indicarne la data; F104 non la indica | Capitolo già corretto; `confronto.md` (discordanza 5 e §4) attribuiva la data anche a F022: **corretto** |
| F104 e soglie 5/10/50 MW | F104 riporta solo 5 MW («potenza di connessione», variante al PGT). `confronto.md` gli attribuiva 5/10/50: **errato**, corretto. F071 dà 5 MW per «insediamento produttivo» nella legge originaria, non per la variante: la tabella §8.2 citava F071 per la variante, corretta (solo F104). F021 riporta 5 e 10 MW (destinazione produttiva, conferenza di concertazione) | Corretti tabella §8.2, §8.6 (prima frase sulle soglie: «solo da due commenti legali» non era vero) e terzo punto dell'elenco delle modifiche |
| Data di trasmissione del rating UE | Né F095 né F096 la indicano. Il capitolo lo dichiara | Avvertenza del calcolo nel JSON resa esplicita (si usa la data della proposta solo a fini illustrativi) |
| Art. 36 della direttiva | F097: termine dell'11/10/2025 per l'art. 12, parr. 2-5, e l'allegato VII. Capitolo corretto; `confronto.md` ometteva i paragrafi | Corretto `confronto.md`; nota in F097: il par. 1 (obbligo dal 15/5/2024) non compare nell'elenco letto, da verificare (A016) |
| Etichetta per F015 | F015 è `advocacy_pro`: per le regole del libro non dà dati senza conferma primaria. L'affermazione in §8.6 era senza etichetta | Etichettata «[D via fonte secondaria, F015; fonte di parte, non confermata sul testo di legge]»: resta usata solo come descrizione del testo precedente, non come dato confermato. Nota in F015. Alternativa per la revisione: riformularla come contenuto riferito da Assolombarda senza [D] |

## Calcoli [S] ricalcolati

- C8-DL131-prima-scadenza: 17/9/2024 + 60 giorni = 16/11/2024. Confermato.
- C8-rating-fine-controllo: 21/9/2026 + 2 mesi = 21/11/2026. Confermato (con l'ipotesi sulla data di decorrenza).
- C8-IDA-corrispettivo-richiesta: 500 × 100 = 50.000 EUR; 50.000 / 2.500 = 20; 500 × 5 = 2.500 EUR. Confermati.

## Altre correzioni

- §8.9: la citazione di Urso era «chiaro e condiviso»; F052 riporta «un quadro di regole chiare e condivise». Corretta.
- §8.9: aggiunta la verifica di assoggettabilità (50-150 MWt) accanto alla VIA nel punto sull'«assenza di VIA».
- §8.5: aggiunto il marcatore A027 sulle durate effettive (voce aperta, prima assente dal testo).
- `confronto.md`, discordanza 8: la scheda F114 indica già il tipo «altro», come il registro; la discordanza non c'è più.
- Registro: nota di F055 aggiornata (attribuzione confermata da F013; comma 8 frammentario). `scripts/fonti_registro.py check`: nessun problema.

Controllati e conformi alle schede: 500 kW e 1 MW; 6/6/2024; 15/5/2024, 15/9/2024, 15/5/2025; 21/9/2026; 14/12/2026 e secondo trimestre 2027; 12 e 18 mesi della proposta CADA; L. 49/2026; 10 mesi, 60 giorni; L.R. 3/6/2026 n. 11 e BURL n. 23 del 5/6/2026 (da fonte secondaria); DGR XII/6645 e XII/6646 del 3/8/2026, BURL SO n. 35 del 28/8/2026; voti 41-24-2; delibera ARERA 12/2026 del 3/2/2026, scadenza 28/2/2027; proposta IDA (2.500 EUR, 500 EUR/MW, 50%, 90 giorni, 100 MW); 42, 44 e circa 100 GW; 24/2 e 26/2/2026, cinque proposte; 27/11/2026; prot. MASE del 20/12/2023; nota MASE 155457 del 21/7/2026; DGR XII/6332.

## Resta non verificato

- Contenuto del comma 8 e collocazione dell'art. 8 sul testo GU (A015); testo BURL della L.R. 11/2026 e grandezza delle soglie (A015); modifiche votate e loro data (A005); DGR su BURL (A008).
- Elenco dei paragrafi dell'art. 12 nell'art. 36 della direttiva (A016).
- Data di trasmissione ed esito del rating UE.
- Base di calcolo del contributo di costruzione nelle tre fonti.
- Coordinamento tra valutazione ambientale statale e procedimento unico regionale da 50 a 300 MWt (A026).

## Esito di `scripts/controlla_aperti.py`

Nessun marcatore con ID sconosciuto o già risolto (122 marcatori, 23 voci non risolte, 1 bloccante, fuori dal capitolo 8). `--blocca` fallisce perché restano marcatori aperti: non generare PDF né Artifacts.

**Da aggiornare in `APERTI.md` (non modificato in questo controllo):** A015, avanzamento C1.2 («attribuzione confermata solo da un commento legale»): ora c'è anche F013; A026: allargare a 50-300 MWt.
