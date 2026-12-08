# Capitolo 4: controllo delle cifre

*4 dicembre 2026. Modello: Opus 5.5 (`claude-opus-5-5`), come sotto-agente di controllo. Base: schede in `fonti/schede/`, `scenari/capitolo_4_calcoli.json`, `scripts/scenario_acqua.py`.*

**Script.** `scripts/scenario_acqua.py` rieseguito: risultati identici a quelli salvati; tutte le cifre [S] del §4.9 (tabella, prelievi, quote, abitanti equivalenti, portate, riempimento) e i controlli (16,0%; 5,32 e 5,23 volte; 6.000 h, 0,68) corrispondono, con arrotondamenti corretti.

**Riscontro sugli originali.** Tentato con WebFetch su F117, F128 e F129 (arxiv.org): richiesta non autorizzata (permesso non concesso). Non riprovato, nessun mezzo alternativo. Tutti i punti sotto sono verificati **solo sulle schede**.

| # | Punto | Problema | Intervento |
|---|---|---|---|
| 1 | EWIF F117 e rapporto indiretta/diretta (§4.4) | Unità dell'EWIF non esplicita nella fonte; il valore alto 7,6 supera l'intervallo di *consumo* che F117 dà altrove (<5 L/kWh): base consumo o prelievo incerta, quindi il rapporto «circa cinque volte» può confrontare grandezze non omogenee | Aggiunta nota su unità e base; il rapporto è detto omogeneo solo se l'EWIF è di consumo. Avvertenza aggiunta in `C4-F117-indiretta-su-diretta` |
| 1b | §4.8, tesi del consumo rilevante | «l'acqua indiretta può superare quella diretta» etichettato [D, F117], ma è un nostro calcolo | Ora [S, C4-F117-indiretta-su-diretta] con rinvio ai limiti |
| 2 | Rapporto di consumo F129 | La scheda lo dà come «rapporto di consumo» 70-90% / 40-70%; la direzione consumo/prelievo è coerente con l'uso nello script (prelievo = consumo / r) | Nessuna modifica al calcolo; nota nel JSON che la direzione non è riscontrata sull'originale |
| 3 | Soglia 100 l/s (F121) | Base (portata media o massima) non nella scheda | Testo già prudente; precisato «non verificato». Aggiunto il caso ibrido (6-52 l/s, 104 all'estremo, sopra soglia), prima omesso |
| 4 | Ore equivalenti Avalon 3 (F122) | 6.000 h e 68% corretti, ma presuppongono che i «+15 GWh» siano annui (la fonte non lo dice); «previsioni coerenti» era troppo forte | Riformulato come controllo condizionato; avvertenza nel JSON |
| 5 | 150 m³/abitante (F125) | Corretto (prelievo potabile, Italia 2024); confronto prelievo con prelievo, omogeneo | Nessuno |
| 6 | Evaporativo e risparmio elettrico (F128) | Il «perché» (acqua calda raffreddata dall'aria) non è nella scheda; denominatore del 75,6% non definito; non citata l'ipotesi della pompa a spruzzo sempre attiva, che sfavorisce l'evaporativo; differenze di PUE piccole (1,075 contro 1,083) | Tolta la spiegazione non documentata; aggiunti mediane, ipotesi del modello e limite di estensione all'aria |
| 7 | F133, rapporto 225/15 GWh | Non compare nel capitolo | Scheda F133 annotata: confronto da non usare (massimo «fino a» contro incremento senza anno) |
| 8 | PUE di F129 «del sito» (§4.3) | Perimetro non indicato nella scheda | Detto «non indicato»; «medie misurate» F126 corretto in «autodichiarate» |
| 9 | 0,4% dei 288 siti (F126) | Il denominatore della tab. 9 non è nella scheda (0,4% di 288 ≈ 1 sito) | Tolto il legame con i 288 siti |
| 10 | Hyperscale 0,09-1,80 «negli Stati Uniti» (F129) | Area non nella scheda | Rimosso, attribuito a Lei e Masanet |
| 11 | 15 anni (F121) | Vale per le **grandi** derivazioni industriali, non per tutte | Corretto |
| 12 | Equinix 72 MW (§4.8) | Etichettato [D] e presentato come consumo elettrico; è una previsione di natura non chiarita | Ora [O, F133], «termici o elettrici» non detto |
| 13 | Accumuli 6.000 m³ (F133) | La scheda non chiarisce se per sistema o in totale | Precisato |
| 14 | Laghi «lombardi», «un autunno» (F120) | Maggiore e Garda sono condivisi; un'istantanea presentata come stagione; «consumo concentrato quando la risorsa è più scarsa» non documentato | Riformulato come istantanea al 19 ottobre; coincidenza con la scarsità detta non documentata |
| 15 | Calore «disponibile tutto l'anno» (§4.8) | Affermazione senza fonte | Legata al dato F123 (95-99% delle ore) |
| 16 | 60 kW per rack (F057) | Capacità dichiarata dal gestore («60 kW o più») | Etichetta precisata |

**Non verificabile in questo controllo:** definizione e unità dell'EWIF di F117 e sua base; direzione del rapporto di consumo e area del dato hyperscale in F129; denominatore del 75,6% in F128; base della soglia di 100 l/s; periodo dei «+15 GWh» di Avalon 3. Fonti di parte: F127 (WWF) usata solo per escluderne la definizione, F009 (IDA) solo come [O]: corretto.

**Nota non corretta:** la tabella del §4.3 omette la classe «economizzatore lato aria» (WUE 0,50-1,80, F129); scelta editoriale da valutare.

## Riscontro sugli originali (2026-12-08, A037)

PDF di F117, F128, F129 e F122 e pagina F121 scaricati e letti con ricerca mirata.

| Punto | Esito sull'originale | Modifica |
|---|---|---|
| EWIF F117 (1, 1b) | Definito in litri per kWh usato dal centro, di prelievo o di consumo; 7,6 e 1,11 L/kWh sono medie nazionali USA **di consumo**; l'intervallo «<5 L/kWh» riguarda combinazioni di tecnologie | Rapporto «circa cinque volte» confermato come consumo su consumo; note c4-ewif e c4-ewif-tesi riscritte; definizione al §4.2 corretta («per kWh usato dal centro», non «generato») |
| Rapporto di consumo F129 (2) | «evaporano il 70-90% dell'acqua prelevata»: consumo/prelievo, direzione confermata | Nessuna modifica ai calcoli |
| Soglia 100 l/s F121 (3) | La pagina dice solo «100 l/s di portata» | Resta non verificato se media o massima |
| 15 GWh Avalon 3 F122 (4) | Periodo non indicato nel comunicato | Resta condizionato |
| 75,6% F128 (6) | Su 589 combinazioni di zona climatica e temperatura dell'acqua ai rack; meccanismo: ventilatori (legge cubica) e pompe a spruzzo | Nota c4-756 riscritta |
| PUE F129 (8) | **Errore trovato**: 1,25-1,40 è un PUE relativo all'evaporativo (posto a 1,0), non assoluto | Tabella del §4.3 e nota c4-pue-f129 corrette; nel capitolo 11 la riga «aria a secco» è ricalcolata applicando il rapporto all'intervallo del capitolo 3 (1,375-2,156; caso base 451,7-708,2 GWh, 86.995-141.366 t CO2) |
| Hyperscale F129 (10) | Stime per 15 zone climatiche USA (Lei e Masanet), non WUE «cumulativo dei grandi operatori» | Frase del §4.4 corretta |

I documenti di lavoro `confronto.md` dei capitoli 4 e 11 riportano ancora «PUE 1,25-1,40» come assoluto: valgono le correzioni sopra.
