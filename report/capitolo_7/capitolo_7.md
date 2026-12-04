# Capitolo 7. Economia e lavoro: investimenti, occupazione, gettito

*Bozza del 4 dicembre 2026 (C7.3), rivista col controllo cifre e la revisione C7.4 (`controllo_cifre.md`, `revisione.md`). Base: schede in `fonti/schede/` e `confronto.md`, quasi tutte da letture parziali (slide, comunicati, articoli, pagine web). Nessuna fonte nuova.*

Etichette: [D] dato su fonte (anche [D via stampa]); [S] calcolo nostro, con l'ID in `scenari/capitolo_7_calcoli.json`; [O] posizione o previsione attribuita. Sono [O] anche le cifre che un'impresa dichiara sui propri progetti, se non verificate altrove, e le stime di studi commissionati da parti interessate o di associazioni e consulenti del settore (K2, PwC per DCC, IDA, TEHA con A2A, BCG), come in `confronto.md`. [Fxxx] rimanda a `fonti/registro.csv`, ⟦DA CONFERMARE: Axxx⟧ ad `APERTI.md`.

## 7.1 Le domande del capitolo

Quanto si è investito in data center in Italia e in Lombardia e quanto è solo annunciato; quanta spesa diventa domanda per imprese italiane; quanti posti di lavoro si creano, in quale fase e con quale perimetro; che cosa trovano gli studi causali; che cosa ricevono i Comuni; quali incentivi esistono; quali costi e usi alternativi vanno considerati.

In sintesi. Le cifre sugli investimenti misurano oggetti diversi e non si sommano [F155, F156, F025] ⟦DA CONFERMARE: A014⟧. K2 è l'unico progetto lombardo con addetti dichiarati per fase [O, F025, F169]. Gli studi causali statunitensi trovano effetti positivi sull'occupazione delle contee [D, F158, F168]. Quota di spesa che resta in Italia e gettito locale non sono stimabili con le fonti lette (sintesi in § 7.11).

## 7.2 Investimenti: realizzati, annunciati, dichiarati strategici

**Spesa realizzata.** Secondo le slide dell'Osservatorio Data Center del Politecnico di Milano per ANCI Lombardia (dati 2024), in Italia si sono investiti 5 mld EUR nel 2023-2024; per il 2025-2026 ne sono previsti 10,1, con un incremento del 102% che il nostro calcolo conferma [D, F155; S, C7-incremento-F155]. Per la Lombardia le slide indicano 8-12 mld EUR previsti tra il 2023 e il 2026 [D, F155]. Il perimetro sono 186 infrastrutture; per le aperture 2025-2026 sono esclusi gli impianti sotto 0,5 MW. La definizione di "investimento" non è dichiarata: le slide elencano terreni, edifici, allestimento, server e IT, ma non dicono se tutte le voci entrano nella cifra ⟦DA CONFERMARE: A046⟧.

Un articolo di gennaio 2026 riporta i dati dell'edizione successiva: 7 mld EUR realizzati nel 2023-2025 [D via stampa, F156]. Il 2025 varrebbe circa 2 mld [S, C7-invest-2025-implicito] solo se le due edizioni avessero lo stesso perimetro, cosa non nota: la cifra è indicativa e non va confrontata con i 10,1 mld previsti per il 2025-2026.

**Annunci.** La stessa edizione indica 25,4 mld EUR "previsti" nel 2026-2028, da 83 progetti annunciati da 30 aziende [D via stampa, F156], che l'articolo definisce "valore potenziale" da annunci, non spesa deliberata. In media annua sono circa 8,5 mld contro circa 2,3 mld realizzati nel 2023-2025, un rapporto di circa 3,6 [S, C7-annunci-su-realizzati]: misura la distanza tra annunci e spesa passata, non una previsione.

