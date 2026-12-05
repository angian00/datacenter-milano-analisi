# Dati del capitolo 11: legenda dei file `cap11_*.csv`

Tutti i file sono generati da `scripts/scenari_capitolo_11.py` (non modificare a mano); calcoli e avvertenze in `scenari/capitolo_11_calcoli.json`. Sono valori [S] sul sito ipotetico della convenzione A065 (carico IT 50-75-140 MW; utilizzo 0,3-0,5-1,0; PUE 1,10-1,30-1,54). Nessun valore ha una probabilità: `min` e `max` sono casi limite che uniscono tutti gli estremi.

## `cap11_soglie.csv` (C11-soglie)

Utilizzo al quale la portata media annua di prelievo raggiunge 100 l/s (soglia di grande derivazione, altri usi [F121]).

- **«prelievo alto»** = WUE **massimo** della classe **e** rapporto consumo/prelievo **minimo** (più acqua consumata, e una parte minore del prelievo che diventa consumo: prelievo massimo).
- **«prelievo basso»** = WUE **minimo** **e** rapporto consumo/prelievo **massimo** (prelievo minimo).
- Le due ipotesi **variano insieme WUE e rapporto**: non isolano l'effetto di uno solo dei due. I valori usati sono nelle colonne `WUE_prelievo_alto_L_kWh_IT`, `rapporto_consumo_prelievo_alto`, `WUE_prelievo_basso_L_kWh_IT`, `rapporto_consumo_prelievo_basso` [F129]: evaporativo a torre 1,99-4,00 L/kWh IT e 70-90%; ibrido 0,30-1,50 L/kWh IT e 40-70%.
- `combinazioni_sopra_soglia` su `combinazioni_totali` (12 = 3 utilizzi × 2 WUE × 2 rapporti, incluse le combinazioni miste).
- Le colonne `*_lettura_prelievo` leggono la taglia come potenza di prelievo e non come carico IT (carico IT = taglia / PUE base 1,30; A017).
- Un utilizzo di soglia maggiore di 1 indica che la soglia non è raggiungibile.
- Non verificato se la soglia valga sulla portata media o massima (A033). La classe a liquido con torre a circuito chiuso manca: le fonti non danno un rapporto consumo/prelievo.

## `cap11_tecnologie.csv` (C11-tecnologie)

Una riga per classe di raffreddamento e caso (`min`, `base`, `max`). `_da` combina PUE e WUE bassi, `_a` quelli alti (non sono coppie misurate, A030). Per `prelievo_*`, `portata_media_l_s_*` e `quota_prelievi_potabili_*` vale la stessa regola di `cap11_soglie.csv`: `_da` = WUE minimo e rapporto consumo/prelievo massimo, `_a` = WUE massimo e rapporto minimo. `CO2_localizzazione_t_da/_a` combina anche il fattore 2024 (192,6) e 2025 preliminare (199,6 gCO2/kWh) [F135]. Le righe «esempio F117» hanno PUE 1,75 e 1,04, fuori dall'intervallo della griglia.

## Altri file

- `cap11_griglia.csv` (C11-griglia): minimo, mediana e massimo delle combinazioni con il PUE del capitolo 3; la mediana descrive la griglia, non il caso più probabile.
- `cap11_sensibilita.csv` (C11-sensibilita): un parametro alla volta; per WUE e fattore di emissione non c'è un valore base.
- `cap11_frazioni.csv` (C11-frazioni): potenza richiesta realizzata (non prelievo alla punta) per frazione; solo il 2,6% è osservato [F012], le altre frazioni sono scelte (A066).
- `cap11_siti_equivalenti.csv` (C11-siti-equivalenti): `siti_equivalenti_caso_min` usa il sito minimo e quindi dà **più** siti; `caso_max` ne dà meno. CO2 a fattore 2024-2025 invariato, solo ordine di grandezza.
