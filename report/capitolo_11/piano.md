# Capitolo 11: Scenari alternativi e analisi di sensibilità. Piano di lavoro (blocco C11.1, 2026-12-05)

Nessuna bozza in questo blocco. Base: `scenari/*.json`, `scripts/scenario_energia.py`, `scripts/scenario_acqua.py`, `scripts/calcoli_emissioni.py`, `scripts/calcoli_capitolo*.py`, sezioni su scenari e limiti dei capitoli 2-7, 9, 10. Il sito è ipotetico (PROGETTO.md): nessun progetto reale, Cederna compreso.

## 1. Domande e copertura

| Domanda | Fonti e calcoli disponibili | Copertura | Cosa manca |
|---|---|---|---|
| Q1. Quanta energia consuma un sito, al variare delle ipotesi? | `pilota_energia.json`, `dati/scenari_energia.csv`, `sensibilita_energia.csv`, `griglia_energia.csv` [F002, F012, F019, F005, F010, F008] | buona per il modello, debole per i parametri | utilizzo e PUE misurati in Italia (A009, A030) |
| Q2. Quale peso sulla rete? | prelievo a pieno carico contro punta [F023]; richieste [F002, F007, F105]; avanzamento delle richieste [C2-avanzamento-richieste-2024, F012] | scarsa a scala locale | capacità dei nodi, costi di rete, flessibilità (A010); conversione richieste-prelievi |
| Q3. Quanta acqua? | `capitolo_4_calcoli.json` (C4-acqua-diretta, C4-prelievo-diretto, C4-portata-media) [F128, F129, F117, F125, F121] | parziale | PUE e WUE accoppiati per tecnologia (A030); acqua indiretta (A035); prelievi per tutti gli usi (A032) |
| Q4. Quante emissioni? | `capitolo_6_calcoli.json` (C6-localizzazione, C6-sensibilita, C6-mercato-quota-non-coperta) [F135, F151, F145, F146, F021] | parziale | fattore marginale (A044); denominatori CO2eq (A038); gruppi elettrogeni (A039) |
| Q5. Quanto suolo? | C5-F182-lotto-per-MWe (caso singolo), C5-dc-su-consumo-nazionale [F175, F182] | scarsa | superficie per MW con definizioni omogenee (A056) |
| Q6. Quale ricaduta economica? | C7-K2-costo-MW, C7-BCG-capex-MW, C7-TT-media-europea, C7-K2-diretti-MW, C7-IDA-FTE-MW [F025, F169, F079, F165, F161] | scarsa: solo ordini di grandezza, per lo più [O] | contenuto locale (A051), addetti per MW (A047), gettito (A048), denominatori (A053) |
| Q7. Quanti siti come quello ipotetico starebbero nelle previsioni nazionali? | C2-quote-2030-su-Terna, C6-Terna-2030 [F003, F079, F090, F009, F091] | parziale: previsioni [O] a valore singolo | scenari primari a più traiettorie |
| Q8. Quali parametri spostano le conclusioni, e sotto quali ipotesi regge ciascuna tesi? | sensibilità dei capitoli 3 e 6; §3.8 | parziale | sensibilità sull'acqua; analisi delle soglie |

## 2. Impostazione degli scenari

### 2.1 Parametri comuni (letti dai file esistenti, non ricopiati)

| Parametro | Valori | Fonte | Variabili |
|---|---|---|---|
| Carico IT | 50 / 75 / 140 MW; variante «letti come prelievo» | [S] su F002, F012 | tutte |
| Utilizzo | 0,3 / 0,5 / 1,0; controllo 0,6 [O, F090] | [S] su F019 | energia, acqua, emissioni |
| PUE | 1,10 / 1,30 / 1,54 | F010, F005, F008 | energia, emissioni |
| WUE per classe | quattro classi a intervallo | F128, F129 | acqua |
| Rapporto consumo/prelievo | evaporativo, ibrido | F129 | acqua |
| Fattore di emissione | 2024 e 2025 preliminare, sul consumato; mix residuo | F135, F151 | emissioni |
| Copertura contrattuale | 0 e 0,6 | [S] su F021 | emissioni (mercato) |
| Denominatori | fabbisogno 2024 [F009, F003]; consumo Lombardia 2023 [F147, stampa]; punta luglio 2026 [F023]; prelievi potabili Lombardia [F125]; soglia di grande derivazione [F121]; CO2 elettrica Italia [F135]; gas serra Lombardia [F145]; suolo lordo [F175] | come indicato | tutte |