**Programmi strategici.** Il ministero delle Imprese (MIMIT) dichiara di preminente interesse strategico nazionale il campus K2 a Zibido San Giacomo e Lacchiarella, con un investimento di circa 5,3 mld EUR indicato dal proponente [D per l'atto, O per l'importo, F025]. Secondo un'integrazione della scheda non ancora riscontrata, la stessa pagina porta a sette i programmi strategici, per "oltre 25 mld EUR" dichiarati dai proponenti [O, F025] ⟦DA CONFERMARE: A014⟧; la somma degli importi elencati, circa 27 mld [S, C7-programmi-strategici], è coerente.

**Scenari.** BCG associa allo scenario di "pieno potenziale" (1,7-1,9 GW IT al 2030, contro 1,2 GW IT di quello tendenziale) 5-7 mld EUR di capex aggiuntivo, senza dire rispetto a quale base [O, F079].

**Perché non si sommano.** I 25,4 mld di F156 e gli "oltre 25" di F025 hanno lo stesso ordine di grandezza, ma 83 progetti su un triennio non sono sette programmi senza orizzonte temporale. Nessuna fonte letta le rapporta al PIL o agli investimenti fissi lordi italiani o lombardi: il denominatore macroeconomico è **non verificato** ⟦DA CONFERMARE: A053⟧. L'unico termine di confronto disponibile è la potenza: l'Osservatorio stima 513 MW IT in Italia nel 2024 [D, F155], IDA circa 600 MW a fine 2024 e circa 760 a fine 2025 [O, F161], BCG 0,6 GW IT senza anno [O, F079]. La quota milanese del 68% su 414 MW [D via stampa, F156] implica circa 609 MW nazionali [S, C7-pot-implicita]; quella del 46% [O, F157] corrisponde al rapporto 238/513 MW delle slide del 2024 [S, C7-quota-milano-F155]. La differenza può dipendere da perimetri (città metropolitana nel 2024, area milanese estesa ai comuni limitrofi nel 2025) e anni diversi: non verificato.

## 7.3 Quanto della spesa resta in Italia

Le fonti lette non contengono una ripartizione del costo tra terreno, edificio, impianti elettrici e meccanici e apparati IT, né una stima del contenuto locale: la quota che resta in Italia è **non verificata** ⟦DA CONFERMARE: A051⟧.

I pochi valori unitari non sono confrontabili tra loro:

- costo di costruzione a Milano 9,79 USD/W, cioè 9,79 mln USD per MW, l'11% sotto la media europea (circa 11,0 USD/W implicito) [D via stampa, dati Turner & Townsend, F165; S, C7-TT-media-europea]; anno e perimetro non indicati;
- costo medio di sviluppo greenfield negli Stati Uniti 17,6 mln USD/MW [D, F166], fonte commerciale, perimetro non letto;
- campus K2: 5,3 mld EUR per circa 300 o 400 MW, cioè 13,3-17,7 mln EUR/MW [S, C7-K2-costo-MW; F025, F169], con MW non definiti ⟦DA CONFERMARE: A017⟧ e senza sapere se includa gli apparati IT;
- BCG: 5-7 mld per 0,5-0,7 GW IT aggiuntivi, cioè 7,1-14 mln EUR/MW IT [S, C7-BCG-capex-MW; F079], se il capex si riferisce alla sola differenza tra scenari, cosa che il comunicato non dice.

Valute diverse (il registro non ha un tasso di cambio), perimetri diversi e MW non definiti impediscono il confronto, e le fonti non dicono dove siano prodotti gli apparati IT. L'unica indicazione sulla filiera viene dall'articolo su Turner & Townsend: il mercato locale fatica a fornire trasformatori e raffreddamento avanzato, e l'83% dei developer intervistati si dice preoccupato per la filiera locale [D via stampa, F165; perimetro dell'indagine non letto].

## 7.4 Posti di lavoro: fasi e perimetri

Ogni cifra va letta secondo tre distinzioni: cantiere (temporaneo) o esercizio; diretti, indiretti (fornitori) o indotti (spesa dei redditi); posti di lavoro, unità di lavoro annue (ULA) o equivalenti a tempo pieno (FTE), che non si sommano senza conversione.

