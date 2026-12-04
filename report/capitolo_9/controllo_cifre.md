# Capitolo 9: controllo delle cifre (blocco C9.4, 2026-12-04)

Modello: Claude Opus 5.5 (`claude-opus-5-5`), sotto-agente di controllo. Nessun accesso web (0 WebFetch), nessuna fonte nuova, nessuna lettura di `fonti/raw` o `fonti/testo_completo`.

**Che cosa è stato controllato.** Tutte le cifre, date, soglie, etichette, attribuzioni, ID fonte e marcatori di `capitolo_9.md`, confrontati con le 53 schede citate (F002-F203) e con F044 (per i siti Vantage), con `fonti/registro.csv`, con `dati/progetti_data_center.csv` e con `APERTI.md`; ricalcolo dei 12 calcoli [S] con `scripts/calcoli_capitolo_9.py`. `confronto.md` e `piano.md` non sono stati corretti (fuori dal mandato di questo blocco), salvo dove indicato.

## Punti obbligatori

| Punto | Esito | Correzione |
|---|---|---|
| (1) F018: 414 MW, 33 impianti attivi, media «sotto 10 MW» | Il calcolo 414/33 = 12,5 MW è giusto. Ma la scheda F018 non dice su quale perimetro sia calcolata la media (Città metropolitana, Lombardia o Italia, circa 200 strutture): «il comunicato non è coerente» era una delle letture, non l'unica | §9.1: aggiunta la terza lettura (media su altro perimetro). Avvertenza del calcolo C9-F018-media-implicita riscritta con le tre letture |
| (2) 96 MW IT di Vantage nelle note di P014 | F049: «capacità italiana complessiva con MXP1: 96 MW IT», dichiarata dall'operatore. F044: MXP1 Melegnano, MXP2 Settimo Milanese, MXP3 Cornaredo. I 96 MW comprendono i 32 MW di P024 e non coprono Cornaredo e Tavazzano: escluderli dalla colonna del programma è corretto. La nota del dataset diceva «a completamento» e «non in esercizio», due affermazioni che la scheda non contiene | Nota di P014 riscritta (perimetro MXP1+MXP2, stato di esercizio non verificato). §9.2: dichiarati i 96 MW [O, F049] con il loro perimetro e il motivo per cui non sono in colonna; comune di MXP2 attribuito a F044, non a F049. §9.9: «nella colonna dedicata» |
| (3) Data dello stato di P007 (Casalpusterlengo) | `data_stato` 2026-11-02 non regge: F032 (16/11/2026) cita un «decreto del 2/11» senza anno. F203 (15/6/2026) dà il parere favorevole all'avvio a novembre 2025 e la verifica di VAS in corso (conferenza il 28/7/2026); F195 (6/8/2026) la verifica di assoggettabilità a VAS (45 giorni). Il decreto può essere del 2025 (avvio) o del 2026 (esito della verifica): non determinabile | Dataset: `data_stato` = 2026-11-16 (data dell'articolo, come P010 e P011); fonti F032;F203;F195; posizione del Comune (parere favorevole, nov. 2025, via stampa) e nota sull'anno incerto. §9.5: «a novembre 2025». **Da fare:** `report/capitolo_10/sintesi_progetti.md` riporta ancora 2026-11-02 (fuori dal mandato) |
| (4) Soglia di 50 MW senza «t» (F013, F047, F043) | F043: «pari o superiore a 50 MW e inferiore a 300 MWt»; F013: un passaggio usa «50 MW», il resto 50-300 MWt. In entrambe il contesto (stessa fascia dei gruppi elettrogeni) indica potenza termica. F047: «soglia di 50 MW» oltre la quale la Regione assume un ruolo di «guida sovraterritoriale», unità non ricavabile; nelle schede citate nessuna soglia regionale di 50 MW elettrici (F173: 10 MW di connessione per la rilevanza sovracomunale). L'etichetta [S] su «probabile confusione» era impropria (non è un calcolo) | §9.4 riscritto: distinti i casi F013/F043 (refuso, contesto termico) e F047 (unità non determinabile); tolto [S]; resta il marcatore A015. Aggiunto «senza grandezza indicata» per i 5 MW di F015 |