Un solo script nuovo (`scripts/scenari_capitolo_11.py`) legge `pilota_energia.json`, `capitolo_4_calcoli.json` e `capitolo_6_calcoli.json` e scrive `scenari/capitolo_11_calcoli.json` e `dati/cap11_*.csv`.

### 2.2 Scenari alternativi (combinazioni coerenti, senza probabilità)

- **Per tecnologia di raffreddamento**: a secco, liquido a circuito chiuso, ibrido, evaporativo; ciascuno con energia, acqua e CO2 calcolate insieme. La coppia PUE-WUE per classe va presa da una stessa fonte (F129 per il secco, F117 per gli esempi estremi); dove manca, intervallo PUE del capitolo 3 con marcatore A030.
- **Per lettura della potenza**: carico IT contro carico di prelievo (A002, A017).
- **Per regime di esercizio**: riempimento (0,3), base (0,5), limite fisico (1,0).
- **Per contabilità delle emissioni**: localizzazione (due fattori) e mercato (due coperture), mai sottratte (A040); marginale non calcolato (A044).
- **Aggregato**: siti equivalenti alle previsioni [O] di F003, F079, F090; griglia «se si realizzasse una frazione delle richieste» con frazioni scelte [S] dichiarate, ancorate al solo dato osservato [C2-avanzamento-richieste-2024], confrontata con la punta [F023] (voce nuova proposta, vedi §3).

### 2.3 Analisi di sensibilità

- **Un parametro alla volta** per energia, CO2 e, nuova, acqua (taglia, utilizzo, classe WUE).
- **Griglia completa**: 27 combinazioni esistenti per classe di raffreddamento e fattore; si riportano estremi e mediana come descrizione della griglia, non come probabilità.
- **Nota di metodo**: il modello è moltiplicativo, quindi ogni parametro ha elasticità 1; l'ordine dei fattori dipende solo dall'ampiezza relativa degli intervalli scelti [S]. Va detto nel testo.
- **Analisi delle soglie**: per ogni variabile, quali combinazioni superano un riferimento con fonte (100 l/s [F121]; quota del consumo lombardo [F147]; punta [F023]). Risponde alla domanda «sotto quali ipotesi regge ciascuna tesi».
- Nessun Monte Carlo: le fonti non danno distribuzioni.

### 2.4 Dimensioni non quantificabili con le fonti attuali

Effetto su prezzi e costi di rete; capacità dei nodi e flessibilità (A010); emissioni marginali (A044); acqua indiretta (A035); superficie per MW (A056); occupazione per MW e contenuto locale (A047, A051); gettito IMU (A048); calore recuperabile (A034); CO2 e NOx annui dei gruppi elettrogeni (A039); rumore e calore locale (A058). Nel capitolo: elenco con motivo, nessuna cifra.

### 2.5 Incoerenze tra capitoli da risolvere

1. **Taglia**: sito 50-75-140 MW IT (capitoli 3 e 6) contro moduli di 10 e 100 MW IT (capitolo 4); MWe nel capitolo 5 [F182]; MW non definiti per K2 nel capitolo 7 [F025, F169]. Proposta: sito del capitolo 3 come unico riferimento, risultati anche per MW IT.
2. **Utilizzo**: stesso intervallo, ma definito sul carico IT (capitolo 3), sull'«energia IT massima» (capitolo 4) e con denominatore non definito in F019; chiave `base` contro `centrale` nei JSON. Unificare nome e definizione.
3. **PUE e raffreddamento separati**: il capitolo 4 calcola l'acqua senza PUE, il capitolo 3 il PUE senza tecnologia; lo scambio elettricità-acqua (§4.3) non è nei numeri.
4. **Variante prelievo**: presente nei capitoli 3 e 6, assente nel 4.
5. **Denominatore**: A003 fissa la Lombardia, ma il capitolo 3 usa il nazionale; il capitolo 6 usa un dato lombardo di stampa del 2023 contro numeratori 2024-2025.
6. **Gas**: CO2 del sito contro denominatore lombardo in CO2eq [F145].
7. **Acqua**: consumo contro prelievo per solo uso potabile [F125].
8. **Economia**: valute e perimetri diversi, nessun tasso di cambio nel registro [C7-TT-media-europea].

## 3. Convenzioni provvisorie e avvertenze