**Il campus K2.** Due comunicati del MIMIT riportano cifre del proponente diverse ⟦DA CONFERMARE: A050⟧; gli addetti di agosto sono registrati solo nella scheda F169, che confronta i due comunicati, non nella scheda F025:

| | Giugno 2026 [F169] | Agosto 2026 [F025] |
|---|---|---|
| Potenza | circa 300 MW | fino a circa 400 MW |
| Cantiere | "fino a 8.000 occupati a tempo pieno" | circa 2.000 ULA per quattro anni |
| Esercizio, diretti | circa 200 | circa 200 |
| Esercizio, indotto | non indicato | circa 1.300 |

Tutte le cifre sono [O]: dichiarazioni del proponente riportate dal ministero. Le due versioni del cantiere si potrebbero conciliare (ipotesi non verificata): 2.000 ULA per 4 anni fanno 8.000 ULA-anno [S, C7-K2-cantiere-ULA], forse espresse a giugno come "8.000 occupati". Con i 200 diretti di esercizio si hanno 0,5-0,67 addetti per MW [S, C7-K2-diretti-MW], circa 26,5 mln EUR di investimento per addetto diretto [S, C7-K2-capitale-per-addetto], circa 10 ULA annue di cantiere per addetto di esercizio [S, C7-K2-cantiere-esercizio] e 6,5 addetti di indotto per addetto diretto [S, C7-K2-indotto]. Il metodo di stima dell'indotto non è pubblicato.

**Altri siti.** Per Opera (EdgeConneX, 60 MW non definiti) un quotidiano titola "400 posti di lavoro", senza indicare fase o perimetro [D via stampa, F041]. Nessun altro sito lombardo ha addetti per fase nelle fonti lette ⟦DA CONFERMARE: A047⟧.

**Stime nazionali.** Due studi di parte danno cifre aggregate ⟦DA CONFERMARE: A049⟧:

- IDA, associazione degli operatori: al 2036 circa 26.000 FTE ricorrenti (11.900 diretti, circa 11.000 indiretti, circa 3.000 indotti), più circa 20.000 FTE annui medi di progettazione e costruzione [O, F161]; metodo non letto (testo ricevuto troncato);
- TEHA con A2A: 77.000 addetti al 2035 nello scenario base, 150.000 in quello di "pieno potenziale", diretti, indiretti e indotti insieme [O, F157]; metodo non esplicitato nell'articolo letto.

Orizzonti e perimetri diversi le rendono non confrontabili tra loro né con i dati di sito. Controllo di ordine di grandezza: gli 11.900 diretti di IDA, divisi per la potenza visibile al 2031 (circa 2.299 MW) o per il totale potenziale (circa 3.400 MW), danno 3,5-5,2 FTE per MW, circa 5-10 volte gli 0,5-0,67 di K2 [S, C7-IDA-FTE-MW]. La fonte non fissa la potenza al 2036: il confronto suggerisce solo che i "diretti" di IDA comprendano più categorie di quelli di K2, e non lo usiamo come parametro.

**Fuori dall'Italia.** In Virginia la commissione di audit legislativo (JLARC) stima per il FY23 circa 39.400 posti diretti, di cui 35.000 in costruzione e 4.400 in esercizio, e circa 74.000 con indiretti e indotti (modello input-output IMPLAN) [D, F164], cioè circa 8 diretti di costruzione per diretto di esercizio [S, C7-Virginia-costruzione-esercizio]; ma la stessa scheda riporta "oltre 8.000 posti a tempo pieno" in esercizio, e la ripartizione va controllata sulle tabelle del rapporto. Negli Stati Uniti PwC, per la Data Center Coalition, conta 1.005.080 posti diretti e 4.490.020 indiretti e indotti nel 2024 (posti, non FTE), cioè circa 4,5 per diretto [O, studio commissionato dall'industria, F159; S, C7-PwC-moltiplicatore]. Il settore è definito in modo funzionale e lo studio stesso avverte che descrive attività sostenuta, non nuova: un moltiplicatore input-output non misura l'effetto aggiuntivo di un sito [F159].