## Calcoli [S] ricalcolati

Tutti e 12 riprodotti dallo script. Un solo valore cambia:

- C9-richieste-lombardia-su-nazionale: lo script usava 95 GW arrotondati; F006 dà 95,38 GW. Intervallo corretto da 48,6-51,2% a **48,6-51,0%** (script, JSON e §9.2).

Confermati: 414/0,68 = 609 MW; 238/513 = 46,4%; +176, +96, -80 MW; 33/49 = 67,3%; 414/33 = 12,5 MW; somma province 26,26 GW e quote 49,3%, 22,4%, 15,3%; 12.930/414 = 31,2; 48,6/26,25 = 1,85 e 316/188 = 1,68; 48,6/57,94 = 83,9%; 1.109-414 = 695 MW, 2,19 volte 318; righe lombarde 21 (MI 10, LO 5, MI;LO 2, PV 2, BS 2; annuncio 8, istanza 4, ipotesi 3, in costruzione 1, non verificato 5; potenza IT in colonna solo P024).

## Altre correzioni

| Punto | Esito | Correzione |
|---|---|---|
| Tabella §9.1, F007 «audizione del 03/11/2026» | Il 3/11/2026 è la data dell'articolo (registro); la data dell'audizione non è nella scheda | «articolo del 03/11/2026 sull'audizione regionale» |
| «47%» di F155 | La scheda lo associa alla Lombardia; 46,4% non «coincide» con 47%; «probabilmente» non sostenuto | Riformulato: vicino ma non uguale; «potrebbe essere» la quota della Città metropolitana, non verificato. Avvertenza del calcolo aggiornata |
| Date delle modifiche di novembre (§9.4) | F021 è del 2/12/2026 e colloca la seduta il 30/11; F104 è del 1/12/2026 e non indica la data della seduta. Il testo diceva «l'altro senza data» | Corretto |
| «al 300%», «al 500%» tra virgolette | Le schede F104 e F021 non le riportano come citazioni (stessa correzione del C8.4) | Tolte le virgolette |
| Competenza statale «sopra 300 MWt» | F013: statale «da 300 MWt»; la fascia regionale è «inferiore a 300» | «da 300 MWt» |
| Regione e K2 (§9.5) | F171: il richiamo alla restituzione del suolo «per almeno la stessa superficie» è dei rappresentanti regionali all'incontro tecnico, «secondo le linee guida MASE», non della Giunta | Attribuzione corretta |
| Bergamo (§9.3) | F193 non indica la provincia di Sorisole e Cividate; F188 dà Arcene (BG) | Riformulato senza assegnare la provincia a memoria |

## Resta non verificato

- **Opera, «60 MW indicati come consumo»** (§9.2): la definizione «consumo» è nel dataset (P019, rilettura R4) ma non nella scheda F041, che scrive «definizione non indicata». Lasciato com'è; da riallineare scheda o testo in revisione.
- **Cederna, parere di Terna sulla connessione** (§9.8): solo nella nota R4 di P006, non nella scheda F030.
- **F027 (Lacchiarella)**: il titolo dice «Pt=1.010 MW» (potenza termica, senza «t»); la lettura in MWt è coerente con «superiore a 150 MWth» nello stesso titolo.
- Tutti i marcatori del capitolo rimandano a voci esistenti e non risolte (A005, A007, A008, A011, A012, A013, A014, A015, A017, A021, A050, A056, A061); `controlla_aperti.py` non segnala ID sconosciuti o risolti. `fonti_registro.py check`: nessun problema.
- **Nota di metodo per la revisione:** l'etichetta «Valutazione [S]» del §9.6 indica un giudizio degli autori, non un calcolo con ID in `scenari/`; valutare un'etichetta diversa.

Nessuna nuova voce in `APERTI.md`: i punti aperti rientrano in A012 (stato dei progetti, P007), A015 (soglie) e A017 (definizioni di potenza).