- Nessun parametro nuovo senza ID nel registro; il capitolo 11 ricombina parametri esistenti.
- Minimi e massimi sono casi limite; nessuna probabilità; intervalli, non punti.
- Due potenze etichettate (A002); due grandezze di emissione (A040); consumo e prelievo d'acqua distinti (A029).
- Denominatore principale la Lombardia (A003), con ⟦DA CONFERMARE: A009⟧; il nazionale come secondo termine.
- Marcatori attesi: A009, A017, A029, A030, A032, A035, A038, A040, A044, A056; avvertenze in nota a piè pagina.
- Struttura per ogni variabile: lettura «gestibile» e lettura «di rischio» nella versione migliore, poi le condizioni che le rendono vere.
- Voci da aprire (vedi rapporto): **A065** convenzione unica di sito e utilizzo (punti 1-2 di §2.5); **A066** griglia di conversione delle richieste con frazioni scelte [S].

## 4. Lacune prioritarie (fonti nuove, al massimo 10)

1. **Utilizzo misurato** (2 fonti; il parametro che sposta di più): rapporto tra consumo e potenza installata da statistiche ufficiali. Tipo: primaria statistica. Query: «CSO data centres metered electricity consumption 2024»; «EirGrid data centre contracted capacity demand»; «Regulation 2024/1364 data centre reporting aggregated results energy installed IT power».
2. **Consumo elettrico della Lombardia da fonte primaria** (1 fonte; A009, terzo tentativo): Terna, statistiche regionali. Query: «Terna consumi energia elettrica per regione 2024 Lombardia GWh». Usare l'URL senza «www» da WebSearch; download.terna.it è «da approvare».
3. **PUE e WUE accoppiati per tecnologia in clima europeo** (2 fonti; A030): accademica o agenzia UE. Query: «data centre cooling technology PUE WUE Europe climate comparison»; «water usage effectiveness data centres Europe measured». Evitare arxiv.org e publications.jrc (respinti).
4. **Scenari primari di domanda dei data center** (2 fonti): Terna-Snam, Documento di Descrizione degli Scenari; rapporto di adeguatezza Terna. Query: «Documento Descrizione Scenari 2024 Terna Snam data center TWh»; «Terna rapporto adeguatezza data center domanda».
5. **Fattore di emissione marginale italiano** (2 fonti; A044): accademica. Query: «marginal emission factor Italian electricity system»; «fattore di emissione marginale sistema elettrico italiano».
6. **EWIF del mix italiano** (1 fonte; A035): accademica. Query: «water intensity electricity generation Italy m3/MWh»; «water consumption factor Italian power mix hydropower convention».

## 5. Blocchi successivi

- **C11.2**: fonti della §4 (al massimo 10) e schede; aggiornamento di A009, A030, A035, A044.
- **C11.3**: `scripts/scenari_capitolo_11.py`, unificazione delle chiavi dei JSON (A065), coppie PUE-WUE, sensibilità sull'acqua, soglie; `confronto.md` delle letture opposte (sotto-agente `opus`).
- **C11.4**: bozza (sotto-agente `opus`), con «Le tesi a confronto» e «Che cosa non si può quantificare».
- **C11.5**: controllo cifre e revisione (due sotto-agenti `opus`).
- **VIS-11**: almeno tre elementi, nessun numero nuovo: (a) sensibilità un parametro alla volta per energia, acqua e CO2 in percentuale del caso base; (b) mappa delle soglie su utilizzo per taglia; (c) tabella di sintesi degli scenari per tecnologia. Dati `dati/cap11_*.csv`, script `scripts/figure_cap11.py`.
- **C11.6**: chiusura e riepilogo all'utente.

## Esito della ricerca (C11.1, 2026-12-05)

Schede F213-F222 (10, al tetto). La ricerca prevista per C11.2 è stata fatta in questo blocco, come nei blocchi `*.1` degli altri capitoli: **C11.2 è assorbito e si passa a C11.3**.

- Lacuna 1 (utilizzo misurato): non chiusa; F213 dà consumi misurati senza potenza installata, F214 solo metodo. L'utilizzo resta un intervallo di scelta [S].
- Lacuna 2 (consumo Lombardia primario): non chiusa; si usa [F147] (stampa). A009 passa all'umano.
- Lacuna 3 (PUE-WUE per tecnologia): non chiusa (F220, F221).
- Lacuna 4 (domanda dei data center in scenari primari): nessuna cifra nelle parti lette di F216 e F217 (lettura parziale).
- Lacuna 5 (fattore marginale): F218 (zonale, dati 2018, manoscritto); F219 non è marginale.
- Lacuna 6 (EWIF del mix): non chiusa; F222 è un'altra grandezza.