**Denominatori mancanti.** Nessuna fonte letta riporta gli occupati della città metropolitana di Milano o della Lombardia, né gli addetti delle costruzioni: il peso di 200 addetti di esercizio o 2.000 ULA di cantiere sull'occupazione locale è **non verificato** ⟦DA CONFERMARE: A053⟧.

## 7.5 Che cosa dicono gli studi sugli effetti locali

I moltiplicatori contano l'attività legata al settore; gli studi causali cercano di stimare che cosa cambia in un'area rispetto a un'area simile senza data center.

- **NBER, Alvarez e coautori** (contee degli Stati Uniti; strumento basato sulla connettività storica in fibra): effetti positivi sull'occupazione totale e nelle costruzioni, più forti nel breve periodo per le costruzioni, persistenti nel lungo periodo [D, F158]. Le grandezze non sono state lette: si conosce solo la direzione.
- **Georgia Tech, Yue e Zeng** (contee statunitensi 2000-2024, differenze nelle differenze con adozione scaglionata): l'apertura di un data center è associata a +3,5% di occupazione della contea (intervallo di confidenza al 95% 1,5-5,4%), +5,0% di salari totali, +1,9% di reddito mediano familiare; nessun effetto significativo sulla disoccupazione [D, F168; S, C7-F168-IC]. L'effetto sull'occupazione si concentra nelle contee metropolitane (coefficiente 0,0406) ed è nullo nelle altre (0,0009, non significativo) [D, F168]. Gli impianti hanno capacità mediana di 12,5 MW e media di 107 MW, contro i 300-400 MW dichiarati per K2; il numero di contee trattate non coincide tra due tabelle (301 e 447).
- **Luiss e coautori** (Francia): un'associazione positiva, non causale, tra numero di data center e occupazione per zona di pendolarismo [F167]. Gli autori chiedono di non citare il lavoro preliminare: lo usiamo solo come indicazione qualitativa, senza cifre.

Le tre fonti concordano sulla direzione. Nessuna misura l'effetto per MW o riguarda l'Italia, e il trattamento è la presenza di un impianto, non la sua dimensione. L'effetto metropolitano di F168 è il risultato più vicino al caso milanese, ma non si trasferisce direttamente: una percentuale di occupazione di contea non è un numero di posti, e la contea media statunitense non è un termine di confronto noto per un'area densa come quella milanese.

## 7.6 Gettito e contropartite locali

**IMU.** Dal 2016 la rendita catastale dei fabbricati di categoria D ed E esclude "macchinari, congegni, attrezzature e altri impianti funzionali allo specifico processo produttivo" (i cosiddetti imbullonati); restano nella stima gli elementi che caratterizzano il fabbricato [D, fonti secondarie, F162, F172]. Sui grandi trasformatori le due fonti divergono ⟦DA CONFERMARE: A053⟧: la relazione IFEL li cita come esempio di elemento incluso [F172]; il riassunto BibLus della circolare 2/E li elenca tra le esclusioni, con turbine, aerogeneratori e linee produttive, e indica come inclusi gli impianti elettrici e di climatizzazione "strutturalmente connessi" alla costruzione [F162]. Nessuna delle due fonti secondarie tratta i data center: se gruppi di continuità, gruppi elettrogeni e raffreddamento siano impianti dell'edificio o di processo non è verificato. Nessuna fonte dà una rendita o un gettito per un data center: il gettito IMU è **non stimato** ⟦DA CONFERMARE: A048⟧.

**Contributo di costruzione.** Secondo una copia non ufficiale della L.R. Lombardia 11/2026, i centri dati sono assimilati agli insediamenti produttivi ai fini del contributo; fuori dalle aree prioritarie e con consumo di suolo agricolo il contributo aumenta del 100% (del 200% in aree della l.r. 86/1983); la componente rifiuti si riduce del 10-30% e i parcheggi pertinenziali del 50-75% [D, F173] ⟦DA CONFERMARE: A015⟧. La legge non contiene importi in euro.

**Casi lombardi.**

- **Rho, area ATU4**: monetizzazione di 23.027,50 m2 di standard non ceduti a 90,40 EUR/m2, per 2.081.686 EUR, e contributo compensativo di 2,5 mln EUR, cifre del Comune riportate in un articolo su un esposto alla Corte dei Conti [D via stampa, F163]. Il nostro ricalcolo conferma la monetizzazione e dà 4,58 mln EUR per le due voci insieme [S, C7-Rho-monetizzazione].
- **Opera**: 2,1 mln EUR di opere compensative [D via stampa, F041], circa lo 0,1% dei 2 mld EUR di investimento citati da un consigliere di opposizione [O, F041; S, C7-Opera-compensazioni]. Poiché l'importo dell'investimento non viene dal proponente, il rapporto è solo indicativo.
- **K2**: la bonifica di un'area dismessa a Lacchiarella, nel bilanciamento del consumo di suolo, è stimata in circa 775.000 EUR, oltre ad acquisto e demolizione [D, stima comunale, F171].

**Le posizioni sul caso Rho.** I promotori dell'esposto (Osservatorio Datacenter Rho e Comitato di Quartiere), nella versione migliore: la monetizzazione a 90,40 EUR/m2 è inferiore ai prezzi di offerta di aree produttive vicine (333-428 EUR/m2), con un differenziale di 5,6-7,8 mln EUR che chiedono di verificare, senza anticipare giudizi di responsabilità [O, F163]; il nostro ricalcolo riproduce l'intervallo [S, C7-Rho-monetizzazione]. Una posizione del Comune sul valore dell'area non compare nelle fonti lette; la sua risposta a un'interpellanza non riporta importi [F174]. Valore di monetizzazione degli standard e prezzo di mercato di un'area sono grandezze di natura giuridica diversa: il disaccordo riguarda il metodo, non solo le cifre, e senza la convenzione non si può valutare.

Nessuna fonte letta confronta questi importi con i bilanci comunali: il loro peso sulle finanze di Rho, Opera, Zibido o Lacchiarella è **non verificato** ⟦DA CONFERMARE: A053⟧.

## 7.7 Incentivi e agevolazioni

**In Italia.** L'iperammortamento 2026 vale per tutte le imprese residenti, con maggiorazioni sui beni materiali del 180% fino a 2,5 mln EUR di investimento, del 100% tra 2,5 e 10 mln e del 50% tra 10 e 20 mln [D, F170]. La pagina del ministero non menziona i data center; se server, impianti elettrici o di raffreddamento rientrino negli allegati è **non verificato** ⟦DA CONFERMARE: A052⟧. Le altre agevolazioni lette sono procedurali o urbanistiche: dichiarazione di preminente interesse strategico e commissari straordinari [D, F025], riduzioni di parte del contributo di costruzione [F173]. Non risulta un'esenzione fiscale specifica per i data center; il costo fiscale per lo Stato è **non stimato**.

**In Virginia.** L'esenzione su vendite e uso ha fatto risparmiare ai data center circa 928,6 mln USD nel FY23, di cui circa 683 mln (73,6%) di quota statale; per ogni dollaro di esenzione lo Stato recupera 0,48 USD di gettito statale [D, F164; S, C7-Virginia-costo-netto]. Il costo netto per lo Stato è circa 0,52 USD per dollaro se il denominatore è la sola quota statale, circa 0,26 se è l'esenzione totale [S, C7-Virginia-costo-netto]: la scheda non chiarisce quale. Il modello esclude i costi esterni, sanitari e ambientali [F164]. Il caso mostra che il bilancio fiscale di un incentivo si può misurare, in un sistema fiscale diverso da quello italiano.

**Good Jobs First.** Secondo il suo fondatore, intervistato, in 11 grandi progetti analizzati nel 2016 i sussidi sarebbero stati pari a 1,95 mln USD per posto permanente [O, F160]; la fonte originale non è stata letta e la cifra è non verificata ⟦DA CONFERMARE: A047⟧.

## 7.8 Costi e usi alternativi

**Capacità di rete.** Al 30/11/2025 le richieste di connessione a Terna per data center erano 68,5 GW, di cui 31,1 GW nell'area milanese, circa il 45% [D via stampa, F156; S, C7-Terna-quote]; lo stesso articolo le definisce "ben distanti dai valori reali". BCG riporta 95,9 GW al 31/07/2026, circa 1,6 volte un picco nazionale di circa 60 GW [O, F079; S, C7-Terna-quote] ⟦DA CONFERMARE: A007⟧. Per K2 il report dell'incontro in Regione cita una sottostazione Terna al servizio di sei richieste di allacciamento di nuovi data center, senza MW né posizione [D, F171]. Le richieste non sono progetti e misurano potenza richiesta in connessione, non potenza IT, che le fonti di § 7.2 stimano tra 513 e circa 760 MW installati: le due grandezze non sono omogenee ⟦DA CONFERMARE: A017⟧.

**Suolo.** Le aree di K2 sono in ambito agricolo; la Regione chiede di restituire "per almeno la stessa superficie" il suolo sottratto [O, F171]. A Rho, secondo l'esposto, manca un impegno alla demolizione e al ripristino dopo tre anni di inutilizzo, e le garanzie finanziarie non sono quantificate [O, F163]. Nessuna fonte stima il valore del suolo agricolo o gli usi alternativi delle aree e della capacità di rete.

**Rischio di sovracapacità.** BCG legge la crescita delle richieste come domanda da intercettare [O, F079]. Negli Stati Uniti IEEFA sostiene che le previsioni delle utility siano sovrastimate, con costi non recuperati a carico dei consumatori [O, F078]; LEI, per un'associazione ambientalista, che le proiezioni richiederebbero oltre il 90% della nuova produzione mondiale di chip 2025-2030 [O, F080]. Nessuna fonte stima per l'Italia chi pagherebbe attivi di rete non utilizzati.

## 7.9 Le tesi a confronto

### Lavoro

**La tesi dei benefici, nella versione migliore.** Un campus richiede per anni migliaia di addetti di cantiere: 8.000 ULA-anno per K2 secondo il proponente [O, F025; S, C7-K2-cantiere-ULA]. In esercizio sostiene lavoro qualificato e una filiera di manutenzione, energia e servizi: 1.300 addetti di indotto per K2 secondo il proponente [O, F025], circa 26.000 FTE ricorrenti in Italia al 2036 secondo IDA [O, F161]. Gli studi causali statunitensi trovano effetti positivi e persistenti [D, F158], concentrati nelle contee metropolitane, il tipo di area più vicino a quella milanese [D, F168].

**La tesi critica, nella versione migliore.** In esercizio il lavoro per unità di capitale è basso: circa 26,5 mln EUR per addetto diretto a K2 [S, C7-K2-capitale-per-addetto]. Il cantiere è temporaneo e, in Virginia, i posti di costruzione sono circa l'89% dei diretti [S, C7-Virginia-costruzione-esercizio], con la riserva sulla ripartizione JLARC (§ 7.4). I moltiplicatori input-output misurano attività sostenuta, non aggiuntiva [F159], e il costo principale di esercizio è l'elettricità, con legami locali ridotti [O, LeRoy, F160].

**Valutazione** [S]. Le due tesi descrivono fasi e perimetri diversi e possono essere vere insieme. Il punto più solido della prima sono gli effetti causali positivi, ma in percentuale di contea e in un altro Paese; quello più solido della seconda è il rapporto tra capitale e addetti diretti, che però dipende da cifre del proponente e da MW non definiti. Le cifre aggregate di IDA e TEHA non aiutano a decidere: sono di parte e senza metodo letto.

### Incentivi

**A favore, nella versione migliore.** Il settore porta investimenti e lavoro [O, F161, F157]; la localizzazione è contendibile tra Paesi e la finestra per attrarli è di 12-24 mesi [O, BCG, F079].

**Contro, nella versione migliore.** In un settore a bassa intensità di lavoro gli incentivi trasferiscono risorse dai contribuenti agli azionisti; meglio accordi sui benefici per la comunità e garanzie su acqua, rumore e aria prima delle approvazioni [O, LeRoy, F160].

**Valutazione** [S]. Tra le fonti lette, l'unico bilancio fiscale misurato da un ente indipendente, in Virginia, mostra un recupero parziale: 0,48 USD di gettito statale per dollaro di esenzione [D, F164]. In Italia non risulta un'esenzione analoga da valutare; le agevolazioni sono soprattutto procedurali e nessuna fonte ne stima il valore economico. Per l'Italia nessuna fonte permette di misurare il saldo tra le due tesi.

### Contropartite locali

**Istituzioni.** Il MIMIT promuove l'iter dei progetti [O, F169, F025]; la Regione regola compensazioni e oneri [F173, F014]; per K2 la Città Metropolitana non vede motivi tecnici ostativi all'avvio della variante e per Lacchiarella "allo stato non emergono motivi ostativi", Zibido non esprime ancora una posizione [O, F171]. A Opera il sindaco apre al confronto e l'opposizione chiede chiarezza su tempi e compensazioni [O, F041].

**Comitati.** A Rho chiedono di verificare la valutazione dell'area e le garanzie di ripristino [O, F163]. Le loro posizioni sono note solo dalla stampa ⟦DA CONFERMARE: A011⟧; mancano posizioni di sindacati e associazioni imprenditoriali.

**Valutazione** [S]. Gli importi noti (circa 0,8-4,6 mln EUR per singolo caso, voci di natura diversa: per K2 la sola bonifica, per Rho monetizzazione più contributo compensativo) [F041, F163, F171; S, C7-Rho-monetizzazione] non hanno un denominatore di bilancio comunale; l'unico rapporto con l'investimento (0,1% a Opera) si basa su una cifra di parte.

## 7.10 Che cosa non si sa

- **Investimenti**: definizione e metodo dell'Osservatorio (A046); atti dei programmi strategici (A014); un denominatore macroeconomico (A053).
- **Contenuto locale**: ripartizione del costo per MW e quota di spesa in Italia (A051). A nostro giudizio è la lacuna che pesa di più per valutare gli investimenti.
- **Lavoro**: addetti per sito e per fase da atti (A047); cifre K2 (A050); metodo di IDA e TEHA (A049); tabelle JLARC; occupati locali (A053).
- **Gettito**: circolare 2/E e classificazione degli impianti, atti comunali con importi, testo ufficiale della legge regionale (A048, A015).
- **Incentivi**: perimetro dell'iperammortamento rispetto ai beni dei data center (A052).
- **Costi alternativi**: valore del suolo, usi alternativi della capacità di rete, garanzie di ripristino.

## 7.11 In breve

- Spesa realizzata (5-7 mld EUR), annunci (25,4 mld) e programmi strategici (oltre 25 mld) sono grandezze diverse: non si sommano [F155, F156, F025] ⟦DA CONFERMARE: A014⟧.
- Quanta spesa resti in Italia è non verificato; i costi per MW disponibili (9,79 mln USD/MW a Milano; 13,3-17,7 mln EUR/MW per K2) hanno perimetri diversi e non si confrontano [D via stampa, F165; S, C7-K2-costo-MW].
- K2, cifre del proponente: circa 200 addetti diretti di esercizio, 0,5-0,67 per MW e circa 26,5 mln EUR di investimento per addetto; cantiere di 2.000 ULA annue per quattro anni o "fino a 8.000" occupati [O, F025, F169; S, C7-K2-diretti-MW, C7-K2-capitale-per-addetto].
- Uno studio causale statunitense trova +3,5% di occupazione di contea (IC 95% 1,5-5,4%), concentrato nelle contee metropolitane [D, F168]; un secondo trova effetti positivi, di grandezza non letta [D, F158]. Le stime nazionali di IDA e TEHA sono di parte e senza metodo letto [O, F161, F157].
- Il gettito IMU e il costo fiscale degli incentivi italiani non sono stimabili con le fonti lette; in Virginia lo Stato recupera 0,48 USD di gettito statale per dollaro di esenzione [D, F164].
